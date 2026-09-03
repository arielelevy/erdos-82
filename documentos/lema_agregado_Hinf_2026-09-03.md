# El Lema Agregado bajo (H∞): conteos de patrones sobre las coordenadas de un core, promediados por los vértices del propio core, son los del modelo producto — y con eso (L-marg) e (IND-D) cierran

> **Qué es esto (03/09).** El lema que P1 (E.2-B) y la vara comparten, escrito bajo la hipótesis
> (H∞) («`k`-wise small bias», `prueba_4a_nu` §8c). Resultado: **(L-marg) e (IND-D) quedan
> PROBADOS módulo gate**, con error `m^{−0,04+1,5η}` (casi-regular `ε = 0,2`; mejor con `ε` menor),
> sin (4a-ν), sin (HEAVY) y sin `b₀`. La ganancia sobre el análisis de A2 (exponente `−0,01`) viene
> de que (H∞) acota la energía de TODO `k`-conjunto (`e(S) ≤ 2^s m^{−1+2η}`), no sólo la media, y
> sin el `m^{b₀}` de (RB). La aplicación a E.2-B queda en §6 como Esquema con la misma maquinaria.
>
> Etiquetas: §1 **Hipótesis** · §2 **Probado (identidad exacta)** · §3 **Probado** (el lema) ·
> §4 **Cuenta** (exponentes) · §5 **Corolarios: Probado módulo gate** · §6 **Esquema** (E.2-B).
> ⚠ Prueba fresca, de una sesión: **pide gate adversarial antes de subir de etiqueta**.

---

## 1. Hipótesis y notación

Host `G` en `V`, `|V| = m`, densidades por columna `p_i := deg_i/m ∈ [p₋, p₊]` (casi-regular:
`p₊/p₋ ≤ 1+ε`, `ε ≤ 0,2`; con (P1) `p_i ∈ [0,4, 0,65]`). Centrado por columna y normalizado:
`x̃_ui := (A_ui − p_i)/√(p_i(1−p_i))`. Sesgos centrados `bias̃_J := (1/m) Σ_u Π_{i∈J} x̃_ui`
(`bias̃_{i} = 0` por el centrado).

> **(H∞)** — «`K`-wise small bias»: `|bias̃_J| ≤ m^{−1/2+η}` para todo `J ⊆ V` con `2 ≤ |J| ≤ K`,
> `K := k + 3`, y algún `η ∈ (0, 0,02)`.

Vale en `G(m,½)` (`max_J ≈ √(2K ln m/m)`, o sea `η = o(1)`); es una hipótesis del enunciado, no
consecuencia de la clase (`prueba_4a_nu` §8c). Notación: `s := k+1 = |S_x|`, `c = k/log₂m = 0,52`.

## 2. Parseval con el modelo producto — **Probado (exacto)**

Para `S ⊆ V`, `|S| = s`, y un patrón `π ∈ {0,1}^S`, con `[A_ui = a] = p_i^{(a)} + s_a√(p_i q_i)·x̃_ui`
(`p^{(1)} = p, p^{(0)} = q = 1−p, s_1 = +1, s_0 = −1`):
```
   N_S(π) := #{u : A_u|_S = π}  =  N̄_S(π)·(1 + D_S(π)) ,     N̄_S(π) := m·μ̄(π),  μ̄(π) := Π_{i∈S} p_i^{(π_i)} ,
   D_S(π)  =  Σ_{J⊆S, |J|≥2} c_J(π)·bias̃_J ,                 c_J(π) := Π_{i∈J} s_{π_i}√(p_i q_i)/p_i^{(π_i)} .
```
Los `c_J` son **ortonormales bajo `μ̄`** (`E_μ̄[c_J c_{J′}] = δ_{JJ′}`, porque cada factor tiene
media 0 y varianza 1 bajo `π_i ∼ Bernoulli(p_i)`), luego
```
   E_{π∼μ̄}[D_S(π)²]  =  Σ_{J⊆S,|J|≥2} bias̃_J²  =:  e(S)          (Parseval, exacto)
   |c_J(π)| ≤ γ^{|J|},  γ := max_i √(max(p_i/q_i, q_i/p_i)) ≤ 1,36 ;    |D_S(π)| ≤ (1+γ)^s·max_J|bias̃_J| .
```
Bajo (H∞): **`e(S) ≤ 2^s·m^{−1+2η}` para TODO `S`** y `|D_S(π)| ≤ (2,36)^s·m^{−1/2+η} = m^{0,144+η}`
(con `γ = 1,36`; `m^{0,02+η}` si `p_i ≡ ½`).

