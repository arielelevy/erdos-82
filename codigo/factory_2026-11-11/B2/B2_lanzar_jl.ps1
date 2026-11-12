# Lanza desacoplado un lote de corridas Julia del frente B2, en serie, con -t HILOS, desde un snapshot inmutable.
# Cada linea del lote: "<nombre_log> <script.jl> <args>"  (si el segundo campo no termina en .jl se usa B2_adv.jl).
# Uso: pwsh B2_lanzar_jl.ps1 <lote.txt> [hilos]
param([string]$lote, [int]$hilos = 4)
$jl = "C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe"
$src = "D:\Apps\Teorema\codigo\factory_2026-11-11\B2"
$tag = [IO.Path]::GetFileNameWithoutExtension($lote)
$snap = Join-Path $env:TEMP ("B2_snapjl_" + $tag)
New-Item -ItemType Directory -Force $snap | Out-Null
Copy-Item (Join-Path $src "*.jl") $snap -Force
$cmds = @()
foreach ($l in Get-Content (Join-Path $src $lote)) {
    if ($l.Trim() -eq "") { continue }
    $p = $l.Trim() -split "\s+", 3
    $out = Join-Path $src ("logs\" + $p[0] + ".log")
    if ($p[1].EndsWith(".jl")) { $scr = $p[1]; $a = $p[2] } else { $scr = "B2_adv.jl"; $a = $p[1] + " " + $p[2] }
    $cmds += "& `"$jl`" -t $hilos `"$snap\$scr`" $a > `"$out`" 2> `"$out.err`""
}
$runner = Join-Path $snap "run.ps1"
$cmds -join "`n" | Set-Content $runner
$p = Start-Process -FilePath "pwsh" -ArgumentList @("-NoProfile", "-File", $runner) -WindowStyle Hidden -PassThru
"$($p.Id) lote $tag" | Add-Content (Join-Path $src "logs\pids.txt")
Write-Output "PID $($p.Id) lote $tag ($($cmds.Count) corridas)"
