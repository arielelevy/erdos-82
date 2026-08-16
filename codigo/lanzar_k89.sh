#!/bin/bash
# Extiende la tabla de tendencia mas alla de k=7: lg=22 -> k=8, lg=24 -> k=9.
cd "$HOME/vm_bundle" || exit 1
J="$HOME/.juliaup/bin/julia"
mkdir -p "$HOME/vara2"

lanzar () {
  host="$1"; lg="$2"; etq="$3"; modo="$4"
  log="$HOME/vara2/${host}_${etq}_${modo}.log"
  setsid nohup "$J" sigma_celda.jl "$host" "--$modo" "--celda=$lg" > "$log" 2>&1 < /dev/null &
  echo "lanzado: $host $etq (lg=$lg, $modo) -> $log"
}

lanzar gnp    22 k8 bestia
lanzar spread 22 k8 bestia
lanzar twin   22 k8 bestia
lanzar gnp    24 k9 bestia

sleep 25
echo "--- celda=22/24 vivos: $(pgrep -f 'sigma[_]celda' -a | grep -c 'celda=2[24]') ---"
echo "--- total sigma:      $(pgrep -c -f 'sigma[_]celda') ---"
echo "--- load:             $(cut -d' ' -f1 /proc/loadavg) / $(nproc) cores ---"
