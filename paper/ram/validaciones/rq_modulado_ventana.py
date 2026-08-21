"""El cociente modulado (F.3(c), genero RQ) para la referencia del CORTE, sobre hosts
que cumplen la ventana operativa (P3).

F.3(c) asume q_uv en [0,456, 0,544] => cada slot aporta un factor q/(1-q) dentro de
(1 +- 0,2), y la distorsion por corrimiento queda en (1+-0,2)^{O(1)}, dentro del poly(k)
que (SMOOTH) tolera.

La pregunta: con la referencia del CORTE (rank r) sobre un host POST-PREPROCESADO
(grados en ventana [q-, q+] = [0,43, 0,57]), q_uv sigue en esa banda?
"""
import numpy as np

B0, QM, QP = 0.20, 0.43, 0.57          # ventana operativa (P3), q+ = 0,570
BANDA_F3 = (0.456, 0.544)              # la que F.3(c) asume


def host_en_ventana(tipo, m, seed):
    """Hosts cuyo perfil de grados cae DENTRO de [QM, QP] — o sea post-(P3)."""
    r = np.random.default_rng(seed)
    if tipo == "gnp":
        d = np.full(m, 0.50)
    elif tipo == "perfil":                       # perfil maximo permitido por la ventana
        d = np.linspace(QM, QP, m); r.shuffle(d)
    elif tipo == "bimodal":                      # dos bloques en los bordes de la ventana
        d = np.where(np.arange(m) < m // 2, QM, QP)
    elif tipo == "twin_ventana":                 # gemelos, pero con grados en ventana
        d = np.full(m, 0.50); d[: m // 8] = QP
    P = np.outer(d, d) / d.mean()
    P = np.clip(P, 0.02, 0.98)
    A = (r.random((m, m)) < P).astype(float)
    A = np.triu(A, 1); A = A + A.T
    return A, d


def ref_corte(A, b0=B0):
    m = A.shape[0]
    qbar = A.sum() / (m * (m - 1))
    Ab = A - qbar * (np.ones((m, m)) - np.eye(m)); np.fill_diagonal(Ab, 0)
    w, V = np.linalg.eigh(Ab)
    fuera = (w ** 2) >= m ** (1 + b0)
    Q = qbar + (V[:, fuera] * w[fuera]) @ V[:, fuera].T
    np.fill_diagonal(Q, qbar)
    return Q, int(fuera.sum()), qbar


print("EL COCIENTE MODULADO CON LA REFERENCIA DEL CORTE, SOBRE HOSTS EN VENTANA")
print(f"ventana (P3) de grados = [{QM}, {QP}]   banda que F.3(c) asume = {BANDA_F3}")
print()
print(f"{'host':>14} {'m':>6} {'r':>3} | {'grados':>14} | {'q_uv rango':>16} "
      f"{'en banda F3':>12} | {'factor slot':>14} {'vs 1,193':>9}")
peor_global = 0.0
for tipo in ("gnp", "perfil", "bimodal", "twin_ventana"):
    for m in (512, 1024):
        A, d = host_en_ventana(tipo, m, 13)
        Q, r, qb = ref_corte(A)
        off = ~np.eye(m, dtype=bool)
        q = np.clip(Q[off], 1e-6, 1 - 1e-6)
        dentro = np.mean((q >= BANDA_F3[0]) & (q <= BANDA_F3[1])) * 100
        # el factor por slot que usa F.3(c): (q/(1-q)) / (qbar/(1-qbar))
        fac = (q / (1 - q)) / (qb / (1 - qb))
        peor = max(fac.max(), 1 / fac.min())
        peor_global = max(peor_global, peor)
        dg = f"[{d.min():.3f},{d.max():.3f}]"
        print(f"{tipo:>14} {m:>6} {r:>3} | {dg:>14} | [{q.min():.3f},{q.max():.3f}]".ljust(72)
              + f" {dentro:>10.2f}% | [{fac.min():.3f},{fac.max():.3f}] {peor:>8.3f}")

print()
print("LECTURA")
print("=" * 78)
print(f"  el factor por slot que F.3(c) declara tolerar:  1,193  (de q en [0,456, 0,544])")
print(f"  el peor factor medido con la referencia del corte:  {peor_global:.3f}")
if peor_global <= 1.193:
    print("  ==> EL CORTE CAE DENTRO DE LO QUE F.3(c) YA COTA. La re-derivacion de RQ para")
    print("      rank r no necesita constantes nuevas: es el mismo enunciado.")
else:
    print(f"  ==> el corte SE PASA por {peor_global/1.193:.2f}x. F.3(c) hay que reescribirlo con")
    print(f"      la banda real, y la distorsion por corrimiento pasa de (1+-0,2)^O(1) a")
    print(f"      (1+-{peor_global-1:.2f})^O(1).")
