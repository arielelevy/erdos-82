#!/bin/bash
# v7 (02/09, 02:30): HOST CASI-REGULAR. (RD) ventana de grados [0,455(m-1), 0,545(m-1)] (P2 de
# DEF_host_preprocesado, (1+eps)-casi-regular con eps ~ 0,2) en baseline (gnp reparado), adv y poder;
# + (R0) densidad + caps relativos al NUEVO baseline. Panel 192, 20 pasos/arista. m=28 y despues m=32.
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
S="D:/Apps/Teorema/codigo/vara_adversario_host.jl"
cd D:/Apps/Teorema/codigo/resultados_funsearch/adv_dicotomia || exit 1
mkdir -p v7
$J $S baseline --m 28 --k 6 --w 2 --nb 20 --ncel 192 --ncel-oos 192 --degwin 1 --out base_reg_m28 > base_reg_m28.out 2>&1 &
$J $S baseline --m 32 --k 6 --w 2 --nb 20 --ncel 192 --ncel-oos 192 --degwin 1 --out base_reg_m32 > base_reg_m32.out 2>&1 &
wait
COM="--k 6 --w 2 --T0 0.01 --T1 0.0002 --resample 1 --dens 1 --degwin 1 --fac-q99 1.34 --fac-max 1.5 --ncel 192 --ncel-oos 192 --ckpt 500"
cd v7
for s in 1 2 3; do $J $S adv --m 28 $COM --base ../base_reg_m28.txt --seed $s --pasos 7560 --out adv_m28_s$s > adv_m28_s$s.out 2>&1 & done
$J $S poder --m 28 $COM --seed 1 --pasos 7560 --out poder_m28_s1 > poder_m28_s1.out 2>&1 &
echo "[$(date +%T)] v7 m=28 lanzado (4)"
wait
for s in 1 2 3; do $J $S adv --m 32 $COM --base ../base_reg_m32.txt --seed $s --pasos 9920 --out adv_m32_s$s > adv_m32_s$s.out 2>&1 & done
$J $S poder --m 32 $COM --seed 1 --pasos 9920 --out poder_m32_s1 > poder_m32_s1.out 2>&1 &
echo "[$(date +%T)] v7 m=32 lanzado (4)"
wait
echo "[$(date +%T)] v7 TERMINADO"
