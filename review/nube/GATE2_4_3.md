# GATE2 · Hipótesis 4.3 (encargo 2)

23/12/2026. Revisor: una sesión en la nube, sin subagentes, sobre `0def2c9`. **Dictamen: PASA, dando por supuestas H y K1.**
Gate de un agente, por lectura y rehaciendo las cuentas. No hay ningún paso que falle ni que quede sin decidir.

## Qué leí y qué no
- **Leído:** v2, l. 80–110 y 480–790; `I_hipotesis_4_3.md` y `H_hipotesis_4_1.md` enteros; `K_llt_una_copia.md` entero;
  `controles.py` y `k_controles.py` (sin ejecutarlos).
- **Dado por bueno, sin revisar:** H y la Proposición K1. Leí la prueba de K1 (K §1), pero acá no la dictamino. No abrí los
  PDF de Isaev–McKay ni de Barvinok–Hartigan.
- **Lectura ciega, con esta salvedad:** no abrí ningún `GATE_*.md` ni `gate_*.py`. Sí vi, antes de terminar, los veredictos
  de una línea en las cabeceras de I y K y en `AGENTS.md` («pasa»), y las listas de dónde mirar de I y de K §6. No los
  usé como argumento.

## Qué queda probado (H y K1 supuestas)
Sean `W` simétrica, `L`-Lipschitz, con valores en `[p₀,1−p₀]`; `0 < ε < 1/8`; `w = n^{−1/4}`; `y = ⌈n^{1/2−ε}⌉`.
Existe `C = C(p₀)` y, para cada `(p₀,L,ε)`, existen `n₀` y una sucesión `o(1) → 0`, dependientes sólo de `(p₀,L,ε)`, tales que
para **todo** `n ≥ n₀`, **toda** `x ∈ [0,1]^n`, **toda** ventana `B` de ancho `w`, **todos** `S,S' ⊆ B` con `|S| = |S'| = y` y
**todo** entero `κ = |S∩S'| ∈ [2, y/√log n]`:

    P(A_S ∩ A_{S'} | x) ≤ (1+o(1)) e^{Cκ²/y} P(A_S | x) P(A_{S'} | x).

`C` no depende de `L` porque `L²yw² = O(L²n^{−ε}) ≤ 1` desde `n₀`. `L` entra sólo en `n₀` y en el `o(1)`.

## Punto 1 · Identidad por aristas comunes: PASA
- Con `s_e = η_u+η_v`, la medida inclinada es `P^j(x) = P(x)e^{−Σ s_e x_e}/Z_j`. En `A_{S_j,t}`, `Σ_e s_e x_e = tΣη_u`. Entonces
  `P(A_{S_j,t}) = e^{Λ_j(η)}P^j(A_t)` para **todo** `η`, no sólo el minimizador.
- `E(S)∩E(S') = E_I`. Dado `H`, los eventos de las dos copias dependen de `O_1` y `O_2`, que son disjuntos. En el numerador el peso de
  `H` pasa de `p(H)` a `p¹(H)p²(H)/p(H)`; los factores `e^{Λ_1}e^{Λ_2}` son los mismos que en el denominador y se cancelan. Es exacta.
- El peso total factoriza: `p¹p²/p + (1−p¹)(1−p²)/(1−p) = 1 + (p¹−p)(p²−p)/(p(1−p))`. Desarrollado, da.
- `|p^j_e−p_e| ≤ ¼|s_e| ≤ CR_j` y `|E_I| ≤ κ²/2` dan `exp(Cκ²R₁R₂)`. Los pesos son positivos: se puede sacar el supremo de `G_j` sobre `H`.
- El denominador `P^j(A_t)` no se anula: K1 lo hace positivo con `yt` par y `y ≥ y₁`. Con `yt` impar los dos lados son 0.

## Punto 2 · `|Ξ−Ξ'| ≤ Cκ/y`: PASA
**Entradas de `Q^{−1}`.** K2 y K3 usan (3), que no está en el enunciado de K1 sino en su prueba. La rehíce sin Isaev–McKay.
`Q` tiene diagonal `≥ cy`, el resto en `[0,¼]` y `λ_min ≥ cy` por (2).
- Si `Qx = b` con `‖b‖_∞ ≤ 1`, `|x|₂ ≤ C/√y`. La fila `u` da `cy|x_u| ≤ 1 + ¼√y|x|₂ ≤ C`. Así `‖Q^{−1}‖_∞ ≤ C/y`.
- Con `b = e_v` y `u ≠ v`, `cy|x_u| ≤ ¼‖x‖₁ ≤ C/y`: las entradas fuera de la diagonal son `≤ C/y²`.

