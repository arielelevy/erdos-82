#!/usr/bin/env bash
# Rehace Part009..Part036 con el testigo nuevo, en arbol/, sin tocar ~/howe82 (000..008 van por enlace).
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
H="$HOME/howe82"; P=Conjectures/Erdos/P82; D="$(cd "$(dirname "$0")" && pwd)"; A="$D/arbol"
TC="$(tr -d '[:space:]' < "$H/lean-toolchain")"
mkdir -p "$A/$P"; cd "$A"
for i in 000 001 002 003 004 005 006 007 008; do ln -sf "$H/.lake/build/lib/lean/$P/Part$i.olean" "$P/"; done
python3 -I "$D/parchar.py" "$H/$P/Part009.lean" "$P/Part009.lean"
diff "$H/$P/Part009.lean" "$P/Part009.lean" > "$D/Part009.diff" || true
for i in $(seq 10 36); do cp "$H/$P/Part0$i.lean" "$P/"; done
LP="$A"; for p in "$H"/.lake/packages/*/.lake/build/lib/lean; do LP="$LP:$p"; done
export LEAN_PATH="$LP"
for i in 009 $(seq -f 0%g 10 36); do
  t=$SECONDS; r=0
  taskset -c 0-3 lean "+$TC" -j4 -o "$P/Part$i.olean" "$P/Part$i.lean" > "$P/Part$i.log" 2>&1 || r=$?
  echo "Part$i salida=$r errores=$(grep -c 'error' "$P/Part$i.log" || true) seg=$((SECONDS-t))"
  [ "$r" = 0 ] || { head -40 "$P/Part$i.log"; exit 1; }
done
