# (COLA-e) ruta A2: ¿se esquiva la cola por punto fijo / bootstrap? — el argumento paso a paso, dónde reaparece la cola, y qué queda

> **Qué es esto (02/09, noche).** Ataque al residuo (4a) de `lema_host_casi_regular` §7–§9: el
> switching agregado de (L-marg) consume conteos de patrones sobre coordenadas de cores
> COMPATIBLES, la uniformidad RMS de `rareza_sesgos_H2` §2 vale para `S` uniforme, y la ruta
> directa (Fourier o CLT local) se rompe en la cola de `e(S)`. La pregunta era si un argumento de
> punto fijo sobre el factor de selección `Λ` cierra sin tocar la cola. Respuesta corta: **el
> bootstrap «un vértice por vez» NO cierra** (paso (B4): el lado backward es puntual en el vértice
> removido y es la misma selección un nivel abajo; sumado sobre el vértice es una tautología), pero
> el análisis deja dos cosas mejores que la pregunta: (1) una **reformulación exacta** del switching
> que muestra que TODO su contenido es «conteo real de completaciones vs modelo producto» sobre
> `(k−1)`-conjuntos admisibles, con un error relativo acotado por Cauchy–Schwarz en `√(Λ_Π·E_S[ẽ])`
> **por un factor `√(1/μ(Π_T))` que el planteo del encargo omitía** y que deja el exponente en
> `(3c/2 + b₀ − 1)/2 = −0,01`; y (2) un **desacople L¹** `Λ_Π − 1 ≤ max_j √(κ_j·(μ_j − 1))` que
> separa la cola en dos objetos sin cores-y-sesgos mezclados: la kurtosis de sesgos `κ_j` (sólo
> host; por una identidad En-K de 4º orden, exacta y verificada, es la **energía aditiva de las
> filas** = rama B) y el momento de solape `μ_j` de dos cores compatibles (sólo familia; el
> análogo host de la decorrelación de pares de (n3)). Y la medición dice algo que el encargo no
> preveía: **la selección INDIVIDUAL `λ_j(J)` es real y grande** (`max λ₁ = 3,5–3,6` contra null
> `1,3–1,6`; `λ_j ≈ 3,5^j`), explicada por la clase `c_v = |N(v)∩J₀|+a_v+b_v` (ventana de dos puntos
> a nivel de vértice, factor `6` entre clases: el modelo producto con perfil la predice), así que la
> versión `sup` de (4a) con constante `e^{0,5j}` es FALSA ya a `j = 1` en gnp, mientras la versión
> L¹ (`Λ_j ≈ 1`, `k3_seleccion_4a`; acá `Λ^{(j)}` mediana `0,99–1,02` a `m = 48`) se mantiene. El
> argumento tiene que ser L¹ de punta a punta.
>
> Etiquetas por sección: §1 **Cuenta (exacta)** · §2 **Cuenta (CS) + corrección al planteo** ·
> §3 **Cuenta (CS) + Probado (identidad En-K-4, 0 fallas)** · §4 **Cuenta + Abierto (el bootstrap
> no cierra; dónde)** · §5 **Medido** (criterios prefijados en `codigo/colae_a2.py`) · §6 lo que
> falta. Código: `codigo/colae_a2.py`; logs: `codigo/resultados_funsearch/colae_a2_gnp.log` (tabla
> principal, En-K-4) y `colae_a2_gnp_v2.log` (diagnóstico §5.1; mismas semillas).

---

## 0. Notación y una corrección de partida

Celda `(a,b,J₀)`, `|J₀| = w`, `F = J₀ ∪ R`, `R ⊆ Ω`, `|R| = r = k − w`, `M = |Ω|`. `𝔉` = cores
compatibles (predicado exacto de `lema_host_anclas.celda`). Para un core `F` y `x ∈ R`:
`T := F∖x` (`|T| = k−1`), `S_T := T ∪ {a,b}` (`|S_T| = k+1`).

