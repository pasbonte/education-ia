# Scripts serveur — srv2

Scripts qui tournent sur le serveur srv2 (pas sur le Mac) et qui ne sont
pas inclus dans le build statique du site. À déployer manuellement la
première fois, puis à mettre à jour à la main quand on les modifie.

## eduia-stats.py — compteur de visiteurs

Parse les logs nginx du domaine, génère `/stats.json` dans le `public_html`
avec les visites uniques (IP tronquée + jour) du jour, de la veille et au
total. RGPD-natif : IPs anonymisées au /24 (IPv4) / /48 (IPv6) avant
comptage, bots filtrés via User-Agent, aucune donnée brute conservée.

### Installation initiale (à faire une seule fois sur srv2, en root)

```bash
# 1. Copier le script et le rendre exécutable
sudo install -m 755 ~/tmp/eduia-stats/eduia-stats.py /usr/local/bin/eduia-stats.py

# 2. Installer le cron (tourne toutes les 10 min)
sudo install -m 644 ~/tmp/eduia-stats/eduia-stats.cron /etc/cron.d/eduia-stats

# 3. Premier run pour vérifier que ça marche
sudo /usr/local/bin/eduia-stats.py
```

Le script affiche le payload JSON sur stdout et écrit `stats.json` dans
le `public_html` du domaine.

### Mise à jour ultérieure

Recopier la nouvelle version du script avec `scp` puis `sudo install` à
nouveau. Le cron n'a pas besoin d'être réinstallé tant que le fichier
`.cron` n'a pas changé.
