# Teorema TD-DIAD: la recursión diádica — el rango de TD-MOD era un artefacto, y con ancla de orden 2 la capa mod-`Q` cae a la mod-2 con **pérdida constante 2**

**2026-08-10.** `TD_MOD_2026-08-10.md` probó la identidad exacta sesgo-mod-`q` ⟶
sesgos-mod-2 y, al cuantificarla, dejó un **rango**: `q < 9.5` para `c = 0.52`, mientras
`TD_DFT` necesita `Q = 2^{⌈log₂y⌉+1} ≈ 2y`, que crece con `m`. Esta nota escribe la
recursión diádica a profundidad general. Resultado en una línea:

> **La recursión CIERRA, con pérdida `2` (constante, no polylog), para los caracteres que
> (TD) realmente produce** — porque el signo `σ_F` aporta coordenadas de orden **exactamente
> 2** (coeficiente `Q/2`), que **anulan el término coherente** (`a_v = 0` exacto), y las
> coordenadas de orden alto son sólo **dos** (`α_F`, `β_F`). El rango `q < 9.5` desaparece:
> era el producto de **dos artefactos apilados** en la cota de TD-MOD.
> **La pregunta 1 tal como está planteada tiene respuesta NO** (probado por contraejemplo
> medido, con separación **polinomial** en `m`) — y no hace falta.

Etiquetas: **Probado / Cuenta / Pendiente / ⚠ Trampa registrada**.
Verificación: `codigo/verificar_TD_diadica.py`, siete criterios prefijados, **7/7 CUMPLE**.

---

## 0. Notación

`c` = conjunto de coordenadas (vértices) que llevan frecuencia; `t ∈ ℤ_Q^c`;
`Ω = V∖c`, `M = |Ω|`; `g(u) = Σ_{v∈c} t_v A_{uv} (mod Q)`; `ĝ₁ = Σ_{u∈Ω} ω^{g(u)}`,
`ω = e^{2πi/Q}`; `χ_J(u) = (−1)^{Σ_{v∈J}A_{uv}}`, `S_J = Σ_{u∈Ω}χ_J(u)` (los sesgos
mod-2 = la familia `(H_w)`); `β = max_{J≠∅}|S_J|/M`; `y = c·log₂m`, `c = 0.52`.

**Orden de una coordenada.** `t_v = (Q/2^{s_v})·(impar)` ⟹ la coordenada `v` tiene orden
`2^{s_v}`, y `θ_v := π t_v/Q = π·(impar)/2^{s_v}`.

---

## 1. Los dos artefactos de la cota de TD-MOD — **Probado**

La identidad de TD-MOD es exacta y no se toca:

```
ĝ₁ = Σ_{J⊆c} (Π_{v∈J} b_v)(Π_{v∉J} a_v)·S_J ,   a_v = (1+ω^{t_v})/2 , b_v = (1−ω^{t_v})/2
```

*(re-verificado acá: error `≤ 1.1·10⁻¹²` en 624 configuraciones, V1.)*

Lo que se cambia es el **contabilizado de los coeficientes**. Los módulos son **exactos**:

```
|a_v| = |cos θ_v| ,   |b_v| = |sin θ_v|          (|1±e^{iφ}|/2 con φ = 2πt_v/Q)
```

*(verificado a `1.8·10⁻¹⁵`, V1.)* TD-MOD acotó `|b_v| ≤ 1` y `|a_v| ≤ cos(π/Q)`
uniformemente. **Ambas cotas son el artefacto**:

**Artefacto (i) — la masa.** `|b_v| ≤ 1` es catastrófico cuando `t_v` es chico frente a
`Q`: ahí `|sin θ_v| ≈ π/Q ≈ 0`, no `1`. El factor de masa correcto es

```
Π_v (|cos θ_v| + |sin θ_v|)  ≤  (√2)^{|c|} = 2^{|c|/2} ,
```

porque `|cos θ| + |sin θ| ≤ √2` (Cauchy–Schwarz sobre `cos²+sin²=1`), **para todo `Q`**.
Con `β ≈ m^{−1/2}` y `|c| ≤ y`:  `β·2^{y/2} = m^{c/2−1/2} = m^{−0.24}` — **no vacuo para
todo `Q`, sin restricción de rango.** Comparar con el `β·(1+cos(π/Q))^{y} → β·2^y = m^{+0.02}`
de TD-MOD.

