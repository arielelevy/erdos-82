"""Identidad de Fourier para soportes inducidos con grados congruentes modulo 4."""
import itertools
import math


def direct_partition(adj, residue, z=1.0):
    """Z_r(z)=sum z^|S| sobre soportes con grado comun residue mod 4."""
    n = len(adj)
    total = 0.0
    by_size = [0] * (n + 1)
    for support in range(1 << n):
        ok = all((adj[v] & support).bit_count() % 4 == residue
                 for v in range(n) if support >> v & 1)
        if ok:
            size = support.bit_count()
            total += z ** size
            by_size[size] += 1
    return total, by_size


def fourier_partition(adj, residue, z=1.0):
    """Evalua la expansion exacta sobre t en Z_4^V."""
    n = len(adj)
    total = 0j
    for t in itertools.product(range(4), repeat=n):
        support = [v for v, value in enumerate(t) if value]
        support_mask = sum(1 << v for v in support)
        phase = (-residue * sum(t)) % 4
        for v in support:
            phase += t[v] * (adj[v] & support_mask).bit_count()
        term = (z / 4) ** len(support) * (1j ** (phase % 4))
        for w in range(n):
            if t[w]:
                continue
            trace = sum(t[v] for v in support if adj[w] >> v & 1) % 4
            term *= 1 + (z / 4) * (1j ** trace)
        total += term
    return total


def relative_error_bound(adj, z=1.0):
    """Suma triangular de todos los terminos no principales, normalizada."""
    n = len(adj)
    main = (1 + z / 4) ** n
    total = 0.0
    for t in itertools.product(range(4), repeat=n):
        support = [v for v, value in enumerate(t) if value]
        if not support:
            continue
        magnitude = (z / 4) ** len(support)
        for w in range(n):
            if t[w]:
                continue
            trace = sum(t[v] for v in support if adj[w] >> v & 1) % 4
            magnitude *= abs(1 + (z / 4) * (1j ** trace))
        total += magnitude / main
    return total


def entropy_threshold(z=1.0):
    """Raiz de H_2(rho)+rho*log_2(z)=log_2(1+z/4), para z>0."""
    if z <= 0:
        raise ValueError("el umbral entrópico requiere z>0")
    target = math.log2(1 + z / 4)
    lo, hi = 0.0, z / (1 + z)
    for _ in range(80):
        rho = (lo + hi) / 2
        entropy = (-rho * math.log2(rho) - (1 - rho) * math.log2(1 - rho)
                   if 0 < rho < 1 else 0)
        weighted_entropy = entropy + rho * math.log2(z)
        if weighted_entropy < target:
            lo = rho
        else:
            hi = rho
    return lo


if __name__ == "__main__":
    import numpy as np
    from erdos82_core import random_graph

    for n in range(2, 8):
        G = random_graph(n, 0.5, seed=100 + n)
        adj = [sum(1 << u for u in range(n) if G[v, u]) for v in range(n)]
        for residue in range(4):
            direct, _ = direct_partition(adj, residue)
            fourier = fourier_partition(adj, residue)
            assert abs(fourier.imag) < 1e-8
            assert abs(fourier.real - direct) < 1e-8, (n, residue, direct, fourier)
    print("identidad Fourier == conteo directo: OK", flush=True)
    print("umbral de entropia para z=1: rho < %.6f" % entropy_threshold(1.0), flush=True)
