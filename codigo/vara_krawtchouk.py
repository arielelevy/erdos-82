"""★ ¿La vara es un KRAWTCHOUK? Reduccion del caracter de corte, y su verificacion.

LA CADENA. De vara_signo_cruce (verificado exhaustivo, 168.146 casos):
    signo = (-1)^{sum_{i in J0} deg(i)} = (-1)^{e(J0, complemento)}

PASO NUEVO. Si el grafo es exactamente d-regular:  e(J0,comp) = wd - 2e(J0) == wd (mod 2),
CONSTANTE ⟹ cero cancelacion. Toda la cancelacion viene de que los grados varian en la
ventana {d, d+1}. Con S = {vertices de grado d+1}:

    sum_{i in J0} deg(i) = w*d + |J0 ∩ S|    ⟹    signo = (-1)^{wd} * (-1)^{|J0 ∩ S|}

⟹ EL CARACTER ES LA PARIDAD DE |J0 ∩ S|, nada mas.

Y AHI VIENE LO BUENO. El numero de grafos con grado d+1 exactamente en S y d en el resto
depende SOLO de |S|, por simetria de relabeling ⟹ condicionado a |S| = s, el conjunto S es
UNIFORME entre los s-subconjuntos de [k]. Entonces

    E[(-1)^{|J0 ∩ S|}]  =  (1/C(k,s)) * sum_j (-1)^j C(w,j) C(k-w, s-j)  =  K_s(w) / C(k,s)

que es un POLINOMIO DE KRAWTCHOUK normalizado -- objeto clasico, con teoria asintotica
madura (Levenshtein, Ismail-Simeonov, la cota de Krasikov).

CRITERIOS FIJADOS ANTES DE MIRAR
 (K-1) VERDAD: verificar  sum_{i in J0} deg(i) = w*d + |J0 ∩ S|  exhaustivo sobre todos los
       grafos de k <= 6 con grados en una ventana {d,d+1}. Elemental; si falla, aborta.
 (K-2) VERDAD DE LA UNIFORMIDAD, que es el paso NO trivial: contar, por enumeracion
       completa, los grafos con conjunto de grado alto igual a S, y verificar que el conteo
       depende SOLO de |S|. Si depende de MAS que |S|, la reduccion a Krawtchouk es FALSA
       y hay que decirlo.
 (K-3) EL DISCRIMINANTE: comparar E[(-1)^{|J0∩S|}] medido por enumeracion contra
       K_s(w)/C(k,s). Deben coincidir a 1e-12. Si no, la reduccion esta mal.
 (K-4) Y LA PREGUNTA QUE IMPORTA: ¿el Krawtchouk normalizado cumple la vara? Se necesita
       |K_s(w)|/C(k,s) <= eps^{k-w} con eps <= 0,94143 (T2). Se evalua en la franja media
       (w = k/2, s = k/2) hasta k grande, que es GRATIS -- es una formula cerrada.
"""

import itertools
from math import comb


def krawtchouk(k, s, w):
    """K_s^{(k)}(w) = sum_j (-1)^j C(w,j) C(k-w, s-j)."""
    return sum((-1) ** j * comb(w, j) * comb(k - w, s - j) for j in range(0, s + 1))


