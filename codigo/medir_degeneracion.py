"""Sonda de degeneraciones modulares del vector de grados (R2, nucleo unico).

Contexto: EQ_T2_cuarto_acceso_2026-08-08.md §3. Todas las rutas vivas de #82
terminan en no-degeneracion de retículo del vector de grados (deg_S(v))_{v in S}
sobre hosts deterministas. Una degeneracion mod q es una relacion
    sum_v a_v * deg_S(v) = const (mod q)    robusta sobre S,
con (a, q) no trivial. La unica conocida: paridad (a = 1, q = 2, exacta:
sum deg = 2e(S)). R2 conjetura: no hay otras salvo estructura (coset/blow-up).

MEDICION: para S aleatorio uniforme de tamano y, distribucion de
sum a_v deg_S(v) mod q contra uniforme (variacion total), para una bateria de
funcionales a:
  - unos     : a = (1,...,1)          [q=2 es la paridad: TV alta ESPERADA]
  - mitad    : a = (1..1,0..0)        [suma parcial de grados]
  - alterno  : a = (1,2,1,2,...)      [testigo de bucket-estructura]
  - aleatorio: 8 vectores a en {0,..,q-1}^y por (grafo,y,q)

CRITERIO FIJADO ANTES DE MEDIR (2026-08-08):
  D1: fuera de (unos, q=2), TODA celda tiene TV <= 0.10  (ruido muestral ~0.02)
      => ninguna degeneracion nueva en minimizadores reales.
  RESULTADO 1a corrida: FALLA, pero todas las celdas altas son SOMBRAS DE LA
  PARIDAD (a = c*unos mod 2 con q par => la relacion 2e mod q hereda soporte
  par). El criterio excluia solo (unos, q=2): mal escrito. Se registra la falla.

CRITERIO D1' (2a corrida, corregido): comparar cada celda contra el MISMO
funcional en G(m, 1/2) aleatorio (baseline donde la paridad tambien rige y no
hay otra estructura):
  D1': max sobre celdas no-(unos,q=2) de (TV_grafo - TV_baseline) <= 0.05.
  Las sombras de paridad se cancelan en la resta; lo que sobreviva es senal.
"""
import json
import random
import sys
from collections import Counter


def decodificar(hex_str, m):
    cod = int(hex_str, 16)
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def tv_uniforme(cnt, q, n):
    return 0.5 * sum(abs(cnt.get(r, 0) / n - 1 / q) for r in range(q))


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else \
        "resultados_funsearch/transicion_heterogeneidad.json"
    datos = [r for r in json.load(open(ruta))
             if r["certificado"] and r["m"] in (36, 40)]
    rng = random.Random(82)
    N = 8000
    peor = []  # (tv_delta, tv, tv_base, desc)
    print(f"{len(datos)} grafos, {N} muestras por celda, baseline G(m,1/2)")

    def muestrear(adj, m, y):
        out = []
        for _ in range(N):
            S = rng.sample(range(m), y)
            mask = 0
            for v in S:
                mask |= 1 << v
            out.append([(adj[v] & mask).bit_count() for v in S])
        return out

    base_cache = {}
    for m in (36, 40):
        badj = [0] * m
        for i in range(m):
            for jj in range(i + 1, m):
                if rng.random() < 0.5:
                    badj[i] |= 1 << jj
                    badj[jj] |= 1 << i
        for y in (8, 10):
            base_cache[(m, y)] = (badj, muestrear(badj, m, y))

    for r in datos:
        m = r["m"]
        adj = decodificar(r["grafo_hex"], m)
        for y in (8, 10):
            muestras = muestrear(adj, m, y)
            base = base_cache[(m, y)][1]
            for q in (2, 3, 4, 5):
                funcionales = {"unos": [1] * y,
                               "mitad": [1] * (y // 2) + [0] * (y - y // 2),
                               "alterno": [(1 if i % 2 == 0 else 2)
                                           for i in range(y)]}
                for i in range(8):
                    funcionales[f"rand{i}"] = [rng.randrange(q)
                                               for _ in range(y)]
                for nombre, a in funcionales.items():
                    if nombre == "unos" and q == 2:
                        continue
                    cnt = Counter(sum(av * dv for av, dv in zip(a, d)) % q
                                  for d in muestras)
                    cntb = Counter(sum(av * dv for av, dv in zip(a, d)) % q
                                   for d in base)
                    tv = tv_uniforme(cnt, q, N)
                    tvb = tv_uniforme(cntb, q, N)
                    peor.append((tv - tvb, tv, tvb,
                                 f"m={m} h={r['h']} s={r['muestra']} "
                                 f"y={y} q={q} {nombre}"))
    peor.sort(reverse=True)
    print("\nlas 12 celdas con mayor TV_grafo - TV_baseline:")
    for dtv, tv, tvb, desc in peor[:12]:
        print(f"  dTV={dtv:+.4f}  (grafo {tv:.4f} vs base {tvb:.4f})  {desc}")
    maxd = peor[0][0]
    print(f"\nD1' (dTV <= 0.05 fuera de paridad): "
          f"{'CUMPLE' if maxd <= 0.05 else 'FALLA'}   [max = {maxd:+.4f}]")


if __name__ == "__main__":
    main()
