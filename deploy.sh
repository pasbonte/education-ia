#!/usr/bin/env bash
# Déploie le site Astro vers srv2 via rsync.
#
# Usage :
#   ./deploy.sh             déploiement réel
#   ./deploy.sh --dry-run   simulation (n'envoie rien, montre ce qui serait fait)
#
# Important : --delete supprime côté serveur tout fichier qui n'est plus dans
# dist/. Ne pas stocker dans public_html/ des fichiers à conserver qui ne
# soient pas générés par le build Astro.

set -euo pipefail

# Garde-fou : depuis novembre 2026, education-ia.1504.fr est servi par Statamic
# (piloté par l'app iPhone EditeurArticlesIA). Ce projet Astro est l'ancienne
# version : le déployer avec --delete écraserait le site en ligne.
# Pour forcer quand même : ASTRO_DEPLOY_FORCE=1 ./deploy.sh
if [[ "${ASTRO_DEPLOY_FORCE:-}" != "1" ]]; then
	echo "✘ Déploiement bloqué : le site en ligne tourne sous Statamic, pas Astro." >&2
	echo "  Forcer (dangereux) : ASTRO_DEPLOY_FORCE=1 ./deploy.sh" >&2
	exit 1
fi

# Chemins (PROJECT_DIR = répertoire où se trouve ce script)
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
DIST="$PROJECT_DIR/dist"
SERVER_TARGET="srv2-eduia:/home/user_education-ia/web/education-ia.1504.fr/public_html/"
SITE_URL="https://education-ia.1504.fr"

# Mode dry-run optionnel
# --exclude protège les fichiers générés côté serveur (compteur de visiteurs)
# des suppressions de --delete. Sans cette ligne, chaque deploy efface
# stats.json et le compteur disparaît jusqu'au prochain tick du cron.
RSYNC_FLAGS=("-avz" "--delete" "--exclude=stats.json" "--exclude=.claude")
TAG=""
if [[ "${1:-}" == "--dry-run" ]]; then
	RSYNC_FLAGS+=("--dry-run")
	TAG=" (DRY-RUN)"
fi

echo "→ Build Astro${TAG}..."
cd "$PROJECT_DIR"
npm run build

echo ""
echo "→ Sync vers ${SERVER_TARGET}${TAG}..."
rsync "${RSYNC_FLAGS[@]}" "$DIST/" "$SERVER_TARGET"

echo ""
echo "✔ Déploiement terminé${TAG}"
echo "  → ${SITE_URL}"
