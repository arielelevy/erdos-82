# GATE G1 del Lema Agregado (H∞) — §2 y Pasos 1–2 de §3, más §3bis (anclas)

> Gate adversarial de `documentos/lema_agregado_Hinf_2026-09-03.md`, vector G1: §2 (Parseval con el
> modelo producto), Paso 1 (sub-hosts), Paso 2 (conteo doble y término principal) y §3bis (flip
> compensado para anclas, ley conjunta). Script: `codigo/gate_lema_agregado_g1.py` (bloques A, B, C sin
> argumentos; bloque D con `--D`). Criterios fijados en la cabecera del script ANTES de medir. Python
> 3.13 + numpy; logs de las dos corridas en el scratchpad de la sesión (reproducibles: semillas fijas).
> Hosts: `gnp(m, seed)` y `perfil(m, seed, 0.15)` de `colae_a3.py`; predicado de compatibilidad
> literal de `lema_host_anclas.celda` (vía `colae_a3.enumerar` y una versión vectorizada por patrón,
> `compat_patrones`, cruzada contra `enumerar` por las identidades (DIR) en enteros).

## 0. Veredicto en cinco líneas

1. **§2: OK.** Identidad, ortonormalidad y Parseval exactas a `1e−15` sobre TODOS los patrones (12 hosts, `k = 5, 6`, `m = 24..40`, gnp y perfil); `|c_J| = γ^{|J|}` se alcanza (cota ajustada); `|D_S| ≤ (1+γ)^s max|bias̃|` con holgura 10–30×.
2. **Paso 1: GRAVE de redacción, inocuo de fondo.** La identidad escrita (`x̃` centrado en `V`, promedio sobre `U`) es exacta, pero §2 en `U` necesita `x̃^U` centrado EN `U`, y ese recentrado no está en el texto. Se cierra con una expansión exacta (verificada `1e−16`) cuyo residuo es `O(|J|·B²)`, `B = max|bias̃| ≤ (4/ε)m^{−1/2+η}`: segundo orden, sin hipótesis extra. Medido: residuo/escala de primer orden `0,13–0,25` (mediana).
3. **Paso 2 (D externo): OK como identidad, pero (CD) es una TAUTOLOGÍA** (los dos lados son `Σ_T Σ_Π N^D N^{D^c}`) y el cociente NO sale de comparar sus términos principales (idénticos por construcción). Sale de las identidades por lado, (DIR): `(t+1)|A_{t+1}| = Σ_T Σ_{Π_S} N^{D∖T}(π)`. **Consecuencia positiva:** con (DIR) la Cauchy–Schwarz lleva EXACTAMENTE el peso de Parseval `μ̄^D` y **no pierde `γ^{Θ(s)}`**: el obstáculo del Paso 5/5′ y la cláusula «`L = O(1)` niveles» desaparecen.
4. **§3bis, mecánica: OK.** Movimiento sano al 100 % (32.800 movimientos, 4 hosts, `w = 1, 2`: compatible, misma rebanada, `h_i` flipeado, `h_{i′}` intactos), biyección exacta entre cuádruplas forward y backward (multiplicidad 1), (DIR)-anclas exacta con `d₁ = |R∩N(i)|` constante por rebanada. **Corrección de borde:** `N_S` va sobre `V∖(F∪{a,b})`, no «TODO `V∖R`»: los `y ∈ J₀∪{a,b}` que matchean el patrón son el 5–20 % de los movimientos a `m ≤ 48` (`O(k/m)` asintótico, pero el texto los cuenta).
5. **§3bis, término principal y ley conjunta: GRAVE + BLOQUEANTE.** (i) El término principal de anclas es `((r−d₀)/d₁)·Σ_T μ(Π¹_S(T)) / Σ_T μ(Π⁰_S(T))`, una suma sobre los `(k−1)`-conjuntos DEL HOST; que coincida con «el cociente de dos puntos del ENSEMBLE» es un enunciado de conteo de subgrafos de orden `k−1` que el texto AFIRMA y no prueba (en §3 externo las sumas en `T` cancelan; en §3bis no). GRAVE. (ii) «La ley conjunta sale gratis»: condicionar a `h_{J₀∖i}` restringe `Π′_S` por un factor `≈ 2^{−#anclas libres}` (medido: `μ(Π¹∩{h₂=1})/μ(Π¹) ∈ [0, 0,9]`, ancla 2 libre en el 20–65 % de las `T`), y en la franja media `w = Θ(k)` eso vale `m^{−Θ(c)}` dentro de la raíz: el error por condicional NO es `m^{−0,11+η}` y en la parte alta de la franja la cuenta no cierra. BLOQUEANTE tal como está escrito.

