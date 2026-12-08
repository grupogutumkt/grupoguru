#!/usr/bin/env bash
# Publica en Cloudflare Pages todos los proyectos listados en cloudflare/proyectos.txt
# y genera un ZIP de cada uno en cloudflare/zips/ para subirlo a mano si se prefiere.
#
# Uso:
#   CLOUDFLARE_ACCOUNT_ID=<id de cuenta> CLOUDFLARE_API_TOKEN=<token> bash cloudflare/desplegar.sh [proyecto]
#   bash cloudflare/desplegar.sh --solo-zip          (solo genera los ZIP)
#
# El token necesita: Cuenta > Cloudflare Pages > Editar  y  Cuenta > Configuración de la cuenta > Leer.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$(pwd)
SOLO_ZIP=0; FILTRO=""
for a in "$@"; do [ "$a" = "--solo-zip" ] && SOLO_ZIP=1 || FILTRO="$a"; done
mkdir -p cloudflare/zips cloudflare/_dist

grep -v '^\s*#' cloudflare/proyectos.txt | grep -v '^\s*$' | while IFS='|' read -r NOMBRE CARPETA PREVIO; do
  NOMBRE=$(echo "$NOMBRE" | xargs); CARPETA=$(echo "$CARPETA" | xargs); PREVIO=$(echo "$PREVIO" | xargs)
  [ -n "$FILTRO" ] && [ "$FILTRO" != "$NOMBRE" ] && continue
  echo "== $NOMBRE"
  [ -n "$PREVIO" ] && (cd "$ROOT" && eval "$PREVIO" >/dev/null)
  [ -f "$CARPETA/index.html" ] || { echo "   Falta $CARPETA/index.html"; exit 1; }
  DEST="cloudflare/_dist/$NOMBRE"
  rm -rf "$DEST" && mkdir -p "$DEST" && cp -RL "$CARPETA"/. "$DEST"/
  find "$DEST" -name 'LICENSE' -delete
  cp cloudflare/_headers "$DEST/_headers"
  rm -f "cloudflare/zips/$NOMBRE.zip" && (cd "$DEST" && zip -qr "$ROOT/cloudflare/zips/$NOMBRE.zip" .)
  echo "   ZIP: cloudflare/zips/$NOMBRE.zip"
  [ "$SOLO_ZIP" = 1 ] && continue
  : "${CLOUDFLARE_ACCOUNT_ID:?Define CLOUDFLARE_ACCOUNT_ID}"
  npx -y wrangler@4 pages project create "$NOMBRE" --production-branch main >/dev/null 2>&1 || true
  npx -y wrangler@4 pages deploy "$DEST" --project-name "$NOMBRE" --branch main --commit-dirty=true
done
