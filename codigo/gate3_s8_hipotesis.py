"""Gate 3, grave 1: la S8 dice «ninguna de las dos hipotesis esta implicada por la
hipotesis de Ramsey», con testigo el estrella K_{1,m-1}.

DOS CARGOS del referee:
  (a) el estrella NO ESTA EN CLASE: alpha(K_{1,m-1}) = m-1 >> C log2 m.
  (b) y la afirmacion es FALSA: en clase las dos cotas SE SIGUEN, via Erdos-Szemeredi.

LA DERIVACION que hay que testear (dos lineas):
    (B^2)_uu = sum_w B_uw^2 <= 2 d_u + 2 (d_u/2e)^2 sum_w d_w^2
             <= 2 d_u + 2 d_u^2 Delta / (2e)          [sum d_w^2 <= Delta * 2e]
             <= 2m + 2 m^3/(2e)  =  O(m/q),   q = densidad global
    ||B||_F^2 = sum_u (B^2)_uu = O(m^2/q)
  y Erdos-Szemeredi da q = Omega(1/(C log C)) en clase  ==>  las dos valen con c = c(C).

CRITERIOS FIJADOS ANTES
 (S-1) VERDAD: verificar B = A - d d^T/(2e) simetrica, traza de B nula por filas (sum_w B_uw = 0).
 (S-2) la cadena de desigualdades se verifica TERMINO A TERMINO en cada host (no solo el final).
 (S-3) el estrella: confirmar alpha = m-1 (fuera de clase) Y que la cota O(m/q) lo EXPLICA
       (q ~ 2/m  =>  cota O(m^2), que es justo su (B^2)_cc = Theta(m^2)).
 (S-4) hosts en clase: G(m,1/2), G(m,1/2)+vertice dominante, G(m,1/2)+vertice de grado 1
       (spread maximo dentro de clase). En los tres, (B^2)_uu / m debe quedar acotado.
"""
import numpy as np

def modularidad(A):
    d = A.sum(axis=1).astype(float)
    dos_e = d.sum()
    return A - np.outer(d, d) / dos_e, d, dos_e

def fila(nombre, A):
    m = A.shape[0]
    B, d, dos_e = modularidad(A)
    assert np.allclose(B, B.T), "(S-1) B no simetrica"
    assert np.allclose(B.sum(axis=1), 0, atol=1e-8), "(S-1) filas de B no suman 0"
    b2 = (B**2).sum(axis=1)
    real = b2.max()
    Delta = d.max()
    q = dos_e / (m*(m-1))
    # (S-2) la cadena, termino a termino, en el u que realiza el maximo
    u = int(np.argmax(b2))
    t1 = 2*d[u]
    t2 = 2*(d[u]/dos_e)**2 * (d**2).sum()
    paso1 = t1 + t2
    paso2 = 2*d[u] + 2*d[u]**2*Delta/dos_e
    paso3 = 2*m + 2*m**3/dos_e
    assert real <= paso1 + 1e-6, f"(S-2) falla paso 1 en {nombre}"
    assert paso1 <= paso2 + 1e-6, f"(S-2) falla paso 2 en {nombre}"
    assert paso2 <= paso3 + 1e-6, f"(S-2) falla paso 3 en {nombre}"
    fro = (B**2).sum()
    # alpha y omega exactos por CP-SAT
    from ortools.sat.python import cp_model
    def mayor(M):
        mod = cp_model.CpModel(); x=[mod.NewBoolVar("") for _ in range(m)]
        for i in range(m):
            for j in range(i+1, m):
                if not M[i, j]: mod.AddBoolOr([x[i].Not(), x[j].Not()])
        mod.Maximize(sum(x)); s=cp_model.CpSolver()
        s.parameters.max_time_in_seconds=30; s.parameters.num_search_workers=8
        st=s.Solve(mod)
        return int(s.ObjectiveValue()) if st==cp_model.OPTIMAL else None
    om, al = mayor(A), mayor(1-A-np.eye(m, dtype=A.dtype))
    hom = None if om is None or al is None else max(om, al)
    cap = None if hom is None else hom/np.log2(m)
    print(f"{nombre:>26} {m:>5} {q:>7.4f} {real:>9.1f} {real/m:>8.2f} {paso3:>10.1f} "
          f"{2*m/q:>9.1f} {fro/m**2:>8.2f} {str(hom):>5} {('%.2f'%cap) if cap else '  --':>6}")
    return q, real/m, hom

m = 96
rng = np.random.default_rng(82)
print(f"{'host':>26} {'m':>5} {'q':>7} {'max(B2)uu':>9} {'/m':>8} {'cota 2m+2m3/2e':>10} "
      f"{'2m/q':>9} {'|B|F2/m2':>8} {'hom':>5} {'/log2m':>6}")

def gnp(m, p, seed):
    r = np.random.default_rng(seed)
    A = (r.random((m, m)) < p).astype(np.int8)
    A = np.triu(A, 1); return A + A.T

A0 = gnp(m, 0.5, 82)
fila("G(m,1/2)", A0)

A1 = A0.copy(); A1[0, :] = 1; A1[:, 0] = 1; np.fill_diagonal(A1, 0)
fila("G(m,1/2) + dominante", A1)

A2 = A0.copy(); A2[0, :] = 0; A2[:, 0] = 0; A2[0, 1] = A2[1, 0] = 1
fila("G(m,1/2) + grado 1", A2)

# el estrella: FUERA de clase, y la cota lo explica
S = np.zeros((m, m), dtype=np.int8); S[0, 1:] = 1; S[1:, 0] = 1
q, r, hom = fila("estrella K_{1,m-1}", S)
print()
print(f"(S-3) estrella: hom = {hom} = m-1 = {m-1}  ==>  hom/log2 m = {hom/np.log2(m):.1f},")
print(f"      FUERA de toda clase C-Ramsey con C acotado. Y q = {q:.4f} ~ 2/m,")
print(f"      asi que la cota O(m/q) da O(m^2) -- que es EXACTAMENTE su (B^2)_cc.")
print(f"      ⟹ el estrella no refuta nada: lo excluye la MISMA cota, por densidad.")