⚠ **Corrección de partida (perfil).** El encargo escribe `E_S[e(S)] ≈ 2^k/m + 2^k B/m = o(1)` con
`e(S) = Σ_{J⊆S} bias_J²` **crudos**. En un host `(1+ε)`-casi-regular de densidad `≈ ½`, los sesgos
de orden 1 son `bias_{v} = 1 − 2d_v/m = Θ(ε)`, así que `Σ_{v∈S} bias_v² ≈ kε²/3 = Θ(1)`, **no**
`o(1)`. El modelo de referencia tiene que ser el **producto con perfil** (columnas independientes
con sus densidades `p_v`; base ortonormal `x̃` centrada por columna — la de (H2)), y la energía la
**centrada** `ẽ(S) := Σ_{∅≠J⊆S} b̃_J²`. Ahí sí `E_S[ẽ(S)] ≤ 2^{|S|}(1/m + e√k·m^{−(1−b₀)}) ≈
m^{c+b₀−1} = m^{−0,28}` (`rareza_sesgos_H2` §2, forma centrada). El grado heterogéneo pasa al
término principal (es exactamente el «cociente de dos puntos» con `d_i` de §3 del lema), no al
error. Todo lo que sigue usa `ẽ` y la medida producto `μ_S(π) := Π_{v∈S} p_v^{π_v}(1−p_v)^{1−π_v}`,
con `N̄_S(π) := m·μ_S(π)` y `δ_S(π) := N_S(π)/N̄_S(π) − 1 = Σ_{∅≠J⊆S} b̃_J φ_J(π)`, `{φ_J}`
ortonormal en `L²(μ_S)`. Parseval: `Σ_π μ_S(π)δ_S(π)² = ẽ(S)`.

## 1. Reformulación exacta del switching: sólo hay conteos de completaciones — **Cuenta (exacta)**

> **Observación 1 (Probado, una línea).** Para `T` fijo, la compatibilidad de `F_x := T ∪ {x}`
> depende de `x` **sólo a través de `row_x|_{S_T}`**: `deg_{F_x}(v) = deg_T(v) + A_{vx}` para
> `v ∈ T`, `deg_{F_x}(x) = Σ_{v∈T} A_{xv}`, y los bits `a_x, b_x` están en `S_T`. Idem `h_i(F_x)`
> y `x ∈ N(i)` (`i ∈ J₀ ⊆ T`).

⟹ existe `Π_T ⊆ {0,1}^{S_T}` (patrones **admisibles**) con `F_x ∈ 𝔉 ⟺ row_x|_{S_T} ∈ Π_T`, y su
partición `Π_T = Π¹_T ⊔ Π⁰_T ⊔ Π^{≠}_T` según `(π_i, h_i) = (1,1)`, `(0,0)`, resto. Entonces, por
rebanada `q` (donde `X_i = j_q` está fijo dado `c_i`):

```
   Σ_{F∈A₁^q} (j_q+1)  =  Σ_T Σ_{π∈Π¹_{T,q}} N_{S_T}(π) ,        Σ_{F∈A₀^q} (r−j_q)  =  Σ_T Σ_{π∈Π⁰_{T,q}} N_{S_T}(π) .
```

**Qué hace esto con el switching de §3.3/§7.** El movimiento `(R,x,u) ↦ R − x + y` deja `S_T`
fijo: es una biyección DENTRO de un `S_T`, entre `x` con patrón en `Π¹` e `y` con el patrón
transformado. La identidad de conteo doble `Σ N_fwd = Σ N_bwd` es por eso **tautológica**; todo
el contenido está en evaluar `Σ_{π∈Π} N_{S_T}(π)` contra `Σ_{π∈Π} N̄_{S_T}(π) = m·μ(Π_T)`. En
particular no hacen falta `x, u, y`: la forma final es

```
   |A₁^q|/|A₀^q|  =  ρ̄_q · (1 + E¹_q)/(1 + E⁰_q) ,
   ρ̄_q  :=  [(r−j_q) Σ_T μ(Π¹_{T,q})] / [(j_q+1) Σ_T μ(Π⁰_{T,q})]       (término principal: modelo producto con perfil,
                                                                          T por T; es la cuenta de dos puntos + TILT de §7
                                                                          pasos 2–3, que NO rehago acá)
   E_q   :=  Σ_T μ(Π_{T,q})·e_T / Σ_T μ(Π_{T,q}) ,   e_T := Σ_{π∈Π_T} μ_S(π) δ_S(π) / μ(Π_T)      (error relativo por T)
```

`e_T` es la desviación de patrones **promediada con la medida producto sobre el conjunto
admisible** `Π_T`, y `E_q` su promedio sobre `T` con pesos = conteo predicho. ⟹ **(L-marg) ⟺
`E¹_q − E⁰_q = o(1)` en las celdas típicas** (más la Cuenta de `ρ̄_q`).

**Medido (§5, (A2-4)):** `|Π_T|` tiene mediana **6 de 128** (`k = 6`; `p10 = 2`, `p90 = 6–20`), o
sea `μ(Π_T) ≈ 2^{−4,4}` a `k = 6`; la cuenta (forzados ≈ `k/2` bits, libres ≈ `k/2` con una
restricción de conteo) da `μ(Π_T) ≈ 2^{−k/2}·k^{−1/2}·O(1)` en general. **La fracción admisible es
exponencialmente chica en `k`, o sea `m^{−c/2+o(1)}`.** Éste es el número que el planteo omitía.

