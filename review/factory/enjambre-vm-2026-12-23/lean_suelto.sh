#!/usr/bin/env bash
# Corre en erdos4. Compila UN archivo Lean propio contra los módulos ya compilados de ~/howe82, sin tocar ese
# proyecto. La salida (errores, avisos y #print axioms) va a la pantalla.   bash lean_suelto.sh ruta/Archivo.lean
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
f="${1:?falta el archivo .lean}"
[ -f "$f" ] || { echo "no existe $f"; exit 2; }
TC="$(tr -d '[:space:]' < "$HOME/howe82/lean-toolchain")"
LP="$HOME/howe82/.lake/build/lib/lean"
for p in "$HOME"/howe82/.lake/packages/*/.lake/build/lib/lean; do
  if [ -d "$p" ]; then LP="$LP:$p"; fi
done
# lean exige que el archivo esté bajo la carpeta desde donde se lo llama.
cd "$(dirname "$f")" || exit 2
LEAN_PATH="$LP" timeout 900 lean "+$TC" "$(basename "$f")"
