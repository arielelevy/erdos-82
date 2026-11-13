#!/bin/bash
# Frente S -- certifica por CP-SAT (modo decision) el mejor testigo de cada log de medicion pedido.
#   ./S_certificar.sh <etiqueta> <que: hF | F> <log1> [<log2> ...]
# h = h1 cuando spread = 2 (D = 1). 8 workers, 900 s por solve; un UNKNOWN descarta.
cd "$(dirname "$0")"
PYV=/home/azureuser/venv/bin/python
tag=$1; que=$2; shift 2
mkdir -p datos
$PYV S_extrae.py datos/inst_$tag.txt "$@"
$PYV T_certifica.py datos/inst_$tag.txt datos/cert_$tag.csv 900 8 $que > logs/cert_$tag.log 2>&1
echo "CERT $tag TERMINADA $(date -u)" >> logs/cert_$tag.log
