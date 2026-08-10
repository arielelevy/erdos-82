# Blindaje del Lema 11 de GNNW: verificación contra el PDF (hallazgo B2 del adversarial)

**2026-08-09.** Auditoría de fuente externa pedida por `adversarial_RAM_2026-08-09.md` (B2).
Fuente usada: **PDF oficial de arXiv:2407.19026, versión v1 (única versión existente;
sello del margen: `arXiv:2407.19026v1 [math.CO] 26 Jul 2024`)**, descargado y leído
página por página (no HTML, no fetch resumido). Páginas relevantes: 2 (Teorema 1),
3 (candidato / `(k,ℓ,t)`-good / densidad), 7 (Lema 8), 8 (Observación 9, Lema 10,
**Lema 11**), 9–12 (prueba del Lema 11, Teorema 12), 13–14 (Teorema 13, Lema 14,
Teorema 1).

**Veredicto adelantado: el uso local asimétrico es LEGÍTIMO tal cual.** El enunciado del
Lema 11 no tiene ninguna condición sobre `|X|`, sobre `|Y|`, sobre el split, ni sobre
`k` o `t`: la única condición de tamaño es sobre el **producto** `|X||Y|`, y la única
condición de rango es `ℓ ≥ L₀`. Las cotas sobre `|X|` que aparecen *dentro* de la prueba
se derivan solas y, además, **nuestro candidato las cumple directamente con margen
polinomial**. Se encontraron **tres ítems de bookkeeping** (uno de ellos un número
desactualizado en `calco_GNNW` que corrige la ventana **a favor**), ninguno estructural.

---

## 1. Verbatim verificado

### 1.1 Definiciones (p. 3, §2)

> *"Let `X, Y` be two non-empty disjoint subsets of vertices of a complete graph with
> edges colored red and blue. We say that `(X,Y)` is a **candidate**. We say that a
> candidate `(X,Y)` is `(k,ℓ,t)`-**good** if `X ∪ Y` contains a red `K_k` or `X` contains
> a blue `K_t` or `Y` contains a blue `K_ℓ`. The **density** of `(X,Y)` is
> `d(X,Y) = e_R(X,Y)/(|X||Y|)`."*

### 1.2 La región ℛ y ℛ\* (p. 8, antes de la Obs. 9)

> *"We use the following slightly technical setup to encode the bounds we can use. Let
> `ℛ` be the closure of the set of all pairs `(x,y) ∈ (0,1)²` such that there exists
> `N₀ = N₀(x,y)` such that `R(k,ℓ) ≤ x^{−k} y^{−ℓ}` for all `k+ℓ ≥ N₀`. Let `ℛ_*` be the
> interior of `ℛ`."*

> **Observation 9.** *"(1) `(x, 1−x) ∈ ℛ` for all `0 < x < 1`,
> (2) if `(x,y) ∈ ℛ`, `0 < x' ≤ x`, `0 < y' ≤ y` then `(x',y') ∈ ℛ`,
> (3) if `(x,y) ∈ ℛ`, `0 < x' < x`, `0 < y' < y` then `(x',y') ∈ ℛ_*`,
> (4) if `R(k,ℓ) ≤ x^{−k+o(k)} y^{−ℓ+o(ℓ)}` for all positive integers `k` and `ℓ` then
> `(x,y) ∈ ℛ`."*

### 1.3 EL LEMA 11 (p. 8) — verbatim exacto

> **Lemma 11.** *"For all `0 < μ₀, x₀, y₀, p < 1` such that `x₀ < p^{1/(1−μ₀)}(1 − μ₀)`
> and `(x₀, y₀) ∈ ℛ_*` there exists `L₀` such that for all positive integers `k, ℓ, t`
> with `ℓ ≥ L₀` the following holds. Let `(X,Y)` be a candidate such that `d(X,Y) ≥ p`
> and*
>
> `|X||Y| ≥ x₀^{−k} y₀^{−ℓ} μ₀^{−t}`   (10)
>
> *then `(X,Y)` is `(k,ℓ,t)`-good."*

**El verbatim que teníamos en `calco_GNNW_2026-08-09.md` §1 es exacto.** Palabra por
palabra, incluidos `ℛ_*` (interior) y la desigualdad **estricta** `x₀ < …`. No hay
condición omitida en el enunciado.

### 1.4 Teorema 1 (p. 2 y p. 14)

