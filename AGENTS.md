# AGENTS.md — Erdős #82 (operativo)

> **#82, 23/12 (objetivo `2f665948`): HAY PRUEBA FORMAL AJENA Y COMPILA. Manda sobre todo «#82 abierto» de más abajo.**
> `F(n)/log n → ∞`, de Howe, Huffman, Kohlmeyer y Kruer. Recompilada en erdos4 (Lean 4.36.0): sólo `propext`,
> `Classical.choice` y `Quot.sound`; enunciado cotejado con `formal-conjectures`. Informes: `review/2026-12-23/` (A–L y N).
> - **Límites:** es un port público, no el original. Sin artículo ni revisión por pares. Gate de un agente (Fable 5.2,
>   recompilación propia desde un clon fresco): pasa. Ver `review/2026-12-23/GATE_coordinadora.md`.
> - **Es cualitativa:** no da tasa. Siguen abiertos una tasa explícita y `F(n) ≥ n^c`. El techo `O(√n)` no cambia.
>   Lectura candidata, no teorema (L, contrastada con el código): daría `F(n) ≥ c·log n·(log₇ n)^{1/5}/(log₈ n)^{6/5}`,
>   con `log_k` el logaritmo iterado `k` veces y `c` sin calcular; cuello en `CBS.tilt_window`. Gate de un agente
>   (`GATE_L.md`): pasan los exponentes; **no se decidió** que ningún umbral sin leer supere `exp₇`.
>   La ola 2, que iba a decidirlo, quedó **PARCIAL** (`review/factory/2f665948b081-ola-2-a.md`): hay listado de
>   apariciones y falta la tabla `M_umbrales.md`. Decisión del 23/12: no completarla ni pasarla a otro modelo.
>   **Enjambre del 24/12 en `erdos4`** (`review/enjambre/`, 19 frentes, todos terminados): dos recortes de la prueba
>   de Howe **compilan** (Lean 4.36.0, tres axiomas habituales) y llegan al teorema final: `choose_sparse` con
>   testigo logarítmico (02; gate 15) y extracción simultánea de los cuatro bloques (03, `Flat03.lean`; gate 14, con
>   mutaciones). **Cada gate es de un agente, del otro modelo.** Con los dos, la lectura bajaría de `exp₇` a `exp₄`
>   (informe 16, tabla línea por línea): **lectura candidata, no teorema**, con las salvedades de `GATE_L.md`.
>   Cuellos en `exp₄`: `tilt_window`, `prior_density` (Part013:235) y `pattern_uniform` (Part008:1339). El recorte
>   de 01 (`b = b(C)`) compila como lema local (gate 19) y no baja nada sumado a los otros. ⛔ «piso `exp₃`» de L y
>   la última fila de la tabla de 04. ⛔ La barrera `O(log² n)` «de la arquitectura» (05): el gate 17 la deja en
>   teoremas sobre `HasSample`; `rowbound` es un artefacto. Techo (13; gate 18): no hay construcción con
>   `F = o(√n)`, sólo una barrera «módulo N». 04, 06 y 07 tuvieron gate el
>   25/12 (abajo). **Abierto:** que ningún `∀ᶠ` supere `exp₄`; calcular `c`. Tabla de etiquetas
>   aceptadas y lista de abiertos: `review/enjambre/LEEME.md`.
>   **Tandas 3 a 8 (25/12, objetivo `17442acd`, 150 frentes más; `review/enjambre/TANDAS_3_A_8.md`):** los 249 `∀ᶠ`
>   se leyeron dos veces por rango, con modelos distintos, y **ningún lector halló una fila sobre `exp₄`** con 02 y
>   03; sigue siendo **lectura, no teorema** (el Lean no expone `N(C)`; gate 170, un agente no ciego: pasa como lectura). Gates de un agente: 07 pasa en sus cinco
>   puntos (36); 04 y 05 quedan PARCIAL (34, 37) y 06 con tres enunciados falsos (35). ⛔ «hace falta otra
>   arquitectura» de 05. `Tres.lean` (recortes 01, 02 y 03 juntos) y el recorte de `prior_density` (40) **compilan**
>   y pasan gate (167, 169); que 40 baje el umbral a `exp₃` es lectura. ⛔ Sacar el cuello de `pattern_uniform`
>   cambiando `senders` o el 27 (39; gate 168). **Sin gate, PARCIAL:** los umbrales explícitos en Lean (49–57,
>   106–115), `c = 10⁻⁶` candidata (67). **Ola 2 (171 y 172, un agente, no ciego, sin compilar):** 40 y 65
>   cotejados, `1/ξ` queda polinomial en `D/σ`, y la cota exponencial de 65 vale sólo para la cadena con `cap_decay`; 68 pasa
>   salvo su segundo orden; en 69 quedan tres puntos sin decidir. **Ola 3 (173 y 174, un agente, no ciego):** 61 pasa en su §2; 60 y 67
>   quedan PARCIAL (⛔ «toda ventana polilogarítmica fuerza `exp₄`» sin la altura de `1/η`). Líneas 3 y 4 cerradas en PARCIAL: los
>   tres cuellos siguen y ninguna de las 17 rutas hacia `n^c` avanzó (2 REFUTADO, 3 CORTADO, 12 PARCIAL).
>   **Cierre de la lectura (25/12):** la coordinadora leyó enteros los 150 informes de las tandas 3 a 8
>   (`review/enjambre/LECTURA_coordinadora.md`); ningún cuerpo contradice su línea de estado. Qué resultado vale, con
>   qué evidencia y dónde quedó aplicado: `review/enjambre/APLICADO.md`. Dónde está cada dato: `review/enjambre/DATOS.md`.
>   Los informes 130–166 son un mapa de los 37 archivos de la prueba (lectura de un agente por archivo). **Compilan sin
>   gate y sin integrar, PARCIAL:** lemas locales de 131, 135, 137, 139, 141 y 159; la constante de Marton `32·m³` (153)
>   y `30·m³+1` (155) en lugar de `64·m³`; y las constantes del potencial de 163, que llegan a `Bounty.target`. Ninguno
>   baja una altura. El exponente `1/5` de la tasa candidata viene de `1/α_q ≍ q³`: moverlo pide un Marton con mejor
>   dependencia en `q`. No citar las constantes «de la literatura» que dan 151 y 156: son de memoria.
>   **Paper A:** ⛔ la hipótesis (i) de `thm:reduction` es **falsa** para todo `(ρ,θ) ∈ (0,1)²` y el Problema (P) tiene
>   respuesta **no**. Testigo elemental para `ρ > ½`: `H_r(K_1)`, ya con `H_2(K_1)` de 8 vértices; para `ρ ≤ ½`, grafo
>   aleatorio de spread 2 (72), dado McKay 2011 Thm 3. Revisión ciega de un agente de otro modelo (Opus 5.6) y control
>   exhaustivo de la coordinadora: `review/2026-12-25/REVISION_paperA_hipotesis_i.md`. ⛔ «`r* = ¾`» y «`r* ≥ 0,70`» de
>   §5.1: `H_{m/4}(K_1)` retiene exactamente `½` en los siete órdenes de la tabla; la búsqueda no lo encontró.
>   `thm:reduction`, `cor:weak` y `thm:ceiling` son implicaciones válidas y vacías; `thm:band`, `thm:types` (condicional)
>   y (Q) no dependen de (i). `paper/unificado/` repite el enunciado. **Ariel decidió el 25/12 reescribirlo** alrededor
>   del resultado negativo (opción A de `review/2026-12-25/PROPUESTA_cambio_paperA.md`; reescrito y compilado el 25/12,
>   `INFORME_paperA.md`).
>   **Gate del texto nuevo, de un agente de otro modelo (Fable 5.2, 25/12; `review/2026-12-25/GATE_paperA.md`):** la parte
>   negativa pasa como lectura. ⛔ **La §4.3 no pasa:** el Lema 4.5 (`lem:window`), supuesto, es **falso** para `q ≠ ½`
>   (testigo `p ≡ q ± w/2`; la coordinadora rehízo la cuenta), así que `thm:types` (`m^{2/5−o(1)}`) queda condicional a un
>   supuesto falso; su frase «`m^{2/3−o(1)}` unconditionally» no tiene prueba y el segundo momento del esquema no cierra.
>   No citar `thm:types`. **Corregido el 25/12 en los dos manuscritos** (`INFORME_correccion_paperA.md`): la §4.3 ya no supone
>   lemas y cita como ajeno al texto el Teor. 1.4 de la v3 (`c√m`, sin publicar, prioridad de Charroin); ninguna cota de `F`
>   sale ya del paso de banda. Diff leído por la coordinadora; revisión de Fable 5.2 (un agente): pasa (`REVISION_correccion_paperA.md`).
>   De sus seis arreglos de redacción, la coordinadora aplicó los cinco primeros con el OK de Ariel (§12). Pendiente aparte: 121 ve `n^δ` donde el repo cita `1/5` fijo en
>   Bukh–Sudakov (hay que abrir el PDF).
> - **Antecedentes** (`review/nube/ANTECEDENTES.md`, un agente): el paso 2 de R se deduciría de Alon–Linial–Meshulam
>   1991, Prop. 4.1 (**fuente sin leer acá**), y un caso de K1 lo cubriría Isaev–McKay 2025 (arXiv:2508.18731): la v3
>   lo cita como relacionado, sin comprobarlo; K no lo cita. Las otras citas propuestas, **sin aplicar**: `review/nube/CITAS_PROPUESTAS.md`.
>   El frente 10 del enjambre dice además que N2 y la forma de N1 están en un borrador público ajeno (sin cotejar).
> - **Q₀ probada** como corolario (`Q0.lean`). El filtro Q₀ ⇒ #82 queda sin objeto; TR no se probó.
> - Los corolarios «si `F ≤ K log n`…» con `K` fijo son vacuos para `n` grande. E₁, (P) y B₂ valen en forma cuantitativa.
> - **Hipótesis 4.1 de la v2:** probada (H), con gate de un agente; usa Barvinok–Hartigan, Teor. 1.4, cotejado con
>   el texto. **4.3:** probada (I + K, LLT de una copia para `K_y − E_I` sobre Isaev–McKay 4.4), con gate de un
>   agente por lectura. El Teor. 1.4 de la v2 queda sin hipótesis. **No sale del repo sin gate multiagente.**
>   Segundo gate, de sesiones en la nube sobre `2bd65b8`: H y K1 pasan (`review/nube/GATE2_H_K1.md`) y 4.3 pasa
>   con H y K1 supuestas (`review/nube/GATE2_4_3.md`). Cada uno es de un agente y vio los «pasa» de las cabeceras,
>   no los gates. Todo es asintótico: K1 no se puede invocar a tamaños de cómputo. El multiagente no se da por cumplido.
> - **Solapamiento lineal (N):** 4.3 vale hasta `κ ≤ c₀y` y da `F(G) ≥ c√n` a.a.s. en el modelo aleatorio, con
>   `c` sin calcular. Gate de un agente (`GATE_N.md`): pasa. Charroin ya reclama ese orden en su borrador: no
>   presentarlo como novedad. No dice nada de `f(n)`. **No sale del repo sin gate multiagente.**
>   Las ventanas disjuntas también son suyas. N ya está en `v3_propuesta.tex` (`GATE_v3.md`, un agente: pasa).
>   **Manuscrito v3 entero y compilado el 25/12:** `paper/v3/main.tex` (22 pp; `review/2026-12-25/INFORME_v3.md`). Lo releyó
>   sólo quien lo integró. **Gate del manuscrito, de un agente de otro modelo (Fable 5.2, 25/12):** pasa como lectura, sin
>   bloqueantes ni graves (`review/2026-12-25/GATE_manuscrito_v3.md`); los menores están aplicados (`INFORME_menores_v3.md`). No reemplaza el multiagente.
>   Su material nuevo, apéndice incluido, **no tiene revisión a mano**, y el texto lo dice.
>   Segundo gate de N, de una sesión en la nube (`review/nube/GATE2_N.md`): pasa con H y K1 supuestas, y la v3
>   enuncia lo mismo que N. **Aplicado en la v3 el 25/12:** la salvedad de que la 4.3 se prueba con `K₀` donde la v2
>   pedía `1+o(1)` (resumen e introducción; informe 123 §3), y la nota de que la forma de la Prop. 4.3 tampoco es nueva
>   frente al borrador de Charroin (118). Estado y pendientes de la v3: `paper/v3/LEEME.md`. `c` es vacua a todo `n` accesible.
> - Ramas R y V (`c540774b`, ola 2): los dos primeros lemas están **probados, con gate de un agente**
>   (`review/2026-12-23/ramas_RV/GATE_RV.md`). R: diversidad + Fourier. V: reducción a E₁. Bajo `F ≤ K log n` las
>   dos son vacuas para `n` grande, y ninguna acerca una tasa. Ariel aceptó la ola el 23/12 con un desvío: un solo
>   frente (Sonnet 5.6) hizo R y V, sin el reparto de modelos pedido ni adversario cruzado.
>
> **CAMINOS NUEVOS (14/12, objetivo `c540774b`, modo investigación): olas 0–2 cerradas.**
> Leer `documentos/caminos_nuevos_2026-12-14.md`. Todo es en papel. Cada gate es de **un agente**: otra sesión del
> mismo modelo que la autora, que ya había leído B₂ antes de revisarla.
> - **B₂ débil, caso simétrico:** `h = Ω(n²)`. Constante 16384 según la autora y 10240 según el gate.
> - **E₁:** lejanía modular.
> - **(P):** primo `n^{1−o(1)}` robusto a `o(n²)` ediciones.
> - La parte cualitativa de E₁ y (P) sale de Bukh–Sudakov y NST, sin novedad atribuida.
> - Parciales, sin gate: A₁, F₀ y D₁.
> - ⛔ **Refutados los tres primeros lemas del objetivo**, con gate de un agente (`GATE_A0_B0_C0_T_P.md`, 23/12): A₀
>   (cruces constantes con `D ≤ q`), B₀ (`B` asimétrica, `h = Θ(n²/log n)`) y C₀ (circulantes primos con `r ≤ 2^√(log p)`
>   tramos: el mínimo de `log hom` es `Θ(√log p·log log p)`, sin `p^δ`). Aparte, cayó el lema CL. Ninguno refuta #82 ni Q₀.
> - Lo que faltaba para #82 por esta vía: F grande en grafos primos lejos de toda estructura modular.
> - Olas 3–4 (`review/2026-12-14/caminos/`): caminos T y P **CORTADOS** con sus lemas probados;
>   gate de un agente en ese mismo informe. Las ramas R y V están en la cabecera.
>
> **RONDA 13/11 (olas 4–5 en Factory) — CERRADA. #82 igual de abierto.** Leer primero
> `documentos/objetivo_2026-11-13/OBJETIVO.md` (diagnóstico de la pared `k`-local y el
> **siguiente objetivo**: A = lado superior de Q por enumeración de tres factores; B = **Q₀**,
> «regular menos un vértice», caso mínimo que reemplaza a TC-2; C = Ramsey con bloques y suma
> cero). Informes: `documentos/factory_2026-11-13/{P,G,S,GA,GB}/`. Lo que cambia:
> ⛔ «bajo Q, TC-2 es vacío porque `h₁ ≥ m/2`» (cuenta de la coordinadora): `h₁ ≥ m/2` está sólo
> medido a `n ≤ 11`; ⛔ P9 como estaba escrito (testigo GA: `h₁ ≥ m−1`); ⛔ «el gadget no puede
> ser sustitución»: N1 sólo vale con cociente regular (GB). (LOC) estaba mal planteada: hace
> falta en todo `k ∈ [m^β, m]` y secuencia balanceada. Medido y reproducido: las familias de
> spread 1–2 no se separan de `G(m,½)`; el buscador no reencuentra `Q_t` (dos instrumentos).
> **No medir más `F`/`h₁` a `m ≤ 64`.** Gates del 13/11: de un agente, subagentes nuevos.
> VM: SSH sólo desde las IPs de la regla `ssh-coordinadora`; sin SSH, `az vm run-command`.
>
> **OBJETIVO 13/11, ola 1 (Camino A) — entregada; gate G de un agente el 10/12 (0 graves en el teorema).**
> `documentos/objetivo_2026-11-13/A/INFORME.md`:
> el uniforme con grados de spread ≤ 2, no constante y densidad constante tiene `F < m^{2/3+δ}` w.h.p.
> (**probado módulo gate de un agente**; Corolario A-h₁ con el arreglo G-A1; cubre todo `k ∈ [m^{2/3+δ}, m]`). La ruta de tres factores tenía un hueco
> de literatura (factor bipartito denso y desbalanceado: ninguna enumeración lo cubre); se reemplazó por dos
> lemas elementales a precisión `e^{O(k)}`. No cubre: `rm1` tal como se generó, `q → 0`, `k < m^{2/3}`,
> primalidad. Es techo de Q, no acerca la cota inferior de #82. Las correcciones de INFORME A §5 están todas
> aplicadas (§5.1, 5.2, 5.4 y 5.6 el 10/12, citando G-A1).
>
> **OBJETIVO 13/11, ola 2 (Camino B, Q₀) — entregada; gate G de un agente el 10/12: B1–B7 y FILTRO_2
> correctos; el censo sigue sin gate (PENDIENTE-VM).** `documentos/objetivo_2026-11-13/B/`
> (`INFORME.md`, `TABLAS.md`, `FILTRO_2.md`). **Filtro NO decidido**: #82 ⇒ Q₀ es inmediato; Q₀ ⇒ #82 sigue
> abierto y equivale a una transferencia de colas (TR). ⛔ «Q₀ es escalón genuino» no se puede probar sin
> refutar #82: la alternativa de OBJETIVO §3.2 estaba mal planteada (corregida ahí). Excluido: doble
> complementario, plantillas homogéneas, inmersiones Sidon/Cayley, condicionar el logístico de Dyson–McKay
> (da el uniforme). Hueco exacto: en el cruce de dos copias de `G` con márgenes prescritos, controlar los
> rectángulos que cancelan grados. Candidatas: SRG `F(R−v) ≥ (m−1)/2`; Cayley abeliano de orden compuesto
> `≥ √m`; `q(m) ≤ m^{2/3+o(1)}` condicionada al Teorema A (sin brecha de exponentes probada contra `√n`).
> Censo exacto del autor: todos los regulares de orden ≤ 14 y circulantes de orden primo ≤ 31; `q(13)=q(14)=5`;
> primer circulante primo con `F(R−v) < (p−1)/2`: `p = 19`, `±{2,4,5}`, 8 < 9. La pregunta original de §3.2
> (razón < ½) era trivial desde `C₅`. M2 queda cumplido en el censo, no en la decisión del filtro.
>
> **OBJETIVO 13/11, ola 3 (Camino C, ZS) — entregada; gate G de un agente el 10/12: ENTIERRO de (DIC)
> sólo en `s = 2`, con familia infinita; con `s` creciente, sin testigo (G-C1).**
> `documentos/objetivo_2026-11-13/C/INFORME.md`. ⛔ La dicotomía exacta conteo/paridad de (ZS) es falsa
> (testigos W5/W6, 16 trazas en dimensión 5, y host 12-regular de 26 vértices; dos cálculos en la VM).
> ⛔ El peldaño `s = 2` con cruce `c = 1` es infinito para `t ≥ 2`. Alon–Berman no elige la cardinalidad
> del átomo y sus cotas no son subexponenciales en `D`. NO entierra toda estrategia de bloques ni afirma
> equivalencia con el lema abierto de (RAM): la formulación falla antes de ese puente. OBJETIVO §3.3
> corregido.
>
> **OBJETIVO 13/11, ola 4 (gate) — aceptada el 10/12** (`2d7dd9a`; `documentos/objetivo_2026-11-13/G/INFORME.md`).
> Gate de un agente (Sonnet, distinto de los autores): 0 bloqueantes, 2 graves con arreglo (G-A1, G-C1),
> 8 menores. Objetivo de Lienzo `0708e800e074b94cda28487c`, retomado por Factory el 10/12 tras la pausa
> del 13/11. Correcciones de INFORME A §5, `MAPA.md` y esta cabecera aplicadas el 10/12.
> **`gate_g.py` ya corrió en `erdos4` el 14/12:** 36 OK liviano y 38 OK con `--pesado`, 0 fallas; ahí se reprodujo
> también el host de C, con el auditor del autor (no es gate de C). Detalle y alcance:
> `codigo/objetivo_2026-11-13/G/qa/erdos4-2026-12-14/LEEME.md`. **Sigue PENDIENTE-VM** el `reverificar_qa` de la
> ola 2: depende de trazas que están en `erdos3`, deshabilitada por crédito el 10/12. El censo de B sigue sin gate.
> Antes, el QA de la ola 4 (`review/factory/0708e800e074-ola-4-qa-2.md`) corrió en la PC local la parte liviana de
> `gate_g.py` (segundos, biblioteca estándar): 36 OK, 0 fallas (p = 19, testigo (14,6), `q(p)` con p ≤ 13,
> W5, W6, host de 26 vértices). Fue una excepción a la regla de cómputo.
> El QA qa-3 (`review/factory/0708e800e074-ola-4-qa-3.md`)
> completó lo que no necesita VM: pruebas de unidad de las auxiliares (`G/test_gate_g.py`, runner verde, 3/3
> mutantes), /simplify, fila del README y code review.
>
> **FACTORY 11/11 — PAUSADA por Ariel el 12/11.** Leer después
> `documentos/factory_2026-11-11/CIERRE.md` (qué queda en pie, retractaciones, próxima ronda).
> `P_L` de pareja fija equivale a #82 en todas sus formas (autor + gate de un agente; sin gate
> multiagente). Vivo: pareja variable/descenso con control de spread + Q; caso mínimo TC-2.
> ⛔ Enterrados: EST sin spread, COLAPSO A1, cota 3/5 en cografos, «toda obstrucción es sustitución».
> **Cómputo: PROHIBIDO en la PC local** (orden de Ariel); va a la VM. **Al 23/12 la que se usa es `erdos4`**
> (F80als_v7, grupo `ERDOS_EUS2`, eastus2, suscripción MPN «Azure PC 6», con `--subscription`, por `az vm run-command`). Es compartida: avisar a la supervisora antes de
> prenderla y desasignarla al terminar. Quedó desasignada el 25/12 a las 04:09 UTC; Ariel espera que esa suscripción
> deje de andar, así que antes del próximo uso hay que ver qué suscripción queda en pie. Lo que había en ella y dónde
> está ahora: `review/enjambre/DATOS.md`. La de noviembre era `erdos3`
> (F80als_v7, `ERDOS_WUS2`/westus2, `azureuser`, suscripción Visual Studio Enterprise del tenant innerBI).
> ⛔ **`erdos3` NO se usa hasta el 31/12/2026 inclusive** (Ariel, 25/12): no prenderla ni mandarle trabajo. Gasta el
> crédito de la suscripción de innerBI, que tiene tope; si se agota se caen servicios de otros proyectos. Lo pesado
> tampoco va a la PC: se posterga o se le pregunta a Ariel. El `reverificar_qa` de la ola 2, que depende de trazas
> guardadas en `erdos3`, queda postergado. `erdos`/`erdos2` ya no existen: la sección de infraestructura de abajo es
> histórica en eso. Python local: `python` del PATH (3.15.2 el 23/12; tiene numpy y pypdf, **no** ortools ni matplotlib).
> «Factory» = objetivos y olas de Lienzo (objetivo `ab6c5cbfba82a725448b33f3`).
> Próxima ronda pedida por Ariel: todo el esfuerzo sobre #82, blanco TC-2/endgame.

