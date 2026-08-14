#!/bin/bash
# Bundle P1 para la VM (erdos2, 80 cores). 2026-08-14.
# Instala Julia si falta y corre las tres piezas pesadas, con logs y guardado incremental.
set -u
cd "$(dirname "$0")"
if ! command -v julia >/dev/null 2>&1; then
  curl -fsSL https://install.julialang.org | sh -s -- --yes
  export PATH="$HOME/.juliaup/bin:$PATH"
fi
J="julia"
mkdir -p out
# (1) exactos k=23..26 (la serie exacta mas alla de la PC; BigInt, un thread por k basta
#     pero el ngraf memoiza mejor en secuencia: correr en UN proceso)
nohup $J p1_puro_seq.jl 23 26 > out/p1_seq_vm.log 2>&1 &
# (2) la tasa del modelo a k enorme (DFT; clava la ley polinomial y el punto de cruce)
nohup $J --threads=40 p1_rho.jl dft 100,120,150,200 > out/p1_rho_vm.log 2>&1 &
# (3) la ultima celda de la curva de (TD): gnp titan k=7 (ncomp 8000)
nohup $J --threads=8 sigma_celda.jl gnp --titan --celda=20 > out/sigma_titan_k7.log 2>&1 &
echo "lanzados: p1_seq (k=23..26), p1_rho dft (k=100..200), sigma titan k=7"
echo "logs en ./out/ — bajarlos con scp UNO POR UNO antes de apagar la VM"
