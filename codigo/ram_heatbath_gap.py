"""Conectividad y gap exacto del heat-bath de cores compatibles chicos.

El estado es el grafo sobre F mas las dos filas a,b. Un paso elige x en F
uniformemente y remuestrea TODAS las aristas incidentes a x, condicionado a
que el estado final siga siendo compatible. Cada actualizacion es la
proyeccion ortogonal sobre las fibras que comparten el esqueleto F\\{x}; la
medida uniforme sobre estados compatibles es reversible.

CRITERIOS FIJADOS ANTES DE CORRER
---------------------------------
M1. La cadena es conexa para k=3,4,5.
M2. El segundo autovalor es <1 y k*(1-lambda_2) >= 0.02 en k=3,4,5.
    El corte es deliberadamente debil: busca matar una cadena desconectada o
    un cuello ya visible, no extrapolar una constante asintotica.
M3. El numero de estados reproduce 86, 466 y 22968, control independiente de
    ``exacto_w2.jl``.

El test no demuestra rapid mixing. El kernel tampoco es el switch chain de
grado fijo de la literatura: cruza firmas q/q+1 y los perfiles (pa,pb).
"""

from __future__ import annotations

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh


def estados_compatibles(k: int) -> tuple[np.ndarray, list[int]]:
    pares = [(u, v) for u in range(k) for v in range(u + 1, k)]
    nbits = len(pares) + 2 * k
    codes = np.arange(1 << nbits, dtype=np.uint64)
    deg = np.zeros((len(codes), k), dtype=np.int16)
    incident = [0] * k

    for bit, (u, v) in enumerate(pares):
        z = ((codes >> np.uint64(bit)) & np.uint64(1)).astype(np.int16)
        deg[:, u] += z
        deg[:, v] += z
        incident[u] |= 1 << bit
        incident[v] |= 1 << bit

    alpha = np.zeros(len(codes), dtype=np.int16)
    beta = np.zeros(len(codes), dtype=np.int16)
    base = len(pares)
    for u in range(k):
        za = ((codes >> np.uint64(base + u)) & np.uint64(1)).astype(np.int16)
        zb = ((codes >> np.uint64(base + k + u)) & np.uint64(1)).astype(np.int16)
        alpha += za
        beta += zb
        deg[:, u] += za + zb
        incident[u] |= 1 << (base + u)
        incident[u] |= 1 << (base + k + u)

    ok_union = np.zeros(len(codes), dtype=bool)
    for pa in (0, 1):
        for pb in (0, 1):
            q = alpha + pa
            ok = beta + pb == q
            low = q[:, None] + 1 - deg
            ok &= np.all((low == 0) | (low == 1), axis=1)
            ok &= np.sum(low, axis=1) + pa + pb == q + 1
            ok_union |= ok
    return codes[ok_union], incident


class DSU:
    def __init__(self, n: int):
        self.p = list(range(n))

    def find(self, x: int) -> int:
        p = self.p
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def union(self, x: int, y: int) -> None:
        x, y = self.find(x), self.find(y)
        if x != y:
            self.p[y] = x


def indices_fibra(
    states: np.ndarray, mask: int, mascara_total: int, k: int, umbral: float
) -> tuple[np.ndarray, np.ndarray]:
    """Fibras; bajo el umbral la actualizacion se reemplaza por self-loops."""
    keys = states & np.uint64(~mask & mascara_total)
    _, inv0, count0 = np.unique(keys, return_inverse=True, return_counts=True)
    if umbral <= 0:
        return inv0.astype(np.int32), count0.astype(np.float64)
    min_count = umbral * (2 ** (k + 1))
    inv = np.empty(len(states), dtype=np.int32)
    gid = 0
    for old in range(len(count0)):
        inds = np.flatnonzero(inv0 == old)
        if count0[old] + 1e-12 >= min_count:
            inv[inds] = gid
            gid += 1
        else:
            inv[inds] = np.arange(gid, gid + len(inds), dtype=np.int32)
            gid += len(inds)
    return inv, np.bincount(inv).astype(np.float64)


