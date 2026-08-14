# El ensamble de (S2b-cond): la identidad en base sesgada, la cancelación de la masa a la vista, y el único paso cuantitativo que queda (Lema E.2)

**2026-08-14 (noche, redacción).** El calco adversarial que `SMOOTH_S2b_cond_2026-08-14.md`
§2 dejó como Esquema fuerte. Tres resultados: **(0)** el esquema tenía un defecto real —
la base `p = ½` **diverge bajo el perfil** — y la base correcta es la producto sesgada,
el calco exacto del centrado de `TRANS_rebanado`; **(1)** con esa base el ensamble es una
**identidad** donde la masa de ventana **se cancela algebraicamente** (la moneda no entra,
ahora visible en la fórmula); **(2)** todo queda reducido a UN paso cuantitativo (Lema
E.2), que es una composición de dos instrumentos ya probados (BK-K + rebanado-(iii)) y
queda en Esquema con plantilla. Etiquetas: **Probado (identidad §1, cotas §2a–b) /
Esquema con plantilla (Lema E.2) / Verificado (SC1 exacta; SC2 con twin discriminante)**.
Verificación: `smooth_s2bcond_ensamble.jl`. Estado global: `estado_2026-08-09.md`.

## 0. El punto adversarial primero: la base `p = ½` NO sirve bajo el perfil

Los `λ_S` de BK-W están calculados a `p = ½` (WHT uniforme). Bajo el perfil
(`q_v ∈ [½, 0,544]`) los caracteres `(−1)^{x_i}` tienen sesgo por coordenada de hasta
`2·0,044 ≈ 0,09` ⟹ `bias_T ~ 0,09^{|T|}` y la serie `Σ_s C(n_c,s)·0,09^s = (1,09)^{n_c}`
**diverge** para `n_c = Θ(k²)`. El esquema de §2 no lo decía.

**La base correcta es la producto sesgada** — y es el calco exacto del movimiento de
`TRANS_rebanado` §1 (`Σ_u ε_v(u) = 0` por definición de `q_v`): por tipo de slot,
`q̄_e :=` densidad media de `V′×V′`, `q̄_a := deg_{V′}(a)/|V′|`, `q̄_b` ídem, y

```
φ_i(x) = (x_i − q̄_i)/√(q̄_i(1−q̄_i)) ,      φ_T = Π_{i∈T} φ_i .
```

Con esto `Avg_{F₀}[φ_i] = 0` **exacto** para todo slot (la elección de `q̄` es el
centrado), y BK-W.1 sobrevive con un factor geométrico inocuo:

> **BK-W.1′ (base sesgada).** `|λ_T| = |E_μ̄[ω·φ_T]| ≤ λ̄_∅·ρ^{|T|}` con
> `ρ = max_i max(√(q̄_i/(1−q̄_i)), √((1−q̄_i)/q̄_i)) ≤ √(0,544/0,456) = 1,092` bajo el
> perfil. *(Misma línea que BK-W.1: `|φ_i| ≤ ρ` sobre todo el cubo.)*

## 1. La identidad — **Probado + Verificado exacto (SC1)**

Fijado el combo `(q,α,β,L)` y el patrón (S = primeras `w′` posiciones, `p_b`; exacto por
simetría, factor `C(k−1,w′)`), la admisibilidad `ω` de S1.1 es una función booleana de los
`n_c` bits internos, y su expansión multilineal en CUALQUIER base producto es puntual:
`ω(x) = Σ_T λ_T φ_T(x)`, `λ_T = E_μ̄[ω·φ_T]`. Con `corr_T := Avg_{F₀}[φ_T·dev²]/Avg[dev²]`
y `bias_T := Avg_{F₀}[φ_T]` (promedios sobre tuplas del host, el objeto real):

```
                    Avg[ω·dev²]              1 + Σ_{T≠∅} (λ_T/λ̄_∅)·corr_T
Avg_adm[dev²]  =  ─────────────  =  Avg[dev²]·─────────────────────────────
                     Avg[ω]                   1 + Σ_{T≠∅} (λ_T/λ̄_∅)·bias_T
```

**La masa `λ̄_∅` se cancela entre numerador y denominador** — algebraicamente, antes de
acotar nada. Éste es el "la masa no entra nunca" de §3, ahora como fórmula: la moneda no
tiene por dónde entrar. **Verificado (SC1)**: en host real (`gnp m=24`, combo de masa
máxima), la reconstrucción `Σ_T λ_T φ_T(x) = ω(x)` clava **1,8e−15** puntual sobre 2000
tuplas, con `λ_T` calculados sólo desde la medida sesgada.

## 2. Las cotas de los tres objetos

**(a) `λ_T`**: BK-W.1′ — **Probado** (arriba).

**(b) `bias_T`**: orden 1 es **0 exacto** (el centrado); orden `s ≥ 2` es una correlación
centrada de placement de orden `s` — la forma en media del stack (colapso sin tope de
orden, chequeado en `TRANS_rebanado` §5): `|bias_T| ≤ C^{|T|}·β₂^{|T|/2}(1+o(1))`.
⟹ `|E_den| ≤ (1+ρC√β₂)^{n_c} − 1 = O(n_c√β₂) = o(1)` — **Probado dado el stack**.

