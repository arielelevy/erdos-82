#!/bin/bash
# Lanzador del test adversarial de la dicotomia (01/09/2026). Presupuesto normalizado:
# pasos = 12 * C(m,2). Todo con guardado incremental (ckpt cada 500 pasos) y logs.
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
S="D:/Apps/Teorema/codigo/vara_adversario_host.jl"
cd D:/Apps/Teorema/codigo/resultados_funsearch/adv_dicotomia || exit 1

echo "[$(date +%T)] baselines"
for m in 28 32 40 48; do
  $J $S baseline --m $m --k 6 --w 2 --nb 20 --out base_m$m > base_m$m.out 2>&1 &
done
wait
echo "[$(date +%T)] baselines listos"

declare -A PASOS=( [28]=4536 [32]=5952 [40]=9360 [48]=13536 )
for m in 28 32 40 48; do
  p=${PASOS[$m]}
  for s in 1 2 3; do
    $J $S adv   --m $m --k 6 --w 2 --base base_m$m.txt --seed $s --pasos $p --T0 0.01 --T1 0.0002 --out adv_m${m}_s$s   > adv_m${m}_s$s.out 2>&1 &
  done
  for s in 1 2; do
    $J $S poder --m $m --k 6 --w 2 --seed $s --pasos $p --T0 0.01 --T1 0.0002 --out poder_m${m}_s$s > poder_m${m}_s$s.out 2>&1 &
  done
done
for s in 1 2; do
  $J $S adv --m 32 --k 6 --w 2 --base base_m32.txt --sem cayley --eps 0.1 --seed $s --pasos 5952 --T0 0.01 --T1 0.0002 --out cayley_m32_s$s > cayley_m32_s$s.out 2>&1 &
done
echo "[$(date +%T)] 22 recocidos lanzados"
wait
echo "[$(date +%T)] TODO TERMINADO"