def componentes_fibra(
    states: np.ndarray, incident: list[int], k: int, umbral: float = 0.0
) -> list[tuple[int, float]]:
    """Tamanos y gaps de las componentes del heat-bath en un subconjunto cerrado."""
    n = len(states)
    if n == 0:
        return []
    mascara_total = (1 << (k * (k - 1) // 2 + 2 * k)) - 1
    dsu = DSU(n)
    for mask in incident:
        inv, _ = indices_fibra(states, mask, mascara_total, k, umbral)
        orden = np.argsort(inv, kind="stable")
        cortes = np.r_[0, np.flatnonzero(np.diff(inv[orden])) + 1, n]
        for lo, hi in zip(cortes[:-1], cortes[1:]):
            raiz = int(orden[lo])
            for pos in orden[lo + 1 : hi]:
                dsu.union(raiz, int(pos))
    grupos: dict[int, list[int]] = {}
    for i in range(n):
        grupos.setdefault(dsu.find(i), []).append(i)

    salida = []
    for inds in sorted(grupos.values(), key=len, reverse=True):
        if len(inds) == 1:
            salida.append((1, 1.0))
            continue
        sub = states[np.asarray(inds, dtype=np.int64)]
        invs = []
        cnts = []
        for mask in incident:
            inv, count = indices_fibra(sub, mask, mascara_total, k, umbral)
            invs.append(inv)
            cnts.append(count)

        def mv(v: np.ndarray) -> np.ndarray:
            out = np.zeros(len(sub), dtype=np.float64)
            for inv, count in zip(invs, cnts):
                sums = np.bincount(inv, weights=v, minlength=len(count))
                out += sums[inv] / count[inv]
            return out / k

        op = LinearOperator((len(sub), len(sub)), matvec=mv, dtype=np.float64)
        vals = eigsh(op, k=min(2, len(sub) - 1), which="LA", return_eigenvectors=False, tol=1e-9)
        vals = np.sort(vals)[::-1]
        gap = 1.0 - vals[1] if len(vals) > 1 else 1.0
        salida.append((len(sub), gap))
    return salida


def perfil_estado(code: int, k: int) -> tuple[int, int, int, tuple[tuple[int, int, int], ...]]:
    pares = [(u, v) for u in range(k) for v in range(u + 1, k)]
    deg = [0] * k
    e = 0
    for bit, (u, v) in enumerate(pares):
        if (code >> bit) & 1:
            deg[u] += 1
            deg[v] += 1
            e += 1
    base = len(pares)
    aa = [(code >> (base + u)) & 1 for u in range(k)]
    bb = [(code >> (base + k + u)) & 1 for u in range(k)]
    alpha, beta = sum(aa), sum(bb)
    D = [deg[u] + aa[u] + bb[u] for u in range(k)]
    perfiles = []
    for pa in (0, 1):
        for pb in (0, 1):
            q = alpha + pa
            if beta + pb != q:
                continue
            low = [q + 1 - x for x in D]
            if all(x in (0, 1) for x in low) and sum(low) + pa + pb == q + 1:
                perfiles.append((q, pa, pb))
    return e, alpha, beta, tuple(perfiles)


def analizar(k: int) -> tuple[int, int, np.ndarray, list[str]]:
    states, incident = estados_compatibles(k)
    n = len(states)
    inversas: list[np.ndarray] = []
    cuentas: list[np.ndarray] = []
    dsu = DSU(n)
    for mask in incident:
        keys = states & np.uint64(~mask & ((1 << (k * (k - 1) // 2 + 2 * k)) - 1))
        _, inv, counts = np.unique(keys, return_inverse=True, return_counts=True)
        inv = inv.astype(np.int32)
        inversas.append(inv)
        cuentas.append(counts.astype(np.float64))
        orden = np.argsort(inv, kind="stable")
        cortes = np.r_[0, np.flatnonzero(np.diff(inv[orden])) + 1, n]
        for lo, hi in zip(cortes[:-1], cortes[1:]):
            raiz = int(orden[lo])
            for pos in orden[lo + 1 : hi]:
                dsu.union(raiz, int(pos))

    grupos: dict[int, list[int]] = {}
    for i in range(n):
        grupos.setdefault(dsu.find(i), []).append(i)
    componentes = len(grupos)
    def gap_bloque(inds: list[int]) -> float:
        if len(inds) <= 1:
            return 1.0
        sub = states[np.asarray(inds, dtype=np.int64)]
        invs = []
        cnts = []
        mascara_total = (1 << (k * (k - 1) // 2 + 2 * k)) - 1
        for mask in incident:
            keys = sub & np.uint64(~mask & mascara_total)
            _, inv, count = np.unique(keys, return_inverse=True, return_counts=True)
            invs.append(inv.astype(np.int32))
            cnts.append(count.astype(np.float64))

        def mv_sub(v: np.ndarray) -> np.ndarray:
            out = np.zeros(len(sub), dtype=np.float64)
            for inv, count in zip(invs, cnts):
                sums = np.bincount(inv, weights=v, minlength=len(count))
                out += sums[inv] / count[inv]
            return out / k

        op_sub = LinearOperator((len(sub), len(sub)), matvec=mv_sub, dtype=np.float64)
        vals_sub = eigsh(op_sub, k=min(2, len(sub) - 1), which="LA", return_eigenvectors=False, tol=1e-9)
        vals_sub = np.sort(vals_sub)[::-1]
        return 1.0 - vals_sub[1] if len(vals_sub) > 1 else 1.0

    resumen = []
    for inds in sorted(grupos.values(), key=len, reverse=True):
        datos = [perfil_estado(int(states[i]), k) for i in inds]
        es = sorted({x[0] for x in datos})
        abs_ = sorted({(x[1], x[2]) for x in datos})
        perfiles = sorted({p for x in datos for p in x[3]})
        gap_comp = gap_bloque(inds)
        resumen.append(
            f"tam={len(inds)} e={es} (alpha,beta)={abs_} perfiles={perfiles} "
            f"gap_comp={gap_comp:.9f} k*gap={k*gap_comp:.6f}"
        )

    def mv(v: np.ndarray) -> np.ndarray:
        out = np.zeros(n, dtype=np.float64)
        for inv, cnt in zip(inversas, cuentas):
            suma = np.bincount(inv, weights=v, minlength=len(cnt))
            out += suma[inv] / cnt[inv]
        return out / k

    op = LinearOperator((n, n), matvec=mv, dtype=np.float64)
    vals = eigsh(op, k=min(4, n - 1), which="LA", return_eigenvectors=False, tol=1e-10)
    vals = np.sort(vals)[::-1]
    return n, componentes, vals, resumen


def main() -> None:
    esperados = {3: 86, 4: 466, 5: 22968}
    filas = []
    for k in (3, 4, 5):
        n, comp, vals, resumen = analizar(k)
        gap = 1.0 - vals[1]
        filas.append((k, n, comp, gap, k * gap))
        print(
            f"k={k}: estados={n}, componentes={comp}, "
            f"lambda={','.join(f'{x:.9f}' for x in vals)}, "
            f"gap={gap:.9f}, k*gap={k*gap:.6f}"
        )
        for j, texto in enumerate(resumen, 1):
            print(f"  comp {j}: {texto}")
    m1 = all(x[2] == 1 for x in filas)
    m2 = all(x[3] > 0 and x[4] >= 0.02 for x in filas)
    m3 = all(x[1] == esperados[x[0]] for x in filas)
    print(f"M1={m1} M2={m2} M3={m3}")
    print("\nDIAGNOSTICO POSTERIOR: rebanadas centrales (q,pa,pb) por separado")
    for k, qs in ((3, (1, 2)), (4, (3,)), (5, (3,))):
        states, incident = estados_compatibles(k)
        perfiles_por_estado = [perfil_estado(int(code), k)[3] for code in states]
        for q in qs:
            for pa in (0, 1):
                for pb in (0, 1):
                    objetivo = (q, pa, pb)
                    sub = states[np.asarray([objetivo in ps for ps in perfiles_por_estado], dtype=bool)]
                    if len(sub) == 0:
                        continue
                    partes = componentes_fibra(sub, incident, k)
                    texto = ", ".join(f"{tam}@gap={gap:.6f}" for tam, gap in partes[:6])
                    print(f"k={k} perfil={objetivo}: estados={len(sub)}, comps={len(partes)}: {texto}")
    print("\nDIAGNOSTICO POSTERIOR: componentes q con fibras de masa >= 2^(-0.75k)")
    for k in (3, 4, 5):
        states, incident = estados_compatibles(k)
        q_por_estado = []
        for code in states:
            perfiles = perfil_estado(int(code), k)[3]
            q_por_estado.append(tuple(sorted({p[0] for p in perfiles})))
        for qs in sorted(set(q_por_estado)):
            # En k=3 hay solapes de q; se reportan como bloque, sin forzar una particion falsa.
            sub = states[np.asarray([x == qs for x in q_por_estado], dtype=bool)]
            if len(sub) < 10:
                continue
            umbral = 2 ** (-0.75 * k)
            partes = componentes_fibra(sub, incident, k, umbral=umbral)
            texto = ", ".join(f"{tam}@gap={gap:.6f}" for tam, gap in partes[:8])
            print(f"k={k} qs={qs}: estados={len(sub)}, comps={len(partes)}: {texto}")


if __name__ == "__main__":
    main()
