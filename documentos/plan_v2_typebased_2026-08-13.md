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
13. **Teorema B′ (condicional a (LLT)+(COR))**: `F ≥ n^{1/2−ε}` a.a.s. Segundo momento:
    NO reparar los Steps 2–3 rotos (flip de arista §4.4, diferencias acotadas §4.5) —
    **reemplazarlos** por el **segundo momento PONDERADO** `X̃ = Σ_S 1_{A_S}/P(A_S)`
    (mata de paso la objeción de pesos de §4.6): `E X̃ = C(M,y)` exacto y
    `E X̃² ≤ (1+o(1))(E X̃)²` con split verificado aritméticamente (14/08):
    - `κ ≤ 1`: independencia exacta, ratio = 1.
    - `2 ≤ κ ≤ y/√(log n)`: hipótesis (COR) `ratio ≤ (1+o(1))e^{Cκ²/y}`; en el rango
      típico `κ ≲ μ·polylog` (`μ = y²/M = n^{1/4−2ε}`) es `κ²/y ≤ n^{−3ε}polylog → 0`;
      la cola hipergeométrica `(eμ/κ)^κ` domina el resto.
    - `κ > y/√(log n)` **INCONDICIONAL** (lema nuevo): anticoncentración de Fourier
      (`sup_t P(ΣBer=t) ≤ C/√(κ p₀(1−p₀))`, 4 líneas) aplicada a las aristas T↔(S'∖T),
      independientes entre vértices ⟹ `P(A∩A') ≤ P(A_S)·y·(C₁/√κ)^{y−κ}`; balance neto
      `−(3ε/2)κ·log n < 0` en TODO el rango, **full overlap incluido** ⟹ el §4.5 de la
      crítica queda resuelto, no esquivado.
    ⟹ Paley–Zygmund da `P(X>0) → 1` directo.
    ⚠ REVISIÓN 14/08: la ruta "Talagrand estilo KSW11" del plan original queda TACHADA:
    `F` NO es edge-Lipschitz con constante O(1), y Azuma por vértices da fluctuación
    `±√n ≫ y`. El ponderado la vuelve innecesaria.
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

## Revisión completa del plan — 2026-08-14 (pedida: "10 veces, todas las fases")

Hallazgos que CAMBIAN el plan (ya incorporados arriba):
1. Ítem 13: Talagrand eliminado (F no es edge-Lipschitz O(1)); reemplazo = ponderado.
2. El lema de traza quedó con constantes EXACTAS: `Σx_i = −2(k−1)/k` (¡libre de λ!),
   `Σx_i² → (1−2λ)²/(λ(1−λ))`, `1+x_min ≥ (λ/(1−λ))(1−2/k)` ⟹
   `F_spec ≤ exp(1 + (1−λ)(1−2λ)²/(4λ³))·(1+o(1))`, AJUSTADO en λ=1/2 (da exactamente e).
3. La reparación de §2.1 es más limpia que "core/outliers": forma por pares
   `g(x) = log(1+x)−x ≤ 0` con los términos lineales anulándose POR SEPARADO en E y E^c
   (`Σ_E w = (d/2)Σy = 0`); los pares malos se DESCARTAN gratis (g ≤ 0), los buenos dan
   la cuadrática con factor (1−δ). El hueco que queda para una prueba alternativa
   completa de Thm A es sólo: (a) localización de ā reteniendo el prefactor,
   (b) la integral de outliers. Gate del ítem 11 se mantiene.
4. La cota trivial `ratio ≤ p₀^{−C(κ,2)}` es INÚTIL en el rango típico (κ ~ μ → ∞):
   (COR) tiene que cubrir el overlap típico; queda claro por qué es hipótesis.
5. Aun con (LLT)+(COR), la CONSTANTE `√(2e)` no sale: vive en los términos de orden y
   (§4.3 de la crítica tiene razón hasta el final). En v2: conjetura, sin ambigüedad.
6. Matiz de la conjetura: la constante por modelo es `c(W)` (p.ej. `√(2e/(1−2α))` en la
   subfamilia DM con α fijo, por la densidad `1/(1−2α)` de tipos en la ventana — el
   mismo factor que en la cota superior); el ínfimo sobre la familia es `√(2e)` (α→0).
   Enunciar la conjetura como `F ≥ (√(2e)−o(1))√n` para todo W + remark del refinamiento.

Checklist de aceptación (las 20 objeciones de la crítica → respuesta en v2):
§2.1 falsa desigualdad puntual → forma por pares (ítem 3 arriba) + remark del C₅.
§2.2 matriz variable → declarado "lo que falta" (a); no se reclama teorema.
§2.3 piso falso → piso probado sólo para ā ≤ 1/2 + lema de complemento.
§2.4 determinante → Prop de traza (uniforme, correcta); la fórmula vieja retirada.
§2.5 outliers → declarado "lo que falta" (b).
§2.6 exactamente-k → remark con la suma geométrica sobre ℓ ≥ k (completa).
§2.7 estado Thm 1.2 → citado a [DM26 v3]; mecanismo como sección sin claim.
§3 (1/(2e) no refutado) → conjetura con evidencia, alineado.
§4.1 LLT faltante → Hipótesis (LLT) explícita + remark de qué se sabe ([MW90] homogéneo).
§4.2 p indefinido / c doble / 1-24 → notación nueva, drift como desigualdad.
§4.3 constante no derivada → dicho textualmente; optimización re-enunciada bien.
§4.4 flip inválido → retirado; (COR) como hipótesis con la explicación de por qué.
§4.5 var no uniforme / log Z = −∞ / full overlap → lema incondicional de overlap grande.
§4.6 (3.3) falsa + pesos → split correcto en 3 rangos + conteo ponderado.
§5 frase L^{−1/2} → forma min(n^{2/3},√(n/L)) con L = cte de Lipschitz MÍNIMA.
§6.1 alcance → corolario condicional restringido a la Def. 1.1 literal.
§6.2 1935 → CGMS (arXiv:2303.09521) + GNNW (arXiv:2407.19026, 3.8^k) citados.
§6.3 numérica no valida → frase de alcance añadida; factor 1.3 declarado como fiteado.
§6.4 notación m/M/c → n ambiente, ventana [c₀,c₀+w], m sólo = kd/2 en §2–3.
(+) Gate NUEVO pre-envío: pasada adversarial propia (checklist enunciado-por-enunciado
    contra el estado del repo + crítica LLM independiente) y OFRECER el borrador a
    Dyson–McKay antes de reemplazar en arXiv. La v1 salió sin este gate; no se repite.

## Gate adversarial EJECUTADO — 2026-08-14

Tres revisores independientes (árbitro §2–3 con enumeración exhaustiva k=6,7 + ataque
hill-climbing + stress de la traza en 214 grafos; árbitro §4 con re-derivación completa +
chequeo numérico de rangos; auditor de las 20 objeciones). Resultado:
- **§2–3: todo CONFIRMADO, cero FATAL, cero GAP.** El atacante numérico rompe la
  desigualdad de v1 al instante y no puede tocar la de v2 (excedente 3.6e−15).
- **§4: 1 GAP real cazado y CORREGIDO — el defecto de PARIDAD en (LLT)**: con
  `t = ⌈μ̄⌉`, si `ty` es impar no hay grafo t-regular y la hipótesis era insatisfacible
  para infinitos n (verificado R(7,3)=R(11,5)=0 por DP exacto). Fix: `t` = menor entero
  ≥ μ̄ con `ty` par. También corregido: absorción explícita de los términos Θ(y) en el
  rango grande; "+1" espurio del drift (los self-terms cancelan por simetría de W).
- **Auditor: 19/20 ADDRESSED**; 5 GAPs aplicados: merge de rangos en la prueba del
  Thm 1.4 (las cotas sumaban 2+o(1)); "unconditionally"→"no correlation input";
  restricción al bulk de la traza en 3 remarks; **datos reales**: el dataset certificado
  es 108/108 en grilla COMPLETA m∈{28..48} (v1 decía 106 y m≤56 — números viejos);
  tabla/figura/texto regenerados desde `transicion_heterogeneidad.json` (media 1.295,
  por-instancia [1.08,1.65], √(2em)∈[0.76,1.10]; la anécdota m=48: 16→14 SÍ se sostiene);
  caveat de censura resuelto de raíz (grilla completa, cero timeouts).
- Recompilada: 13 págs, cero errores. Falta: OK de Ariel + (ofrecida) lectura de D–M →
  reemplazo v2 en arXiv → commit+push (incluye gist_108 ya commiteado antes).
