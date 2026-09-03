# GATE G3 del Lema Agregado bajo (H∞) — vector: la hipótesis, el switching de §3bis y el consumo

> **Qué es esto (03/09).** Gate adversarial de `lema_agregado_Hinf_2026-09-03.md` (incluido §3bis),
> con `lema_host_casi_regular` §3.3/§7 y `prueba_4a_nu` §8c como contexto. Todo número sale de
> `codigo/gate_lema_agregado_g3.py` (partes `A`, `A2`, `B`, `C2`, `D`; criterios prefijados en el
> docstring; predicado de compatibilidad copiado LITERAL de `lema_host_anclas.celda` y cruzado
> contra él en las 18 celdas usadas: 0 diferencias). Los logs de la corrida quedaron en el scratchpad de la sesion
> (no versionados); el script se reproduce con `python gate_lema_agregado_g3.py A A2 B C2 D`.
>
> **Veredicto global: 1 BLOQUEANTE de consumo (§3bis, «el término principal es el del ENSEMBLE»
> + «la ley conjunta sale gratis»), 3 GRAVES (la restricción `η < 0,02`; (H∞) fuerza la
> concentración de grados y NO implica (H2); la identidad de §6 está mal escrita), y el
> switching de §3bis está BIEN (0 fallas sobre 3410 movimientos, biyección exacta).**

---

## Resumen por ítem

| ítem | veredicto | una línea |
|---|---|---|
| (a-i) orden `K` por uso | **OK** | anclas `k+1`, (IND-D) externo `k+3`, E.2-B `k₁+2`; `K = k+3` cubre los tres. Pero §5.3 (L-corr con `D = N(i)∩N(i′)`) usa §3 con `D` INTERNO: es el mismo error que §3bis corrige. |
| (a-ii) (H∞) en `G(m,½)` | **GRAVE (enunciado)** | vale con `η = o(1)`, pero `η_eff = log_m √(2K ln m)`: `0,27–0,40` a `m ≤ 192`, `< 0,11` sólo desde `m ≈ 2^{50}`, `< 0,02` sólo desde `m ≈ 2^{430}`. La cláusula «`η ∈ (0, 0,02)`» excluye a gnp en todo rango pensable; la prueba sólo necesita `η < 0,11`. |
| (a-iii) (H∞) vs casi-regular `ε = 0,2` | **GRAVE (hallazgo)** | desigualdad EXACTA: `Var_u(p_u) ≤ σ₊²·(m^{−1/2+η} + 1/m)`. (H∞) a orden 2 **fuerza `sd(p_u) ≤ ½·m^{−1/4+η/2}`**: el perfil `[0,4, 0,65]` no puede ser típico (a lo sumo `m^{1/2+η}/(4δ²)` columnas a distancia `δ` de `p̄`). El host con perfil tiene `bias̃_ij` medio `= 4Var(p) = 0,021` CONSTANTE en `m` (medido a `m = 96…3072`). |
| (a-iv) ¿(H∞) ⟹ (H2)? | **GRAVE (no)** | (H∞)₂ da sólo `λ ≤ m^{3/4+η/2}` (`tr X̃⁴`); (H2) pide `m^{0,6}`. Contraejemplo ejecutado: bipartición plantada `δ = ½m^{−1/4}`: `max|bias̃₂| = 1,04–1,22× √(4 ln m/m)`, `λ₁ = 1,02–1,09·m^{3/4}` ≫ `m^{0,6}` (4 tamaños). `𝒞 := {(H2) ∧ (H∞)}` tiene que llevar las DOS. |
| (b) switching §3bis | **OK** | `m = 32/40/48`, `k = 6`, `w = 2`, 18 celdas, TODOS los cores, TODOS los `(x,u,y)`: 3410 movimientos, **0 fallas** en compat, misma rebanada, flip de `h_i`, `h_{i′}` idénticos; forward = backward como CONJUNTOS (biyección exacta). `(R,x)` sin `u` admisible: **16,6 %**. ⚠ Corrección de texto: el dominio de `N_S` es `V∖(F∪{a,b})`, no `V∖R` (255/3665 = 7 % de los vértices con el patrón objetivo están en `J₀∪{a,b}`). |
| (c-1) término principal = ensemble | **BLOQUEANTE** | lo que Paso 2 da es `Σ_T Σ_{Π_S(G[S])} μ̄^D μ̄^U`: un funcional del HOST a orden `k+1` (qué `G[S]` aparecen), con pesos del modelo producto CON PERFIL. Ni es el ensemble ni el documento prueba que lo sea: hace falta iterar el lema `k` niveles (no escrito; puntual no se puede: `2^s m^{−1/2} = m^{c−1/2} = m^{0,02} ≥ 1`) y el perfil tiltea el cociente en `O(ε)` (no `o(1)`) para columnas atípicas. |
| (c-2) encadenar `w` condicionales | **GRAVE** | el error por condicional es `√(e(S)/μ(Π^τ_S))` y `μ(Π^τ_S) ≈ μ(Π_S)·P(τ)`: NO es uniforme en la configuración `τ`. Para la ley conjunta en TV: `Σ_σ √P(σ)·m^{−0,11+η} ≤ 2^{w/2}m^{−0,11+η} = m^{c_w/2−0,11+η}`, que es `o(1)` sólo para `w < 0,42k`; la franja media llega a `(1−ε)k` (`w = 0,8k` da `m^{+0,10}`). «`(1+ε)^w` gratis» no está probado. |
| (c-3) `e(S) ≤ 2^s m^{−1+2η}` | **OK (trivial)** | suma de `≤ 2^s` términos `≤ m^{−1+2η}`; pide `K ≥ s = k+1` ✓. Medido gnp: `e(S) = 1,24 / 0,63` a `m = 96/192` (`= (2^7−8)/m`): a `k = 6` el error `L²` es `O(1)`; el régimen es asintótico. |
| (d) identidad de §6 | **GRAVE (texto)** | como está escrita falla en `O(1)` (`max|dev − RHS| = 1,16`). Exacta a `4·10⁻¹⁶` sólo con **(1)** el factor `√(p_a q_a)`, **(2)** `q̄_a := p_a` (densidad de la columna `a`), **(3)** la suma sobre TODO `v` (sin excluir `F₀∪{a,b}`). Con la exclusión, quedan `≤ k₁+2` términos de borde de tamaño `≤ 1` — no es «exacto» y a `m = 40` son del orden del término principal (`mμ̄ ≈ 1,25`). |

