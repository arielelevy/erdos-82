"""★★★ LA PREGUNTA QUE EL REPO NUNCA HIZO: ¿qué compra `F` chico que `hom` chico no compra?

EL PLANTEO
----------
Todo el corpus arranca igual: F >= max(omega,alpha) es GRATIS, asi que WLOG el host es
C-Ramsey. Y ahi se tira el resto. Pero la hipotesis que el contrapositivo REALMENTE da es

    F(G) <= K log m          (estrictamente MAS FUERTE:  F >= hom)

y grep del repo entero: NADIE la uso nunca como hipotesis de trabajo.

POR QUE IMPORTA AHORA, y no es abstracto
----------------------------------------
El Teorema de refutacion del 22/08 —(M4-j3) es FALSO en la clase C-Ramsey— tiene como
testigo G(m, 1-h), un grafo ALEATORIO de densidad lejos de 1/2. Pero los grafos aleatorios
son el caso FACIL de #82: KSW da F(G(n,1/2)) = n^{2/3+o(1)}, o sea el testigo tiene F
POLINOMIAL, astronomicamente lejos de un minimizador.

⟹ el testigo satisface la conclusion de #82 por otra via, asi que NO testimonia que la ruta
falle: testimonia que la HERRAMIENTA no es uniforme sobre la clase Ramsey. Con la hipotesis
verdadera (F chico) el testigo podria quedar EXCLUIDO, y entonces (M4-j3) restringida a
F-chico vuelve a ser un blanco vivo — y mucho mejor blanco.

LA PREGUNTA MEDIBLE
-------------------
    ¿`F` chico FUERZA densidad cerca de 1/2?

Si si, el testigo de la barrera (densidad 1-2^{-2/C}, lejos de 1/2) esta fuera del alcance de
la hipotesis verdadera, y la barrera hay que re-enunciarla con su alcance correcto.
Si no, la barrera sobrevive tambien con la hipotesis fuerte, y es mas valiosa de lo que creo.

LOS DATOS: `spread1_certified.json`, 125 grafos con F EXACTO certificado (m, d, F).
La densidad es q = d/(m-1) -- es un PARAMETRO de la grilla, no un resultado, asi que la
pregunta «donde se minimiza F» es exactamente legible sobre esta grilla.

CRITERIOS, FIJADOS ANTES DE MIRAR
  (F-1) PODER/VERDAD. A m fijo, F tiene que VARIAR apreciablemente con d. Si es plano, la
        grilla no discrimina y no se lee nada mas. Umbral: rango(F)/max(F) >= 0,15 en la
        mayoria de los m.
  (F-2) EL ARGMIN. Para cada m, d* = argmin_d F(m,d), y se reporta |1-2q*| con q* =
        d*/(m-1). ⚠ ESTRATIFICADO POR m (regla del repo: Simpson mordio el 22/08).
  (F-3) DISCRIMINANTE, prefijado: si |1-2q*| <= 0,15 en >= 2/3 de los m, eso SOSTIENE «F
        chico pide densidad cerca de 1/2» y la barrera queda mal enunciada en su alcance.
        Si |1-2q*| >= 0,35 en >= 2/3 de los m, la barrera SOBREVIVE con la hipotesis fuerte.
        En medio: INDECISO, y hay que decirlo.
  (F-4) CONTROL DE CONFUSOR. F/m contra q, no solo el argmin: si la curva F(q) es simetrica
        y con minimo interior, el argmin significa algo; si es monotona, el minimo esta en el
        borde por construccion y NO dice nada.
  ⚠ (F-5) ALCANCE. m <= 48. La trampa del m chico mordio SIETE veces en este repo. Esto NO
        es una asintotica: es el primer punto de una pregunta que nadie habia formulado.

USO
    python F_chico_vs_densidad.py
"""

import json
import os

_AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(_AQUI, "resultados_funsearch", "spread1_certified.json")

filas = [r for r in json.load(open(DATOS)) if r.get("certificado")]
print("F CHICO vs DENSIDAD -- la hipotesis que el repo nunca uso")
print("=" * 96)
print(f"grafos con F certificado: {len(filas)}")