**Artefacto (ii) — la coherencia.** `|a_v| ≤ cos(π/Q)` desperdicia el hecho de que una
coordenada de **orden exactamente 2** (`t_v = Q/2`) tiene `a_v = (1+ω^{Q/2})/2 = 0`
**exacto**. Eso **mata el término `J = ∅`** y todo `J` que no contenga esa coordenada.

> **Lema TD-DIAD-M (cota refinada, sin ancla) — Probado.**
> ```
> |ĝ₁|/M  ≤  Π_v|cos θ_v|  +  Σ_{J≠∅} (Π_{v∈J}|sin θ_v|)(Π_{v∉J}|cos θ_v|)·|S_J|/M
>         ≤  Π_v|cos θ_v|  +  β·Π_v(|cos θ_v|+|sin θ_v|)
>         ≤  Π_v|cos θ_v|  +  β·2^{|c|/2} .
> ```
> *(V2: **0 violaciones / 624** en las tres formas, sobre `G(256,½)`, `spread(256)`,
> `twin(256)`, `G(512,½)`, con `Q ∈ {8,16,32,64}`. Ganancia sobre la cota vieja: mediana
> **7.1×**, máx **52×**; y en **569 de 624** configuraciones la cota vieja es **vacua
> (`≥1`) y la nueva no**.)*

**El rango se corre de `q < 9.5` a "todo `q` constante"** — Cuenta, `c = 0.52`, exponente
de decaimiento `min(c·log₂ sec(π/q), ½ − c·log₂(cos+sin))`, positivo = cierra:

```
q:               3       4       5       7       9      11      16      32      64
TD-MOD (vieja) 0.196   0.099   0.055   0.018   0.003  −0.005  −0.013  ...     ...
TD-DIAD-M      0.266   0.240   0.159   0.078   0.047   0.031   0.015   0.0036  0.0009
                ✓       ✓       ✓       ✓       ✓       ✓       ✓       ✓       ✓
```

Todo `q` constante cierra. **Pero el exponente se apaga como `≈ c·π²/(2 ln2 · q²)`**, y
`Q ≈ 2y` **no es constante**: ahí `Π|cos| ≈ exp(−yπ²/(2Q²)) = 1 − Θ(1/y) = 1 − Θ(1/log m)`,
y la cota tiende a **1**. **Sin ancla, `Q` grande sigue muerto.** Es el contenido de §3.

---

## 2. El teorema — **Probado**

> **Teorema TD-DIAD.** Sea `Q = 2^j` cualquiera, `t ∈ ℤ_Q^c`. Partir
> `c = c₂ ⊔ c_∞` con `c₂ := {v : t_v = Q/2}` (orden exactamente 2) y `ρ := |c_∞|`.
> **Si `c₂ ≠ ∅`**, entonces
> ```
> |ĝ₁|/M  ≤  Π_{v∈c_∞}(|cos θ_v| + |sin θ_v|) · β_{anc}  ≤  2^{ρ/2}·β_{anc} ,
>
> β_{anc} := max_{K ⊆ c_∞} |S_{c₂∪K}| / M    (a lo sumo 2^ρ términos)
> ```
> — **sin término coherente y sin restricción de rango en `Q`**. Los `S_{c₂∪K}` son
> sesgos mod-2 de conjuntos que **contienen `c₂`**: es la familia `(H_w)` **anclada**, no
> un objeto nuevo.

*Prueba.* Para `x ∈ c₂`: `ω^{t_x} = ω^{Q/2} = −1` ⟹ `a_x = 0`, `|b_x| = |sin(π/2)| = 1`.
En la identidad, todo `J ⊉ c₂` contiene algún `x ∈ c₂` con `x ∉ J`, cuyo factor `a_x = 0`
anula el término. Sobreviven exactamente los `J = c₂ ∪ K`, `K ⊆ c_∞`:

```
ĝ₁ = (Π_{x∈c₂} b_x) · Σ_{K⊆c_∞} (Π_{v∈K}b_v)(Π_{v∈c_∞∖K}a_v)·S_{c₂∪K} .
```

