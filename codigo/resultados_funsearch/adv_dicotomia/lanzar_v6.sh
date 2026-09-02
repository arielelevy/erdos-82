#!/bin/bash
# v6 (02/09, 01:00): ESCALADO A PRESUPUESTO IGUAL. m=36,40,48 a 30 pasos/arista (como m=28,32 en v5),
# panel 96 (64 a m=48), (R0)+(R1)+(R2)+(R3), poder con --dens 1. En v5 m=40 (8/arista) y m=48 (15/arista)
# el poder no despego => no se leian. Baseline m=36 nuevo.
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
S="D:/Apps/Teorema/codigo/vara_adversario_host.jl"
cd D:/Apps/Teorema/codigo/resultados_funsearch/adv_dicotomia || exit 1
mkdir -p v6
COM="--k 6 --w 2 --T0 0.01 --T1 0.0002 --resample 1 --dens 1 --fac-q99 1.34 --fac-max 1.5 --ckpt 1000"
cd v6
for s in 1 2 3; do $J $S adv --m 40 $COM --ncel 96 --ncel-oos 96 --base ../base_m40.txt --seed $s --pasos 23400 --out adv_m40_s$s > adv_m40_s$s.out 2>&1 & done
$J $S poder --m 40 $COM --ncel 96 --ncel-oos 96 --seed 1 --pasos 23400 --out poder_m40_s1 > poder_m40_s1.out 2>&1 &
for s in 1 2; do $J $S adv --m 48 $COM --ncel 64 --ncel-oos 64 --base ../base_m48.txt --seed $s --pasos 33840 --out adv_m48_s$s > adv_m48_s$s.out 2>&1 & done
$J $S poder --m 48 $COM --ncel 64 --ncel-oos 64 --seed 1 --pasos 33840 --out poder_m48_s1 > poder_m48_s1.out 2>&1 &
cd ..
$J $S baseline --m 36 --k 6 --w 2 --nb 20 --ncel 96 --ncel-oos 96 --out base_m36 > base_m36.out 2>&1
cd v6
for s in 1 2 3; do $J $S adv --m 36 $COM --ncel 96 --ncel-oos 96 --base ../base_m36.txt --seed $s --pasos 18900 --out adv_m36_s$s > adv_m36_s$s.out 2>&1 & done
$J $S poder --m 36 $COM --ncel 96 --ncel-oos 96 --seed 1 --pasos 18900 --out poder_m36_s1 > poder_m36_s1.out 2>&1 &
echo "[$(date +%T)] v6: 11 recocidos lanzados"
wait
echo "[$(date +%T)] v6 TERMINADO"