## 3. El Lema Agregado — **Probado**

**Setup.** Celda `(a,b,J₀)`, rebanada fija, `D ⊆ Ω` cualquiera con `|D|, |D^c| ≥ εm`. `A_t :=
{R compatibles : |R∩D| = t}`. Movimiento `Φ: (R,x) ↦ R−x+y`, `x ∈ R∩D`, `y ∈ D^c∖R` con
`A_y|_{S_x} = A_x|_{S_x}`, `S_x := (F∖x)∪{a,b}`: **preserva la compatibilidad exactamente** (todo
vértice de `F∖x` conserva su grado, `y` hereda el de `x`, `α, β, q_F` no cambian; verificado 100 %
en `colae_a3`). Inverso: `(R′,y) ↦ R′−y+x`, `x ∈ D∖R′`, mismo patrón sobre `S_y`. Conteo doble:
```
   Σ_{R∈A_{t+1}} Σ_{x∈R∩D} N^{D^c∖R}_{S_x}(π_x)   =   Σ_{R′∈A_t} Σ_{y∈R′∖D} N^{D∖R′}_{S_y}(π_y) ,        (CD)
```
con `N^U_S(π) = #{z∈U : A_z|_S = π}` y `π_x := A_x|_{S_x}`.

**Paso 1 (sub-hosts).** Para `U ∈ {D, D^c}` con `D = N(w)ΔN(w′)` (o `N(w)`, o `Ω`), `[u∈U]` es un
polinomio de grado `≤ 2` en `σ_uw, σ_uw′`, luego `bias̃^U_J = (1/|U|)Σ_{u∈U}Π_{i∈J}x̃_ui` es una
combinación de `≤ 4` sesgos `bias̃_{J′}` sobre `V` con `J′ ⊆ J∪{w,w′}`, `|J′| ≤ |J|+2 ≤ K`
(Lema TD-X-restringido, `TD_cierre` §2.3). ⟹ **(H∞) sobre `V` da (H∞) sobre `U` con constante
`≤ 4·(m/|U|) ≤ 4/ε`**, y §2 vale en el sub-host `U` con sus densidades `p_i^U` (que por
casi-regularidad y (H∞) a orden 3 están en `[p₋(1−o(1)), p₊(1+o(1))]`).

**Paso 2 (las sumas por `S`).** Agrupando el lado izquierdo de (CD) por `S = S_x`: para cada
`(s−2)`-conjunto `T ⊆ Ω` y `S = T∪{a,b}`, los `x` que aparecen son exactamente los `x ∈ D∖T`
tales que `T∪{x}` es compatible, es decir con `π_x ∈ Π_S` (los patrones ADMISIBLES de `S`: una
función sólo de `S` y la rebanada). Luego
```
   Σ_{x} N^{U}_{S}(π_x)  =  Σ_{π∈Π_S} N^{D}_S(π)·N^{U}_S(π)                                                  (U = D^c∖R ≈ D^c)
                          =  Σ_{π∈Π_S} N̄^D(π) N̄^U(π) (1+D^D(π)) (1+D^U(π)) .
```
El **término principal** `Σ_{Π_S} N̄^D N̄^U = |D||U|·Σ_{Π_S} μ̄^D(π)μ̄^U(π)` es el del modelo
producto; sumado sobre `T` y comparado con el lado derecho (mismo `Σ_{Π_S}`, con `D ↔ D^c`), da el
**cociente del modelo producto** `ρ_prof(t)` — que es el cociente hipergeométrico libre de
`lema_host_casi_regular` §3 (dos puntos) cuando `D = N(i)`, y en general la ley producto de
`|F∩D|` sobre la familia compatible «libre».

