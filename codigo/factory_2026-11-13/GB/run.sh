#!/bin/bash
cd ~/factory/codigo/factory_2026-11-13/GB
J=~/julia-1.12.6/bin/julia
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
( $J -t 10 gb_n1.jl > n1.log 2>&1; echo FIN >> n1.log ) &
( $J -t 10 gb_g4s.jl exh 8 > g4s_exh.log 2>&1; $J -t 10 gb_g4s.jl rand > g4s_rand.log 2>&1; $J -t 10 gb_banda.jl > banda.log 2>&1; echo FIN >> banda.log ) &
( ~/venv/bin/python -u gb_lp.py > lp.log 2>&1; echo FIN >> lp.log ) &
wait
echo TODO_FIN > done.flag
