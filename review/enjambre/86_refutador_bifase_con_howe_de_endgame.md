# 86 · Refutador: la reducción bifase del paper A con el teorema de Howe como endgame

Procedencia: un agente (Claude Fable 5.2), sin subagentes, **sin gate**. Sesión retomada tras un corte; plazo total
de unos 50 minutos. No leí el informe 72 (no estaba en la carpeta al cerrar). `~/howe82` no se consultó: el
argumento no usa nada del Lean más que el enunciado `F(n)/log n → ∞`.

## 0. El núcleo, con cuantificadores

Leído en `paper/retencion/main.tex`, líneas 174–236 (`def:step`, `thm:reduction`, `rem:uniform`, `cor:weak`):

- **(i)** existen constantes `ρ, θ ∈ (0,1)` con `p = log(1/θ)/log(1/ρ) > 1` (o sea `θ < ρ`) tales que **todo** grafo
  `G` con `spr(G) > 1` tiene un inducido `H` con `|H| ≥ ρ|G|` y `spr(H) ≤ θ·spr(G)`.
- **(ii)** existen `c, γ > 0` tales que todo grafo de spread `≤ 1` en `m` vértices tiene `F ≥ c·m^γ`.
- `thm:reduction`: (i) ∧ (ii) ⟹ `f(n) ≥ c·ρ^{O(1)}·n^{(1−1/p)γ}`.
- `cor:weak`: (i) ∧ [`F ≥ h(m)` en spread `≤ 1`, `h` no decreciente, `h/log m → ∞`] ⟹ `f(n) ≥ h(ρ·n^{1−1/p})`.

El núcleo a matar son dos afirmaciones:

- **N1.** Con Howe (`h(m) := f(m)`, `f(m)/log m → ∞`) en el lugar de (ii), la bifase da una tasa explícita
  mejor que la lectura candidata `log₄` de Howe directo.
- **N2.** Un paso uniforme con retención `ρ > ½` (y `p > 1`) daría `f(n) ≥ n^c`.

## 1. Qué queda probado (de este informe)

**R1 — N1 es REFUTADO (trivialmente dominado). PROBADO, tres líneas, sin constantes.**
`f` es no decreciente: si `|G| = n`, entonces `F(G) ≥ F(G − v) ≥ f(n−1)`. Howe da una cota `F(G) ≥ h(|G|)` para
**todo** grafo, en particular para los de spread `≤ 1`; no da nada extra en spread `≤ 1` (su enunciado no ve el
spread). Entonces la salida de `cor:weak` con Howe de endgame es `f(n) ≥ h(M)` con `M = ρ·n^{1−1/p} < n`, y
`h(M) ≤ h(n)`, que es lo que Howe da aplicado directo a `G`. Para toda `h` no decreciente y toda pareja `(ρ,θ)`,
**la bifase con Howe de endgame nunca supera a Howe sin bifase**; con la lectura candidata
`h(m) = c·log m·(log₄ m)^{a}` (o la de `exp₇`) pierde el factor constante `(1−1/p)` y no cambia ningún iterado.
Cuantificador: vale para todo `n`, toda `(ρ,θ)`, toda `h` monótona. No depende de que (i) sea cierta.
El propio paper lo dice en `rem:uniform` (l. 200–204): si el endgame sólo da la cota general, las dos fases
«componen a eso y nada más»; (ii) débil es «el problema original localizado a spread ≤ 1».
La única forma de que la bifase mejore la tasa es un endgame **específico de spread ≤ 1** estrictamente mejor que
la cota general: eso es el Problema (Q), no el teorema de Howe.

**R2 — N2 tal como está es un non sequitur. PROBADO (lectura del enunciado).**
`n^c` sale de `thm:reduction` sólo con (ii) polinomial (`γ > 0`). Howe es cualitativo (cabecera del 23/12:
«no da tasa»), o sea `γ = 0`. Con retención `> ½` y Howe de endgame la conclusión es la de R1: `f(n) ≥ h(n^{1−1/p})`,
nunca `n^c`. `n^c` necesita (Q) con `γ > 0`, que sigue abierto (y MAPA, P4: #82 ya equivale al endgame en spread
lineal; el endgame es el problema, no un accesorio).