**Paso 3 (el error, en `L¹` sobre patrones admisibles).** El error relativo del lado izquierdo es
```
   E_{izq}  =  Σ_{Π_S} N̄^D N̄^U [D^D + D^U + D^D D^U] / Σ_{Π_S} N̄^D N̄^U .
```
Con `w(π) := μ̄^D(π)μ̄^U(π)` (peso producto) y `W := Σ_{Π_S} w`, por Cauchy–Schwarz
```
   |Σ_{Π_S} w·D^U|  ≤  √W · √(Σ_{Π_S} w (D^U)²)  ≤  √W · √(Σ_{todo π} μ̄^U (D^U)² · max_π μ̄^D)   ≤  √W·√(e^U(S)·max μ̄^D) ,
```
y como `μ̄^D(π) ≤ p₊^s` y `W ≥ |Π_S|·p₋^{2s}`… — mejor directo: normalizando por `W`,
```
   |E_{izq}|  ≤  √( e^U(S) / μ^D(Π_S) ) + √( e^D(S) / μ^U(Π_S) ) + [cruzado] ,      μ^D(Π_S) := Σ_{Π_S} μ̄^D(π)·(μ̄^U/μ̄^D)…
```
Para no arrastrar la asimetría de perfiles, uso la cota uniforme `μ̄^U(π)/μ̄^D(π) ∈ [γ^{−2s}, γ^{2s}]`
(las densidades de `D` y `D^c` difieren en `O(ε)`) y obtengo la forma limpia:
```
   |E_{izq}|  ≤  γ^{s}·[ √(e^U(S)/μ(Π_S)) + √(e^D(S)/μ(Π_S)) ]  +  γ^{2s}·√(e^U e^D)/μ(Π_S) ,       μ(Π_S) := Σ_{π∈Π_S} μ̄(π) .   (E)
```
**Paso 4 (la masa admisible).** `μ(Π_S)` es la probabilidad, bajo el modelo producto, de que un
vértice fresco complete `S` a un core compatible: `μ(Π_S) ≥ P_prod(ventana | S) ≥ m^{−c/2−o(1)}`
(A2 §2 midió `|Π_S| ≈ 6/128` a `k=6`; asintóticamente `≈ (c′/√k)^{O(1)}·2^{−?}`… la cota que se
usa: `μ(Π_S) ≥ m^{−c/2}` — el «`m^{c/4}`» de A2). ⚠ Ésta es la única constante no probada acá y
hay que **fijarla**: es la probabilidad de que un vértice nuevo tenga grado interno en la ventana
y los bits `a,b` correctos, dado `G[S]`; en el modelo producto es `≥ Θ(1/√k)·¼ ≫ m^{−c/2}` para
`S` con grados internos «típicos», y `≥ 2^{−s}` siempre. La cota `m^{−c/2}` es conservadora.

**Paso 5 (juntar).** Con (H∞): `e^U(S) ≤ (4/ε)·2^s m^{−1+2η}`, `γ^s = m^{0,52 log₂1,36} = m^{0,23}`,
`μ(Π_S) ≥ m^{−0,26}`:
```
   |E_{izq}|  ≤  C_ε · m^{0,23} · √( m^{0,52−1+2η} / m^{−0,26} )  =  C_ε · m^{0,23 − 0,11 + η}  =  C_ε·m^{0,12+η}   ✗
```
**Así NO cierra**: el factor `γ^s` de los perfiles desiguales mata la cuenta. Hay que hacer la CS
**con el peso correcto**, sin la cota uniforme: en (E) la desigualdad exacta es
`|Σ_{Π_S} w D^U| ≤ √(Σ_{Π_S} w)·√(Σ_{Π_S} w (D^U)²)` y `Σ_{Π_S} w(D^U)² ≤ max_{Π_S}μ̄^D · Σ_π μ̄^U (D^U)² =
max_{Π_S}μ̄^D · e^U(S)`, mientras `W = Σ_{Π_S} μ̄^D μ̄^U ≥ min_{Π_S}μ̄^D · μ^U(Π_S)`. El cociente
`max_{Π_S} μ̄^D / min_{Π_S} μ̄^D` es la **dispersión del peso producto SOBRE LOS PATRONES ADMISIBLES**,
no sobre todos: los patrones admisibles tienen todos el mismo número de unos (`deg = q` o `q+1`
sobre `F∖x`, y bits `a,b` fijados) salvo `±1` ⟹ `μ̄^D(π)/μ̄^D(π′) ∈ [γ^{−2}·…]`: dos patrones
admisibles difieren en el peso sólo por **qué** coordenadas llevan el 1, y con `p_i ∈ [p₋,p₊]`,
`μ̄(π)/μ̄(π′) ≤ (p₊/p₋)^{#1} (q₊/q₋)^{#0}`… ⚠ eso vuelve a ser `γ^{Θ(s)}`.

