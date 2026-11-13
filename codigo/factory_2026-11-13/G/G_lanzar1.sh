#!/bin/bash
# Frente G -- tanda 1: F exacto por B&B en las cinco familias, m = 16..64 (24 hilos en total).
cd "$(dirname "$0")"
J=/home/azureuser/julia-1.12.6/bin/julia
mkdir -p logs datos
echo "PID $$ $(date -u)" > logs/tanda1_pid.txt
NC=20000000000
( $J -t 8 G_familias.jl logs/ds1.log datos/inst_ds1.txt ds1 16,24,32,40,48,56,64 4 $NC
  $J -t 8 G_familias.jl logs/pal1.log datos/inst_pal1.txt pal1 13,17,29,37,41,53,61 1 $NC ) &
( $J -t 8 G_familias.jl logs/gnp.log datos/inst_gnp.txt gnp 16,24,32,40,48,56,64 4 $NC
  $J -t 8 G_familias.jl logs/rm1.log datos/inst_rm1.txt rm1 16,24,32,40,48,56,64 4 $NC ) &
( $J -t 8 G_familias.jl logs/ds2.log datos/inst_ds2.txt ds2 16,24,32,40,48,56,64 4 $NC ) &
wait
echo "TANDA1 TERMINADA $(date -u)" >> logs/tanda1_pid.txt
