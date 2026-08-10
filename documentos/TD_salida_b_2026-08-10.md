# Salida (b) de (TD): la no-cancelación queda REFUTADA con certificado — y no hace falta

**2026-08-10.** `TD_identificacion_Psi_2026-08-10.md` §3 dejó el hueco *"pasar del promedio
a cada clase"* y ofreció dos salidas. Esta nota ejecuta la **(b)** (no-cancelación entre
clases). Resultado en dos líneas, en orden de importancia:

> **(b) tal como fue planteada está MUERTA, con certificado exacto**: sobre un
> minimizador certificado (`m = 36`, `F = 12`) hay una instancia con **cancelación total**
> —numerador `0`, denominador `16`— así que ninguna desigualdad de la forma
> `Σ|β_𝒟| ≤ C·|Σβ_𝒟|` puede ser teorema.
>
> **Y no hace falta**: el hueco que la motivaba **se disuelve por otro lado**. Hay a lo
> sumo **cinco** clases (no `O(y²)`), el condicionamiento por `e(F)` —la estadística
> cuadrática, "la difícil"— es **redundante**, y cada clase es un **level-set de una
> estadística lineal**, que la maquinaria de Krawtchouk/W1 absorbe **exacta**. Lo que le
> queda a (TD) **no es un problema de clases**: es **P1** (familia libre → familia
> compatible), ítem pre-existente de `verificar_TD_cierre`.

Etiquetas: **Probado (identidades, 0 fallas) / Probado con constante (familia libre) /
Refutado con certificado / Pendiente heredado (P1)**.
Código: `codigo/verificar_TD_salidab.py` (dos fases, criterios prefijados en el docstring);
datos: `resultados_funsearch/verificar_TD_salidab.json` y `..._fase2.json` (3 s + 18 s).

---

## 1. Lema B0 — sólo hay **cinco** clases, y el número es **absoluto**

Del **Corolario TD-F′** (`TD_reparacion` §3, verificado C-TD5, 0/4348):

```
Ĉ_J = ± 2^{−(k+2)} · Σ_{F∈𝔉_j, F⊇J₀} η_F·σ_F ,
η_F = Σ_{π∈Π(F)} (−1)^{w·π_a + ⟨τ,π⟩} ∈ {0,±1,±2} ,   σ_F = Π_{u∈F∖J₀} χ_{J'}(u) .
```

> **Lema B0 (Probado).** Sea `Π_ab(F) := {(π_a,π_b) : π ∈ Π(F)}`. Entonces
> **`η_F` es función de `Π_ab(F)` (y de `w,τ`), y de nada más de `F`**; y por el Lema Π
> ```
> β_F − α_F =  0  ⟹  Π_ab(F) ⊆ {(0,0),(1,1)}
> β_F − α_F = +1  ⟹  Π_ab(F) = {(1,0)}
> β_F − α_F = −1  ⟹  Π_ab(F) = {(0,1)}
> |β_F − α_F| ≥ 2 ⟹  Π_ab(F) = ∅   (core incompatible)
> ```
> Luego `Π_ab(F)` toma **a lo sumo 5 valores no vacíos** y hay **≤ 5 clases-η**.
>
> *Prueba.* `⟨τ,π⟩ = τ_a π_a + τ_b π_b`, así que el sumando depende de `π` sólo por
> `(π_a,π_b)`. El Lema Π pide `α+π_a = β+π_b = q` ⟹ `π_a−π_b = β−α` con
> `π_a,π_b ∈ {0,1}`. Y dos perfiles distintos de `Π(F)` no pueden compartir `(π_a,π_b)`:
> `q = α+π_a` determina `π_u` para todo `u ∈ F` (forzado por el Lema Π). ∎

Con `s := (−1)^{w+τ_a+τ_b}` los cinco valores son
`η = 1`, `s`, `1+s ∈ {0,2}`, `(−1)^{w+τ_a}`, `(−1)^{τ_b}` — de acuerdo con
`η_F ∈ {0,±1,±2}`.