## 2. La cota de Cauchy–Schwarz y el exponente — **Cuenta**

Por T: `|Σ_{π∈Π} μ δ| = |⟨1_Π, δ⟩_μ| ≤ ‖1_Π‖_μ ‖δ‖_μ = √(μ(Π_T)) √(ẽ(S_T))` ⟹
`|e_T| ≤ √(ẽ(S_T)/μ(Π_T))`. Agregando con pesos `μ(Π_T)` y otra CS sobre `T`:

```
   |E_q|  ≤  Σ_T √(μ(Π_T)) √(ẽ(S_T)) / Σ_T μ(Π_T)  ≤  √( Λ_Π · E_S[ẽ] / ⟨μ(Π)⟩_adm ) ,
   Λ_Π := avg_{T adm} ẽ(S_T) / E_{S unif}[ẽ(S)]     (selección L¹ de energía por los (k−1)-sets ADMISIBLES),
   ⟨μ(Π)⟩_adm := avg_{T adm} μ(Π_T) .
```

**Exponente.** `E_S[ẽ] ≈ m^{c+b₀−1}`, `⟨μ(Π)⟩ ≈ m^{−c/2}` ⟹

```
   |E_q|  ≲  √Λ_Π · m^{(3c/2 + b₀ − 1)/2} · k^{1/4}   =   √Λ_Π · m^{−0,01} · k^{1/4}      (c = 0,52, b₀ = 0,20).
```

Cierra **si y sólo si `c < (2/3)(1 − b₀) = 0,533`**, y con `c = 0,52` el margen es `0,01` en el
exponente: `k^{1/4} m^{−0,01}` no es `< 1` para ningún `m` realista. En gnp (`avg b̃² ≈ 1/m`, o sea
`b₀ → 0`): exponente `c/4 + (c−1)/2 = −0,11`, cómodo.

⚠ **Corrección al planteo del encargo.** «El conteo doble con CS da un error relativo ≤
`C·√(Λ·E_S[e])`» omite el factor `√(1/μ(Π_T)) = 2^{k/4+o(k)} = m^{c/4}`: la RMS de Parseval es sobre
TODOS los patrones, y el switching sólo visita los admisibles, una fracción `m^{−c/2}`. Sin ese
factor el exponente sería `−0,14` (el mismo margen de Markov de `rareza_sesgos` §2); con él, `−0,01`.
No hay forma de evitarlo con CS: la masa de Fourier de `1_Π` no está concentrada en pocos `J` (la
parte libre es un Krawtchouk central, con masa en todos los niveles `t`), así que la desigualdad es
ajustada salvo por constantes. Lo que SÍ lo evitaría es información sobre **dónde** está la energía de `S_T` entre los
patrones (que no esté concentrada en `Π_T`): selección a nivel de PATRÓN dentro de un `S`, un
objeto nuevo que ninguna hipótesis del repo mira.

## 3. El desacople L¹ de `Λ_Π`: kurtosis de sesgos × solape de cores — **Cuenta (CS) + Probado (identidad)**

Escribo `Λ_Π·E_S[ẽ] = Σ_J b̃_J² P(J ⊆ S_T | T adm) = Σ_J b̃_J² P_unif(J⊆S) λ(J)` con
`λ(J) := P(J⊆S_T | adm)/P_unif(J⊆S)` el **factor de selección individual** (`E_J λ = 1` exacto,
porque `Σ_J P(J⊆S) = 2^{k+1}` de los dos lados). Orden por orden, CS sobre `J` con `|J| = j`:

```
   Λ^{(j)} − 1  =  E_J[ b̃_J² (λ(J) − 1) ] / E_J[b̃_J²]   ≤   √κ_j · √(μ_j − 1) ,
   κ_j := avg_{|J|=j} b̃_J⁴ / (avg_{|J|=j} b̃_J²)²          (kurtosis de los sesgos de orden j: SÓLO host)
   μ_j := E_J[λ(J)²] = E_{T,T' adm indep}[C(|S_T ∩ S_T'|, j)] / E_unif[C(|S∩S'|, j)]     (SÓLO familia)
```

y `Λ_Π ≤ max_j Λ^{(j)} ≤ 1 + max_j √(κ_j(μ_j − 1))`. Es una desigualdad exacta (verificada por celda
en §5 (iii): `0/50` violaciones, holgura grande porque en gnp sesgos y `λ` son independientes).

**Lectura.** Los dos factores son promedios (L¹/L² sobre `J`), ninguno es un `sup`, y ninguno
mezcla cores con sesgos:

