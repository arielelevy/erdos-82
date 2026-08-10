# Consistencia post-centrado: propagación mecánica, y las cuatro inconsistencias reales

**2026-08-09.** Pasada de bookkeeping que ejecuta los seis ítems de
`centrado_y_conjunta_2026-08-09.md` §7. **Sin matemática nueva**: renombres, valores
numéricos, reescritura de una sección a la base centrada, y el índice de dependencias
que el manuscrito va a necesitar. Etiquetas: **Aplicado / Requiere decisión / ⚠
INCONSISTENCIA**.

---

## ► RESUMEN: LO QUE LA PROPAGACIÓN ENCONTRÓ

Cuatro incompatibilidades entre documentos vigentes, en orden de gravedad:

```
I1  El estado global de (RAM) está declarado de TRES maneras incompatibles el mismo día
I2  centrado §5.1 propone un flip de la WLOG de C2 que NO funciona como está escrito
I3  El flip WLOG q ≥ ½ vacía las tres ramas ralas de la cuatricotomía (nadie lo dijo)
I4  tecnicas_exportables exporta la versión de C1-E que integracion §4.1 midió FALSA
```

Detalle en §6. Lo mecánico ya está aplicado (§1–§4, con la lista de ediciones); lo que
requiere decisión está marcado y **no** se tocó.

---

# 1. Sustitución global `B̂_spec → B̂_σ`

## 1.0 El diccionario, en tres líneas

```
Σ  = P^{−1/2}(A − p𝟙ᵀ) ,  P = diag(p_v(1−p_v)) ,  κ₀ = min_v p_v(1−p_v)
B̂_σ    := ‖Σ‖²_op/m           ∈ [3.87, 4.37]  para TODO q y TODO m   (density-free)
B̂_spec := ‖A−p𝟙ᵀ‖²_op/m       (el de S1)      ≈ 1 a q = ½, se hunde como 4q(1−q)
B̂_½    := ‖A−½J‖²_op/m        (el de C1-E)    ≈ 1 a q = ½, DIVERGE como m(1−2q)²/4
sandwich probado (C3, 0/21):   κ₀·B̂_σ  ≤  B̂_spec  ≤  ¼·B̂_σ
```

**La regla de traducción, y por qué casi nada se mueve.** A `q = ½` vale `κ₀ = ¼`, el
sandwich se cierra y `B̂_σ = 4B̂_spec = 4B̂_½ ≈ 4`. Como **todas** las constantes del
proyecto se midieron y se escribieron a `q = ½`, cada aparición de la forma
`f(4B̂_spec)` pasa a `f(B̂_σ)` **con el mismo número**. Sólo cambian de valor las
expresiones donde el `4` no venía acompañado.

## 1.1 Tabla de sitios

