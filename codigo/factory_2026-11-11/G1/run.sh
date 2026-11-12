#!/bin/bash
J=~/julia-1.12.6/bin/julia
~/venv/bin/python g1_arit.py > resultados/arit.log 2>&1
$J -t 1 g1_tplus.jl > resultados/tplus.log 2>&1
$J -t 2 g1_vacio.jl > resultados/vacio.log 2>&1
$J -t 4 g1_hr.jl > resultados/hr.log 2>&1
echo FIN > resultados/FIN
