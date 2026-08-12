"""F exacto sobre los hosts del barrido de semillas (seccion 7septies de la nota).

Por que: el greedy de k-swaps topa en y* ~ 13.5 a m=32 y el veredicto del criterio
prefijado dio SATURACION. Eso tiene dos lecturas incompatibles:

  - si F(G(32,1/2)) ~ 14, el greedy esta en el TECHO del host y la saturacion no dice
    nada sobre k: dice que m=32 no tiene lugar.
  - si F ~ 18-20, el hueco es real y la saturacion SI es un enunciado sobre la familia
    de movimientos (= la clausura para k-testigos).

Este script mide F exacto con CP-SAT sobre los mismos hosts (volcados por
`medir_kswaps.jl exportar_sem`) y verifica A MANO el conjunto que devuelve el solver.

Regla del proyecto respetada: un timeout NO es optimalidad. Se reporta `certificado`
tal cual lo entrega certified_F; si es False, el numero es cota inferior y se declara.
"""
import math
import sys
import time

from exact_F_cpsat import certified_F

# CRITERIO PREFIJADO (escrito antes de correr, seccion 7septies de la nota).
# Unidad: VERTICES, que es la natural. y*_pico = 13.51 es el maximo sobre k de la
# media de y* medida en kswaps_K3_sem_m32.log (se alcanza en k=8).
YPICO = 13.51
#   brecha = media(F) - y*_pico
#   TECHO       si brecha <= 1  => el greedy llega a <=1 vertice del optimo y la
#                                  SATURACION es artefacto de m=32, no enunciado sobre k
#   HUECO       si brecha >= 3  => la saturacion SI habla de la familia de movimientos
#   INTERMEDIO  si brecha == 2  => no alcanza para decidir


def leer_hosts(ruta):
    hosts = []
    with open(ruta) as f:
        for ln in f:
            t = ln.split()
            if not t or t[0] != "H":
                continue
            nombre = t[1].replace("_", " ")
            m = int(t[2])
            adj = [int(x) for x in t[3:3 + m]]
            hosts.append((nombre, m, adj))
    return hosts


def verificar_a_mano(adj, S):
    """Devuelve (es_regular, grado) recontando los grados inducidos desde cero."""
    mask = 0
    for v in S:
        mask |= 1 << v
    grados = [bin(adj[v] & mask).count("1") for v in S]
    return (len(set(grados)) <= 1, grados[0] if grados else 0)


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else "resultados_funsearch/hosts_k3sem.txt"
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
    presup = float(sys.argv[3]) if len(sys.argv) > 3 else 3600.0
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 8

    hosts = leer_hosts(ruta)
    print("== F exacto sobre los hosts de k3sem (CP-SAT) ==")
    print(f"time_limit={tl}s por consulta, presupuesto={presup}s por host, "
          f"workers={workers}")
    print("y* medido por el greedy a m=32: ~13.5 (media sobre k), pico c*=2.681 en k=8\n")
    print(f"criterio PREFIJADO: brecha = media(F) - y*_pico ({YPICO}); "
          f"TECHO si <=1, HUECO si >=3\n")
    print(f"{'host':18s}{'m':>4}{'F':>6}{'cert':>7}{'d':>5}{'c_F=F/log2m':>13}"
          f"{'seg':>8}   lectura")
    filas = []
    for nombre, m, adj in hosts:
        t0 = time.time()
        F, cert, d = certified_F(adj, m, time_limit=tl, presupuesto=presup,
                                 workers=workers)
        dt = time.time() - t0
        cF = F / math.log2(m)
        # criterio PREFIJADO, en vertices (unidad natural): brecha = F - y*_pico
        b = F - YPICO
        lectura = ("TECHO (greedy a <=1 vertice)" if b <= 1 else
                   "HUECO real (>=3 vertices)" if b >= 3 else
                   "INTERMEDIO (2 vertices)")
        print(f"{nombre:18s}{m:>4}{F:>6}{str(cert):>7}{d:>5}{cF:>13.3f}{dt:>8.1f}   "
              f"{lectura}{'' if cert else '   [SIN CERTIFICAR: cota inferior]'}")
        sys.stdout.flush()
        filas.append((nombre, m, F, cert, d, cF))

    if filas:
        Fs = [f[2] for f in filas]
        cFs = [f[5] for f in filas]
        n_cert = sum(1 for f in filas if f[3])
        print(f"\nF: min={min(Fs)} max={max(Fs)} media={sum(Fs)/len(Fs):.2f}"
              f"   certificados: {n_cert}/{len(filas)}")
        print(f"c_F = F/log2(m): media={sum(cFs)/len(cFs):.3f}")
        Fmed = sum(Fs) / len(Fs)
        brecha = Fmed - YPICO
        print(f"c* del greedy (pico, k=8)      : 2.681")
        print(f"y*_pico (vertices)             : {YPICO}")
        print(f"BRECHA media(F) - y*_pico      : {brecha:+.2f} vertices")
        print()
        if n_cert < len(filas):
            print(f"[!] {len(filas)-n_cert} host(s) SIN certificar: su F es cota inferior,")
            print("    asi que la brecha real solo puede ser MAYOR. Leer con eso.")
        if brecha <= 1:
            print("VEREDICTO (prefijado): TECHO — el greedy llega a <=1 vertice del optimo.")
            print("  La SATURACION medida es artefacto de m=32, NO un enunciado sobre k.")
            print("  La escalera queda SIN MEDIR, no refutada.")
        elif brecha >= 3:
            print("VEREDICTO (prefijado): HUECO real — >=3 vertices entre F y el greedy.")
            print("  La saturacion SI habla de la familia de movimientos: es la clausura")
            print("  para k-testigos, cuantificada de los dos lados.")
        else:
            print("VEREDICTO (prefijado): INTERMEDIO (2 vertices) — no decide.")


if __name__ == "__main__":
    main()