| # | dónde | expresión vieja | enunciado correcto (base centrada) | ¿cambia el número? | estado |
|---|---|---|---|---|---|
| 1 | `C1_energia_TD` §3 (Lema C1-E) | `16B̂_spec²/m² − 1/m ≤ μ₂ ≤ 4B̂_spec/m`, `B̂_spec = ‖A−½J‖²/m` | `(B̂_σ²/m−1)/(m−1) ≤ μ₂^c ≤ (B̂_σ−1)/(m−1)` | **SÍ — la constante pasa de 4 a 1** (mismo producto a `q=½`); y el objeto pasa de `B̂_½` (que diverge) a `B̂_σ` (density-free) | **aplicado** |
| 2 | `C1_energia_TD` §3 (Chebyshev) | `F₂(t) ≤ 4B̂_spec/(mt²)` | `F₂^c(t) ≤ B̂_σ/((m−1)t²)` | sólo nombre a `q=½` | **aplicado** |
| 3 | `C1_energia_TD` §4 | `(TD) tolera B̂_spec ≤ m^{1−ρ}` | `B̂_σ ≤ m^{1−ρ}` | sólo nombre | **aplicado** |
| 4 | `C1_energia_TD` §5 | `μ₂ ≥ Ft² ⟹ B̂_spec ≥ Ft²m/4` | `μ₂^c ≥ Ft² ⟹ B̂_σ ≥ Ft²m` | **SÍ — desaparece el `/4`** | **aplicado** |
| 5 | `molienda_RAM` §2 | «el parámetro único es `B̂_spec = ‖A−p𝟙ᵀ‖²/m`, ratio 1.000» | el parámetro único es `B̂_σ`; el ratio 1.000 se midió a `q≈½`, donde el sandwich se cierra | sólo nombre; ⚠ la *conclusión* de unificación era prematura | **aplicado** |
| 6 | `M1_bulk` §5 (Lema S1) | `Σdev² ≤ λ/κ₀`, outliers `≤ λ/(κ₀t²)` | `dev = Σ·𝟙_{D'}` ⟹ `Σdev² ≤ m·B̂_σ·D`, outliers `≤ m·B̂_σ/t²` | **SÍ — es más AFILADA** (`m·B̂_σ ≤ λ/κ₀`) | **aplicado** |
| 7 | `molienda_TD` §1.3 (3) | `A_w ≤ 1.01(1+4B̂_spec)`, `A_1 ≤ 1.01(1+2√(B̂_spec m))` | `A_w ≤ 1.01(1+B̂_σ)`, `A_1 ≤ 1.01(1+√(B̂_σ m))` | no (`√(1.01·5)` en los dos) | **aplicado** |
| 8 | `molienda_TD` §3 (cota final) | `√(1.01(1+4B̂_spec)·m)`, «`B̂_spec ≤ 1`» | `√(1.01(1+B̂_σ)·m)`, «`B̂_σ ≤ 4.37`» | no (`1.36` idéntico) | **aplicado** |
| 9 | `molienda_TD` §4.3 | `λ = B̂_spec·m` en la cita de S1; `ε ≈ √(yB̂_spec/m)/x` | forma centrada de S1; `ε ≈ √(yB̂_σ/m)/x` | sólo nombre | **aplicado** |
| 10 | `molienda_C2` §1.0 | `F₂(t) ≤ 4B̂_spec/(mt²)`, `x_{ac} = ½(1−β̃₂)` | `F₂^c(t) ≤ B̂_σ/((m−1)t²)`, **`x_{ac} = 2q(1−q)(1−β₂^c)`** (sustitución directa de `β̃₂ = (1−2q)²+4q(1−q)β₂^c`) | sólo nombre a `q=½`; la centralidad de `x` se corre de `½` a `2q(1−q)` | **aplicado** |
| 11 | `molienda_C2` §1.3 | `ε ≤ (e/ε₀)√(1+4B̂_spec)m^{−½}` | `ε ≤ (e/ε₀)√(1+B̂_σ)m^{−½}` | no (`183·m^{−½}log₂m` idéntico) | **aplicado** |
| 12 | `molienda_C2` §1.5 | `avg N₁ ≥ …(1 − 4B̂_spec m^{−½})` | `…(1 − B̂_σ m^{−½})` | no | **aplicado** |
| 13 | `molienda_C2` §2.2 (entrada blanda) | `E[ρ̃²] ≤ 8B̂_spec/m + 2/m`, `‖Ξ‖/(σ²√y) = O(√(yB̂_spec/m))` | `≤ 2B̂_σ/m + 2/m`, `O(√(yB̂_σ/m))` | no | **aplicado** |
| 14 | `TD_reparacion` §4, §5 | `A_w ≤ 1.01(1+4B̂_spec)`, `‖g‖²(1+4B̂_spec)` | `1.01(1+B̂_σ)`, `‖g‖²(1+B̂_σ)` | no | **aplicado** |
| 15 | `residuo_bloques` §1, §4 | `(TD) tolera B̂_spec ≤ m^{1−ρ}`; tabla «`B_spec` inicial 7.68 / 22.89 / …» | `B̂_σ ≤ m^{1−ρ}`; ⚠ **la tabla está en la escala vieja y hay que RE-MEDIRLA en `B̂_σ`** | la tabla sí (×4 aprox. a `q≈½`, más fuera) | **anotado; re-medición pendiente** |
| 16 | `teorema_RAM` §0.15, §0.17, §2 fila 9, §3 | `B̂_spec ≈ 1`, `B_spec = O(1)` como hipótesis | `B̂_σ ≈ 3.9–4.4` en hosts duros, `26/60/101` en estructurados; deja de ser hipótesis (es density-free) | **SÍ — el número medido pasa de ≈1 a ≈4** | **aplicado** |
| 17 | `tecnicas_exportables` §(C1-E) | `16B̂²/m²−1/m ≤ μ₂ ≤ 4B̂_spec/m` con `B̂_spec = ‖A−p𝟙ᵀ‖²/m` | **la combinación es FALSA** (ver §6, I4); vigente = la centrada | — | **aplicado (corregido)** |
| 18 | `Hw_cuantificada`, `Hcola_momentos`, `M2min_ensamblaje`, `T2_B_codeg` | `B_spec` = `λ_max(codeg centrada)/(2s̄√m)` | ⚠ **TERCER objeto**, otra escala (Wigner). No lo cubre el sandwich. Renombrarlo `B_T2` | — | **requiere decisión** |
| 19 | `integracion_constantes` fila 24 y §4.1 | «DOS objetos distintos, INCOMPATIBLE» | ✅ resuelta por el centrado (uno solo, `B̂_σ`); queda vivo el de T2 | — | **aplicado (marcado resuelto)** |

## 1.2 Lo que NO cambia de valor, dicho de una vez