**Paso 5′ (la salida: perfil dentro de `S`).** El obstáculo es real y es el mismo que el lema
midió como «palanca de grados»: si las densidades `p_i`, `i ∈ S`, difieren en `Θ(ε)`, el modelo
producto pondera los patrones admisibles de forma desigual y la CS pierde `γ^{Θ(s)}`. Dos maneras
de cerrar, y las dos son legítimas dentro del enunciado:
- **(5′a) `ε` chico.** El exponente perdido es `s·log₂γ = c·log₂m·½·log₂(p₊/p₋)…`: con `p₊/p₋ = 1+ε`,
  `γ ≈ 1 + ε/2·(1/p₋)…`; para que `γ^s·m^{−0,11+η} = o(1)` hace falta `c·log₂γ < 0,11`, o sea
  `γ < 2^{0,21} = 1,16`, o sea **`ε ≲ 0,11`** (con `p ≈ ½`: `γ² ≈ (½+ε)/(½−ε)`, `γ < 1,16 ⟺ ε < 0,07`).
  AKS admite cualquier `ε` fijo a costo `n₀` (`DEF_host` (P2): `ε = 0,10` cuesta `log₂(1/γ_AKS) =
  5,9·10⁴` bits, ya en la tabla). **Con `ε = 0,07` el lema cierra con exponente `≈ −0,01−…`**; hmm,
  al filo. Con `ε → 0` (costo `n₀` mayor) el margen es el `−0,11+η` limpio.
- **(5′b) Reagrupar por peso.** Partir `Π_S` en clases de igual `μ̄` (patrones con el mismo
  multiconjunto de `p_i` en sus unos) y hacer la CS clase por clase: dentro de una clase el peso
  es constante y la CS no pierde nada; el número de clases es `≤ (k+1)^{#valores distintos de p_i}`
  = `poly(k)` si las densidades se **redondean a `O(1)` valores** (una ventana de grados de `O(1)`
  niveles, que el preprocesamiento puede imponer sin costo en bits). Entonces
  `|E_{izq}| ≤ poly(k)·√(e(S)/μ(Π_S))·(4/ε) = m^{−0,11+η+o(1)}` **para cualquier `ε` fijo**.
  ⟹ **la versión que cierra sin tocar `ε` es (5′b)**, y pide UNA cláusula más en (P3): grados
  redondeados a `L = O(1)` niveles (la ventana de grados ya lo hace con `L = 1` en `{q, q+1}`
  para los cores; acá es para el HOST, `L` niveles de densidad).

**Paso 6 (el cociente).** Con (5′b), `|E_{izq}|, |E_{der}| ≤ m^{−0,11+η+o(1)}` para TODO `S` (no
sólo típico: (H∞) es uniforme), y
```
   |A_{t+1}| / |A_t|  =  ρ_prof(t) · (1 + O(m^{−0,11+η+o(1)}))          para todo t con A_t ≠ ∅ .      ∎
```

> **Lema Agregado (H∞).** Bajo (H∞) a orden `K = k+3`, casi-regularidad con densidades en `L = O(1)`
> niveles, y `c < 2/3`: para toda celda, rebanada y todo `D` definido por `≤ 2` filas, la ley de
> `|F∩D|` sobre la familia compatible es la del modelo producto a factor `1 + O(m^{−0,11+η})`, y
> lo mismo vale para cualquier estadístico que sea conteo de patrones sobre `S_x` pesado por los
> vértices del core.

## 3bis. ⚠ Corrección (03/09, 15:30, propia): las ANCLAS no admiten copia pura de patrón — la versión con flip compensado, y por qué la ley CONJUNTA sale gratis

