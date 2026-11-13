#!/bin/bash
# Frente S -- control de poder, fijado ANTES de medir (ver S/INFORME.md §1).
# Criterio: pasa (modo, n) si >= 2 de 8 semillas (2 por familia gnp, sbm, circ, rc) alcanzan el objetivo.
# Objetivos: h n=16 -> 8, n=20 -> 10 (Q_t); h1s2 n=10 -> 6, n=11 -> 7; Fs2 n=10 -> 4, n=11 -> 5 (exhaustivo T);
#            Fs1 n=10 -> 5 (censo exacto de D). Extra: h n=16,20 sembrando solo desde G(n,1/2).
# 24 hilos en total: tres colas de 8 hilos.
cd "$(dirname "$0")"
J=/home/azureuser/julia-1.12.6/bin/julia
mkdir -p logs
echo "PID $$ $(date -u)" > logs/control_pid.txt
( $J -t 8 S_busca.jl logs/ctl_h_16.log h 16 2000 8
  $J -t 8 S_busca.jl logs/ctl_h_20.log h 20 2000 8 ) &
( $J -t 8 S_busca.jl logs/ctl_h1s2_10.log h1s2 10 2000 8
  $J -t 8 S_busca.jl logs/ctl_h1s2_11.log h1s2 11 2000 8
  $J -t 8 S_busca.jl logs/ctl_Fs2_10.log Fs2 10 2000 8
  $J -t 8 S_busca.jl logs/ctl_Fs2_11.log Fs2 11 2000 8
  $J -t 8 S_busca.jl logs/ctl_Fs1_10.log Fs1 10 2000 8 ) &
( $J -t 8 S_busca.jl logs/ctl_h_16_gnp.log h 16 2000 8 gnp 5000
  $J -t 8 S_busca.jl logs/ctl_h_20_gnp.log h 20 2000 8 gnp 5000 ) &
wait
echo "CONTROL TERMINADO $(date -u)" >> logs/control_pid.txt
