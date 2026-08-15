#!/bin/bash
# Suite del 2026-08-15 a escala, para la VM erdos (16 cores, 31 GB).
# Corre las verificaciones del dia con m grandes, secuencial, logs en out/.
set -u
cd "$(dirname "$0")"
export PATH="$HOME/.juliaup/bin:$PATH"
mkdir -p out
J="julia"

run() {
  name="$1"; shift
  echo "=== $name : $(date -u +%H:%M:%S) ===" | tee -a out/suite_0815.log
  $J "$@" > "out/${name}.log" 2>&1
  echo "--- fin $name ($?) $(date -u +%H:%M:%S)" | tee -a out/suite_0815.log
}

run bkw_k6          smooth_bkw_lema.jl 6
run rebanado_4096   rebanado_l2_test.jl 4096
run ebarbol_2048    eb_arbol_test.jl 2048
run e2_m96          smooth_e2_test.jl 96
run floor_8192      pase_limpio_floor.jl 8192
run hbar_espectral  hbar_espectral_test.jl
run hcola_moment    hcola_induccion_test.jl
echo "=== SUITE COMPLETA $(date -u) ===" | tee -a out/suite_0815.log
