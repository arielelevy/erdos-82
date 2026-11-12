# Lanza un script Python del frente B2 desacoplado, desde un snapshot inmutable, con salida incremental.
# Uso: pwsh B2_lanzar.ps1 <script.py> <nombre_log> <args...>
param([string]$script, [string]$log, [Parameter(ValueFromRemainingArguments = $true)][string[]]$resto)
$py = "C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe"
$src = "D:\Apps\Teorema\codigo\factory_2026-11-11\B2"
$snap = Join-Path $env:TEMP ("B2_snap_" + $log)
New-Item -ItemType Directory -Force $snap | Out-Null
Copy-Item (Join-Path $src "*.py") $snap -Force
New-Item -ItemType Directory -Force (Join-Path $src "logs") | Out-Null
$out = Join-Path $src ("logs\" + $log + ".log")
$env:PYTHONIOENCODING = "utf-8"; $env:OMP_NUM_THREADS = "1"; $env:OPENBLAS_NUM_THREADS = "1"; $env:MKL_NUM_THREADS = "1"
$p = Start-Process -FilePath $py -ArgumentList (@("-u", (Join-Path $snap $script)) + $resto) -WorkingDirectory $snap `
    -WindowStyle Hidden -RedirectStandardOutput $out -RedirectStandardError ($out + ".err") -PassThru
"$($p.Id) $log" | Add-Content (Join-Path $src "logs\pids.txt")
Write-Output "PID $($p.Id) -> $out"
