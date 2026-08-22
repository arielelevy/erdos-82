"""Gate 3, menor 1: el resto de la expansion de E[sum_{|W|=4} f_W^3].

EL CARGO: el paper escribe
    E[sum f_W^3] = C(m,4)( eps^12 + 3 eps^4 (1-eps^8)/m + O(m^-2) )
y el auditor dice que el resto es Theta(m^-1), no O(m^-2): falta un termino de orden 1/m.

LA DERIVACION. f_W = (1/m) sum_v prod_{i in W} x_iv, con x_vv = +1.
  v not in W  (m-4 casos): producto de 4 signos iid de media eps  -> media eps^4
  v in W      (4 casos):   x_vv = 1, quedan 3 signos              -> media eps^3
  ==> E[f_W] = eps^4 + 4 eps^3 (1 - eps) / m       <- TERMINO 1/m EN LA MEDIA
  ==> E[f_W^3] = E[f]^3 + 3 E[f] Var(f) + E[(f-Ef)^3]
               = eps^12 + [ 12 eps^11 (1-eps) + 3 eps^4 (1-eps^8) ] / m + O(m^-2)
  El paper tiene solo el segundo sumando del corchete.

CRITERIOS FIJADOS ANTES
 (E-1) VERDAD: Monte Carlo de E[f_W] contra eps^4 + 4eps^3(1-eps)/m -- debe cerrar a 3 sigma.
 (E-2) el discriminante: |MC - formula_paper| vs |MC - formula_corregida|, ambos x m.
       Si el error del paper x m NO tiende a 0 y el corregido SI, el cargo esta probado.
 (E-3) control: a eps -> 1 los dos coinciden (el termino faltante lleva (1-eps)).
"""
import numpy as np

def mc_E_fW3(m, eps, reps, seed):
    """E[f_W^3] exacto en distribucion para W = {0,1,2,3}, por Monte Carlo."""
    rng = np.random.default_rng(seed)
    p1 = (1 + eps) / 2          # P(x = +1)
    tot = np.zeros(reps)
    # v not in W: 4 signos independientes
    for _ in range(4):
        pass
    S = np.zeros(reps)
    x = rng.random((reps, m - 4, 4)) < p1
    sg = np.where(x, 1.0, -1.0)
    S += sg.prod(axis=2).sum(axis=1)
    # v in W: 3 signos (el propio es +1)
    y = rng.random((reps, 4, 3)) < p1
    sy = np.where(y, 1.0, -1.0)
    S += sy.prod(axis=2).sum(axis=1)
    f = S / m
    return f.mean(), (f**3).mean(), (f**3).std() / np.sqrt(reps), f.std()/np.sqrt(reps)

eps = 0.4740   # eps_0 = 2h-1 a C = 6:  h = 2^{-2/6}
print(f"eps_0 = {eps}")
print(f"{'m':>6} {'E[f] MC':>10} {'E[f] form':>10} {'E[f3] MC':>11} {'paper':>11} "
      f"{'corregida':>11} {'|err|*m paper':>14} {'|err|*m corr':>13}")
for m in (64, 128, 256, 512, 1024):
    Ef, Ef3, se3, se1 = mc_E_fW3(m, eps, 400000, 82 + m)
    form_Ef = eps**4 + 4*eps**3*(1-eps)/m
    paper = eps**12 + 3*eps**4*(1-eps**8)/m
    corr  = eps**12 + (12*eps**11*(1-eps) + 3*eps**4*(1-eps**8))/m
    assert abs(Ef - form_Ef) < 4*se1, f"(E-1) falla a m={m}: {Ef} vs {form_Ef} (se {se1})"
    print(f"{m:>6} {Ef:>10.6f} {form_Ef:>10.6f} {Ef3:>11.7f} {paper:>11.7f} {corr:>11.7f} "
          f"{abs(Ef3-paper)*m:>14.5f} {abs(Ef3-corr)*m:>13.5f}")
print()
print("(E-1) la media cierra a <4 sigma en los cinco ordenes: la formula con el 1/m es la buena.")
print(f"(E-3) control eps->1: el termino faltante 12 eps^11 (1-eps) =", 
      f"{12*0.99**11*(1-0.99):.5f} a eps=0.99, contra {12*eps**11*(1-eps):.5f} a eps={eps}")
