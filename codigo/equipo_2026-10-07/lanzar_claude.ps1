# Lanza O1, O2 (Claude Code CLI, Opus 5.5) desacoplados, con logs. Autorizado por Ariel 2026-10-07.
$repo = 'D:\Apps\Teorema'
$dir  = "$repo\documentos\equipo_2026-10-07"
$logs = "$repo\codigo\equipo_2026-10-07\logs"
$claude = 'C:\Users\ArielLevy\.local\bin\claude.exe'
foreach ($id in 'O1','O2') {
  $p = Start-Process -FilePath $claude -WorkingDirectory $repo -WindowStyle Hidden -PassThru `
    -ArgumentList @('-p','--model','claude-opus-5-5','--permission-mode','bypassPermissions','--name',"equipo-$id",'--output-format','text') `
    -RedirectStandardInput "$dir\prompt_$id.md" -RedirectStandardOutput "$logs\$id.out.log" -RedirectStandardError "$logs\$id.err.log"
  "$id=$($p.Id)" | Add-Content "$logs\pids.txt"
  "$id lanzado, PID $($p.Id)"
}
