# Las cuatro ramas sobre (H̄-final): síntesis completa — un mecanismo principal, dos rutas de respaldo, dos entierros con prueba, y una corrección al techo

**2026-08-15.** Cuatro ramas paralelas (forks con contexto completo) sobre el gap de
`DIC_techo_2026-08-15.md` §4 (`t ∈ [0,1, 0,45]`, `C_need ≈ 0,54–0,58`, pares
torcido-sesgados spread). Resultado agregado: **el gap se cierra por CUATRO vías
distintas e independientes** — una principal (B, espectral), una de respaldo completa
(C, la dicotomía corregida), y dos mecanismos nuevos de reserva (A: Lema 11-3I;
D: bancos de books, que además descarga los gemelos) — más dos ángulos enterrados con
prueba/adversario explícito y una corrección a `Hcola_induccion`. **Nada de esta nota se
descarta: cada pieza queda documentada con su estado.** Estado global:
`estado_2026-08-09.md`.

---

## RAMA B (principal): descarga espectral — `Hbar_espectral_2026-08-15.md`

**(H̄-final) se deduce de las hipótesis de nivel ≤ 2** (`B_spec` + gemelos +
normalización): `Σ_{u≠v}⟨x_u,x_v⟩² = tr(X⁴) − m³ ≤ λ_max²m²` ⟹ fracción de pares
`t`-sesgados `≤ m^{−1+o(1)}/t²` — `C = 1−o(1)` contra el 0,58 exigido, toda la banda y
más. Orden `j` por la identidad de polinomios simétricos + Newton + gemelos.
**Etiquetas: B.1 Probado; B.2 Esquema fuerte; verificado HE1/HE2
(`hbar_espectral_test.jl`: identidades exactas, plantado atrapado 780/780, `λ²/m`
salta 5,6×).** El "gap de mecanismo" era un artefacto de dirección: todos los techos
convertían sesgo→hom; la descarga es sesgo→espectro.

## RAMA C: cancelación de signos — muerta CON PRUEBA; y la corrección del `3^ℓ`

- **Lema de mismo signo (nuevo, se preserva)**: para `ℓ` par, `sign(r_ℓ(Δ)) = +` en
  cuanto `t^ℓ > 2ℓ²/(m−ℓ)` (por BK-K.1). Verificado exacto (0/64 negativos en zona
  dominada). ⟹ los términos malos del momento entran con el MISMO signo: no hay
  cancelación que cosechar, ni segundo momento sobre la familia mala que ayude. **El
  ángulo "coherente/incoherente" queda enterrado con prueba** — y el lema documenta que
  el momento de H-cola es ajustado, no holgado.
- **⚠ Corrección a `Hcola_induccion` §2 (se aplica hoy)**: en las capas de sesgo
  constante (`t ≫ √(ℓ/m)`) corresponde **BK-K.1** (`|r_ℓ| ≤ t^ℓ + ℓ²/m`, y el `ℓ²/m` es
  gratis contra colas polinomiales), NO W1-central: el `3^ℓ = m^{0,41}` era un
  sobrecargo puro. W1-central queda para las capas típicas (`β̃ ≲ √(ℓ/m)`), donde el 3
  es inocuo. Consecuencia: `C_need(t) = [C_q − (c/2)log₂(1/t)]⁺` — **zona gratis hasta
  `t ≤ 2^{−2C_q/c} ≈ 0,22`** (antes 0,08) y pendiente en vez de plateau.
- **Con la corrección, la dicotomía de DIC_techo CIERRA SOLA en el régimen de la vara**
  (`c = 0,5202, δ = 0,0202`: los 16 puntos `t = 0,15..0,9`, incluso spread con pivote
  solo). En el régimen de `δ*` queda un residuo spread `t ∈ [0,4, 0,8]` corto por
  `≤ 0,03`, con dos candidatos concretos: (a) para `t > ½` los compañeros del pivote
  están pairwise `(2t−1)`-alineados ⟹ DIC-C compone; (b) afeitar el slack de `C_q`.
  **⟹ la dicotomía corregida es una SEGUNDA ruta de descarga, independiente de B**
  (cierra la vara entera; para `δ*` le falta el residuo fino).
- **Párrafo load-bearing para el pase en limpio**: en el pigeonhole DIC-P, la
  normalización (`deg(u₀)/m ∈ [0,456, 0,544]`) garantiza lados `≈ m/2` y desviación
  `≥ t/2,2` — la entrada `K(½+t/2)` no tiene el rincón adversarial `τ = t/4`.

## RAMA A: DRC/incremento de densidad — muerta CON ADVERSARIO; y el Lema 11-3I