- `μ_j − 1 = Var_J λ_j(J)`: cuánto se aparta el solape de dos cores compatibles independientes del
  de dos `k`-sets uniformes. Es **exactamente el análogo host de la decorrelación de pares
  `P_t ≤ γ^t P²` de (n3)** (`vara_n3_decorrelacion` §1–3), que en el ensemble sale del lema de
  fibras por MW. En el host: **Abierto**, medido en §5 (`μ₁ ≈ 1,7–1,8`: `CV(λ₁) ≈ 0,85`; §4 dice
  de dónde sale).
- `κ_j`: 4º momento de los sesgos de orden `j`. **Acá reaparece la cola, y ésta es su forma
  precisa.** Por la generalización de En-K a 4º orden,

> **Identidad (En-K-4) — Probado (dos líneas) + verificado exacto en enteros (8/8, `m = 10, 12`,
> `j ≤ 4`).** `Σ_{|J|=j} bias_J⁴ = m^{−4} Σ_{u,v,w,z} K_j(N_{uvwz}; m)`, con
> `N_{uvwz} := #{i : σ_{ui}σ_{vi}σ_{wi}σ_{zi} = −1}`. *Prueba:* `bias_J⁴ = m^{−4}Σ_{u,v,w,z}Π_{i∈J}
> (σ_uσ_vσ_wσ_z)_i` y `Σ_{|J|=j}Π_{i∈J}τ_i = K_j(#{τ_i = −1}; m)`. ∎

  Como la matriz es simétrica, `1 − 2N_{uvwz}/m = bias_{\{u,v,w,z\}}`: **el 4º momento de los
  sesgos de orden `j` es la transformada de Krawtchouk de orden `j` de los sesgos de orden 4**, y
  por W1 lo dominan las cuádruplas con `|bias_Q| ≈ 1`: `σ_u⊙σ_v⊙σ_w⊙σ_z ≈ cte`, o sea
  `row_u ⊕ row_v = row_w ⊕ row_z` (mod complemento): **cuádruplas aditivas de filas en `F₂^m`**.
  Con (H2) + Markov sólo se sabe `frac{Q : |bias_Q| ≥ ½} ≤ 4e·m^{−0,8}`, y en el escenario que
  satura Markov (`m^{3,2}` cuádruplas degeneradas) `κ_j ≈ m^{−0,8}/(avg b̃²)² ≥ m^{0,8}`: inútil.
  Lo que hace falta es `#{cuádruplas aditivas no triviales} ≤ m^{2+δ}` (contra el trivial
  `≈ 3m²`), que es «las filas no tienen estructura aditiva» = **energía aditiva del conjunto de
  filas ≈ trivial** — un conjunto de `m` puntos en `F₂^ρ` tiene energía `≥ m⁴/2^ρ`, así que pide
  `rank_{F₂} ≥ (2−δ)log₂ m`: es literalmente **(RANK-R) de la rama B**
  (`R1_ramaB_rango_2026-08-22.md`), y el «eslabón 2» de `vara_1r_eta` («cuádrupla aditiva de
  filas») visto desde el otro lado. En gnp `κ_j ≈ 3` (gaussiano; medido `2,7–3,2`, `j ≤ 4`).

⟹ **El desacople relocaliza la cola:** de `P_S(e(S) ≥ t·E e) ≤ e^{−Ω(t)}` sobre `k`-conjuntos
(L∞, `(COLA-e)`) a **un 4º momento de sesgos** (L⁴ sobre `j`-conjuntos, sólo host) que es un
objeto aritmético con nombre en el repo, más un solape de pares (sólo familia). Ninguna de las dos
piezas está probada en el host; las dos son enunciados más chicos y más limpios que (COLA-e).

## 4. El bootstrap «un vértice por vez»: por qué NO cierra — **Cuenta + Abierto**

**(a) El movimiento — Probado (una línea).** Para `F ∈ 𝔉_J := {F ∈ 𝔉 : J ⊆ R}` y `v ∈ J`, el mapa
`F ↦ F − v + y` con `y ∉ F` y **`row_y|_S = row_v|_S`** (copia exacta del patrón, `S = (F∖v)∪{a,b}`)
da `F' ∈ 𝔉_{J∖v}` con el MISMO perfil (`q`, todos los `D`, `α, β`): preserva compatibilidad y saca
`v` de `J`. No hay que flipear bits (el `x→y` de §3.3 con bits `i,u` flipeados es el caso «cambiar
`h_i`»; acá se quiere preservar todo).

**(b) El conteo doble, escrito.**