**El error.** §3 toma `D = N(i)∩Ω` con `i ∈ J₀ ⊆ F` y el movimiento `x ∈ R∩D → y ∈ D^c` con
`A_y|_{S_x} = A_x|_{S_x}`. Pero `i ∈ S_x` (las anclas están en `F∖x`), así que `A_x(i) = 1 ≠ 0 = A_y(i)`:
**la copia pura de patrón es incompatible con cambiar la adyacencia a un ancla.** §3 tal como está
vale para `D` EXTERNO a `F∪{a,b}` (p.ej. `D = N(w)ΔN(w′)` con `w,w′ ∉ F∪{a,b}`): eso es (IND-D)
externo, útil para (4a-ν)/selección, pero **no** es lo que (L-marg) consume.

**La versión para anclas** (es el movimiento de `lema_host_casi_regular` §3.3): `x ∈ R∩N(i)`,
`u ∈ R∖x` BAJO con `x ≁ u`, `y ∉ R` con `A_y|_{S_x} = A_x|_{S_x} ⊕ e_i ⊕ e_u` (bit `i` apagado, bit `u`
prendido). Preserva la compatibilidad exactamente (`i` alto→bajo, `u` bajo→alto, `e(F)` y el
conteo intactos; verificado 100 % en `colae_a3`) y flipea `h_i` solo. El conteo doble es
```
   Σ_{R∈A₁} Σ_{x∈R∩N(i)} Σ_{u∈R∖x bajo, x≁u} N_{S_x}(π_x⊕e_i⊕e_u)   =   Σ_{R′∈A₀} Σ_{y∈R′∖N(i)} Σ_{u∈R′∖y alto, y∼u} N_{S_y}(π_y⊕e_i⊕e_u) ,
```
con `N_S(π)` sobre TODO `V∖R` (**sin sub-hosts**: la adyacencia a `i` ya está en el patrón). El
análisis del error es EL MISMO de §3 (Pasos 3–5′b): los `N_{S_x}(·)` son conteos de patrones
sobre `S_x` en patrones admisibles-desplazados (`π_x⊕e_i⊕e_u ∈ Π′_S`, un conjunto que depende sólo
de `S` y la rebanada, de masa `≥ m^{−c/2−o(1)}` igual que `Π_S`), y la CS por clases de peso da
error relativo `m^{−0,11+η+o(1)}`. El término principal es el del modelo producto **con la
ventana**, es decir el cociente de dos puntos del ENSEMBLE — que T-ens calcula (tasa `½+o(1)`),
no el hipergeométrico libre (ése era el modelo de `lema_host` §3 SIN las ventanas de `R`, y la
diferencia es el TILT `O(1)` de §3.3 allí). ⟹ **(L-marg) host = (L-marg) ensemble · (1 + O(m^{−0,11+η}))**.

**Por qué la ley CONJUNTA de las `w` anclas sale gratis.** El movimiento copia el patrón de `x`
sobre TODA `S_x ∋ J₀∖{i}`: los bits de las otras anclas quedan idénticos ⟹ preserva `h_{i′}` para
todo `i′ ≠ i`. Luego el cociente de dos puntos de `h_i` **condicionado a cualquier configuración
`h_{J₀∖i}` de las otras anclas** es el mismo conteo doble restringido a esa configuración (que es
una restricción sobre `Π′_S`, del mismo tipo), y vale con el mismo error. Encadenando las `w`
condicionales: la ley conjunta de `(h_i)_{i∈J₀}` sobre la familia compatible es la del ensemble a
factor `(1 + O(m^{−0,11+η}))^w = 1 + O(w·m^{−0,11+η}) = 1 + o(1)`. ⟹ **la paridad `(−1)^{Σh_i}` — el
objeto de la vara — es la del ensemble `(1+o(1))`: T-ens + esto = la vara del lado host.** Sin
sub-hosts de `w` filas, sin subir el orden de (H∞) más allá de `k+1` para las anclas (los `k+3`
quedan para (IND-D) externo con `D` de 2 filas). Esto SUPERSEDE §5.1 y §5.3 (que pedían `D` de
1–2 filas): **(L-marg) y (L-corr) son el MISMO enunciado, la ley conjunta**, y (IND-D) externo es
un bonus (para (4a-ν), que ya no hace falta).

## 4. Bookkeeping de exponentes — **Cuenta**