---

## (a) La hipótesis (H∞)

### (a-i) Cuenta de órdenes — OK, con una inconsistencia en §5.3

- **Anclas (§3bis)**: `N_{S_x}(π_x⊕e_i⊕e_u)` es conteo de patrones sobre `S_x`, `|S_x| = k+1` ⟹ sesgos
  `bias̃_J`, `J ⊆ S_x`, `|J| ≤ k+1`. La adyacencia a `i` está en el patrón: **no hay sub-host**, orden
  `k+1` ✓. (El dominio correcto es `V∖(F∪{a,b}) = V∖(S_x∪{x})`: el desarrollo de §2 es sobre TODO
  `V`, y la diferencia son `≤ k+2` términos de tamaño `≤ 1` — aditivo `k` contra `N̄ ≥ m·p₋^s = m^{0,31}`
  (con `p₋ = 0,4`), o sea `m^{−0,31}` relativo: menor que el `m^{−0,11}` del lema, pero hay que decirlo.)
- **(IND-D) externo** (`D = N(w)ΔN(w′)`, `w,w′ ∉ F∪{a,b}`): `[z∈U]` es polinomio de grado `≤ 2` en
  `x̃_{zw}, x̃_{zw′}` ⟹ orden `≤ k+3` ✓. Falta en el texto el **re-centrado** del sub-host
  (`x̃^U` usa `p_i^U`, no `p_i`): `p_i − p_i^U` es un sesgo de orden 2 (`O(m^{−1/2+η})`), y el
  desarrollo `Π(x̃+δ)` cuesta `O(j·m^{−1+2η})` extra — inofensivo, pero es un paso, no una cita.
- **E.2-B (§6)**: `S = F₀∪{b}`, `|S| = k₁+1`, `J∪{a}` ⟹ `≤ k₁+2` ✓ (`= k+1` sólo si `k₁ = k−1`;
  en el repo `k₁` es parámetro propio de E.2-B — decir la relación).
- ⚠ **§5.3 (L-corr)** dice «el mismo lema con `D = N(i)∩N(i′)` y sus tres cuadrantes (definidos
  por 2 filas ✓)». Con `i, i′ ∈ J₀ ⊆ S_x`, ése es `D` INTERNO: la copia pura de patrón de §3 es
  incompatible con cambiar la adyacencia a `i` — **exactamente el error que §3bis corrige**. §3bis
  dice que supersede §5.3; entonces §5.3 hay que reescribirlo (o borrarlo), no dejarlo como
  corolario vigente con «Escritura».

