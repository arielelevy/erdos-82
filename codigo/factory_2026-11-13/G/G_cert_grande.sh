#!/bin/bash
# Frente G -- certificacion CP-SAT de las instancias grandes (m = 48, 56, 64 y Paley 53, 61), ordenadas por m.
# Reinicio de las 16:58 UTC (la primera tanda arranco por m = 56 y no dejaba progreso). 4 x 4 workers.
cd "$(dirname "$0")"
PYV=/home/azureuser/venv/bin/python
for f in ds1 ds2 gnp rm1; do
  que=F; [ $f = ds2 ] && que=hF
  $PYV T_certifica.py datos/inst_grande_$f.txt datos/cert_grande_$f.csv 1800 4 $que > logs/cert_grande_$f.log 2>&1 &
done
wait
echo "CERT GRANDE TERMINADA $(date -u)" >> logs/tanda2_pid.txt
