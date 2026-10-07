#!/bin/bash
# cadena de crecimiento: desde un edgelist de n0, sube de a un vertice con SA. uso: O2_cadena.sh archivo n0 n1 seed pasos
J="/c/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
f=$1; n0=$2; n1=$3; s=$4; p=$5
for ((n=n0+1; n<=n1; n++)); do
  out=$($J O2_sa.jl $n $s $p "file:$f" | tail -1)
  echo "$out"
  f=$(echo "$out" | sed 's/.*-> //' | tr -d '\r')
done
