# Encargo 119 · Literatura posterior a 2023 sobre regulares inducidos: ¿hay una tasa publicada?

Procedencia: un agente (Fable 5.2), sin gate. Segunda sesión (la primera se cortó por límite de uso).
Marcas: **[L]** leído en la fuente por este frente, por medio de un lector de páginas que devuelve el texto (cuando la
página no es de licencia abierta, el lector parafrasea y cita fragmentos cortos: lo indico); **[R]** sólo resumen de un
buscador; **[10]** leído por el frente 10 (`review/enjambre/10_antecedentes.md`), no releído acá; **[X]** no se pudo leer.

## Respuesta corta

**No encontré ningún trabajo de 2023 en adelante con una tasa explícita por encima de `log n` para `F(n)`, ni una cota
inferior polinomial para el regular exacto en una clase determinista de grafos.** Es ausencia en lo buscado (PARCIAL),
no inexistencia. Lo único con potencia de `n` es (a) para *casi* regulares y (b) para modelos aleatorios.

## Qué queda probado (enunciado leído en la fuente)

1. **`formal-conjectures`, `FormalConjectures/ErdosProblems/82.lean`, rama main** (archivo completo leído el 24/12,
   1984 caracteres). **[L]** PROBADO que el archivo dice:
   - `theorem erdos_82 : Tendsto (fun n => F n / Real.log n) atTop atTop := by sorry`, con atributo
     `@[category research open, AMS 5]`.
   - `erdos_82.variants.F_upper_bound : (fun n => (F n : ℝ)) =O[atTop] (fun n => Real.sqrt n * (Real.log n) ^ (3/4 : ℝ))`,
     `research solved`, con `formal_proof using lean4` hacia un registro externo
     (`palomar-registry.org`, entrada `PALOMAR-2026-12-19-000137`), y `sorry` en el archivo.
   - No menciona a Howe y otros ni a `conjectures.io`. Coincide con [10]. **Ninguna tasa.**
   - Novedad frente a [10]: el enlace de la variante del techo es a ese registro, fechado 19/12/2026 (no abierto acá).
2. **Charroin, repositorio `spectral-aks-constant-exponent`, README** (12/2026, un commit; ~37.900 caracteres,
   sin truncar). **[L, parafraseado por el lector, con fragmentos textuales]**
   - Sobre #82 dice que el resultado de Howe, Huffman, Kohlmeyer y Kruer (*Induced regular subgraphs of superlogarithmic
     order*, 12/12/2026, `Erdos82.erdos_82` en `conjectures.io`) es «kernel-verified» en Lean 4 y
     «strictly qualitative, no explicit quantitative rate», y que deja abierta toda cota explícita, con los ejemplos
     «(log n)^{1+δ}» y «n^c». **No da URL** del trabajo ni de la declaración Lean. Es fuente secundaria sobre Howe.
   - Sus teoremas propios son todos para **casi regulares** (`Δ(H) ≤ (1+ε)δ(H)`) bajo hipótesis **espectral**:
     p. ej. Teor. 1(2c): para `β, ε ∈ (0,1]`, `δ' > 0` y `n ≥ n₁(ε,δ')`, `λ_max(P_n A P_n) ≤ n^{1−β}` implica
     `f(G,1+ε) ≥ n^{min(β,1/2)−δ'}`; Teor. 1(1a): con densidad `≥ p` y cotas explícitas sobre `Λ` y `p²n`,
     `f⁺(G,1+ε) > ε/(92 ln(40/ε))·p²n`; Teor. 3(1): bajo `λ_{r+1}(A) ≤ n^{1−β}`,
     `f(G,1+ε) ≥ n^{min(2β/(r+2), 1/2 − rβ/(2(r+2))) − δ'}`. Dice estar formalizado en Lean 4 (18.568 líneas, sin
     `sorry`); **no lo compilé ni leí el PDF**. *Roza:* potencia de `n` en una clase (espectral), pero **no para `ε = 0`**.
     Técnica según el README: control de varianza de grados bajo cota de autovalores (no leí las pruebas).
3. **`CBK47/MathSpark`, README** (testigos de octubre de 2026). **[L, parafraseado]** Cotas finitas para
   `G(k)` = menor `m` tal que todo grafo de `m` vértices tiene un inducido regular de al menos `k` vértices:
   `G(7) ≥ 32`, `G(8) ≥ 37` (Lean), `G(9) ≥ 51`, `G(10) ≥ 55`, …, `G(18) ≥ 159` (Lean), y 94 testigos para
   `19 ≤ k ≤ 127`. Declara no tener revisión por pares. **Es el lado del techo, en casos finitos; ninguna tasa.**
   Técnica: búsqueda de testigos y verificación exacta (CP-SAT, *branch and bound*, Lean). No figuraba en [10].

