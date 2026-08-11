@echo off
cd /d D:\Apps\Teorema\codigo
set PY="C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe"
%PY% -u verificar_TD_leyk.py gnp 14  > resultados_funsearch\TD_leyk_gnp.log  2>&1
%PY% -u verificar_TD_leyk.py twin 14 > resultados_funsearch\TD_leyk_twin.log 2>&1
