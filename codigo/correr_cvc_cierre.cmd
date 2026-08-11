@echo off
cd /d D:\Apps\Teorema\codigo
set PY="C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe"
%PY% -u verificar_CVc_cierre.py > resultados_funsearch\CVc_cierre.log 2>&1