> **CIERRE 08/10, pedido de Ariel:** ronda cerrada; sin frentes de esta ronda trabajando.
> Balance y próximos pendientes: `documentos/equipo_2026-10-08/CIERRE.md`.
> Resultado 7/12 en Q4[R_r[G]] con revisión independiente de Sol; #82 y endgame abiertos.
> El reparto que sigue es registro histórico, no orden de mantener sesiones activas.

> **Prioridad 08/10, Ariel (ampliada):** coordinadora y cinco hijos: cuatro **Codex gpt-6.1-sol**
> y un **Claude CLI claude-fable-5-1** para diversidad de opinión,
> tres locales y dos remotos por Lienzo. Lanzamiento real sujeto a capacidad, registrado en RONDA.
> Esta orden sustituye para esta ronda la regla
> histórica de turnos y la de proponer un solo frente. Estado vigente: `MAPA.md` y
> `documentos/equipo_2026-10-08/RONDA.md`. La tanda 2 de F1–F5 ya está integrada al mapa:
> PRIMO-RED de F2 tiene gate cruzado F1; la mejora a `n^(1-o(1))` sigue candidata sin gate.
> SUST-w no es requisito de esa reducción. Banda simple no es halving óptimo. #82 abierto.
> **B, 08/10:** LP fraccional F4 no es simétrico por complemento (K1,3: 3; complemento: 5/2).
> El predicado entero sí lo es. Cuotas con exclusiones arbitrarias equivalen a P_L; F chico abierto.
> B §8: A+I/2 repara simetría; cuotas condicionadas redondean estrella y bimodal sin exclusiones.
> Prueba escrita sin gate; disponibilidad F chico abierta. Executor corrió cero casos, sin PASS.
> **B §11:** sustitución Q_t[G] limita la ventaja LP a O(1/t) y F crece ≤2t.
> Una garantía LP uniforme con L·ε_L no acotado en la cola ya implica #82 sin endgame
> (derivación escrita, sin gate/cómputo nuevo). Pasar al halving ENTERO; no lo refuta ese dual.
> `PARA_EL_QUE_SIGA.md` fue retirado de la raíz; certificados íntegros en
> `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`. El estado histórico inferior se consulta por tema.

> Se lee en **cada** request: **mantenerlo corto**. Narrativa → `historia/`. Detalle → notas
> que se leen sólo cuando hacen falta. **El histórico completo de este archivo (versión de
> 1227 líneas, con todo el detalle de R1 del 17–19/08) está en
> `historia/claude_archivo_2026-08-21.md`.**

## El problema

**Erdős #82** (Erdős–Fajtlowicz–Staton, ~1980). `F(G) = max{|U| : G[U] regular}` (inducido),
`f(n) = min{F(G) : |V|=n}`. Probar `f(n)/log n → ∞`. Planteado ~1980; prueba formal ajena recompilada el 23/12/2026 (cabecera). Es **#82**, no #81.
Cotas: `f = Ω(log n)` (Ramsey; la constante mejoró a `(½+ε)log₂n` por CGMS 2023),
`f = O(n^{1/2}·log^{3/4}n)` (AKS, Thm 1.4), refinado a `C√n` (Dyson–McKay, arXiv:2604.08215).

