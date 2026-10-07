"""Modelo después del filtro4: perfiles internos y F literal; control apareado."""
import json
import random
from pathlib import Path
from C1_filtro_modular import cores, exact_F, phi

def main():
    results = []
    for n in (8,10,12):
        for seed in range(32):
            rng = random.Random(8230000+100*n+seed)
            blocks = {"aditivo":[0]*n,"gnp":[0]*n}
            for u in range(n):
                for v in range(u+1,n):
                    draw = rng.randrange(8*n)
                    for name,threshold in (("aditivo",2*n+2*u+2*v+2),("gnp",4*n)):
                        if draw < threshold:
                            blocks[name][u] |= 1 << v
                            blocks[name][v] |= 1 << u
            for name,rows in blocks.items():
                rows = tuple(rows)
                quotients = cores(rows)
                results.append({"n":n,"seed":seed,"model":name,"rows":rows,
                                "F":exact_F(rows),"phi":str(phi(rows)),
                                "phi_float":float(phi(rows)),
                                "largest_prime_quotient":max(map(len,quotients),default=0)})
        for name in ("aditivo","gnp"):
            group = [x for x in results if x["n"] == n and x["model"] == name]
            high = [x for x in group if x["phi_float"] >= .5]
            low = [x for x in group if x["phi_float"] < .5]
            print(json.dumps({"n":n,"model":name,"mean_F":sum(x["F"] for x in group)/32,
                              "phi_ge_half":len(high),"F_high":sum(x["F"] for x in high)/len(high) if high else None,
                              "F_low":sum(x["F"] for x in low)/len(low) if low else None,
                              "max_phi":max(x["phi_float"] for x in group)}),flush=True)
    out = Path("codigo/equipo_2026-10-07/C1_ronda2_resultados/modular_aditivo.json")
    out.write_text(json.dumps({"threshold":"1/2","paired_samples":96,"graphs":results},indent=2),encoding="utf-8")
    print("192 graphs exact F and literal prime quotients; no asymptotic conclusion.")

if __name__ == "__main__": main()
