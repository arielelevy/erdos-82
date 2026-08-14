# Plan v2 del paper type-based — 2026-08-13

> Estado global: ver `estado_2026-08-09.md`. Esta nota declara sólo su propio estado:
> **PLAN, nada ejecutado.** Contexto: crítica de Dyson–McKay (PDF del 12/08, verificada
> punto por punto — los dos contraejemplos numéricos son correctos) + su v3
> (arXiv:2604.08215v3, anunciada 13/08) que prueba `N_{≥k} ≥ ((2e)^{-1}−o(1))k²` por tipos
> logísticos `p_ij = σ(X_i+X_j)`, sin cota inferior, sin claim de optimalidad y sin citarnos.
> Brendan dejó explícitamente la dirección inversa: *"that nice idea was entirely yours"*.

## Versionado (respuesta a la duda)

- Lo que se cita: **su v3** (`arXiv:2604.08215v3`).
- Lo nuestro: si el envío `submit/7926821` **ya se anunció**, el reemplazo será **v2 de
  nuestro envío**; si sigue en cola, se reemplazan los archivos y sigue siendo v1.
  **Verificar el estado del envío es lo primero (D0).**

## Principio rector

Lo que la comunidad ya sabe manda la moderación (mail de Brendan, dicho dos veces):
1. Sólo importa la tasa `√n`, no la constante → el titular no puede ser la constante.
2. Nadie espera que una cota de grafos aleatorios esté cerca del valor real de `f(n)` →
   el Corolario C se presenta como **cierre de la familia de la Def. 1.1**, no como
   "barrera" dramática. Confirma una expectativa; no la desafía.
3. Lo que queda nuestro y libre: **la dirección inversa** (optimalidad dentro de la
   familia) — reposicionar el paper alrededor de eso.

## D0 — Decisiones previas (Ariel)

- [ ] Estado de `submit/7926821` (¿anunciado?): define v2 vs reemplazo silencioso.
- [ ] Forma del paper. **Recomendada**: centro = dirección inversa (Teorema B′ condicional
      + Conjetura de constante + evidencia numérica), con la cadena del determinante
      reparada como *prueba alternativa* de [DM v3, Thm 1.1]. Alternativa: reparación
      total manteniendo la estructura v1 (no recomendada: el titular ya es de ellos).
- [ ] Mail de respuesta a Brendan (corto, agradece la crítica, anuncia v2 moderada).
      **Resumen previo a Ariel antes de enviar** (regla del repo).

## Fase 1 — Lo valioso que YA TENEMOS (entra sí o sí)

1. **Lema de traza para el determinante** (reemplaza la fórmula `F_spec` FALSA — crítica
   §2.3/2.4, confirmada: `2K̄_{r,r}` da corrección 4.53 vs cota declarada 3, incluso en
   `λ=1/4`). Derivado el 13/08 (conversación Claude): con `q_i/I = 1+x_i`,
   `Σx_i = −(1−2λ)/(1−λ) = O(1)` y `Σx_i² = (1−2λ)²/(λ(1−λ)) = O(1)` (vía `Σμ_i = −d`,
   `Σμ_i² = d(k−d)` en `1⊥`), y la desigualdad `−log(1+x) ≤ −x + x²/(2(1+x_min)²)` para
   `x ≥ x_min > −1` ⟹ **`F_spec ≤ e^{O_α(1)}` uniforme en `H` y `k`**. Control contra el
   contraejemplo de la crítica: cota `e^{3.33} ≈ 28 ≥ 4.53` ✓. ~1 página.
   Etiqueta: **derivado, falta redacción formal**.
2. **Positividad `Q_H ≻ 0`** por suma de pesos positivos × `w_ij²` (argumento que la
   propia crítica regala en §2.3 — reconocerlo en agradecimientos).
3. **Reducción por complemento a `λ ≤ 1/2`** (el modelo es invariante bajo
   `x → 1−x` + complementación) + ahí el piso `(k−2)/(8(1−ā)²)` es EXACTO
   (coeficiente de `μ_i ≥ 0`, `μ_min ≥ −d`).
4. **Suma sobre `ℓ ≥ k`** (crítica §2.6): si `n ≤ Ck²` entonces `n ≤ Cℓ²` ∀`ℓ ≥ k`,
   suma geométrica. Una línea.
5. **1935 → CGMS** (`R(k,k) ≤ (4−η)^k`, arXiv:2303.09521): el repo ya llevaba el piso
   GNNW 0.5192 — el paper contradecía al propio repo.