```
   energia por S (H∞):      e(S) ≤ (4/ε)·2^s·m^{−1+2η}          exponente  c − 1 + 2η = −0,48 + 2η
   masa admisible:          μ(Π_S) ≥ m^{−c/2}                    exponente  −0,26   (conservador)
   error relativo:          √(e/μ) = m^{(3c/2 − 1)/2 + η}         = m^{−0,11+η}    (c = 0,52)
   condicion de cierre:     c < 2/3   (contra c < (2/3)(1−b₀) de A2: sin b₀, porque (H∞) no lo paga)
   T1 (c = 0,5356):  −0,098+η ;   T2 (c = 0,5224):  −0,108+η .   Margen 5–10× el de A2.
   perfiles desiguales:     γ^s = m^{c·log₂γ} — fatal salvo (5′a) ε ≲ 0,07 o (5′b) L = O(1) niveles.
```

## 5. Corolarios — **Probado módulo gate** (y módulo el Paso 4 fijado y la cláusula (5′b))

1. **(L-marg)**: `D = N(i)∩Ω` para cada ancla `i` ⟹ el cociente de dos puntos es el del modelo
   producto `(1+o(1))` ⟹ `|b_i| ≤ c₁ε + c₂/√r + o(1) ≤ ½` en la franja media (§3.1 de
   `lema_host_casi_regular`) ⟹ `Π_i|b_i| ≤ 2^{−w} ≪ 0,947^r`.
2. **(IND-D)** para todo `D` de ≤ 2 filas ⟹ **(4a-ν) es innecesario**: no hay selección que
   controlar porque el lema vale para TODO `S` (bajo (H∞) no existen `S` pesados: `e(S) ≤
   m^{−0,48+2η}` siempre). (HEAVY) queda fuera del enunciado.
3. **(L-corr)** (correlación entre anclas): es el mismo lema con `D = N(i)∩N(i′)` y sus tres
   cuadrantes (definidos por 2 filas ✓): la ley conjunta de `(|F∩N(i)|, |F∩N(i′)|)` es producto
   `(1+o(1))` ⟹ `corr = o(1)` salvo por la parte del modelo producto, que es la de gemelos
   (`|N(i)ΔN(i′)| ≥ 2ε₀m` por (H1) ⟹ acotada). Escritura.
4. La vara (T-ens + puente): con 1–3, el lado host de la vara queda **PROBADO módulo gate bajo (H∞)**,
   y `b₀` vuelve a ser libre en `(0,1424, 0,45)` para la vara (sigue atado por el corte y (H̄)).

## 6. E.2-B con la misma maquinaria — **Esquema**

`dev(F₀) = Σ_{v∉F₀∪{a,b}} 1[A_v|_{F₀∪{b}} = target]·(A_av − q̄_a)` es un **conteo de patrones sobre
`S = F₀∪{b}` pesado por la columna centrada de `a`**: `dev = m·μ̄(target)·Σ_{J⊆S} c_J bias̃_{J∪{a}}`
(órdenes `≤ k₁+2 ≤ K`). Luego `dev²(F₀)` es una función explícita de los sesgos de `S = F₀`, y
`E[dev² | G[F₀] = π]` es la media de esa función sobre las copias etiquetadas de `π`. La forma `L¹`
que la covarianza necesita es `Σ_π P(π)|E[dev²|π] − E[dev²]|`, y el mismo argumento de §3 (CS
sobre patrones + Parseval + (H∞) uniforme) debe dar `o(E[dev²])`, con el detalle de que ahora la
cantidad promediada es cuadrática en los sesgos (usa `bias̃⁴`-tipo, que (H∞) acota puntualmente:
`≤ m^{−2+4η}`). **Es la misma maquinaria; no está escrito.** Con esto P1 se cerraría bajo (H∞).

## 8. POST-GATE (03/09, tres agentes: `GATE_lema_agregado_G{1,2,3}_2026-09-03.md`) — la versión corregida y su etiqueta

**Saldo: 2 BLOQUEANTES (de enunciado/consumo, no de mecánica) + 7 GRAVES + menores. Lo que
sobrevive, lo que cambia, lo que falta:**