`ε` de C2 (`183·m^{−½}log₂m`), `1.36` de la cota de (TD), `√(1.01·5) = 2.247`,
`δ* = 0.0249 / 0.0302`, `t_binding = 0.624`, `γ_max = 0.0152`, `K = 1.5`, `ν`, `c*`,
`x*`. **La sustitución no mueve ninguna constante final** — mueve la *validez*: lo que
antes valía sólo a `q = ½` ahora vale a toda densidad.

---

# 2. Dar vuelta la WLOG: `p̄ ≤ ½` → `q ≥ ½`

**El hecho** (`centrado_y_conjunta` §5.1, Probado): `F(G) = F(Ḡ)` + **Lema COMP**
(`β₂^c` complemento-invariante salvo `O(1/m)`, verificado 0/12) + boost monótono
(`dens(candidato) = q + t(1−q)`, exacta) ⟹ el grado de libertad del complemento se gasta
del lado del boost, que es el binding. Consecuencia: **WLOG `q ≥ ½`**, y con el corte
del Lema 11 por arriba, la cadena sólo se necesita en **`q ∈ [½, 0.544]`**.

| # | enunciado a dar vuelta | dónde | versión correcta | estado |
|---|---|---|---|---|
| W1 | «Post-AKS, WLOG `d := δ(H) ≤ m/2`» | `consolidacion_RAM` §1 | «Post-AKS, WLOG `q := p̄ ≥ ½`» | **anotado** (el borrado de la tricotomía requiere decisión, ver I3) |
| W2 | «WLOG el gap es bilateral (y WLOG `p̄ ≤ ½`)» | `molienda_C2` §1.3 | el gap bilateral se mantiene; la WLOG de densidad pasa a `q ≥ ½` | **aplicado** |
| W3 | «Con `p̄ ≤ ½` … `#{a₀} ≥ ε₀m/2 > 0`» | `molienda_C2` §1.4 | ⚠ **NO se arregla cambiando vecino por no-vecino** (ver I2). Versión correcta: `#{a₀ ≁ b, a₀ ≁ b'}/m ≥ (½−q) + ε₀/2`, positivo **sii `q < ½ + ε₀/2`**; salvado por `q ≤ 0.544` **sii `ε₀ > 0.088`** | **aplicado, con la restricción nueva declarada** |
| W4 | «host post-AKS (`p_v ∈ [η,1−η]`, `p̄ ≤ ½` WLOG)» | `molienda_C2` §2 (entrada blanda) | `q ≥ ½` WLOG; la entrada blanda es simétrica en `q ↔ 1−q` (`σ² = yq(1−q)`) ⟹ **no cambia ningún número** | **aplicado** |
| W5 | cuatricotomía `d ≤ m/y` / rendija / CLT-ralo / denso | `banda_rala` §4, `rendija_poisson` §4, `consolidacion` §1, `teorema_RAM` §2 fila 2, `integracion_constantes` §5 y filas 29–30 | ⚠ **las tres ramas ralas quedan VACÍAS** bajo `q ≥ ½` (ver I3) | **requiere decisión — NO aplicado** |
| W6 | «la rama densa se define como `q ∈ [η₁, ½]`» | `integracion_constantes` §4.2 pto 1 | `q ∈ [½, 0.544]` | **anotado** |
| W7 | Lema RES: «traslación de densidad absorbida por `q`» | `residuo_bloques` §2 | con la maquinaria density-free la traslación es **gratis**; y como `F` es monótona en inducidos, `H[W]` se puede complementar por separado ⟹ WLOG `q(H[W]) ≥ ½` también en el sub-host | **anotado (una línea por escribir)** |

---

# 3. `TD_formal` §2, reescrita en base `φ`

**Aplicado**: `TD_formal_2026-08-09.md` §2 fue reemplazada entera y §3 reescrita. Lo que
la nueva versión hace y lo que deliberadamente **no** hace:

- **No repite la cuenta rota.** La versión vieja cerraba con
  `ε = O(m^{−½}·polylog)` apoyándose en `C(m,w)·m^{−w} ≤ 1/w!` ⟹ `Σ_w = e`. El valor
  exacto es `C(m,w)·N̄_w/#F_j = C(y−3,w)` ⟹ `Σ_w = 2^{y−3} = m^c/8`
  (`molienda_TD` §2c, identidad exacta 0/785). Eso está escrito como corrección, no
  como resultado.
- **Sí escribe lo que quedó probado en base `φ`**: el diccionario exacto
  `χ_J = Σ_{I⊆J}(1−2q)^{|J|−|I|}(−2√(q(1−q)))^{|I|}φ_I` (triangular, no aumenta el
  orden); TD-X intacto (es una identidad en `χ`) con expansión de 4 términos y constante
  `f(q)² ≤ 2`; el término `I = ∅` identificado como **coherente** y adjudicado a Mod-2;
  y la energía **incondicional** `E_w^φ/C(m,w) ≤ m(1+B̂_σ^{w/2})` a toda densidad
  (En-K-c + En-K′ + C1-E-c).
