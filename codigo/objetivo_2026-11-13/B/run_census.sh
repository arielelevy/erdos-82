#!/bin/sh
# erdos3 only. Each regular pipeline has a generator and an enumerator (2 processes).
set -eu
cd /home/azureuser/objetivo_2026-11-13/B
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p results
trap 'code=$?; printf "%s\n" "$code" > results/driver.exit' EXIT
date -u +%FT%TZ > results/started.txt
printf '%s\n' sample_14_6 > results/phase.txt
/home/azureuser/venv/bin/python -u census.py regular --min-order 14 --max-order 14 --degree 6 --include-14-6 --modulus 2400 --sample-shards 24 --workers 12 --geng /usr/bin/nauty-geng --output results/sample_14_6 > results/sample.log 2>&1
/home/azureuser/venv/bin/python estimate.py results/sample_14_6/summary.json > results/estimate.json
cat results/estimate.json
printf '%s\n' circulants > results/phase.txt
set +e
/home/azureuser/venv/bin/python -u census.py circulants --workers 24 --max-prime 31 --limit 30 --output results/circulants > results/circulants.log 2>&1
circulants_status=$?
set -e
printf '%s\n' "$circulants_status" > results/circulants.exit
printf '%s\n' regular > results/phase.txt
if grep -q '"run_optional_cell": true' results/estimate.json; then
    /home/azureuser/venv/bin/python -u census.py regular --workers 12 --geng /usr/bin/nauty-geng --include-14-6 --output results/regular > results/regular.log 2>&1
else
    /home/azureuser/venv/bin/python -u census.py regular --workers 12 --geng /usr/bin/nauty-geng --output results/regular > results/regular.log 2>&1
fi
/home/azureuser/venv/bin/python export_evidence.py results > results/export.json
date -u +%FT%TZ > results/finished.txt
printf '%s\n' finished > results/phase.txt
cat results/export.json
exit "$circulants_status"
