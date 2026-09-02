#!/bin/bash
# v4 (01/09, 21:20): MAS POTENCIA para m=28 y 32 -- el control poder de v3 no cumplio (A-1)
# (+0,00 / +0,08 < 0,10). Panel 192 por paso (mitad de ruido) y 30 pasos/arista. Todo lo demas = v3.
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
S="D:/Apps/Teorema/codigo/vara_adversario_host.jl"
cd D:/Apps/Teorema/codigo/resultados_funsearch/adv_dicotomia || exit 1
mkdir -p v4 && cd v4
COM="--k 6 --w 2 --T0 0.01 --T1 0.0002 --resample 1 --fac-q99 1.34 --fac-max 1.5 --ncel 192 --ncel-oos 192 --ckpt 1000"
$J $S adv   --m 28 $COM --base ../base_m28.txt --seed 1 --pasos 11340 --out adv_m28_s1   > adv_m28_s1.out 2>&1 &
$J $S adv   --m 28 $COM --base ../base_m28.txt --seed 2 --pasos 11340 --out adv_m28_s2   > adv_m28_s2.out 2>&1 &
$J $S adv   --m 28 $COM --base ../base_m28.txt --seed 3 --pasos 11340 --out adv_m28_s3   > adv_m28_s3.out 2>&1 &
$J $S poder --m 28 $COM --seed 1 --pasos 11340 --out poder_m28_s1 > poder_m28_s1.out 2>&1 &
$J $S poder --m 28 $COM --seed 2 --pasos 11340 --out poder_m28_s2 > poder_m28_s2.out 2>&1 &
$J $S adv   --m 32 $COM --base ../base_m32.txt --seed 1 --pasos 14880 --out adv_m32_s1   > adv_m32_s1.out 2>&1 &
$J $S adv   --m 32 $COM --base ../base_m32.txt --seed 2 --pasos 14880 --out adv_m32_s2   > adv_m32_s2.out 2>&1 &
$J $S adv   --m 32 $COM --base ../base_m32.txt --seed 3 --pasos 14880 --out adv_m32_s3   > adv_m32_s3.out 2>&1 &
$J $S poder --m 32 $COM --seed 1 --pasos 14880 --out poder_m32_s1 > poder_m32_s1.out 2>&1 &
$J $S poder --m 32 $COM --seed 2 --pasos 14880 --out poder_m32_s2 > poder_m32_s2.out 2>&1 &
echo "[$(date +%T)] v4: 10 recocidos lanzados"
wait
echo "[$(date +%T)] v4 TERMINADO"
