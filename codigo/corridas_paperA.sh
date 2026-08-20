#!/bin/bash
# Corridas pre-LaTeX del paper A (gate 20/08): multi-semilla + m32 extendido + spread1 adversarial
cd /d/Apps/Teorema/codigo
PY="/c/Users/ArielLevy/AppData/Local/Microsoft/WindowsApps/python3.13.exe"
export PYTHONIOENCODING=utf-8

echo "== (b) m=32 seed 82: +150 pasos con procedencia =="
$PY adversarial_halving_resume.py --m 32 --pasos 150 --ilp-time 20 --prev-pasos 300

echo "== (a) multi-semilla halving =="
for m in 28 32 36; do
  for s in 7 19; do
    echo "-- m=$m seed=$s --"
    $PY adversarial_halving.py --m $m --pasos 300 --ilp-time 25 --seed $s \
        --out "resultados_funsearch/adversarial_halving_m${m}_s${s}.json"
  done
done

echo "== (c) F adversarial sobre spread 1 (decide gamma) =="
$PY adversarial_spread1.py --m 36 --pasos 150 --ilp-time 45
$PY adversarial_spread1.py --m 40 --pasos 120 --ilp-time 60

echo "== FIN =="