Tomando módulos, `|Π b_x| = 1`, y
`Σ_{K}Π_{K}|sin|·Π_{c_∞∖K}|cos| = Π_{v∈c_∞}(|cos θ_v|+|sin θ_v|) ≤ (√2)^ρ`. ∎

**Nótese que `c₂ ∪ K ≠ ∅` siempre**: el término `J = ∅` — el único que no es un sesgo,
el que valía `1` — desapareció por construcción. Ese es todo el mecanismo.

*(V3: **0 violaciones / 832**, `Q ∈ {8,16,32,64}` — todo fuera del rango de TD-MOD —,
`|c| ∈ {3,4,5,6}`, `ρ` hasta 5, cuatro hosts. Holgura `|ĝ₁|/cota`: mediana 0.29, máx
**1.000 exacto** — la cota es **ajustada**: cuando `ρ = 0` la desigualdad es la identidad
`ĝ₁ = S_c` de la capa mod-2.)*

### 2.1 Robustez: cuántas coordenadas de orden alto se toleran — **Cuenta**

`2^{ρ/2}·β = m^{−1/2+ρ/(2log₂m)}`, luego el teorema es no vacuo mientras

```
ρ  <  log₂ m .
```

Como `ρ ≤ |c| ≤ y = 0.52·log₂m < log₂m`, **el teorema es no vacuo aunque TODAS las
coordenadas menos una sean de orden `Q`**: el peor caso da `m^{c/2−1/2} = m^{−0.24}`.
El resultado no depende de que `ρ` sea chico; que en (TD) sea `ρ = 2` es un regalo.

### 2.2 Versión graduada (si no hay orden 2 exacto) — **Probado**

Si `c₂ = ∅` pero hay `n₄` coordenadas de orden 4, `Π|cos θ_v| ≤ 2^{−n₄/2}`, y basta
`n₄ ≥ log₂m` para recuperar `m^{−1/2}`. La degradación es continua en el **perfil de
órdenes**, no en `Q`.

### 2.3 El perfil de órdenes: el orden 4 es el más caro — **Cuenta** (V6)

```
orden 2^s   2       4       8      16      32      64
|cos θ|   0.0000  0.7071  0.9239  0.9808  0.9952  0.9988    ← coherencia (menor = mejor)
masa      1.0000  1.4142  1.3066  1.1759  1.0932  1.0479    ← |cos|+|sin| (menor = mejor)
```

La masa se **maximiza en orden 4** (`θ = π/4`, `√2`) — eco cuantitativo exacto del
*"`q = 4` paga la sombra de la paridad"* de `R2_capas_q` §2. El orden 2 cuesta `1` en masa
y `0` en coherencia: es gratis por los dos lados. Los órdenes altos son **baratos en masa**
(`1+O(2^{−s})`) y **inútiles en coherencia** — que es exactamente el retrato del problema.

---

## 3. Pregunta 1: ¿se escribe el carácter de orden `2^s` en términos de los de orden menor con pérdida polylog? — **NO, con contraejemplo medido**

**La identidad de dígitos existe pero no es una reducción.** Con `x = Σ_i x_i 2^i`:

```
ω_{2^s}^x = Π_{i=0}^{s−1} ω_{2^{s−i}}^{x_i}
```

— el carácter de orden `2^s` **sí** es producto de caracteres de órdenes `2^s, …, 2`
aplicados a los **bits** de `x`. Pero acá `x = Σ_v t_v A_{uv}`, y los bits `x_i` **no son
funciones F₂-lineales de las entradas de `A`**: son acarreos. Toda la maquinaria
(`W1`, `(H_w)`, `O_c = supp(Σ filas)`, layer-cake) vive sobre la **linealidad** del
exponente. La descomposición en dígitos la destruye. La descomposición que **sí** es
lineal es la del Lema TD-MOD (`a_v + b_v χ_v`), y su precio no lo fija `Q` sino el
**perfil de órdenes** de `t` (§2.3).

**Y la reducción es falsa como enunciado, no sólo inaccesible.** Contraejemplo:
`t = 𝟙` (todas las coordenadas de orden `Q`), `Q ≥ 4|c|`. Entonces
`g(u) = deg(u,c)` sin wraparound, y las fases viven en un arco de ancho `O(y/Q) = O(1)`
alrededor de `π y/Q`: **no hay cancelación**.

