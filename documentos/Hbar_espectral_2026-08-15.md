# (H̄) espectral: la hipótesis única de (RAM) se DEDUCE de las hipótesis de nivel ≤ 2 — Lema B.1 (pares, probado) y Lema B.2 (orden j, esquema fuerte)

**2026-08-15.** El resultado principal de las cuatro ramas sobre el gap de
`DIC_techo_2026-08-15.md` (Rama B; síntesis completa en `ramas_Hfinal_2026-08-15.md`).
El gap era un artefacto de dirección: todas las cuentas de techo intentaban convertir la
masa de pares sesgados en `hom` (aguas abajo); la descarga real es aguas arriba — **una
masa de pares sesgados infla la norma espectral**, y la cota `B_spec = O(1)` que el
stack ya carga en todos lados la prohíbe directamente. Etiquetas: **Probado (Lema B.1) /
Esquema fuerte (Lema B.2; identidad base verificada exacta) / Bookkeeping señalizado
(arquitectura de consumo)**. Verificación: `hbar_espectral_test.jl` (HE1/HE2, todo OK).
Estado global: `estado_2026-08-09.md`.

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

## 2. Lema B.2 (orden `j`, el orden tope de H-cola) — **Esquema fuerte**

> **Lema B.2 (enunciado).** Bajo la clase (nivel ≤ 2: `B_spec` + gap de gemelos +
> normalización), para todo `j ≤ j₀` constante y `t ≥ m^{−γ′}`:
> `#{J : |J| = j, β̃_J ≥ t} ≤ O_j(m^{j−1}·polylog/t²)` — fracción `m^{−1+o(1)}/t²`.

**La base, exacta (HE2, verificado en enteros):** con `T_J := Σ_u Π_{v∈J} X_{vu}`
(`= m·β̃_J` con signo),

```
Σ_{|J|=j} T_J²  =  Σ_{u,u′} e_j(w^{(u,u′)}) ,      w^{(u,u′)}_v := X_{vu}·X_{vu′}
```

(identidad de polinomios simétricos elementales; verificada exacta, `j=3, m=60`). El
término `u = u′` da `O(m^{j+1})`; para `u ≠ u′`, `e_j(w)` se domina por potencias de
`p₁ = ⟨x_u, x_{u′}⟩` (Newton), y ahí entran **el gap de gemelos** (`|p₁| ≤ (1−2ε₀)m`
para el factor `j−2`) y **B.1** (`Σ_{u≠u′} p₁² ≤ λ_max²m²`) ⟹
`Σ_J T_J² = O_j(m^{j+1}·polylog)` ⟹ Markov. Lo que falta escribir: la dominación
`|e_j| ≤ Σ` términos Newton con multiplicidades (1 página, plantilla) — sin objeto nuevo.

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
AHORA:  (RAM) ⟸ stack (nivel ≤ 2)                  [(H̄-final) ⟸ B.1 + B.2, DENTRO de la clase]
```

La condicionalidad de (RAM) queda en las **hipótesis de clase de nivel ≤ 2** (`B_spec`,
gap de gemelos, normalización) — las que el stack carga desde el principio y la
dicotomía AKS debe entregar. `DIC_techo` §4 queda superado: el "gap de mecanismo" era
real para la ruta de conversión-a-hom; la dicotomía no necesita esa ruta. Y quedan de
respaldo tres mecanismos independientes (síntesis en `ramas_Hfinal_2026-08-15.md`).
Estado global: `estado_2026-08-09.md`.
