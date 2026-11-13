"""Gate GB de las cuentas de G3 §1.3–§1.5 (frente G3, 11/11). Instrumento propio, sólo stdlib.
No escribe archivos. Corre en < 10 s.

(1.3)  AKS-ad-1: c(eps) = 0.5*(eps/6)^((144/eps^2) ln(1/p)), p = 1/2.
(1.4i) iteración de A1': exponente c = 2 ln(1/k) / (2 ln(1/k) + ln(1/mu0)); orden final >= mu0 * n^c.
(1.4ii) spr <= C sqrt(m ln m) ⟹ (1+o(1))-nearly regular o independiente de orden >= m^0.4 (Turán).
(1.5)  exponente del paso a = ln(1/k) / ln(1/(k mu0)), y su monotonía en mu.
"""
import math, random, sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

LN2 = math.log(2)


def log10_c_aks(eps, p=0.5):
    return math.log10(0.5) + (144 / eps ** 2) * math.log(1 / p) * math.log10(eps / 6)


def exp_c(kappa, mu0):
    return 2 * math.log(1 / kappa) / (2 * math.log(1 / kappa) + math.log(1 / mu0))


def iterate_worst(lnn, kappa, mu0, C=1.0, rng=None):
    """Adversario de la iteración de 1.4(i), en logaritmos. Estado (ln m, ln Psi).
    Paso de A1': m <- mu*m con mu in [mu0, 1], Psi <- f*Psi con f <= kappa.
    Sigue mientras spr = Psi*m > C sqrt(m ln m). Devuelve ln(orden final)."""
    lnm, lnpsi = lnn, 0.0
    steps = 0
    while True:
        m_ln = lnm
        spr_ln = lnpsi + lnm
        if spr_ln <= math.log(C) + 0.5 * (lnm + math.log(max(lnm, 1e-300))):
            return lnm, steps
        if lnm < math.log(3):
            return lnm, steps
        if rng is None:
            lnmu, lnf = math.log(mu0), math.log(kappa)        # peor caso declarado
        else:
            lnmu = math.log(mu0) * (rng.random() ** 3)          # mu en [mu0,1]
            lnf = math.log(kappa) * (1 + 2 * rng.random() ** 4)  # f <= kappa
        lnm += lnmu; lnpsi += lnf; steps += 1


def main():
    print("== G3 §1.3: c(eps) de AKS Thm 1.2 con p = 1/2 (log10) ==")
    for eps in (0.5, 0.25, 0.1, 0.05):
        print(f"  eps={eps:<5} log10 c(eps) = {log10_c_aks(eps):,.1f}")
    print("  (traducción: (1+eps)-nearly regular en H o en H̄ ⟹ spr <= eps*delta <= eps*|Y|; densidad máx(q,1-q) >= 1/2 exacto)")

    print("\n== G3 §1.4(i): exponente c y verificación por adversario ==")
    worst_ratio = float("inf"); viol = 0; ntests = 0
    rng = random.Random(20261113)
    for kappa in (0.3, 0.5, 0.7, 0.9):
        for mu0 in (0.01, 0.1, 0.3, 0.5, 0.8):
            c = exp_c(kappa, mu0)
            for lnn in (math.log(10.0 ** e) for e in (6, 12, 24, 48, 96, 200)):
                for trial in range(40):
                    lnfin, steps = iterate_worst(lnn, kappa, mu0, C=1.0, rng=None if trial == 0 else rng)
                    bound = math.log(mu0) + c * lnn
                    ntests += 1
                    # la cuenta de G3 ignora el factor C^2 ln m: lo comparamos con margen ln(ln n) explícito
                    if lnfin < bound - 0.0 - math.log(max(lnn, 1.0)):
                        viol += 1
                    worst_ratio = min(worst_ratio, (lnfin - math.log(mu0)) / lnn / c)
    print(f"  casos: {ntests}; violaciones de 'orden final >= mu0 n^c / ln n': {viol}")
    print(f"  min (ln(final/mu0)/ln n)/c sobre los casos = {worst_ratio:.4f} (G3: >= 1 salvo el factor ln m)")
    for kappa, mu0 in ((0.5, 0.5), (0.5, 0.1), (0.9, 0.5)):
        print(f"  c(kappa={kappa}, mu0={mu0}) = {exp_c(kappa, mu0):.6f}")

    print("\n== G3 §1.4(ii): las dos ramas ==")
    for C in (1.0, 10.0):
        for lm in (20, 50, 100, 200):
            m = 10.0 ** lm
            spr = C * math.sqrt(m * math.log(m))
            Delta = m ** 0.6
            ratio = Delta / (Delta - spr)  # Δ/δ en el peor caso con Δ = m^0.6
            indep = m / (Delta + 1)
            print(f"  C={C:<4} m=1e{lm:<3}: Δ/δ <= {ratio:.6f} (1+O(m^-0.1 sqrt ln m): {1 + C*math.sqrt(math.log(m))*m**-0.1:.6f}); "
                  f"Turán m/(Δ+1) = 1e{math.log10(indep):.2f} >= m^0.4 / 2: {indep >= m**0.4/2}")
    # umbral de m para que la rama densa dé (1+eps) con eps = 0.1, C = 1
    for eps in (0.1, 0.01):
        lo = None
        for e in range(1, 100000):
            L = e * math.log(10)
            x = math.exp(0.5 * (L + math.log(L)) - 0.6 * L)  # sqrt(m ln m)/m^0.6
            if x < 1 and 1 / (1 - x) <= 1 + eps:
                lo = e; break
        print(f"  primer m = 10^k con Δ/δ <= 1+{eps} en la rama densa (C=1): k = {lo}")

    print("\n== G3 §1.5: exponente del paso en spread lineal ==")
    for kappa, gamma in ((0.5, 0.5), (0.5, 0.1), (0.9, 0.9)):
        eps = kappa * gamma
        l10mu0 = log10_c_aks(eps)
        lnmu0 = l10mu0 * math.log(10)
        a = math.log(1 / kappa) / (math.log(1 / kappa) - lnmu0)
        print(f"  kappa={kappa} gamma={gamma}: eps=kappa*gamma={eps}, log10 mu0 = {l10mu0:,.1f}, a = {a:.3e}")
    # monotonía: a(mu) = ln(1/k)/ln(1/(k mu)) crece con mu, así que el peor caso es mu = mu0
    mono = all(math.log(2) / math.log(1 / (0.5 * mu)) <= math.log(2) / math.log(1 / (0.5 * (mu + 0.01))) for mu in [i / 100 for i in range(1, 99)])
    print(f"  a(mu) creciente en mu (kappa=1/2, grilla): {mono}")
    # consistencia: a(rho,theta) con rho = mu, theta = kappa*mu  ==  ln(1/k)/ln(1/(k mu))
    mu, k = 0.3, 0.5
    a_def = 1 - math.log(1 / mu) / math.log(1 / (k * mu))
    print(f"  a(ρ=mu, θ=kappa*mu) = {a_def:.6f} vs ln(1/k)/ln(1/(k mu)) = {math.log(1/k)/math.log(1/(k*mu)):.6f}")

    print("\n== Prop 1.5 de AKS con K = 2: 7K n/log n = 14 n/log n; f(n,c) creciente en c ==")
    print("  (c < 2 ⟹ f(n,c) <= f(n,2) <= 14 n/log n: cuenta de una línea)")


if __name__ == "__main__":
    main()
