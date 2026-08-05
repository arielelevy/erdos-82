"""Minimizacion worst-case de M_4 con valores EXACTOS, sin ILP ni limites de tiempo.

Motivo: los resultados previos de minimize_m4.py estan contaminados. min_m4_n28.json
reporta min_M4 = 0, que es imposible (un vertice solo ya es 4-modular, y dos no
adyacentes dan M_4 >= 2): el ILP con limite de tiempo devolvio la relajacion y la
busqueda que minimiza lo exploto. Aca M_4 se calcula por fuerza bruta vectorizada
sobre los 2^n subconjuntos, y todo conjunto devuelto se re-valida.

Pregunta que decide: en los MINIMIZADORES, vale M_4 = max(omega, alpha)?
La auditoria de la reduccion por core midio esa igualdad en 41.8% de los grafos chicos
con media M_4/max = 1.218. Si en los minimizadores la igualdad es sistematica, entonces
mod 4 no aporta nada sobre Ramsey en el peor caso a esta escala, y eso acota el margen
de la conjetura de densidad modular. Si no lo es, los minimizadores son la primera
pista estructural del enemigo.

Dos modos:
  exhaustivo  todos los grafos etiquetados de orden n <= 7, minimo verdadero.
  recocido    SA sobre flips de aristas para n mayor, con M_4 exacto en cada paso.

Guardado incremental en resultados_funsearch/min_m4_exact_<modo>_n<n>.json.
"""
import argparse
import itertools
import json
import os
import time

import numpy as np


# ------------------------------------------------------------------ M_4 exacto

class ExactM4:
    """Fuerza bruta vectorizada sobre los 2^n subconjuntos. Reusa las tablas."""

    def __init__(self, n):
        self.n = n
        self.subsets = np.arange(1 << n, dtype=np.uint32)
        self.popcount = np.zeros(1 << n, dtype=np.uint8)
        for v in range(n):
            half = 1 << v
            self.popcount[half:2 * half] = self.popcount[:half] + 1
        self.in_s = [((self.subsets >> v) & 1).astype(bool) for v in range(n)]
        self.sizes = self.popcount

    def m4(self, adj):
        """(M_4, un conjunto optimo como mascara, residuo)."""
        best, best_mask, best_r = 0, 0, None
        for r in range(4):
            ok = np.ones(1 << self.n, dtype=bool)
            for v in range(self.n):
                dv = self.popcount[np.bitwise_and(np.uint32(adj[v]), self.subsets)]
                # v fuera del conjunto no impone nada; dentro, su grado debe dar r
                ok &= np.logical_or(~self.in_s[v], (dv & 3) == r)
            ok[0] = False
            if not ok.any():
                continue
            cand = self.sizes[ok]
            m = int(cand.max())
            if m > best:
                best = m
                best_mask = int(self.subsets[ok][int(np.argmax(cand))])
                best_r = r
        return best, best_mask, best_r

    def max_clique(self, adj):
        ok = np.ones(1 << self.n, dtype=bool)
        for v in range(self.n):
            inter = np.bitwise_and(np.uint32(adj[v]), self.subsets)
            without_v = np.bitwise_and(self.subsets, np.uint32(~(1 << v) & 0xFFFFFFFF))
            ok &= np.logical_or(~self.in_s[v], inter == without_v)
        ok[0] = False
        return int(self.sizes[ok].max()) if ok.any() else 0

    def omega_alpha(self, adj):
        full = (1 << self.n) - 1
        comp = [full ^ adj[v] ^ (1 << v) for v in range(self.n)]
        return self.max_clique(adj), self.max_clique(comp)


def validate(adj, mask, claimed, n):
    """Re-valida que mask sea realmente 4-modular y de tamano claimed."""
    if claimed < 1:
        raise AssertionError(f"M_4 = {claimed} es imposible: un vertice ya es 4-modular")
    verts = [v for v in range(n) if mask >> v & 1]
    if len(verts) != claimed:
        raise AssertionError(f"|conjunto| {len(verts)} != M_4 {claimed}")
    residues = {(adj[v] & mask).bit_count() & 3 for v in verts}
    if len(residues) != 1:
        raise AssertionError(f"el conjunto devuelto no es 4-modular: residuos {residues}")
    return True


# ------------------------------------------------------------------ familias

def upper_to_adj(bits_iter, n):
    adj = [0] * n
    it = iter(bits_iter)
    for i in range(n):
        for j in range(i + 1, n):
            if next(it):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def adj_to_upper(adj, n):
    return [1 if adj[i] >> j & 1 else 0
            for i in range(n) for j in range(i + 1, n)]


def degrees(adj):
    return sorted(a.bit_count() for a in adj)


# ------------------------------------------------------------------ exhaustivo

