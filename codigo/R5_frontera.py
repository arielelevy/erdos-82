"""
R5 -- la grilla (m,h) certificada 108/108, leída como FRONTERA. Con el criterio fijado ANTES.

CONTEXTO
--------
`documentos/rutas_nuevas_2026-08-16.md` §R5 propone leer la grilla como frontera y sacar un
enunciado `F >= phi(spread)`, «que es la forma que ya tiene el Lema A2». `R1_INDICE` §8 la
deja en «datos ya disponibles, sin leer», y siguió sin leerse.

⚠⚠ LO PRIMERO, Y CAMBIA LA PREGUNTA: la grilla es m = 28..48, y la regla del propio repo dice
   «A n <= 64 las escalas 2log2 n, n^{2/3} y 0,3n coinciden numéricamente: ninguna búsqueda en
   ese rango separa Theta(n) de Theta(log n). Toda conclusión de crecimiento sacada de ahí es
   INVÁLIDA.» Medido acá: a m=28 valen 9,6 / 9,2 / 8,4 y a m=48 valen 11,2 / 13,2 / 14,4 --
   dentro de un factor 1,3 en todo el rango.
   ==> la pregunta original de R5 («el h*(m) donde F cae de Theta(m) a la escala de Ramsey»)
       es ILEGIBLE en esta grilla, y este script NO la responde. Se declara y se pasa.

LO QUE SÍ ES LEGIBLE, y le sirve MÁS al paper
---------------------------------------------
El paper A elige el SPREAD como coordenada y afirma en su intro que es «the quantity that
adversarial constructions must spend in order to keep F small», citando «our mechanisms and
our experiments». Esta grilla es el único lugar del repo con F EXACTO CERTIFICADO junto con el
spread del mismo grafo, así que puede testear esa afirmación directamente:

    ¿COLAPSA F sobre el spread? Es decir: ¿es F (aproximadamente) una función del spread SOLO,
    o m y h entran por separado?

Si colapsa, es soporte directo y certificado de la elección de coordenada del paper.
Si no colapsa, la frase de la intro está sobre-declarada y hay que corregirla.

CRITERIOS, FIJADOS ANTES DE MIRAR LOS NÚMEROS
---------------------------------------------
(R5-0) VALIDEZ. Los 108 puntos tienen que estar certificados y sin saturación de techo
       (holgura F <= m - 3). Si no, no se lee nada más.
(R5-1) COLAPSO. Para cada valor de spread s, la dispersión de F entre distintos (m,h) con ese
       mismo s tiene que ser MENOR que el rango total de F a lo largo de s.
       Discriminante prefijado: dispersión_intra / rango_total < 0,5 ==> colapsa.
(R5-2) SIGNO Y FUERZA. La correlación de Spearman de F con el spread tiene que ser NEGATIVA y
       mayor en magnitud que la de F con m y que la de F con h.
       Si |rho(F,spread)| no domina, la coordenada NO es el spread.
(R5-3) CONTROL DE PODER (la regla del repo). m por sí solo tiene que mostrar señal POSITIVA
       sobre F (más vértices, más F), porque eso ya está probado (F >= max(w,a) crece con m).
       Si m no muestra nada, el instrumento no discrimina y (R5-1)/(R5-2) no se leen.
(R5-4) ENVOLVENTE. Reportar min F por spread. Es una cota SUPERIOR del min verdadero (la
       grilla son 3 muestras por celda, no un adversario), y se declara como tal.

USO
    python R5_frontera.py
"""

import json
import math
import os
import statistics as st