Idioma de trabajo: español, términos técnicos en inglés cuando corresponda.

## Orden de lectura al empezar

```
1. este archivo (la cabecera del 23/12 manda)
2. MAPA.md                                  ← mapa de decisión; vale primero su cabecera
3. review/2026-12-23/                       ← los informes y gates del estado actual
--- registro de etapas anteriores, por tema ---
   PLAN_2026-08-22.md                       ← plan anterior a la prueba de #82 (objetivo: #82 o lo inédito)
   paper/PLAN_unificado_2026-08-22.md       ← contrato del manuscrito unificado (qué entra, etiqueta)
   historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md ← consulta temática de entierros (lo que
                                               ahorra meses: 16 herramientas y 4
                                               obstrucciones descartadas con prueba)
   historia/claude_jornada_2026-08-20_21.md ← la jornada del 20–21/08
(el estado histórico de (RAM) vive en documentos/estado_2026-08-09.md; reabierta el 02/09)
```

## Estado del 21/08 al 07/10 (registro de esa etapa; «#82 abierto» ya no rige)

- ★ **07/10: EQUIPO DE 5 CLIs coordinados por Lienzo** (C1–C3 Codex gpt-6.1-sol, O1–O2 Claude Opus;
  coordinadora: Claude Code). Síntesis: `documentos/equipo_2026-10-07/SINTESIS_2026-10-07.md`;
  coordinación en `PIZARRA.md` de esa carpeta. **Nada con gate multi-agente; gates cruzados de un
  agente donde se indica.** Lo que queda:
  (1) **filtro del injerto** (C1; gate C2 0 bloq.): todo enunciado PUNTUAL sensible a gadgets bajo
  F chico se rompe o equivale a #82 (`G⊔R`, `G⊔B`, complemento) ⟹ **sólo sirven los AGREGADOS**;
  `F_H ≥ F/c` ∀K ⟺ #82. (2) **F chico ⟹ poca estructura aditiva de filas en F₂**, por ensamblaje
  XOR: `6T₁ ≤ nαF` (gate C1 0 bloq.), fibras de aristas `Σ C_b² ≤ μFe/2`, banda Hamming
  `≤(2h+1)F` (gate O1 0 bloq., n≤15); candidato `6(T₀+T₁) ≤ nF²` abierto; `6T₀ ≤ nα²` REFUTADO
  (cuádrica elíptica, n=27). (3) **parada superlogarítmica** (C3): basta retención `(1+ε_L)/2` con
  `L·ε_L → ∞`; ⛔ el canal densidad da sólo `Θ(1)` (O1, entierro por k copias). (4) ⛔ **ningún
  conteo aditivo GLOBAL decide el halving** (testigo exacto de C3, n=6); el puente es ANCLADO:
  `q_x = e + C(d_x,2) − d̄d_x − R_x` (C2, exacto, 33.867 grafos). ⛔ Mi «(★) = Lema 4.5 de paper A»
  de esa noche está **RETRACTADO** (C1: el `f` de L22ventana es perfil externo y a q=½ el término
  cuadrático se anula). Abierto vivo: signo/margen del estadístico anclado bajo F chico.
  `χ ≤ 2^{rank₂/2}+1` es Godsil–Royle 2001 (cita, no novedad). R3 y O1-B enterrados.
  ★ **Cierre de la tanda: DESCOMPOSICIÓN MODULAR.** Las 4 operaciones que conservan F chico (copias,
  complemento, `G⊔Ḡ`, `G⊔(G∨G)`) sólo agregan nodos serie/paralelo ⟹ los **cocientes primos son
  invariantes exactos** y `F(Q) ≤ F(G)`. **Cota de ancho modular** (C1, prueba candidata SIN GATE,
  36.939 grafos): `n ≤ (αω)^{log₂ s}` (s = orden máximo de cociente primo) ⟹ **F ≤ K log n fuerza un
  cociente primo de tamaño `exp(Ω(log n/log log n))`**. La reducción completa a primos (PRIMO-RED)
  perdía un `log log n` en esta primera tanda; **superado por F2 en tanda 2**, con gate cruzado F1.
  (SUST-w) de C2 da `F(Q[M_i])` EXACTO por compatibilidad de espectros `(t_i,e_i)`, pero no es
  requisito de la reducción F2. Antecedentes leídos por F1 en tanda 2: APS trata H-free;
  CPST da una consecuencia cualitativa. Mejora F1 §4 todavía sin gate independiente.
  Asortatividad global, densidad y selector Σ global: enterrados por el filtro de 4 operaciones.
- **06/09, continuación del frente F chico: ensamblaje por interfaces.**
  `documentos/ensamblaje_biseccion_2026-09-06.md` completa la nota pendiente del 05/09:
  una interfaz central cuesta `Theta(s log s)` bits, y una jerarquía fija
  `Theta(k log^2 k)` (cuenta; afinamiento con Canfield--McKay 2005 leído).
  **La cobertura total por bisecciones iguales falla:** `C3 union C_(2^h-3)`
  y su complemento conexo tienen `F=2^h`, pero `F_H=2^(h-1)`.
  Bisección compatible equivale a vector propio balanceado con entradas +/-1.
  45.936 regulares etiquetados de orden ocho, dos predicados exactos: cero diferencias;
  8.064 sin bisección, 7.392 de ellos conexos. **Cuenta y argumentos escritos, sin gate**.
  La disponibilidad bajo `F<=K log n` sigue **Abierta**; estos testigos tienen F lineal.
  No hay nuevo lema suficiente para #82. RAM sigue congelada; no repetir sólo el conteo.
- **05/09, nueva decisión de Ariel: RAM queda congelada; pensar #82 con la hipótesis
  fuerte F chico.** El primer filtro cambia la propuesta: `F_dens_dilucion_2026-09-05.md`
  muestra que **F-DENS para todo K equivale a #82**, mediante
  `H=G disjoint_union complement(G)`, `F(H)<=2F(G)`, `q(H)->1/4`.
  La versión «existe K» del 22/08 puede ser vacía; un K fijo sólo da una constante
  logarítmica. Cuenta y reducción escritas, **sin gate independiente**; 1.099 controles
  exactos, cero fallas. Se retira F-DENS como escalón supuestamente más fácil y la
  evidencia por densidad de las construcciones sqrt(n). No hay nuevo lema positivo
  seleccionado ni cierre de #82. La maquinaria RAM que sigue abajo queda conservada.
- **05/09: el cierre UNIFORME con J0 real está refutado en el producto.**
  `documentos/raices_J0_forzado_2026-09-05.md`: `k=2q+1`, rebanada `(q,1,1)`,
  `J0=K_{q+2}` sin vecinos en las anclas fuerza un único patrón de completación
  en **todos** los niveles. `|J0|/k -> 1/2`, pero `X_top=(k+1)/k -> 1`,
  también con raíces y en la cadena M. Prueba escrita; Julia: 32.832 configuraciones
  literales, 127 grafos construidos y 153 transiciones, cero fallas; sin gate independiente.
  No certifica host en clase ni refuta RAM. Patrón único **no** implica `den_c=1`.
  Frente vigente: telescopio absoluto y contabilidad pesada `nu_w`, no supremum
  sobre todas las celdas. El §11 de la iteración vieja sólo trataba el paso base.
- **04/09, álgebra que sobrevive: ITERACIÓN CON RAÍCES** —
  `documentos/iteracion_raices_2026-09-04.md`. **Probado (álgebra, verificación local)**:
  conservar la primera CS da `|E_w| ≤ √ē F(√(K w²))`; la inducción cierra bajo
  `a(w)=Kw` y `c(w)=√(Kw²)`, y `c^r(w)=√(K^r w²)` evita la torre de cuadrados.
  **Probado en el modelo por filas**: unimodalidad y `max g/Σg ≤ ½` se preservan;
  `ΣC_p g/ΣA_p g ≤ (1+√2)/2`, uniforme en todos los caminos y profundidades.
  Exponente de ese modelo `X ≤ 0,771553`. Julia: 24.564 perfiles, 622 nodos DP,
  48 identidades con signo en hosts (2.223 prefijos), cero fallas.
  La transferencia **uniforme a todo J₀** se refutó el 05/09 (arriba);
  la versión agregada con peso real de celdas sigue **Abierta**.
  El atajo «la cadena pura domina todos los mixtos» **refutado puntualmente**: `k=8`,
  `|J₀|=5`, camino `ca`, `Q=2,785518 > 2,769216`; certificado independiente en
  enteros e intervalos racionales (`certificar_raices_j0.jl`, nota §8).
  La nota hermana `torre_filas_2026-09-04.md` contiene una **prueba candidata sin gate**:
  con `J₀=∅`, la torre tiene `X₃ ≥ 1,048112` y la propia cadena M `X₇ ≥ 0,986826`
  en subsucesiones explícitas. No se extrapola a `J₀` grande ni se refuta la vara.
  **Directiva de Ariel para este ataque: sin subagentes (crédito), bucles intensivos en Julia.**
  Los gates intentados no iniciaron; no se declara revisión independiente completada.
- **(RAM): REABIERTA el 02/09 para cerrarla (decisión de Ariel).** ⚠⚠ **«T2 condicional a
  la vara y a nada más» era FALSO** — tres auditorías adversariales del 02/09
  (`documentos/pelicula_completa_RAM_2026-09-02.md`): T2 está enunciado sobre la CLASE `𝒞`
  de hosts con (H2), y además de la vara tiene **E.2-B (núcleo analítico) en Reducción con
  exponente sin fijar**, el **puente `Q(L∪F)` no escrito**, **LM4 sin enunciado**, R′(i)/(iii)
  sobre el apretón refutado, el **hueco de clase por escala cerrado sólo por medición
  (HG12, 5 celdas) contra HG4 que dice que el peel no alcanza**, la **re-entrada sin prueba**,
  y cero `.tex`. ✅ **K1 y K2 CORRIDOS (02/09 tarde): NINGUNO MATA.** K2: `E_rel` decae con
  pendiente `−0,56/−0,84`, no `−1,5` (es el término del stack `m^{−1/2}`, no el de muestreo;
  etiqueta corregida, o(1) igual). K1: sobre la recursión real (`G[T]`, lado común del par más
  casi-gemelo, 3 niveles desde 2048, 5 familias incl. par plantado al 0,951) el re-centrado
  por pares estimado deja `B_spec` al nivel gnp 16/16 (⚠ `m^{0,2} < 4` para `m < 1024`: (H2)
  es asintótica). ⟹ queda K3 (vara host) + P1–P8 + LaTeX. Capeada igual por `hom ≤ 2log₂n`.
- **K3 avanzó (02/09 tarde, `lema_host_casi_regular` §8)**: (4a) MEDIDO `Λ_j = 1,00 ± 0,08` en
  todos los órdenes y en 5 familias de la clase (la compatibilidad NO selecciona energía);
  sólo el adversario de grados libres llega a 2,0. Y (4a), el paso de (L-marg) y la forma de
  colisión son **UN enunciado**, (IND-D)/(CONTEO-PRECISO): el conteo de cores compatibles
  de un sub-host de tamaño lineal es `(|U|/m)^k` veces el del host a factor `e^{O(1)}`.
  ⚠ M1 NO lo da (es cota inferior con holgura `m^{Θ(y)}`). Único abierto técnico de la
  vara, con insumo nombrado ((RB) k-local) y K1 como hipótesis del sub-host.
- ★★ **Sesiones frescas sobre (COLA-e) (02/09 noche, `documentos/COLAe_sintesis_2026-09-02.md`)**:
  **(COLA-e) es FALSO en la clase** (A1: host «código-ventana», en clase con todas las
  hipótesis, `Var/E² ≈ m^{0,26}`; Teorema A1 aísla todo el orden 4 en `D_j`, 4 filas distintas,
  que ninguna cota espectral da). **Y la vara NO lo necesita** (A3: contabilidad `ν_w` exacta,
  holgura `0,207`): basta **(4a-ν)**, el factor de selección en `L¹` pesado por `den²`
  `≤ m^{0,207}`. La forma `sup` de (4a) es FALSA (A2: selección individual 3,5×); el
  switching agregado cierra con exponente `−0,01` sólo si `c < 0,533` (finísimo). ★ Test
  decisivo: el host código-ventana pasado por los tres instrumentos da alineación gnp-nivel
  (`m = 64, 128`) y `Λ_j ≈ 1`. ⟹ **abierto de la vara = (4a-ν)**; rutas: cota de razón por
  clase atípica (nuevo, con test en ese host), o `κ_j = O(1)` = energía aditiva = rama B.
