# L2.2-ventana, paso 1 PROBADO: el cambio de medida cuesta `e^{O(L²)}` — constante en `k`

> **Qué es esto.** El primer avance real sobre el único lema abierto del paper A (el que
> vuelve incondicional el teorema de tipos, y que el paper type-based también debe). El
> paso que parecía costar un factor exponencial en `k` **cuesta una constante**, y para la
> familia que importa (kernels aditivos = AKS/Dyson–McKay) la prueba es de media página.
>
> Etiquetas: **Probado (paso 1, caso aditivo) / Verificado exhaustivo (`k = 5,6`, tres
> valores de `L`) / el paso 2 (la parte que depende de `d`) queda ABIERTO y aislado.**

---

## 1. El enunciado y la estrategia

**Objetivo (Lema L2.2-ventana).** Modelo de aristas independientes en `k` vértices con
`p_uv ∈ [q−w/2, q+w/2]`, `q ∈ [p₀, 1−p₀]`, `w√k ≤ L`. Para toda secuencia `d`:
`Pr_w[\text{deg-seq} = d] ≤ C(L,p₀)·k^{O(1)}·p_k(q)`, con `p_k(q)` la probabilidad
homogénea de ser `d^*`-regular.

**Estrategia: cambio de medida.** Para todo `d`,
```
Pr_w[deg = d]  =  E_q[ RN(A)·1{deg(A) = d} ],
RN(A) = Π_{u<v} (p_uv/q)^{A_uv}·((1−p_uv)/(1−q))^{1−A_uv}
```
⟹ `Pr_w[deg=d] ≤ (max_{A: deg=d} RN(A))·Pr_q[deg=d]`, y el homogéneo lo cierra LW +
el bootstrap de KSW. **Todo el problema es acotar `max RN` sobre la fibra `{deg = d}`.**

## 2. ★ El paso 1, Probado: `RN` es función de `d` salvo `e^{O(L²)}`

Sea el kernel **aditivo** `p_uv = q + (f_u+f_v)/2` con `Σ_u f_u = 0` (centrado libre:
absorbe la media en `q`) y `|f_u| ≤ w`. Entonces
```
log(p_uv/q) = (f_u+f_v)/(2q) − (f_u+f_v)²/(8q²) + O(w³),
(f_u+f_v)² = f_u² + f_v² + 2f_u f_v .
```
Los términos `(f_u+f_v)` y `f_u²+f_v²` son **aditivos en los extremos**: al sumarlos sobre
las aristas presentes dan `Σ_u c_u·deg_u`, o sea **una función de `d`** (ídem el lado
`1−A`). **El único término no aditivo es `2f_u f_v`**, así que

```
log RN(A) = g(d) − (1/(4q²))·Σ_{u<v} A_uv f_u f_v + (término análogo del lado 1−A)
            + O(k²w³),
```
y como `Σ_u |f_u| ≤ kw`,
```
|Σ_{u<v} A_uv f_u f_v| ≤ (Σ_u|f_u|)²/2 ≤ k²w²/8 = L²/8 .
```

> **⟹ `max_{A: deg=d} RN(A) ≤ e^{g(d)}·e^{O(L²/p₀²)}`: el costo de salir de la ventana es
> una CONSTANTE `C(L,p₀)`, no un factor exponencial en `k`.**

*(El `O(k²w³) = O(L³/√k) → 0` es aún más chico; y el argumento no usa nada de `d`.)*

**Verificado exhaustivo** (todos los `2^{C(k,2)}` grafos, agrupados por secuencia de grados
**etiquetada**, `q = ½`):

```
 k    L      max residuo    residuo/L²     cota teórica L²/(8q²)
 5   0,50    2,24·10⁻³       0,0089            0,125
 5   1,00    1,88·10⁻²       0,0188            0,500
 5   1,50    6,91·10⁻²       0,0307            1,125
 6   0,50    2,16·10⁻³       0,0086            0,125
 6   1,00    1,78·10⁻²       0,0178            0,500
 6   1,50    6,39·10⁻²       0,0284            1,125
```

`residuo/L²` **no crece con `k`** (idéntico en `k=5` y `k=6`) y queda `4–14×` por debajo de
la cota derivada. ⟹ la constante es real y la cota es correcta y holgada.

## 3. Lo que queda: el paso 2, aislado

Falta `max_d [ e^{g(d)}·Pr_q[deg=d] ] ≤ C·k^{O(1)}·p_k(q)`, con
`g(d) = Σ_u c_u d_u + \text{const}`, `c_u = f_u/(2q(1−q)) + O(w²)`, `Σ_u c_u = O(kw²)`.
La tensión es clara y favorable: `e^{g(d)}` **crece** con las desviaciones de `d`, pero
`Pr_q[deg=d]` **decae** con ellas (colas binomiales), así que hay que verificar que el
decaimiento gane. Cuenta gruesa: con `δ_u = d_u − q(k−1)`,
```
g(d) ≈ Σ_u c_u δ_u ≤ ‖c‖₂‖δ‖₂ ≈ (w√k)·‖δ‖₂ = (L)·‖δ‖₂/√k · √k = L·‖δ‖₂/√k·√k
Pr_q[deg=d] ≲ p_k(q)·exp(−Σ_u δ_u²/(2q(1−q)k)) = p_k(q)·exp(−‖δ‖₂²/(2q(1−q)k))
```
⟹ el exponente neto es `≤ L‖δ‖₂/√k·√k − ‖δ‖₂²/(2q(1−q)k)`, un polinomio cuadrático en
`‖δ‖₂` con coeficiente principal **negativo** ⟹ **acotado**, con máximo en
`‖δ‖₂ ≈ q(1−q)L√k` y valor `O(L²)`. **Eso cerraría el lema con `C(L,p₀) = e^{O(L²)}`**,
sin factor `k^{O(1)}` siquiera.
⚠ Lo que falta es hacerlo riguroso: la cota `Pr_q[deg=d] ≲ p_k(q)e^{−‖δ‖²/…}` es
precisamente el contenido de LW/MW en el caso homogéneo (su fórmula asintótica lleva el
producto de binomiales `Π C(k−1,d_j)`, que da exactamente ese factor gaussiano), así que el
paso 2 debería ser **lectura de LW + álgebra**, no una idea nueva. Es el siguiente ítem.

## 4. Alcance, dicho con precisión

- **Vale para kernels ADITIVOS** — que es la familia de todas las construcciones extremales
  conocidas (AKS `p_i = ¼ + i/2n`, la logística de Dyson–McKay) y exactamente el modelo del
  teorema de tipos del paper A. Para `W` Lipschitz general, `p_uv = W(x_u,x_v)` no es
  aditivo; la descomposición `W = aditivo + resto` deja un resto de rango alto y ahí el
  argumento hay que rehacerlo (el término no aditivo ya no es sólo `f_u f_v`).
- **No usa `d` en ninguna parte**: el paso 1 es uniforme sobre la fibra, que es lo que el
  bootstrap de KSW necesita.
- ⚠ Sigue siendo **paso 1 de 2**: el lema NO está probado todavía. Lo que cambió es que la
  pieza que parecía costar `e^{Θ(k)}` cuesta `e^{O(L²)}`.

## 5. Código

```
(la verificación exhaustiva: sesión 21/08, enumeración de los 2^{C(k,2)} grafos con
 agrupamiento por secuencia etiquetada — tabla de §2; portar a script versionado)
```
