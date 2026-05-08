#!/usr/bin/env python3
# Compteur de visites uniques pour education-ia.1504.fr.
# Tourne en root via cron (lecture des logs nginx),
# génère stats.json dans le public_html du domaine.
#
# RGPD : IPs tronquées au /24 (IPv4) / /48 (IPv6) avant comptage,
# bots filtrés via User-Agent, assets et erreurs ignorés.
#
# Aucune donnée brute n'est stockée — uniquement les compteurs agrégés.

import gzip
import ipaddress
import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

LOG_CANDIDATES = [
    Path("/var/log/apache2/domains/education-ia.1504.fr.log"),
    Path("/var/log/nginx/domains/education-ia.1504.fr.log"),
    Path("/var/log/nginx/access.log"),
]
OUTPUT_PATH = Path(
    "/home/user_education-ia/web/education-ia.1504.fr/public_html/stats.json"
)

# Format combined nginx :
# 1.2.3.4 - - [01/May/2026:12:34:56 +0200] "GET /path HTTP/1.1" 200 1234 "ref" "UA"
LOG_RE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<date>[^\]]+)\] '
    r'"(?P<req>[^"]*)" (?P<status>\d+) \S+ '
    r'"[^"]*" "(?P<ua>[^"]*)"'
)

BOT_RE = re.compile(
    r"bot|crawler|spider|slurp|curl|wget|httpx|python-requests|"
    r"axios|facebookexternalhit|whatsapp|telegrambot|"
    r"monitor|pingdom|uptimerobot|googleother|headlesschrome|"
    r"semrush|ahrefs|mj12|dotbot|petalbot|bytespider",
    re.IGNORECASE,
)

ASSET_EXT = (
    ".css", ".js", ".jpg", ".jpeg", ".png", ".webp", ".svg",
    ".ico", ".xml", ".json", ".txt", ".woff", ".woff2", ".ttf", ".gif",
)


def truncate_ip(ip_str: str) -> str:
    try:
        ip = ipaddress.ip_address(ip_str)
        prefix = 24 if isinstance(ip, ipaddress.IPv4Address) else 48
        net = ipaddress.ip_network(f"{ip}/{prefix}", strict=False)
        return str(net.network_address)
    except ValueError:
        return ""


def is_human_pageview(req: str, status: str, ua: str) -> bool:
    if BOT_RE.search(ua):
        return False
    if not req.startswith("GET "):
        return False
    if status not in ("200", "304"):
        return False
    parts = req.split()
    if len(parts) < 2:
        return False
    path = parts[1].split("?", 1)[0].lower()
    if any(path.endswith(ext) for ext in ASSET_EXT):
        return False
    if path == "/stats.json":
        return False
    return True


def open_log(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", errors="ignore")
    return open(path, "r", encoding="utf-8", errors="ignore")


def list_log_files(base: Path):
    files = [base]
    pattern = base.name + "*"
    for f in sorted(base.parent.glob(pattern), reverse=True):
        if f != base:
            files.append(f)
    return [f for f in files if f.exists()]


def main():
    base = next((p for p in LOG_CANDIDATES if p.exists()), None)
    if base is None:
        print(f"Aucun log nginx trouvé dans {LOG_CANDIDATES}", file=sys.stderr)
        sys.exit(1)

    today = datetime.now(timezone.utc).date()
    yesterday = today - timedelta(days=1)

    visits_total = set()
    visits_today = set()
    visits_yesterday = set()

    for logf in list_log_files(base):
        try:
            with open_log(logf) as fh:
                for line in fh:
                    m = LOG_RE.match(line)
                    if not m:
                        continue
                    if not is_human_pageview(
                        m.group("req"), m.group("status"), m.group("ua")
                    ):
                        continue
                    ip_t = truncate_ip(m.group("ip"))
                    if not ip_t:
                        continue
                    try:
                        dt = datetime.strptime(
                            m.group("date"), "%d/%b/%Y:%H:%M:%S %z"
                        )
                    except ValueError:
                        continue
                    d = dt.astimezone(timezone.utc).date()
                    visits_total.add((ip_t, d.isoformat()))
                    if d == today:
                        visits_today.add(ip_t)
                    elif d == yesterday:
                        visits_yesterday.add(ip_t)
        except OSError as e:
            print(f"Lecture {logf} : {e}", file=sys.stderr)
            continue

    payload = {
        "total": len(visits_total),
        "today": len(visits_today),
        "yesterday": len(visits_yesterday),
        "updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)
    print(json.dumps(payload, ensure_ascii=False))


if __name__ == "__main__":
    main()