---

## 1. (a) §2 — Parseval con el modelo producto: **OK**

Criterios (A1)–(A4) de la cabecera del script, `S` al azar (25 por host), TODOS los `2^s` patrones,
`s = k+1`, `k = 5, 6`, `m = 24, 32, 40`, hosts gnp y perfil (`p_i ∈ [0,25, 0,72]`, `γ` hasta 1,73):

| criterio | qué | peor caso (12 hosts) |
|---|---|---|
| A1 | `max_π |N_S(π) − N̄_S(π)(1+D_S(π))|` | `2,7e−15` |
| A2 | `max_{J,J′} |E_μ̄[c_J c_{J′}] − δ_{JJ′}|` | `2,6e−15` |
| A3 | `|E_μ̄[D_S²] − Σ_{|J|≥2} bias̃_J²|` | `1,8e−15` |
| A4 | `max |c_J(π)|/γ^{|J|}` | `1,0000` (se alcanza: cota ajustada) |
| A4′ | `max|D_S| / ((1+γ)^s max_J|bias̃_J|)` | `0,035–0,109` (holgura 10–30×) |
| — | `max_i |bias̃_{i}|` (orden 1) | `1,6e−16` (centrado exacto) |

Observaciones (no cambian el veredicto):
- La descomposición `[A_ui = a] = p_i^{(a)} + s_a√(p_i q_i) x̃_ui` y los `c_J` son exactamente los de la
  base producto de Bernoulli no simétricas (Walsh sesgado); nada nuevo, y está bien.
- `γ ≤ 1,36` exige `p_i ∈ [0,4, 0,65]` (hipótesis (P1)); los hosts chicos del gate la violan
  (`γ` hasta 1,73) y las identidades igual son exactas: A1–A3 no dependen de la casi-regularidad.
- La cota puntual `|D_S(π)| ≤ m^{0,144+η}` es `> 1`: **los conteos por patrón NO están aproximados
  individualmente**, sólo en `L²(μ̄)` (Parseval). El documento lo usa bien (CS en `L¹`), pero conviene
  decirlo en §2 para que nadie lea `N_S(π) ≈ N̄_S(π)`. A `m = 48`, `s = 6`: `2^s = 64 > m̃ = 42`,
  menos de un vértice por patrón (`rareza_sesgos_H2` §2 ya lo advierte).

## 2. (b) Paso 1 — sub-hosts `U = N(w)ΔN(w′)`: **GRAVE (redacción), inocuo (fondo)**

**Lo que el texto prueba.** Con `x̃` centrado en `V`, `bias̃^U_J := (1/|U|)Σ_{u∈U}Π_{i∈J}x̃_ui` es
combinación de `≤ 4` sesgos sobre `V` con `J′ ⊆ J∪{w,w′}` (B1: exacta a `2e−16`, 40 pares × 6
tamaños × 2 hosts; `Σ|coef|·(m/|U|) ≤ 3,8`, dentro del `4/ε` del texto). Cierto, y coincide con
TD-X-restringido (`TD_cierre` §2.3).