### (a-ii) ¿Vale en `G(m,½)` con `η = o(1)`? — sí, pero no con `η < 0,02` (GRAVE de enunciado)

Medido (`parte_A`, `max_{|J|=j}|bias̃_J|` contra `√(2j ln m/m)`, `J` exhaustivo para `j = 2` y
muestreo 20.000 para el resto):

```
 m    j=2            j=3            j=4            j=5           (cociente medido/ref ; η_eff = log_m(max·√m))
 48   0,495 (0,87)   0,520 (0,75)   0,607 (0,76)   0,668 (0,74)    η_eff = 0,32–0,40
 96   0,361 (0,83)   0,474 (0,89)   0,400 (0,65)   0,431 (0,62)    η_eff = 0,28–0,34
192   0,307 (0,93)   0,298 (0,74)   0,293 (0,63)   0,332 (0,64)    η_eff = 0,27–0,29
```

La ley `√(2j ln m/m)` está bien (cociente `0,62–0,93`, 12/12 bajo el criterio `1,3×`). Pero el
`η` que gnp REALIZA es `η_eff = log_m √(2K ln m)`, con `K = k+3 = 0,52 log₂m + 3`:

```
 m = 2^20: 0,213   2^30: 0,160   2^40: 0,130   2^50: 0,110   2^100: 0,064   2^400: 0,021   2^430: 0,020
```

⟹ «(H∞) con `η ∈ (0, 0,02)`» **no lo cumple gnp para ningún `m < 2^{430}`**. Lo que la cuenta de §4
necesita es `−0,11 + η < 0` (más margen), o sea `η < 0,11`, que gnp cumple desde `m ≈ 2^{50}`.
**Corrección:** escribir la hipótesis como «`|bias̃_J| ≤ m^{−1/2+η}` con `η < η₀`, `η₀ := 0,11 −
margen`», y decir que gnp la realiza con `η = log_m √(2K ln m) → 0`.

### (a-iii) ¿Es consistente con casi-regularidad `ε = 0,2`? — sólo como envolvente: (H∞) FUERZA grados concentrados (GRAVE, hallazgo)

**Desigualdad (exacta, dos líneas).** Sea `σ_i := √(p_i q_i)`, `σ₊ := max σ_i ≤ ½`, `r_u := Σ_i x̃_ui`.
Como `d_u − m p̄ = Σ_i (A_ui − p_i) = Σ_i σ_i x̃_ui` (`p̄ = (1/m)Σ_i p_i` es la densidad media, y
`Σ_i p_i = Σ_i d_i/m = m p̄`),
```
   Σ_u (d_u − m p̄)²  =  σᵀ X̃ᵀX̃ σ  =  m·[ Σ_i σ_i²·bias̃_ii + Σ_{i≠j} σ_iσ_j·bias̃_ij ]  ≤  σ₊²·( m² + m³·max_{i≠j}|bias̃_ij| ) ,
```
(`bias̃_ii = 1` exacto por el centrado). Luego
```
   Var_u(p_u)  =  (1/m³)·Σ_u (d_u − m p̄)²  ≤  σ₊²·( 1/m + max_{i≠j}|bias̃_ij| )  ≤  ¼·( m^{−1/2+η} + 1/m )     bajo (H∞) a orden 2.
```
⟹ **`sd_u(p_u) ≤ ½·m^{−1/4+η/2}`**, y el número de columnas con `|p_i − p̄| ≥ δ` es `≤ m^{1/2+η}/(4δ²)`.

**Medido** (`perfil_aditivo`: `P(A_uv=1) = p_u + p_v − p̄`, `p_u ∼ U[0,4, 0,65]`, que da densidad
esperada `p_i` por columna):
```
  m     sd(p)    Var(p) ≤ σ₊²(1/m+max)   ident Σ_{i≠j}bias̃ = (1/m)Σr_u² − m   media bias̃_ij   4Var(p)   max|bias̃_2|  /√(4 ln m/m)
   96   0,079    0,0063 ≤ 0,0746 OK       |dif| = 2,8e−14                       +0,0154        0,0250    0,384        0,88
  192   0,080    0,0063 ≤ 0,0746 OK       0                                     +0,0210        0,0253    0,293        0,89
  384   0,076    ...                      9,1e−13                               +0,0212        0,0232    0,235        0,94
  768   0,074    0,0055 ≤ 0,0445 OK       0                                     +0,0213        0,0219    0,177        0,95
 3072   0,073    0,0053 ≤ 0,0295 OK       —                                     +0,0215        0,0212    0,1175       1,15
  control gnp m=384: sd(p) = 0,026, media bias̃_ij = +0,00015, 4Var(p) = 0,0028
```
La media de `bias̃_ij` sobre pares es **`≈ 4Var(p) = 0,021`, constante en `m`** (a primer orden en `ε`,
porque `r_u ≈ 2m(p_u − p̄)`); el máximo la supera siempre. A `m ≤ 768` el máximo lo domina el ruido
(`≈ √(4 ln m/m)`), a `m = 3072` ya está `1,15×` por encima de la ley gnp, y para `m ≳ (4Var)^{−2} ≈ 2300`
(`η = 0`) el sistemático `0,021` solo ya viola `m^{−1/2}`.

