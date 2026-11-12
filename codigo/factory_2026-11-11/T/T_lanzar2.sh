#!/bin/bash
# Frente T -- etapa 2 (8 hilos, secuencial): controles de poder contra el exhaustivo, particion,
# lineas de base (R = tres clases al azar, B = dos clases de grado al azar), solo-F a otra densidad y a n = 28.
cd ~/factory/codigo/factory_2026-11-11/T
J=~/julia-1.12.6/bin/julia
mkdir -p snap2 && cp T_sa.jl D2_lib.jl T_exh.jl T_particion.jl censo_lib.jl snap2/
# (a) control de poder: el recocido debe reencontrar el minimo exhaustivo (n=10: h1=6, 6 grafos de 438 mil;
#     n=11: h1=7; con F<=5 a n=10: 7; con F<=5 a n=11: 7; con F<=4 a n=10: 7)
$J -t 8 snap2/T_sa.jl logs/ctl_C.log C 2000 1-8 10,11 0 0.5
$J -t 8 snap2/T_sa.jl logs/ctl_H10.log H 2000 1-8 10 4,5 0.5
$J -t 8 snap2/T_sa.jl logs/ctl_H11.log H 2000 1-8 11 5 0.5
$J -t 8 snap2/T_sa.jl logs/ctl_F.log F 300 1-8 10,11 0 0.5
echo a-listo
# (b) particion en dos partes de spread <= 1, exhaustivo n <= 11
$J -t 8 snap2/T_particion.jl 11 > logs/particion.log 2>&1
echo b-listo
# (c) lineas de base
$J -t 8 snap2/T_sa.jl logs/base_R.log R 1 1-24 12,16,20,24,28 0 0.5
$J -t 8 snap2/T_sa.jl logs/base_B.log B 1 1-24 12,16,20,24,28,32 0 0
echo c-listo
# (d) solo-F a densidad 0.3 (por complemento cubre 0.7)
$J -t 8 snap2/T_sa.jl logs/F_p30.log F 300 1-8 12,16,20 0 0.3
echo d-listo
# (e) solo-F a n = 28 (presupuesto menor: 60 pasos por arista; se declara)
$J -t 8 snap2/T_sa.jl logs/F_n28.log F 60 1-8 28 0 0.5
echo LISTO2