4. **Registro `palomar-registry.org`, entrada `PALOMAR-2026-12-19-000137`** (JSON de la API de datos del sitio). **[L,
   resumen parafraseado]** Título: «Some graphs have no large regular induced subgraph (Erdős Problem 82, upper
   bound)»; autor «nyapicom»; publicada el 19/12/2026; prueba formal de `F(n) = O(√n (log n)^{3/4})` (AKS, Teor. 1.4
   de arXiv:0710.2106), teorema `Erdos82Regular.erdos_82_F_upper_bound`, repositorio `nyapicom/erdos82-regular-induced`.
   **Es el techo, no una tasa inferior.** La búsqueda `erdos_82` en ese registro no devuelve ninguna entrada para el
   enunciado principal.
5. **Dyson y McKay**, arXiv:2604.08215, página del resumen. **[L]** v3 del 13/08/2026. Resumen textual: «In this paper
   we provide exact values for $k\le 5$ and lower bounds for $k=6$ and $k=7$. We also improve the general lower bound
   of Alon, Krivelevich and Sudakov». Cota inferior de `N_{≥k}`, o sea techo de `F(n)`. Ninguna tasa inferior.

## Qué no

- **Howe, Huffman, Kohlmeyer y Kruer** (12/12/2026): **[X]** el original. Dos búsquedas extendidas (título exacto;
  título + «Hexagon») no lo devuelven; sólo páginas de terceros. Intentos de lectura directa:
  - `conjectures.io`: HTTP 522 dos veces (igual que en [10]).
  - `hexagonmath.org` (servidor de preprints donde los mismos cuatro autores tienen otros trabajos, p. ej.
    `2611.00584v1`, leído, sobre el problema 1171). **El buscador del sitio, con `Induced regular subgraphs`, da cero
    resultados**; con `superlogarithmic` da uno solo, `2611.00314v1`, de los mismos autores y sobre separación de
    palabras (12/11/2026). La página de colaborador de uno de los autores lista 7 trabajos, todos de noviembre; la
    de otro muestra como más reciente uno del 21/11 (vino truncada). Del listado de diciembre (30 páginas, sin
    fechas) se leyeron la 1, 5, 10 y 15, sin coincidencias. PARCIAL: el trabajo **no aparece en Hexagon por su
    buscador** al 24/12; no sé qué indexa ese buscador, así que no es prueba de ausencia.
  - Que es cualitativo lo sostienen sólo los README de Charroin [L] y la recompilación del propio repo (cabecera de
    `AGENTS.md`). PARCIAL.
- **`erdosproblems.com/82` y su foro:** **[X]**, HTTP 403 en las dos páginas (igual que en [10]). Sigue siendo el hueco
  principal: ahí se anunciaría una tasa.
- **Dyson–McKay**, constante del techo `(√(2e)+o(1))√n`: [10]; acá sólo se leyó el resumen (punto 5).
- **arXiv:2608.08169**: [R] dice que ese trabajo da como mejor cota inferior conocida `(0,519…)log₂ n` (Ramsey mejorado).
- **Ramos–Hulak–de Queiroz**, arXiv:2604.23882 (*Pair-Trace Absorption Certificates…*): [10], condicional.
- **Clases deterministas, 2023+:** dos búsquedas (una extendida) no devolvieron nada sobre cografos, grafos Ramsey,
  densos o `H`-free con inducido regular **exacto** polinomial. Lo devuelto es anterior a 2023 (KSW, Evans,
  Bamberg–Bishnoi–Royle, Caro–Yuster) o de otro tema (2307.08361 y 2310.18452, *degree-boundedness*; 2412.14784,
  inducidos de **grado acotado** en planares). ABIERTO/no encontrado.

## Primer paso que falla o falta

Leer el original de Howe y otros y la página de `erdosproblems.com/82`. Sin eso, «no hay tasa publicada» descansa en
una fuente secundaria (Charroin) más la ausencia en buscadores.

## Siguiente paso concreto

1. Reintentar `conjectures.io` (el 522 trae `Retry-After`): es el único lugar que la fuente secundaria nombra para el
   original. En Hexagon ya se buscó por título y por autor.
2. `erdosproblems.com/82` necesita un navegador o una copia guardada: el lector automático recibe 403.
3. Si aparece el original: leer el enunciado y si trae sección de problemas abiertos con tasa; cotejar con la lectura
   candidata de L (`review/2026-12-23/`).

ESTADO: PARCIAL — cinco fuentes leídas (82.lean, README espectral, MathSpark, registro del techo, resumen de Dyson–McKay) y ninguna da tasa ni potencia para el regular exacto; el original de Howe y otros y erdosproblems.com no se pudieron leer.