**Consecuencias para el documento.**
1. La cláusula «casi-regular `ε = 0,2`, `p_i ∈ [0,4, 0,65]`» sigue siendo una cota válida, pero bajo
   (H∞) es **vacía como descripción**: el host tiene UN nivel de densidad `p̄ ± O(m^{−1/4})` en rms,
   y sólo `O(m^{1/2+η})` columnas atípicas. La cláusula (5′b) «`L = O(1)` niveles» no es una
   imposición del preprocesamiento sino casi una consecuencia — **casi**: un `S` de `k+1` columnas
   puede contener atípicas, la fracción de tales `S` es `≤ k·m^{−1/2+η}/(4δ²)`, y su peso relativo
   máximo en el cociente es `γ^{2s} = m^{0,46}`; el producto `k·m^{−0,04+η}·δ^{−2}` es `o(1)` con
   margen casi nulo. **Hay que escribir ese paso** (o mantener (5′b) como cláusula explícita).
2. La discusión de §5′ («`γ^s` fatal salvo `ε ≲ 0,07`») mezcla el `ε` de la clase (peor caso) con
   el perfil típico. Bajo (H∞), para anclas típicas `|1 − 2p_i| = O(m^{−1/4})`, y el «`c₁ε`» de
   §5.1 es `O(m^{−1/4})` salvo en las anclas atípicas.
3. El host `perfil_aditivo` (que cumple casi-regular `ε ≈ 0,2` y (P1)) **está FUERA de (H∞)** para
   `m ≳ 2300`: (H∞) no es «una hipótesis más» sobre la clase casi-regular, la reemplaza.

### (a-iv) ¿(H∞) implica (H2)? — NO (GRAVE si el enunciado de `𝒞` lo asumiera)

**Argumento.** `(X̃ᵀX̃)_{ij} = m·bias̃_ij` ⟹ `‖X̃ᵀX̃‖_F² = m²·Σ_{ij} bias̃_ij² ≤ m²(m + m²·m^{−1+2η}) ≤ 2m^{3+2η}`
⟹ `λ_max(X̃ᵀX̃) ≤ √2·m^{3/2+η}` ⟹ `‖X̃‖_op ≤ 2^{1/4}·m^{3/4+η/2}`. Eso es TODO lo que (H∞) a orden 2 da
para el espectro; **(H2) pide `‖Σ‖²_op/m ≤ m^{b₀}`, `b₀ = 0,20`, o sea `‖·‖_op ≤ m^{0,6}`**. Los órdenes
altos de (H∞) son estadísticas de columnas y no controlan `tr X̃^{2ℓ}` (mezclan fila/columna).

**Contraejemplo ejecutado** (`bipart_plantada`: densidad `½−δ` dentro de dos mitades, `½+δ` cruzada,
`δ = ½·m^{−1/4}` ⟹ sistemático `bias̃_ij = 4δ² = m^{−1/2}`, `λ ≈ 2δm = m^{3/4}`):
```
  m     max|bias̃_2| / √(4 ln m/m)   η_eff    λ₁(X̃)    m^{3/4}   m^{0,6} (H2)
  192   0,401 / 1,21×                0,33     54,1      51,6      23,4
  384   0,303 / 1,22×                0,30     94,7      86,7      35,5
  768   0,194 / 1,04×                0,25    152,8     145,9      53,9
 1536   0,151 / 1,09×                0,24    251,2     245,4      81,6
  control gnp m=384: λ₁ = 38,9 ≈ 2√m = 39,2
```
Cumple (H∞)₂ con el mismo `η_eff` que gnp (los sesgos de orden 3 medidos también: `0,59–0,75×` la
ley), y viola (H2) por `m^{0,15}`. Es casi-regular (`sd(p) = 0,012–0,037`, cayendo). **⟹ `𝒞 := {(H2) ∧
(H∞)}` es la forma correcta (§7.4 la escribe así): (H∞) no absorbe a (H2), ni `b₀` sale de (H∞).**
Perturbaciones de rango bajo con entradas `m^{−1/4}` son exactamente el hueco.

