VARA = 1.94739

# del log: S1 (con reemplazo conservador Lambda:=1), puntual (sin reemplazo), y S2 (hi)
gnp    = {3:(1.625,1.626,1.655), 4:(1.700,1.701,1.730), 5:(1.811,1.598,1.829),
          6:(1.655,1.655,1.695), 7:(1.869,1.584,1.885)}
spread = {3:(1.651,1.651,1.679), 4:(1.724,1.724,1.761), 5:(1.827,1.624,1.850),
          6:(1.680,1.680,1.713), 7:(1.880,1.610,1.895)}
noresu = {3:False, 4:False, 5:True, 6:False, 7:True}

print("CONTROL INTERNO: el hueco S1-puntual aparece exactamente donde hay celdas sin resolver")
print(f"{'k':>2} {'noresu':>7} | {'gnp S1':>7} {'gnp pt':>7} {'dif':>6} | {'spr S1':>7} {'spr pt':>7} {'dif':>6}")
for k in range(3, 8):
    g, s = gnp[k], spread[k]
    print(f"{k:>2} {str(noresu[k]):>7} | {g[0]:>7.3f} {g[1]:>7.3f} {g[0]-g[1]:>6.3f} |"
          f" {s[0]:>7.3f} {s[1]:>7.3f} {s[0]-s[1]:>6.3f}")
print("  -> en k=3,4,6 la diferencia es 0,001 o 0 (ruido de redondeo); en k=5,7 es 0,21-0,29")
print("     el hueco NO es estadistico: es el reemplazo Lambda:=1 de las celdas sin resolver.")

print()
print("EL MARGEN, HOY Y SI SE RESOLVIERAN LAS CELDAS")
print("=" * 68)
peor_hi_hoy = max(max(v[2] for v in gnp.values()), max(v[2] for v in spread.values()))
print(f"  HOY   el peor S2 (hi) sobre k y hosts        = {peor_hi_hoy:.3f}   (spread k=7)")
print(f"        margen certificado = {VARA}/{peor_hi_hoy:.3f} - 1 = {(VARA/peor_hi_hoy-1)*100:.1f} %")

# si las celdas de k=5 y k=7 resuelven, su hi cae hacia (puntual + 2se). Cota prudente:
# usar el mismo salto relativo hi/puntual que tienen las celdas YA resueltas.
salto = []
for k in (3, 4, 6):
    for d in (gnp, spread):
        salto.append(d[k][2] / d[k][1])
f = sum(salto) / len(salto)
print(f"\n  el salto hi/puntual en las celdas YA resueltas (k=3,4,6) es {f:.4f} en promedio")
hi_proj = {}
for k in range(3, 8):
    for nombre, d in (("gnp", gnp), ("spread", spread)):
        hi_proj[(nombre, k)] = d[k][2] if not noresu[k] else d[k][1] * f
peor_proj = max(hi_proj.values())
arg = [kk for kk, v in hi_proj.items() if v == peor_proj][0]
print(f"  proyectado: el peor hi pasaria a {peor_proj:.3f}  ({arg[0]} k={arg[1]})")
print(f"  margen certificado proyectado = {(VARA/peor_proj-1)*100:.1f} %")
print(f"\n  => la ganancia es {(VARA/peor_proj-1)/(VARA/peor_hi_hoy-1):.1f}x sobre el margen de hoy,")
print(f"     y el punto que ata el resultado MIGRA de spread k=7 (sin resolver) a")
print(f"     {arg[0]} k={arg[1]}, que YA esta resuelto  ->  despues de esta corrida, mas muestreo NO ayuda.")

print()
print("LO QUE YO HABIA DICHO, Y POR QUE ESTABA MAL")
print("=" * 68)
print(f"  dije: 'las celdas valen la diferencia entre 2,8 % certificado y 3,6 % puntual'")
print(f"  el 3,6 % lo saque de {VARA}/1,880 - 1, y 1,880 es el S1 de spread k=7 CON reemplazo,")
print(f"  no el puntual. El puntual de spread k=7 es 1,610 ({(VARA/1.610-1)*100:.0f} % de margen).")
print(f"  El numero correcto de la ganancia es {(VARA/peor_proj-1)*100:.1f} %, no 3,6 %.")