Vale (3), con constantes de `p₀`. También rehíce (2): `(y−2)|θ|² − (κ−2)|θ_I|² − (Σ_Iθ)² ≥ (y−2κ)|θ|²`.

**Insumos de la tabla.** Todos dan:
- (7): `Σ_{e∈O}|Δp_e| ≤ C·y·Σδ_u ≤ Cy·2κ²/y`.
- Filas de `Q−Q'`: en `I`, `Cκ` por lo quitado más `C(κ+κ²/y)`; afuera, `Cκ²/y`. El término `κ·κ/y` que K anota en `I` sobra: no hay aristas `I–I` en `O`.
- (8): `(C/y)(Cκ)(C/y) = Cκ/y²`.
- (9): cada `|C_ef|` es suma de cuatro entradas; `Σ_f|C_ef| ≤ 2·y·‖Σ‖_∞ ≤ C` y `Σ_f|ΔC_ef| ≤ 2·y·Cκ/y² = Cκ/y`.
- Wick: `E Z⁴ = 3V²` y `E Z_e³Z_f³ = 9V_eV_fC_ef + 6C_ef³`. Los coeficientes `v(1−2p)/6` y `v(1−6v)/24` son los cumulantes 3 y 4.

| Fila de K2 | Cuenta rehecha | |
|---|---|---|
| `V²` en `Q₄` | `y²` aristas por `(C/y)·(κ/y²)` | `κ/y`, pasa |
| `V_e` en `VVC` | `Σ_e\|ΔV_e\|·max V·Σ_f\|C_ef\| = y²·κ/y²·1/y·C`; igual para `V_f` por simetría | `κ/y`, pasa |
| `C` en `VVC` | `y²·y^{−2}·κ/y` | `κ/y`, pasa |
| `C³` | `Σ_eΣ_f 3max²\|ΔC\| ≤ y²·y^{−2}·κ/y` | `κ/y`, pasa |
| Coeficientes y `E_I` | peso `Cκ²`; `V² ≤ Cy^{−2}`; `Σ_f(VV\|C\|+\|C\|³) ≤ Cy^{−2}` | `κ²/y² ≤ κ/y`, pasa |

Con `κ ≥ 2`, `κ/y ≤ κ²/(2y)`. No se pierde el `1+o(1)` cuando `κ²/y → 0`.

## Punto 3 · Las dos inclinaciones: PASA
- **K3.** La derivada de la baja de grados es `Q(η)`. El flujo `η̇ = Q(η)^{−1}g` baja exactamente `sg` en tiempo `s`. Por (3),
  `‖η̇‖_∞ ≤ C₃‖g‖_∞/y`, con (3) aplicada en `[δ,1−δ]`; el corrimiento de `p̃` es `≤ ½C₃c₃ ≤ δ/2` y no sale del rango. No es circular:
  `C₃` se fija con `δ` y después se achica `c₃`. La unicidad sale de la convexidad estricta.
- **Primera.** `g_u = μ_u−t_j`; por la deriva de la v2 (l. 501), `|μ_u−μ̄| ≤ yLw`. Da `‖η_j‖_∞ ≤ CR_j` y `p^j ∈ [p₀/2,1−p₀/2]` para
  `|Δ_j| ≤ δ₁y`, con `δ₁ = δ₁(p₀)`, y `w ≤ w₀(p₀,L)`.
- **Segunda.** `g_u = deg_H(u) − Σ_{v∈I}p^j_{uv}` en `I` y 0 afuera, porque la primera deja media exacta `t_j`. `|g_u| ≤ κ−1` para todo `H`.
  Da `Cκ/y` en `I` y `Cκ²/y²` afuera, y `p̃ ∈ [p₀/4,1−p₀/4]`. Nada depende de `H` salvo `0 ≤ deg_H ≤ κ−1`, ni de `t_j` salvo el rango.
- El factor de la segunda es `e^{min Λ^O} ≤ e^{Λ^O(0)} = 1`. La suma `yt_j−2|H|` es par. K1 se puede aplicar.