- **Apunta al estado real**: `TD_reparacion` §4 — cadena reparada
  `Σ_w C(y−3,w)(1−κ)^{y−3−w} = (2−κ)^{y−3}`, cierre sii `κ > 2 − 2^{1/(2c)}`
  (`κ ≥ 0.078` a `c=0.52`, `κ ≥ 0.102` a `c=0.53`), negación ⟹ sesgo `t ≥ 0.90` ⟹ rama
  GNNW con margen `10.3×`. Y las dos cosas que faltan: **(TD-NA) agregada + layer-cake**
  (es falsa punto a punto, medido) y la **transferencia familia libre → cores
  compatibles**.
- **Corrige el encuadre del cabezal**: (TD) ya **no** es «condicional a (H̄-final) +
  `B_spec`» — (H̄-final) fue disuelta por el perfil y `B_spec` fue reemplazado por
  `B̂_σ`; lo abierto es otra cosa.

---

# 4. `t_boost`: cuál es el número y cuál va en cada lugar

**Corrido en frío** (`K_p_gnnw.py`, con el fix `λ>1 ⟹ λ·G(1/λ)` ya presente en el
código; bisección sobre `K(½+t/2) = ½+δ`):

```
K(p) post-fix:  0.5048 (½)  0.5279 (.55)  0.5357 (.567)  0.5453 (.588)
                0.5509 (.60) 0.5624 (.625) 0.5739 (.65)  0.5971 (.70)

δ = 0.01929 (vara GNNW)   →  p = 0.5313  →  t_boost = 0.0626
δ = 0.02490 (δ*, γ=0.01)  →  p = 0.5435  →  t_boost = 0.0871
δ = 0.03024 (δ*, γ=0.005) →  p = 0.5551  →  t_boost = 0.1102
```

**Los dos valores post-fix difieren por una razón legítima: `t_boost` es función de `δ`**
(`t_boost(δ) = 2·(K^{−1}(½+δ) − ½)`, creciente). No hay dos definiciones en conflicto:
hay una definición evaluada en dos `δ`. El `0.134` sí es un error — sale de la tabla
`K(p)` **pre-fix** de `calco_GNNW` §3, donde el cruce con la vara caía en `p ≈ 0.567`
en vez de `p ≈ 0.531`.

**Cuál va en cada lugar (regla: usar el conservador para el uso que se le da):**

| uso | valor correcto | por qué |
|---|---|---|
| enunciado del solapamiento de la dicotomía en el punto de trabajo | **0.0871** (`[0.087, 0.225]`) | es el `δ*` que el teorema declara |
| cota de lo que la rama GNNW cubre **para todo `δ` publicable** | **0.0626** | vale desde la vara |
| tamaño del residuo que RES/Frieze–Kannan tiene que absorber (`γ_FK < F·t_boost²`) | **0.0871** | residuo más grande = conservador ⟹ `γ_FK < 7.6·10⁻³` |
| márgenes de `TD_reparacion` §4 (`t/t_boost`) | **0.0871** | margen más chico = conservador |

**Documentos corregidos** (aplicado):

```
calco_GNNW §3        tabla K(p) marcada PRE-FIX/MUERTA + tabla post-fix; t_b 0.134 → 0.0626/0.0871
calco_GNNW §4, §5    solapamiento [0.14,0.25] → [0.087,0.225]; cruce p≈0.57 → p≈0.531
C1_energia_TD §5,§6  «escala < 0.134» → «< 0.087»
teorema_RAM §0.17    «escala < 0.134» → «< 0.087»
residuo_bloques      hereda de C1_energia_TD (la escala del residuo)
TD_reparacion §4     tabla de márgenes: 7.3/6.9/6.7/6.4/5.7/5.3 → 11.2/10.6/10.3/9.8/8.7/8.2;
                     «t₁ ≈ 0.23» → t_free = 0.2249 (márgenes 4.3/4.1/4.0/3.8/3.4/3.2, sin cambio)
K_p_gnnw.py          docstring: valores pre-fix reemplazados por los post-fix
integracion_const §4.3 marcada CONFIRMADA con los tres valores
```

**Pendiente de decisión**: `CLAUDE.md` y `adversarial_RAM` también citan `0.134`; no se
tocaron (uno es configuración del proyecto, el otro es registro de una pasada cerrada).

---

# 5. Tabla maestra de dependencias (el índice del manuscrito)

Estados: **P** = Probado · **PC** = Probado condicional · **C** = Cuenta ·
**M** = Medido (criterio prefijado) · **X** = Pendiente/Abierto · **✗** = Refutado.

