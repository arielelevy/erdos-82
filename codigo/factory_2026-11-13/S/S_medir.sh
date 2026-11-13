#!/bin/bash
# Frente S -- (1) segundo control de Q_t con siembra sbm3 (8 hilos);
#             (2) medicion h1s2, Fs2, Fs1 a n = 24, 28, 32, 2000 pasos por arista, 8 semillas (16 hilos).
# Las semillas se aparean por numero entre modos (misma base 1000).
cd "$(dirname "$0")"
J=/home/azureuser/julia-1.12.6/bin/julia
mkdir -p logs
echo "PID $$ $(date -u)" > logs/medir_pid.txt
( $J -t 8 S_busca.jl logs/ctl2_h_16_sbm3.log h 16 2000 8 sbm3 7000
  $J -t 8 S_busca.jl logs/ctl2_h_20_sbm3.log h 20 2000 8 sbm3 7000 ) &
( for n in 24 28 32; do $J -t 8 S_busca.jl logs/med_h1s2_$n.log h1s2 $n 2000 8; done
  $J -t 8 S_busca.jl logs/med_Fs1_24.log Fs1 24 2000 8 ) &
( for n in 24 28 32; do $J -t 8 S_busca.jl logs/med_Fs2_$n.log Fs2 $n 2000 8; done
  for n in 28 32; do $J -t 8 S_busca.jl logs/med_Fs1_$n.log Fs1 $n 2000 8; done ) &
wait
echo "MEDIR TERMINADO $(date -u)" >> logs/medir_pid.txt
