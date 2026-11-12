# F5_lanzar_rep.ps1 — lanza desacoplada una réplica de (★). uso: powershell -File F5_lanzar_rep.ps1 <base.edgelist> <cap> <etq> [A] [Pmax]
param([string]$base, [int]$cap, [string]$etq, [int]$A = 400, [int]$Pmax = 3000000)
$JL   = 'C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe'
$SNAP = 'C:\Users\ARIELL~1\AppData\Local\Temp\claude\D--Apps-Teorema\7130289e-1527-4ee6-b392-7b0e2fc05b30\scratchpad\snapF5'
$OUT  = 'D:\Apps\Teorema\codigo\equipo_2026-10-07\O2_extremales\tanda2\rep'
New-Item -ItemType Directory -Force $OUT | Out-Null
$p = Start-Process -FilePath $JL -ArgumentList @("$SNAP\F5_fibra_rep.jl", $base, "$cap", "$A", "$Pmax", '11,12,13', '1,-1', $etq) `
     -WorkingDirectory $SNAP -WindowStyle Hidden -PassThru `
     -RedirectStandardOutput "$OUT\rep_$etq.jsonl" -RedirectStandardError "$OUT\rep_$etq.err"
Write-Output ("PID rep " + $etq + ": " + $p.Id)