> **Theorem 1.** *"For all positive integers `ℓ ≤ k`*
> `R(k,ℓ) ≤ e^{G(ℓ/k)k+o(k)} · C(k+ℓ, ℓ)`,
> *where `G(λ) = (−0.25λ + 0.03λ² + 0.08λ³) e^{−λ}`."*

> *"In particular, Theorem 1 implies that*
> `R(k,k) ≤ e^{−0.14e^{−1}k+o(k)} C(2k,k) = (4e^{−0.14e^{−1}})^{k+o(k)} = (3.7992…)^{k+o(k)}`."

### 1.5 Lema 8 (p. 7) y `L₀` (p. 9, dentro de la prueba)

> **Lemma 8.** *"Let `0 < μ < 1`, let `b, k, m` be positive integers with `m ≥ 5μ^{−1}b²`.
> Let `(X,Y)` be a candidate such that `X ≥ 5m²`, and there exist at least `R(k,m)`
> vertices `v ∈ X` such that `|N_B(v) ∩ X| ≥ μ|X|`. Then `X` contains a red `K_k` or a
> blue book `(S,T)` with `|S| ≥ b` and `|T| ≥ (μ^b/2)|X|`."*

Dentro de la prueba del Lema 11 (p. 9):

> *"Let `b = ⌈(2r log(k+t) − r log ε + log 2)/log(1+ε)⌉`, `m = ⌈5μ^{−1}b²⌉`, and
> `w = R(k,m)` with the first two being the parameters we will use in Lemma 8. Note that
> `m ≤ C log²(k+t)`, where `C` is a constant depending only on `r` and `ε`. As
> `R(k,m) ≤ k^m ≤ exp(C log³(k+t))`, by (15) we can choose `L₀` large enough so that*
>
> `|X| ≥ 5m²`  and  `w ≤ (ε(p−ε)/(k+t)³)|X|`   (16)

y la clave del asunto, dos párrafos antes (p. 9):

> *"Next we use (13) to obtain a lower bound on `|X|` by first upper bounding `|Y|`. If
> `|Y| ≥ (x+ε)^{−k}(y+ε)^{−ℓ}` then `Y` contains a red `K_k` or a blue `K_ℓ` as
> `(x+ε, y+ε) ∈ ℛ_*` by Observation 9 (3) and so `(X,Y)` is `(k,ℓ,t)`-good. Thus we may
> assume*
> `|X| ≥ x^{−k}y^{−ℓ}μ^{−t}/((d(X,Y)+δ_{k+t}−p)^r|Y|) ≥ ((x+ε)/x)^k((y+ε)/y)^ℓ μ^{−t} ≥ (1+ε)^{k+ℓ+t}`. (15)

`ε` y `r` salen de la "extra room" (11), garantizada por el Lema 10
(`lim_{r→∞}(p^{1/r}−μ)^r(1−μ)^{1−r} = p^{1/(1−μ)}(1−μ)`), que es exactamente lo que
codifica la desigualdad estricta del enunciado.

---

## 2. ⇒ La pregunta central: ¿el uso ASIMÉTRICO viola algo?

**No — y el paper trata la asimetría extrema como el caso FÁCIL.** El párrafo de (15)
es literalmente una dicotomía sobre el tamaño de `Y`: si `|Y|` es grande
(`≥ (x+ε)^{−k}(y+ε)^{−ℓ}`), entonces **`Y` sola ya contiene un rojo `K_k` o un azul
`K_ℓ`** y el candidato es bueno sin más. Sólo en la rama complementaria la prueba
necesita `|X|` grande, y ahí `|X| ≥ (1+ε)^{k+ℓ+t}` sale **gratis** de (13). Es decir:
`|X| ≪ |Y|` no es una configuración que la prueba tolere a duras penas, es la que
resuelve por el lado barato.

**Además, nuestro candidato cumple (16) directamente**, sin apoyarse en esa dicotomía:

| requisito interno | valor en nuestra aplicación | veredicto |
|---|---|---|
| `k + t = Θ(log m_host)` | `k = ℓ = t = K ≈ 0.65·log₂ m_host` | — |
| `m_L8 = ⌈5μ^{−1}b²⌉ = O(log²(k+t))` | `O(log² log m_host)` | minúsculo |
| `|X| ≥ 5 m_L8²` | `|X| = m_host^{0.60–0.63}` vs `O(log⁴log m_host)` | ✓ con margen abismal |
| `w = R(k,m_L8) ≤ exp(C log³(k+t))` | `= exp(O(log³log m_host)) = m_host^{o(1)}` | — |
| `w ≤ ε(p−ε)|X|/(k+t)³` | `m_host^{o(1)} ≤ const·m_host^{0.60}/log³ m_host` | ✓ con margen polinomial |