---

## (b) El switching de §3bis — OK (0 fallas), con dos precisiones de texto

`parte_B`: `k = 6`, `w = 2`, gnp `m = 32, 40, 48`, 6 celdas por `m` (con `≥ 20` cores), enumeración
exhaustiva de cores por el predicado literal (cruzado contra `celda`: 0 diferencias en 18 celdas).
Para cada ancla `i`, cada core con `h_i = 1`, TODO `x ∈ R∩N(i)`, TODO `u ∈ R∖x` bajo con `x ≁ u`, TODO
`y ∉ F∪{a,b}` con `A_y|_{S_x} = A_x|_{S_x} ⊕ e_i ⊕ e_u`:

```
  movimientos              3410     (255 / 1485 / 3410 acumulado en m = 32/40/48)
  F' no compatible            0
  rebanada (q,p_a,p_b,Δ) distinta   0
  h_i no flipea a 0           0
  algún h_{i'} cambia         0
  backward enumerado independientemente: 3410; forward == backward como conjuntos de (F,x,u,y): sí (0 sin pareja)
  (R,x) sin ningún u admisible:   1859 / 11226 = 16,6 %
  vértices z ∈ F∪{a,b}, z ≠ x, con el patrón objetivo: 395 (140 de ellos en R, 255 en J₀∪{a,b})
```

**Veredicto: preserva la compatibilidad exactamente en la misma rebanada, flipea `h_i` y sólo `h_i`,
y el conteo doble es una biyección — 0 fallas.** Dos precisiones:
- El texto dice «`N_S(π)` sobre TODO `V∖R`». Es **`V∖(F∪{a,b})`** (`= V∖(S_x∪{x})`): `V∖R` incluye
  `J₀∪{a,b}`, y 255 de los 3665 vértices con el patrón objetivo están ahí (7 %). El desarrollo de
  §2 es sobre `V`; la corrección es aditiva `≤ k+2`.
- El 16,6 % de `(R,x)` sin `u` significa que `N_fwd(R)` se anula en una fracción no despreciable de
  cores: la extracción del cociente `|A₁|/|A₀|` tiene que ser la AGREGADA (promedios sobre `A₁`,
  `A₀`), no una uniformidad por core. El documento lo hace así (L¹ sobre patrones); conviene decirlo.

---

## (c) El consumo de §3bis

### (c-1) «El término principal es el cociente de dos puntos del ENSEMBLE» — BLOQUEANTE

Lo que Paso 2 produce, agrupando por `S = T∪{a,b}`, es
```
   Σ_{T ⊆ Ω, |T| = k−1}  Σ_{π ∈ Π_S(G[S])}  μ̄^{(1)}_S(π)·M̄_S(π) ,        M̄_S(π) := Σ_{u ∈ L(S,π)} μ̄(π⊕e_i⊕e_u) ,
```
con `Π_S(G[S])` los patrones admisibles **del grafo real `G[S]`**, y `μ̄` el producto **con el perfil
`(p_i)_{i∈S}`**. Es un funcional del host a orden `k+1` — qué `(k+1)`-subgrafos inducidos aparecen y
con qué frecuencia — no un número del ensemble. Para identificarlo con el cociente de T-ens hacen
falta DOS cosas que el documento no prueba:

1. **La iteración.** Que `Σ_T Φ(G[T∪{a,b}])` valga `E_ens[Φ]·C(m,k−1)·(1+o(1))` para los `Φ ≥ 0` que
   aparecen. Puntualmente NO sale de (H∞): el conteo de un `(k+1)`-subgrafo etiquetado tiene error
   `Σ_J c_J bias̃_J` con `|c_J| ≤ γ^{|J|}`, cota `(1+γ)^s·m^{−1/2+η} = m^{0,144+η}` (y **`2^s·m^{−1/2} =
   m^{c−1/2} = m^{0,02} ≥ 1` incluso con `p ≡ ½`**: el orden `k+1` está justo por encima del umbral
   `c = ½` donde el conteo puntual de subgrafos deja de seguirse del small-bias). Sí sale,
   plausiblemente, iterando el MISMO lema `L²` nivel por nivel (`k` aplicaciones, cada una con un
   peso no negativo de masa `≥ m^{−c/2}`, costo `k·m^{−0,11+η} = o(1)`) — **pero eso es un lema
   nuevo, no está escrito, y es donde vive la dificultad**: es la versión host del «la familia
   ventaneada del host se distribuye como el ensemble» que toda la vara-lado-host persigue.
