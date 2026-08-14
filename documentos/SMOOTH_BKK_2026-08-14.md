# Lema BK-K: Krawtchouk ↔ Hadamard, Schur y la constante — el bookkeeping de (S2b §A), probado

**2026-08-14 (redacción).** El primer ítem de la lista "pura redacción" que dejó
`SMOOTH_S3_2026-08-14.md` §3. Convierte el "módulo BK-K" de `SMOOTH_S2b_2026-08-14.md`
§A–B en lemas con prueba. Dos hallazgos de la redacción: **(i)** la cota espectral **no
puede enunciarse libre de densidad** — el término `(2q̄−1)²·m` es un spike real, medido
(§5), que muere por el **centrado empírico** `ξ ⊥ 1` y por la hipótesis de clase del
stack, no gratis; **(ii)** la constante correcta es `4·B_spec`, no `2·B_spec` (§A de S2b
la tenía a factor 2; en `G(512,½)`, `λ_max(K₁) = 3,99` con `B_spec ≈ 1`).
Etiquetas: **Probado (BK-K.1, BK-K.2, exactos) / Probado (BK-K.3a, bajo hipótesis de
clase ya en el stack) / Medido (BK-K.3b, colapso del spike centrado a `q̄` lejos de ½)**.
Verificación: `smooth_bkk_lema.jl` (BKL1/BKL2, 0 fallas) + `smooth_bkk_test.jl` (BK1,
12/12). Estado global: `estado_2026-08-09.md`.

## 0. Setting y uniformización del ground set — **bookkeeping, probado**

Host `G`, ancla `a`, ground set común `G₀ := V∖{a,b,c}`, `n := |G₀| = m−3`. Para cada
candidato `v` la columna con signo `s_v ∈ {±1}^{G₀}`, `s_v(x) = 2A(x,v)−1` (convención
`s_v(v) := +1`; cambia cada `Δ` en ≤ 1). `Δ_{vv′} :=` distancia de Hamming en `G₀`,
`μ_{vv′} := 1 − 2Δ_{vv′}/n`. El objeto de (S2b §A) es

```
E_{|J|=w}[B_J²] = ξᵀ K_w ξ ,      K_w(v,v′) = K_w^{Kraw}(Δ_{vv′}; n)/C(n,w) ,
```

con `ξ_v = 1_{v∈N(a)} − q_a`, `q_a` **empírico** ⟹ `Σ_v ξ_v = 0` (`ξ ⊥ 1`; es el
"`w = 0` es el centrado" de S2b §A).

**BK-K.0.** El promedio verdadero corre sobre `J ⊆ F₀` con `v, v′ ∉ F₀`: por par, el
ground set pierde ≤ 2 elementos y `Δ` cambia en ≤ 2 (más el ≤ 1 de la convención
diagonal). Como `|∂μ^w/∂Δ| ≤ 2w/n` y el paso en `n` aporta lo mismo, el kernel por-par y
el kernel común difieren **entrada a entrada** en `O(w/n)`; sumado a los `O(k)` términos
de borde de S2 §2 (`(B±k)² ≤ 2B² + 2k²`), la diferencia de formas cuadráticas es
`O(w + k²)·‖ξ‖²` — absorbida por el término `O(w² + k²)` del Teorema (§4). ∎

## 1. Lema BK-K.1 (Krawtchouk → Hadamard) — **Probado, exacto**

> **Lema BK-K.1.** Sea `r_w(Δ; n) := K_w^{Kraw}(Δ; n)/C(n,w)` y `μ = 1 − 2Δ/n`.
> Si `2(w−1)² ≤ n`, entonces para todo `0 ≤ Δ ≤ n`:
> ```
> | r_w(Δ; n) − μ^w |  ≤  w(w−1)/(n−w+1)  ≤  w²/(n−w) .
> ```

**Prueba.** (a) *Función generatriz.* Por definición
`Σ_w K_w(Δ) z^w = Σ_{J⊆[n]} z^{|J|}(−1)^{|J∩D|} = (1−z)^Δ (1+z)^{n−Δ} =: f(z)`, `|D| = Δ`.

(b) *Recurrencia de tres términos.* `(1−z²) f′(z) = f(z)·[(n−2Δ) − nz]`; igualando el
coeficiente de `z^w`:
`(w+1)K_{w+1} = (n−2Δ)K_w − (n−w+1)K_{w−1}`. Dividiendo por `C(n,w+1)`
(`C(n,w)/C(n,w+1) = (w+1)/(n−w)`, `C(n,w−1)/C(n,w+1) = w(w+1)/((n−w)(n−w+1))`):

