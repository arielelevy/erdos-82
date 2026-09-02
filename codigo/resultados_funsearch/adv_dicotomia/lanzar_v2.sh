#!/bin/bash
# v2 (01/09, 20:35): panel GRANDE (96 celdas; 64 a m=48) para que el objetivo sea la media que
# la vara consume y no 16 celdas sobreajustables (la v1 con panel 16 saturo el panel a 0,99
# con OOS en 0,63-0,73: archivada en v1_panel16/). Presupuesto normalizado 8 pasos/arista
# (6 a m=48). Baselines recomputados con el MISMO panel (sum_nF_med depende del panel).
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
S="D:/Apps/Teorema/codigo/vara_adversario_host.jl"
cd D:/Apps/Teorema/codigo/resultados_funsearch/adv_dicotomia || exit 1

declare -A NC=( [28]=96 [32]=96 [40]=96 [48]=64 )
declare -A PASOS=( [28]=3024 [32]=3968 [40]=6240 [48]=6768 )

echo "[$(date +%T)] baselines v2"
for m in 28 32 40 48; do
  $J $S baseline --m $m --k 6 --w 2 --nb 20 --ncel ${NC[$m]} --ncel-oos ${NC[$m]} --out base_m$m > base_m$m.out 2>&1 &
done
wait
echo "[$(date +%T)] baselines listos"

COM="--k 6 --w 2 --T0 0.01 --T1 0.0002"
for m in 28 32 40 48; do
  p=${PASOS[$m]}; nc=${NC[$m]}
  nadv=3; npod=2
  if [ $m -eq 28 ]; then npod=1; fi
  if [ $m -eq 48 ]; then nadv=2; npod=1; fi
  for s in $(seq 1 $nadv); do
    $J $S adv   --m $m $COM --ncel $nc --ncel-oos $nc --base base_m$m.txt --seed $s --pasos $p --out adv_m${m}_s$s   > adv_m${m}_s$s.out 2>&1 &
  done
  for s in $(seq 1 $npod); do
    $J $S poder --m $m $COM --ncel $nc --ncel-oos $nc --seed $s --pasos $p --out poder_m${m}_s$s > poder_m${m}_s$s.out 2>&1 &
  done
done
$J $S adv --m 32 $COM --ncel 96 --ncel-oos 96 --base base_m32.txt --sem cayley --eps 0.1 --seed 1 --pasos 3968 --out cayley_m32_s1 > cayley_m32_s1.out 2>&1 &
echo "[$(date +%T)] 18 recocidos lanzados"
wait
echo "[$(date +%T)] TODO TERMINADO"