6. **Crossover en `L`**: reemplazar la frase falsa `F ≥ cL^{−1/2}√n` por
   `F ≥ c·min(n^{2/3}, √(n/L))` con `L` = constante de Lipschitz MÍNIMA (coincide con la
   predicción propia de §5.2).
7. **Notación**: `m` ambiente → `n`; ventana `[c₀, c₀+w]`; coeficiente de drift → otra
   letra; **definir `p` local**. (Crítica §4.2, §6.4.)
8. **Commitear los JSON de los 106 certificados** (regla ya pagada: el dataset se perdió
   una vez).

## Fase 2 — Teorema A como prueba alternativa (gate prefijado)

9. Reestructurar Prop 3.6: integrar sobre el core con `(1−O(δ))Q` (el cúbico es
   `≤ O(δ)`× la cuadrática — Prop 3.11 core), y outliers con integral/covering REAL,
   no la heurística de entropía. (Crítica §2.1 + §2.5.) ~1–2 págs.
10. Localización conjunta en `ā` (crítica §2.2): mantener el prefactor
    `ā^m(1−ā)^{K−m}` SIN maximizar, localizar `|ā−λ| ≤ C log k/k` (curvatura `Θ(K)`),
    y determinante uniforme ahí: `q_i(ā) = q_i(λ)(1+O(log k/k))` ⟹ factor `e^{O(log k)}`
    = poly(k). ~1 pág.
11. **Gate prefijado**: si 9–10 cierran → "Theorem A (alternative proof of [DM26 v3,
    Thm 1.1])". Si no cierran en el plazo que fije Ariel → se cita v3 a secas y la cadena
    queda como Remark del mecanismo local. **No se publica a medio camino.**

## Fase 3 — El centro nuevo: la dirección inversa, moderada

12. **Hipótesis (LCLT)** enunciada con precisión: teorema local para el vector de grados,
    inhomogéneo, uniforme, **dimensión `y−1` CRECIENTE**, como cota inferior.
    ⚠ Es MÁS fuerte que el (P1-EQ) del repo (dimensión constante). No mezclar etiquetas.
    Ruta candidata (Abierto): en la ventana el modelo es casi homogéneo (variación
    `≤ Lw → 0`) ⟹ perturbar la LCLT homogénea de McKay–Wormald / Liebenau–Wormald.
13. **Teorema B′ (condicional a LCLT)**: `F ≥ m^{1/2−ε}` a.a.s. Segundo momento: NO
    reparar los Steps 2–3 rotos (flip de arista §4.4, diferencias acotadas §4.5) —
    **reemplazarlos**: segundo momento débil `E[X²] ≤ e^{o(y)}(E[X])²` (split en 3 rangos
    de `κ`; el full-overlap cierra solo: exponente por vértice `−(3/2)ε·log m`) +
    boosting por concentración (`F` es 1-Lipschitz y certificable por `y` vértices ⟹
    Talagrand), al estilo KSW11.
14. **Conjetura (constante)**: `√(2e)` se alcanza y es óptima en la familia de la
    Def. 1.1. Evidencia declarada como evidencia: (a) dos derivaciones independientes dan
    la misma constante (logística de DM v3 + primer momento propio); (b) 106 puntos
    certificados, ratios 0.86–1.14 contra `√(2em)` en `h ≥ 0.25`; (c) predicción sin
    parámetros `min(m^{2/3}, √(m/h))` estable a través del crossover.
15. **Corolario reescrito** al alcance exacto de la Def. 1.1 (kernels Lipschitz en
    `[p₀,1−p₀]`, tipos unidimensionales uniformes) — sin "todo lo type-based".
16. La discusión KSSS/dicotomía aritmética (§5.3 actual) **se queda**: es programa, está
    bien etiquetada, y es la conexión con el problema real.

## Fase 4 — Envoltorio

17. Título/abstract nuevos centrados en la dirección inversa; propuesta a discutir.
18. Agradecimientos: crítica detallada de Dyson–McKay; mantener declaración de IA.
19. Mail a Brendan (D0) — con resumen previo a Ariel.

## Qué NO entra

Nada del programa (RAM)/`log n` (P1-puro, Ψ-q, (TD)): otro objeto, otro paper. Sólo la
Remark de que la LCLT que falta acá es pariente (más fuerte) del mismo cuello (P1-EQ).
