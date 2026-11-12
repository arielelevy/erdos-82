#!/bin/bash
cd ~/factory/codigo/factory_2026-11-11/A2
~/julia-1.12.6/bin/julia -t 4 A2_sustitucion.jl 24 > A2_sustitucion_24.log 2>&1
~/venv/bin/python A2_sust_cpsat.py A2_sust_cpsat.log 30 > A2_sust_cpsat.err 2>&1
~/venv/bin/python A2_hr_cpsat.py A2_hr_cpsat_vm.log 30 11 > A2_hr_cpsat.err 2>&1
echo FIN > A2_FIN
