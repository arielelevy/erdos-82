"""
§6: la cadena MATRICIAL de la dualidad de momentos, auditada.

EL PUNTO EN DISPUTA
-------------------
R1_dualidad_tensor §1 escribe:   |Sum' rho^3| <= Sum' rho^2 <= sigma_max(M)^2
   ==>  parte matricial <= 3m^5 + 6m^4 sigma_max^2 = O(m^5)  bajo B_spec
con la "salvedad de siempre": sigma_max es el del objeto CENTRADO/deflactado cuando el host
tiene spike de densidad o comunidades.

El GATE B (hallazgo B7) tumbo esa salvedad: la cadena usa DOS propiedades de la matriz +-1
CRUDA -- |rho| <= 1 (las filas tienen norma EXACTAMENTE sqrt(m)) y ||M||_F^2 = m^2 -- asi que
sustituir sigma_max por el del objeto centrado NO es valido.
Y el gate dejo flotando un matiz A FAVOR que nadie evaluo: como el contraejemplo a B_spec
global (2com) quedo RETIRADO el 21/08, "la cadena podria cerrarse con B_spec CRUDA sin
refutacion conocida".

LO QUE SE TESTEA ACA: ese matiz.
sigma_max(M) >= |1^T M 1| / m ~ m*|1-2q|  (la direccion de todo-unos), asi que B_spec CRUDA
(sigma_max = O(sqrt m)) EXIGE densidad a O(m^{-1/2}) de 1/2 exacto. La clase C-Ramsey solo da
una ventana de ancho CONSTANTE, q en [1-2^{-2/C}, 2^{-2/C}]. Prediccion: B_spec cruda es FALSA
en clase por DENSIDAD sola, sin comunidades.

⚠ Y la pregunta que decide si eso importa: ¿se infla la COTA o se infla el OBJETO?
   Si Sum' rho^3 mismo es Theta(m^2) a densidad != 1/2, la parte matricial ES Theta(m^6) y
   ninguna cota mejor la salva.

CRITERIOS, FIJADOS ANTES DE CORRER
   (M-1) validez de la cadena en crudo: max|rho| <= 1 y ||M||_F^2 == m^2 EXACTO.
   (M-2) B_spec cruda: sigma_max/sqrt(m) tiene que ser O(1) para que valga. Se mide su
         escalado al doblar m. Si crece como sqrt(m) (o sea sigma_max ~ m), FALLA.
   (M-3) el objeto: Sum' rho^3 / m^2. Si es Theta(1) a q != 1/2, el objeto se infla.
   (M-4) clase: C estimado por PRIMER MOMENTO (no greedy -- el greedy subestima 40-60 %),
         C = max(omega,alpha)/log2(m), y la ventana del cap 2^{-2/C}.
"""
import math
import numpy as np

def gnp_pm1(m, q, seed):
    rng = np.random.default_rng(seed)
    U = rng.random((m, m))
    A = (U < q).astype(np.int8)
    A = np.triu(A, 1); A = A + A.T
    M = np.where(A == 1, -1.0, 1.0)   # x_ij = (-1)^{A_ij}
    np.fill_diagonal(M, 1.0)          # diagonal +1, como en la nota
    return M, A

def clique_indep_primer_momento(m, q):
    om = 2*math.log(m)/math.log(1/q) if 0 < q < 1 else float('inf')
    al = 2*math.log(m)/math.log(1/(1-q)) if 0 < q < 1 else float('inf')
    return om, al

print("§6 -- la cadena matricial en CRUDO. ¿Cierra con B_spec cruda?")
print("="*104)
print(f"{'m':>6} {'q':>5} {'max|rho|':>9} {'||M||F^2/m^2':>13} {'sig_max':>9} "
      f"{'sig/sqrt(m)':>12} {'sig/m':>7} {'|1-2q|':>7} {'Sum\'rho^3/m^2':>15} {'C est':>6} {'en clase?':>10}")
print("-"*104)