> **Medido (V5, criterio prefijado, `G(m,½)`, `|c|=6`, `Q=32`):**
> ```
> predicción cos(π/Q)^{|c|} = 0.9715   (independiente de m)
> m =  256:  |ĝ₁|/M = 0.9720    β = 0.1680    razón = 5.79
> m = 1024:  |ĝ₁|/M = 0.9710    β = 0.0825    razón = 11.77
> crecimiento de la razón: 2.03   (predicho √4 = 2.00)   ✓ CUMPLE
> ```
> La brecha entre el sesgo mod-`Q` y el piso mod-2 crece como **`√m`**. **Ninguna pérdida
> polylog absorbe una brecha polinomial** ⟹ la pregunta 1, tal como está planteada
> (reducción válida para todo `t`), tiene respuesta **NO**, y la respuesta está certificada
> por escalamiento, no por una constante.

**Justificación de escala, fijada antes de medir**: el objeto a separar es el sesgo
coherente (independiente de `m`) contra el piso `β = Θ(m^{−1/2})`; a `m < 256` el piso
está en `≈0.3` y la razón (`≈3`) no discrimina de una constante; a `m ∈ {256,1024}` la
razón pasa de 5.8 a 11.8 y **la discriminante es la pendiente en `m`**, no el valor.

**Por qué no importa.** Los `t` que (TD) produce **no son `𝟙`**: llevan `Q/2` en todas las
coordenadas de `J'`. El contraejemplo vive fuera de la familia relevante, y el Teorema
TD-DIAD es exactamente el enunciado que sí vale sobre ella.

---

## 4. Pregunta 2: ¿evitar `Q` grande? — **innecesario, y CRT queda descartado**

La motivación de CRT (`Q = 3·5·7 = 105`, primos ≤ 7) era el rango `q < 9.5`. Con
TD-DIAD-M (§1) **el rango deja de ser la restricción**: todo `q` constante cierra. Con el
Teorema TD-DIAD (§2) **`Q = 2^j` grande cierra directo**. Las dos rutas quedan:

```
ruta                                 estado
────────────────────────────────────────────────────────────────────────────────
Q = 2^{⌈log₂y⌉+1} + ancla (TD-DIAD)  ✓ ELEGIDA — pérdida 2, exacta, sin condiciones
CRT con Q = 3·5·7 (primos ≤ 7)       ✗ INNECESARIA — y además rompe la absorción del
                                       (−1) de σ_F, que pide Q par (TD_DFT §2.2);
                                       con Q impar habría que llevar σ_F aparte
estratificar e(F) en O(1) bandas     ✗ NO HACE FALTA — era un rodeo al mismo rango
```

⚠ Registro para no reabrir: **CRT con primos impares es peor, no mejor**, porque `Q` debe
ser **par** para que `σ_F = (−1)^{…} = ω^{(Q/2)(…)}` se absorba en el mismo carácter —
y esa absorción **es** el ancla que hace funcionar TD-DIAD. La elección `Q = 2^j` de
`TD_DFT` §2 no era una comodidad: era la elección correcta por una razón que recién ahora
se ve.

---

## 5. Aplicación a (TD): `ρ = 2`, pérdida constante **2** — **Probado (condicional a (A) y al ítem heredado §7)**

En `TD_DFT` §2, `Θ(j,s,l,n) = Σ_F ω^{j q_F + s e(F) + l α_F + n β_F}·σ_F`. Escribiendo cada
estadística como suma sobre `u ∈ F` de una función de `u`:

```
α_F = Σ_{u∈F} A_{au} ,   β_F = Σ_{u∈F} A_{bu} ,   q_F = α_F + p_a  (p_a constante del estrato),
σ_F = (−1)^{Σ_{x∈J'} deg_F(x)} = ω^{(Q/2)·Σ_{u∈F} deg(u,J')}
```

⟹ el vector de coeficientes es

```
t_x = Q/2   para todo x ∈ J'∖{a,b}      ← ancla c₂, orden 2
t_a = j + l  (mod Q) ,  t_b = n (mod Q)  ← c_∞ , ρ ≤ 2
```

