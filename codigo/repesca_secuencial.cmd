@echo off
REM Corre los puntos pendientes de la grilla UNO POR VEZ (workers=3 cada uno).
REM Espera primero a que termine el repesca ya en curso (PID en %1) y despues
REM encadena idx=98 y idx=99. Sidecars por punto: repesca_punto_<idx>.json.
REM Uso:  repesca_secuencial.cmd <PID_a_esperar>
cd /d D:\Apps\Teorema\codigo
set PY="C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe"
set JSON=resultados_funsearch/transicion_heterogeneidad.json
set LOG=resultados_funsearch\repesca_secuencial.log

echo [%DATE% %TIME%] esperando al PID %1 (repesca idx=96)> %LOG%
:wait
tasklist /FI "PID eq %1" 2>nul | find "%1" >nul
if not errorlevel 1 (
  ping -n 61 127.0.0.1 >nul
  goto wait
)
echo [%DATE% %TIME%] PID %1 termino; arranca idx=98>> %LOG%
%PY% -u repesca_punto.py %JSON% --idx 98 --workers 3 > resultados_funsearch\repesca_p98.log 2> resultados_funsearch\repesca_p98.err
echo [%DATE% %TIME%] idx=98 listo; arranca idx=99>> %LOG%
%PY% -u repesca_punto.py %JSON% --idx 99 --workers 3 > resultados_funsearch\repesca_p99.log 2> resultados_funsearch\repesca_p99.err
echo [%DATE% %TIME%] idx=99 listo; cadena terminada>> %LOG%