2. **La medida.** El ensemble de T-ens (`exacto_w2`: uniforme sobre grafos etiquetados de la
   rebanada) coincide con el modelo producto **sólo si `p_i` es constante sobre `S`** (con `p`
   constante, todos los grafos de una rebanada tienen el mismo número de aristas y son
   equiprobables — para cualquier `p`). Con perfil, el cociente de dos puntos del modelo producto es
   `ρ_i^{perfil} ≈ (p_i/q_i)·(…)`, un tilt `1 − 2p_i = O(ε)` respecto del ensemble — **no `o(1)`**:
   es el «TILT `O(1)`» de `lema_host` §3.3/§7 Paso 3, que el propio documento cita y que la
   frase «`(1 + O(m^{−0,11+η}))`» contradice. Bajo (H∞) el tilt es `O(m^{−1/4})` para columnas
   típicas (por (a-iii)), lo que lo vuelve `o(1)` **para anclas típicas** — pero eso hay que
   decirlo y probarlo, y las atípicas (`m^{1/2+η}/(4δ²)` columnas) quedan con tilt `Θ(δ)`.

**Lo que SÍ queda probado (módulo Paso 4 y 5′b):** `|A₁|/|A₀| = ρ^{host,perfil}(t)·(1 + O(m^{−0,11+η}))`
con `ρ^{host,perfil}` el cociente del modelo producto con perfil **sobre los `G[S]` reales del
host**. Eso alcanza para la COTA `|b_i| ≤ c₁ε + c₂/√r` de §5.1 (que es lo que la vara consume vía
`2^{−w} ≪ 0,947^r`), y para eso no hace falta el ensemble. **No alcanza para «la paridad es la del
ensemble `(1+o(1))`» ni para «T-ens + esto = la vara del lado host».**

**Corrección de texto (§3bis, párrafo «El término principal…»):** reemplazar «es el cociente de dos
puntos del ENSEMBLE — que T-ens calcula» por «es el cociente de dos puntos del modelo producto con
perfil `(p_i)_{i∈S_x}` sobre los `G[S_x]` reales del host; coincide con el del ensemble si (i) la
distribución empírica de `G[S]` sobre los `(k+1)`-conjuntos es la del ensemble sobre los pesos
admisibles [LEMA NUEVO, iterar §3 `k` niveles] y (ii) `p_i ≡ p̄` sobre `S_x` [falso en general;
`O(m^{−1/4})` para columnas típicas bajo (H∞) por (a-iii)]». Y en §5.4 bajar «PROBADO módulo gate
bajo (H∞)» a **Reducción** con esos dos ítems nombrados.

### (c-2) El encadenamiento de `w` condicionales — GRAVE

El error del lema en cada condicional es `√(e(S)/μ(Π^τ_S))` (Cauchy–Schwarz sobre el conjunto
admisible, Paso 3), y al condicionar en `h_{J₀∖i} = τ` el conjunto admisible se restringe:
`μ(Π^τ_S) ≈ μ(Π_S)·P(τ | S)`. **El error relativo NO es uniforme en `τ`: crece como `P(τ)^{−1/2}`.**
Medido a `w = 2` (`parte_C2`, 24 celdas, `m = 40/48`): las masas `P(h_{i′} = τ)` van de `0,15` a
`0,85` (factor `√7` entre condicionales), y el cociente condicional `ρ|τ` difiere del incondicional
en `e^{±0,3…1,0}` con signo sistemático (`τ = 0` sube `ρ`, `τ = 1` lo baja: anticorrelación por el
conteo fijo de bajos — parte del modelo, no error).

Para la ley CONJUNTA de `w` anclas en la franja media (`εk ≤ w ≤ (1−ε)k`, T-ens §1):
- multiplicativo por configuración `σ ∈ {0,1}^w`: el peor prefijo tiene masa `≈ 2^{−w}·poly`, error
  `√(e·2^w/μ(Π_S)) = m^{−0,11+η+c_w/2}`, `c_w := w/log₂m`;
- en variación total (lo que la paridad necesita): `Σ_σ P(σ)·err(σ) ≤ Σ_σ √P(σ)·m^{−0,11+η} ≤
  2^{w/2}·m^{−0,11+η}` (Cauchy–Schwarz), o sea el MISMO exponente `c_w/2 − 0,11 + η`.

