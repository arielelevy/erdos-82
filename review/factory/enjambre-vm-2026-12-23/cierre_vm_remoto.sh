#!/usr/bin/env bash
# Corre DENTRO de erdos4, como azureuser. Compila el Lean de los frentes 02 y 03 del enjambre contra los
# módulos ya compilados de ~/howe82, sin tocar ese proyecto, y empaqueta la carpeta _lean del frente 03.
# No usa modelo, no toca ~/.claude ni ~/mapo-revision.
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
D="$HOME/gate_enjambre"
[ -f "$HOME/howe82/lean-toolchain" ] || { echo "no existe ~/howe82/lean-toolchain"; exit 2; }
# lean exige que el archivo esté bajo la carpeta desde donde se lo llama: se corre desde $D, fijando a mano
# la versión de ~/howe82 (desde $D, elan no la deduce).
TC="$(tr -d '[:space:]' < "$HOME/howe82/lean-toolchain")"
LP="$HOME/howe82/.lake/build/lib/lean"
for p in "$HOME"/howe82/.lake/packages/*/.lake/build/lib/lean; do
  if [ -d "$p" ]; then LP="$LP:$p"; fi
done
cd "$D" || exit 2
lean "+$TC" --version > "$D/version.log" 2>&1
falla=0
for f in Sparse02 Flat03; do
  inicio=$(date +%s)
  LEAN_PATH="$LP" timeout 900 lean "+$TC" -o "$D/$f.olean" "$f.lean" > "$D/$f.log" 2>&1
  rc=$?
  echo "rc=$rc segundos=$(( $(date +%s) - inicio ))" >> "$D/$f.log"
  echo "$f: rc=$rc"
  if [ "$rc" -ne 0 ]; then falla=1; fi
done
F3="$HOME/enjambre82/frentes/03_tasa_get_smalls"
if [ -d "$F3/_lean" ]; then tar -C "$F3" -czf "$D/lean_frente03.tgz" _lean; else echo "el frente 03 no dejó _lean"; fi
exit "$falla"