filas = []
for q in (0.5, 0.55, 0.6, 0.7):
    for m in (256, 512, 1024):
        M, A = gnp_pm1(m, q, 82)
        fro2 = float((M*M).sum())
        ev = np.linalg.eigvalsh(M)
        sig = float(np.abs(ev).max())
        R = (M @ M) / m
        rho_max = float(np.abs(R).max())
        off = R.copy(); np.fill_diagonal(off, 0.0)
        s3 = float((off**3).sum())
        om, al = clique_indep_primer_momento(m, q)
        hom = max(om, al); C = hom/math.log2(m)
        # el cap: q admisible para ese C es [1-2^{-2/C}, 2^{-2/C}]
        hi = 2.0**(-2.0/C)
        dentro = (1-hi) <= q <= hi
        filas.append((m, q, sig, s3, C))
        print(f"{m:>6} {q:>5.2f} {rho_max:>9.4f} {fro2/m**2:>13.6f} {sig:>9.1f} "
              f"{sig/math.sqrt(m):>12.2f} {sig/m:>7.3f} {abs(1-2*q):>7.3f} "
              f"{s3/m**2:>15.4f} {C:>6.2f} {str(dentro):>10}")

print()
print("[M-1] validez en crudo: max|rho| <= 1 y ||M||_F^2/m^2 == 1 en TODAS las filas")
print("      -> la cadena ES valida para la matriz +-1 cruda. El gate tiene razon en que")
print("         no se puede sustituir, y razon en que en crudo la cadena se sostiene.")
print()
print("[M-2] escalado de sigma_max al doblar m, por densidad:")
for q in (0.5, 0.55, 0.6, 0.7):
    ss = [(m, s) for (m, qq, s, _, _) in filas if qq == q]
    razones = [ss[i+1][1]/ss[i][1] for i in range(len(ss)-1)]
    # sqrt(m): razon 1.41 ; m: razon 2.0
    print(f"      q={q:.2f}: sigma_max = {[f'{s:.0f}' for _,s in ss]}  razones {[f'{r:.2f}' for r in razones]}"
          f"   -> {'~sqrt(m) (B_spec cruda VALE)' if max(razones) < 1.6 else '~m (B_spec cruda FALLA)'}")
print()
print("[M-3] el OBJETO Sum'rho^3 / m^2 por densidad, contra la LEY DERIVADA")
print("      Con rho_off = mu + xi, mu = (1-2q)^2 y Var(xi) ~ 1/m:")
print("         E[rho^3] = mu^3 + 3 mu Var  ==>  Sum'rho^3 / m^2 = mu^3 + 3 mu / m")
print(f"      {'q':>5} {'mu':>7} {'m':>6} {'medido':>12} {'ley':>12} {'razon':>7}")
peor = 0.0
for q in (0.5, 0.55, 0.6, 0.7):
    mu = (1 - 2*q)**2
    for (m, qq, _, s3, _) in filas:
        if qq != q:
            continue
        med = s3 / m**2
        ley = mu**3 + 3*mu/m
        r = (med/ley) if ley else float('nan')
        if ley:
            peor = max(peor, abs(r - 1))
        print(f"      {q:>5.2f} {mu:>7.4f} {m:>6} {med:>12.3e} {ley:>12.3e} {r:>7.3f}")
print(f"      -> la ley ajusta a {100*peor:.1f}% en las celdas con mu > 0")
print()
print("[M-5] y de ahi la parte matricial, en forma cerrada:")
print("      matricial = (6m-8) m^3 Sum'rho^3 + (3m-2) m^4")
print("                = 6 m^6 mu^3 + 18 m^5 mu + 3 m^5 + O(m^4)")
print(f"      {'q':>5} {'m':>6} {'matricial/m^5 predicho':>23} {'nota R1_dualidad_tensor':>24}")
for q in (0.5, 0.55, 0.6, 0.7):
    mu = (1 - 2*q)**2
    for m in (256,):
        pred = 3 + 18*mu + 6*m*mu**3
        ref = ' 2,998 (gnp m=256: 2,974)' if q == 0.5 else ''
        print(f"      {q:>5.2f} {m:>6} {pred:>23.2f} {ref:>24}")
print("      -> a q=1/2 la formula da 3 y la nota mide 2,974/2,998: el baseline queda EXPLICADO.")
print("      -> O(m^5) exige 6 m mu^3 = O(1), o sea |1-2q| = O(m^{-1/6}).")