- **03/09 intento de prueba de (4a-ν)** (`documentos/prueba_4a_nu_2026-09-03.md`): no cierra,
  pero (a) (4a-ν) ⟺ (IND-D) sobre conjuntos de acuerdo de pares (covarianza de dos bloques
  disjuntos, Lema D); (b) el switching con error `L²` agregado cierra sii `c < (2/3)(1−b₀)`;
  ★ (c) **`b₀ = 0,20` NO cierra T1** (`c = 0,5356 > 0,5333`): la banda que cierra T1 y T2 es
  **`b₀ ∈ (0,1424, 0,1966)` ⟹ fijar `b₀ = 0,17`** (corte sigue pagando: `(1−σ)κ = 0,041 > δ*`);
  (d) el residuo se localiza en (HEAVY): `k`-conjuntos con `e ≥ m^{0,44}` (deficiencia de rango
  `F₂`: `≤ m^{0,08}` clases de patrón), fracción uniforme `≤ m^{−0,72}`, falta no-selección por
  `m^{0,69}` o excluirlos por la clase (Ramsey local) — mismo objeto que (RANK-R).
  **Teoría (§8)**: (HEAVY) es de ORDEN ALTO (entropía `≤ 0,08 log m`), no probable desde
  hipótesis de orden 2; suficientes: (H4) o (H∞) `k`-wise small bias — hipótesis, no lemas.
  **Adversario (§9, `heavy_adversario.jl`, `m = 64`)**: en clase, saturando (H2) y `hom` en el
  cap, la fracción OOS de `k`-conjuntos pesados es **0** (3 seeds × 2 definiciones, 23.000
  muestras) contra 28–62 % del poder sin (H1)/(H2): **la clase excluye la pesadez genérica** en
  el único `m` medible (⚠ instrumento `UInt64`: sólo `m ≤ 64`; el régimen asintótico no se prueba).
- ⚠⚠ **P1 (E.2-B host fijo) NO es escritura** (03/09, `pelicula_completa` §5.4bis): con
  `k₁ = k−1 = Θ(log m)` el telescopio condiciona al patrón interno completo de una
  `Θ(log m)`-tupla — el mismo núcleo `k`-local abierto que la vara ((IND-D)/(4a-ν)); y la forma
  `max_π` no vale puntualmente para `c > ½`: hay que enunciarlo en `L¹` sobre `π`. Un solo lema
  agregado serviría a E.2-B y a (L-marg). `E2_acople` «sin ítems abiertos» estaba sobre-declarado.
- ★★★ **03/09: `documentos/lema_agregado_Hinf_2026-09-03.md` — el LEMA AGREGADO bajo (H∞)**
  (`k`-wise small bias a orden `k+3`): conteos de patrones sobre `S_x` pesados por los vértices
  del core son los del modelo producto a `1 + O(m^{−0,11+η})`, para TODO `S` (sin `b₀`, sin
  pesados, sin selección). Prueba: Parseval con el modelo producto (ortonormalidad de los `c_J`
  bajo `μ̄`), CS sobre patrones admisibles (`μ(Π_S) ≥ m^{−c/2}`), sub-hosts por TD-X-restringido,
  y **CS por clases de peso** (los perfiles desiguales cuestan `γ^s` si no; pide densidades del
  host en `L = O(1)` niveles, o `ε ≲ 0,07`). Cierra (L-marg), (L-corr), (IND-D); E.2-B con la
  misma maquinaria (Esquema). **Etiqueta: Probado módulo GATE** (prueba de una sesión).
  ⟹ **VISTA DESDE ARRIBA (`pelicula_completa` §7): lo único que cierra T2 es redefinir
  `𝒞 := {(H2) ∧ (H∞)}`**; costo 5–7 semanas (gate del lema, E.2-B en L¹, P2–P8, LaTeX); se pierde
  la franja «sesgos raros pero constantes» (código-ventana), donde la vara se MIDE pero no se
  prueba — (HEAVY)/(IND-D) queda como conjetura declarada.
- ⚠⚠ **GATE del Lema Agregado (03/09 tarde, 3 agentes, §8 de la nota)**: 2 bloqueantes + 7
  graves, TODOS con arreglo. Sobrevive **un nivel** en forma (DIR) con exponente **`−0,080+η`**
  (masa admisible `m^{−0,62c}`, no `m^{−c/2}`; cierre `c < 0,62`), Parseval exacto, switching
  0/36.000 fallas, y la paridad como **conteo firmado directo** (error ABSOLUTO `m^{−0,08}`, que
  decae más rápido que la vara: 0,154 vs 0,087 bits/vértice). ✘ (CD) era tautología; ✘ «condicionar
  anclas es gratis» falso (masa `2^{−w}`); ✘ **«término principal = ensemble» NO probado**: es el
  modelo producto sobre las sub-cores del HOST ⟹ falta la **iteración MW de `k` niveles**
  (Esquema, costo agregado `k·m^{−0,08}`), y **la cota de masa media** (Paso 4, MEDIDA 7599/7599,
  sin prueba). (H∞) con `η < 0,08`; fuerza `sd(p) ≤ ½m^{−1/4}`; no implica (H2).
- ★★ **04/09: la ITERACIÓN host→ensemble ESCRITA y GATEADA ×2 — `documentos/iteracion_MW_2026-09-03.md`.**
  Era el «Esquema» que dejó el gate del Lema Agregado (§8.2). Ahora es maquinaria: **Lema A**
  (el paso (DIR) con un peso arbitrario, doble Cauchy–Schwarz) **Probado**; **Teorema B**
  (`|par_host − par^𝒫| ≤ 4Σ_ℓ√(ē_ℓ R_ℓ^host)`, sólo cantidades del host) **Probado** bajo
  `√(ēR) ≤ ½`; **Teorema C** (inducción sobre el árbol binario de pesos `a`/`b`) **Probado
  módulo el asintótico del árbol**. ★ Identidad clave (§5.6): `R_w = 1 + CV²_{ν_ℓ}(w)`, y
  (§5.7) **`R_w` es el `P_t/P²` de (n3) con solapamiento `t = k−1`** — el régimen que (n3)
  dejó con la cota cruda. DP exacto (`codigo/iteracion_mw_producto.jl`) validado exhaustivo a
  `k=5` (0/21) **y por fuerza bruta independiente a `k=6`** (gate B, `2^{27}` configuraciones,
  9 cantidades, 0 fallas). ⚠⚠ **3 BLOQUEANTES entre los dos gates**: (1) el DP arranca en
  `T = ∅` y promedia, pero los teoremas arrancan en el `J₀` REAL de la celda ⟹ el término
  `ℓ = w₀` es puntual y el peor `J₀` **no cierra** (`x/k = 1,000` a `k=13, w₀=11`, dentro de la
  franja media) ⟹ **«el tope domina el árbol» REFUTADO: gana la base**; (2) la torre `d=2..4`
  **sube sin plateau** y a `k=22` **cruza al tope** (`d=3` es el peor); (3) el `+2` de `x` mal
  aplicado en `--noab` ⟹ esa serie retirada. ★ **Lo que SÍ queda**: `x_top/k → (1+κ)/2 = 0,7925`
  **confirmado** por ajuste (`κ = 0,592` medido vs `log₂(3/2) = 0,585` probado), y **la vara no
  se toca**: el Teorema B consume sólo la cadena de la paridad. Su dominancia por el tope
  es **medición finita**, no cota asintótica; ver la prueba candidata y la reparación por
  raíces del 04/09, arriba.
  Corregido: constante 4 (no 2), `(H∞)` sobre `Ω∖T` con `γ=1,36` (la justificación vieja era
  auto-refutante), presupuesto `η ≤ 0,026` (T2) y `0,014` (T1) — la mitad de lo anunciado.
  ⟹ **par_host = par_ens NO ENTREGADO**; dos obstáculos aislados y medidos, con ruta nombrada
  para cada uno (contabilidad `ν_w` de A3 para la base; §5.7 para el árbol).
  ⛔⛔ **05/09: mi §11 («el bloqueante (1) quedó resuelto en su forma») está RETRACTADO** —
  `GATE_iteracion_raices_2026-09-05.md` GRAVE 3. Medí **el objeto equivocado**: el máximo sobre
  estados del nivel `ℓ` **sin condicionar**, cuando el Teorema B pide el máximo sobre `J₀` de la
  **cadena condicionada**. Con el objeto correcto la falla es **genérica y central**: en la
  rebanada `(8,3,0,1)`, **58 de 9699 `J₀` gráficos de tamaño `k/2`** (o sea `w₀/k = 0,50`)
  saturan `x/k = (k+1)/k = 1,125`, contra `0,957` (T2) y `0,870` (vara). ⟹ **el umbral
  `w₀/k > 0,9529 − 2,19/k` es FALSO** y el bloqueante (1) sigue ABIERTO. Lo que colapsa es
  **completación forzada en el tope** (`μ(Π*) = 2^{−(ℓ+2)}`, patrón único), condición más débil
  que «cadena degenerada» y por eso más frecuente. La fórmula `x_max/k = (ℓ+2)/k` y su mecanismo
  siguen valiendo para el objeto que miden.
- ⛔ **Dos entierros del 04/09** (`iteracion_MW` §5.5): colapsar el árbol por `L^∞`
  (`b_w ≤ ‖w‖_∞a_w`) da cierre `c < 0,516 < 0,5224` y **no cierra**; y el Lema D
  (`R_w ≤ 2/ν{w ≥ ‖w‖_∞/2}`, Probado, exacto en el tope) da `c < 0,42`. **El margen no tolera
  ninguna desigualdad grosera entre `L¹`, `L²` y `L^∞`**: la CS pide `L²` genuino.
- ★ **Y la masa admisible del Paso 4 quedó PROBADA en el ensemble** (agente hermano,
  `documentos/lema_masa_admisible_2026-09-03.md`): `⟨μ(Π_T)⟩ ≥ k^{−C}(4√(pq)/3)^k = m^{−κ(p)c}`
  con `κ(p) = log₂(3/(4√(p(1−p))))`, `κ(½) = 0,58496`, `κ ≤ 0,5906` en todo `p ∈ [½,0,544]`
  (funciones generatrices: coeficiente central de cuatro pasos sobre trinomial, + MW/LW por
  suma de grados fija). El `0,62` que midió G2 es el término finito `C log₂k/k`. ⚠ Falta la
  misma cota sobre las sub-cores de un host fijo = la iteración. Y ⚠ para que el error quede
  DEBAJO de la vara no basta `η < 0,08`: hace falta `η < 0,039` (y con la torre, `< 0,026`).
- ★★★ **05/09 — LOS DOS GATES DEL TRABAJO DE CODEX: 0 BLOQUEANTES LOS DOS.**
  `GATE_iteracion_raices_2026-09-05.md` (0 bl., 5 graves) y `GATE_torre_filas_2026-09-05.md`
  (0 bl., 4 graves), cada uno con **instrumento propio** que no importa el código del autor.
  ⟹ **la reparación por raíces y la refutación de la formulación vieja quedan en pie.**
  - **(A-raíz) PROBADO y verificado**: identidad de doble conteo **con admisibilidad**, hosts
    reales, pesos con signo, **69/69** a `2,9e−15`; la primera CS no está floja (`0,8976`).
    El aporte de fondo: en el Lema A viejo yo aplicaba Cauchy–Schwarz **dos veces**, y la
    segunda (sobre `T`) metía `√(F(1)F(b))` y **obligaba a la torre**. Conservando sólo la
    primera queda `|E| ≤ √ē·F(√b)`, que **nunca es peor**, y `c∘c = √(KK w²)` **no genera
    torre**. Era una pérdida gratuita mía.
  - **(RF) PROBADO** (auditado línea por línea + 105.031 perfiles, 0 violaciones): en el modelo
    por filas `Σ(C_p g)/Σ(A_p g) ≤ (1+√2)/2`, o sea `X ≤ 0,771553` — **por debajo del requisito
    de la vara (0,870)** y del umbral del Teorema C (`0,957121`). ⚠ Es un modelo de perfiles:
    **el transporte al producto real está ABIERTO** y el propio autor lo declara.
  - **La refutación de la formulación vieja SOBREVIVE** (100+ chequeos, 0 fallas, aritmética
    exacta): la cadena M da `X ≥ 0,986826` con `J₀ = ∅`. ⚠ Pero es un **liminf** con
    `C ≥ 15415` (torre) y `≥ 51479` (cadena): **vacía hasta `n ≈ 2,4·10⁵` / `1,3·10⁶`**, o sea
    `m ≈ 2^{4·10⁵}`. ★ Y el gate encontró algo más barato en la propia tabla del autor:
    **`X_2 = 0,926221 > 0,870` ya refuta el requisito de la vara** con la construcción más
    chica (3 vértices) y período `2080` en vez de `92496`.
    ⚠⚠ **Y la medición apunta al revés en el rango medible**: el exponente efectivo por fila de
    §8 va `0,215 → 0,418` contra el `0,973652` reclamado, con el residuo creciendo linealmente;
    en **todo `k ≤ 22` medido el nodo está muy por debajo del tope**. Cruces derivados por el
    gate: tope en `k ≈ 35`, requisito de la vara en `k ≈ 59`, y el umbral del Teorema C en
    **`k ≈ 232`**. ⟹ la refutación es un enunciado asintótico legítimo que **ninguna medición
    posible hoy sostiene ni contradice**. ★ Corroboración que el autor subdeclara: `X_1 = X_0 =
    0,792481` exacto (segundo ancla contra un exponente probado; el DP mide `d=1` en
    `0,798–0,805`), el residuo de `d=2` es **constante en 13 puntos**, y los cruces con el tope
    caen a un `k` de lo predicho. ⚠ El único insumo externo es MW/LW en `§3`, reusado justo donde
    `vara_8b_cita` marcó el paso delicado (`Σd` fijo) y acá `Σd` **varía** en rango `Θ(n)`: el
    gate hizo la cuenta que falta (entropía `e^{+δ²}` contra corrimiento `e^{−2δ²}`, neto
    `O_L(1)`) y da, pero la nota no la tiene.
  - ⚠ **La cuantificación que deja el gate**: la hipótesis `max g ≤ Σg/2` separa `1,2071` de
    `√2` por fila = `0,2284` bits, que sobre `≈ k` filas es **exactamente** la distancia entre
    `X = 0,7716` y `X = 1`. **Todo el margen de la reparación vive en esa hipótesis, sin
    sobrante.** Y para la ruta agregada, las celdas de completación forzada deben llevar masa
    `ν_w ≤ m^{−0,068}` (vara) o `m^{−0,0224}` (T2 desnudo). ⚠⚠ **Patrón único NO implica
    `den_c = 1` en el host**: ese puente no está escrito.
