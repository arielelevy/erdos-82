# -*- coding: utf-8 -*-
"""Lema TD-DFT: la clase de firma esta determinada por (q, e(F), alpha, beta).

DERIVACION. Por el Lema Pi, para todo u en F:  pi_u = q+1-(deg_F(u)+1[u~a]+1[u~b]) en
{0,1}. Sumando sobre u en F:
    suma pi_u = (k)(q+1) - (2 e(F) + alpha + beta),      alpha=deg(a,F), beta=deg(b,F)
o sea el NUMERO de vertices en el nivel bajo es AFIN en (e(F), alpha, beta, q). Y como
todos los valores deg_F(u)+u~a+u~b estan en {q,q+1}, el multiconjunto ordenado (la
FIRMA) queda determinado por q y por ese numero. Luego:

    1[F en la clase D]  =  funcion de (q, e(F), alpha, beta)

y por DFT exacta de soporte finito (los cuatro viven en rangos O(y)) esa funcion es
combinacion de O(y^4) caracteres  omega^{j*q + s*e(F) + l*alpha + n*beta}, TODOS de la
familia que Psi/Psi-q ya cubre (caracteres mod-Q de sumas parciales de grados: alpha y
beta son grados hacia a y b; e(F) es la mitad de la suma total de grados internos).

=> T = sum_D eta_D S(D) se reescribe como combinacion polylog de beta mixtos sobre la
   familia ventana-1 COMPLETA: no hace falta condicionar por clase.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-10):
  D1  (q, e(F), alpha, beta) determina la firma ordenada: 0 colisiones (dos cores con
      la misma tupla y distinta firma) sobre todos los hosts y plantillas.
  D2  reciprocamente, #tuplas distintas observadas debe coincidir con #firmas distintas
      (biyeccion en la practica), o ser mayor (refinamiento, tambien sirve).
Si D1 da 0 colisiones, el Lema TD-DFT vale y el hueco de TD_identificacion_Psi se cierra
por DFT en vez de por condicionamiento.

Uso:  python3.13 verificar_TD_dft.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, pc

K, W, NPL = 5, 1, 12


def prueba(nombre, adj, m, seed):
    rng = random.Random(seed)
    col = tot = 0
    ntup = nfir = 0
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        a, b, c = pl
        U0 = [v for v in range(m) if v not in (a, b, c)]
        J0 = tuple(rng.sample(U0, W))
        J0m = 0
        for u in J0:
            J0m |= 1 << u
        Omega = [v for v in U0 if v not in J0]
        mapa = {}
        firmas = set()
        for resto in itertools.combinations(Omega, K - W):
            Fm = J0m
            for u in resto:
                Fm |= 1 << u
            F = J0 + resto
            Pi = perfiles(adj, F, Fm, a, b)
            if not Pi:
                continue
            q = Pi[0][3]
            alpha = pc(adj[a] & Fm)
            beta = pc(adj[b] & Fm)
            eF = sum(pc(adj[u] & Fm) for u in F) // 2
            firma = tuple(sorted(pc(adj[u] & Fm) + ((adj[u] >> a) & 1)
                                 + ((adj[u] >> b) & 1) for u in F))
            tup = (q, eF, alpha, beta)
            firmas.add(firma)
            tot += 1
            if tup in mapa and mapa[tup] != firma:
                col += 1
            else:
                mapa[tup] = firma
        ntup += len(mapa)
        nfir += len(firmas)
    if not tot:
        print(f"{nombre:16s} m={m} sin muestras")
        return
    print(f"{nombre:16s} m={m}  cores={tot:6d}  colisiones={col:4d} "
          f"({100*col/tot:5.2f}%)  D1={'OK' if col == 0 else 'FALLA':5s} | "
          f"#tuplas={ntup:4d} #firmas={nfir:4d} "
          f"D2={'OK' if ntup >= nfir else 'FALLA'}")


if __name__ == "__main__":
    print("D1: 0 colisiones => (q, e(F), alpha, beta) determina la firma => Lema TD-DFT\n")
    for m in (24, 28, 32, 36):
        prueba("G(m,1/2)", gnp(m, 1500 + m), m, 1500 + m)
    prueba("spread(32)", spread_host(32, 7), 32, 1601)
    prueba("twin(32)", twin_host(32, 19), 32, 1602)