**Lo que §2 en `U` necesita y el texto no da.** La identidad de §2 en el sub-host usa `x̃^U_ui :=
(A_ui − p_i^U)/√(p_i^U q_i^U)` (centrado SOBRE `U`) y `e^U(S) = Σ (bias̃^{U,U}_J)²` con esos `x̃^U`. El
texto sólo dice que `p_i^U ∈ [p₋(1−o(1)), p₊(1+o(1))]`, lo cual no controla `bias̃^{U,U}_J`. Medido
(B3): la fórmula de §2 en `U` con `p` de `V` y `x̃` de `V` **sin** los términos de orden 1 falla por
`0,5–1,0` vértices por patrón (de `|U| ≈ 24–28`); con los términos de orden 1 (`b_i ≠ 0` en `U`) es
exacta. Es decir: la afirmación «§2 vale en el sub-host `U` con sus densidades» es cierta, pero la
transferencia de (H∞) a los sesgos `U`-centrados es un paso que falta.

**El arreglo (dos líneas, verificado exacto a `2,8e−16`, criterio B2).** Con `b_i := bias̃^U_{i} =
(p_i^U − p_i)/√(p_i q_i)` y `a_i := √(p_i^U q_i^U/(p_i q_i))`:
```
   bias̃^{U,U}_J  =  Σ_{J′⊆J}  Π_{i∈J′} a_i^{−1} · Π_{i∈J∖J′} (−b_i/a_i) · bias̃^U_{J′} ,      bias̃^U_∅ := 1 .
```
`b_i` es a su vez combinación de `≤ 4` sesgos `V` de orden `≤ 3` ⟹ `|b_i| ≤ B := (4/ε)m^{−1/2+η}`
bajo (H∞), `a_i = 1 + O(B)`. Con `|bias̃^U_{J′}| ≤ B` para `J′ ≠ ∅`:
```
   |bias̃^{U,U}_J − bias̃^U_J|  ≤  B·[(1+B)^{|J|} − 1] + B^{|J|} + O(|J|B)·B   =  O(|J|·B²)      (|J|B → 0) .
```
Segundo orden: `k·m^{−1+2η} ≪ m^{−1/2+η}`. ⟹ **(H∞) sobre `V` ⟹ (H∞) sobre `U` para los sesgos
`U`-centrados con constante `(4/ε)(1+O(kB))`; no hace falta hipótesis extra.** Medido a `m = 48`
(40 pares, `|J| = 2, 3, 4`, con y sin `w ∈ J`): `|bias̃^{U,U}_J − bias̃^U_J|` mediana `0,008–0,056`
contra la escala de primer orden `|J|·max|b_i|·max|bias̃^U_{J∖i}|` mediana `0,05–0,29`: cociente
`0,13–0,25` (máx `0,82`). `max|b_i|` mediana `0,15–0,23` con `1/√m = 0,144`: el recentrado es
`Θ(m^{−1/2})` como debe.

Dos detalles más del Paso 1:
- El caso `w ∈ J` (que el script también cubre, con `x̃_uw² = 1 + ((1−2p_w)/√(p_w q_w))x̃_uw`) da
  `p_w^U ≠ p_w` en `Θ(1)` (dentro de `N(w)ΔN(w′)` vale `p_w^U + p_{w′}^U = 1`). Para (IND-D) EXTERNO
  no importa porque `w, w′ ∉ S`; hay que decirlo: **el Paso 1 vale para `J ∩ {w,w′} = ∅`**, que es
  lo que se usa tras §3bis.
- Los órdenes: `|J| ≤ s = k+1` en `U` ⟹ `|J′| ≤ k+3 = K`. Consistente.

## 3. (c) Paso 2 (D externo) — conteo doble y término principal: **OK como identidad; (CD) es tautología**

Medido (criterios C2, C3; `D = (N(w)ΔN(w′))∩Ω`, `w, w′ ∈ Ω`, 12 celdas en gnp `m = 40, 48`, `k = 5`):
- (CD) exacta en enteros para todo `t` (p.ej. `[(0,94,94),(1,417,417),(2,756,756),(3,368,368)]`).
- «`Π_S` depende sólo de `S` y la rebanada»: 0 fallas en 3.700–7.100 `T` por celda (para todo `z ∉
  T∪{a,b}`: `compat(T∪z) ⟺ patrón(z) ∈ Π_S(T)`).