## Punto 4 · Determinantes: PASA
`G_j/P^j(A_t)` lleva `(det Q_j/det Q_O^δ)^{1/2}`; hace falta cota **superior** de `ln det Q_j − ln det Q_O^δ`. La tangente de una función cóncava
en `Q_O^δ` queda por encima: da `Tr((Q_O^δ)^{−1}(Q_j−Q_O^δ))`, que es lo escrito. Es el sentido correcto.
La traza es `Σ_{E_I}v_e z_eᵀ(Q_O^δ)^{−1}z_e + Σ_OΔv_e z_eᵀ(Q_O^δ)^{−1}z_e ≤ (C/y)(κ²+Cκ²)`. La inversa es la del grafo sin `E_I`, cubierta por (3).

## Punto 5 · Suma sobre grados: PASA en los tres tramos
- **Separación.** `κ²R₁R₂ ≤ ½κ²(R₁²+R₂²)` y `κ²L²w² = (κ²/y)L²yw²`. Queda `C'x²Δ_j²`, `x = κ/y`, y la suma doble factoriza.
- **Centro.** `x²log²y = (κ²/y)(log²y/y)`: factor `e^{o(1)κ²/y}`, que tiende a 1 si `κ²/y → 0`.
- **Intermedio.** En `η⁰+α𝟙` cada `s_e` se mueve `2α`: el término cuadrático es `≤ ½·¼·4α²·y(y−1)/2 ≤ ¼α²y²`. Con `α = −2Δ̃/y`, total
  `−2Δ̃²+Δ̃² = −Δ̃²`. Es compatible con la gaussiana del número de aristas, `−Δ̃²/(4v)`, `v ≤ ¼`.
- **`|Ση⁰_u| ≤ C`.** `Σ_e(p_e−p̃_e) = y(μ̄−t⁰)/2`, de módulo `≤ y/2` porque `|t⁰−μ̄| ≤ 1` (en `y` impar los admisibles son los pares).
  `Σ_e s_e = (y−1)Ση⁰`. El error es `(y²/2)(CR)(2CR)`. Al dividir por `(y−1)v̄`: `C(1+yR²) ≤ C(1+L²yw²+1/y) ≤ C`. Pasa.
- **Prefactor.** En el segmento `t⁰→t` los blancos intermedios son vectores reales con `‖g‖_∞ ≤ c₃y`; K3 vale para `g` real. Da
  `Σ|Δv_e| ≤ Cy|Δ̃|` y `|Δ ln det| ≤ C|Δ̃|`, con la concavidad usada desde los dos extremos.
- `Δ² ≤ 2Δ̃²+2` y `C'x² ≤ 1/8` dejan `e^{−¾Δ̃²+C|Δ̃|+C}`; sumado desde `log y−1`, `≤ e^{−½log²y}`.
- **Extremo.** Aristas `ty/2` contra media `μ̄y/2`: desvío `≥ δ₁y²/2`, sobre `≤ y²/2` variables. Hoeffding: `2e^{−δ₁²y²}`. Contra H,
  `(2πy)^{−(y−1)}`, el cociente es `o(1)`, y basta que **uno** de los dos grados sea extremo.

## Punto 6 · Alcance: PASA para lo que pide la v2
- `x` entra sólo por `|p_e−p_{e'}| ≤ 2Lw` en la ventana: no hace falta el «a.a.s. sobre los tipos». El `o(1)` es uniforme en `S,S',κ,x`.
- Cubre lo que usa el Teorema 1.4 de la v2: `1+o(1)` uniforme en `2 ≤ κ ≤ κ₃` y `(1+o(1))e^{Cκ²/y}` en `κ₃ < κ ≤ κ₂`.
- La v2 escribe `COR(w,y)` con `w,y` como parámetros. Lo probado es a sus escalas, no para `w,y` cualesquiera. La prueba usa
  `L²yw² = O(1)`, `Lw → 0`, `y → ∞`, H para el extremo y `κ/y → 0`.

## Observaciones, ninguna bloquea
1. **I solo no alcanza.** Su insumo pide `p̃ ∈ [p₀/2,1−p₀/2]`, y la segunda inclinación puede salir de ahí. K lo corrige con `p₀/4`. Hay que citar K1, no el insumo de I.
2. **(3) debería ir en el enunciado de K1** o como lema aparte: K2, K3 y el determinante la usan. La prueba corta está en el punto 2.
3. **Notación.** En K, `δ` es `p₀/4`, la segunda inclinación, el perfil `δ_u` y, con índice, `δ₁`. Conviene separarlas.
4. **Es asintótica.** `y/√log n ≤ y/32` ya pide `log n ≥ 1024`; `C'/log n ≤ 1/8` agrega otro umbral. No dice nada a `n` alcanzable.
5. En K §4 conviene decir que `n₀` depende de `L` y `ε`, para que «`C` sólo de `p₀`» quede justificado.

