#!/bin/bash
# Frente T -- etapa 1 del recocido (n = 12, 16, 20, 24), 8 hilos, secuencial por n.
# Topes FIJADOS por la busqueda previa de solo-F (logs/F_p50.log): Fmin = 5, 6, 8, 9.
# Por n:  C (sin restriccion de F, arranque al azar)  y  H con topes Fmin, Fmin+1 (= tope(n)), Fmin+2,
# Fmin+3 y n (sin restriccion), todos desde el mismo grafo de F minimo por semilla (apareo por semilla).
cd ~/factory/codigo/factory_2026-11-11/T
J=~/julia-1.12.6/bin/julia
for n in 12 16 20 24; do
  grep "^FONLY n=$n " logs/F_p50.log | sort -u | awk '{for(i=1;i<=NF;i++){if($i ~ /^Fmin=/){split($i,a,"=");f=a[2]} if($i ~ /^g=/){g=substr($i,3)}} print f, g}' | sort -n | awk 'NR==1{m=$1} $1==m{print $2}' > datos/starts_n$n.txt
done
run() { # n spe seeds topes
  $J -t 8 snap/T_sa.jl logs/C_n$1.log C $2 $3 $1 0 0.5
  T_START=datos/starts_n$1.txt $J -t 8 snap/T_sa.jl logs/H_n$1.log H $2 $3 $1 $4 0.5
}
run 12 2000 1-8 5,6,7,8,12
run 16 2000 1-8 6,7,8,9,16
run 20 2000 1-8 8,9,10,11,20
run 24 1200 1-6 9,10,11,12,24
echo LISTO1
