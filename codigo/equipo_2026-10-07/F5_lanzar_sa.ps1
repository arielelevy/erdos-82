# F5_lanzar_sa.ps1 — lanza desacopladas las tres SA (F exacto, lexicografico (F, N_F)) desde las bases DM de O2.
# uso: powershell -File F5_lanzar_sa.ps1 ; imprime PIDs. F5, tanda 2.
$JL   = 'C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe'
$SNAP = 'C:\Users\ARIELL~1\AppData\Local\Temp\claude\D--Apps-Teorema\7130289e-1527-4ee6-b392-7b0e2fc05b30\scratchpad\snapF5'
$OUT  = 'D:\Apps\Teorema\codigo\equipo_2026-10-07\O2_extremales\tanda2'
$B    = 'D:\Apps\Teorema\codigo\equipo_2026-10-07\O2_extremales\fibra_esc'
$cfgs = @(
  @{n=32; pasos=40000; base='G_base_DM_n32_s4_F10'},
  @{n=40; pasos=12000; base='G_base_DM_n40_s4_F11'},
  @{n=48; pasos=3500;  base='G_base_DM_n48_s5_F12'}
)
foreach ($c in $cfgs) {
  $init = 'file:' + $B + '\' + $c.base + '.edgelist'
  $p = Start-Process -FilePath $JL -ArgumentList @("$SNAP\F5_sa.jl", "$($c.n)", '5', "$($c.pasos)", $init, 'sa') `
       -WorkingDirectory $SNAP -WindowStyle Hidden -PassThru `
       -RedirectStandardOutput "$OUT\F5sa_n$($c.n).out" -RedirectStandardError "$OUT\F5sa_n$($c.n).err"
  Write-Output ("PID n=" + $c.n + ": " + $p.Id)
}