```
r_{w+1} = [ nμ·r_w − w·r_{w−1} ] / (n−w) ,        r_0 = 1,  r_1 = μ .
```

(c) *Inducción.* Con `e_w := r_w − μ^w` (`e_0 = e_1 = 0`), la recurrencia da

```
e_{w+1} = (n/(n−w))·μ·e_w + (w/(n−w))·(μ^{w+1} − r_{w−1}) ,
```

y `|μ^{w+1} − r_{w−1}| ≤ (1−μ²)|μ|^{w−1} + |e_{w−1}| ≤ 1 + |e_{w−1}|` con `|μ| ≤ 1`
(`|r_j| ≤ 1` siempre: `r_j` es un promedio de signos). Hipótesis inductiva
`b_w := w(w−1)/(n−w+1)`; el paso `n·b_w + w(1 + b_{w−1}) ≤ w(w+1)` se reduce a
`(w−1)/(n−w+1) + (w−2)/(n−w+2) ≤ 1/(w−1)`, que vale sii (a lo sumo) `2(w−1)² ≤ n`. ∎

En la cadena `w ≤ k−1 = O(log m)` y `n = m−O(1)`: la condición sobra por `polylog²/m`.
**Verificado exacto** (BKL1, `Rational{BigInt}`): `n ∈ {50, 200, 1000}`, `w ≤ 10`, todo
`Δ` — 0 fallas, peor cociente contra la cota **0,25** (vale incluso donde la inducción no
alcanza, `2(w−1)² > n`).

**Corolario (matriz).** `K_w = H^{⊙w} + E_w` con `H := [μ_{vv′}]` (diag 1) y
`max |E_w| ≤ w²/(n−w)` ⟹ `‖E_w‖_op ≤ N·w²/(n−w) = (1+o(1))·w²` para `N ≤ n` candidatos.

## 2. Lema BK-K.2 (Gram + Schur) — **Probado, exacto**

> **Lema BK-K.2.** `H` es la matriz de Gram de los vectores unitarios `s_v/√n` ⟹
> `H ⪰ 0`, `diag(H) = 1`, y para todo `w ≥ 1`: `λ_max(H^{⊙w}) ≤ λ_max(H)`.

**Prueba.** `⟨s_v, s_{v′}⟩ = (n − Δ) − Δ = n·μ_{vv′}` ⟹ `H = SᵀS/n` con `S` la matriz de
columnas `s_v`: PSD con diagonal 1. Para `A, B ⪰ 0`, descomponiendo `B = Σ_j μ_j b_j b_jᵀ`:

```
xᵀ(A⊙B)x = Σ_j μ_j (x⊙b_j)ᵀ A (x⊙b_j) ≤ λ_max(A)·Σ_i x_i² B_ii ≤ λ_max(A)·max_i B_ii·‖x‖²
```

(y de paso `A⊙B ⪰ 0`, el teorema de Schur). Inducción con `A = H`,
`B = H^{⊙(w−1)} ⪰ 0` de diagonal 1. ∎

## 3. Lema BK-K.3 (la constante) — el punto delicado

Descomposición con `q̄` la densidad del host y `Ã := A − q̄J` en el bloque
`G₀ × candidatos`: `S = 2Ã + (2q̄−1)·J_{n×N}` (la corrección diagonal de la convención
`s_v(v)` ya está en BK-K.0). Entonces `H = SᵀS/n` se parte en

```
H = (4/n)·ÃᵀÃ  +  (rango ≤ 2: términos con J)  +  ρ̄·J_N ,      ρ̄ := (2q̄−1)² .
```

**(3a) Sobre la clase de hosts del stack — Probado.**

> **Lema BK-K.3a.** (i) Para `ξ ⊥ 1`: `ξᵀHξ = ‖Sξ‖²/n = 4‖Ãξ‖²/n ≤ 4·B_spec·‖ξ‖²`
> — **exacto, sin condición de densidad**: todo término con `J` anula a `ξ`.
> (ii) Globalmente `λ_max(H) ≤ 4·B_spec + ρ̄·N + O(√(ρ̄·B_spec·N))`. En la clase de
> hosts de la cadena — perfil con desvíos de grado `z·√m` y `z ≤ z_max = √(2 ln log₂m)`
> (estratos extremos, `TD_cierre`), o sea `|2q̄−1| = O(z_max·m^{−1/2})` — el spike es
> `ρ̄·N = O(z_max²) = O(ln log m)` ⟹ **`λ_max(H) ≤ 4·B_spec + O(ln log m)`**, y por
> BK-K.2 la misma cota vale **uniforme en `w ≥ 1`**.