> **Corolario B0′ (lo que la cadena consume, sin polylog).**
> ```
> R := |Ĉ_J| / Ĉ_J^{tri}  =  |Σ_cl η_cl S_cl| / Σ_cl |η_cl|·|cl|  ≤  max_cl |β^cl| ,
> β^cl := S_cl/|cl| ,   S_cl := Σ_{F∈cl} σ_F ,
> ```
> **media ponderada sobre ≤ 5 términos** (pesos `|η_cl|·|cl|`). El factor `#clases`
> del Lema TD-C (`O(y²)`, polylog) **desaparece**: no hay factor.

**Esto reemplaza al Lema TD-C**: `O(y²)` → `≤ 5`, y el número deja de depender de `y`.
La brecha con lo medido (`9–10` clases de **firma** en `verificar_TD_signos`) es real y
explicada: la clase de firma es **más fina** que la clase-η, y la cadena sólo ve la
clase-η.

## 2. Lema B1 — el condicionamiento por `e(F)` es **redundante**

> **Lema B1 (Probado, exacto).** Para todo core compatible `F` (`|F| = k`) y todo perfil
> `(π,p_a,p_b,q) ∈ Π(F)`:
> ```
> (i)   2·e(F)  =  (k−1)(q+1) − 2q + 2(p_a+p_b)
> (ii)  firma(F) = multiset con  (q+1−p_a−p_b)  copias de q  y  k−(q+1−p_a−p_b)  de q+1
> ```
> *Prueba.* `π_u = q+1−(deg_F(u)+1[u∼a]+1[u∼b])` ⟹
> `Σ_{u∈F} π_u = k(q+1) − 2e(F) − α − β`. El Lema Π da además
> `Σ_{u∈F}π_u + p_a + p_b = q+1` y `α = q−p_a`, `β = q−p_b`. Sustituyendo sale (i); y
> `#{u : π_u = 1} = Σπ_u = q+1−p_a−p_b` da (ii). ∎

**Consecuencias, en orden de peso:**

1. **`e(F)` no es un condicionamiento independiente.** Dentro de la familia compatible,
   `e(F)` es función afín de `(q,p_a,p_b)`. El "condicionamiento cuadrático difícil" de la
   ruta 3 del encargo (*"e(F) es el difícil"*) **no existe**: no hay nada que condicionar.
2. **La firma tampoco.** Por (ii), la firma es función de `(q,p_a,p_b)`; y `q = α+p_a` con
   `α = |N(a)∩F|` **lineal**. Así que condicionar por firma ≡ condicionar por
   **una estadística lineal** más la etiqueta `Π_ab`.
3. **Lema TD-DFT se abarata de `ℤ_Q⁴` a `O(1)`.** `TD_DFT_2026-08-10` §2 pagaba `Q⁴ = O(y⁴)`
   caracteres mod-`Q` para borrar el condicionamiento. Por B1 las cuatro estadísticas
   colapsan a `(α, Π_ab)`, y por **B0** ni siquiera hace falta `α`: `η` no depende de `q`.
   El precio polylog de TD-DFT baja a **1**.

## 3. Teorema B — la salida (b) **sí cierra** sobre la familia LIBRE, sin cancelación

Sea `Ω = U₀∖J₀` partido en los 8 átomos de Venn `A_i` de `(D', N(a), N(b))`,
`M_i = |A_i|`, `N_i = #{u∈A_i : χ_{J'}(u) = −1}`, `ϱ_i = |1−2N_i/M_i|`, `g = k−w`.

