@echo off
cd /d D:\Apps\Teorema\codigo
set PY="C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe"
%PY% -u verificar_CVc.py > resultados_funsearch\CVc.log 2>&1
