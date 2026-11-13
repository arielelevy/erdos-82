#!/bin/bash
# Frente G -- certificacion por CP-SAT en modo decision (T_certifica.py, instrumento independiente del B&B)
# de las instancias con valor de B&B (m <= 40 y Paley q <= 41). Un UNKNOWN descarta el punto.
# Dos procesos x 4 workers = 8 hilos: ds2 (h1 y F) y el resto (F). Instancias deduplicadas por id.
cd "$(dirname "$0")"
PYV=/home/azureuser/venv/bin/python
TL=${1:-600}
echo "PID $$ $(date -u) TL=$TL" > logs/cert_pid.txt
cat datos/inst_ds2.txt | awk '$4 > 0 && !s[$1]++' > datos/inst_chico_ds2.txt
cat datos/inst_ds1.txt datos/inst_rm1.txt datos/inst_gnp.txt datos/inst_pal1.txt | awk '$4 > 0 && !s[$1]++' > datos/inst_chico_resto.txt
$PYV T_certifica.py datos/inst_chico_ds2.txt datos/cert_chico_ds2.csv $TL 4 hF > logs/cert_chico_ds2.log 2>&1 &
$PYV T_certifica.py datos/inst_chico_resto.txt datos/cert_chico_resto.csv $TL 4 F > logs/cert_chico_resto.log 2>&1 &
wait
echo "CERT TERMINADA $(date -u)" >> logs/cert_pid.txt