- ★★ **Y la ruta para las celdas malas ya tiene forma: el TELESCOPIO ABSOLUTO**
  (`documentos/telescopio_absoluto_nu_2026-09-05.md`, Codex, **sin gate**). En vez de pedir
  error **relativo** uniforme por celda (que es lo que las celdas deterministas rompen), usa una
  identidad telescópica **absoluta** y la medida `ν(c) ∝ den_c²` de `COLAe_A3` aparece exacta.
  ★ La varianza acumulada es `M_w(c)(1−(s_c)²)`, que **se anula exactamente en las celdas
  deterministas** — las que rompían la cota son las que no aportan. Abierto: la masa `ν` de las
  celdas donde la paridad producto no cancela, y el error acumulado en el host (medido `2,66` a
  `13,58`: **vacío para la vara a estos tamaños**).
- ⛔ **Superado el 25/12: la hipótesis (i) de la reducción es falsa y el paper se reescribió (cabecera). Lo que sigue es
  la foto del 21/08: no enviar ni citar.**
  **PAPER A: LISTO, gateado dos veces, esperando decisión de envío.**
  `paper/retencion/main.tex` (11 pp, compila limpio) + `RESUMEN_envio_2026-08-21.md`.
  Es la **reducción bifase por spread**: paso `(ρ,θ)` uniforme con `p>1` + endgame `γ>0`
  ⟹ `f ≥ n^{(1−1/p)γ}`; techo condicional; primer orden no basta; banda de tipos con
  pendiente 2; tipos `F ≥ m^{2/5−o(1)}` módulo dos lemas ventana; evidencia certificada.
- **PAPER B: SUSPENDIDO por su gate** (17 bloqueantes, 43 graves, 14/14 confirmados).
  Falla el marco, no la redacción. `documentos/GATE_paperB_2026-08-21.md`.
- **DECISIÓN 21/08 (Ariel): unificar A y B en un paper, e ir por lo inédito aunque lleve
  más tiempo.** Plan: `paper/PLAN_unificado_2026-08-22.md`.
- ⚠⚠⚠ **EL FRENTE ACTIVO SE DESINFLÓ (21/08 tarde).** El «paso 1 PROBADO: el cambio de
  medida cuesta `e^{O(L²)}`, constante en `k`» **es FALSO**: el paso `k²w²/8 = L²/8` usa
  `kw = L` y la hipótesis del lema es `w√k ≤ L` ⟹ el costo es `e^{O(kL²)}`, **constante por
  VÉRTICE**. Medido con script versionado (`codigo/l22ventana_paso1.py`, exhaustivo
  `k=5,6,7`): `res/L² ∝ k^{0,87–1,04}`, ajuste al 2,7 % — la ley corregida, no la afirmada.
  ⟹ el paso 1 llega al **Lema 4.6** (el inferior, que ya tolera `e^{−Ck}`) y **no al 4.5**
  (el superior, que pide `C` independiente de `k`) ⟹ **el Teorema 4.8 sigue condicional en
  pleno y esto NO paga el condicional del paper type-based.** Sobrevive la estructura (la
  no-aditividad está toda en `f^T A f`) y el diagnóstico de dónde está la pérdida (la cota
  no usa el centrado `Σf = 0`; el peor `A` de la fibra cuesta `Θ(kL²)`).
  `documentos/L22ventana_paso1_2026-08-21.md`.