- (C1) control de la corrección propia de §3bis: con `D = N(i)∩Ω`, `i ∈ J₀`, la copia pura de patrón
  da **0 movimientos** en 6 celdas (predicho: `A_xi = 1 ≠ 0 = A_yi`). §3bis tiene razón en retirar §3
  para anclas.

**Lo que hay que corregir en el texto.** Los dos lados de (CD) son, agrupando por `T = F∖x`,
`Σ_T Σ_{π∈Π_S(T)} N^{D∖T}_S(π)·N^{D^c∖T}_S(π)`: **la misma expresión** (el script lo imprime como
«término principal izq/der = 1 por construcción»; el gate G2 lo anota igual). Luego «sumado sobre `T`
y comparado con el lado derecho… da el cociente del modelo producto» no es una derivación: los
términos principales de (CD) coinciden idénticamente y no dicen nada sobre `|A_{t+1}|/|A_t|`. El
cociente sale de las identidades **por lado**:
```
   (t+1)·|A_{t+1}|  =  Σ_{T: |T∩D|=t} Σ_{π∈Π_S(T)} N^{D∖T}_S(π) ,        (r−t)·|A_t|  =  Σ_{T: |T∩D|=t} Σ_{π∈Π_S(T)} N^{D^c∖T}_S(π) ,   (DIR)
```
(biyección `(R,x) ↔ (T,z)`; verificadas exactas en enteros en la versión de anclas, criterio D4).
Con §2 en cada sub-host: `Σ_Π N^{D∖T} = |D∖T|·[μ^D(Π_S) + Σ_Π μ̄^D D^D]` y la CS **con el peso exacto
de Parseval** da `|Σ_Π μ̄^D D^D| ≤ √(μ^D(Π_S))·√(e^D(S))`, o sea error relativo `√(e^D(S)/μ^D(Π_S))`
por `T`, y en el agregado `≤ max_T √(e/μ(Π_S(T)))` (o, mejor, `√(e/avg_T μ)` por concavidad). Las
sumas en `T` son las MISMAS arriba y abajo y cancelan; `μ^D(Π_S)/μ^{D^c}(Π_S) = 1 + O(s·B)` por el
recentrado de §2 de este gate. ⟹ `|A_{t+1}|/|A_t| = ρ_hyp(t)·(1+O(m^{−0,11+η}))` **sin ningún factor
`γ^s`**: la «dispersión del peso producto sobre los admisibles» del Paso 5 aparece porque (CD) obliga
a pesar con `μ̄^D·μ̄^{D^c}` en lugar de con `μ̄^D` solo. **La cláusula (5′b) «densidades en `L = O(1)`
niveles» y la alternativa (5′a) `ε ≲ 0,07` son innecesarias.** (Esto toca el vector G2; lo dejo
señalado como corrección propuesta, no verificada por G2.)

Nota sobre el cociente a `m` chico: `ρ_hyp` vs exacto difieren 5–30 % a `m = 40–48` (tabla en el
log); es la trampa del `m` chico (`2^s > m̃`), no un dato sobre el lema. Lo que se verifica a este
`m` son las identidades, no la pequeñez.

## 4. §3bis — anclas con flip compensado

### 4.1 Mecánica: **OK** (D1, D2, D4)

4 hosts gnp (`m = 40; 48 ×3`), `k = 5`, celdas `w = 1` (2 por host) y `w = 2` (2 por host), todas las
rebanadas `(q, pa, pb)` con `A₁, A₀ ≠ ∅`:

| criterio | resultado |
|---|---|
| D1 sanidad: imagen compatible, misma rebanada, `h_i: 1→0`, `h_{i′}` intacto (`w=2`) | **100 %** (30.876 movimientos `w=1`; 1.945 `w=2`) |
| D2 biyección forward `(R,x,u,y)` ↔ backward `(R′−y+x, x, u, y)` como conjuntos; izq = der | **exacta** en las 134 rebanadas |
| D4 (DIR)-anclas `d₁|A₁| = Σ_T Σ_{Π¹} N(π)`, `(r−d₀)|A₀| = Σ_T Σ_{Π⁰} N(π)` con `T` TODOS los `(k−1)`-conjuntos `⊇ J₀` | **exacta en enteros**, 134/134 |
| `d₁ = |R∩N(i)|` constante sobre `A₁(sl)`, `d₀` sobre `A₀(sl)` (`d₀ = d₁−1`) | **0 rebanadas** con variación |

Multiplicidades: cada cuádrupla `(R,x,u,y)` aparece una vez en cada lado; no hay doble conteo. Lo que
NO es constante es el peso `Σ_{x,u} N(π_x⊕e_i⊕e_u)` por core: es el «tilt» de `lema_host` §3.3, y es
exactamente lo que (DIR) resuelve al agrupar por `T` — la versión de anclas de (CD) también es
tautológica (ambos lados = `Σ_T Σ_{(π,u)} N(π)N(π⊕e_i⊕e_u)`) y el cociente sale de (DIR)-anclas:
```
   |A₁(sl)| / |A₀(sl)|  =  ((r−d₀)/d₁) · Σ_T Σ_{Π¹_S(T)} N(π) / Σ_T Σ_{Π⁰_S(T)} N(π) ,
   Π¹_S(T) = {π admisible en sl : π_i = 1, h_i = 1},  Π⁰_S(T) = {π_i = 0, h_i = 0};  ambos exigen base_i(T) := deg_T(i)+A_ai+A_bi = q .
```

### 4.2 Borde: **corrección de texto** (D3)

«`N_S(π)` sobre TODO `V∖R`» es falso: el patrón `π_x⊕e_i⊕e_u` tiene bit `i` = 0 = `A_ii`, así que
**`y = i` matchea** siempre que `A_i|_{S_x∖i} = A_x|_{S_x∖i}⊕e_u`; ídem `y ∈ J₀∖i` con `A_xy = 0`, e
`y ∈ {a,b}`. Medido: `y ∈ J₀∪{a,b}` que matchean = **222/2.026, 356/1.794 (m=40); 628/4.856,
767/3.970, 525/3.750, 687/3.433 (m=48)** — 5–20 % de los movimientos. Asintóticamente es `O(k/m)`
relativo y cancela en el cociente, pero el enunciado debe decir `N^{V∖(F∪{a,b})}_S`. (La copia pura
de §3 lo tenía bien: `D^c∖R`.)

### 4.3 Término principal: **GRAVE** (D5 + cuenta)

El texto: «El término principal es el del modelo producto **con la ventana**, es decir el cociente de
dos puntos del ENSEMBLE — que T-ens calcula». Lo que (DIR)+§2 dan es
```
   |A₁|/|A₀|  =  ((r−d₀)/d₁) · [ Σ_T μ(Π¹_S(T)) / Σ_T μ(Π⁰_S(T)) ] · (1 + O(√(e/μ))) ,    T = (k−1)-conjuntos ⊇ J₀ del HOST con base_i(T) = q ,
```
una razón de sumas sobre las `T` **del host**, pesadas por la masa producto de sus completaciones
admisibles. En §3 (D externo) los `Σ_T` son iguales arriba y abajo y cancelan; en §3bis `Π¹ ≠ Π⁰` y
**no cancelan**: `μ(Π¹(T))/μ(Π⁰(T))` depende de `G[T∪{a,b}]` (cuántos bajos tiene `T`, quiénes son
libres, etc.). Que `Σ_T μ(Π¹)/Σ_T μ(Π⁰)` del host coincida con `E_ens[Σ_T μ(Π¹)]/E_ens[Σ_T μ(Π⁰)]` es
la afirmación «la distribución empírica de las estructuras inducidas de `k−1` vértices (más las filas
`a, b`) del host, restringida a las casi-compatibles, es la del modelo producto» — un enunciado de
**conteo de subgrafos de orden `k−1`**, no de conteo de patrones por columna, y el documento no lo
prueba ni lo enuncia. «El análisis del error es EL MISMO de §3» es falso justo en este punto.