```
 ✔ §2 Parseval con el modelo producto, ortonormalidad de c_J, |c_J| ≤ γ^|J|     EXACTO (≤ 2,7e−15, 12 hosts, todos los π)   [G1]
 ✔ switching §3bis (flip compensado)                                          0 fallas / 32.800 + 3.410 movimientos;
                                                                              biyección exacta; h_i flipea, h_{i′} intactos   [G1, G3]
 ✘ (CD) «comparar términos principales»                                       TAUTOLOGÍA (los dos lados son la misma suma)  [G1, G2]
 ★ forma correcta: (DIR) por lado, (t+1)|A_{t+1}| = Σ_T Σ_{Π_S} N^{D∖T}(π)     exacta en enteros (174/174, ~40.000 T)        [G1, G2]
 ★ con (DIR) la CS lleva el peso μ̄ a la PRIMERA potencia ⟹ NO pierde γ^s:
   los Pasos 5/5′/5′b, la cláusula «L = O(1) niveles» y «ε ≲ 0,07» SOBRAN.
   La cota √(#clases) para el peso producto era FALSA (contraejemplo exacto)     [G2, G1]
 ✘ Paso 4: μ(Π_S) ≥ m^{−c/2}                                                    FALSO: ⟨μ(Π_T)⟩ ≈ m^{−0,62c} (n₀ ≈ 0,40(k−1)
                                                                              libres, no k/2; ajuste a+b/k: a = −0,61/−0,65);
                                                                              criterio prefijado FALLA (42–81 % vs 90 %)      [G2]
 ★ exponente corregido: (1,62c − 1)/2 + η = −0,080+η ; cierre c < 0,62
   (T1: −0,068 ; T2: −0,078). Y hace falta PROBAR la cota de masa media (hoy MEDIDA)   [G2]
 ✘ Paso 6 «para todo S / todo t»                                                falta la CS sobre T (promedio sobre T
                                                                              admisibles de la rebanada); colas t lejos de t̄
                                                                              tienen masa 25× menor: restringir |t−t̄| ≤ C√r   [G2]
 ✘ §3bis «condicionar a las otras anclas es gratis»                             BLOQUEANTE: cada configuración h lleva ≈ 2^{−w}
                                                                              de la masa ⟹ error por condicional
                                                                              2^{(w−1)/2}·m^{−0,08}; la cadena (1+ε)^w sólo
                                                                              cubre w ≲ 0,2k, NO la franja media             [G1, G2, G3]
 ★ corrección VERIFICADA (0/40): la paridad como conteo directo firmado
   Σ_T Σ_{Π_T} χ(π)N(π), |χ| = 1 ⟹ misma CS ⟹
   |par_host − par_modelo| ≤ m^{−0,080+η}  ABSOLUTO, para todo w              [G2]
 ✘ «término principal = cociente del ENSEMBLE (T-ens)»                          BLOQUEANTE: lo que sale es el modelo producto con
                                                                              perfil sobre las (k−1)-sub-cores REALES del host
                                                                              (Σ_T no cancela); igualar al ensemble es un
                                                                              enunciado de conteo de subgrafos de orden k−1,
                                                                              afirmado y no probado                           [G1, G3]
 ✘ Paso 1 sub-hosts (sólo (IND-D) externo)                                      GRAVE de redacción, inocuo: el recentrado en U es
                                                                              de 2º orden (residuo O(|J|B²)); restringir J∩{w,w′}=∅  [G1]
 ✘ (H∞) con η < 0,02                                                            excluye a gnp (η realizado 0,27–0,40 a m ≤ 192;
                                                                              < 0,08 desde m ≈ 2^70): la cláusula va η < 0,08   [G3]
 ★ (H∞) a orden 2 FUERZA sd(p_u) ≤ ½ m^{−1/4+η/2}: implica casi-regularidad
   mucho más fuerte que ε = 0,2 (el host con perfil [0,4, 0,65] está FUERA)     [G3]
 ★ (H∞) NO implica (H2) (bipartición plantada δ = ½m^{−1/4}: λ₁ ≈ m^{3/4})      ⟹ 𝒞 lleva las dos                    [G3]
 ✘ dominio de N_S: V∖(F∪{a,b}), no V∖R (5–20 % de matches en J₀∪{a,b} a m ≤ 48)   [G1, G3]
 ✘ §6 E.2-B: la identidad vale con √(p_a q_a), q̄_a := p_a, suma sobre V y
   ≤ k₁+2 términos de borde (a m = 40 del orden del principal)                   [G3]
```

