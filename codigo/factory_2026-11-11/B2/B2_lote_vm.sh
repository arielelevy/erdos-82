#!/bin/bash
# Corre en serie un lote en la VM: cada linea "<log> <script.jl> <args>", con -t HILOS, desde un snapshot del codigo.
# Uso: setsid nohup bash B2_lote_vm.sh <lote.txt> <hilos> > logs/<lote>.out 2>&1 &
cd "$(dirname "$0")"; lote=$1; hilos=${2:-2}; snap=$HOME/B2_snap_$(basename $lote .txt); mkdir -p $snap logs; cp *.jl $snap/
echo "$$ $lote" >> logs/pids_vm.txt
while read -r log scr args; do
  [ -z "$log" ] && continue
  ~/julia-1.12.6/bin/julia -t $hilos $snap/$scr $args > logs/$log.log 2> logs/$log.log.err
  echo "fin $log $(date +%T)"
done < $lote
echo LOTE_TERMINADO
