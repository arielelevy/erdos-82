#!/usr/bin/env bash
# Axiomas de target en arbol/ y cotejo de que Part010..036 son copias exactas del original.
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"; H="$HOME/howe82"; P=Conjectures/Erdos/P82
cd "$(dirname "$0")"; TC="$(tr -d '[:space:]' < "$H/lean-toolchain")"
n=0; for i in $(seq 10 36); do cmp "$H/$P/Part0$i.lean" "arbol/$P/Part0$i.lean" && n=$((n+1)); done; echo "copias idénticas: $n de 27"
B=""; for p in "$H"/.lake/packages/*/.lake/build/lib/lean; do B="$B:$p"; done
LEAN_PATH="$PWD/arbol$B" lean "+$TC" Final15.lean; echo "arbol: salida=$?"
echo "--- control: el mismo archivo contra el original"
LEAN_PATH="$H/.lake/build/lib/lean$B" lean "+$TC" Final15.lean; echo "original: salida=$?"