| lema / pieza | enunciado en una línea | est. | depende de | documento |
|---|---|---|---|---|
| **F(G) = F(Ḡ)** | `G[U]` `d`-regular ⟺ `Ḡ[U]` `(|U|−1−d)`-regular | P | — | `molienda_C2` §1.3 |
| **COMP** | `β₂^c` es complemento-invariante salvo `O(1/m)` ⟹ WLOG `q ≥ ½` | P (0/12) | F(G)=F(Ḡ) | `centrado_y_conjunta` §5.1 |
| **N1/N2 (AKS)** | WLOG host `(1+ε_reg)`-casi-regular, `m ≥ γn` | P | AKS Teor 1.2 + complemento | `consolidacion` §1 |
| **Umbral de swaps** | `#1-swaps ≈ y²m^{1−c}`, abundantes sii `c < 1` | P+M | — | `RAM_umbral_swaps` |
| **T v2** | `F ≥ ηm` (A1) ∨ `E[Z] = Ω(y²)` | P | umbral, Lema D | `sintesis_RAM` |
| **Lemas P / E / E1** | clausura: perfil bimodal, `x* > ⅔`, dirección por unión | P | `c* < 1/log₂3` | `RAM_clausura_dicotomia` |
| **Flujo + telescopio** | identidad de doble conteo; cierra sii `K < 2/(1−ν')` | P | ley de bajadas | `M1_bulk` §0, `integracion` §2 |
| **M1** | telescopio destino-agregado; sin abierto propio (`K = 1.5`, margen 1.51×) | P | entrada blanda + (M1-desc) | `M1_bulk`, `integracion` §2 |
| **M1-P** | pares candidatos; meseta `(+1,−1)` = mitad de `𝒮₂` | P+M | — | `M1_bulk` §2 |
| **Entrada blanda: bola + EB-1** | `Φ ≤ Ky` por coordenada; `q₀ ≥ 1/(3√y)` (moda hipergeométrica) | P | — | `molienda_C2` §2.1–2.3 |
| **Entrada blanda: covarianza** | `Σ = σ²I + ρJ + Ξ`, `ρJ` anulado por `min_r`, `‖Ξ‖` por el perfil | P (V3) | C1-E-c | `molienda_C2` §2.2 |
| **Re-scoping de EB** | M1 sólo pide `EB ≥ m^{−θy}`, `θ ≥ ¼` | P | presupuesto de M1 §0 | `molienda_C2` §2.5 |
| **(EB-Ψ)** | Ψ restringido a clases de patrones admisibles | **X** | perfil; barrera `α=1 ⟹ T1` | `molienda_C2` §2.6 |
| **Transferencia discreto→gaussiano** | BE multivariada no alcanza (`poly(y)` vs `y^{−Θ(y)}`) | **✗** | — | `molienda_C2` §2.5 |
| **M2-min → cocientes (Q)** | identidad host/sub-host, exacta | P | — | `M2min_ensamblaje` §1 |
| **(Q) medido** | `= 1` exhaustivo, CQ1/CQ2 10/10 | M | — | `Q_cociente_medido` |
| **R1 (switching)** | `(Q)-gaussiano ⟸ (TD)`, factorización sin residuo | P | (TD) | `R1_switching_TD` |
| **TD-X** | `1_{D'} = (1−χ_{ac})/2` ⟹ sesgos cruzados son (H_w) puros | P (0/200) | — | `TD_formal` §1 |
| **En-K** | `Σ_{|J|=w}S_J² = Σ_{v,v'}K_w(D)` (Krawtchouk) | P (exacta) | — | `molienda_RAM` §1 |
| **En-K′** | versión **anclada** (pesos `χ_R`), la que TD-X realmente exige | P (0/300) | En-K | `molienda_TD` §1.3 |
| **En-K-c** | `q`-Krawtchouk de 4 valores; piso `m` density-free | P (0/13, 0/18) | — | `centrado` §2.1 |
| **C1-E-c** | `(B̂_σ²/m−1)/(m−1) ≤ μ₂^c ≤ (B̂_σ−1)/(m−1)`; Chebyshev | P (0/8) | `tr(ΣΣᵀ) = m²` | `centrado` §2.2 |
| **Sandwich `B̂`** | `κ₀B̂_σ ≤ B̂_spec ≤ B̂_σ/4`; `B̂_σ ∈ [3.87,4.37]` | P (0/21) | — | `centrado` §3 |
| **S1** | `Σdev² ≤ m·B̂_σ·D` ⟹ outliers `≤ m·B̂_σ/t²`, todo par | P (0/2400) | `B̂_σ` | `M1_bulk` §5 + `centrado` §3 |
| **W1** | átomo de paridad `≤ e√y·e^{y²/(m−y)}·max(|1−2q|,√(2y/m))^y` | P (0/560) | Krawtchouk + Cauchy | `R2_w1_slice` |
| **W1-q** | `κ(q) = log₂1/|1−2q|`; `ρ = q²+(1−q)²` | P (0/20) | W1 | `centrado` §2.3, `R2_capas_q` |
| **Ψ** | `Ψ = Σ C(y,w)β_w` converge bajo (H_w) | PC | H-cola | `R2_Rcount_capa2` |
| **H-cola / layer-cake** | dos capas; `C_r = (2r)^{2r}`; perfil graduado en `β̂_J` | PC → P bajo el perfil | perfil `F(t)`, W1 | `Hcola_layercake` §3, §3bis |
| **Perfil / `C_cake(t)`** | `C_cake = c(1−(ℓ/y)log₂(1/t)) + 4γ`, **density-free** | C | centrado (variable `β₂^c`) | `centrado` §2.4 |
| **Lema 11 (GNNW), local** | candidato `(X,Y)` con `d ≥ p` y `|X||Y|` grande ⟹ `(k,ℓ,t)`-good | citado + verificado | GNNW arXiv 2407.19026 | `calco_GNNW` §1, `GNNW_lema11_blindaje` |
| **Sesgo ⟹ candidato denso** | `dens(v→Z) = q + t(1−q)` (exacta) | P (1e−16) | casi-regularidad | `centrado` §2.5 |
| **`K(p)`** | exponente de hom con densidad garantizada; post-fix `K(½) = 0.5048` | C (código) | región `ℛ*`, `L₀` | `K_p_gnnw.py`, `perfil_capas` §5 |
| **Pivote de prefijo (j ≥ 4)** | recursión a `j = 2`; DIC-C de repuesto | P | — | `perfil_capas` §1 |
| **Conjunta `(w,t)`** | `δ* = 0.0249 (γ=.01) / 0.0302 (γ=.005)`, binding `t = 0.624` | C (D1–D4) | `K(p)`, `C_cake`, pesos de Ψ | `centrado` §6, `integracion` §3.2 |
| **`q = ½` peor caso** | `δ*(q)` no decreciente | M (D2) | boost monótono | `centrado` §6.2 |
| **Rango útil `q ∈ [½, 0.544]`** | arriba de `p_δ` el Lema 11 cierra directo | C (D4) | COMP + `K(p)` | `centrado` §5.2 |
| **Lema Π** | `|Π(F)| ≤ 2` con par deficiente fijo | P | — | `TD_reparacion` §0 |
| **TD-P** | espectro plano ⟹ Parseval-por-core gana sólo `√2` | P | — | `TD_reparacion` §1 |
| **I1 / I2 / I3** | `Dev_j = Σξ(n−n̄)`; `Σ_JĈ_J²` en forma cerrada; `𝒞_w` por Krawtchouk | P (exactas) | — | `TD_reparacion` §2 |
| **TD-F** | el signo factoriza por vértice: `Ĉ_J = ±2^{−(k+2)}Σ_F η_F Π χ_{J'}(u)` | P (0/4348) | Lema Π | `TD_reparacion` §3 |
| **(TD-NA) punto a punto** | tasa de cancelación `≥ κ` para todo `J₀` | **✗** | — | `TD_reparacion` §6 (tasa máx = 1.000) |
| **(TD-NA) agregada** | idem ponderada por `ℬ_w` + layer-cake | **X** | Hcola §3bis | `TD_reparacion` §8 |
| **Transferencia libre → cores** | «sin cancelación ⟹ sesgo grande» sobre cores compatibles | **X ★** | — | `TD_reparacion` §8 |
| **(TD)** | `|T_π∩D'| = x|T_π|(1±ε)` con `yε = o(1)` | **X** en `c = ½+δ`; PC bajo (TD-NA), `κ ≥ 0.10` | TD-X, En-K′, C1-E-c, (TD-NA) | `TD_formal` §2 (v2), `TD_reparacion` §4 |
| **Bordes de (TD) (a)–(d)** | universo, exclusiones, estratificación, `|Π|` | P/C (los 4 cierran) | — | `molienda_TD` §2 |
| **C2-B** | el switching es una **biyección exacta** | P (0/2341) | — | `molienda_C2` §1.1 |
| **C2 (por par)** | `|𝒲(a,b)|/|𝒲(a',b)| = 1 ± 5yε` | PC | (TD) para `{a,a'}` | `molienda_C2` §1.2 |
| **C2-glob** | `1 ± 585·m^{−½}log₂m` sobre todo `𝒫` | PC | C2 + existencia de `a₀` | `molienda_C2` §1.4 |
| **Existencia de `a₀`** | intermediario no-vecino común | C | ⚠ bajo `q ≥ ½` pide `ε₀ > 0.088`, `q ≤ 0.544` | `molienda_C2` §1.4 |
| **RES** | masa `Θ(1)` a escala `Θ(1)` ⟹ sub-host `|W| ≥ m/K` con perfil limpio ∨ A1 | P (B1 6/6) | Frieze–Kannan, `B̂_σ ≤ m^{1−ρ}` | `residuo_bloques` §2 |
| **S2 (meseta)** | `= (Q)` con multiplicidad `y−2` | reducción | (Q) | `molienda_RAM` §3 |
| **S3 (arcos menores)** | DFT de soporte finito ⟹ suma finita con dueños | disuelta | W1-q/Ψ-q | `molienda_RAM` §3 |
| **Telescopio (constantes)** | `K = 1.5` cierra en toda la ventana, margen 1.51× | P | `ν'` | `integracion` §2 |
| **Banda rala / rendija** | Turán + 𝓗-conteo (MW1991) + CLT-ralo | P/citado | ⚠ **vacía bajo WLOG `q ≥ ½`** (I3) | `banda_rala`, `rendija_poisson` |
| **Vara paramétrica** | `f ≥ max(1/log₂B, ½+δ*)log₂n`; break-even `B ≈ 3.70–3.75` | C | GNNW | `teorema_RAM` §0.16 |

