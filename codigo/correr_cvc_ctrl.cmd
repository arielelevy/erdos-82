@echo off
cd /d D:\Apps\Teorema\codigo
set PY="C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe"
%PY% -u ctrl_cvc.py > resultados_funsearch\CVc_ctrl.log 2>&1