**(c) `corr_T` — el Lema E.2, el ÚNICO paso cuantitativo que queda:**

> **Lema E.2 (enunciado).** Bajo el perfil y `(H_w)` en media,
> `|corr_T| ≤ C^{|T|}·β₂^{|T|/2}·(1+o(1))` para `1 ≤ |T| ≤ n_c`.

⚠ **No es una línea, y hay que decir por qué**: `dev²` suma sobre pares `(v,v′)` con
pesos `ξ_vξ_{v′}`, y la cota ingenua por-par pierde un factor `t̄ = m^{1−c}` (el
off-diagonal no se acota término a término — el mismo callejón par-a-par que S2 §3
señalizó). La estructura correcta: `corr_T` es la forma cuadrática
`ξᵀK^{(T)}ξ / ξᵀK^{(∅)}ξ` con el kernel de placement
`K^{(T)}(v,v′) := Avg_{F₀}[φ_T·1_{v∈T_π}·1_{v′∈T_π}]` — es decir, **un BK-K con la
inserción `φ_T`**. La prueba es la composición de dos instrumentos PROBADOS:

- la expansión de los factores externos en `μ + ε` (el (iii) de `TRANS_rebanado`,
  verbatim: cada factor centrado extra paga `β₂^{1/2}`, los coeficientes `1,1^{|S|}`),
  que aísla en el término líder el kernel sin inserción por `(Πμ)·bias_T`;
- la cota espectral del kernel con inserción (el movimiento de BK-K §2–3: Gram, Schur,
  centrado `ξ⊥1` matando la dirección `J`), que controla el off-diagonal al nivel
  `β₂^{|T|/2}·O(B_spec)` en vez de por-par.

Por el **Lema D** los índices de `φ_T` (internos) y los de los factores externos son
disjuntos ⟹ todas las correlaciones que aparecen son centradas genuinas, sin diagonales.
**Etiqueta: Esquema con plantilla** — los dos instrumentos están probados; la composición
(la contabilidad de órdenes mixtos `|T| + j` contra el peso `ξξ`) es la redacción que
falta. Con E.2: `|E_num| ≤ (1+ρC√β₂)^{n_c} − 1 = o(1)`.

## 3. El teorema del ensamble (condicional a E.2)

> **Teorema (S2b-cond).** Bajo el perfil, `(H_w)` en media y el Lema E.2:
> ```
> Avg_adm[dev²] = Avg[dev²]·(1 + o(1)) ,
> ```
> y sumando sobre los combos admisibles (descartando los `π` restantes por positividad —
> descarte que ya NO toca la masa de ventana, porque la condición quedó adentro):
> ```
> Σ_𝒜 dev²  ≤  (1+o(1))·O(B_spec + k²)·q_a(1−q_a)·t̄·#𝒜
> ```
> — la forma que (S3) consume, con la constante de BK-K y pérdida `1+o(1)`, mejor que el
> `poly(k)` exigido.

## 4. Verificación (SC1/SC2 + discriminante)

```
SC1  identidad puntual en host real (gnp 24, 2000 tuplas)      max err 1,8e−15   OK
SC2  E_rel = |Avg_adm[dev²]/Avg[dev²] − 1|,  k=4, m=128, 400k muestras:
       gnp ½               E_rel = 0,030   (n_adm = 12.538)                      OK
       dos bloques perfil  E_rel = 0,011   (n_adm = 14.594)                      OK
       twin t=4 (control)  E_rel = 0,493   (n_adm = 23.986)   y Avg[dev²] 10×
```

El twin discrimina por **16–43×**: el acople que `E` mide es real y vive exactamente
donde `(H_w)` falla — el estadístico no es trivialmente cero, y los hosts sanos lo tienen
al nivel del ruido. (El `E_rel = 0,12` del host de SC1 es `m = 24`: tamaño, no señal.)

## 5. Estado propio

```
Identidad del ensamble (base sesgada, masa cancelada)   PROBADO + VERIFICADO (SC1)
BK-W.1′ (espectral en base sesgada)                      PROBADO (una línea)
bias_T (denominador, E_den = o(1))                       PROBADO dado el stack en media
Lema E.2 (corr_T, numerador)                             ESQUEMA CON PLANTILLA
                                                         = BK-K con inserción + rebanado-(iii)
⟹ (S2b-cond)                                             CONDICIONAL a E.2, todo lo demás
                                                         probado; moneda estructuralmente
                                                         excluida (la masa se cancela en §1)
```

La corrección al esquema previo (base `p=½` → sesgada) queda anotada también en
`SMOOTH_S2b_cond` §2. Quedan de la lista global: **Lema E.2**, **(S3b)**, cola `Hw` §2.
El estado global vive en `estado_2026-08-09.md`.