(`|X| = m^{1−C_boost}` con `C_boost = 2(K−½−δ)/K`; en el punto binding `t = 0.63`
⟹ `p = 0.815`, `K = 0.6520`, y `C_boost = 0.405 / 0.390 / 0.374` para
`δ = 0.020 / 0.025 / 0.030` ⟹ `|X| = m^{0.595–0.626}`.)

## 3. Tabla de hipótesis: nuestra ✓/✗ contra cada una

| # | Hipótesis del Lema 11 (verbatim) | Nuestro uso | ✓/✗ |
|---|---|---|---|
| H1 | `X, Y` **no vacíos y disjuntos**, en un `K_n` 2-coloreado | `X = B` (compañeros del pivote `u₀`), `Y = Z = N(u₀)`; rojo = arista del host, azul = no-arista | **⚠ ver §4(B)** — `B ∩ Z` puede ser no vacío; se arregla en una línea |
| H2 | `d(X,Y) ≥ p` (densidad **roja agregada**) | `½ + t/2` **por fila** (más fuerte que agregada), módulo `O(ε₀)` de cuasi-regularidad | ✓ |
| H3 | `|X||Y| ≥ x₀^{−k} y₀^{−ℓ} μ₀^{−t}` (**producto**, no tamaños individuales) | `|B||Z| ≥ m^{2−C}/2`, y `K` se define resolviendo esta ecuación | ✓ |
| H4 | `ℓ ≥ L₀`, `L₀ = L₀(x₀,y₀,μ₀,p)` **constante** | `ℓ = K = Θ(log m) → ∞` | ✓ (sólo fija un `n₀(δ)`) |
| H5 | **Ninguna** condición sobre `k` ni sobre `t` | `k = t = K` | ✓ trivial |
| H6 | **Ninguna** condición sobre `|X|`, `|Y|` ni sobre el split | `|X| = m^{0.60–0.63}`, `|Y| ≈ m/2` | ✓ **la asimetría es libre** |
| H7 | `(x₀, y₀) ∈ ℛ_*` (**interior**) | `K_p_gnnw.py` usa la **frontera** de nuestra aproximación de `ℛ` | **⚠ ε-ítem**, ver §4(C) |
| H8 | `x₀ < p^{1/(1−μ₀)}(1−μ₀)` (**estricta**) | el código usa **igualdad** | **⚠ ε-ítem**, ver §4(C) |
| H9 | `μ₀ + x₀ < 1` (condición (11) interna) | implicada por H8 (`x₀ < 1−μ₀`); verificado en el binding: `x₀+μ₀ = 0.834` | ✓ automática |
| H10 | Conclusión: rojo `K_k` en `X∪Y`, **azul `K_t` en `X`**, azul `K_ℓ` en `Y` | con `k = ℓ = t = K` las tres ramas dan `hom ≥ K` | ✓ |

Sobre H10: con el presupuesto `k ln(1/x₀) + ℓ ln(1/y₀) + t ln(1/μ₀) ≤ ln(|X||Y|)`,
maximizar `min(k,ℓ,t)` se logra exactamente en `k = ℓ = t` — la elección del código
es óptima, no una simplificación.

---

## 4. Nuestro `K(p)`: verificación línea por línea contra el Teorema 1

**Derivación.** `(x,y) ∈ ℛ` vía Obs. 9(4) requiere `R(k,ℓ) ≤ x^{−k+o(k)}y^{−ℓ+o(ℓ)}`
**para todo `k, ℓ`**. Con `ℓ = λk` y el Teorema 1 (`λ ≤ 1`):
`C((1+λ)k, λk) = e^{[(1+λ)ln(1+λ) − λ lnλ]k + o(k)}`, luego la condición es

```
x · y^λ  ≤  h(λ) := e^{−G(λ)} · λ^λ / (1+λ)^{1+λ}          para todo λ > 0
```

que es exactamente `h(λ)` en `K_p_gnnw.py`. ✓

### (A) El bug `λ > 1` ⟹ `λ·G(1/λ)`: **CORRECTO y OBLIGATORIO**

