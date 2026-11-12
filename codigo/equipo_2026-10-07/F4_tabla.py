import json
r=json.load(open("F4_resultados/selector_primo.json",encoding="utf-8"))
print("EXTREMALES (Q=G):")
print(f'{"archivo":34s} n  F  s  lambda   R     Sig_sym  rho_aff rho_LP rho_band rho_opt ventana')
for m in r["extremales"]:
    print(f'{m["archivo"]:34s} {m["n"]:2d} {m["F"]} {m["s"]:2d} {m["lambda"]:+.3f} {m["R"]:5.2f} {m["Sigma_sym"]:+.3f}   {m["rho_aff"]:.3f}  {m["rho_LP"]:.3f}  {m["rho_band"]:.3f}   {m["rho_opt"]:.3f}  {m["band_window"]}')
print("\nMODELOS (200 semillas apareadas; rho_opt sobre las primeras 30):")
for n,mm in r["modelos"].items():
    for name,st in mm.items():
        row=[f'n={n} {name:8s} primos={st["primos"]:3d}/200']
        for k in ["Sigma_sym","rho_aff","rho_LP","rho_band","rho_opt"]:
            s=st[k]; row.append(f'{k}: med={s["mediana"]:.3f} min={s["min"]:.3f} ≥0.6:{s["frac_ge_0.6"]:.2f}')
        print(" | ".join(row))
