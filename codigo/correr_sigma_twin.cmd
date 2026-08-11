@echo off
cd /d D:\Apps\Teorema\codigo
set PY="C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe"
%PY% -u verificar_TD_sigma_curva.py twin --rapido > resultados_funsearch\sigma_curva_twin.log 2>&1