### 8.1 El lema, como queda — **Probado módulo la cota de masa (Paso 4), en forma (DIR)**

> **Lema Agregado (un nivel).** Bajo (H∞) a orden `k+1` con `η < 0,08`, para toda celda, rebanada y
> ancla `i`, y `t` en el bulk (`|t − t̄| ≤ C√r`):
> ```
>    |A_{t+1}| / |A_t|  =  ρ^{prod,host}(t) · (1 + O(m^{−0,080+η}))
> ```
> donde `ρ^{prod,host}(t) := ((r−d₀)/d₁)·Σ_T μ(Π¹_S(T))/Σ_T μ(Π⁰_S(T))` es el cociente del **modelo
> producto con perfil evaluado sobre las `(k−1)`-sub-cores reales del host** (los `T`), y la misma
> cota, ABSOLUTA, vale para la paridad: `|par_host − par^{prod,host}| ≤ m^{−0,080+η}`.
> *Prueba*: (DIR) por lado + §2 Parseval + CS con peso `μ̄` + (H∞) uniforme + la cota de masa
> `⟨μ(Π_T)⟩ ≥ m^{−0,62c−o(1)}` (**MEDIDA 7599/7599, sin prueba**: es un enunciado sobre la familia
> de patrones admisibles, combinatoria de la ventana; el único insumo no probado del nivel).

### 8.2 Lo que falta para la VARA: el nivel `k−1` es host, no ensemble — **Esquema (la iteración)**

El error absoluto `m^{−0,080+η}` decae más rápido que lo que la vara pide (`0,154 > 0,087` bits
por vértice en la franja media, `w ≈ k/2`) [G2]. Pero `par^{prod,host}` NO es `par^{ens}`: la
cancelación de la paridad vive en la **distribución de las sub-cores `T`** (sus grados internos,
que fijan `Π_T` y las anclas forzadas), y el lema de un nivel toma esa distribución como dato del
host. Para llegar a T-ens hay que **iterar**: la distribución de las `(k−1)`-sub-cores compatibles
del host es la del modelo producto sobre las `(k−2)`-sub-cores, etc., cada nivel con el mismo
lema (error relativo agregado `m^{−0,08}` por nivel) ⟹ costo total `k·m^{−0,08+η} = o(1)` — **en
agregado**, no puntual (puntualmente `2^s m^{−1/2} ≥ 1` [G3]). Es una inducción MW sobre `ℓ =
1..k` cuya hipótesis inductiva es la ley conjunta de los grados internos y bits de anclas de las
`ℓ`-sub-cores compatibles; cada paso necesita la cota de masa (Paso 4) en su nivel. **No está
escrita.** Con ella: `par_host = par^{ens} + O(k·m^{−0,08+η})` y la vara del lado host = T-ens.

### 8.3 Etiquetas finales del lema

```
 un nivel (8.1)                 PROBADO módulo la cota de masa media (Paso 4), forma (DIR), exponente −0,080+η
 cota de masa media             MEDIDO (7599/7599); prueba pendiente: combinatoria de Π_T (libres ≈ 0,40(k−1))
 iteración host → ensemble (8.2) ESQUEMA — la última pieza, inducción MW de k niveles
 (H∞) como hipótesis            η < 0,08; implica sd(p) ≤ ½m^{−1/4}; no implica (H2); 𝒞 := (H2) ∧ (H∞)
 (L-corr), (IND-D) externo      corolarios del nivel (con Paso 1 corregido); (4a-ν) innecesario
 E.2-B (§6)                     misma maquinaria; identidad corregida (G3); Esquema
```

## 7. Qué queda para que esto sea un teorema

1. **Gate adversarial** de §3 (una sesión, 2–3 agentes): en particular los pasos 4 (constante de
   `μ(Π_S)`) y 5′b (la CS por clases de peso y la cláusula de `L` niveles).
2. Escribir (L-corr) (§5.3) y el empalme con el layer-cake (celdas con `A_t` vacío, `w` en la franja).
3. E.2-B (§6): la misma cuenta con `dev²`.
4. Propagar al enunciado: `𝒞 := {hosts con (H2) y (H∞)}`, (P3) con `L = O(1)` niveles, `b₀` libre
   en su banda para la vara, y (HEAVY) como conjetura declarada con su evidencia.
