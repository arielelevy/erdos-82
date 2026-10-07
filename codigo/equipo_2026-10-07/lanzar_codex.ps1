# Lanza C1, C2, C3 (Codex gpt-6.1-sol, sandbox workspace-write) desacoplados, con logs.
$repo = 'D:\Apps\Teorema'
$dir  = "$repo\documentos\equipo_2026-10-07"
$logs = "$repo\codigo\equipo_2026-10-07\logs"
New-Item -ItemType Directory -Force $logs | Out-Null
$codex = 'C:\Users\ArielLevy\AppData\Local\Programs\OpenAI\Codex\bin\codex.exe'
foreach ($id in 'C1','C2','C3') {
  $p = Start-Process -FilePath $codex -WorkingDirectory $repo -WindowStyle Hidden -PassThru `
    -ArgumentList @('exec','-m','gpt-6.1-sol','-c','model_reasoning_effort="high"','-s','workspace-write','-C',$repo,'-o',"$logs\$id.final.md",'-') `
    -RedirectStandardInput "$dir\prompt_$id.md" -RedirectStandardOutput "$logs\$id.out.log" -RedirectStandardError "$logs\$id.err.log"
  "$id=$($p.Id)" | Add-Content "$logs\pids.txt"
  "$id lanzado, PID $($p.Id)"
}