**Camino crítico, en una línea:** perfil (dicotomía) → H-cola/Ψ → **(TD)** → (Q) →
M2-min → M1 → (RAM). Los dos únicos nodos con contenido matemático abierto son
**(TD-NA) agregada + transferencia** y **(EB-Ψ)**; todo lo demás es P, PC bajo el
perfil, o bookkeeping.

---

# 6. ⚠⚠ LAS INCONSISTENCIAS REALES

## I1 — El estado global de (RAM) está declarado de tres maneras incompatibles

Tres documentos del **mismo día**, en orden cronológico de archivo:

```
19:58  residuo_bloques §4:  «(RAM) queda INCONDICIONAL sin ningún asterisco de idea.
                             Lo que resta es bookkeeping declarado.»
21:05  molienda_C2 §2.7:    «(EB-Ψ) PENDIENTE … es el único ítem de la lista final que
                             sigue teniendo contenido matemático y no bookkeeping.»
21:56  TD_reparacion §7:    «(TD) en la ventana c = ½+δ NO CIERRA en esta pasada …
                             transferencia familia libre → cores: ★ EL ESLABÓN QUE FALTA»
```

Y `teorema_RAM` §0 (el enunciado maestro) sigue diciendo «v2 INCONDICIONAL» con la
cadena de §2 marcando **8d como PROBADO condicional**, apoyada en `TD_formal` §2 —
la cuenta que `molienda_TD` §3 refutó.

