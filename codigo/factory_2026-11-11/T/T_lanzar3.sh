#!/bin/bash
# Frente T -- etapa 3 (8 hilos en total): familia union (control de poder a n grande), sensibilidad al
# presupuesto a n = 24 (x5), y n = 28, 32 con presupuesto menor (declarado).
cd ~/factory/codigo/factory_2026-11-11/T
J=~/julia-1.12.6/bin/julia
mkdir -p snap3 && cp T_sa.jl D2_lib.jl T_union.jl snap3/
# (1) union R ⊔ R'
$J -t 8 snap3/T_union.jl logs/union.log 6,8,10,12,14,16,18,20,22,24,26,28 12
$J -t 8 snap3/T_union.jl logs/union.log 30,32 4
echo 1-listo
# (2) n = 24 con 5 veces el presupuesto: C y H(tope 10), 4 semillas cada uno, en paralelo (4 + 4 hilos)
$J -t 4 snap3/T_sa.jl logs/C_n24_x5.log C 6000 1-4 24 0 0.5 &
T_START=datos/starts_n24.txt $J -t 4 snap3/T_sa.jl logs/H_n24_x5.log H 6000 1-4 24 10 0.5 &
wait
echo 2-listo
# (3) n = 28: tope = Fmin(solo-F, logs/F_n28.log) + 1
topes() { # n log -> escribe datos/starts_n$n.txt y devuelve Fmin
  grep "^FONLY n=$1 " $2 | sort -u | awk '{for(i=1;i<=NF;i++){if($i ~ /^Fmin=/){split($i,a,"=");f=a[2]} if($i ~ /^g=/){g=substr($i,3)}} print f, g}' | sort -n > /tmp/T_st_$1.txt
  awk 'NR==1{m=$1} $1==m{print $2}' /tmp/T_st_$1.txt > datos/starts_n$1.txt
  head -1 /tmp/T_st_$1.txt | cut -d' ' -f1
}
F28=$(topes 28 logs/F_n28.log); echo "Fmin28=$F28 tope=$((F28+1))"
$J -t 4 snap3/T_sa.jl logs/C_n28.log C 400 1-4 28 0 0.5 &
T_START=datos/starts_n28.txt $J -t 4 snap3/T_sa.jl logs/H_n28.log H 400 1-4 28 $((F28+1)),$((F28+3)) 0.5 &
wait
echo 3-listo
# (4) n = 32: solo-F corto, luego C y H
$J -t 8 snap3/T_sa.jl logs/F_n32.log F 15 1-8 32 0 0.5
F32=$(topes 32 logs/F_n32.log); echo "Fmin32=$F32 tope=$((F32+1))"
$J -t 4 snap3/T_sa.jl logs/C_n32.log C 100 1-4 32 0 0.5 &
T_START=datos/starts_n32.txt $J -t 4 snap3/T_sa.jl logs/H_n32.log H 100 1-4 32 $((F32+1)) 0.5 &
wait
echo LISTO3
