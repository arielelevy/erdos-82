#!/bin/sh
# Remote-only verification. Output is kept short enough for Azure Run Command.
set -eu
cd /home/azureuser/objetivo_2026-11-13/B
# SOURCE_CHECK
work=$(mktemp -d /tmp/q0-qa.XXXXXXXX)
trap 'code=$?; rm -rf -- "$work"; echo B_Q0_EXIT=$code' EXIT
cp q0_enum.cpp census.py test_q0.py summarize.py "$work/"
ln -s /home/azureuser/objetivo_2026-11-13/B/results "$work/results"
cd "$work"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum q0_enum.cpp census.py test_q0.py summarize.py
g++ -std=c++20 -O3 -Wall -Wextra -Werror q0_enum.cpp -o q0_enum
./q0_enum --self-test
/home/azureuser/venv/bin/python test_q0.py /usr/bin/nauty-geng
/home/azureuser/venv/bin/python summarize.py results
sha256sum results/DELIVERABLE.json.gz