```
   forward :  Σ_{F∈𝔉_J} ( N_S(row_v|_S) − 1 − m₁(F) )   =   N̄_v |𝔉_J| (1 + E^{fwd}_J) − O(k)|𝔉_J| ,
              E^{fwd}_J = E_{F∈𝔉_J}[ δ_S(row_v|_S) ]              (desviación de patrones EN EL PATRÓN PROPIO de v)
   backward:  Σ_{F'∈𝔉_{J∖v}, v∉F'}  Σ_{y∈R'∖J} [ row_v ≡ row_y  sobre (F'∖y)∪{a,b} ] .
```

El forward es un conteo de patrones y se controla como en §2: `|E^{fwd}_J| ≤ √(ẽ/μ(Π))`-tipo, o
sea `≤ m^{−0,01}√Λ_{J}` con `Λ_J` la selección de energía por la SUBFAMILIA `𝔉_J`. El backward
**no es un conteo de patrones**: para `v` fijo es la indicatriz de que el vértice `v` sea gemelo de
`y` sobre `S_y`, y su término principal `(r−j+1)·2^{−(k+1)}·|𝔉_{J∖v}|` requiere que
`P_{F'∈𝔉_{J∖v}}[S_y ⊆ Agree(v,y)] ≈ P_unif[·]` con `Agree(v,y) = V∖(N(v)ΔN(y))` de tamaño `≈ m/2`:
es **(IND-D) con `D = N(v)ΔN(y)`**, la misma selección que se quería acotar, un nivel abajo y
puntual en `v`. ⛔ **Acá es donde reaparece la cola en la ruta del encargo, y reaparece en forma
L∞ (puntual en el vértice removido), no L¹.**

**(c) ¿Promediar en `v` (L¹) en vez de fijarlo?** Sumando el conteo sobre `v ∉ J'` (con
`J' = J∖v` fijo) el backward vuelve a ser un conteo de patrones (`Σ_v[v ≡ y] = N_{S_y}(row_y) − 1
− m₁`), simétrico al forward — pero entonces la identidad es
`Σ_v |𝔉_{J'∪v}| = (r − j + 1)·|𝔉_{J'}|`, **una tautología** (cada core de `𝔉_{J'}` tiene `r−j+1`
vértices fuera de `J'`). El promedio en `v` de `λ(J'∪v)` es `λ(J')` exacto; lo que el bootstrap
necesita es la DISPERSIÓN de `λ(J'∪v)` en `v`, y esa dispersión es `μ` (§3): el switching por
pasos no da información sobre ella. ⟹ **la versión L¹ del bootstrap es vacía, la versión L∞
es circular.**

**(d) La desigualdad de punto fijo, tal como se planteó, y su resolución formal.** Si se IGNORA
el backward, con `Λ* := sup_{J} Λ_J` sobre subfamilias:
`λ(J)/λ(J∖v) ≤ 1 + C m^{−δ}√Λ*`, `Λ_J ≤ sup_{J⊆J''} λ(J'')/λ(J) ≤ (1 + Cm^{−δ}√Λ*)^{k}` ⟹

```
   Λ*  ≤  exp( C·k·m^{−δ}·√Λ* )        ⟹   Λ* = 1 + o(1)   SI  k·m^{−δ} = o(1) .
```

La resolución es trivial (el punto fijo de `x = e^{ε√x}` tiende a 1). Pero: (i) con `δ = 0,01`,
`k·m^{−δ} = c·log₂m·m^{−0,01} ≫ 1` para todo `m` por debajo de `e^{~10⁴}`; hace falta
`c < 0,533` con holgura real; (ii) el backward no se puede ignorar: es (b). Y (iii), lo que dice
la medición (§5): el `sup` sobre `J` de `λ` **no es `1+o(1)`** ni de lejos — es `≈ 3,5^j` en gnp
por el mecanismo de dos puntos a nivel de vértice (`λ₁(v)` depende de `c_v = |N(v)∩J₀| + a_v + b_v`
y del grado de `v`), y en un host `(1+ε)`-casi-regular con `ε` fijo es `e^{±Θ(ε²k)} = m^{±Θ(ε²c)}`:
**polinomial en `m`**, no `e^{O(j)}`. Así que el objeto `Λ*` (sup) del punto fijo es falso como
hipótesis y el punto fijo, aun si cerrara formalmente, estaría acotando lo que no hace falta acotar.
Lo que hace falta es L¹ (§3), donde el `sup` no aparece.

