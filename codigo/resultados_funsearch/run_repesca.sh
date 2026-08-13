#!/bin/sh
P="C:/Users/ArielLevy/AppData/Local/Microsoft/WindowsApps/python3.13.exe"
cd "D:/Apps/Teorema/codigo"
for i in 96 98 99; do
  "$P" -u repesca_concentrada.py resultados_funsearch/transicion_heterogeneidad.json --idx $i --workers 10
done