Cómo podría cerrarse (esbozo, NO verificado): pelar `T` un vértice a la vez — `Σ_T f(T) =
(1/(k−1−w))Σ_{T′}Σ_π N_{T′∪{a,b}}(π) f(T′,π)` — y aplicar §2 + CS en cada uno de los `k−1−w` niveles,
con error relativo `√(e(S_j)/μ(Π^{(j)}(T′)))` por nivel, donde `Π^{(j)}` son los patrones de `z` que
dejan a `T′∪z` completable en `j` pasos más (más masa que `Π_S`: menos coordenadas forzadas). Costo:
factor `k` en el error (`k·m^{−0,11+η}`, sigue siendo `o(1)`), órdenes `≤ k+1` (dentro de `K`), y
**una versión del Paso 4 (masa admisible `≥ m^{−c/2}`) en cada nivel**, que hay que enunciar y
probar. Es trabajo real, no «el mismo análisis».

Medición (D5, `m = 48`, `k = 5`, `w = 1`, 6 celdas, rebanadas con `|A₁|, |A₀| ≥ 30`): `|exacto /
principal − 1|` mediana `0,10–0,33`, máx `0,58`; con `p ≡ ½` en lugar de las densidades del host,
peor (`0,11–0,72`). A este `m` no es diagnóstico de nada (menos de un vértice por patrón), y no separa
«host ≠ ensemble» de «§2 no aproxima a `m = 48`». Lo que decide este ítem es la cuenta de arriba.

### 4.4 «La ley CONJUNTA sale gratis»: **BLOQUEANTE tal como está escrito** (D6 + cuenta)

El argumento: el cociente de dos puntos de `h_i` **condicionado a `h_{J₀∖i}`** es el mismo conteo
doble «restringido a esa configuración (una restricción sobre `Π′_S`, del mismo tipo), y vale con el
mismo error»; encadenando, `(1+O(m^{−0,11+η}))^w`. Lo que se omite: **la restricción achica la masa
admisible**, y el error es `√(e/μ)`. Para `T = F∖x` y ancla `i′ ∈ J₀∖i`, `h_{i′} = [base_{i′}(T) +
π_{i′} = q+1]`: si `base_{i′}(T) ∈ {q−1, q+1}`, `h_{i′}` está fijado por `T` (costo 0 en `π`, la `T`
sale de la familia o queda entera); si `base_{i′}(T) = q` («ancla libre», equivale a `A_{xi′} =
h_{i′}`), fijar `h_{i′}` fija `π_{i′}` y **multiplica la masa por `≈ ½`**. Medido a `m = 48`, `w = 2`
(criterio D6): ancla 2 libre en el **20–65 %** de las `T` usadas (típico `≈ 0,5`), y
`μ(Π¹∩{h₂=1})/μ(Π¹)` toma valores en **`[0,00, 0,91]`** según la rebanada (`0,00` cuando el número
de altos `n_alto = k−q−1+pa+pb` de la rebanada es 1: `h_i = 1 ⟹ h₂ = 0`, dependencia total). O sea,
condicionar a UNA ancla ya mueve la masa en factores `O(1)` no acotados cerca de 1.