> **Teorema B (Probado, con constante).** Para cada `d ∈ {−1,0,+1}`, la clase
> `𝒟_d^{lib} := {R ⊆ Ω : |R| = g, |R∩D'| fijo por el estrato, (|R∩N(b)|−|R∩N(a)|) = d}`
> es **unión de celdas de conteo de Venn**, y por el **Lema TD-PROD** (C1-P, verificado 0
> fallas) la suma de caracteres sobre cada celda `g⃗` es `Π_i K_{g_i}(N_i;M_i)`. Luego,
> **uniformemente en la clase y sin ninguna hipótesis de no-cancelación**,
> ```
> |β^{𝒟_d,lib}|  ≤  max_{g⃗ adm}  Π_i  |K_{g_i}(N_i;M_i)| / C(M_i,g_i)
>                ≤  C_b · ϱ*^g ,      ϱ* := max_i max(ϱ_i, √(2g_i/M_i)) ,
> C_b := Π_{i: g_i≥1} e√g_i · e^{g_i²/(M_i−g_i)}  ≤  e⁸ (g/8)⁴ e^{g²/(M_min−g)} .
> ```
> *Prueba.* La clase se define por `(|R∩D'|, |R∩N(a)|, |R∩N(b)|)` (para `δ` alcanza la
> diferencia), y esas tres son sumas de contadores de átomos ⟹ unión de celdas.
> Desigualdad triangular sobre celdas, normalizando cada celda por `Π_i C(M_i,g_i)`:
> el máximo sale afuera y el resto suma `|𝒟_d|`. La cota por celda es **W1 sobre
> Krawtchouk** (C2-K, verificada 0 violaciones). ∎

**La constante.** `C_b^{1/g} = 1 + O(log log m / log m) → 1`, que es todo lo que la cadena
tolera (`polylog^{1/(k−w)} → 1`), pero **converge lento** y hay que decirlo:

| `g = k−w` | 9 (`m≈2²⁰`) | 20 | 49 (`m≈2¹⁰⁰`) | 100 | 517 |
|---|---|---|---|---|---|
| `C_b^{1/g}` (cota cruda) | 2.56 | 1.79 | 1.37 | 1.20 | 1.05 |

⚠ El `e√g_i` por átomo es la **cota de W1 en el régimen chico**. En el régimen que la vara
realmente toca (`ϱ_i ≥ √(2g_i/M_i)`, sesgo dominante) vale la forma afilada de Krawtchouk
que `TD_reparacion` §3 ya usa —`|K_g|/C(M,g) = ϱ^g(1+O(g²/M))`— y entonces
`C_b = 1+O(g²/M_min) = 1+o(1)` **sin el `e√g`**. En el otro régimen la cota ya es
superpolinomialmente chica y la constante no muerde. Alternativa registrada: absorber `δ`
con 3 caracteres mod-3 en vez de partir en 8 átomos baja `C_b` a `e²√g·…`, al precio de
entrar en la capa `q = 3` (Ψ-q) — **no se toma**, porque el objetivo era evitarla.

> **Corolario B′ (sin hipótesis nueva).** `ϱ_i` es **(H_w) puro**, igual que en el Lema
> TD-X: `1_{D'} = (1−χ_{ac})/2`, `1_{N(a)} = (1−χ_{{a}})/2`, `1_{N(b)} = (1−χ_{{b}})/2`,
> luego `1_{A_i}` es combinación de 8 caracteres `χ_K` con `K` en el grupo generado por
> `{a,c},{a},{b}`, y
> ```
> ϱ_i  ≤  (|U₀|/M_i) · max_K |S_{J'ΔK}| / |U₀| ,     |J'ΔK| ≤ w+3 ,
> ```
> o sea **sesgos (H_w) de orden ≤ w+3 amplificados por `|U₀|/M_i = O(1)`** bajo
> **(A-Venn)**: los 8 átomos de Venn tienen tamaño `≥ ς·m`. Ninguna hipótesis nueva:
> es el mismo insumo que Ψ.

**Lectura.** Sobre la familia libre, la salida (b) **cierra**: hay cota **por clase**,
uniforme, con constante explícita, y **no se usó ninguna cancelación**. La pregunta
"¿se cancelan los `β_𝒟` entre clases?" era la pregunta equivocada — igual que
(R-count) en su momento.

## 4. La refutación: la no-cancelación **no puede** ser teorema — certificado exacto

