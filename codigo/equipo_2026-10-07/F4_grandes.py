"""F4: los cuatro selectores sobre hosts mas grandes (n=24..48) de O2/F5, sobre el cociente primo maximo.
Uso: python -I -X utf8 F4_grandes.py <edgelists...>   (n = max indice + 1). rho_opt con CP-SAT, timeout 150 s, 3 hilos."""
import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from F4_selector_primo import prime_quotients, c3_stats, lp_affine, lp_free, band, opt_int
def read_any(path):
    edges=[]
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        s=line.strip()
        if not s or s.startswith("#"): continue
        u,v=map(int,s.split()); edges.append((u,v))
    n=max(max(e) for e in edges)+1
    rows=[0]*n
    for u,v in edges: rows[u]|=1<<v; rows[v]|=1<<u
    return rows
for path in sys.argv[1:]:
    t0=time.time(); rows=read_any(path); n=len(rows)
    qs=prime_quotients(rows); qrows,w=max(qs,key=lambda t:len(t[0])); q=len(qrows)
    d=[bin(r).count("1") for r in qrows]; s=max(d)-min(d); half=s//2
    st=c3_stats(qrows)
    out={"archivo":Path(path).name,"n":n,"q":q,"s":s,"lambda":float(st["lambda"]),"R":float(st["R"]),
         "Sigma_sym":float(st["Sigma_sym"]),"rho_aff":lp_affine(qrows,s,s/2),"rho_LP":lp_free(qrows,s,s/2)}
    b,bw=band(qrows,half); out["rho_band"]=float(b); out["ventana"]=bw
    o=opt_int(qrows,half,timeout=150.0,workers=3); out["rho_opt"]=None if o is None else float(o)
    out["seg"]=round(time.time()-t0,1)
    print(json.dumps(out),flush=True)