*(i)* es álgebra: `Jξ = 1·(1ᵀξ) = 0`. *(ii)*: norma triangular sobre la descomposición
(`‖J_{n×N}‖ = √(nN)`), más la hipótesis de clase. ∎

**(3b) Fuera de la clase el spike es REAL — Medido.** En `G(256, 0.6)` (BKL2):
`λ_max(K₁) = 11,58`, contra `(2q̄−1)²m + 4B_spec ≈ 9,8 + 3,6` — la cota
"`λ_max = O(B_spec)`" **es falsa sin hipótesis de densidad**; no es holgura de prueba.
Pero la forma cuadrática **centrada** no lo ve: `max_a ξᵀK_wξ/‖ξ‖² = 2,33 / 1,11 / 1,01 /
1,00…` (`w = 1..6`, 100 anclas) contra `4·B_spec = 3,64` — para `w = 1` es el (3a)(i)
exacto; para `w ≥ 2` el spike decae como `ρ̄^w·m` y lo medido colapsa a 1. La versión
probada para `q̄` lejos de ½ y `w ≥ 2` requeriría la expansión binomial sobre el rango 2
con pérdida `(1+O(‖φ‖_∞))^w` (`φ = Ãᵀτ/n`, la alineación candidato–perfil) — **no se
necesita**: la cadena vive en (3a).

## 4. Teorema BK-K (ensamblado) y efecto sobre (S2b)

> **Teorema BK-K.** En la clase de hosts de la cadena, uniformemente en `w ≥ 1`:
> ```
> E_{|J|=w}[B_J²] = ξᵀK_wξ ≤ [ 4·B_spec + O(w² + k²) + O(ln log m) ]·‖ξ‖² ,
> ```
> con `‖ξ‖² = (1+o(1))·q_a(1−q_a)·m`. Los sumandos: BK-K.2+3a (espectral), BK-K.1
> (`+w²`, Krawtchouk↔Hadamard), BK-K.0 (`+O(w+k²)`, ground set y bordes).

**Consecuencia para (S2b-media).** El "módulo BK-K" se cae; la constante pasa de
`O(B_spec)` a **`O(B_spec + k²)`**. Aguas abajo es inocuo: en la suma de S2b §B el peso
`Σ_w C(k−1,w)2^{−k}·O(w²) = O(k²)`, y el cociente final queda
`O((B_spec + k²))·2^k/m = polylog·m^{c−1} → 0` para `c < 1` — el mismo veredicto, y (S3)
tolera `poly(k)` explícitamente. La forma fina `O(B_spec)` a secas (colapso a 1 para
`w ≥ 2`) queda **Medida** (BK1 12/12, BKL2), no probada — no se usa.

**Corrección a S2b §A**: donde dice `λ_max(K₁) ≤ 2·B_spec + O(1)` es `4·B_spec` (+ el
término de clase): en `G(512,½)`, `λ_max = 3,99` con `B_spec ≈ 4q(1−q) ≈ 1`.

## 5. Verificación

```
BKL1  |r_w − μ^w| ≤ w²/(n−w)  exacto en racionales   0 fallas (peor 0,25 de la cota)
BKL2  spike a q̄=0,6: λ_max(K₁)=11,6 ≥ 4,9            EXISTE (⟹ (3b): no density-free)
      Rayleigh centrado ≤ 4·B_spec + w² + 3           6/6 OK (w=1: 2,33 vs 3,64 exacto)
BK1   colapso λ_max(K_w) → 1, gnp + perfil            12/12 (smooth_bkk_test.jl)
```

## 6. Estado propio

**BK-K: Probado** (BK-K.0/1/2 exactos; BK-K.3a bajo la hipótesis de clase que el stack
ya carga — estratos `z_max`, `B_spec`). ⟹ **(S2b-media) queda Probado sin módulos**, con
constante `O(B_spec + k²)`. Quedan de la lista de redacción: **BK-W** y **(S3b)**, y la
cola `Hw` §2. El estado global vive en `estado_2026-08-09.md`.
