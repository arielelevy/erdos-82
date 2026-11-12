#!/bin/bash
JL=~/julia-1.12.6/bin/julia
cd ~/factory/codigo/factory_2026-11-11/D2
while pgrep -f "datos/poder/n16_C_Z" > /dev/null; do sleep 5; done
D2_ESTR=ABCQ $JL -t 4 snap4/D2_recocido.jl datos/recocido_main.log 1500 6 12,16,20,24 HC > logs/recocido_main.out 2>&1
D2_ESTR=Z $JL -t 4 snap4/D2_recocido.jl datos/recocido_ctrlZ.log 1500 6 12,16,20,24 C > logs/recocido_ctrlZ.out 2>&1
for k in 1 2 4 8; do
  D2_ESTR=Z D2_PLANT=$k $JL -t 4 snap4/D2_recocido.jl datos/poder/plantado_k$k.log 1500 6 12,16,20,24 C > logs/plantado_k$k.out 2>&1
done
echo TERMINADO > logs/cadena_main.done
