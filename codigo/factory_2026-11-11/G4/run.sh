#!/bin/bash
# G4: lanzador. Total <= 4 hilos: exh (2) + fam (1) + sa (1).
cd ~/factory/codigo/factory_2026-11-11/G4
J=~/julia-1.12.6/bin/julia
(
  $J -t 2 g4_exh.jl lab 7 > resultados/lab7.log 2>&1
  for M in 7 8 9 10; do $J -t 2 g4_exh.jl can $M > resultados/can$M.log 2>&1; done
  echo FIN_EXH > resultados/exh.done
) &
$J -t 1 g4_rand.jl fam 20261111 > resultados/fam.log 2>&1 &
$J -t 1 g4_rand.jl sa 82 > resultados/sa.log 2>&1 &
wait
echo FIN_TODO > resultados/todo.done