- **Abiertos que son el problema**: (P) el paso uniforme `r > ½`; (Q) el endgame en
  spread ≤ 1 (= #82 localizado); y el balance de clases (`(M4-j3)` / `(LOW-W)`).

## Correcciones del 21/08 que cambian el mapa (leer antes de usar el corpus R1)

1. **«`B_spec` global es FALSA en clase» está RETIRADA** — su contraejemplo `2com` tenía un
   **bug de construcción** (era `G(m,0.75)` homogéneo) y, bien construido, **está fuera de
   clase con certificado** (clique 26 vs cap 25). Dentro del cap de densidad `κ ≤ 0,044 ≪
   0,237`. ⟹ la cadena de casi-gemelos vuelve a colgar de **una** hipótesis; deflación y
   deslocalización quedan como robustez. `GATE_paperB_2026-08-21.md` §1a.
2. **`(ND-w)` de TAMAÑO está resuelto por richness de KSSS** (§4.1, Lema 4.4, iterado) y el
   **Lema 2 (Turán) queda dominado** (umbral lineal, excepciones `m^{1/5}`). ⟹ «el hueco
   `w≥3` es EL frente» RETIRADO; el frente es el **balance**, no el tamaño. Richness no
   llega ahí (`ρ^{w−2} ≥ m/n` compra `w` contra tamaño).
   `documentos/KSSS_s41_richness_2026-08-21.md`.
3. ✅ **El cap en `C` del WLOG C-Ramsey: RESUELTO (21/08), y es un RESULTADO del paper.**
   `κ_max(C) ≥ 2^{−2/C} − ½` (rincón anti-comunidad, 3 líneas + grid exhaustivo) ⟹ la
   deslocalización se **vacía en `C₀ = 4,546`** y #82 pide `C → ∞`. Toca **una** de las ocho
   ramas de R1 (la D), re-encuadra dos (E, F), **no toca cinco**.
   `documentos/R1_cap_en_C_2026-08-21.md`. ⚠ Corrige código: `R1_deloc.py` usa el cap débil
   `2^{−1/C}` y el umbral `0,1768` (`η̃=0,5`) donde la nota usa `0,2372`.
   ⚠⚠ **Enunciado CORREGIDO 22/08: era `=` y es `≥`.** «La ventana de densidad» son DOS
   enunciados —**achievability** (existe un `C`-Ramsey que llega al borde `h(C)`) y
   **restricción** (todo `C`-Ramsey está dentro)— y la brecha entre ellos **crece como
   `log C`**. El repo escribía la restricción y probaba la achievability. ★ §7 y la unión
   §6+§7 usan **sólo** la achievability ⟹ intactas, y el residuo worst-case (ES cuantitativa)
   **sale del camino crítico**. ★★ Y §7 deja de ser asintótica: el rincón está **certificado a
   `m = 128` y `256`** (CP-SAT **UNSAT en las dos direcciones**) con `κ₁ > κ*`, 6/6 filas.
   ⟹ abierto nuevo con número: la **tierra de nadie `2 < C < 4,55`**.
   `documentos/R1_cap_worstcase_2026-08-22.md`.

4. ⚠⚠⚠ **GATE DEL UNIFICADO (22/08 tarde): 6 bloqueantes, y el peor mató la conclusión
   estrella.** `documentos/gate_unificado_2026-08-22.md`. **(a)** «las dos obstrucciones son
   UNA» era FALSO: confundía densidad **global** (§6) con densidad de **bloque** (§7) — el
   rincón anti-comunidad tiene `q_global = ½` exacta, o sea **cumple** el pinning que
   supuestamente violaba (medido: `|1−2q| ≤ 0,003` contra `m^{−1/6} = 0,32`). Hacen falta
   **DOS hosts**: `G(m,1−h)` para la densidad (`κ ≈ 0,03 ≪ κ*`) y el rincón para la
   modularidad (`|1−2q| ≈ 0`). Lo común es el **cap**, no el grafo. **(b) ★ Y el mismo error
   convierte un abierto en TEOREMA**: `(M4-j3)` es **FALSO** bajo Ramsey sola para todo
   `C > 2`, con testigo `G(m,1−h)` (`Σf⁴³ = Θ(m⁴)`, medido `8,8 → 89,4` en clase) ⟹ la ruta
   de 2º orden a `j=3` no está obstruida: está **refutada**. **(c)** `R1_b8_dos_umbrales`
   (nota mía del 22/08) está **refutada**: es UN umbral (`m^{−1/4}`), no dos, y la ventana es
   vacía. **(d)** el Lema E1 es falso sin casi-regularidad (contraejemplo: la estrella);
   **(e)** el Lema E2 escondía un factor `r³` y el umbral libre honesto es `√m`, no `m^{3/4}`;
   **(f)** `r* ≥ 0,70` invierte el cuantificador (es cota SUPERIOR) y pasó los dos gates.
   ⚠ Cita: el techo de AKS es **`O(n^{1/2}log^{3/4}n)`**, verificado contra el abstract.
   ⟹ el paper quedó corregido (24 pp, limpio) **pero pide un SEGUNDO gate**: §7 se reescribió
   entero y §8 perdió su encuadre.

## Decisión de Ariel sobre el paper (21/08, reafirmada 22/08)

> 25/12: la «parte positiva» de §2/§3 ya no es la reducción: su hipótesis (i) es falsa y el paper A se reescribió
> alrededor del resultado negativo (cabecera). `r* = ¾` y «`r* ≥ 0,70`», abajo y en el registro, también cayeron.

**NO publicar papers intermedios.** Un paper potente unificando A con **B y R1**, aunque
lleve tiempo. ⟹ el paper A **no se envía solo**; su §2/§3 son la parte positiva del
unificado. Plan: `paper/PLAN_unificado_2026-08-22.md`. **Las ocho ramas de R1 se conservan**
(no descartar alternativas); la ruta viva es la **rama B**, estabilidad/containers a `j=3`,
libre del cap y con precedente acá (Lemas 9/10). ⚠ Y el barrido de R2–R6 dejó tres huecos:
**R5** (`h*(m)`, «datos disponibles sin leer» — lo más barato con destino al manuscrito),
**R2** (test decisivo sin correr, y es el esquema del Thm 2.2 en la coordenada `F`) y **R3**
(abandonada por instrumento). `PLAN_unificado_2026-08-22.md` §3bis.

## ⚑ Cómo trabajamos DOS agentes: por TURNOS, continuando y mejorando

Desde el 05/09 este repo lo trabajan **dos agentes** (Claude Code y Codex). La regla, decidida
por Ariel, es **trabajo a pares en TURNOS**: **el que entra CONTINÚA y MEJORA lo que dejó el que
salió.** No es una posta de auditoría: es la misma obra, seguida por otra mano.

1. **Un turno, un agente.** No se escribe el mismo frente a la vez. El que trabaja deja su
   resultado en una nota fechada (`documentos/<tema>_AAAA-MM-DD.md`) y lo commitea.
2. **Se arranca leyendo lo del otro y se sigue desde ahí.** Se toma lo que quedó probado, se
   ataca el abierto que dejó nombrado y se mejora la cota, el enunciado o el instrumento. No se
   vuelve a empezar por otro lado ni se re-deriva lo ya hecho: eso ya costó una jornada entera de
   redescubrimiento (23/08).
3. **Si algo del turno anterior no cierra, se corrige y se sigue** — se retracta con su nota, sin
   detener el frente. Las dos retractaciones del 04–05/09 salieron así y el trabajo siguió.
4. **El gate adversarial multi-agente se mantiene**, pero como está en las reglas de este repo:
   **antes de subir una etiqueta o de sacar algo del repo**, no como peaje de cada turno. Cuando
   se gatea, va con **instrumento propio** (reescribir el predicado desde la fuente, no importar
   el script del autor).
5. **Etiqueta de procedencia en cada nota**: quién la escribió, si está gateada y por quién. Una
   nota sin gate se declara **sin gate** en su cabecera.
6. **El commit dice qué se hizo.** Un mensaje como «Primera pasada» no sirve como registro: el
   mensaje es parte del histórico técnico del repo.
7. **Los documentos de lectura primaria** (`AGENTS.md`, `MAPA.md`, el plan) los actualiza **el
   que cierra el turno**, con las retractaciones incluidas, y cierra con un `grep` de la
   afirmación vieja.

⚠ Y la lección que costó dos retractaciones en dos días: **verificar que el objeto medido sea el
objeto del enunciado.** Las dos veces el dato correcto ya estaba en el script; lo que se imprimió
era otra cosa (una razón donde el enunciado pedía un exponente; el máximo sobre estados del nivel
donde el teorema pedía el máximo sobre `J₀` condicionado).

## Reglas de trabajo

**Matemática**
- **Rigor antes que envión.** Toda idea se testea con código antes de creerla.
- Etiquetar todo: **Probado / Reducción / Abierto / Condicional / Medido**. No mezclar.
- ⚠ **Nada sale del repo con etiqueta superior a su estado interno.** Antes de CUALQUIER
  envío: checklist enunciado-por-enunciado contra `MAPA.md`/plan + **gate adversarial
  multi-agente** (los tres gates de agosto encontraron 13, 16 y 17 bloqueantes que las
  revisiones a mano no vieron).
- ⚠ **«Es escritura» / «es elemental» / «ya está en la literatura» son AFIRMACIONES**: se
  testean escribiendo o leyendo el enunciado exacto. Falló tres veces en tres días.
- **Fijar el criterio de corte ANTES de medir**, y que la estadística calce con el
  cuantificador del enunciado. Un criterio por CONSTANTE no separa hipótesis asintóticas;
  las separa el ESCALADO.
- ⚠⚠ **Un detector que es cota INFERIOR no sirve como detector de RESTRICCIÓN**: el greedy
  de `hom` mordió CINCO veces. Todo grafo que salga de un recocido va a
  `certificar_hom.py` (CP-SAT) antes de leer su número.
- ⚠ **Todo recocido lleva control de PODER** (corrida sin la restricción) y, si se comparan
  tamaños, **presupuesto normalizado por el espacio de búsqueda** (la serie de retención
  cambió de lectura por esto — 21/08).
- **Dirección del solver**: un timeout DESCARTA el movimiento; nunca se lee como valor
  chico. Para maximizar `F` un testigo alcanza; para minimizar hace falta infactibilidad
  certificada.
- ⚠⚠ **Si una cota INFERIOR certificada no es MONÓTONA en el tamaño, la explicación por
  defecto es el PRESUPUESTO, no el objeto.** La corrida `gamma` v1 dio `19, 19, 18` a
  `m = 48, 64, 80`, y `F` de un spread-1 típico no puede hacer eso.
- ⚠⚠⚠ **Pero el diagnóstico correcto NO implica que el arreglo lo sea, y acá el mío fue una
  REGRESIÓN.** Puse `d` como variable del modelo (un solve por `k` en vez de `d+2`) y la
  comparación **seed a seed** contra la v1 dice: idénticos a `m = 24`, idénticos a `m = 32`
  pero **2,5× más lento**, y a `m = 48` **PEOR** (`lo = 18` contra `19`) y 2× más lento.
  Fijar `d` le da al solver una propagación mucho más fuerte (cada vértice elegido tiene
  **exactamente** `d` vecinos en `U`); con `d` libre el modelo es flojo. ⟹ lo caro de la v1
  no era fijar `d`: era **barrer los `d` imposibles**.
  ⚠ Y el error de lectura que lo causó: comparé el `lo` de la v2 contra el **mínimo sobre
  muestras** de la v1, no contra **la misma seed**. `documentos/GATE3_cerrado_2026-08-22.md`
  §3. **Regla: para comparar dos instrumentos, aparear por semilla; un mínimo sobre muestras
  no se compara con un valor.**
- ⚠ **Antes de leer un barrido, verificar que no esté saturado por el techo del host**, y
  que el objeto medido sea el objeto del enunciado (falló cuatro veces).
- ⚠ **Trampa del `m` chico: SIETE veces.** Antes de concluir de una curva plana, derivar
  dónde estaría el cruce y medir ahí.
- ⚠⚠ **SIMPSON: antes de correlacionar dos cantidades que ambas crecen con el tamaño,
  ESTRATIFICAR por tamaño.** En la grilla certificada de R5, `rho(F, spread)` pooled da
  **`+0,278`** y estratificado por `m` da **`−0,625` (6/6)** — signo opuesto, porque `m` sube
  `F` y sube el spread. Género nuevo: un confusor que corre en la misma dirección que las dos
  variables. `documentos/R5_frontera_2026-08-22.md` §2.
- **Una corrección no está hecha hasta que llega a los documentos que se leen PRIMERO**
  (`AGENTS.md`, `MAPA.md`, el plan) — y se cierra con un `grep` de la afirmación vieja.

**Cómo trabajamos**
- **Una decisión a la vez.** Si pido «atacá A, B y C en paralelo», parar y proponer una.
- **Nunca usar «honesto»/«honestidad».** Preferir ser **intrépido**: ideas audaces, atacar
  de frente. La precisión se muestra testeando.
- No mencionar errores ya arreglados como advertencias; arreglar y seguir.
- **Nunca correr un solver largo en llamada interactiva**: siempre background, con logs y
  guardado incremental.
- **El cómputo va a la VM**; local para chequeos de segundos y para editar/commitear.
- **No commitear en cada cambio**: al cerrar algo, y **después de cada commit, push**.
- Si algo sale bajo mi nombre (mail, post, paper): **resumen antes**.
- ⚠⚠ **`printf` de bash TRUNCA el mensaje de commit al primer `%`** ⟹ el mensaje se escribe con Write y se
  usa `git commit -F <archivo>`. Nunca heredoc (regla de Ariel, 30/10).
- ⚠ Bash se come los backticks en `python -c "..."`: para contenido con backticks, escribir
  un `.py` con Write y ejecutarlo por ruta. Barrido de slots vacíos antes de entregar.
- ⚠⚠⚠ **NUNCA escribir LaTeX por bash**: los escapes se interpretan y **compila limpio con
  el texto roto**. El commit `69b33bb` metió `\rceil → CR+"ceil"` y `\tfrac → TAB+"frac"` en
  cuatro lugares de `main.tex`; 0 errores, 0 overfulls, y el PDF decía `(⌈3m/4ceil−1)/m` y
  «sit at *frac34*». El `.tex` va **siempre** por Write/Edit. ⟹ **regla nueva: verificar el
  PDF RENDERIZADO** (extraer texto con pypdf y grepear `frac`/`ceil`/`tfrac` sueltos), nunca
  sólo el `.log` — un `.log` limpio no dice nada sobre escapes comidos.

## Infraestructura — trampas ya pagadas

- ⚠ **Python, LaTeX y VMs de esta sección son de agosto; lo actual está en la cabecera.** Al 23/12 no hay
  `pdflatex` ni ortools en la PC: los testigos CP-SAT no se hacen en local. Los papers se compilan con tectonic en un
  contenedor WSLC (comando en `paper/v3/LEEME.md`).
- Python (agosto): `C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe` (el del
  PATH de Git Bash no tiene numpy). **Tiene ortools (CP-SAT), pypdf y matplotlib** ⟹
  testigos chicos, lectura de PDFs y figuras se hacen en LOCAL. Con `PYTHONIOENCODING=utf-8`
  (Windows imprime en cp1252). **pdflatex está instalado**: el paper compila en local.
- Julia: `C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe`, **sin
  paquetes** (escribir `lgamma` propio). 139× en conteo exhaustivo. `ORTools.jl` roto en
  Windows, OK en Linux.
- CP-SAT es el backend más rápido (10–300× vs Gurobi en SAT). `F` exacto barato: preguntar
  «¿existe inducido `d`-regular de tamaño ≥ k?» en vez de maximizar.
- ⚠⚠⚠ **Y lo mismo vale para `hom`, y costó CINCO DÍAS DE COLA DE VM (22/08).** «¿Está en
  clase?» es `hom ≤ cap`, o sea **una decisión con umbral**, no el valor de `ω`/`α`:
  preguntar «¿existe clique o independiente de tamaño `⌊cap⌋+1`?» y leer **UNSAT en las dos
  direcciones** como certificado. `j3_m256_d11` estuvo «sin decidir → VM» desde el 17/08
  porque se lo atacaba **maximizando** `α` (greedy 19 contra cap 20, y el solver tenía que
  cerrar el gap); en modo decisión cerró en **1,6 s y 5,0 s** en local. Mismo host, mismo
  solver, misma máquina. ⟹ **antes de mandar algo a la VM, chequear que la pregunta sea la
  del enunciado y no una más fuerte.** `codigo/certificar_clase.py`.
- Grafos casi-regulares son el **peor caso** del ILP de `F`: a `m ≥ 36` no certifica en
  local con presupuestos de minutos.
- **El árbol se limpió el 25/12 para publicar el repo.** No versionar correos ni sus resúmenes, artículos de otros
  autores, IPs ni ids de suscripción: están en `.gitignore` o en `secretos/`. Los scripts leen `AZ_SUB`.
- `pkill` no existe en este Git Bash: `Stop-Process -Id <pid> -Force`.
- ⚠⚠⚠ **AZURE: la suscripción quedó DISABLED el 18/08 por CRÉDITO agotado** (oferta
  `MSDN_2014-09-01` con `spendingLimit: On`) ⟹ las dos VMs desalocadas y `vm start` da
  `ReadOnlyDisabledSubscription`. Diagnóstico: `az rest --method get --url
  ".../subscriptions/<id>?api-version=2020-01-01"` (el activity log NO lo registra).
  Aritmética: crédito ~US$150/mes contra US$6,544/h de `erdos2` ⟹ ~23 h/mes.
  **★ Ariel dice que la VM vuelve el 22/08.** VMs: `erdos2` (F80als_v7, 80 cores,
  `ERDOS_WUS2`/**westus2**, suscripcion **Visual Studio Enterprise**
  del tenant innerBI — ⚠ NO la MPN; refrescar con `az account list --refresh`, el cache
  miente. Reconstruida: **sin ortools ni Julia**, Ubuntu 24.04 sin pip ⟹ hace falta
  `apt install python3-venv` + venv) y `erdos` (F16als_v7, 16 cores,
  `ERDOSGROUP`/eastus2, **auto-shutdown 19:00**). Clave
  `secretos/erdos_key.pem`, usuario `azureuser`.
- **Blob vigente:** cuenta y contenedor en `secretos/infra_azure.md` (no se versiona).
  ⚠⚠ **`~/subir.sh` y `~/vigia_blob.sh` NO EXISTEN en la `erdos2` reconstruida** (22/08):
  hay que bajar por `scp` a mano o recrearlos. Con la VM apagada el disco no se lee, asi que
  **todo resultado se baja ANTES de desalocar**.
- ⚠ `certificar_hom.py` tiene `num_search_workers = 8` HARDCODEADO: en `erdos2` deja 72
  cores ociosos.
- ⚠⚠ **Procesos largos en la VM**: `setsid nohup ... &` dentro de un `ssh` **no siempre
  sobrevive** (si muere la tarea local que lanzó el ssh, cae con ella) y la VM se puede
  desalocar **desde otro cliente** (diagnóstico: `~/.azure/commands/`, no el activity log).
  ⟹ salidas: `systemd-run --user --scope`, o primer plano en ventanas `< 110 s`, o partir
  el trabajo en celdas cortas — **siempre** con salida incremental + `~/subir.sh` por celda.
- ⚠⚠ **`erdos` tiene auto-shutdown de DevTest Labs a las 19:00 (UTC−3)**: toda corrida sin
  guardado incremental que cruce esa hora **se pierde entera** (costó siete corridas de
  4–7 h el 16/08). Antes de lanzar largo: posponer el schedule o agregar guardado por celda.
- ⚠⚠ **En LOCAL, un `&` de bash muere con la tarea de fondo que lo lanzó** (mismo mecanismo que
  el `setsid nohup` de la VM): matar/parar el comando de fondo **mata los hijos**. Costó tres
  corridas de 35 min el 04/09. ⟹ para largo en local: `powershell Start-Process ... -WindowStyle
  Hidden -RedirectStandardOutput`, que queda desacoplado. Y **salida incremental con `flush`**:
  un programa que imprime todo al final deja el log en 0 bytes y no se puede leer el avance.
- ⚠ **Nunca editar un script mientras se está ejecutando** — vale para bash (lee por offset) y
  **también para Julia**: editar el `.jl` con corridas vivas las mata con `ReadOnlyMemoryError()`
  (costó dos corridas de 40 min el 04/09). ⟹ para corridas largas, **copiar el script a un
  snapshot inmutable** (p. ej. el scratchpad) y lanzar desde ahí; el repo queda libre para editar.
- ⚠ **Julia**: no admite `cond && f()` con `@__FILE__` al top level, ni `x = ...` en soft
  scope dentro de un `for` al top level ⟹ envolver en `if ... end` y en funciones.
  ★ Para validar un port contra Python con tolerancia 0: **replicar el RNG** (MT19937 de
  CPython — `pyrandom.jl`, 20/20 validado) o grabar los sorteos y consumirlos desde Julia.
- Solvers, comparados: **CP-SAT** es el mejor (paraleliza solo); **HiGHS se queda sin RAM
  antes que sin tiempo**; **Chuffed** gana 1,47× en UNSAT pero pierde 3,16× en SAT;
  **Gurobi** queda sólo para `computeIIS`.
- ⚠ Trampas chicas ya pagadas: `secretos/storage.txt` **tiene BOM** (`az` falla con
  `Failed to parse`; hay que sacarle el BOM con `tr -d` antes de usarlo) · `scp` con varias rutas
  remotas entre comillas falla (bajar de a una) · `rng.integers(0, 1 << C(m,2))` **crashea**
  en `m ≥ 12` (usar moneda por par) · `refute_half` corta en la primera instancia que
  refuta, así que su índice **no** es el 0 (comparar índice por índice).

## ⚠ (RAM) / la vara — 23/08: la jornada fue en buena parte REDERIVACION

⚠⚠ Anuncié como hallazgos dos cosas que **ya estaban probadas en el repo**:
- **«la vara es un Krawtchouk»** y **la factorización del signo** → `TD_reparacion_2026-08-09.md`
  §3, **Lema TD-F, 0 fallas sobre 4348 tests**, incluyendo `T = e_{k−w}(χ) = K_{k−w}(N;|Ω|)`
  y la forma `ρ^{k−w}` **con su término de error**.
- **la refutación de `|K̂_t| ≤ |ρ|^t` punto a punto** → `R1_teorema_estabilidad_2026-08-17.md`
  §5 («falla siempre en `k ≈ m/2`»). Y su §3 ya decía que es **el mismo Krawtchouk** que el de
  `Σ^{1/k}`. Además `sigma_core.jl` tenía `kraw()` como **control G2, tolerancia cero**.
⚠ **Causa raíz: no grepeé `Krawtchouk`** antes de anunciarlo — la regla del repo, aplicada
cinco veces bien ese mismo día y salteada en lo más grande. Detalle y citas: la cabecera de
`documentos/vara_krawtchouk_2026-08-23.md` (dos correcciones).

✓ **Lo que SÍ aporta la jornada** (poco, y real):
- **(8b)**: `N_max/N_min = O(1)` en la rebanada, por McKay–Wormald más `Σ(d−d̄)² ≤ 16k`
  — la cota predice el medido dentro del 10 %, y basta `k^{O(1)}`. ✅ **CERRADO 26/08 con
  la cita leída (MW1990 EJC 11 + LW Thm 1.4) y el paso clave explícito (`Σd` fijo ⟹ el
  lineal cancela): `documentos/vara_8b_cita_2026-08-26.md`.**
- un **lema elemental** para el Krawtchouk binario: `|K_n^{(M)}(m)| ≤ (2^M/π)B(·,·)`, uniforme
  en `n`, tres líneas (Cauchy en `|z|=1` + Beta), ajustado en el caso central.
  ⛔ **Pero es inútil para el `M_t` del teorema de estabilidad** (ahí `t ≈ log m` y la cota
  queda floja por órdenes de magnitud: `3,4e4` contra `0,33`). **Vale como ENTIERRO.**
- verificaciones exhaustivas independientes, 0 fallas contra las del repo.

⇒ **el estado de la vara NO cambió hoy**: sigue donde lo dejó `R1_teorema_estabilidad` el
17/08, con `M_t(ε,m)` **medido** y no probado, y T2 condicional.

## ★ (1r) atacado el 26/08 — `documentos/vara_1r_eta_2026-08-26.md`

- **Lema η± (NUEVO, Probado + gateado)**: `|Π(F)| ≤ 1` siempre (el `η = ±2` de la cota
  a-priori NUNCA ocurre; lo mejor previo era `|Π| ≤ 2`). Sobre la compatible `η_F = ±1` con
  signo constante en ≤ 4 sub-rebanadas `(Δ, π_a)` ⟹ `T = Σ σ·S` **sin `η`**, `Σ|η| = #𝔉`,
  `R_Π = 1`. Prueba de 4 líneas; exhaustivo `k ≤ 5` + cruda independiente, 0 fallas, 5
  anclas exactas. Cierra dos medidos-no-probados del repo (`P1_transferencia` `|η|=1`;
  `ncl_max = 4` de `verificar_TD_salidab`). ⟹ **el «controlar `η_F`» de (1r) está DISUELTO**
  y el bloqueo de `PARA_CERRAR_RAM` §8 no existía (`η_F` explícito = `exacto_w2.jl`).
- **Identidad por host (0/809)**: por rebanada `sg_F = cte·(−1)^{|J₀∩S(F)|}` ⟹ **(1r′)**:
  lo ÚNICO abierto es la equidistribución de la paridad del alto-set sobre la familia
  ventaneada del host — mismas coordenadas que el ensemble (pasos 3–8).
- **Primera medición de (1r) con `η` real** (`vara_1r_host.py`, `k = 6–8`, `m ≤ 44`):
  gnp `0,74 → 0,66` decreciente, primer punto FUERA del piso a `m = 44` (`0,659` vs piso
  `0,554`), twin separa (hasta `1,0000`); vara `0,94143` con margen. La tasa host (≈0,66) >
  ensemble (≈0,52): es la discrepancia (1r) medida del lado host, y las dos cumplen.
- **Eslabón 2 identificado (Abierto)**: 2-swap exacto por host ⟺ **cuádrupla aditiva de
  filas restringida a `F`** ⟹ la disponibilidad de switching es energía aditiva del espacio
  de filas — el objeto de rama B/(LOW-W). Twin = energía máxima = tasa 1 (el control);
  la negación empuja a `χ_{J'}` casi-constante ⟹ rama boost.
- ★★★ **Segunda iteración (26/08): `documentos/vara_1r_tipico_2026-08-26.md`.**
  **(a) 8b PROBADO con la cita leída** (MW1990 EJC 11 + LW Thm 1.4; `Σd` fijo ⟹ el lineal
  cancela; `vara_8b_cita_2026-08-26.md`). **(b) Lema (1r-indep)**: condicionado a las filas
  ancla, `X_R` es medible respecto de `G[R]` ⟹ cores disjuntos independientes. **(c) El
  modelo de cero parámetros clava lo medido (0,7–5,9 %)** y su control refutó mi atribución:
  el límite `m→∞` de la celda NO es la media firmada global — es la **media condicional al
  ancla** (nivel 0,110 ⟹ tasa 0,576; el host midió 0,583). **(d) ★ LEMA DEL COLAPSO
  (Probado, 2 líneas + 21.980/21.980 en enteros)**: `Σ_{Σn=s} Π_j K_{n_j}^{(M_j)}(m_j) =
  K_s^{(k)}(w)` para TODA partición ⟹ bajo `N=1` la media condicional firmada es el
  Krawtchouk global, independiente del ancla ⟹ **la advertencia de §9 de `vara_krawtchouk`
  (tasa condicional «creciente» 0,604→0,654) está RESUELTA bajo `N=1`**: era el precio del
  `|·|` adentro; franja media → ½, `w` chico polinomial = regalable (como ya sabía el repo).
  ⟹ **(1r′) típico reducido a**: (n1) la suma firmada bajo el tilt suave de `N` real
  (analítico, concreto) + (n3) segundo momento estándar género KSW. Adversarial: dicotomía
  boost, con el término exacto nombrado.
- ★★ **Tercera iteración (26/08): (n1) CERRADO — y a la noche quedó PROBADO** (el Lema
  Beta-tilteado escrito con constantes explícitas: `C(ε,c) = e^{c/(2σ)}+2+C₀`,
  `σ = e^{−1/(2ε)}/2`; único insumo externo: la cita MW/LW de `vara_8b_cita`) —
  `documentos/vara_n1_tilt_2026-08-26.md`. El tilt de MW es **producto por clases** (lineal
  en `n`, §12) y el tilt común **cancela** entre numerador y denominador ⟹ sólo queda un
  diferencial `1+O(1/k)`; el colapso tilteado lo acota el **Lema Beta-tilteado** (esquema
  de 3 regiones, verificado plano en `k`, `C(c) ≤ 2,1` hasta `c=2`); y el error aditivo de
  MW monta sobre la envolvente L¹ (tasa `0,557 → ½`) — **la obstrucción de §13 no aplica**
  porque la envolvente ya cumple la vara. Punta a punta con `N` exacto a `k = 8,10,12`:
  tasa firmada `0,51–0,58`, residuo del tilt `0,098 → 0,019` (decae como MW predice), cota
  ensamblada domina. ⟹ `s_∞(ancla)` del ensemble puro con `N` real: **tasa `½+o(1)` en la
  franja media**. ★★ **Y (n2) cierra POR COMPOSICIÓN** (paso 5 riguroso + n1 puntual por
  ancla) ⟹ **la cadena sobre el ENSEMBLE COMPLETO está completa como reducción probada**
  — el enunciado honesto de §41 —, tasa `½+o(1)`, `w` chico regalable. De (1r′) queda SOLO
  el lado host: típico = (n3) 2º momento KSW (escritura); adversarial = el Walsh-tope de
  los conteos por traza `h ↦ N_h` (el puente «casi-regularidad ⊥ paridad» de TD_cierre =
  dicotomía boost) — **el único ítem de investigación restante**.
- ★★★ **Consolidado (26/08 noche): `documentos/vara_teorema_ensemble_2026-08-26.md`** —
  el Teorema T-ens (la vara sobre el ensemble, tasa `½+o(1)` en franja media, PROBADO dado
  MW/LW leídos) con el mapa paso→lema→script completo. ⚠ Y una etiqueta corregida al
  testearla escribiendo: **(n3) NO es «escritura»** — la decorrelación de pares
  `P_t ≤ γ^t P²` pide MW con vértices anclados (TÉCNICO estándar, no rutina).
- ★★ **(n3) REDUCIDO a un lema con esquema clásico y test pasado**
  (`documentos/vara_n3_decorrelacion_2026-08-26.md`): el ensamblaje cierra en dos
  regímenes QUE SE SOLAPAN (`t ≤ ln m/2lnC` por fibras; `t ≥ Θ(lnln m)` por la cruda), y
  el único insumo es el **lema de fibras** `P(compat|G[S₀]=H) ≤ C^{t²}·P` — switching
  agregado MW, verificado exhaustivo a `k=6,7` (`max ratio 1,5/3,9` a `t=2/3`, NO crece
  con `k`). Con eso el puente típico queda probado y TODA la vara pende del término (3).
  ★★ **27/08: (SW-2) TÍPICO PROBADO Y GATEADO + doble reducción de régimen**
  (`documentos/vara_sw2_probado_2026-08-27.md`): (1) el lema de fibras sólo se consume a
  `t ≤ Θ(log k)` (el crudo cubre el resto) con tolerancia `e^{o(k/log k)}` por flip
  (⚠ NO `Θ` con constante libre — gate; y la cte exige FIJAR β, el `Θ` anónimo de `1/P`
  en n3 §2) ⟹ basta la forma DÉBIL de (SW-2); (2) igual quedó probada la FUERTE en el
  caso típico (`e^{−Θ(δk²)}`), por switching monótono en `σ`: inanición del backward +
  presupuesto de grados; MCMC a `k=20` (cola −78 bits vs criterio −20; 0/989 sin
  forward). **Gate (3 agentes): 1 bloqueante de ENUNCIADO (faltaba la hipótesis `t ≤
  δ₂²q̄/16`; contraejemplo ejecutado) + 6 graves, todos corregidos** —
  `documentos/gate_sw2_2026-08-27.md`. ★ La **Ruta A** (McKay 2011 Thm 7, subgrafo
  INDUCIDO, arXiv:1002.3018 — cita leída textual, PDF archivado, «⋯» verificados,
  Corollary 8 como cita directa) quedó escrita y **GATEADA (27/08 noche): 1 BLOQUEANTE +
  2 graves** — ⚠⚠ **«(SW-2w) DISUELTO» RETIRADO**: la composición mezclaba dos umbrales
  de salvajismo (`Ω` a banda `εq̄` vs el spread `O(n^{1/2+ε})` que Thm 3 EXIGE en todos)
  y el barrido de umbrales muestra que ninguno repara pinneo + ruteo a la vez
  (`s·τ² ≤ k^{3/2+3ε}` vs `≫ k²log k`, incompatible para `ε < 1/6`); la banda
  `(k^{1/2+ε}, εq̄]` quedaba sin ruta. Correcciones aplicadas: la Ruta A vale como lema
  del caso TODO-MODERADO (`C = 2`, `t ≤ k^{1/5}`); la portadora es la **RUTA B**, y
  (SW-2w) tiene ahora un **esquema combinado** (mini-pinneo de las `≤ t` filas de
  `S₀∩W` — sin Thm 3 — + cota trivial base 2 + flips de Ruta B con extremos típicos),
  por el que TAMBIÉN se recupera la β-independencia (`t₁ = Θ(k)` vía la C absoluta del
  switching). `vara_rutaA_mckay_2026-08-27.md` §2ter′/§3. ⚠ Test de forma a k=7:
  criterio (F-2) FALLADO y declarado (correcciones Θ(1) a k chico). Residuos de (n3):
  **gate del esquema §3** + **escribir (SW-1)** + encaje en (n3).
- ★ **El término (3), partido en arquitectura (3a)+(3b)**
  (`documentos/termino3_arquitectura_2026-08-26.md`): `T = T_null + T_Δ`. **(3a)** `T_null`
  colapsa con la MISMA maquinaria (colapso MULTICLASE probado + 251/251 en enteros; falta
  el tilt de `W̄(c)`, análogo de n1); su degeneración ⟹ (H) ⟹ boost. **(3b)** `T_Δ` está
  MEDIDO (gnp ≈ 0, twin = el excedente) y su blanco es la contracción de `|T_Δ|²` contra
  las cotas `lem:E0` que Gate 3 §8 derivó DESDE RAMSEY — el corazón técnico restante.
  ⟹ el ítem de investigación son ahora DOS lemas concretos con insumos nombrados.
- ★ **Forma final del eslabón 2** (`documentos/eslabon2_forma_final_2026-08-26.md`): mod 2,
  `T = ±Σ_{F ventaneado}(−1)^{|F∩supp(x)|}` con **`x = ⊕_{i∈J₀} r_i`** ⟹ el objeto host es
  la correlación de la familia ventaneada contra un carácter **(H_w) nativo del aparato**.
  Tricotomía: (1) `x` sesgado ⟹ boost (construido, 8×) · (2) familia libre ⟹ Krawtchouk en
  `N₋` (Probado, Contraste TD_reparacion) · (3) ventana ⊥ carácter — **lo ÚNICO abierto de
  toda la vara**, con estrategia nombrada (expansión de la ventana en caracteres de
  aristas: término libre = (2), correcciones = sesgos `(H_{w'})` ⟹ o vara o boost).
## ★★ 01–02/09: el TEST ADVERSARIAL de la dicotomía de (RAM) — `documentos/vara_adversario_dicotomia_2026-09-01.md`

- **Diagnóstico**: la pared de la vara es UN lema, el mismo desde el 09/08 (`TD_cierre` §4:
  alineación ⟹ sesgo `(H_w)` vía conectividad de 2-swaps en un host FIJO). Todo lo probado
  del 23 al 27/08 es el ensemble aleatorio, donde la vara nunca estuvo en riesgo. **La torre
  de switching (n3/SW-1/SW-2/SW-2w/Ruta A/B) queda CONGELADA**: no está en el camino crítico.
- **El test** (nunca hecho): recocido sobre HOSTS maximizando la alineación (1r′) con `η`
  real, bajo en-clase (CP-SAT) + sesgos XOR a nivel gnp + densidad `[½, 0,544]` + cores.
  `codigo/vara_adversario_host.jl` (Julia, port validado 16/16 a tolerancia 0).
- **Resultado**: con grados libres el adversario infla a `m = 28` (+0,09..+0,19, certificado
  en clase) y `m = 32` (+0,03..+0,08), decreciente en `m`; las palancas son **densidad** y
  **heterogeneidad de grados** — las dos FUERA del host preprocesado ((P1) Lema COMP,
  (P2) `(1+ε)`-casi-regular). **Con la ventana de grados impuesta la ganancia desaparece**
  (6 corridas, −0,02..+0,02) y ni gemelos exactos mueven más de +0,10. ⟹ **la dicotomía
  sale sin contraejemplo chico, y la casi-regularidad (P2) pasa de normalización a
  HIPÓTESIS ACTIVA que el lema faltante tiene que usar.** Cuando hay alineación es GLOBAL
  (no local, no del carácter `x`) y viene con concentración de cores en menos celdas.
- ⚠ Alcance: `m ≤ 32`, `k = 6`; a `m ≥ 36` la SA de flips pierde poder (se apaga aun a 30
  pasos/arista) — para `m` grande hace falta otro buscador (2-swaps que preserven grados).
- ⚠ Trampas de instrumento pagadas (todas en la nota): panel fijo sobreajusta (→ remuestreo
  con números aleatorios comunes); caps relativos a gnp dejan pasar densidad 0,6 y grados
  6–22 a `m = 28`; el `continue` de un rechazo se comía el checkpoint; la SA despega TARDE
  (últimos 30 % de pasos, `T ≲ 10⁻³`); 35 Julia en paralelo agotan la RAM (16 cores, 15 GB).

## ★★★ 02/09: el LEMA DEL LADO HOST, partido y con mecanismo — `documentos/lema_host_casi_regular_2026-09-02.md`

- Sobre la familia compatible, `par = Π_i b_i + corr` (`b_i` sesgo marginal del bit alto de
  cada ancla). **Medido (L0, 10 hosts): toda la alineación de las palancas grados/densidad
  es MARGINAL (60–100 % de `Λ`); la correlación queda en el piso (0,03–0,05) salvo en el
  twin (correlación pura = boost).** ⟹ el lema es (L-marg) ∧ (L-corr).
- ★ **(L-marg) tiene mecanismo con fórmula cerrada, verificado 13/13 (L1; a `m=48` corr
  0,89–0,91, pendiente 1,00–1,15)**: `b_i = (1−ρ_i)/(1+ρ_i)` con `ρ_i` el cociente
  hipergeométrico de dos puntos en el valor CLAVADO `{j_i, j_i+1}` del ancla (sobre la
  compatible, AGREGADO por celda — por rebanada varía `e^{±0,7}` y promedia a 1; en el
  centro `b_i ≈ 1−2p_i`, el término coherente). La palanca de grados = el valor clavado cae
  en la cola (`|z|` 0,96 vs 0,58 gnp). **En la clase casi-regular `|b_i| ≤ c₁ε + c/√r ≤ ½`
  ⟹ `Π|b_i| ≤ 2^{−w} ≪ 0,947^r` en toda la franja media.** Falta UN paso: «condicionar por
  la compatibilidad no corre el cociente» = el tilt-producto de (n1) llevado al host = (3a).
  Ahí entra (P2) explícitamente.
- **(L-corr)** = (H1)/(H_2) por construcción (gemelos ⟹ bits iguales ⟹ correlación 1);
  medido consistente con 0 fuera de gemelos. Falta la versión cuantitativa, misma maquinaria.
- ⟹ el «término (3)» dejó de ser monolítico: es marginal-hipergeométrico + correlación-gemelos.
- ⛔ **La evaluación «estructural» del mediodía está RETRACTADA** (olvidé (H2)). ★★
  **`documentos/rareza_sesgos_H2_2026-09-02.md`: (RB) rareza de sesgos de TODO orden `j ≤ k`
  con exponente `1 − b₀ = 0,8 > c = 0,52`, PROBADO desde (H2) con piezas del repo (En-K +
  W1 + C1-E-c; identidad 0 fallas, cota 19/19), y por Parseval la uniformidad `k`-local de
  conteos de patrones en RMS `m^{−0,07}` para `S` típico (condición `c < 1 − b₀`).** Es la
  entrada que el switching de (L-marg) necesita. ⟹ **la vara del lado host queda REDUCIDA a
  un switching agregado con entradas probadas** (género n3/fibras); falta escribirlo:
  (a) selección de patrones de `x ∈ R`, (b) TILT `O(1)`, (c) empalme layer-cake. Sin
  obstrucción estructural identificada. ⚠ Lección: al evaluar viabilidad, listar TODAS las
  hipótesis del teorema antes de declarar «no se puede».

## Gate 3: CERRADO (22/08) — `documentos/GATE3_cerrado_2026-08-22.md`

2 bloqueantes + 7 graves + 8 menores. El paper compila 0/0 (33 pp) y el **PDF renderizado**
está verificado. **Tres arreglos son resultado nuevo, no corrección de texto:**
- **§8 dejó de ser condicional**: las dos cotas (`(B²)_uu ≤ cm`, `‖B‖_F² ≤ cm²`) **se siguen
  de Ramsey** vía `q = Ω(1/(C log C))` de Erdős–Szemerédi (Lema `lem:E0`, dos líneas). El
  estrella `K_{1,m-1}` no las refutaba: **está fuera de clase** y la misma cota lo explica.
- **la banda de `(LOW-W)` es `|f_W|`**, o sea incluye **anti-gemelos**, que el argumento
  viejo no cubría. `r_i ⊕ r_j ∈ {0,1}` sí es equivalencia ⟹ clase = bipartito completo
  ⟹ `≤ 2α`. Gratis igual, factor 2 **ajustado** (`K_{a,a}`).
- **Bukh–Sudakov Lemma 2.2**: el exponente es **`1/5` FIJO** (leído del PDF), no `m^ε` como
  yo había escrito ⟹ el conteo es `O(m^{6/5})` y la banda a `j=2` está abierta **por una
  potencia de `m`, no por un `ε`** — más fuerte que lo que decía el paper.

⚠ Correcciones que tocan números citados: `C_0` es `C_0(η̃,θ)` y lo limpio es **`C_0 < 4,82`**
(el `4,546` es sólo `η̃ = 0,9`) · el cruce simpléctico es **`m ≈ 570`**, no 512, y `Sp(2r)`
sólo existe a `m = 4^r − 1` (255 DENTRO, 1023 FUERA) · la ley de conteo es el **item (7)** de
§9 y es **heurística** · el precedente «sombra mod 2 / two-graphs de Seidel» **no existe**:
lo real es Gallai, y por álgebra lineal sobre `F₂`, que no sobrevive a `Z/q` con `q ≥ 3`.

## Qué correr cuando vuelva la VM (lista del 22/08; registro, no orden vigente)

```
0. ✅ gamma en spread 1: CERRADO Y DECLARADO (22/08). `documentos/gamma_spread1_2026-08-22.md`.
   `F >= 12, 14, 19` certificado por testigo a `m = 24, 32, 48`; pendiente log-log **0,669**
   sobre TRES ordenes. ⚠ A `m = 64` el minimo BAJA a 18 => presupuesto, no `F`, y se corta
   ahi por el criterio prefijado. NO separa 1/2 de 2/3, y el slot [VM-4] se declara asi.
   ⚠ (V-5) sigue en pie: mide un spread-1 TIPICO, no el minimo adversarial que pide (Q).
   erdos2 DESALOCADA. Datos en codigo/resultados_funsearch/gamma_spread1_vm_v3.json
   (las v1 y v2 quedan archivadas y NO se leen).
1. hom certificados por CP-SAT de los hosts que el paper unificado cita
   (2com/4com/mult2 a m >= 1024). ⚠⚠ CORREGIDO 22/08: «los j3/advb/B_adv ya están
   certificados» era FALSO para j3/advb — no estaban en ningún archivo. Certificados
   ahora: j3_m128_d9 (hom=13 ÓPTIMO, DENTRO) y j3_m128_d19 (hom=10, DENTRO).
   ⚠ advb_j3_m256 está FUERA DE CLASE (alpha>=24 vs cap 20, testigo verificado) y es el
   host estrella de §6 => esa fila no es evidencia en clase.
   ✅ j3_m256_d11 RESUELTO EN LOCAL (22/08): DENTRO, UNSAT en las dos direcciones.
2. ★ rama B: adversario que MINIMICE rank_F2(A) con hom certificado, a m = 512, 1024.
   Es lo que decide (RANK-R), y (RANK-R) es toda la jerarquía (LOW-W).
   documentos/R1_ramaB_rango_2026-08-22.md
3. presupuesto >= 2 pasos/arista del halving adversarial a m = 32..44 (ahora para explicar
   el m=40 = 31/40, no para decidir r*, que quedó en 3/4)
4. el pipeline de bloques en banda real (m >= 1024) y la ventana de densidad a m=256 UNSAT
5. ⚠ OBSOLETO, CORREGIDO 22/08: "la vara: la DFT a w >= 2" YA SE HIZO el 16/08 y esta
   entrada desactualizada me hizo equivocar DOS VECES hoy. Estado real de la vara:
   - la especializacion de TD-F' a w=2 esta VALIDADA (exacto_w2.jl, control contra
     p1_puro digito por digito) y la "tension w=2" de vara_w2_tension quedo RESUELTA esa
     misma noche: mi prediccion estaba dada vuelta. documentos/exacto_w2_2026-08-16.md
   - la DFT de w=2 esta validada por discrepancia ACOTADA (no coincidencia: la DFT es un
     MODELO) y es tan buena como la de w=1. documentos/DFT_franja_media_2026-08-16.md
   - franja media medida: rho_eff = 0,0873 / 0,0886 / 0,0864 a k = 12/16/24, PLANO,
     contra la vara 0,910 -- un ORDEN DE MAGNITUD de margen. BigFloat confirma k=24.
   - w=1 y w=2 cruzan la vara, pero son REGALABLES (Lambda_w <= 1 esta probado).
   LO UNICO PENDIENTE: BigFloat a k = 32, 48 para la tendencia. Corre en LOCAL, es Julia
   stdlib, "horas". NO hace falta VM.
   ✅ 27/08: k=32 Y k=48 HECHOS en BigFloat — el item quedo CERRADO. Serie completa:
   rho_eff = 0,0873/0,0886/0,0864/0,0898/0,1043 a k=12/16/24/32/48 (control 0 err.rel).
   ⚠ Lectura fina: los ultimos dos puntos SUBEN (0,0864→0,0898→0,1043); si escala como
   k^θ, θ ≈ 0,27 y el cruce con la vara 0,910 quedaria a k astronomico — pero ya no se
   declara "PLANO" a secas. Margen actual: 9×. dft_bigfloat_32_48.log.
   ⚠⚠ Y LO QUE NO CIERRA CON MAS COMPUTO: esto entrega EVIDENCIA MEDIDA, no un teorema.
   T2 sigue CONDICIONAL. Para incondicional hay que PROBAR la cota puntual de Lambda_w en
   la franja media -- la version EN MEDIA ya esta probada, y pasar de media a puntual es
   matematica, no CPU.
6. la ley del blanco de B8 (Sum f^3 ~ eps^4 m^3/8) a eps <= 0,2: su piso de fluctuación la
   tapa a m <= 96
```

## Estructura

```
README.md, README.es.md  ← presentación pública (inglés y español)
AGENTS.md                ← este archivo (operativo, corto)
MAPA.md                  ← mapa de decisión vigente
review/2026-12-23/       ← ★ estado actual: prueba de #82, hipótesis 4.1/4.3, nota N, borrador v3
docs/                    ← releases, fichas de olas de Factory y figuras del README (img/)
paper/PLAN_unificado_2026-08-22.md   ← plan del manuscrito unificado (agosto)
paper/v3/                ← borrador v3 de arXiv:2608.08169 (LEEME.md)
paper/unificado/         ← manuscrito unificado A+B+R1 (borrador en revisión)
paper/retencion/         ← paper A, reescrito el 25/12 (RESUMEN_envio es del 21/08: no vigente)
paper/publicados/        ← arXiv previos (type-based) + gist_108
paper/ram/               ← esqueleto, gates y validaciones de (RAM)
paper/r1b/               ← esqueleto de B (suspendido)
documentos/              ← notas técnicas, por fecha
historia/                ← archivado, NO se carga en contexto
codigo/                  ← solver, experimentos, figuras
codigo/resultados_funsearch/  ← datos (JSON + logs + los gates)
```