**(e) Recursión en el TAMAÑO (telescopio) en vez de en `J`.** La otra forma de bootstrap:
`|𝔉| = Σ_T Σ_{π∈Π_T} N(π)/r` y los `T` admisibles son una familia ventana-regular (ventana de 3
valores) un tamaño más abajo, recursivamente hasta `J₀`. Cada nivel aporta `(1 + E_ℓ)` con
`|E_ℓ| ≤ m^{−δ}√Λ^{(ℓ)}`, y `Λ^{(ℓ)}` (selección al nivel `ℓ`) se compara con `Λ^{(ℓ−1)}` con pesos
= completaciones reales `(1 + e_{T'})`: `Λ^{(ℓ)} ≤ Λ^{(ℓ−1)}(1 + Cov_{T'}(1+e_{T'}, ẽ)/E ẽ)` y
`Cov ≤ √(E e²_{T'})·√(Var_adm ẽ)`. **Reaparece `Var_adm[ẽ]/(E ẽ)²`, la cola de `e` en L² sobre
admisibles**, cuyo control por la misma vía pide la selección de `ẽ²`, cuyo control pide la de
`ẽ³`… La jerarquía de momentos sólo termina con una cola exponencial: **(COLA-e) es exactamente
la clausura de esta jerarquía**. Y la cota trivial `ẽ ≤ 2^{k+1}` para cortarla da
`m^{−δ}·m^{0,4}`: no sirve.

## 5. Medido — `codigo/colae_a2.py`, criterios (A2-1..4) prefijados

gnp `p = ½`, `k = 6`, `w = 2`, 30 celdas al azar (`#𝔉 ≥ 20`: 20/30 a `m = 32`, 30/30 a `m = 48`),
enumeración exhaustiva de los `C(M,4)` cores por celda (predicado = `celda` literal, coincidencia
`60/60` celdas). `λ_j(J)` para TODO `J ⊆ Ω`, `|J| = j ≤ 3`. **Null** = subfamilia uniforme de
`|𝔉|` cores sin compatibilidad (3 réplicas), misma estadística: mide la granularidad.

```
                          m = 32 (#F med 106)                        m = 48 (#F med 776)
  j   max λ  null  coc  | p99   null  coc | μ_j   null  coc  | max λ  null  coc  | p99   null  coc | μ_j   null  coc  | e^{0,5j}
  1    3,54  1,58  2,2  | 3,32  1,54  2,2 | 1,81  1,08  1,68 |  3,58  1,30  2,8  | 3,28  1,28  2,6 | 1,72  1,02  1,69 |  1,65
  2   13,02  4,13  3,2  | 8,23  3,34  2,5 | 4,65  1,75  2,65 | 13,90  3,15  4,4  | 8,25  2,40  3,4 | 4,37  1,31  3,34 |  2,72
  3   59,9  24,0   2,5  | 21,1  11,6  1,8 | 21,3  10,9  1,95 | 71,3  19,6   3,7  | 20,7  9,19  2,3 | 20,3  7,46  2,72 |  4,48
  (max λ, p99, μ_j: media sobre celdas; «coc» = compat/null)
  frac{J : λ_j(J) > e^{0,5j}}:  m=32: 0,196 / 0,123 / 0,066 (null 0,023 / 0,034 / 0,078)
                                m=48: 0,188 / 0,116 / 0,067 (null 0,000 / 0,009 / 0,069)
  peor J sobre todas las celdas: m=48  λ₁ = 6,65 (null 1,54), λ₂ = 43,8 (null 5,8), λ₃ = 204 (null 41)
```

```
  criterio                                                        m=32     m=48    lectura
  (A2-1)  max_J λ_j ≤ e^{0,5j}, j=1,2,3                           VIOLA    VIOLA   ya a j=1 (3,5 > 1,65), y no por granularidad
  (A2-1') max y p99 compat ≤ 1,5 × null                           VIOLA    VIOLA   coc 2,2–4,4, estable en m (32 → 48)
  (A2-2)  μ_j compat/null ∈ [0,8, 1,25]                           VIOLA    VIOLA   μ₁ = 1,7–1,8: CV(λ₁) ≈ 0,85
  (A2-3)  κ_j ∈ [2,4] j≤4;  En-K-4 exacta                        OK 3,2/3,0/2,9/3,0   OK 2,7/2,9/3,0/3,0 ; identidad 8/8, 0 fallas
  (A2-4)  |Π_T|/2^{k+1} mediana ∈ [2^{−5}, 2^{−1}]                OK (6/128 = 0,047)   OK (6/128)   p10 = 2, p90 = 6–20, max 20
  ratio conteo real / modelo producto (Nbar < 1: identidad)      med 1,06 [0,83, 1,42]   med 1,09 [1,00, 1,34]
```

