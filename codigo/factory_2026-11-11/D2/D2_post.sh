#!/bin/bash
# Frente D2 -- posproceso en la VM: tablas (Julia) + certificacion por CP-SAT (decision) + tablas finales.
#   bash D2_post.sh [workers]     (desde ~/factory/codigo/factory_2026-11-11/D2)
# Reanudable: D2_certifica.py saltea los id ya escritos. Procesa datos/ (presupuesto base) y datos/x10/.
JL=~/julia-1.12.6/bin/julia
PY=~/venv/bin/python
W=${1:-8}
D=../D/datos
rm -f logs/post.done
for dir in datos datos/x10; do
  tag=$(echo $dir | tr / _)
  $JL D2_tabla.jl $dir > logs/tabla1_$tag.out 2>&1
  # candidatos (minimos por spread exacto, clases H y C): h, F, F^{<=1}
  $PY D2_certifica.py $dir/candidatos.inst $dir/cert_candidatos.csv 600 $W hF1 > logs/cert_candidatos_$tag.out 2>&1
  # minimizadores de F de las corridas de solo-F: F y F^{<=1}
  $PY D2_certifica.py $dir/fmin.inst $dir/cert_fmin.csv 600 $W F1 > logs/cert_fmin_$tag.out 2>&1
done
$JL D2_tabla.jl datos $D > logs/tabla2_datos.out 2>&1
$JL D2_tabla.jl datos/x10 > logs/tabla2_datos_x10.out 2>&1
echo TERMINADO > logs/post.done
