# Lanza los 5 CLIs del equipo 2026-10-07 desacoplados (Start-Process), con logs.
$repo = 'D:\Apps\Teorema'
$dir  = "$repo\documentos\equipo_2026-10-07"
$logs = "$repo\codigo\equipo_2026-10-07\logs"
New-Item -ItemType Directory -Force $logs | Out-Null
$codex  = 'C:\Users\ArielLevy\AppData\Local\Programs\OpenAI\Codex\bin\codex.exe'
$claude = 'C:\Users\ArielLevy\.local\bin\claude.exe'
$pids = @{}
foreach ($id in 'C1','C2','C3') {
  $p = Start-Process -FilePath $codex -WorkingDirectory $repo -WindowStyle Hidden -PassThru `
    -ArgumentList @('exec','-m','gpt-6.1-sol','-c','model_reasoning_effort="high"','-s','workspace-write','-C',$repo,'-o',"$logs\$id.final.md",'-') `
    -RedirectStandardInput "$dir\prompt_$id.md" -RedirectStandardOutput "$logs\$id.out.log" -RedirectStandardError "$logs\$id.err.log"
  $pids[$id] = $p.Id
}
foreach ($id in 'O1','O2') {
  $p = Start-Process -FilePath $claude -WorkingDirectory $repo -WindowStyle Hidden -PassThru `
    -ArgumentList @('-p','--model','claude-opus-5-5','--permission-mode','bypassPermissions','--name',"equipo-$id",'--output-format','text') `
    -RedirectStandardInput "$dir\prompt_$id.md" -RedirectStandardOutput "$logs\$id.out.log" -RedirectStandardError "$logs\$id.err.log"
  $pids[$id] = $p.Id
}
$pids.GetEnumerator() | ForEach-Object { "$($_.Key)=$($_.Value)" } | Set-Content "$logs\pids.txt"
Get-Content "$logs\pids.txt"