## Control numérico propio (opcional, no prueba órdenes)
Escrito desde cero con numpy; corre en unos 5 s. Aserciones: todas pasan.
- **Identidad del punto 1**, por enumeración de la unión, en racionales y con inclinaciones arbitrarias: exacta en `(y,κ) = (4,2), (4,3)`.
- **`y = 24, 48, 80`, `κ` de 2 a `y/5`, perfil inhomogéneo, `H` vacío, lleno, estrella y al azar:** `|ΔΞ|y/κ ≤ 0,48`; `(ln det Q_j − ln det Q_O)y/κ² ≤ 4,6`;
  `max_I|η|·y/κ ≤ 5,4`; afuera `|η|·y²/κ² ≤ 2,4`; `Λ^O ≤ 0` y la desigualdad de concavidad en todos los casos. Los `κ` grandes quedan fuera del rango `y/32` de K1.
- **`Λ_t ≤ Λ_{t⁰}+Δ̃Ση⁰−Δ̃²`** en `y = 40, 160, 640`, `|Δ̃| ≤ 8`: se cumple. `|Ση⁰| ≤ 2,0` en los tres.
- **Cociente exacto de la correlación total**, `W ≡ 0,3`, `κ = 2`: 1,090; 1,063; 1,036; 1,018 en `y = 6, 7, 8, 9`. Con `W ≡ ½` da 1, por complemento.

<details><summary>Script</summary>

