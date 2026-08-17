"""Los ATASCADOS: ¿son minimos locales de phi, o artefactos del k chico?

Contexto. C4 en la banda dio: el greedy con k=2 se atasca (m=512, y=19: 5 de 12 fallos
son "atascado", o sea TODO k-swap sube phi estrictamente; los plateaus estan permitidos),
y con k=3 el descenso llega al 100 % en m=256. La disponibilidad ya no es el problema
—hay lambda_k swaps disponibles y lambda_k tiene forma cerrada verificada—; el problema
son los minimos locales de phi.

LA PREGUNTA, y es la filosa: desde una configuracion atascada a k=2, ¿EXISTE un k=3 que
baje? Si siempre existe, los minimos locales son artefactos del k chico y la historia
"el umbral se corre" queda confirmada MECANICAMENTE (no por estadistica de exitos).
Si no existe, hay minimos locales genuinos y la terminacion es un problema real.

Y se mide de paso la estructura del atascado, que es lo que dice que potencial usar:
  phi, spread de grados, cuantos vertices estan fuera del target, y la distancia de
  Hamming minima entre filas del conjunto (¿los atascados son casi-gemelos?).

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (K-1) CONTROL: todo atascado reportado tiene que verificar, por enumeracion completa,
       que NINGUN k-swap de su k baja phi. Es la definicion; si el script reporta uno
       que si bajaba, esta roto.
 (K-2) VEREDICTO: fraccion de atascados-a-k que un (k+1)-swap DESBLOQUEA.
       ~100 % ⟹ los minimos locales son artefactos del k chico: la terminacion sale de
                subir k, y eso es lo que la forma cerrada de lambda_k ya sabe hacer.
       << 100 % ⟹ hay minimos locales genuinos y la TERMINACION es el hueco real.
 (K-3) Se reporta la estructura (phi, spread, #fuera de target, d_min de Hamming) para
       que el resultado diga que potencial habria que usar, no solo si o no.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import random
import sys
import time

from c4_kswaps_enumerados import gnp, phi, swaps_gran1


def degs_de(adj, S, maskS):
    return [(adj[v] & maskS).bit_count() for v in S]


def estructura(adj, m, S, maskS):
    """phi, spread, #fuera del target optimo, y d_min de Hamming entre filas de S."""
    d = degs_de(adj, S, maskS)
    y = len(S)
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    r_opt = min(rs, key=lambda r: sum((x - r) ** 2 for x in d))
    fuera = sum(1 for x in d if x != r_opt)
    dmin = m
    for i in range(y):
        for j in range(i + 1, y):
            h = (adj[S[i]] ^ adj[S[j]]).bit_count()
            if h < dmin:
                dmin = h
    return {"phi": phi(d), "spread": max(d) - min(d), "r_opt": r_opt,
            "fuera_de_target": fuera, "y": y, "dmin_hamming": dmin}


def bajar_hasta_atascar(adj, m, S, k, rng, tope):
    """greedy identico al de C4; devuelve (motivo, S, maskS, pasos)."""
    maskS = 0
    for v in S:
        maskS |= 1 << v
    p = phi(degs_de(adj, S, maskS))
    if p == 0:
        return "inicial", S, maskS, 0
    for paso in range(1, tope + 1):
        sw = swaps_gran1(adj, m, S, k, maskS)
        if not sw:
            return "sin_swaps", S, maskS, paso
        mejorp, mejores = None, []
        for cand in sw:
            pc = phi(cand[4])
            if mejorp is None or pc < mejorp:
                mejorp, mejores = pc, [cand]
            elif pc == mejorp:
                mejores.append(cand)
        if mejorp > p:
            return "atascado", S, maskS, paso
        el = rng.choice(mejores)
        S, maskS, p = el[2], el[3], mejorp
        if p == 0:
            return "ok", S, maskS, paso
    return "tope", S, maskS, tope


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 512
    y = int(sys.argv[2]) if len(sys.argv) > 2 else 19
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    T = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    tope = int(sys.argv[5]) if len(sys.argv) > 5 else 200

    rng = random.Random(82)
    adj = gnp(m, rng)
    print(f"ATASCADOS   m={m} y={y} k={k} (c={y/math.log2(m):.3f})  {T} ensayos, tope={tope}")
    print(f"pregunta: desde un atascado a k={k}, ¿existe un {k+1}-swap que BAJE phi?\n")
    print(f"{'#':>3} {'motivo':>10} {'pasos':>6} {'phi':>5} {'spread':>7} {'fuera':>6} "
          f"{'dmin_H':>7} {'sw_k':>6} {'desbloquea k+1':>15} {'seg':>7}")
    filas = []
    nat = ndes = 0
    for t in range(T):
        t0 = time.time()
        S0 = rng.sample(range(m), y)
        motivo, S, maskS, pasos = bajar_hasta_atascar(adj, m, S0, k, rng, tope)
        est = estructura(adj, m, S, maskS)
        desbloq = ""
        if motivo in ("atascado", "tope"):
            nat += 1
            p = est["phi"]
            # (K-1) control: en "atascado" NINGUN k-swap baja; en "tope" tampoco se
            # encontro uno en `tope` pasos (esta en plateau). Se verifica el caso atascado.
            swk = swaps_gran1(adj, m, S, k, maskS)
            if motivo == "atascado" and any(phi(c[4]) < p for c in swk):
                print("  (K-1) FALLA: habia un k-swap que bajaba")
            # (K-2) el test: ¿algun (k+1)-swap baja?
            sw1 = swaps_gran1(adj, m, S, k + 1, maskS)
            mejor = min((phi(c[4]) for c in sw1), default=None)
            ok = mejor is not None and mejor < p
            desbloq = f"SI (phi {p}->{mejor})" if ok else f"NO (mejor {mejor})"
            ndes += ok
            est["swaps_k1"] = len(sw1)
            est["mejor_phi_k1"] = mejor
        est.update({"motivo": motivo, "pasos": pasos, "desbloquea": desbloq})
        filas.append(est)
        print(f"{t:>3} {motivo:>10} {pasos:>6} {est['phi']:>5} {est['spread']:>7} "
              f"{est['fuera_de_target']:>6} {est['dmin_hamming']:>7} "
              f"{len(swaps_gran1(adj, m, S, k, maskS)):>6} {desbloq:>15} {time.time()-t0:>7.1f}")
        sys.stdout.flush()
        json.dump({"m": m, "y": y, "k": k, "filas": filas},
                  open(f"c4_atascados_m{m}_y{y}_k{k}.json", "w"), indent=1)
    print(f"\n(K-2) atascados: {nat}   desbloqueados por k+1: {ndes}"
          + (f"  = {100.0*ndes/nat:.1f} %" if nat else ""))
    print("LECTURA: ~100 % ⟹ los minimos locales son artefactos del k chico (la terminacion")
    print("sale de subir k). << 100 % ⟹ hay minimos genuinos y la TERMINACION es el hueco.")


if __name__ == "__main__":
    main()