por_m = {}
for r in filas:
    por_m.setdefault(r["m"], []).append((r["d"], r["F"]))

# ---------------------------------------------------------------- (F-1)
print("\n[F-1] PODER: a m fijo, ¿varia F con d?")
print(f"      {'m':>5} {'#d':>4} {'F min':>6} {'F max':>6} {'rango/max':>10} {'ok?':>5}")
oks = []
for m in sorted(por_m):
    ds = sorted(por_m[m])
    Fs = [F for _, F in ds]
    rng = (max(Fs) - min(Fs)) / max(Fs) if max(Fs) else 0
    ok = rng >= 0.15
    oks.append(ok)
    print(f"      {m:>5} {len(ds):>4} {min(Fs):>6} {max(Fs):>6} {rng:>10.3f} {'OK' if ok else 'PLANO':>5}")
if sum(oks) < len(oks) / 2:
    print("      => FALLA (F-1): la grilla no discrimina. No se lee nada mas.")
    raise SystemExit(0)
print(f"      => {sum(oks)}/{len(oks)} discriminan -> OK")

# ---------------------------------------------------------------- (F-2)
print("\n[F-2] EL ARGMIN, estratificado por m")
print(f"      {'m':>5} {'d*':>4} {'F*':>5} {'F*/m':>7} {'q*=d*/(m-1)':>12} {'|1-2q*|':>9} "
      f"{'2,5 log2 m':>11}")
margenes = []
for m in sorted(por_m):
    d, F = min(por_m[m], key=lambda t: (t[1], t[0]))
    q = d / (m - 1)
    margenes.append(abs(1 - 2 * q))
    import math
    print(f"      {m:>5} {d:>4} {F:>5} {F/m:>7.3f} {q:>12.4f} {abs(1-2*q):>9.4f} "
          f"{2.5*math.log2(m):>11.2f}")

# ---------------------------------------------------------------- (F-3)
cerca = sum(1 for x in margenes if x <= 0.15)
lejos = sum(1 for x in margenes if x >= 0.35)
n = len(margenes)
print(f"\n[F-3] DISCRIMINANTE (prefijado): |1-2q*| <= 0,15 en {cerca}/{n} · "
      f">= 0,35 en {lejos}/{n}")
if cerca >= 2 * n / 3:
    print("      ==> SOSTIENE: F chico pide densidad cerca de 1/2.")
    print("          ⟹ el testigo de la barrera (densidad lejos de 1/2) queda FUERA del")
    print("            alcance de la hipotesis verdadera. La barrera hay que re-enunciarla,")
    print("            y (M4-j3) bajo F-chico vuelve a ser un blanco VIVO.")
elif lejos >= 2 * n / 3:
    print("      ==> LA BARRERA SOBREVIVE con la hipotesis fuerte: los minimizadores tambien")
    print("          viven lejos de 1/2. Es mas valiosa de lo que pense.")
else:
    print("      ==> INDECISO a estos m. Se declara y se pide la grilla a m mayor.")

# ---------------------------------------------------------------- (F-4)
print("\n[F-4] CONTROL DE CONFUSOR: la curva F/m contra q, por m (¿minimo INTERIOR o de borde?)")
for m in sorted(por_m):
    ds = sorted(por_m[m])
    q = [d / (m - 1) for d, _ in ds]
    fm = [F / m for _, F in ds]
    dmin = min(ds, key=lambda t: (t[1], t[0]))[0]
    borde = dmin == ds[0][0] or dmin == ds[-1][0]
    linea = "  ".join(f"{qq:.2f}:{ff:.2f}" for qq, ff in zip(q, fm))
    print(f"      m={m:>3} [{'BORDE' if borde else 'INTERIOR'}]  {linea}")
print("      ⚠ un minimo de BORDE no dice nada: esta puesto por el rango de d de la grilla.")

print("\n⚠ (F-5) ALCANCE: m <= 48. NO es una asintotica; es el primer punto de una pregunta")
print("   que nadie en el repo habia formulado.")