Cuenta en la franja media (`εk ≤ w ≤ (1−ε)k`, `vara_teorema_ensemble` §0): condicionar a las `w−1`
otras anclas cuesta en masa `≈ 2^{−#libres}`, `#libres ≈ (w−1)/2` típico, `w−1` en el peor `T`. Con la
CS agregada (concavidad: lo que entra es `avg_T μ`): `avg_T 2^{−#libres} ≈ (3/4)^{w−1}`. Entonces:
```
   error por condicional  ≈  √( e / (μ(Π_S)·(3/4)^{w}) )  =  m^{−0,11+η} · (4/3)^{w/2}  =  m^{−0,11+η} · m^{0,108·(w/k)}
   w = k/2:   m^{−0,056+η}      (cierra sólo si η < 0,056, y con margen nulo)
   w → k:     m^{−0,002+η}      (NO cierra)
   peor T (todas libres), cota uniforme max_T:  m^{−0,11+η}·2^{w/2} = m^{−0,11+η+0,26·(w/k)}  — falla ya en w ≈ 0,42k .
```
⟹ La tasa «`(1+O(m^{−0,11+η}))^w`» es falsa: el exponente por condicional se degrada linealmente en
`w/k` y en la mitad alta de la franja media el argumento no cierra. La afirmación «la paridad
`(−1)^{Σh_i}` es la del ensemble `(1+o(1))`: T-ens + esto = la vara del lado host» no está probada.

Salida constructiva (no verificada): **no encadenar**. La paridad admite una (DIR) firmada directa,
`r·Σ_{F∈celda,sl}(−1)^{Σh_i(F)} = Σ_T Σ_{π∈Π_S(T)} N^{V∖S}(π)·(−1)^{h(T,π)}` (todo `x ∈ R`, `r`
constante), cuyo error por §2+CS es `√(e/avg_T μ(Π_S))` **sin costo de condicionamiento**. Pero el
término principal pasa a ser `Σ_T Σ_Π μ̄(π)(−1)^{h(T,π)}` sobre las `T` del host, con cancelación
(es una fracción `≈ tasa^{…}` del no-firmado): toda la carga cae en el ítem 4.3 (host `Σ_T` =
ensemble), ahora en versión firmada, donde la precisión relativa hace falta a escala de la señal
firmada y no del total. Ésa es la frontera real del lema para la vara; §3bis la declara resuelta.

## 5. Correcciones exactas al texto

1. **§2, tras la cota puntual:** agregar «La cota puntual es `> 1`: los `N_S(π)` no están aproximados
   individualmente; sólo su `L²(μ̄)` (Parseval). Todo uso posterior es en `L¹` vía CS.»
2. **Paso 1, reemplazar** «§2 vale en el sub-host `U` con sus densidades `p_i^U` (que por
   casi-regularidad y (H∞) a orden 3 están en …)» **por** la expansión del recentrado (§2 de este
   gate): `bias̃^{U,U}_J = Σ_{J′⊆J} Π_{J′}a_i^{−1}Π_{J∖J′}(−b_i/a_i)·bias̃^U_{J′}`, `b_i = bias̃^U_{i} =
   O((4/ε)m^{−1/2+η})` por (H∞) a orden 3, luego `bias̃^{U,U}_J = bias̃^U_J + O(|J|B²)` ⟹ (H∞) en `U`
   para los sesgos `U`-centrados con constante `(4/ε)(1+O(kB))`. Y restringir a `J∩{w,w′} = ∅` (en
   `N(w)ΔN(w′)` vale `p_w^U + p_{w′}^U = 1`, `Θ(1)` lejos de `p_w`).
3. **Paso 2, reemplazar** «sumado sobre `T` y comparado con el lado derecho (mismo `Σ_{Π_S}`, con
   `D ↔ D^c`), da el cociente» **por** las identidades (DIR) por lado y la observación de que (CD) es
   `Σ_T Σ_Π N^D N^{D^c}` en ambos lados. Reescribir Pasos 3–5 con el peso `μ̄^D` solo: error
   `√(e^D(S)/μ^D(Π_S))` por `T`, sin `γ^s`; **eliminar Paso 5′ (a) y (b) y la cláusula «`L = O(1)`
   niveles» del enunciado del Lema Agregado y de §7.4** (sujeto a que G2 lo confirme).