**Lo correcto, hoy**: (RAM) es **condicional a dos enunciados abiertos** — (TD-NA)
agregada (con la transferencia) y (EB-Ψ) — más el bookkeeping. La dicotomía del perfil,
que es lo que reemplazó a (H̄-final), **sí** está cerrada; lo que no está cerrado es la
rama de conteo aguas abajo del perfil. *Aplicado*: §0.18 nuevo en `teorema_RAM`, fila 8d
y fila 9 de §2 corregidas, aviso en `residuo_bloques` §4, cabezal de `TD_formal`.

## I2 — El flip de la WLOG de C2 propuesto por `centrado` §5.1 no funciona

`centrado_y_conjunta` §5.1 dice: *«La WLOG de C2 se da vuelta cambiando "vecino" por
"no vecino"»*, y ofrece `cod(b,b')/m ≥ ¼ − (1−2ε₀)/4 = ε₀/2 > 0` como reemplazo.

**No sirve**: `𝒫 = {(a,b) : a ≁ b}` **por definición** del patrón ventana-1 deficiente
(el caso `a ∼ b` es la meseta S2, otra familia), así que el intermediario `a₀` de la
cadena de tres pasos tiene que ser **no-vecino común** de `b` y `b'`. La cuenta correcta:

```
#{a₀ ≁ b, a₀ ≁ b'}/m  =  (¾ − q) + β̃₂/4  ≥  (½ − q) + ε₀/2      (p_b = p_{b'} = q)
```

que bajo la WLOG **vieja** (`q ≤ ½`) era `≥ ε₀/2` gratis y bajo la **nueva** (`q ≥ ½`)
es positivo sólo si `q < ½ + ε₀/2`. **El flip consume rango de densidad.** Se salva por
el corte superior `q ≤ p_δ = 0.544` (Lema 11 cierra arriba), y entonces pide
**`ε₀ > 0.088`** — que el proyecto cumple (`ε₀ = 0.1` medido, `ε_twin = 0.388` desde la
zona libre del cake), pero **es una restricción nueva del sistema de constantes** que
antes no existía y que hay que declarar. *Aplicado en `molienda_C2` §1.4 y en la tabla.*

## I3 — WLOG `q ≥ ½` vacía las tres ramas ralas de la cuatricotomía

La cuatricotomía (`banda_rala` §4, `rendija_poisson` §4, `teorema_RAM` §2 fila 2) existe
**porque** la normalización eligió `WLOG d ≤ m/2`. Con el flip a `q ≥ ½` los tres
regímenes ralos (`d ≤ m/y` Turán, rendija Poisson `m/y < d < m ln y/(2y)`, CLT-ralo
`d < η₁m`) **tienen todos `d < m/2` y por lo tanto no ocurren**: un host ralo se
complementa y aterriza en denso.