El Teorema 1 dice literalmente *"For all positive integers `ℓ ≤ k`"*, o sea `λ ≤ 1`.
Pero **Obs. 9(4) exige la cota para todo `k` y `ℓ`**, incluido `ℓ > k`. La simetría
`R(k,ℓ) = R(ℓ,k)` obliga a evaluar el Teorema 1 con `k' = ℓ`, `ℓ' = k`, `λ' = 1/λ`,
dando exponente por `k` igual a `λ·G(1/λ)`. Dos verificaciones numéricas:

```
Test de simetría   h(λ)^{1/λ} =? h(1/λ)   (la región DEBE ser simétrica en (x,y))
  λ=0.2  0.08157627 vs 0.08157627   ratio 1.00000000   CON el fix
  λ=1.25 0.30922173 vs 0.30922173   ratio 1.00000000
  λ=2.0  0.41083270 vs 0.41083270   ratio 1.00000000
  λ=5.0  0.60577698 vs 0.60577698   ratio 1.00000000
SIN el fix:  λ=1.25 → 0.9629 | λ=2.0 → 0.9205 | λ=5.0 → 0.9491   (ROTO)
```

Sin el fix la región **no era simétrica**, es decir no describía ninguna cota sobre una
función `R(k,ℓ)` simétrica: era una descripción internamente inconsistente, no
meramente subóptima. El fix está bien y era necesario.

### (B) `h(1)` reproduce el 3.7992 al octavo decimal — la validación cruzada

```
G(1) = −0.05150312176400193   =   −0.14·e^{−1}   (exacto)
h(1) = 0.2632131182609882  ⟹  1/h(1) = 3.799202739615937   ← "(3.7992…)" del paper
vara = 1/log₂(3.799202739…) = 0.5192925755898934            ← nuestro 0.5192/0.5193
```

**El 0.5192 sale de ahí y de ningún otro lado**: `R(k,k) ≤ 3.7992^{k+o(k)}` ⟹ todo grafo
en `n` vértices tiene `hom ≥ (1/log₂ 3.7992)·log₂ n · (1−o(1)) = 0.51929·log₂ n`.
Confirmado. Que `h(1)` — computado por nuestro camino independiente (Obs 9(4) + binomial
de Stirling) — dé **exactamente** el `3.7992…` que ellos anuncian, valida toda la cadena
`Teorema 1 → h(λ) → ℛ → K(p)` de punta a punta.

### (C) Grilla, optimización y piso de cordura

```
K(p) grilla fina (μ paso 0.002, λ 8000 pts hasta 40) vs código del repo (μ 0.01, λ 0.05 hasta 9.95)
  p=0.500  fino 0.5049  repo 0.5048        p=0.700  fino 0.5971  repo 0.5971
  p=0.567  fino 0.5357  repo 0.5357        p=0.800  fino 0.6447
  p=0.600  fino 0.5509  repo 0.5509        p=0.815  fino 0.6520   ← el binding t=0.63
  p=0.625  fino 0.5624  repo 0.5624        p=0.900  fino 0.6951
```
La grilla del repo es suficiente (4 decimales). Además:
- **`x₀` en la cota es óptimo**: `x·ymax(x)` es creciente en `(0, 0.5]` y la cota
  `p^{1/(1−μ)}(1−μ)` cae en `0.21–0.33` en todos los `μ*` relevantes; capear `x ≤ 0.5`
  no cambia ningún `K(p)` (verificado). El código no está dejando `K` sobre la mesa por
  fijar `x₀` en la frontera.
- **Piso de cordura Obs. 9(1)**: `(x, 1−x) ∈ ℛ` está *probado*. Nuestra región lo
  contiene estrictamente (`ymax(0.3) = 0.744 > 0.700`, `ymax(0.5) = 0.5265 > 0.5000`) —
  o sea es una mejora genuina sobre el piso trivial, no un error de signo.
- **`ℛ` es aproximación INTERIOR** (constraint sobre una grilla de `λ`): sólo puede
  subestimar `K(p)`. Los ε-ítems H7/H8 se pagan por Obs. 9(3) encogiendo `x₀, y₀` en
  `η > 0` arbitrario ⟹ **`K(p)` es un supremo, no un máximo alcanzado**. Consecuencia
  correcta de redacción: el teorema se enuncia *"para todo `δ < δ*` existe `n₀(δ)`"* —
  que es la forma en que ya está escrito.

---

## 5. Hallazgos (tres, ninguno estructural)

### (A) ⚠ **`calco_GNNW_2026-08-09.md` §3–§4 tiene la tabla `K(p)` VIEJA (pre-fix) — y la corrección va A FAVOR**