- **Adversario explícito (se preserva como test)**: partición en `m^C` clases de
  `m^{1−C}` vértices, cada clase alineada a patrón propio, desacuerdo colocado
  adversarialmente, internos cuasialeatorios. Capea DRC (`m^{1−sC} < 1`), incremento de
  densidad (tope `β = 1−C`), K–S–T (sólo `K_{2,2}`) y clustering Hamming (`2t−1 < 0` en
  la banda). **Ningún mecanismo de extracción de UN patrón supera `m^{1−C}`.**
- **Verificación cruzada A↔B (importante)**: ese adversario tiene
  `B_spec = Ω(t²m^{1−C}) = Ω(m^{0,45})` por el Lema B.1 — **está fuera de la clase
  espectral**. A construyó exactamente el host que B prohíbe: las ramas son
  consistentes, y el adversario es el certificado de que B.1 es ajustado.
- **Lema 11-3I (reserva, se preserva)**: presupuesto de TRES índices
  `|B₁||B₂||W| ≥ x₀^{−k}y₀^{−ℓ}μ₀^{−t₁}μ₀^{−t₂}` con dos bolsillos de patrones
  distintos (el adversario provee `m^C`). Aritmética: `a = 2(1−C_need)+1` cubre toda la
  banda (margen 1,10–1,43×). Su objeción principal (muerte del segundo sesgo bajo
  recursión) es FALSA por pigeonhole exacto (un conjunto de acuerdo `½+t/2` tiene
  densidad `≥ ½+t/2` en el mejor lado de CUALQUIER corte). Por probar: la versión
  tres-índices de la prueba del Lema 11 (pools de pivotes alternados). **Estado:
  Esquema, reserva de segunda línea.**

## RAMA D: bancos de books — el mecanismo más ambicioso (reserva de primera línea)

- **El paso**: falla ⟹ pivote + pigeonhole (probados) + **`X := B∪W`** (la línea nueva:
  `|B| = o(|W|)` mantiene la densidad y mete a `B` en `X`) ⟹ **Lema 8 de GNNW verbatim**
  ⟹ `K_k` (fin) o book `(S,T)` con `b = Θ(√((1−C)log m/log log m))` — funciona para
  TODO `C < 1`, banda entera.
- **La inducción**: recursar en `G[T]`, dos bancos (rojo/azul) que anidan; escala buena
  ⟹ corre (RAM) entera; nunca buena ⟹ `hom ≥ banco + 0,5193·log₂m_f`. **Cubre además
  `t → 1`: el gap de GEMELOS se descargaría por el mismo mecanismo** — dejaría de ser
  hipótesis aparte (ni B ni C hacen eso).
- **El precio (el nuevo blanco cuantitativo de esta rama)**: el crossover banco-vs-F
  entrega `δ′ ≈ 0,021` incondicional con `δ = δ*` en las escalas buenas — el banco gana
  a `0,052`/vértice y el terminal pierde a `0,45`/vértice. Palancas: monocromatizar el
  banco (`δ′ → δ`) o componer banco con el terminal-F.
- **Etiqueta: Esquema con cuenta.** ⚠ La afirmación "δ′ ≈ 0,021 incondicional"
  (batiría el 0,5193 de GNNW sin hipótesis) NO se toma como resultado sin su propia
  pasada adversarial — es exactamente el género de claim que la regla del repo obliga a
  gatear. Por probar: DIC-B1 (chequeo de constantes del Lema 8), DIC-B2 (bancos anidan),
  re-entrada de la pila en la escala buena, y la cuenta `δ′(δ,t)` prolija.

---

## El tablero después de las ramas

```
(H̄-final)  ⟸  B.1 + B.2 (espectral)          PRINCIPAL   Probado / Esquema fuerte
            ⟸  dicotomía corregida (C)        RESPALDO    cierra la vara entera;
                                                          residuo ≤ 0,03 en δ* (2 candidatos)
            ⟸  bancos de books (D)            RESERVA 1   cubre banda + GEMELOS; Esquema;
                                                          bonus: δ′ incondicional a gatear
            ⟸  Lema 11-3I (A)                 RESERVA 2   aritmética cierra; prueba 3I por hacer
DRC / incremento de densidad                  MUERTO      adversario explícito (A §1)
Cancelación de signos en H-cola               MUERTO      lema de mismo signo (C §1)
```

**(RAM) queda condicional a las hipótesis de clase de nivel ≤ 2** — `B_spec`, gap de
gemelos, normalización — que el stack carga desde el origen. El frente externo único
pasa a ser la **descarga de la clase para hosts arbitrarios** (el lado AKS/dicotomía),
donde la rama D es candidata a comerse también los gemelos. Ítems operativos que salen
de acá: aplicar la corrección `3^ℓ` a `Hcola_induccion` (hecho hoy), el párrafo DIC-P
con normalización, redactar B.2, y gatear la cuenta incondicional de D.