**Diagnóstico de la selección individual (gnp, `m = 48`).** `λ₁(v)` por clase `c_v` y el test de
producto `λ₂(u,v)/(λ₁(u)λ₁(v))` con su null: §5.1.

**Desacople (iii), por celda, sesgos centrados sobre `J ⊆ Ω`:**

```
  j   Λ^{(j)} med / max      κ_j^{cell} med    μ_j med    cota 1+√(κ(μ−1)) med    celdas con Λ > cota
  m=32:  1: 0,56 / 1,15          4,97            1,79            3,04                      0/20
         2: 1,09 / 1,32          3,16            4,52            4,25                      0/20
         3: 0,95 / 1,20          2,88           19,1             8,18                      0/20
  m=48:  1: 0,99 / 1,37          2,23            1,66            2,22                      0/30
         2: 1,02 / 1,20          2,87            3,95            3,91                      0/30
         3: 1,00 / 1,16          3,02           16,0             7,72                      0/30
```

**Lectura de lo medido.**

1. **La selección individual es real, grande y de primer orden.** `max_J λ₁ ≈ 3,5` con null
   `1,3–1,6`, estable de `m = 32` a `48`; `λ_j ≈ 3,5^j` (`13`, `60–70`). El 19 % de los vértices
   tiene `λ₁ > e^{0,5}`. Es el mecanismo de dos puntos a nivel de vértice: la ventana que `v`
   tiene que caer depende de `c_v` y de su grado, y `P(deg_R(v) ∈ ventana_v)` varía en un factor
   `≈ 3` entre vértices. ⟹ **(4a) en forma `sup` con constante `0,5` es FALSA en gnp**, y en la
   clase casi-regular la constante crece como `ε²k` (§4(d)). Mi predicción previa (que la
   violación a `j = 3` sería granularidad) era **incorrecta en la causa**: la granularidad
   explica el null (`24`, `20`), no el cociente `2,5–4,4` sobre él.
2. **La selección L¹ sigue siendo `≈ 1`**: `Λ^{(j)}` (peso `b̃²`) mediana `0,95–1,09` a `m = 32` y
   `0,99–1,02` a `m = 48` (máximo por celda `1,37`), consistente con `k3_seleccion_4a` (`1,00 ±
   0,08`). Los `J` con `λ` grande no llevan más energía que los demás: en gnp, sesgos ⊥ `λ`.
   **Ésta es la única forma de (4a) que hay que probar, y la única que el argumento necesita.**
3. **El desacople §3 es válido y flojo**: `0/50` violaciones; la cota `1 + √(κ(μ−1))` da `2,2–8`
   contra `Λ ≈ 1` medido, porque CS paga la correlación máxima posible entre `b̃²` y `λ`, que en
   gnp es cero. Para que el desacople sirva en la clase hacen falta las DOS piezas chicas
   (`κ_j = O(1)`, `μ_j − 1 = O(1)·e^{O(j)}`); alcanza con eso porque el consumidor final es
   `√Λ_Π` y `Λ_Π = O(1)` basta.
4. **`μ_j` está lejos de 1 por la misma heterogeneidad de primer orden**: `μ₁ − 1 = CV²(λ₁) ≈
   0,7`. Un `Var_J λ_j ≤ e^{O(j)}` es lo que el desacople pide y lo que se mide (`μ₂ ≈ 4,4 ≈ μ₁²`
   a menos de granularidad: consistente con `λ_j ≈ Πλ₁` en media cuadrática).
5. `|Π_T|` mediana `6/128`: la fracción admisible es **más chica** que `2^{−k/2} = 1/8` a `k = 6`
   (restricción de conteo y bits `a,b`); en el exponente asintótico es `c/2 + o(1)`.

### 5.1 Diagnóstico refinado (corrida v2, `colae_a2_gnp_v2.log`; mismas semillas, mismas celdas)

**(i) `λ₁(v)` por clase `c_v = |N(v)∩J₀| + a_v + b_v`** (media sobre celdas de la media en la clase / del
máximo en la clase):

```
   c_v      m=32: n  media   max      m=48: n  media   max      ventana de deg_{R∖v}(v) para q≈3 (r−1 = 3 bits)
    0            2  0,22   0,37             2  0,55   0,83      {3}      → P = 1/8
    1            7  0,99   2,04             9  1,25   2,41      {2,3}    → 4/8
    2           12  1,35   3,27            18  1,22   2,97      {1,2}    → 6/8
    3            6  0,83   1,95            12  0,71   1,65      {0,1}    → 4/8
    4            2  0,32   0,43             3  0,23   0,36      {0}      → 1/8
   corr(|deg_Ω(v) − media|, λ₁(v)):  −0,17 (m=32)  −0,05 (m=48)
```