```
   w = 0,2k:  c_w/2 − 0,11 = −0,058   (cierra)
   w = 0,42k:               −0,001   (frontera)
   w = 0,5k:                +0,020   (NO cierra)
   w = 0,8k:                +0,098   (NO cierra)
```
⟹ **«`(1 + O(m^{−0,11+η}))^w = 1 + o(1)`» sólo está justificado para `w < 0,42k`; la franja media
llega a `(1−ε)k`.** No es un contraejemplo a la conclusión, es una prueba que no cubre el rango.
Salida posible: encadenar sobre el estadístico 1-D `n_h := Σ_i h_i` (switching sumado sobre las
anclas altas), donde `Σ_t √P(n_h = t) ≤ √(w+1)` y el error TV es `√w·m^{−0,11+η} = o(1)` — pero
entonces el término principal por nivel es un promedio sobre `{n_h = t}` de un estadístico del
core, que vuelve a pedir (c-1). **Corrección de texto:** en §3bis, párrafo «Por qué la ley
CONJUNTA…», cambiar «vale con el mismo error» por «vale con error `√(e(S)/μ(Π^τ_S))`, que depende
de la masa de la configuración condicionante», y reetiquetar el párrafo de **Probado** a
**Esquema (cubre `w < 0,42k`)**.

### (c-3) `e(S) ≤ 2^s m^{−1+2η}` — OK (trivial), con una lectura de régimen

`e(S) = Σ_{J⊆S,|J|≥2} bias̃_J² ≤ (2^s − s − 1)·m^{−1+2η}` si `K ≥ s`; con `s = k+1 ≤ K = k+3` ✓. En el
sub-host, `(4/ε)²` (el `4` de los `≤ 4` sesgos y el `m/|U| ≤ 1/ε`, ambos al cuadrado): el texto pone
`(4/ε)`, es `(4/ε)²` — inofensivo en el exponente. Medido gnp (`|S| = 7`, 200 `S` al azar):
`e(S)` media `1,24 / 0,63` a `m = 96 / 192`, exactamente `(2^7−8)/m` — a `k = 6` el error `L²` del
lema es `O(1)` y el régimen `m^{c−1} ≪ 1` pide `m ≫ 2^{s/(1−c)}`. Ninguna medición a `m ≤ 192`
puede testear el lema; hay que decirlo cuando se cite `colae_a3`.

---

## (d) La identidad de §6 (E.2-B) — GRAVE de texto: falta un factor y no es exacta con la exclusión

`parte_D` (gnp `m = 40`, `k₁ = 4`, 30 tuplas `(a, b, F₀, target)` al azar, `RHS := m·μ̄(target)·
Σ_{J⊆S} c_J(target)·bias̃_{J∪{a}}`, `S = F₀∪{b}`):

```
  variante de dev                                  max|dev − RHS|    max|dev − √(p_a q_a)·RHS|
  literal: q̄_a = p_a, v ∉ F₀∪{a,b}                 1,163             0,575
  q̄_a = ½, v ∉ F₀∪{a,b}                            1,211             0,675
  q̄_a = p_a, TODO v                                 1,111             4,4e−16   ← la única exacta
```

La identidad exacta es
```
   Σ_{v ∈ V} 1[A_v|_S = target]·(A_av − p_a)  =  m·μ̄(target)·√(p_a q_a)·Σ_{J⊆S} c_J(target)·bias̃_{J∪{a}} ,
```
porque `A_av − p_a = √(p_a q_a)·x̃_va` y `1[A_v|_S = target] = μ̄(target)·(1 + Σ_{J≠∅} c_J Π_{i∈J} x̃_vi)`
(el término `J = ∅` da `bias̃_{a} = 0`). Tres correcciones al texto de §6:
1. falta el factor **`√(p_a q_a)`**;
2. **`q̄_a` tiene que ser `p_a`** (la densidad de la columna `a`); si `q̄_a` es otra cosa (la `q̄` de la
   celda, `½`), aparece el término extra `(p_a − q̄_a)·N_S(target) = (p_a − q̄_a)·m·μ̄·(1 + D_S(target))`,
   que trae la desviación PUNTUAL `D_S(target)` — no controlada por (H∞) en `L²`;
3. la suma sobre `v ∉ F₀∪{a,b}` **no es exacta**: quedan `≤ k₁+2` términos de borde (`v = a`
   aporta `−p_a·1[A_a|_S = target]`; `v ∈ S` puede coincidir porque `A_vv = 0`), de tamaño `≤ 1`
   cada uno, contra un término principal `m·μ̄ ≈ m^{1−c′}` — relativo `O(k·m^{−(1−c′)})`, `o(1)`,
   pero «exacto» no. A `m = 40` son del orden del principal (`mμ̄ ≈ 1,25`).