4. **§3bis, «con `N_S(π)` sobre TODO `V∖R`»** → «sobre `V∖(F∪{a,b})` (el patrón tiene bit `i = 0 =
   A_ii`, y `y = i`, `y ∈ J₀∖i`, `y ∈ {a,b}` pueden matchear: 5–20 % de los movimientos a `m ≤ 48`)».
5. **§3bis, «El análisis del error es EL MISMO de §3 … El término principal es … el cociente de dos
   puntos del ENSEMBLE»** → «El término principal es `((r−d₀)/d₁)·Σ_T μ(Π¹_S(T))/Σ_T μ(Π⁰_S(T))`
   sobre los `(k−1)`-conjuntos `T ⊇ J₀` del host con `base_i(T) = q`. A diferencia de §3, los `Σ_T`
   NO cancelan. Que esta razón sea la del ensemble es un enunciado de conteo de subgrafos de orden
   `k−1` — **Abierto**; ruta: pelado nivel a nivel con §2 (error `k·m^{−0,11+η}`, Paso 4 en cada
   nivel).» Bajar la etiqueta de §3bis de «Probado» a «Reducción (a 4.3)».
6. **§3bis, «Por qué la ley CONJUNTA … sale gratis» y «`(1+O(m^{−0,11+η}))^w`»** → retirar. Sustituir
   por: «Condicionar a `h_{J₀∖i}` multiplica la masa admisible por `≈ 2^{−#anclas libres}`; el error
   por condicional es `m^{−0,11+η}·(4/3)^{w/2}` (promedio) y no cierra para `w ≳ k/2`. Alternativa:
   (DIR) firmada directa para la paridad, sin condicionar, que traslada la carga al término principal
   (ítem 5).» Y en §5.4 («la vara … PROBADO módulo gate bajo (H∞)») → «Reducción a 4.3/4.4».
7. **§5.1–5.3 y el enunciado del Lema Agregado:** donde dice «para todo `D` definido por `≤ 2`
   filas» distinguir `D` externo (`w,w′ ∉ F∪{a,b}`: cociente hipergeométrico, sumas en `T` cancelan)
   de `D = N(i)`, `i ∈ J₀` (§3bis: término principal host-pesado). (L-corr) con `D = N(i)∩N(i′)`
   NO es «el mismo lema con 2 filas»: son anclas, cae en 4.3–4.4.

## 6. Script, criterios y cómo reproducir

`codigo/gate_lema_agregado_g1.py` (criterios en la cabecera y en el bloque (D)):
- `python gate_lema_agregado_g1.py` → bloques (A) §2, (B) Paso 1, (C) Paso 2 externo + control C1. ~2 min.
- `python gate_lema_agregado_g1.py --D` → bloque (D) §3bis: D1 sanidad, D2 biyección, D3 borde, D4
  (DIR)-anclas, D5 término principal host vs exacto, D6 ancla libre y masa condicional. ~6 min.

Resultados por criterio: A1–A4 **OK** · B1–B3 **OK** (identidades) + residuo medido · C1 **0
movimientos** (control) · C2 **(CD) exacta, `Π_S` sólo de `S`: 0 fallas** · D1 **100 %** · D2
**biyección exacta 134/134** · D3 **5–20 % de borde** · D4 **exacta 134/134, `d₁, d₀` constantes** ·
D5 no diagnóstico a `m = 48` (identidad sí, pequeñez no) · D6 **ancla libre 20–65 %, masa
condicional `[0, 0,9]`**.

Limitaciones de este gate: `k = 5, 6`, `m ≤ 48` (trampa del `m` chico para todo lo que no sea
identidad); no se midió host vs ensemble por Monte Carlo (4.3 se decide por la cuenta, no por el
número); el reemplazo de (CD) por (DIR) en los Pasos 3–5 (ítem 3 de §5) es una propuesta sobre el
vector de G2, no verificada por G2.
