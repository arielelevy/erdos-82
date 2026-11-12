@echo off
cd /d D:\Apps\Teorema\codigo\equipo_2026-10-07
"C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe" F1_gate_modular.jl muestreo 8 1000000 82201 > D:\Apps\Teorema\codigo\equipo_2026-10-07\F1_resultados\m8.log 2>&1
"C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe" F1_gate_modular.jl muestreo 9 500000 82202 > D:\Apps\Teorema\codigo\equipo_2026-10-07\F1_resultados\m9.log 2>&1
"C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe" F1_gate_modular.jl muestreo 10 300000 82203 > D:\Apps\Teorema\codigo\equipo_2026-10-07\F1_resultados\m10.log 2>&1
"C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe" F1_gate_modular.jl muestreo 11 150000 82204 > D:\Apps\Teorema\codigo\equipo_2026-10-07\F1_resultados\m11.log 2>&1