Con eso, «`dev²` es función explícita de los sesgos de `S`» sigue valiendo (sumando el borde como
error), y el resto de §6 queda como estaba: **Esquema**.

---

## Correcciones exactas al texto (lista para aplicar)

1. §1: «`η ∈ (0, 0,02)`» → «`η < 0,11 − margen`»; «Vale en `G(m,½)` (`η = o(1)`)» → «Vale en `G(m,½)`
   con `η = log_m √(2K ln m) → 0` (`< 0,11` desde `m ≈ 2^{50}`; `< 0,02` sólo desde `m ≈ 2^{430}`)».
2. §1, nuevo párrafo tras (H∞): «(H∞) a orden 2 implica `Var_u(p_u) ≤ σ₊²(m^{−1/2+η} + 1/m)`:
   el host tiene un solo nivel de densidad `p̄ ± O(m^{−1/4+η/2})` en rms y `≤ m^{1/2+η}/(4δ²)`
   columnas a distancia `≥ δ`. La casi-regularidad `ε = 0,2` es envolvente, no perfil típico.
   (H∞) NO implica (H2): sólo `‖X̃‖_op ≤ 2^{1/4}m^{3/4+η/2}`; la bipartición plantada con
   `δ = ½m^{−1/4}` cumple (H∞) y viola (H2). `𝒞` lleva las dos.»
3. §3bis: «`N_S(π)` sobre TODO `V∖R`» → «sobre `V∖(F∪{a,b})`; el desarrollo de §2 es sobre `V` y
   la diferencia es aditiva `≤ k+2`».
4. §3bis, «El término principal es el del modelo producto con la ventana, es decir el cociente de
   dos puntos del ENSEMBLE — que T-ens calcula» → el texto de (c-1) arriba (modelo producto CON
   PERFIL sobre los `G[S]` REALES; ensemble sólo con dos lemas más, nombrados).
5. §3bis, «vale con el mismo error» (condicionales) → «vale con error `√(e(S)/μ(Π^τ_S))`»;
   «`(1 + O(m^{−0,11+η}))^w = 1 + o(1)`» → «`≤ 2^{w/2}m^{−0,11+η}` en TV: `o(1)` sólo para `w < 0,42k`;
   la franja media pide otra ruta (encadenar `n_h = Σh_i`)»; etiqueta **Esquema**.
6. §3bis último párrafo y §5.4: «T-ens + esto = la vara del lado host» y «PROBADO módulo gate bajo
   (H∞)» → **Reducción** a (i) la iteración de §3 sobre `k` niveles y (ii) el tilt de perfil
   `O(m^{−1/4})`/`Θ(δ)` en columnas típicas/atípicas. Lo que queda Probado-módulo-gate es
   `|A₁|/|A₀| = ρ^{host,perfil}·(1+O(m^{−0,11+η}))` y, con §5.1, `|b_i| ≤ c₁ε + c₂/√r`.
7. §5.3: borrar o reescribir — `D = N(i)∩N(i′)` es INTERNO y §3 no aplica (mismo error que §3bis
   corrige).
8. §3 Paso 1: agregar el re-centrado `p_i → p_i^U` (costo `O(j·m^{−1+2η})`); §3 Paso 5: `(4/ε)` → `(4/ε)²`.
9. §6: la identidad con `√(p_a q_a)`, `q̄_a := p_a`, suma sobre todo `V`, y «exacto» → «exacto módulo
   `≤ k₁+2` términos de borde de tamaño `≤ 1`».
10. §7.4: «`𝒞 := {hosts con (H2) y (H∞)}`» está bien; agregar que (H∞) fuerza `sd(p_u) ≤ ½m^{−1/4+η/2}`
    y que por eso «(P3) con `L = O(1)` niveles» es casi redundante — pero el paso de las columnas
    atípicas (`k·m^{−0,04+η}δ^{−2}`) hay que escribirlo o mantener la cláusula.

## Qué NO se testeó (por tiempo)

- El Paso 4 (constante de `μ(Π_S) ≥ m^{−c/2}`) y la CS por clases de peso de 5′b: fuera de mi vector.
- La iteración de (c-1) a `k` niveles: sólo se argumenta que es necesaria y que puntualmente no sale
  (`2^s m^{−1/2} = m^{0,02}`); no se intentó escribirla.
- El encadenamiento por `n_h` de (c-2): nombrado, no escrito.