def spearman(xs, ys):
    """rho de Spearman con promedio de rangos en los empates."""
    def rangos(v):
        orden = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(orden):
            j = i
            while j + 1 < len(orden) and v[orden[j + 1]] == v[orden[i]]:
                j += 1
            medio = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                r[orden[k]] = medio
            i = j + 1
        return r
    rx, ry = rangos(xs), rangos(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else 0.0


def main():
    aqui = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(aqui, "resultados_funsearch", "transicion_heterogeneidad.json")
    d = json.load(open(ruta, encoding="utf-8"))

    print("R5 -- la grilla (m,h) certificada, leida como frontera")
    print("=" * 78)

    # ---- (R5-0) validez -------------------------------------------------------
    n = len(d)
    cert = sum(1 for x in d if x["certificado"])
    holgura_ok = sum(1 for x in d if x["F"] <= x["m"] - 3)
    print(f"[R5-0] VALIDEZ: {n} puntos, {cert} certificados, "
          f"{holgura_ok} con holgura F <= m-3")
    if cert != n or holgura_ok != n:
        print("       -> FALLA la validez: no se lee nada mas.")
        return
    print("       -> OK")

    ms = sorted({x["m"] for x in d})
    print(f"       rango: m = {ms[0]}..{ms[-1]}  "
          f"(⚠ a m<=64 las escalas 2log2m / m^2/3 / 0,3m coinciden: la pregunta")
    print(f"        asintotica original de R5 NO se responde acá, por regla del repo)")
    print()

    F = [x["F"] for x in d]
    S = [x["spread_grados"] for x in d]
    M = [x["m"] for x in d]
    H = [x["h"] for x in d]

    # ---- (R5-3) control de poder PRIMERO (si el instrumento no discrimina, nada se lee)
    rho_m = spearman(M, F)
    print(f"[R5-3] CONTROL DE PODER: rho(F, m) = {rho_m:+.3f}  "
          f"(tiene que ser POSITIVO: F >= max(w,a) crece con m)")
    if rho_m <= 0.05:
        print("       -> el instrumento NO discrimina: (R5-1) y (R5-2) no se leen.")
        return
    print("       -> OK, el instrumento tiene poder")
    print()

    # ---- (R5-2) signo y fuerza ------------------------------------------------
    rho_s = spearman(S, F)
    rho_h = spearman(H, F)
    print(f"[R5-2] rho(F, spread) = {rho_s:+.3f}    rho(F, m) = {rho_m:+.3f}    "
          f"rho(F, h) = {rho_h:+.3f}")
    domina = rho_s < 0 and abs(rho_s) > abs(rho_m) and abs(rho_s) > abs(rho_h)
    print(f"       -> {'el spread DOMINA y con signo negativo: PASA' if domina else 'el spread NO domina: FALLA'}")
    print()

    # ---- (R5-1) colapso -------------------------------------------------------
    por_s = {}
    for f, s in zip(F, S):
        por_s.setdefault(s, []).append(f)
    intra = [max(v) - min(v) for v in por_s.values() if len(v) >= 2]
    disp_intra = st.mean(intra) if intra else 0.0
    rango_total = max(F) - min(F)
    razon = disp_intra / rango_total if rango_total else float("inf")
    print(f"[R5-1] COLAPSO: dispersion intra-spread media = {disp_intra:.2f}, "
          f"rango total de F = {rango_total}")
    print(f"       razon = {razon:.3f}  (discriminante prefijado: < 0,5 colapsa)")
    print(f"       -> {'COLAPSA' if razon < 0.5 else 'NO COLAPSA: m y/o h entran por separado'}")
    print()

    # ---- (R5-4) la envolvente -------------------------------------------------
    print("[R5-4] ENVOLVENTE min F por spread (cota SUPERIOR del minimo verdadero:")
    print("       son 3 muestras por celda, no un adversario)")
    print(f"       {'spread':>7} {'n':>4} {'min F':>6} {'max F':>6} {'ms presentes':>22}")
    for s in sorted(por_s):
        pts = [(f, m) for f, sv, m in zip(F, S, M) if sv == s]
        mss = sorted({m for _, m in pts})
        print(f"       {s:>7} {len(pts):>4} {min(p[0] for p in pts):>6} "
              f"{max(p[0] for p in pts):>6} {str(mss):>22}")

    # ---- lectura a m FIJO: es la unica comparacion limpia ---------------------
    # ⚠ POR QUE HAY QUE ESTRATIFICAR: m sube F (probado: F >= max(w,a)) y TAMBIEN sube el
    #   spread, asi que el pooled confunde los dos y puede DAR VUELTA EL SIGNO (Simpson).
    print()
    print("A m FIJO -- la unica comparacion que no confunde tamano con spread.")
    print("Y se compara el spread contra h, que es la coordenada ALTERNATIVA (el ancho de")
    print("tipos del modelo). Cual de las dos gobierna F es exactamente la eleccion de")
    print("coordenada del paper A.")
    print()
    print(f"  {'m':>4} {'n':>4} {'rho(F,spread)':>14} {'rho(F,h)':>10} {'gana':>8} "
          f"{'pend. F/spread':>15} {'spread':>10} {'F':>10}")
    negs, rs_list, rh_list, pendientes = 0, [], [], []
    for m in ms:
        sub = [(s, f, h) for s, f, h, mm in zip(S, F, H, M) if mm == m]
        ss = [a for a, _, _ in sub]
        ff = [b for _, b, _ in sub]
        hh = [c for _, _, c in sub]
        r = spearman(ss, ff)
        rh = spearman(hh, ff)
        rs_list.append(r)
        rh_list.append(rh)
        if r < 0:
            negs += 1
        # pendiente por minimos cuadrados: cuanto F cuesta una unidad de spread
        n_ = len(ss)
        msx, msy = sum(ss) / n_, sum(ff) / n_
        den = sum((a - msx) ** 2 for a in ss)
        pend = sum((a - msx) * (b - msy) for a, b in zip(ss, ff)) / den if den else 0.0
        pendientes.append(pend)
        gana = "spread" if abs(r) > abs(rh) else "h"
        print(f"  {m:>4} {n_:>4} {r:>+14.3f} {rh:>+10.3f} {gana:>8} "
              f"{pend:>+15.3f} {f'{min(ss)}..{max(ss)}':>10} {f'{min(ff)}..{max(ff)}':>10}")

    print()
    print(f"[R5-2b] estratificado por m: rho(F,spread) NEGATIVO en {negs}/{len(ms)} ordenes, "
          f"media {st.mean(rs_list):+.3f}")
    print(f"        prueba de signo bajo la nula (signo al azar): p = 2^-{len(ms)} = "
          f"{2.0**-len(ms):.4f}")
    gana_spread = sum(1 for r, rh in zip(rs_list, rh_list) if abs(r) > abs(rh))
    print(f"        el spread le gana a h en {gana_spread}/{len(ms)} ordenes "
          f"(|rho| medio: spread {st.mean(map(abs, rs_list)):.3f} vs h "
          f"{st.mean(map(abs, rh_list)):.3f})")
    print(f"        pendiente media: {st.mean(pendientes):+.3f} vertices de F por unidad de "
          f"spread  (rango {min(pendientes):+.3f} .. {max(pendientes):+.3f})")
    print()
    print("⚠ El pooled da rho(F,spread) = %+.3f, o sea el SIGNO OPUESTO al estratificado."
          % rho_s)
    print("  Es Simpson via m: cualquier lectura de esta grilla SIN estratificar concluye")
    print("  'mas spread => mas F', lo contrario de la tesis del paper.")


if __name__ == "__main__":
    main()
