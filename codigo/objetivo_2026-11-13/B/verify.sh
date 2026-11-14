#!/bin/sh
# Remote-only verification. Output is kept short enough for Azure Run Command.
set -eu
trap 'code=$?; echo B_Q0_EXIT=$code' EXIT
cd /home/azureuser/objetivo_2026-11-13/B
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum q0_enum.cpp census.py test_q0.py summarize.py
./q0_enum --self-test
/home/azureuser/venv/bin/python test_q0.py /usr/bin/nauty-geng
/home/azureuser/venv/bin/python summarize.py results
sha256sum results/DELIVERABLE.json.gz
