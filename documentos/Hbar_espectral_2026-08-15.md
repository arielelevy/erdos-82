# (H̄) espectral: la hipótesis única de (RAM) se DEDUCE de las hipótesis de nivel ≤ 2 — Lema B.1 (pares, probado) y Lema B.2 (orden j, esquema fuerte)

**2026-08-15.** El resultado principal de las cuatro ramas sobre el gap de
`DIC_techo_2026-08-15.md` (Rama B; síntesis completa en `ramas_Hfinal_2026-08-15.md`).
El gap era un artefacto de dirección: todas las cuentas de techo intentaban convertir la
masa de pares sesgados en `hom` (aguas abajo); la descarga real es aguas arriba — **una
masa de pares sesgados infla la norma espectral**, y la cota `B_spec = O(1)` que el
stack ya carga en todos lados la prohíbe directamente. Etiquetas: **Probado (Lemas B.1
y B.2 — B.2 redactado el mismo día: `e_j` de ±1 ES Krawtchouk, HE3, y el gap de gemelos
NO se necesita) / Bookkeeping señalizado (arquitectura de consumo)**. Verificación:
`hbar_espectral_test.jl` (HE1/HE2/HE3, todo OK). Estado global: `estado_2026-08-09.md`.

## 1. Lema B.1 (pares) — **Probado**

Sea `X ∈ {±1}^{m×m}` la matriz de adyacencia con signo (diag `+1`), `x_u` sus columnas.

> **Lema B.1.** `Σ_{u≠v} ⟨x_u,x_v⟩² = tr(X⁴) − m³ ≤ (λ_max(X)² − m)·m²`. En
> consecuencia, para todo `t > 0`:
> ```
> N_t := #{ {u,v} : |⟨x_u,x_v⟩| ≥ tm }  ≤  λ_max(X)²·m² / (2·t²m²)  =  λ_max(X)²/(2t²).
> ```
> Bajo la clase del stack (`λ_max(X)² = O(B_spec·m·polylog)`, vía
> `X = 2Ā + (2q̄−1)(J−I) + 2I`-descomposición y `|2q̄−1| = O(z_max·m^{−1/2})`, BK-K.3a):
> **la fracción de pares `t`-sesgados es `≤ m^{−1+o(1)}/t²`** — (H̄) en pares con
> `C = 1−o(1)`, contra el `C_need ≤ 0,58` exigido. ∎

**Prueba.** `tr(X⁴) = Σ_{u,v}(X²)_{uv}² = Σ_{u,v}⟨x_u,x_v⟩²`; la diagonal vale `m³`;
`tr(X⁴) ≤ λ_max²·tr(X²) = λ_max²·m²` (Σλ⁴ ≤ λ_max²Σλ²). Markov sobre los pares. ∎

**Verificado (HE1, criterios prefijados)**: identidad EXACTA en enteros (gnp 400 y
plantado); gnp: `N_{0,3} = 0`, `λ²/m = 3,98` (= `4B_spec`, consistente con BK-K); host
plantado (40 filas alineadas, flip 0,15): la cota atrapa **exactamente** los
`C(40,2) = 780` pares plantados y `λ²/m` salta a **22,4** (5,6×) — el mecanismo, medido.

**Contrapositiva (el contenido)**: la falla de (H̄) en los parámetros del gap
(`N_t = m^{2−C}`, `C ≈ 0,54`, `t ≥ 0,1`) exigiría `λ_max² ≥ 2t²m^{2−C}` ⟹
`B_spec = Ω(t²·m^{1−C}/polylog) = Ω(m^{0,45})` — **host fuera de la clase**. El
adversario de la Rama A (clases alineadas de tamaño `m^{1−C}`) es exactamente ese host:
consistente con normalización y gemelos, pero espectralmente excluido.

## 2. Lema B.2 (orden `j`, el orden tope de H-cola) — **Probado**

> **Lema B.2.** Bajo `λ_max(X)² ≤ Λ` (la clase: `Λ = O(B_spec·m·polylog)`), para todo
> `j` constante con `2(j−1)² ≤ m` y todo `t > 0`:
> ```
> #{ J : |J| = j, |T_J| ≥ tm }  ≤  C_j·(Λ/m + j²)·m^{j−1}/t²
> ```
> con `T_J := Σ_u Π_{v∈J} X_{vu}` (`|T_J − (m−j)·β̃_J^{signed}| ≤ j`, inocuo). En la
> clase: fracción de `j`-sets `t`-sesgados `≤ m^{−1+o(1)}/t²` — **(H̄-final) completa**,
> también con umbral polinomial `t = m^{−γ′}` (`C = 1−2γ′−o(1)`).
> **⚠ El gap de gemelos NO se usa** (la redacción lo abarató: el esquema lo pedía).