def k1_k2_k3(kmax=6):
    """(K-1) el signo, (K-2) la uniformidad, (K-3) la coincidencia con Krawtchouk."""
    print("(K-1)+(K-2)+(K-3), exhaustivo sobre todos los grafos etiquetados")
    print(f"{'k':>3} {'d':>3} {'w':>3} {'#grafos':>9} {'unif?':>6} {'E medido':>11} "
          f"{'K_s(w)/C(k,s)':>14} {'ok':>4}")
    for k in range(3, kmax + 1):
        pares = list(itertools.combinations(range(k), 2))
        for d in range(0, k - 1):
            # todos los grafos con grados en {d, d+1}
            porS = {}
            for masc in range(1 << len(pares)):
                deg = [0] * k
                for b, (i, j) in enumerate(pares):
                    if masc >> b & 1:
                        deg[i] += 1; deg[j] += 1
                if any(g not in (d, d + 1) for g in deg):
                    continue
                S = tuple(v for v in range(k) if deg[v] == d + 1)
                porS.setdefault(S, []).append(masc)
            if not porS:
                continue
            # (K-2) ¿el conteo depende SOLO de |S|?
            porTam = {}
            for S, L in porS.items():
                porTam.setdefault(len(S), set()).add(len(L))
            unif = all(len(v) == 1 for v in porTam.values())
            for w in range(1, k):
                J0 = set(range(w))
                # (K-1) y E medido, promediando sobre todos los grafos del ensemble
                tot = 0; suma = 0.0
                for S, L in porS.items():
                    inter = len(J0 & set(S))
                    for masc in L:
                        deg = [0] * k
                        for b, (i, j) in enumerate(pares):
                            if masc >> b & 1:
                                deg[i] += 1; deg[j] += 1
                        sdeg = sum(deg[i] for i in J0)
                        assert sdeg == w * d + inter, f"(K-1) FALLA k={k} d={d} w={w}"
                        tot += 1
                        suma += (-1.0) ** inter
                Em = suma / tot
                # (K-3) contra Krawtchouk, promediando sobre s con el peso del ensemble
                pesos = {}
                for S, L in porS.items():
                    pesos[len(S)] = pesos.get(len(S), 0) + len(L)
                Kp = sum(p * (krawtchouk(k, s, w) / comb(k, s)) for s, p in pesos.items()) / tot
                ok = abs(Em - Kp) < 1e-12
                if w <= 2 and d in (1, 2, k - 2):
                    print(f"{k:>3} {d:>3} {w:>3} {tot:>9} {str(unif):>6} {Em:>11.6f} "
                          f"{Kp:>14.6f} {'OK' if ok else 'FALLA':>4}")
                assert ok, f"(K-3) FALLA k={k} d={d} w={w}: {Em} vs {Kp}"


def k4():
    """(K-4) ¿el Krawtchouk normalizado cumple la vara?  Formula cerrada, gratis."""
    print("\n(K-4) LA PREGUNTA: |K_s(w)|/C(k,s) <= eps^{k-w} con eps <= 0,94143 (T2)?")
    print("      franja media: w = k/2, s = k/2\n")
    print(f"{'k':>5} {'|K|/C':>14} {'(|K|/C)^(1/(k-w))':>19} {'vara T2':>9} {'veredicto':>12}")
    VARA = 0.94143
    for k in (8, 12, 16, 24, 32, 48, 64, 96, 128, 256):
        w = s = k // 2
        val = abs(krawtchouk(k, s, w)) / comb(k, s)
        tasa = val ** (1.0 / (k - w)) if val > 0 else 0.0
        print(f"{k:>5} {val:>14.6e} {tasa:>19.6f} {VARA:>9} "
              f"{'CUMPLE' if tasa <= VARA else '!! EXCEDE':>12}")
    print("\n  ⚠ w = k/2 con s = k/2 y k par: K_s(w) tiene una simetria que puede anularlo.")
    print("    Se barre s alrededor de k/2 para ver si el caso s = k/2 es especial:\n")
    print(f"{'k':>5} " + "".join(f"{'s='+str(o):>12}" for o in ('k/2-2','k/2-1','k/2','k/2+1','k/2+2')))
    for k in (16, 24, 32, 48, 64):
        w = k // 2
        fila = f"{k:>5} "
        for off in (-2, -1, 0, 1, 2):
            s = k // 2 + off
            val = abs(krawtchouk(k, s, w)) / comb(k, s)
            tasa = val ** (1.0 / (k - w)) if val > 0 else 0.0
            fila += f"{tasa:>12.4f}"
        print(fila)


if __name__ == "__main__":
    k1_k2_k3(6)
    k4()
