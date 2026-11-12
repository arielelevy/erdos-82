#!/bin/bash
# G2: corre en la VM erdos3.  (1,7) primero (el par pedido), despues los otros 35 pares con Delta <= 9.
cd ~/factory/codigo/factory_2026-11-11/G2
JL=~/julia-1.12.6/bin/julia
PY=~/venv/bin/python
mkdir -p filas
echo "== par pedido (1,7) sobre grafos_D8 =="
$JL -t 6 G2_filas.jl grafos_D8.txt 1 7 filas/filas_1_7.txt
$PY -u G2_lp.py 1 7 filas/filas_1_7.txt autor_dualD9/dualS_1_7.txt autor_E2_exacto_D9.log
echo "== generador Delta <= 9 =="
$PY -u G2_gen.py 9 grafos_D9.txt 13
echo "== los 36 pares, sobre grafos_D9 =="
for s in 2 3 4 5 6 7 8 9; do
  for d in 0 1 2 3 4 5 6 7; do
    if [ $((d + s)) -le 9 ]; then
      $JL -t 6 G2_filas.jl grafos_D9.txt $d $s filas/f9_${d}_${s}.txt
      $PY -u G2_lp.py $d $s filas/f9_${d}_${s}.txt autor_dualD9/dualS_${d}_${s}.txt autor_E2_exacto_D9.log
    fi
  done
done
echo G2_FIN