**Prueba.** Tres identidades exactas y dos desigualdades ya probadas:

*(1) Parseval de tuplas (HE2, exacta en enteros):*
`Σ_{|J|=j} T_J² = Σ_{u,u′} e_j(w^{(u,u′)})` con `w^{(u,u′)}_v := X_{vu}X_{vu′} ∈ {±1}`
— expandir `T_J²` y sumar sobre `J` da el simétrico elemental.

*(2) `e_j` de un vector ±1 ES una Krawtchouk (HE3, exacta):* si `w` tiene `b`
coordenadas `−1`, eligiendo `s` de ellas: `e_j(w) = Σ_s (−1)^s C(b,s)C(m−b,j−s)
= K_j(b; m)`, y `1 − 2b/m = p₁/m` con `p₁ := Σ_v w_v = (X²)_{uu′} = ⟨x_u, x_{u′}⟩`.

*(3) BK-K.1:* `|e_j(w)| ≤ C(m,j)·( |p₁/m|^j + j²/(m−j) )` para `2(j−1)² ≤ m`.

*(4) Ensamblaje.* Diagonal `u = u′`: `w ≡ 1`, aporta `m·C(m,j)`. Off-diagonal, por (3):

```
Σ_{u≠u′} |e_j| ≤ C(m,j)·[ m^{−j}·Σ_{u≠u′}|p₁|^j  +  m²·j²/(m−j) ] ,
Σ_{u≠u′}|p₁|^j ≤ (max|p₁|)^{j−2}·Σ_{u≠u′}p₁² ≤ m^{j−2}·Λ·m²          (|p₁| ≤ m y Lema B.1)
```

⟹ `Σ_{|J|=j} T_J² ≤ C(m,j)·[ m + Λ + 2j²m ] ≤ C_j·m^{j}·(Λ/m + j²)·m/j!`-escala.
Markov con umbral `(tm)²` da el enunciado. ∎

El gap de gemelos habría mejorado `(max|p₁|)^{j−2}` a `((1−2ε₀)m)^{j−2}` — una
constante `(1−2ε₀)^{j−2}` que no hace falta: **B.2 cuelga de `B_spec` solo** (más la
normalización para acotar `λ_max`, BK-K.3a). Verificación: HE2 y HE3 exactas en enteros
(`hbar_espectral_test.jl`); la desigualdad (3) es BKL1 (0 fallas, `SMOOTH_BKK`).

## 3. ⚠ Arquitectura de consumo — el único punto delicado, señalizado

La cota degrada en subhosts: dentro de una población rebanada `P` (`|P| ~ m^{1−c}`), la
cuenta directa sólo aguanta `|P| ≥ m^{0,70}`. **No hace falta más**: en la cadena, (H̄)
se consume UNA vez, en el host de arriba (H-cola corre sobre `H`); dentro de las
poblaciones las correlaciones las TRANSPORTA el rebanado (iii) (determinista,
`β_c(P) ≤ β₂^{|c|/2}(1+o(1))`), no una re-invocación de (H̄). **Ítem del pase en
limpio**: verificar que ningún consumo de (H̄) ocurre en subhosts sin pasar por el
transporte; si alguno lo hiciera a `|P| < m^{0,70}`, ahí reaparecería un hueco.

## 4. Consecuencia

```
ANTES:  (RAM) ⟸ stack (nivel ≤ 2)  +  (H̄-final)   [hipótesis extra, sin dueño probado]
AHORA:  (RAM) ⟸ stack (nivel ≤ 2)                  [(H̄-final) ⟸ B.1 + B.2, PROBADOS
                                                    dentro de la clase — B.2 sin gemelos:
                                                    cuelga de B_spec + normalización solas]
```

La condicionalidad de (RAM) queda en las **hipótesis de clase de nivel ≤ 2** (`B_spec`,
gap de gemelos, normalización) — las que el stack carga desde el principio y la
dicotomía AKS debe entregar. `DIC_techo` §4 queda superado: el "gap de mecanismo" era
real para la ruta de conversión-a-hom; la dicotomía no necesita esa ruta. Y quedan de
respaldo tres mecanismos independientes (síntesis en `ramas_Hfinal_2026-08-15.md`).
Estado global: `estado_2026-08-09.md`.
