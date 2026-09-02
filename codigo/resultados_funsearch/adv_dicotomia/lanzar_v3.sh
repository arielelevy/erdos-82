#!/bin/bash
# v3 (01/09, 20:50): objetivo con REMUESTREO por paso (panel fresco de 96 celdas cada paso,
# actual y candidato sobre las mismas celdas) => nada que sobreajustar; el numero citable es el
# OOS del estado FINAL. Caps relativos a gnp: fac_q99=1,34 / fac_max=1,5 (pasan 17-19/20 gnp;
# con 1,15/1,25 pasaban 11-18/20 y las semillas arrancaban violando). Semilla gnp elegida
# entre las que cumplen. Presupuesto 8 pasos/arista (6 a m=48). Baselines: los de v2.
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
S="D:/Apps/Teorema/codigo/vara_adversario_host.jl"
cd D:/Apps/Teorema/codigo/resultados_funsearch/adv_dicotomia || exit 1
mkdir -p v3 && cd v3

declare -A NC=( [28]=96 [32]=96 [40]=96 [48]=64 )
declare -A PASOS=( [28]=3024 [32]=3968 [40]=6240 [48]=6768 )
COM="--k 6 --w 2 --T0 0.01 --T1 0.0002 --resample 1 --fac-q99 1.34 --fac-max 1.5"
for m in 28 32 40 48; do
  p=${PASOS[$m]}; nc=${NC[$m]}
  nadv=3; npod=2
  if [ $m -eq 28 ]; then npod=1; fi
  if [ $m -eq 48 ]; then nadv=2; npod=1; fi
  for s in $(seq 1 $nadv); do
    $J $S adv   --m $m $COM --ncel $nc --ncel-oos $nc --base ../base_m$m.txt --seed $s --pasos $p --out adv_m${m}_s$s   > adv_m${m}_s$s.out 2>&1 &
  done
  for s in $(seq 1 $npod); do
    $J $S poder --m $m $COM --ncel $nc --ncel-oos $nc --seed $s --pasos $p --out poder_m${m}_s$s > poder_m${m}_s$s.out 2>&1 &
  done
done
$J $S adv --m 32 $COM --ncel 96 --ncel-oos 96 --base ../base_m32.txt --sem cayley --eps 0.1 --seed 1 --pasos 3968 --out cayley_m32_s1 > cayley_m32_s1.out 2>&1 &
echo "[$(date +%T)] v3: 17 recocidos lanzados"
wait
echo "[$(date +%T)] v3 TERMINADO"