Instancia (reproducible, `verificar_TD_salidab.py fase2`): **minimizador certificado
`m = 36`, `F = 12`** (de `transicion_heterogeneidad.json`), plantilla `(a,b,c) = (18,34,11)`,
`J₀ = {23}`, `τ = 0`, `w = 1`, `k = 5`, estrato mayoritario:

```
Π_ab            η    |cl|    S_cl
{(0,0)}        +1      38      +8
{(1,1)}        −1      15      +3
{(0,1)}        +1      85      −5
{(1,0)}        −1       8       0
------------------------------------------------
numerador  Σ η_cl S_cl = 8 − 3 − 5 + 0 =  0        (EXACTO)
denominador Σ |η_cl||S_cl| = 8 + 3 + 5 + 0 = 16
cancel = 0.0000
```

> **Conclusión.** No existe `C` con `Σ_cl |η_cl||S_cl| ≤ C·|Σ_cl η_cl S_cl|`: el lado
> derecho se anula con el izquierdo positivo. **La salida (b) en su forma literal
> ("no-cancelación") está refutada**, y lo está sobre un host *duro* (minimizador
> certificado), no sobre un artefacto.

No es un caso aislado: **24 instancias** con `cancel ≤ 0.10` y `≥ 200` cores en la fase 2,
en `G(36,½)`, `G(40,½)`, `spread(36)`, el minimizador y hasta el control `twin`. Y sobre
las clases de **firma** (más finas) la cola era peor: `p10 = 0.038–0.236`
(`verificar_TD_signos`, ya corrido) — o sea que **la medición que motivó la salida (b) leía
la mediana, y la cadena consume el peor caso**. Corregido acá.

⚠ **Y engrosar de firma a clase-η NO arregla la cancelación** — se dice sin maquillaje: la
mediana apenas se mueve (`0.39–0.49` sobre clases-η contra `0.42–0.45` sobre firmas) y la
**cola no mejora** (mínimos `0.000–0.037` sobre clases-η). El único host donde la
cancelación desaparece es el control `cross(36)` (`1.000`). O sea: el problema no era la
finura de la partición; la no-cancelación **simplemente es falsa**, y por eso el Teorema B
la evita en vez de intentarla.

## 5. Las tres rutas del encargo, resueltas

| ruta | veredicto |
|---|---|
| **1. Peso de la clase modal ≥ 1/polylog** | **PROBADA y trivial tras B0**: con ≤ 5 clases el peso modal es `≥ 1/5`, constante absoluta y sin CLT ninguno (medido: 0.50–0.62 en hosts duros, 0.86–1.00 en los controles, contra 0.29–0.44 sobre clases de firma). **Pero no cierra sola**: `w_max ≥ 1/5` sólo da `\|β^{max}\| ≤ (\|β^{glob}\|+1−w_max)/w_max`, inútil sin no-cancelación — que §4 refuta. |
| **2. No-cancelación vía un carácter que separa clases** | Es **exactamente** la salida (a): un peso `ε_𝒟 = ±1` función de la firma se expande por DFT en caracteres mod-`Q` ⟹ Ψ-q. Se dice, como pedía el encargo. **Y B0+B1 la vacían**: con ≤ 5 clases y `η` función de `Π_ab`, el DFT de `TD_DFT` baja de `ℤ_Q⁴` a nada. |
| **3. CLT local condicionado (`α,β` hipergeométricas; `e(F)` el difícil)** | **El condicionamiento difícil no existe** (Lema B1: `e(F)` redundante). Queda `δ = β−α ∈ {−1,0,1}`, **lineal**, y las estadísticas lineales son gratis: son contadores de átomos de Venn ⟹ Lema TD-PROD exacto (Teorema B). Cuantificado: 4 condicionamientos → 1 lineal → 0. |

## 6. Verificación — criterios prefijados, dos fases

**Fase 1** (`k = 4`, `m = 22…28`, `w = 1..3`, 8 hosts + minimizador):