> **Corolario TD.** Bajo la condición **(A): `J'∖{a,b} ≠ ∅`**,
> ```
> |Θ|/|𝔉|  ≤  2 · max_{K⊆{a,b}} |S_{(J'∖{a,b})∪K}| / |𝔉|   =  2·β_{anc} ,
> ```
> con `β_{anc}` en la familia `(H_w)` **anclada en `J'`** — que es exactamente el objeto
> que `TD-X restringido` ya entrega (`estado_2026-08-09` §3: ancla `|R| ≤ 3`, 0/1440).
> **Pérdida: el factor 2. No polylog, no `2^{y/2}`: dos.**

*(V4: **0 violaciones / 576** de `|ĝ₁|/M ≤ 2·β_anc` sobre vectores de forma TD, `Q ∈ {8,16,32,64}`,
`|c| ∈ {4,5,6}`, cuatro hosts. Holgura: mediana 0.33, máx 1.000.)*

**(A) es la condición de no-trivialidad correcta**: `J' = ∅` es el estrato sin signo (el
término principal, que la cadena cuenta y no necesita cancelar), y `J' ⊆ {a}` es el caso
degenerado en que todo el signo se concentra en `a`. Hay que verificarla en la plantilla —
**ítem de bookkeeping**, no de idea (`J' ⊆ J₀∪{a}` con `|J₀|` creciendo con el estrato).

### 5.1 ⚠ Trampa registrada y esquivada: el nivel 2 mata el ancla

`W1-q` (`R2_capas_q` §2) tiene dos regímenes: el **grueso** usa sólo `ĝ₁`; el **fino** pide
además `|ĝ₂| ≤ (1−γ)M`. Pero `ĝ₂` es el mismo objeto con `t ↦ 2t`, y
`2·(Q/2) = Q ≡ 0`: **el ancla muere al duplicar**. Peor: con `t_a,t_b ∈ {0,Q/2}` el vector
`2t` es **idénticamente 0** y `|ĝ₂|/M = 1` exacto ⟹ `γ = 0`, **régimen fino inutilizable**.

*(V7(a): encontrado, `|ĝ₂|/M = 1.000000000000` exacto.)*

**No hace falta.** El ancla pone `|ĝ₁|/M ≈ 0`, y ahí el **grueso** corre a plena potencia:

```
|E| ≤ e√Y·exp( −Y(1 − |ĝ₁|/M) + Y²/(2M) + Y²/(M−Y) )
    ≤ e√y·e^{−y}(1+o(1))        para |ĝ₁|/M = O(m^{−1/2}), Y ≤ y, M ≥ m−y
```

⟹ **tasa por vértice `→ e^{−1} = 0.3679`** (el `polylog^{1/y} → 1`). Cualquier vara de la
cadena está muy por encima. *(V7(b): mediana `|ĝ₁|/M` en vectores forma-TD = 0.0542 a
`m=256` y 0.0336 a `m=512`, contra la vara prefijada `5·m^{−1/2}` = 0.3125 / 0.2210 —
CUMPLE, y decayendo como `m^{−1/2}`.)*

Esto **elimina** de (TD) la dependencia de `(H_w-q)` en el nivel 2 — la hipótesis de la que
colgaba `Ψ-q`. La capa mod-`Q` de (TD) no consume `ĝ₂`.

---

## 6. Verificación — `codigo/verificar_TD_diadica.py`, **7/7 CUMPLE**

Hosts: `G(256,½)`, `spread(256)`, `twin(256)` (XOR-módulos, control con estructura),
`G(512,½)`, `G(1024,½)`. Criterios en el docstring, fijados antes de correr.

```
V1  identidad + módulos exactos      err_id 1.1e−12 ; err_mod 1.8e−15        CUMPLE
V2  cota refinada (R1), sin ancla    0 viol / 624 (3 formas)                 CUMPLE
      ganancia vieja/nueva: mediana 7.1× , máx 52× ; 569/624 rescatadas de vacuidad
V3  TEOREMA TD-DIAD (ancla)          0 viol / 832 , Q∈{8,16,32,64}, ρ≤5      CUMPLE
      holgura mediana 0.29 , máx 1.000 (ajustada: ρ=0 es la identidad mod-2)
V4  forma (TD), ρ = 2                0 viol / 576 de |ĝ₁|/M ≤ 2·β_anc        CUMPLE
V5  control negativo + escalamiento  0.972 / 0.971 ; razón ×2.03 (pred 2.0)  CUMPLE
V7  trampa del nivel 2               |ĝ₂|/M = 1 exacto ; |ĝ₁|/M ≤ 5m^{−1/2}  CUMPLE
V6  perfil de órdenes (reporte)      masa máx en orden 4 = √2                (reporte)
```