**R3 — La hipótesis (i) con constantes uniformes y `p > 1` es FALSA: `thm:reduction` es vacuo. Entierro citado.**
- Caso `θ ≥ ½` (que incluye toda «retención `> ½`» con `p > 1`... y en general `ρ > θ ≥ ½`):
  `documentos/factory_2026-11-11/CIERRE.md` §1, fila «Barrera para todo `θ ∈ [½,1)`» (C2, autor + gate G1 de un
  agente) y Lema `H_r` (gate A + A2 con CP-SAT + G1): en `H_r(G) = P4[rG, K_r[G], K_r[G], rG]` todo inducido con
  spread `≤ θ·spr` tiene orden `≤ (θ + (1−θ)/(2r))·N`, para **todo** `G` y todo `r ≥ 2`. Dados `ρ > θ ≥ ½`
  constantes, tomar `r > (1−θ)/(2(ρ−θ))`: `H_r(G)` tiene spread `> 1` y no admite el paso `(ρ,θ)`. Es un
  contraejemplo incondicional (no usa ¬#82). También `MAPA.md` l. 108–112 y «Cadena hacia #82», paso 3.
  **Etiqueta que heredo:** probado por su autor con gate de un agente; no lo re-derivé entero (control chico en §4).
  **Precisión, leída en la fuente** (`documentos/factory_2026-11-11/C2/INFORME.md`, fórmulas (3) y (4), l. 83–89):
  para `G` arbitrario la cota lleva un término `θκ_G/(2r)` con `κ_G = spr(G)/|G|`, y la forma sin hipótesis sobre
  `G` es `ρ < θ + 1/(2r)`; la curva **exacta** `ρ_r(θ) = max(½, θ + (1−θ)/(2r))` es para `G` vacío o completo.
  Para refutar (i) alcanza cualquiera de las dos: tomar `G = I_n` (testigo `H_r(I_n)`, sin usar ¬#82) y
  `r > 1/(2(ρ−θ))`. El control de §4 usa justamente `G ∈ {K_1, K_2, I_2}` y coincide con (4).
  La cabecera de C2 dice «sin gate» para T2; el gate G1 figura en `CIERRE.md` §1. La curva (4) no refuta
  `ρ ≤ ½`: para `θ < ½ < ρ` también sirve (da `ρ ≤ max(½, ·)`), y para `θ < ρ ≤ ½` hace falta el caso siguiente.
- Caso `θ < ½` (con `ρ > θ`, permitido por `p > 1` aunque `ρ < ½`): un grafo de spread 2 necesitaría un inducido de
  spread `≤ 2θ < 1`, o sea **regular**, de orden `≥ ρ·m`. Lo niega el Teorema A
  (`documentos/objetivo_2026-11-13/A/INFORME.md`; MAPA l. 74): el uniforme con grados de spread `≤ 2`, no
  constante, densidad constante tiene `F < m^{2/3+δ}` w.h.p. **Etiqueta que heredo:** probado módulo gate de un
  agente. (Alternativa en el repo: T3 de C2, `θ < ½`, gate G4.)
- Consecuencia: para toda pareja constante con `p > 1`, (i) falla. `thm:reduction` y `cor:weak` son implicaciones
  verdaderas con antecedente falso. Lo que queda vivo en el repo es otra cosa: `P_L` con `ε_L → 0` y
  `sup L·ε_L = ∞`, que **equivale** a #82 (CIERRE §1, «Teorema de equivalencia»), o sea no aporta tasa: con #82
  ya probado por Howe, esa equivalencia tampoco da nada nuevo sin un `ε_L` explícito.

## 2. Qué no

- No verifiqué de nuevo las pruebas de `H_r`/C2 ni del Teorema A: se citan con su etiqueta (gate de un agente).
- No decidí si existe un endgame específico de spread `≤ 1` mejor que Howe (Problema (Q)): ABIERTO.
- No leí el informe 72 (ausente).

## 3. Forma más débil que todavía daría `n^c`, y si sobrevive

Para `n^c` por esta arquitectura hacen falta **las dos**: (a) descenso de spread con pérdida total polinomial
`n → n^{1−η}`, y (b) endgame polinomial en spread `≤ 1`.
- (a) con pareja constante: REFUTADO (R3). Con pareja variable `ρ_L = (1+ε_L)/2`, `θ = ½`: la barrera `H_r` fuerza
  `ε_L ≤ 1/r`, y bajo `F` chico la consulta del 10/10 (MAPA l. 243, sin gate) da `ε_L = O(√(C/L))`; tras
  `≈ log₂ n` pasos queda `n·Π(1+ε_L)/2`, que es `n^{o(1)}` salvo `Σ ε_L = Ω(log n)`, imposible con `ε_L → 0`.
  ⟹ por halving de spread, **ni la forma débil da `n^c`**: PROBADO condicionado a la barrera `H_r` citada
  (cuenta: `Π_{L ≤ log₂ n} (1+ε_L)/2 = n^{−1+o(1)}` si `ε_L → 0`).
  Queda sólo «descenso restringido a una familia fija (inducidos de un primo `F`-chico)»: ABIERTO, y MAPA l. 113
  avisa que «inducidos de primos» a secas no restringe.
- (b) es (Q): ABIERTO; Teorema A le pone techo `m^{2/3+o(1)}` en el modelo uniforme de spread `≤ 2`.

## 4. Control chico

Control exhaustivo de la barrera citada en R3 (no prueba nada asintótico; sólo confirma que el objeto citado es el
que uso): en `H_r(G)`, máximo orden de un inducido con `spr ≤ θ·spr(H_r(G))`, contra la cota `(θ+(1−θ)/(2r))·N`.
Corrió en 0,3 s, todos los subconjuntos. **15 casos, 0 violaciones**; la cota es ajustada en tres.

```
G   r  N   spr  θ=1/2: max / cota   θ=3/5: max / cota   θ=3/4: max / cota
K1  2  8   3     4 / 5,0             4 / 5,6             6 / 6,5
K1  3  12  5     6 / 7,0             8 / 8,0             8 / 9,5
K1  4  16  7     8 / 9,0            10 / 10,4           12 / 12,5
K2  2  16  6    10 / 10,0           10 / 11,2           12 / 13,0
I2  2  16  6    10 / 10,0           10 / 11,2           12 / 13,0
```

Lectura: con `G = K1`, la retención a `θ = ½` es exactamente `½` para `r = 2, 3, 4` (ningún paso con `ρ > ½`).
Alcance: `N ≤ 16`, `|G| ≤ 2`; la cota general es la del repo, no este control.

```python
import itertools, sys
from fractions import Fraction as Fr
def subst_P4(G_adj, n, r):
    # H_r(G)=P4[rG, K_r[G], K_r[G], rG]; parts 0..3, each r copies of G
    V=[(part,c,v) for part in range(4) for c in range(r) for v in range(n)]
    idx={x:i for i,x in enumerate(V)}; N=len(V); adj=[0]*N
    for a in V:
        for b in V:
            if a==b: continue
            pa,ca,va=a; pb,cb,vb=b
            if pa==pb:
                if ca==cb: e = (G_adj[va]>>vb)&1
                else: e = 1 if pa in (1,2) else 0
            else: e = 1 if abs(pa-pb)==1 else 0
            if e: adj[idx[a]]|=1<<idx[b]
    return N,adj
def spr(adj,S):
    ds=[bin(adj[i]&S).count('1') for i in range(len(adj)) if S>>i&1]
    return max(ds)-min(ds)
def run(name,G_adj,n,r):
    N,adj=subst_P4(G_adj,n,r); full=(1<<N)-1; s=spr(adj,full)
    best={}
    for S in range(1,1<<N):
        k=bin(S).count('1'); t=spr(adj,S)
        if best.get(t,0)<k: best[t]=k
    for th in (Fr(1,2),Fr(3,5),Fr(3,4)):
        m=max(k for t,k in best.items() if t<=th*s)
        bound=(th+(1-th)/(2*r))*N
        print(name,'r',r,'N',N,'spr',s,'theta',th,'max|S|',m,'cota',float(bound),'OK' if m<=bound else 'VIOLA')
run('K1',[0],1,2); run('K1',[0],1,3); run('K1',[0],1,4)
run('K2',[2,1],2,2); run('I2',[0,0],2,2)
```

Otros contraejemplos del encargo, por qué no hacen falta: `G(n,½)`, Paley y circulantes primos no tocan R1/R2
(que son de enunciado), y para R3 el testigo es `H_r`, una sustitución en `P4` (familia `Q_t[G]` del encargo).
`G ⊔ Ḡ` y el host «código-ventana» no se corrieron.

## Primer paso que falla o falta

El primer paso que falla en el núcleo es **el uso de Howe como hipótesis (ii)**: Howe no distingue spread, y por
monotonía de `f` la composición devuelve a lo sumo lo que Howe da directo (R1). El segundo, independiente: la
hipótesis (i) uniforme con `p > 1` es falsa (R3).

## Siguiente paso concreto

Ninguno por esta ruta. Si se quiere una tasa: (1) recortes dentro de la prueba de Howe (frentes 38–41); (2) si se
insiste en la bifase, el único enunciado no enterrado es (Q) restringido a spread `≤ 1` con cota **mejor que la
general**, que es un teorema nuevo y no una reducción. Además corresponde anotar en `paper/retencion` que (i)
uniforme está refutada por `H_r` (el paper la presenta como Problema (P) abierto): corrección **propuesta, sin aplicar**.

ESTADO: REFUTADO — con Howe de endgame la bifase da `f(n) ≥ h(ρ n^{1−1/p}) ≤ h(n)` (nunca mejor que Howe directo), `n^c` exige un endgame polinomial que Howe no da, y el paso uniforme con `p > 1` es falso por la barrera `H_r` (θ ≥ ½) y el Teorema A (θ < ½), ambos citados con gate de un agente.
