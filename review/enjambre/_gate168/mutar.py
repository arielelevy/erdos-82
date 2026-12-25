import subprocess
s=open('Obst39.lean').read().replace('namespace Gate39\n','namespace Gate39\nset_option maxRecDepth 20000\nset_option maxHeartbeats 4000000\n',1)
M={'M0_control':('namespace Gate39\n','namespace Gate39\n'),'M1_exp24':('C * C\' ≤ ε * log L ^ 25 := by','C * C\' ≤ ε * log L ^ 24 := by'),
'M2_tilt7':('6 * tol A L ≤ η * s := by','7 * tol A L ≤ η * s := by'),
'M3_count_sin_cuadrado':('k * tol A L * (C\' * log L) ^ 2 ≤ (ε * L) ^ 2 := by','k * tol A L * (C\' * log L) ^ 3 ≤ (ε * L) ^ 2 := by'),
'M4_ceiling7':('s * L * log L ^ 8 ≤ 8 * W ^ 2 := by','s * L * log L ^ 8 ≤ 7 * W ^ 2 := by'),
'M5_cutoff3':('C * C\' * log L ^ 2 ≤ ε * w ∨ w < 0 := by','C * C\' * log L ^ 3 ≤ ε * w ∨ w < 0 := by'),
'M6_sin_hcount':('(hcount : k * (1 + tol A L) ≤ s ^ 2)','(hcount : k * (1 + tol A L) ≤ s ^ 3)')}
for n,(a,b) in M.items():
    assert s.count(a)==1,(n,s.count(a))
    open(n+'.lean','w').write(s.replace(a,b))
    r=subprocess.run(['bash','../../factory/enjambre-vm-2026-12-23/lean_suelto.sh',n+'.lean'],capture_output=True,text=True)
    o=r.stdout+r.stderr
    print(n,'rc',r.returncode,[l[:110] for l in o.splitlines() if 'error' in l]); open(n+'.log','w').write(o)