---

## 7. Lo que NO cubre esta nota — **Pendiente heredado**

**El término `e(F)` no es lineal.** `TD_DFT` §2.2 escribe *"`e(F) = ½Σ_u deg_F(u)`"* y lo
trata como combinación lineal de grados. **No lo es**: `e(F)` es cuadrático en el indicador
de `F` (grados **internos**, no hacia conjuntos fijos), así que `ω^{s·e(F)}` no es un
carácter de la forma `Π_{u∈F}(función de u)` y queda fuera del alcance de TD-DIAD (y de
`W1-q`). **Es un ítem heredado de TD-DFT, no de esta nota**, y hay una salida a la vista
(no ejecutada): por el Lema Π, sobre el estrato

```
2e(F) + α + β = k(q+1) − ν_F ,   ν_F := #{u ∈ F : nivel bajo} ∈ {0,…,k}
```

⟹ la firma está determinada por **`(q, ν)`** — **dos** estadísticas, no cuatro; la DFT de
`TD_DFT` §2 es redundante y podría correrse sobre `ℤ_Q²`. La pregunta abierta es si `ν_F`
(o `e(F)`) admite una forma lineal sobre el estrato. Si la admite, agrega **una** coordenada
libre: `ρ = 3`, pérdida `2^{3/2} = 2.83` en lugar de `2` — **el teorema es indiferente**
(§2.1 tolera `ρ` hasta `log₂m`). Si no la admite, el hueco es de TD-DFT.

**Condición (A)** (`J'∖{a,b} ≠ ∅`): bookkeeping de plantilla, §5.

---

## 8. Estado

```
Identidad TD-MOD (ĝ₁ = Σ_J (Πb)(Πa)S_J)              PROBADO    re-verificado 1.1e−12 / 624
|a_v| = |cos θ_v| , |b_v| = |sin θ_v| exactos        PROBADO    1.8e−15
Lema TD-DIAD-M (masa 2^{|c|/2}, sin ancla)           PROBADO    0 viol / 624
  ⟹ rango de TD-MOD: de q < 9.5 a TODO q constante   CUENTA     tabla §1
★ Teorema TD-DIAD (ancla de orden 2 ⟹ mod-2 puro)    PROBADO    0 viol / 832, Q≤64,
  sin restricción de rango en Q, tolera ρ < log₂m               cota ajustada (máx 1.000)
★ Corolario TD: ρ = 2 ⟹ pérdida CONSTANTE 2          PROBADO    0 viol / 576
  (condicional a (A): J'∖{a,b} ≠ ∅)                             (A) = bookkeeping
Pregunta 1 (reducir orden 2^s a órdenes menores)     REFUTADA   brecha √m medida (V5);
  para t arbitrario                                             y no hace falta
Pregunta 2 (evitar Q grande / CRT)                   DESCARTADA Q par es NECESARIO para
                                                                absorber σ_F = el ancla
Trampa: ĝ₂ pierde el ancla (γ = 0)                   ESQUIVADA  W1-q grueso alcanza:
                                                                tasa e^{−1} = 0.368
  ⟹ (TD) NO consume (H_w-q) de nivel 2               CONSECUENCIA  Ψ-q nivel 2 sale del
                                                                camino crítico
e(F) no es lineal (⟹ Θ no es un solo carácter)       PENDIENTE  heredado de TD_DFT §2.2;
                                                                salida: firma = (q, ν)
```

**La foto.** El "rango `q < 9.5`" no era una barrera del método: era el resultado de tirar
`|sin θ_v|` a `1` y de no usar que el signo `σ_F` **es** una coordenada de orden 2. Con las
dos correcciones, la capa mod-`Q` de (TD) **es** la capa mod-2 anclada, con un factor 2 de
precio, para todo `Q = 2^j` — y de yapa el nivel 2 de `Ψ-q` (el que tenía el criterio
fallado a `y=6`) sale del camino crítico de (TD). Lo que queda de la pregunta original no
es la recursión diádica: es la linealización de `e(F)`, que es de `TD_DFT`.