def run_exhaustive(n, out, report_every=200000):
    solver = ExactM4(n)
    m = n * (n - 1) // 2
    total = 1 << m
    best = n + 1
    minimizers = []
    t0 = time.time()
    print(f"exhaustivo: {total} grafos etiquetados de orden {n}", flush=True)
    for code in range(total):
        adj = upper_to_adj(((code >> k) & 1 for k in range(m)), n)
        val, mask, _ = solver.m4(adj)
        if val < best:
            best = val
            minimizers = []
        if val == best:
            if len(minimizers) < 40:
                validate(adj, mask, val, n)
                omega, alpha = solver.omega_alpha(adj)
                minimizers.append({
                    "code": code, "M_4": val, "omega": omega, "alpha": alpha,
                    "piso_libre": max(omega, alpha),
                    "igual_al_piso": val == max(omega, alpha),
                    "secuencia_grados": degrees(adj),
                    "upper": adj_to_upper(adj, n),
                })
        if code % report_every == 0 and code:
            el = time.time() - t0
            print(f"  {code}/{total}  min={best}  {el:.0f}s"
                  f"  eta={el * (total - code) / code:.0f}s", flush=True)
            save(out, {"modo": "exhaustivo", "n": n, "min_M4": best,
                       "progreso": code, "total": total,
                       "minimizadores": minimizers})
    res = {"modo": "exhaustivo", "n": n, "min_M4": best, "ratio": best / n,
           "progreso": total, "total": total,
           "minimizadores_igual_al_piso": sum(1 for x in minimizers
                                              if x["igual_al_piso"]),
           "minimizadores_registrados": len(minimizers),
           "minimizadores": minimizers, "segundos": round(time.time() - t0, 1)}
    save(out, res)
    print(f"n={n}: min M_4 = {best} (ratio {best / n:.3f}); "
          f"{res['minimizadores_igual_al_piso']}/{len(minimizers)} minimizadores "
          f"con M_4 = max(omega,alpha)", flush=True)
    return res


# ------------------------------------------------------------------ recocido

def run_anneal(n, steps, restarts, seed, out):
    solver = ExactM4(n)
    rng = np.random.default_rng(seed)
    m = n * (n - 1) // 2
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    global_best = None
    history = []
    t0 = time.time()
    for rep in range(restarts):
        p = float(rng.uniform(0.3, 0.7))
        adj = upper_to_adj((1 if rng.random() < p else 0 for _ in range(m)), n)
        cur, mask, _ = solver.m4(adj)
        validate(adj, mask, cur, n)
        best_local, best_adj = cur, list(adj)
        T0, Tend = max(2.0, 0.15 * n), 0.4
        ratio = (Tend / T0) ** (1.0 / max(1, steps))
        T = T0
        print(f"  reinicio {rep}: arranque M_4={cur} (M_4/n={cur / n:.3f}) p={p:.2f}",
              flush=True)
        for s in range(steps):
            flips = [pairs[k] for k in rng.integers(0, len(pairs),
                                                    size=1 + int(rng.random() < 0.4))]
            cand = list(adj)
            for i, j in flips:
                cand[i] ^= 1 << j
                cand[j] ^= 1 << i
            val, cmask, _ = solver.m4(cand)
            if val <= cur or rng.random() < np.exp(-(val - cur) / max(T, 1e-9)):
                adj, cur = cand, val
                if val < best_local:
                    validate(adj, cmask, val, n)
                    best_local, best_adj = val, list(adj)
                    print(f"    paso {s}: min local M_4={val} (M_4/n={val / n:.3f})",
                          flush=True)
            T *= ratio
        omega, alpha = solver.omega_alpha(best_adj)
        val, mask, res_r = solver.m4(best_adj)
        assert val == best_local
        validate(best_adj, mask, val, n)
        rec = {"reinicio": rep, "M_4": best_local, "ratio": best_local / n,
               "omega": omega, "alpha": alpha, "piso_libre": max(omega, alpha),
               "igual_al_piso": best_local == max(omega, alpha),
               "residuo_optimo": res_r, "secuencia_grados": degrees(best_adj),
               "upper": adj_to_upper(best_adj, n)}
        history.append(rec)
        if global_best is None or best_local < global_best["M_4"]:
            global_best = rec
        save(out, {"modo": "recocido", "n": n, "pasos": steps, "reinicios": restarts,
                   "seed": seed, "mejor": global_best, "historial": history,
                   "segundos": round(time.time() - t0, 1)})
        print(f"  reinicio {rep} cerrado: M_4={best_local} ratio={best_local / n:.3f}"
              f" piso=max({omega},{alpha})={max(omega, alpha)}"
              f" igual_al_piso={rec['igual_al_piso']}", flush=True)
    return global_best


def save(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1)
    # os.replace falla con PermissionError en Windows si otro proceso tiene el archivo
    # abierto un instante (indexador, antivirus, una lectura de estado). Sin reintento eso
    # mata una corrida de horas por un lock de milisegundos.
    for intento in range(40):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.25 * (intento + 1))
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modo", choices=("exhaustivo", "recocido"), required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--pasos", type=int, default=1500)
    ap.add_argument("--reinicios", type=int, default=4)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    out = args.out or f"resultados_funsearch/min_m4_exact_{args.modo}_n{args.n}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    print(f"M_4 exacto por fuerza bruta vectorizada, sin ILP. modo={args.modo} n={args.n}",
          flush=True)
    if args.modo == "exhaustivo":
        if args.n > 8:
            raise SystemExit("exhaustivo solo hasta n=8 (2^28 grafos etiquetados)")
        run_exhaustive(args.n, out)
    else:
        run_anneal(args.n, args.pasos, args.reinicios, args.seed, out)
    print(f"guardado en {out}", flush=True)


if __name__ == "__main__":
    main()