```python
import numpy as np, itertools as it, math
from fractions import Fraction as Fr
rng=np.random.default_rng(4343)
# (a) identidad con pesos racionales arbitrarios, enumeracion directa de la union, y=4,k=2 y 3
def ident(y,k):
    S=list(range(y)); T=list(range(k))+list(range(y,2*y-k))
    ES=list(it.combinations(S,2)); ET=list(it.combinations(T,2)); U=sorted(set(ES)|set(ET))
    p={e:Fr(int(rng.integers(2,9)),10) for e in U}
    z=[{u:Fr(int(rng.integers(5,16)),10) for u in V} for V in (S,T)]
    q=[];Z=[]
    for V,E,zz in ((S,ES,z[0]),(T,ET,z[1])):
        n={e:1-p[e]+p[e]*zz[e[0]]*zz[e[1]] for e in E}
        q.append({e:p[e]*zz[e[0]]*zz[e[1]]/n[e] for e in E}); Z.append(math.prod(n.values()))
    f=lambda E,w,x:math.prod((w[e] if x[e] else 1-w[e]) for e in E)
    EI=[e for e in U if e[1]<k]; J={};R={}
    for b in it.product((0,1),repeat=len(U)):
        x=dict(zip(U,b)); r=[]
        for V,E in ((S,ES),(T,ET)):
            d={sum(x[e] for e in E if u in e) for u in V}
            if len(d)>1: break
            r.append(d.pop())
        else:
            r=tuple(r); J[r]=J.get(r,0)+f(U,p,x)
            R[r]=R.get(r,0)+f(ES,q[0],x)*f(ET,q[1],x)/f(EI,p,x)
    for r in J:
        pref=1
        for j,(V,zz) in enumerate(((S,z[0]),(T,z[1]))): pref*=Z[j]/math.prod(zz.values())**r[j]
        assert J[r]==pref*R[r]
    return len(J)
print('identidad exacta, pares de grados:',ident(4,2),ident(4,3))
# (b) inclinaciones, det y Xi
def Qm(P): v=P*(1-P); return v+np.diag(v.sum(1))
def tilt(P0,d):
    y=len(P0);m=P0>0;h=np.zeros(y);L=np.where(m,np.log(np.where(m,P0,.5)/(1-np.where(m,P0,.5))),0)
    for _ in range(80):
        P=np.where(m,1/(1+np.exp(-(L-h[:,None]-h[None]))),0); g=P.sum(1)-d
        if abs(g).max()<1e-11: return h,P
        h=h+np.linalg.solve(Qm(P),g)
    raise SystemExit('no converge')
def Xi(P):
    S=np.linalg.inv(Qm(P)); u,v=np.nonzero(np.triu(P)); p=P[u,v]; w=p*(1-p)
    C=S[np.ix_(u,u)]+S[np.ix_(u,v)]+S[np.ix_(v,u)]+S[np.ix_(v,v)]; V=np.diag(C)
    b=w*(1-2*p)/6
    return 3*(w*(1-6*w)/24*V*V).sum()-.5*b@((9*np.outer(V,V)*C+6*C**3)@b)
print(' y  k  H      |dXi|y/k  dlogdet*y/k2  eta_I*y/k  eta_fuera*y2/k2  Lambda_O')
for y in (24,48,80):
  for k in sorted({2,y//8,y//5}):
    x=rng.uniform(-1,1,y)*y**-.5
    P=.3+.5*(x[:,None]+x[None]); np.fill_diagonal(P,0)
    t=round(P.sum()/y); t+=(t*y)%2
    h1,Pj=tilt(P,np.full(y,t)); X=Xi(Pj); ld=np.linalg.slogdet(Qm(Pj))[1]
    for name in ('vacio','lleno','estrella','azar'):
        H=np.zeros((y,y))
        if name=='lleno': H[:k,:k]=1
        if name=='estrella': H[0,:k]=1
        if name=='azar': H[:k,:k]=rng.random((k,k))<.5
        H=np.triu(H,1);H=H+H.T
        O=Pj.copy();O[:k,:k]=0
        e,PO=tilt(O,t-H.sum(1))
        lam=np.log(np.where(O>0,1-O+O*np.exp(-(e[:,None]+e[None])),1)).sum()/2+((t-H.sum(1))*e).sum()
        assert lam<=1e-9
        D=ld-np.linalg.slogdet(Qm(PO))[1]; A=np.linalg.inv(Qm(PO))
        assert D<=np.trace(A@(Qm(Pj)-Qm(PO)))+1e-9
        print(f'{y:3d}{k:3d} {name:8s}{abs(Xi(PO)-X)*y/k:8.3f}{D*y/k**2:12.3f}{abs(e[:k]).max()*y/k:12.3f}{abs(e[k:]).max()*y*y/k**2:12.3f}{lam:14.3f}')
# (c) Lambda_t <= Lambda_t0 + D*sum(eta0) - D^2 y |sum eta0|
for y in (40,160,640):
    x=rng.uniform(-1,1,y)*y**-.5; P=.3+.5*(x[:,None]+x[None]); np.fill_diagonal(P,0)
    mu=P.sum()/y; t0=round(mu/2)*2
    Lam=lambda t,h:np.log(np.where(P>0,1-P+P*np.exp(-(h[:,None]+h[None])),1)).sum()/2+t*h.sum()
    h0,_=tilt(P,np.full(y,t0)); g=[]
    for D in (-8,-4,-2,2,4,8):
        h,_=tilt(P,np.full(y,t0+D)); g.append(Lam(t0+D,h)-Lam(t0,h0)-D*h0.sum()+D*D)
    print('y',y,'sum eta0 %.3f'%h0.sum(),'max(Lt-Lt0-D*S+D^2)=%.3f (debe ser <=0)'%max(g)); assert max(g)<=1e-6
# (d) cociente exacto de la correlacion total, W=p constante, kappa=2
from functools import lru_cache
@lru_cache(None)
def cnt(d,forb):  # grafos con grados d; forb: arista 0-1 prohibida (sin ordenar los dos primeros)
    if not d: return 1
    s=0;r=d[1:]; c=range(1 if forb else 0,len(r))
    if d[0]>len(c): return 0
    for A in it.combinations(c,d[0]):
        q=[a-(i in A) for i,a in enumerate(r)]
        if min(q,default=0)>=0: s+=cnt(tuple(sorted(q)),False)
    return s
for p in (.5,.3):
  for y in (6,7,8,9):
    N=y*(y-1)//2-1; F=[0,0]
    for h in (0,1):
        for t in range(y):
            if t*y%2 or t<h: continue
            m=t*y//2-h
            F[h]+=cnt((t-h,t-h)+(t,)*(y-2),True)*p**m*(1-p)**(N-m)
    PA=(1-p)*F[0]+p*F[1]; print(f'p={p} y={y} kappa=2 rho={((1-p)*F[0]**2+p*F[1]**2)/PA**2:.5f}')
```

</details>

ESTADO: PASA