Nadie lo escribió, y el corolario es grande: **se caen del programa la costura de la
banda rala, la rendija Poisson, el 𝓗-conteo de McKay–Wormald como dependencia, y el
ítem «(Q)-ralo» de `integracion_constantes` §5** — el «Pendiente» que esa nota declara
como el único que le quedaba a la banda. Combinado con `q ≤ 0.544`, el host queda en
una banda de ancho 4.4 %.

**No aplicado — requiere decisión**, por dos razones: (i) borrar tres ramas del teorema
maestro no es bookkeeping; (ii) hay que verificar que la elección del lado del
complemento se puede hacer **después** de AKS y **por sub-host** (RES entrega `H[W]`),
lo cual es cierto por monotonía de `F` bajo inducidos pero está sin escribir.
*Anotado en `consolidacion_RAM` §1 y en `teorema_RAM` §0.18.*

## I4 — `tecnicas_exportables` exporta la versión de C1-E que fue medida FALSA

`tecnicas_exportables_2026-08-09.md` enuncia C1-E como
`16B̂²/m² − 1/m ≤ μ₂ ≤ 4B̂_spec/m` **con `B̂_spec = ‖A−p𝟙ᵀ‖²/m`** — es decir, el
enunciado de C1-E con el parámetro de S1. Esa combinación es exactamente la que
`integracion_constantes` §4.1 midió (criterio Q4) y encontró **falsa**: a `q = 0.20`,
`μ₂ = 0.1456` contra la cota `4B̂_p/m = 0.0124`. Como la nota se llama «técnicas
exportables» (candidata a salir del repo), la corrección es prioritaria.
*Aplicado: reemplazado por la versión centrada, con el registro del error.*

---

# 7. Registro de ediciones

**Aplicadas** (13 archivos):

```
documentos/C1_energia_TD_2026-08-09.md      C1-E → C1-E-c (const. 1, B̂_σ); B̂_½ renombrado;
                                            t_boost 0.134→0.087; alcance de §1/§4 acotado
documentos/TD_formal_2026-08-09.md          §2 REESCRITA en base φ; §3 reescrita; cabezal
                                            con el aviso de estado
documentos/molienda_C2_entrada_blanda_…md   B̂_σ (12 sitios); x_ac centrado; WLOG q ≥ ½;
                                            §1.4 con la cuenta correcta de a₀ y ε₀ > 0.088;
                                            dos filas de la tabla degradadas a «hereda (TD)»
documentos/molienda_TD_constantes_…md       A_w, cota final, S1 y §4.3 en B̂_σ
documentos/TD_reparacion_2026-08-09.md       tabla de márgenes con t_boost = 0.087 (10.3× )
documentos/residuo_bloques_2026-08-09.md    B̂_σ; aviso de veredicto desactualizado; nota de
                                            re-medición de la tabla de B_spec
documentos/M1_bulk_2026-08-09.md            S1 en forma centrada (Σdev² ≤ m·B̂_σ·D, afilada)
documentos/molienda_RAM_2026-08-09.md       §2: unificación corregida (era prematura)
documentos/teorema_RAM_2026-08-09.md        §0.15/§0.17 números; §0.18 NUEVO; §2 filas 8d y 9
documentos/consolidacion_RAM_2026-08-08.md  §1: WLOG dada vuelta + aviso de I3
documentos/integracion_constantes_…md       §4.1/§4.2 marcadas RESUELTAS; §4.3 confirmada;
                                            §4.4 recalculada; §4.5 re-expresada; tabla final
documentos/Hcola_layercake_2026-08-09.md    §3bis(a): β̃_J → β̂_J (sesgo centrado)
documentos/tecnicas_exportables_…md         C1-E falsa → versión centrada
codigo/K_p_gnnw.py                          docstring con los valores post-fix
```

**No aplicadas — requieren decisión:**

```
D1  Borrar/colapsar la cuatricotomía de host bajo WLOG q ≥ ½  (I3)  — banda_rala,
    rendija_poisson, teorema_RAM §2 fila 2, integracion §5 y filas 29–30
D2  Renombrar el B_spec de T2 (λ_max codeg / 2s̄√m) a B_T2      — T2_B_codeg,
    Hw_cuantificada, Hcola_momentos, M2min_ensamblaje
D3  Re-medir la tabla de B_spec de residuo_bloques §3 en escala B̂_σ
D4  Declarar ε₀ > 0.088 en la tabla de constantes de integracion §1 (nueva fila)
D5  Actualizar CLAUDE.md / MAPA.md / README (0.134, B̂_spec ≈ 1, «incondicional»)
D6  Escribir la línea de concentración del rango q ∈ [½, p_δ] (centrado §5.2)
```
