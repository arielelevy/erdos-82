#!/bin/bash
JL=~/julia-1.12.6/bin/julia
cd ~/factory/codigo/factory_2026-11-11/D2
D2_ESTR=ABCQ $JL -t 16 snap4/D2_recocido.jl datos/recocido_main_n24.log 1500 6 24 HC > logs/recocido_main_n24.out 2>&1
D2_ESTR=Z $JL -t 16 snap4/D2_recocido.jl datos/recocido_ctrlZ.log 1500 6 12,16,20,24 C > logs/recocido_ctrlZ.out 2>&1
for k in 1 2 4 8; do
  D2_ESTR=Z D2_PLANT=$k $JL -t 16 snap4/D2_recocido.jl datos/poder/plantado_k$k.log 1500 6 12,16,20,24 C > logs/plantado_k$k.out 2>&1
done
echo TERMINADO > logs/cadena_main.done
