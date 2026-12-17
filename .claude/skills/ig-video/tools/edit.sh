#!/usr/bin/env bash
# Modo stock: STOCK_CLIPS=clips.txt edit.sh voz.mp3 guion.txt tarjetas.txt "Programa" 26 "(+57) 304 623 7996" nombre [words.json]
# Uso: edit.sh vocero.mp4 guion.txt tarjetas.txt "Nombre del programa" 26 "(+57) 304 623 7996" nombre_salida [words.json]
set -euo pipefail
V="$1"; G="$2"; T="$3"; PROG="$4"; PFROM="$5"; WA="$6"; NAME="$7"; WORDS="${8:-}"
HERE="$(cd "$(dirname "$0")" && pwd)"
if [ -n "${STOCK_CLIPS:-}" ]; then ARGS=(--audio "$V" --clips "$STOCK_CLIPS" --size "${STOCK_SIZE:-1080x1920}" --script "$G"); else ARGS=(--video "$V" --script "$G"); fi
ARGS+=(--cards "$T" --program "$PROG" --program-from "$PFROM" --whatsapp "$WA")
[ -n "$WORDS" ] && ARGS+=(--words "$WORDS")
python3 "$HERE/make_spec.py" "${ARGS[@]}"
cd "$HERE/../remotion"
BROWSER=""
[ -x /opt/pw-browsers/chromium ] && BROWSER="--browser-executable=/opt/pw-browsers/chromium"
npx remotion render src/index.ts Edit "$HERE/../out/${NAME}_editado.mp4" --codec=h264 --crf=18 $BROWSER --log=error
python3 "$HERE/sfx.py" --spec public/edit.json --in "$HERE/../out/${NAME}_editado.mp4" --out "$HERE/../out/${NAME}_editado_sfx.mp4"
echo "Listo: $HERE/../out/${NAME}_editado.mp4 y ${NAME}_editado_sfx.mp4"