```
S1  B0 end-to-end (|c_J| = 2^{−(k+2)}|η| y R_bruto = R_clases)   fallas 0/952     CUMPLE
S1c #clases-η ≤ 5                                                max = 4          CUMPLE
S2  B1 ((i) e(F) y (ii) firma = f(q,p_a,p_b)), enteros           fallas 0/5320    CUMPLE
S3a B2: identidad producto-de-Krawtchouk por clase (enteros)     fallas 0/1222    CUMPLE
S3b B2: cota W1 por clase (familia libre)                        viol   0/1222    CUMPLE
S3c mediana tasa libre por clase ≤ 0.94739                       0/7 duros        ✗ FALLA
S4  mediana max-por-clase (compatible) ≤ 0.94739                 0/7 duros        ✗ FALLA
S5  certificado cancel ≤ 0.05                                    n = 0            sin cert.
```

⚠ **S3c/S4 fallaron por escala, y estaba dicho antes de medir.** Con `k = 4` y `w` hasta 3,
`k−w = 1` y las clases tienen 5–20 cores: el **piso de fluctuación** medido fue
**0.89–1.00** contra un valor de 1.0000 — el instrumento **no tenía rango dinámico**, y el
control `twin` tampoco se despegaba. Es exactamente la nota de calibración del docstring
(novena vez en el proyecto). **No se toca el criterio**: se declara la fase 1 no
informativa para S3c/S4 y se corre el **mismo objeto** donde el piso baja.

**Fase 2** (criterios fijados tras ver el piso de la fase 1 y **antes** de mirar ninguna
grilla nueva; `w = 1`, `k = 5`, `m = 32/36/40`, clases con `≥ 40` cores):

```
host              pl   n   cores_med   max-por-clase   (piso)   max      cancel med / min   certs
G(32,½)            3   84      92        0.7755        0.6231   0.9343     0.391 / 0.022      0
G(36,½)            3   96     246        0.7798        0.6197   0.9612     0.487 / 0.016      9
G(40,½)            3   96     541        0.8230        0.5829   0.9489     0.438 / 0.037      8
spread(36)         3   60     175        0.8409        0.6164   0.9281     0.415 / 0.010      3
minimiz(36) F=12   3   76     101        0.7598        0.6033   0.9141     0.459 / 0.000      2
─────────────────────────────── CONTROL ───────────────────────────────
cross(36)          3   52     110        0.7687        0.5557   1.0000     1.000 / 0.298      0
twin(32)           3   96     248        0.9787        0.5596   1.0000     0.872 / 0.032      2

S4'  mediana max-por-clase ≤ 0.94739     5/5 duros; rango dinámico ✓; twin 0.9787 ≥ 0.97   CUMPLE
S5'  certificados cancel_η ≤ 0.10        n = 24  ⟹ no-cancelación PUNTUAL REFUTADA
```

**Lectura de la fase 2**, en orden:

1. **S4′ CUMPLE 5/5 con rango dinámico**: el objeto que la cadena consume —el **máximo**
   sobre las ≤ 5 clases-η de la familia **compatible**— da tasa por vértice **0.76–0.84**
   contra la vara **0.947**, con piso **0.56–0.62** (o sea: hay señal, no es el piso).
2. **El control discrimina**: `twin` sube a **0.9787** y `cross` satura en `1.0000` en el
   máximo — el instrumento detecta alineación cuando la hay. Sin esto, el punto 1 no
   informaría.
3. ⚠ **El máximo puntual cruza la vara en 2 de 5 hosts** (`0.9612` en `G(36,½)`, `0.9489` en
   `G(40,½)` contra `0.94739`). No es sorpresa ni novedad: **(TD-NA) puntual ya estaba
   retirada** desde `TD_cierre` — la forma que la cadena usa es **agregada + layer-cake**.
   Se registra que la versión **por clase-η** hereda exactamente la misma arquitectura, ni
   mejor ni peor.
4. **S5′ refuta** la no-cancelación puntual con 24 certificados, uno de ellos exacto (§4).

## 7. Qué queda, exactamente

El enunciado pendiente de (TD) queda reescrito, **más chico y sin polylog**:

> **(TD-η″)** Para cada uno de los **≤ 5** valores de `Π_ab` (level-sets de `β_F−α_F` más
> un bit de supervivencia), sobre la familia **compatible**:
> `|β^{cl}|^{1/(k−w)} ≤ 0.94739` en la forma **agregada + layer-cake**.

Y la comparación con el Teorema B deja el residuo **exactamente localizado**:

```
familia LIBRE,  por clase   →  PROBADO con constante   (Teorema B; §3)
familia COMPATIBLE, por clase →  = P1 (transferencia libre → compatible)
```

**P1 es ítem pre-existente** (`verificar_TD_cierre` docstring, criterio C4-ETA; medido
`ρ_lib` vs `ρ_com` desde 2026-08-09). Lo nuevo es que **la clase no agrega nada a P1**: la
clase es un level-set de una estadística **lineal**, y las estadísticas lineales ya están
del lado libre por TD-PROD. Dicho al revés: **el hueco de `TD_identificacion_Psi` §3 estaba
mal identificado** — no era "de la media a la clase", era **P1**, que §3 no nombraba.

## 8. Estado

```
Lema B0: η_F = f(Π_ab(F)); #clases-η ≤ 5 (absoluto)      PROBADO      §1; verif. 0/952 (S1),
  ⟹ R ≤ max_cl |β^cl| SIN factor polylog                              max obs. = 4 (S1c).
  Reemplaza al Lema TD-C (O(y²) → 5)
Lema B1: e(F) y firma = f(q,p_a,p_b)                     PROBADO      §2; verif. 0/5320 (S2)
  ⟹ el condicionamiento CUADRÁTICO es redundante                      enteros, tolerancia 0
  ⟹ TD-DFT baja de ℤ_Q⁴ a O(1)
Teorema B: cota W1 por clase, familia LIBRE,             PROBADO      §3; verif. 0/1222 (S3a)
  uniforme, SIN no-cancelación, C_b^{1/g} → 1              con const.  y 0/1222 (S3b)
Corolario B′: ϱ_i = (H_w) puro de orden ≤ w+3            PROBADO      §3; bajo (A-Venn),
  (mismo insumo que Ψ; ninguna hipótesis nueva)                        sin hipótesis nueva
Salida (b) literal: "no hay cancelación entre clases"    REFUTADO     §4; certificado EXACTO
                                                          con cert.    (num 0 / den 16) sobre
                                                                       minimiz(36) F=12; 24
                                                                       instancias ≤ 0.10
Ruta 1 (peso de la clase modal ≥ 1/polylog)              PROBADA      §5; trivial tras B0
                                                          e INÚTIL     (≥1/5); no cierra sola
Ruta 2 (carácter que separa clases)                      = SALIDA (a) §5; y B0+B1 la vacían
Ruta 3 (CLT local con 4 condicionamientos)               DISUELTA     §5; e(F) redundante,
                                                                       quedan 0 condicionam.
max-por-clase (COMPATIBLE) medido, w=1, k=5              0.76–0.84    S4' CUMPLE 5/5, piso
  vara 0.947; control twin 0.9787, cross 1.0000                        0.56–0.62 (hay señal)
⚠ máximo puntual cruza la vara en 2/5 hosts              0.949–0.961  igual que (TD-NA):
                                                                       agregada + layer-cake
(TD-η″) sobre la familia COMPATIBLE                      PENDIENTE    = P1, ítem pre-existente
                                                                       (§7); la clase no
                                                                       agrega nada a P1
```

**La foto.** La salida (b) se cae por donde tenía que caerse —hay cancelación exacta, con
certificado sobre un host duro— pero se lleva puesto el hueco que la había motivado: con
**cinco** clases, el condicionamiento cuadrático **redundante** y la clase reducida a un
**level-set lineal**, la distancia entre `β_c` global y `β_c` por clase deja de ser un
objeto. (TD) vuelve a tener **un solo pendiente**, y es uno viejo con nombre: **P1**.