La tabla de `calco` §3 (`0.4929 / 0.5137 / 0.5220 / 0.5294 / 0.5344 / 0.5448 / 0.5552 /
0.5763`) es la del **bug** `G(λ)` para `λ>1`. Los valores correctos (los de
`perfil_capas` §5) son `0.5049 / 0.5279 / … / 0.5624 / 0.5739 / 0.5971`. Arrastra dos
números citados en el mapa:

```
                            calco (stale)      verificado hoy
cruce K(p) = 0.5192926       p ≈ 0.567          p = 0.53129
zona boost                   t_b ≈ 0.134        t_b = 0.0626
solapamiento con el cake     [0.134, 0.25]      [0.063, 0.25]   ← 3× más ancho
```

Es una **mejora**: la rama estructural arranca mucho antes de lo que el `calco` declara.
No cambia `δ* = 0.025–0.030` (que ya se computó con el `K(p)` corregido, binding en
`t = 0.63`), pero sí hay que corregir el `calco` antes de que esos números entren al
manuscrito.

### (B) ⚠ **Disjunción `B ∩ Z` — falta una línea (H1)**

El Lema 11 pide `X, Y` **disjuntos**. En `calco` §2 el candidato se escribe `(B, Z)` con
`B` = compañeros sesgados del pivote `u₀` y `Z = N(u₀)`, sin argumentar que sean
disjuntos, y en general no lo son. Arreglo (una línea, sin costo de exponente): tomar
`X = B \ Z` e `Y = Z`, o `X = B ∩ Z` e `Y = Z \ B`, el que tenga `|X| ≥ |B|/2`. Como
`|B| = m^{0.63} = o(m)`, quitar `B` de `Z` deja `|Y| = m/2 − o(m)` y mueve la densidad
en `o(1)`; el factor `2` en `|X|` mueve el presupuesto en `1/log₂ m`. **Escribirlo.**

### (C) ⚠ **Corrección de redacción: el error no es `−O(1)`, es `−o(log m)`**

`calco` §5(4) dice *"la pérdida `o(k)` de GNNW y el `ℓ ≥ L₀`: impactan sólo el `−O(1)`
del enunciado final"*. Preciso: el **Lema 11 no paga ningún `o(k)`** (es una implicación
exacta una vez `ℓ ≥ L₀`); el `o(k)` vive en el Teorema 1 y en la definición asintótica de
`ℛ` (`N₀(x,y)`), y los ε de H7/H8 son constantes que se mandan a `0` con `m`. El neto es
`hom ≥ (K(p)(1−C/2) − o(1))·log₂ m`, o sea **`−o(log m)`, no `−O(1)`**. Inocuo para el
enunciado *"para todo `δ` en la ventana abierta"*, pero hay que no escribir `−O(1)`.

---

## 6. Veredicto

```
Verbatim del Lema 11 (calco §1)          EXACTO       coincide palabra por palabra con el PDF v1
Condición sobre |X| en el ENUNCIADO      NO EXISTE    sólo el producto |X||Y| (10)
Condición sobre el split                 NO EXISTE    ninguna
Condición sobre k, t                     NO EXISTE    sólo ell >= L0
Uso local asimétrico |X| = m^{1-C}<<|Y|  LEGÍTIMO     y (16) se cumple directo, margen polinomial
Fix lambda>1 -> lambda*G(1/lambda)       CORRECTO     obligatorio: sin él la región no es simétrica
h(1) -> 3.799202739 / vara 0.5192926     CONFIRMADO   validación cruzada de toda la cadena
Región R (aprox. interior, grilla)       CONSERVADORA sólo puede mejorar K(p)
Disjunción B ∩ Z                         FALTA 1 LÍNEA arreglo sin costo de exponente
Tabla K(p) de calco §3                   STALE        corregir: t_b 0.134 -> 0.0626 (a favor)
"-O(1)" del enunciado final              REDACCIÓN    es -o(log m)
```

> **La ventana `δ ∈ (0.02, ~0.03)` NO está en riesgo por el hallazgo B2.** El uso local
> asimétrico del Lema 11 es legítimo tal cual, con dos bookkeeping items menores
> (disjunción y redacción del error) y una corrección numérica que **ensancha** la zona
> de solapamiento de la dicotomía. B2 queda **cerrado**.
>
> ⚠ Esto **no** toca C1 (la costura energía-de-(TD) × perfil), que sigue siendo el único
> abierto que puede mover la ventana.