**La selección individual de orden 1 es la ventana de dos puntos a nivel de VÉRTICE, y el modelo
producto con perfil la PREDICE**: `D(v) = c_v + deg_{R∖v}(v) ∈ {q, q+1}` fija, dado `c_v`, la ventana
de `deg_{R∖v}(v)`, y `P(Bin(3,½) ∈ ventana)` va de `1/8` a `6/8` — cociente `6`, medido `1,35/0,22 ≈ 6`
y `1,22/0,23 ≈ 5`. El grado del vértice casi no aporta (`corr ≈ −0,05` a `m = 48`). El máximo dentro
de la clase (`3,0–3,3` contra media `1,2–1,35`) es el resto: granularidad más la adyacencia interna.
⟹ **`λ(J) ≠ 1` no es una desviación del modelo producto: es su término principal** (es lo que
`Π_T` codifica). El objeto que mide la desviación es `λ(J)` contra la predicción del modelo con
perfil, no contra la uniforme; el desacople §3 sigue valiendo tal como está (es CS con cualquier
referencia), pero su factor `μ_j − 1` sobreestima la dispersión «no explicada». Refinamiento
pendiente: definir `λ̂(J) := P(J⊆S_T | adm)/P_prod(J⊆S_T | adm)` y medir `μ̂_j`.

**(ii) Test de producto `λ₂(u,v)/(λ₁(u)λ₁(v))`** sobre los pares con conteo `> 0`, con null:

```
                 m=32 compat (3253 pares)   null (5872)   |   m=48 compat (15362)   null (26640)
   mediana           1,37                    1,13         |        1,22                1,00
   p10 / p90         0,48 / 3,38             0,54 / 2,12  |        0,35 / 3,25         0,53 / 1,65
   media |log|       0,66                    0,44         |        0,73                0,36
```

No es un producto exacto: sobre el null hay un exceso mediano `1,2–1,35` y una dispersión extra
(`media|log|` `0,73` contra `0,36`). Es el término de orden 2 del predicado: `A_uv` entra en las dos
ventanas a la vez (si `u ∼ v`, los dos `D` suben juntos). Consistente con `μ₂ ≈ μ₁²·(1,2–1,4)` de la
tabla principal. Para el desacople §3 esto es `μ_j − 1 ≤ e^{O(j)}` con constante `≈ ln 3,5 + O(1)`:
**dentro de lo que la cota necesita** (`Λ_Π = O(1)` basta), pero NO `e^{0,5j}`.

## 6. Qué falta exactamente

```
1. (L-marg) ⟸ E¹_q − E⁰_q = o(1), y  |E_q| ≤ √(Λ_Π·E_S[ẽ]/⟨μ(Π)⟩): PROBADO como CS (§2); el exponente es
   (3c/2 + b₀ − 1)/2 = −0,01 con c = 0,52, b₀ = 0,20.  Cierra sólo si c < (2/3)(1−b₀); con margen hace falta
   c ≤ 0,45 o b₀ ≤ 0,10, o una hipótesis sobre DÓNDE está la energía de S entre patrones (nuevo objeto).
2. Λ_Π = O(1): Abierto. Desacoplado en κ_j = O(1) (host) y μ_j − 1 ≤ e^{O(j)} (familia), §3, sin sup.
3. κ_j = O(1)  ⟸  #cuádruplas aditivas no triviales de filas ≤ m^{2+δ}  (= (RANK-R), rama B). (H2) NO lo da.
   Es la forma en que reaparece la cola: L⁴ de sesgos de orden j, no L∞ de e(S). Medible en los hosts adversarios.
4. μ_j − 1 ≤ e^{O(j)}: el análogo host de P_t ≤ γ^t P² de (n3). Abierto; gnp lo cumple (μ₁ ≈ 1,7, μ_j ≈ μ₁^j).
5. El bootstrap por vértice NO sustituye a 3–4: backward puntual = (IND-D) (§4b); promediado = tautología (§4c).
6. La recursión en tamaño reintroduce Var_adm[ẽ]/(E ẽ)² y una jerarquía de momentos que sólo cierra con (COLA-e) (§4e).
7. La Cuenta de ρ̄_q (término principal en el modelo producto con perfil, T por T) = §7 pasos 2–3 sobre el modelo
   con perfil: escritura, no rehecha acá.
8. Todo lo medido es gnp, m ≤ 48, k = 6: la clase casi-regular y los adversarios (v5, twin, grados) quedan por correr
   con el mismo script (κ_j y μ_j son baratos; λ_j(J) idem).
```
