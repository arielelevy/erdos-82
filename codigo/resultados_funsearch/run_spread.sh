#!/bin/sh
J="C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
cd "D:/Apps/Teorema/codigo"
for c in 12 14 16 18 20; do
  echo "=== celda $c ==="
  "$J" sigma_celda.jl spread --rapido --celda=$c
done
