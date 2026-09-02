#!/bin/bash
# v5 (01/09, 21:35): = v3 + (R0) DENSIDAD |p-1/2| <= 0,044 en adv Y en poder (--dens 1). En v3 el
# adversario a m=28 subio la densidad a 0,6 (fuera del rango del teorema) y G(m,0.6) puro ya da
# 0,63-0,70: la ganancia era densidad. Mas potencia a m=28/32: panel 192 por paso, 30 pasos/arista.
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
S="D:/Apps/Teorema/codigo/vara_adversario_host.jl"
cd D:/Apps/Teorema/codigo/resultados_funsearch/adv_dicotomia || exit 1
mkdir -p v5 && cd v5
COM="--k 6 --w 2 --T0 0.01 --T1 0.0002 --resample 1 --dens 1 --fac-q99 1.34 --fac-max 1.5"
declare -A NC=( [28]=192 [32]=192 [40]=96 [48]=64 )
declare -A PASOS=( [28]=11340 [32]=14880 [40]=6240 [48]=6768 )
declare -A NADV=( [28]=3 [32]=3 [40]=3 [48]=2 )
declare -A NPOD=( [28]=2 [32]=2 [40]=1 [48]=1 )
for m in 28 32 40 48; do
  p=${PASOS[$m]}; nc=${NC[$m]}
  for s in $(seq 1 ${NADV[$m]}); do
    $J $S adv   --m $m $COM --ncel $nc --ncel-oos $nc --ckpt 500 --base ../base_m$m.txt --seed $s --pasos $p --out adv_m${m}_s$s   > adv_m${m}_s$s.out 2>&1 &
  done
  for s in $(seq 1 ${NPOD[$m]}); do
    $J $S poder --m $m $COM --ncel $nc --ncel-oos $nc --ckpt 500 --seed $s --pasos $p --out poder_m${m}_s$s > poder_m${m}_s$s.out 2>&1 &
  done
done
$J $S adv --m 32 $COM --ncel 192 --ncel-oos 192 --ckpt 500 --base ../base_m32.txt --sem cayley --eps 0.1 --seed 1 --pasos 14880 --out cayley_m32_s1 > cayley_m32_s1.out 2>&1 &
echo "[$(date +%T)] v5: 18 recocidos lanzados"
wait
echo "[$(date +%T)] v5 TERMINADO"
