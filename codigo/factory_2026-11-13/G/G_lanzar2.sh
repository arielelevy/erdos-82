#!/bin/bash
# Frente G -- tanda 2 (reemplaza el resto de la tanda 1, detenida a las 16:28 UTC: el B&B no escala a m >= 48).
#  (a) B&B: rm1 m = 16..40, pal1 q = 13, 17, 29, 37, 41 (8 hilos).
#  (b) instancias SIN B&B (nodecap = 1 => F = -1) para m = 48, 56, 64 (ds1, ds2, gnp, rm1; 2 muestras: s = 1, 2,
#      las mismas semillas que la tanda 1) y pal1 q = 53, 61; F por CP-SAT en modo decision (T_certifica.py,
#      ascenso desde 0,35 m), 4 procesos x 4 workers = 16 hilos.
cd "$(dirname "$0")"
J=/home/azureuser/julia-1.12.6/bin/julia
PYV=/home/azureuser/venv/bin/python
echo "PID $$ $(date -u)" > logs/tanda2_pid.txt
( $J -t 8 G_familias.jl logs/rm1.log datos/inst_rm1.txt rm1 16,24,32,40 4
  $J -t 8 G_familias.jl logs/pal1.log datos/inst_pal1.txt pal1 13,17,29,37,41 1 ) &
for f in ds1 ds2 gnp rm1; do
  $J -t 2 G_familias.jl logs/grande_$f.log datos/inst_grande_$f.txt $f 48,56,64 2 1
done
$J -t 2 G_familias.jl logs/grande_pal1.log datos/inst_grande_pal1.txt pal1 53,61 1 1
cat datos/inst_grande_pal1.txt >> datos/inst_grande_rm1.txt
for f in ds1 ds2 gnp rm1; do
  que=F; [ $f = ds2 ] && que=hF
  $PYV T_certifica.py datos/inst_grande_$f.txt datos/cert_grande_$f.csv 1800 4 $que > logs/cert_grande_$f.log 2>&1 &
done
wait
echo "TANDA2 TERMINADA $(date -u)" >> logs/tanda2_pid.txt
