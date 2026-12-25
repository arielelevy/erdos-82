# MAPA — Erdős #82 — 2026-10-08 (actualizado 2026-12-25)

**#82, 23/12 (objetivo `2f665948`): HAY PRUEBA FORMAL AJENA Y COMPILA. Manda sobre todo «#82 abierto» de más abajo.**
`F(n)/log n → ∞`, de Howe, Huffman, Kohlmeyer y Kruer. Recompilada en erdos4 (Lean 4.36.0): sólo `propext`,
`Classical.choice` y `Quot.sound`; enunciado cotejado con `formal-conjectures`. Informes: `review/2026-12-23/` (A–L y N).
- **Límites:** es un port público, no el original. Sin artículo ni revisión por pares. Gate de un agente (Fable 5.2,
  recompilación propia desde un clon fresco): pasa. Ver `review/2026-12-23/GATE_coordinadora.md`.
- **Es cualitativa:** no da tasa. Siguen abiertos una tasa explícita y `F(n) ≥ n^c`. El techo `O(√n)` no cambia.
  Lectura candidata, no teorema (L, contrastada con el código): daría `F(n) ≥ c·log n·(log₇ n)^{1/5}/(log₈ n)^{6/5}`,
  con `log_k` el logaritmo iterado `k` veces y `c` sin calcular; cuello en `CBS.tilt_window`. Gate de un agente
  (`GATE_L.md`): pasan los exponentes; **no se decidió** que ningún umbral sin leer supere `exp₇`.
  La ola 2, que iba a decidirlo, quedó **PARCIAL** (`review/factory/2f665948b081-ola-2-a.md`): hay listado de
  apariciones y falta la tabla `M_umbrales.md`. Decisión del 23/12: no completarla ni pasarla a otro modelo.
  **Enjambre del 24/12 en `erdos4`** (`review/enjambre/`, 19 frentes): dos recortes **compilan** y llegan al
  teorema final (`choose_sparse`, 02 y gate 15; extracción simultánea, 03 y gate 14), cada gate de un agente del
  otro modelo. Con los dos la lectura bajaría de `exp₇` a `exp₄` (informe 16): **candidata, no teorema**. Cuellos:
  `tilt_window`, `prior_density` y `pattern_uniform`. ⛔ «piso `exp₃`» de L. ⛔ La barrera `O(log² n)` de 05 como
  barrera «de la arquitectura» (gate 17): vale sólo sobre `HasSample`. ⛔ La última fila de la tabla de 04. El
  recorte de 01 compila como lema local (gate 19) y no baja nada. Techo (13; gate 18): sin construcción con
  `F = o(√n)`. 04 y el resto de 05 siguen PARCIAL
  tras su gate (34, 37); 06 tiene tres enunciados falsos (35); 07 pasa (36). **Abierto:** que ningún `∀ᶠ` supere `exp₄`; `c`.
  Etiquetas aceptadas y abiertos: `review/enjambre/LEEME.md`.
  **Gates que faltaban al cierre de `2f665948`, hechos el 25/12 (objetivo `17442acd`, `review/enjambre/TANDAS_3_A_8.md`), cada uno por un agente:** 07 pasa en
  sus cinco puntos (36); 04 y 05 siguen PARCIAL (34, 37; ⛔ «hace falta otra arquitectura»); 06 tiene tres
  enunciados falsos y cuentas que pasan (35); los lemas de 14, 15, 17 y 19 recompilan (58, 59). Línea 1: dos
  lectores por rango y ninguna fila sobre `exp₄`; lectura, no teorema (gate 170, un agente no ciego: pasa como lectura). Línea 3: `Tres.lean` y el recorte de
  `prior_density` compilan con gate (167, 169). Línea 4: ninguna ruta hacia `n^c` avanzó.
  **Ola 2, 25/12 (171 y 172, un agente, no ciego, sin compilar):** 40 y 65 cotejados, `1/ξ` polinomial en `D/σ`; la cota
  exponencial de 65 es sólo de la cadena con `cap_decay`. 68 pasa salvo su segundo orden; 69, con tres puntos sin decidir.
  Abiertos de los cuellos: `tol`, las alturas en Lean (`N(C)`), la rama `SplitLemma`.
  **Ola 3, 25/12 (173 y 174, un agente, no ciego):** 61 pasa en su §2; 60 y 67 quedan PARCIAL. Líneas 3 y 4 cerradas en
  PARCIAL: los tres cuellos siguen y ninguna de las 17 rutas hacia `n^c` avanzó. La tasa con `log₄` sigue siendo lectura.
  **Cierre (25/12):** lectura completa de los 150 informes por la coordinadora, sin cambios de estado. Qué vale y dónde
  se aplicó: `review/enjambre/APLICADO.md`; datos: `review/enjambre/DATOS.md`; figuras y resumen: `README.md`. Mapa de
  los 37 archivos de la prueba: informes 130–166 (lectura). Mejoras de constantes que compilan sin gate (153, 155,
  163 y lemas locales): PARCIAL, ninguna baja una altura. **Paper A:** la hipótesis (i) de `thm:reduction` es **falsa**
  para todo `(ρ,θ)` y el Problema (P) tiene respuesta **no** (testigo `H_2(K_1)`, 8 vértices; para `ρ ≤ ½`, dado McKay
  2011 Thm 3). Revisión ciega de un agente de otro modelo y control de la coordinadora
  (`review/2026-12-25/REVISION_paperA_hipotesis_i.md`). ⛔ `r* = ¾` y `r* ≥ 0,70` de §5.1: `H_{m/4}(K_1)` retiene `½` en
  los siete órdenes. `thm:reduction`, `cor:weak` y `thm:ceiling` quedan vacíos; `thm:band`, `thm:types` y (Q) no
  dependen. Ariel decidió el 25/12 reescribirlo (opción A de `review/2026-12-25/PROPUESTA_cambio_paperA.md`); reescrito y compilado.
  Gate del texto nuevo, de un agente (`review/2026-12-25/GATE_paperA.md`): la parte negativa pasa como lectura; ⛔ la §4.3 no
  pasa, porque el Lema 4.5 que `thm:types` supone es falso para `q ≠ ½`. Corregido en los dos manuscritos
  (`review/2026-12-25/INFORME_correccion_paperA.md`): cita el Teor. 1.4 de la v3. Revisión de un agente: pasa; aplicados
  cinco de sus seis arreglos de redacción (`REVISION_correccion_paperA.md`). Censo de circulantes primos `p ≤ 31` rehecho por
  otro agente (127, gate no ciego); el de regulares de orden ≤ 14 sigue sin gate.
- **Antecedentes** (`review/nube/ANTECEDENTES.md`, un agente): paso 2 de R ← Alon–Linial–Meshulam 1991 (fuente sin
  leer acá); caso de K1 ← Isaev–McKay 2025. Citas propuestas, sin aplicar: `review/nube/CITAS_PROPUESTAS.md`.
- **Q₀ probada** como corolario (`Q0.lean`). El filtro Q₀ ⇒ #82 queda sin objeto; TR no se probó.
- Los corolarios «si `F ≤ K log n`…» con `K` fijo son vacuos para `n` grande. E₁, (P) y B₂ valen en forma cuantitativa.
- **Hipótesis 4.1 de la v2:** probada (H), con gate de un agente; usa Barvinok–Hartigan, Teor. 1.4, cotejado con
  el texto. **4.3:** probada (I + K, LLT de una copia para `K_y − E_I` sobre Isaev–McKay 4.4), con gate de un
  agente por lectura. El Teor. 1.4 de la v2 queda sin hipótesis. **No sale del repo sin gate multiagente.**
  Segundo gate, de sesiones en la nube sobre `2bd65b8`: H y K1 pasan (`review/nube/GATE2_H_K1.md`) y 4.3 pasa
  con H y K1 supuestas (`review/nube/GATE2_4_3.md`). Cada uno es de un agente y vio los «pasa» de las cabeceras,
  no los gates. Todo es asintótico: K1 no se puede invocar a tamaños de cómputo. El multiagente no se da por cumplido.
- **Solapamiento lineal (N):** 4.3 vale hasta `κ ≤ c₀y` y da `F(G) ≥ c√n` a.a.s. en el modelo aleatorio, con
  `c` sin calcular. Gate de un agente (`GATE_N.md`): pasa. Charroin ya reclama ese orden en su borrador: no
  presentarlo como novedad. No dice nada de `f(n)`. **No sale del repo sin gate multiagente.**
  Las ventanas disjuntas también son suyas. N ya está en `v3_propuesta.tex` (`GATE_v3.md`, un agente: pasa).
  **Manuscrito v3 entero y compilado el 25/12:** `paper/v3/main.tex` (`review/2026-12-25/INFORME_v3.md`). Gate del
  manuscrito, de un agente de otro modelo: pasa como lectura (`review/2026-12-25/GATE_manuscrito_v3.md`);
  los hallazgos menores están aplicados (`INFORME_menores_v3.md`).
  Su material nuevo, apéndice incluido, **no tiene revisión a mano**, y el texto lo dice.
  Segundo gate de N, de una sesión en la nube (`review/nube/GATE2_N.md`): pasa con H y K1 supuestas, y la v3
  enuncia lo mismo que N. **Aplicado en la v3 el 25/12:** la salvedad de que la 4.3 se prueba con `K₀` donde la v2
  pedía `1+o(1)` (informe 123 §3) y la nota de que la forma de la Prop. 4.3 tampoco es nueva (118). Estado y
  pendientes: `paper/v3/LEEME.md`. `c` es vacua a todo `n` accesible.
- Ramas R y V (`c540774b`, ola 2): los dos primeros lemas están **probados, con gate de un agente**
  (`review/2026-12-23/ramas_RV/GATE_RV.md`). R: diversidad + Fourier. V: reducción a E₁. Bajo `F ≤ K log n` las
  dos son vacuas para `n` grande, y ninguna acerca una tasa. Ariel aceptó la ola el 23/12 con un desvío: un solo
  frente (Sonnet 5.6) hizo R y V, sin el reparto de modelos pedido ni adversario cruzado.

**CAMINOS NUEVOS, olas 0–2 (14/12, objetivo `c540774b`, modo investigación). Papel, sin cómputo.
Gates de un agente: otra sesión del mismo modelo que la autora.**
Nota: `documentos/caminos_nuevos_2026-12-14.md`. Evidencia: `review/2026-12-14/caminos/`.
- **B₂ débil, caso simétrico.** Probado con gate de un agente (`GATE_B2_E1.md`).
  - En el modelo de dos copias con `B` simétrica, `M ≥ ln N/(16384 ρ ln(e/ρ))` según la autora; el gate da 10240.
  - Consecuencia: `F(R_B−v) ≤ K ln n ⇒ h = Ω(n²)`.
  - No cubre `B` asimétrica (allí `n²/log n`), TR ni #82.
  - El revisor ya había leído la prueba antes del gate y lo declara.
- **E₁, lejanía modular.** Probado con gate de un agente: `F(G[W]) ≥ c ln b · ln r`.
- **(P), primos robustos.** Probado con gate de un agente: `F(G) ≥ c ln(n/p)·min{ln(n/p), ln(n²/h)}`.
  - En particular, F chico fuerza un primo de orden `n·exp(−O(√ln n))` aun a `o(n²)` ediciones.
  - La parte cualitativa de E₁ y de (P) sale de la diversidad de Bukh–Sudakov y NST (arXiv:1609.01705, teorema 2.2).
    **No se atribuye novedad.**
- Parciales con crítica, sin gate: A₁, F₀ y D₁. Refutado: el lema CL de la coordinadora.
- ⛔ **Refutados los tres primeros lemas del objetivo**, con gate de un agente (`GATE_A0_B0_C0_T_P.md`, 23/12):
  - **A₀**, extraer grupos con cruces constantes si `D ≤ q`. La extracción con `st ≤ b/32` sí vale.
  - **B₀**, la versión suficiente con `B` asimétrica: hay testigo con `h = Θ(n²/log n)`.
  - **C₀**, homogéneo de orden `p^δ` en circulantes primos con `r ≤ 2^√(log p)` tramos. El mínimo de `log hom` es
    `Θ(√log p · log log p)`, y eso todavía da Q₀ en esa clase. C₁ (regulares no homogéneos) sigue abierto.
- Olas 3–4: caminos T y P **CORTADOS** con sus lemas probados (`RAMA_T.md`, `RAMA_P.md`), gate de un agente en ese
  mismo informe. No acercan #82: T deja `F ≥ 2m` y a P le falta una fuente de pares en primos difíciles.
  Ese P no es la reducción (P) de arriba. Las ramas R y V están en la cabecera.

**OBJETIVO 13/11, olas 1–4 (gate G de un agente, 10/12, Sonnet; `documentos/objetivo_2026-11-13/G/INFORME.md`:
0 bloqueantes, 2 graves con arreglo, 8 menores). #82 sigue abierto; nada acerca la cota inferior.**
- **Teorema A** (spread ≤ 2, no constante, densidad constante ⟹ `F ≤ m^{2/3+o(1)}` w.h.p., todo
  `k ∈ [m^{2/3+δ}, m]`): **probado módulo gate de un agente** (0 graves). Corolario A-h₁ (spread 2
  balanceado ⟹ `h₁ ≤ m^{2/3+o(1)}`): igual, **con el arreglo G-A1** (A7 sobre ventanas de grados).
  Reemplaza a (LOC)/(LOC\*) en P9, P10 y G1. No cubre `rm1` tal como se generó, `q → 0`, `k < m^{2/3}`.
  Hueco de literatura H-3F (bipartito denso desbalanceado) verificado contra el PDF. Es techo de Q.
- **Q₀:** probada el 23/12 vía #82 (cabecera); TR sigue sin probarse. B1–B7 y
  `FILTRO_2` correctos (gate de un agente). El censo (`q(13)=q(14)=5`, circulantes primos ≤ 31,
  `p = 19`, `±{2,4,5}`, 8 < 9) sigue **cómputo del autor sin gate**: PENDIENTE-VM.
- **(ZS):** la dicotomía (DIC) está **refutada en `s = 2`**, con familia infinita en la franja de conteo
  (W5 × {0,1}^r); **con `s` creciente, sin testigo y sin probar** (G-C1). No se afirma equivalencia con
  RAM. El host 12-regular de 26 vértices es correcto en papel y se reprodujo en erdos4 el 14/12
  con el auditor del autor (no es gate independiente).
- `gate_g.py` **corrió en erdos4 el 14/12**: 36 OK liviano, 38 OK con `--pesado`, 0 fallas. No cubre el Teorema A,
  los mínimos `q(13)` y `q(14)` ni los circulantes 23, 29 y 31
  (`codigo/objetivo_2026-11-13/G/qa/erdos4-2026-12-14/LEEME.md`).
- PENDIENTE-VM: sólo `reverificar_qa` del QA de la ola 2; sus trazas están en erdos3, deshabilitada por crédito (10/12).

**RONDA 13/11 (olas 4–5; gates de un agente). #82 sigue abierto.** Siguiente objetivo y
diagnóstico: `documentos/objetivo_2026-11-13/OBJETIVO.md`. Cambios sobre lo de abajo:
- ⛔ TC-2 deja de ser el caso mínimo: su clase se vacía bajo Q con `h₁ > (L ln m)^{1/γ}`, y
  `h₁ ≥ m/2` en spread 2 está sólo medido (`n ≤ 11`). Caso mínimo nuevo: **Q₀** (todo regular
  `R` tiene un inducido regular de orden `ω(log m)` que evita un vértice dado; `R − v` tiene
  spread 1 y `R[S]` es regular sii `deg_{V∖S}` es constante en `S`). Filtro no decidido (arriba).
- ⛔ P9 de la ola 4 como estaba escrito (GA, testigo `h₁ ≥ m−1`); (LOC) pasa a (LOC\*): todo
  `k ∈ [m^β, m]`, secuencia balanceada. Superado el 10/12 por el Teorema A (arriba).
- ⛔ «El gadget de spread 2 no puede ser sustitución»: N1 sólo con cociente regular (GB).
- P4 (ola 4, gate GA sin hallazgos): #82 equivale al endgame en spread lineal `spr ≤ η m`.
- La técnica de AKS es un halving unilateral de `Δ`; no cruza al spread (P1; barrera `H_r`).
- Medido (reproducido por GA): `ds1`, `rm1`, `ds2` no se separan de `G(m,½)` hasta `m = 40`;
  el primer momento explica `F(G(m,½))` desde `m ≈ 20`. Buscador sin poder contra `Q_t`.

**FACTORY 11/11 (13 frentes Claude, tres olas; PAUSADA por Ariel).** Estado y retractaciones:
`documentos/factory_2026-11-11/CIERRE.md`. Nada con gate multiagente; lo máximo es autor + gate
de un agente independiente. **#82 sigue abierto.** Lo que cambia en este mapa:
- **`P_L` con pareja fija equivale a #82 en todas sus formas**, sin endgame: `θ=½` (lema `H_r`,
  constantes mejoradas: `½+1/(2r)`, `F=2rF(G)`), todo `θ ∈ [½,1)` (C2, gate G1) y `θ < ½`
  (T3, prueba reparada por G1, gate G4). ⟹ el «Abierto P_L» del paso 3 de la cadena sólo sigue
  vivo en la forma de **pareja variable por host o descenso con control de spread** (Teorema U
  de C, gate A2), siempre con Q.
- ⚠ «Restringido a inducidos de primos» a secas no restringe: todo grafo es inducido de un
  primo; hay que fijar la familia (G4).
- ⛔ Enterrados con testigo: EST sin cláusula de spread; «toda obstrucción es sustitución»
  (`Q_t` cíclico/bent es primo y retiene ½); COLAPSO A1 (grafón T4 de B2); cota 3/5 en cografos
  (orden 17, E2).
- **Núcleo duro:** halving en hosts casi-extremales de spread chico = endgame. Caso mínimo
  **TC-2** (spread 2 → spread ≤ 1 con `(1+ε_L)/2`). Medido sin decidir: a `n ≤ 28` spread 2
  fuerza `F ≈ 0,4n`; el recocido por volteos no tiene poder desde `n = 16`.
- Bibliografía: AKS Prop 2.2 ya itera halving de `Δ`; citarla. `erdosproblems.com/82` sin
  verificar a mano (403).
- VM de esa ronda: `erdos3`; al 23/12 se usa `erdos4` (`AGENTS.md`). **Cómputo nunca en la PC local.**

**RONDA CERRADA por Ariel.** Estado final: `documentos/equipo_2026-10-08/CIERRE.md`.
El texto inferior conserva la evolución de la ronda; encargos «en curso» o «pendientes de
contraste» se leen con las actualizaciones posteriores y no activan trabajo nuevo.
Avance principal: 7/12 uniforme para Q4[R_r[G]], revisión independiente de Sol sin bloqueantes;
sin gate multiagente ni cierre de #82. Disponibilidad general y endgame siguen abiertos.

**Desde acá, registro del 08/10: «#82 abierto» ya no rige (cabecera).**

Estado operativo integrado por Codex desde la tanda 2 del 07–08/10. **#82 seguía abierto.** Esta actualización no recertifica los resultados heredados ni aumenta sus etiquetas.

## Lectura (orden de esa etapa; hoy: `AGENTS.md` y la cabecera de este mapa)

`AGENTS.md` → `PLAN_2026-08-22.md` → este mapa → `documentos/equipo_2026-10-08/RONDA.md`.
El contrato del manuscrito sigue en `paper/PLAN_unificado_2026-08-22.md`, sujeto a correcciones posteriores. Objetivo: `f(n)/log n → ∞`. RAM congelada; no publicar papers intermedios.

Se retiró `PARA_EL_QUE_SIGA.md` de la raíz a pedido de Ariel: los certificados se conservan íntegros en `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`. Leerlos por tema, no como estado vigente. Mapa anterior: `historia/mapa_archivo_2026-10-08.md`.

## Resultado de la tanda 2

Todas las notas F1–F5 están en `documentos/equipo_2026-10-07/`; registro: `TANDA2_PIZARRA.md`.

| Resultado | Estado y fuente | Consecuencia |
|---|---|---|
| `n ≤ (αω)^(log₂ s)` | C1, gate cruzado F1 §§1–2, sin bloqueantes/graves declarados | F chico obliga a cocientes primos grandes |
| `P(s)=max(19,2 ln s/ln ln s)` | Reducción escrita F2; gate cruzado F1 §3.4 | #82 se reduce a primos sin pérdida log log; basta `|Q|≥n^(1/5)` para n suficientemente grande |
| Mejora `(1/2+o(1)) ln s/ln ln s`, primo `n^(1-o(1))` | Prueba candidata F1 §4, **sin gate independiente** | Falta justificar cola integral y uniformidad. No necesaria para F2 |
| Primo `n·exp(−O_K(√ln n)) = n^(1-o(1))`, robusto a `o(n²)` ediciones | Vía nueva (P), por diversidad: `review/2026-12-14/caminos/RAMA_E.md` §3; gate de un agente `GATE_P.md` (sesión del mismo modelo que la autora) | Respalda el primo `n^(1-o(1))` por otra vía. **La vía F1 §4 sigue sin gate independiente.** No necesaria para F2 |
| SUST-w: compatibilidad exacta de perfiles `(t_i,e_i)` | Prueba escrita C2, sin gate propio | Herramienta de ensamblaje; **no es requisito pendiente de la reducción de F2** |
| Selector afín insuficiente | Cuenta F4 y controles finitos, sin gate propio | Continuar con mezclas de clases y selector general |
| Banda simple debajo de 1/2 | F5, búsqueda a n=32 y F≤8: banda 0,47–0,56; óptimo reportado 0,66–0,72 | No confundir banda con halving óptimo |
| Extremales primos | F5: 12/12 hosts n=16–26 | Medición finita, sin conclusión asintótica |
| Extensión prima O(log log n) bajo F chico; un vértice sin gemelos | F1 §5.3, antecedente leído según su informe | No preserva F automáticamente: `F(G')≤B_G(k)+k`; vuelve al endgame |

Los números proceden de los informes anteriores. Cada frente contrasta instrumentos y artefactos antes de reutilizarlos como evidencia propia.

**Avance A, 08/10:** `documentos/equipo_2026-10-08/A/INFORME.md` identifica el hueco de cola de F1
y escribe una reparación uniforme `J_s(δ)≤δ H_s`, `H_s→0`, que conserva el exponente y su inversión.
COORD leyó la prueba y verificó que la constante `-ln 4` ya fue corregida en ambas copias de la nota,
sin efecto en la asintótica. **Reparación escrita, sin gate independiente de la reparación; no cambia aún la etiqueta
de la fila anterior.** Controles directos reportados por A con salida 0; sin PASS de pruebas agénticas.
COORD verificó el JSON: 297 controles Ramsey, 400 cerca de M=1, 404 de convexidad y 7 endpoints.

**B, 08/10 — corrección de F4:** `documentos/equipo_2026-10-08/B/INFORME.md` reconstruye el dual,
pero refuta la simetría del LP fraccional de F4 por complemento: K1,3 tiene óptimo 3 y K3 unión K1
tiene 5/2, con spread 2 y óptimo entero 3 en ambos. Las cotas racionales están escritas; COORD
las revisó manualmente. No equivale a refutar la simetría del predicado entero.
El certificado por cuotas, exclusiones y ruido es suficiente; permitir exclusiones arbitrarias lo
vuelve equivalente a P_L. **Disponibilidad bajo F chico abierta; prueba escrita sin gate externo.**
COORD leyó ejecuciones-directas.json: tres salidas 0. El Executor posterior sí creó actual.json,
pero con cero casos; no aporta cobertura y no hay PASS ni baseline aprobado.

**B §8, continuación de la propuesta COORD:** K=A+I/2 satisface K_complemento=J-K y hace simétrico
el rango fraccional. Duales de control sobre todo V y activado separados, con pruebas escritas sin gate.
Óptimos racionales: 14/5 en estrella y complemento; 4 en el bimodal. El criterio de grados
CONDICIONADOS a selección, con soporte exacto, redondea sin exclusiones: bimodal cuotas (1,3),
retención 2/3; estrella (1,2), retención 3/4. Todas las tres selecciones de cada ejemplo son válidas.
Controles directos reportados: 75 grafos, 931 perfiles y 2.375 leyes condicionadas; salida 0.
No son evidencia asintótica de F chico ni PASS del Executor (sus configuraciones tienen cero casos).
La cota `|OPT_K-OPT_A|≤m/(s+1)` limita el efecto de cambiar sólo la diagonal.
**Disponibilidad y tasa ε_L abiertas.** Con exclusiones arbitrarias el certificado sigue equivalente a P_L.

**B §9:** identidad algebraica escrita, revisada manualmente por COORD, **sin gate externo ni
controles nuevos**: `2(OPT_K-m/2)=min_{sum μ=0}(D(μ)+||1-Kμ||₁)`, donde
`D=sum(b-d)μ⁺+sum(d-a)μ⁻`, a/b grados mínimo/máximo. Igualdad con m/2 equivale a
Kμ=1 con signos apoyados sólo en extremos; masa positiva m/s. La versión aproximada controla
residuo L1 y masa fuera de franjas de grado, no concentración puntual si s crece.
Familia K_t/I_t con cruce t/2-regular (t par): igualdad y F≥m/2, sin refutar F chico.
Siguiente blanco: consecuencias de `I+2A ≡ I (mod 2)` sobre soporte y paridad del certificado,
y distinguir margen estricto de margen suficiente. Propuesta enviada a A, pendiente de contraste.

**B §10, álgebra escrita sin gate:** la solución única `μ0=2 adj(I+2A)1/det(I+2A)` no tiene
coordenadas cero (determinante impar, numeradores dos veces impares). Igualdad OPT_K=m/2 exige
orden par y exactamente dos grados; son condiciones necesarias, no suficientes. Si μ0 es constante
por clase, ambas clases inducen regulares y F≥m/2; el caso de pesos variables permanece abierto.
La cota con K inversa caracteriza positividad del déficit, pero puede ser minúscula: no acredita
margen uniforme ni redondeo bajo F chico. Sin nuevos controles computacionales.
**Próximo filtro antes de más estabilidad:** sustituir cada vértice de la familia Q_t (K_t/I_t,
cruce t/2-regular) por el mismo G. COORD propuso un dual con ventaja normalizada O(1/t), mientras
F crece a lo sumo 2t. A debe verificar si la mejora LP uniforme ya implica #82 sin endgame.
**Filtro desarrollado en B §11:** fórmulas y cuantificadores escritos y revisados manualmente
por COORD, sin gate externo ni cómputo. Para H=Q_t[G], t par, m=2tn,
F(H)≤2tF(G) y `OPT_K(H)/m≤1/2+1/(t-1)`. Si #82 falla con constante C, toda garantía
uniforme de LP impone `limsup_{L→∞} L ε_L≤4C` (cota de cola explícita 16C).
Por contraposición, una ventaja LP uniforme con L ε_L no acotado en la cola YA implica #82,
sin endgame. La mejora meramente positiva no basta; no vale un supremum sobre L pequeños.
**Decisión de trabajo:** dejar de perseguir esa mejora LP como escalón más débil. K queda como
diagnóstico. Esto no acota el halving entero: el dual controla todo V, el entero sólo S.
Continuación A/B: seleccionar módulos completos o parciales en la misma sustitución.

**B §12, sin gate ni corridas:** para t=4 y cualquier cruce 2-regular, máximo de módulos
COMPLETOS admisibles =4 (retención 1/2). No es barrera del entero: módulos parciales dan
5/8 en G=I_n o K_n cuando 4 divide n; ambas familias tienen F lineal, sin optimalidad declarada.
Compatibilidad exacta de perfiles realizables: rango de `[c_i+a_i,c_i+b_i]`, con
c_i suma de tamaños en módulos vecinos. No asegura disponibilidad bajo F chico.
COORD detectó un límite de los certificados con un lado completo: K30/K31 fallan ambos en
la franja `n-3≤a_G+b_G≤n+1` (confirmado algebraicamente en §13).

**B §13, álgebra escrita sin gate ni corridas:** ambos lados parciales, altos X y bajos Y,
dan spread exacto `x+2y+b_X-a_Y` y retención `(x+y)/(2n)`. Con
`δ=x+y-n` y `B=(a_Y-y/2)-(b_X-x/2)`, son admisibles exactamente cuando
`B≥(3δ-s_G)/2`. Un ejemplo central `a_G+b_G=n` logra retención tendiendo a 5/8;
como `F(G)≥n/2`, no aporta disponibilidad bajo F chico. Para X=Y=U el criterio es
`s_U+3(|U|-n/2)≤s_G/2`: hace falta holgura de spread además de retener más de la mitad.
La imposibilidad cuando s_G=0 se refiere sólo a este selector X=Y, no al halving general.
**Pendiente:** obtener perfiles realizables con exceso de tamaño desde F chico; la identidad
exacta y los ejemplos de F lineal no resuelven ese puente.

**B §14, derivación algebraica sin gate ni corridas:** el cociente simpléctico R_r,
orden k=4^r-1, satisface A_R²=(k+1)(I+J)/4. En T=R_r[G], N=kn,
s_T=s_G y F(T)≤kF(G). Para TODA pareja X,Y del selector uniforme de §13,
`δ/N≤(sqrt(k+1)+4)/(3k+1+sqrt(k+1))`, δ=x+y-N>0.
COORD leyó la prueba, incluida la varianza exacta que mejora la constante (§14.6).
Bajo una negación de #82 con constante C, una garantía uniforme para ese selector exige
`limsup_{r→∞} sqrt(kC) ε_(kC)≤sqrt(C)/3`.
Esto limita el margen en la sucesión L=kC; no excluye ε_L de orden L^(-1/2),
que todavía cumple L ε_L→∞. Tampoco acota selecciones con perfiles distintos por módulo.
**Decisión:** conservar la ruta como abierta; no presentar el filtro como entierro del halving.

**Consulta 10/10 (derivación sin gate):** en Q_t[G] con cruce t/2-regular, toda selección entera admisible retiene <½+(2+σ₂)/t; con cruce bent σ₂=√(t/2) ⟹ bajo ¬#82, ε_L=O(√(C/L)): P_L entero con √L·ε_L no acotado ya implica #82, para todo selector.
Abierto: ½+Θ(1/t) uniforme en G y la ventana limsup Lε_L=∞, ε_L=O(L^(-1/2)). `documentos/consulta_halving_entero_2026-10-10.md`.

**E/Fable, entrega remota 08/10 16:14:** reporta revisión independiente de B §§11/14
sin errores y dos extensiones candidatas: barrera con todos los módulos activos aun con
perfiles distintos; construcción con módulos inactivos de retención 9/16 menos errores.
COORD recibió sólo el resumen, pidió demostraciones completas y certificados de la optimización
finita para ambos cruces. **Pendiente de contraste; no elevar etiquetas desde este aviso.**
El mecanismo sigue modular y no suministra disponibilidad en hosts arbitrarios con F chico.

**E/Fable v2:** entrega íntegra conservada en documentos/equipo_2026-10-08/E/entrega_v2_lienzo.txt.
Reporta óptimo ideal 14/3 (retención 7/12) para los 255 soportes en ambos cruces;
COORD verificó a mano el dual del soporte de seis módulos mostrado, NO los otros certificados.
E2' propone retención real ≥7/12-1/k-(τ+1)/(3N)-1/(2N), τ=sqrt((N/2)ln(4N)).
Pendiente contraste global y umbrales. E retira su objeción a C3 tras leer la fuente.
COORD propuso cerrar la cota superior real usando promedios por módulo activo y escalando
el LP con presupuesto ampliado: condicional al óptimo GLOBAL 14/3,
retención ≤7/12+7(sqrt(k+1)+2)/(18k). Enviado a E para contraste; todavía candidato.
E reporta 7/7 casos directos en cero, Executor 1, compuerta 2, sin baseline/PASS;
los artefactos de código remotos aún no fueron inspeccionados por COORD.

**E/Fable v3:** acepta el escalado como E6 y entrega tablas por órbitas (50 para C8,
44 para dos K2,2), declarando cobertura de los 255 soportes en cada cruce.
Archivo íntegro: documentos/equipo_2026-10-08/E/entrega_v3_lienzo.txt.
Umbral inferior propuesto n≥4k², k≥15; combinado con E6 propone óptimo real tendiendo a 7/12.
**Revisión independiente en curso:** Sol A recibió tablas, E2' y E6 para reconstruir coeficientes,
cobertura y uniformidad; no se considera validado el LP global por la sola entrega del autor.
Fable reporta 8/8 casos directos en cero, Executor 1, compuerta 2; sin PASS ni baseline.

**E7 consolidado, pendiente de revisión A:** para k=4^r-1≥15, n≥4k², G arbitrario,
la entrega v4 propone cotas uniformes en G y n para h(Q4[R_r[G]])/|Q4[R_r[G]]|:
inferior `7/12-1/k-u(k)/3-5/(24k³)`, superior `7/12+7(sqrt(k+1)+2)/(18k)`,
con `u(k)=sqrt(ln(16k³)/(8k³))`. Daría convergencia conjunta a 7/12 cuando k→∞,
no sólo límites iterados. COORD contrastó la sustitución algebraica N≥4k³;
las premisas E2' y el LP global siguen bajo revisión independiente de Sol A.
No implica disponibilidad para hosts arbitrarios/primos ni resuelve spread pequeño.

**Revisión independiente A recibida (08/10 16:53):** informe en
documentos/ronda3/A_gate/INFORME.md. Cero bloqueantes matemáticos encontrados en LP rho=1/2,
E2', E6 y E7. Instrumento propio racional: 94 certificados primal/dual, 8/32 automorfismos,
50/44 representantes, cobertura exacta 255/255 por cruce, máximo derivado 14/3;
controles negativos detectan multiplicadores alterados y representante faltante.
COORD leyó informe y log directo. E7 cuenta ahora con revisión independiente de UN agente,
sin gate multiagente ni cambio automático de etiqueta. Se pidió a Fable corregir:
7+3 primales con ceros corresponden al LP cerrado por soporte formal; los decimales de E7
son aproximaciones, no intervalos certificados. Las fórmulas exactas no cambian.
La tabla rho=0 no fue auditada. Runner A vacío (cero casos), compuerta 2, sin PASS/baseline:
la evidencia matemática viene del instrumento directo, no de aceptación del runner.

Fable confirma aplicadas las correcciones documentales en su INFORME remoto: soportes
formales, decimales orientativos, alcance de spread pequeño y procedencia de la revisión.
Confirmación archivada en E/correcciones_confirmadas_lienzo.txt dentro de equipo_2026-10-08.
No hubo código ni corridas nuevas; el archivo remoto corregido no se releyó íntegramente aquí.
**Decisión:** conservar E7 con esa procedencia y no seguir optimizando esta familia como
si resolviera disponibilidad general. Sigue pendiente el paso bajo F chico en hosts arbitrarios
y el endgame; el 7/12 describe la familia Q4[R_r[G]], no esos dos abiertos.

**Ronda4 A, 17:14 — obstrucción a estabilidad local (álgebra sin gate):**
documentos/ronda4/A/INFORME.md da criterios exactos de inserción e intercambio 1→2.
Para H=(J∨J)⊔kJ, |J|=m≥5, k≥3 fijo, D=floor((m+spread(J))/2), tomar S=J∨J
bloquea todas las inserciones y los intercambios 1→1 y 1→2, con retención 2/(k+2).
En cambio kJ es admisible y retiene k/(k+2). F(H)≤(k+2)F(J); el complemento
transporta el ejemplo a un host conexo. COORD leyó y contrastó la cuenta manual.
Descarta inferir retención>1/2 de ESA estabilidad local en general; no refuta el
máximo global, una inicialización especial ni trayectorias con pérdida temporal de tamaño.
Se pidió precisar el radio de movimientos bloqueados; ningún cómputo nuevo ni PASS.

**A §§8–9, precisión del radio:** si se borran r antiguos y se añaden t≥1 nuevos,
con al menos un antiguo sobreviviente, el movimiento directo queda bloqueado cuando
`r+t<B=m+a+1-floor((m+s)/2)`. La inferencia COORD de radio siempre lineal se retira:
para J estrella, B=3 y borrar ambos centros y agregar un externo da escape admisible
de coste exactamente 3. No contradice el bloqueo 1→2: ese escape es 2→1.
Una barrera de orden m/2 requiere hipótesis adicionales (por ejemplo s=o(m) asintóticamente),
no deducidas de F chico. Tampoco se bloquean por esta cuenta trayectorias de sólo borrados.
A2 usa ahora holgura D-2 desde grados de R; las equivalencias exactas se conservan.
Vía local pendiente, sin más variantes del gadget; álgebra sin gate ni corridas.

**A_primos, 17:33 — reextracción repetida (álgebra sin gate):**
documentos/ronda4/A_primos/INFORME.md distingue extracción inicial de iteración.
Con e_i=ln|S_i|-ln|Q_i|, pérdida inicial δ0 y control adicional
spr(Q_i)≤γ spr(S_i), el presupuesto suficiente usa
`ln|P_t|≥(A_eff-δ0)ln n-Σe_i-O(1)`,
`A_eff=1-ln(1/ρ)/ln(1/(θγ))`; requiere ρ>θγ y presupuesto en todos los prefijos.
Para contradicción con F≤K ln n se necesita conservar exponente β con Lβ>K.
La tasa de extracción casi total disponible no garantiza pérdidas sumables en O(log n) fases.
Sin control del spread tras extraer, ni siquiera está justificado ese número de fases.
Testigo escrito: Q6=C6+{13,15}, primo de spread2, con módulos
(I6,I1,I4,K3,I4,I1), da host19 regular grado10; K3→P3 da host spread1.
COORD leyó las cuentas y el argumento de primalidad/módulos fuertes. F grande en estos ejemplos:
refutan transferencia universal, NO un lema especial bajo F chico ni toda extracción alternativa.
PRIMO-RED inicial conserva su alcance. No usar reextracciones como pasos gratuitos.

**Endgame E ronda4, revisión COORD de entrega v2:** identidades de borrado con
d_D(v)=c+1_U(v); la ventana de tamaños requiere |D|≤d+1, y sus constantes4
requieren d≥n/2-1. No produce soluciones grandes. Cruce biregular es suficiente
con piezas regulares compatibles, no necesario: los grados pueden compensarse.
**Error detectado en §3.2 remoto:** borrar sólo altos NO exige en general evitar N(L).
Eso vale para c=0. P3: borrar centro alto deja las dos hojas independientes con c=1.
Para D⊆U, el criterio general exige d_D=c en L y d_D=c+1 en U\D.
Corrección y prueba dirigida pedidas a E; no usar el descarte general de la entrega v2.
E reporta reejecución clausura-c0:13/13 aserciones, salida0; runner1/compuerta2,
sin PASS. Evidencia remota no inspeccionada directamente; 27 muestras finitas no cierran Q.

**E ronda4 v3:** secciones corregidas recibidas íntegramente en
documentos/ronda4/E_recibido/entrega_v3_lienzo.txt. El criterio general por clase
reemplaza el descarte falso; c=0 queda como caso particular. COORD leyó la corrección.
E reporta test dirigido P3 y ejemplos de compensación en salida0, runner1/compuerta2.
Se pidió verificar también `identidades`, cuyo helper cambió de firma sin reejecutar ese caso.
Se retiraron minimalidad no demostrada y recuerdo bibliográfico sin fuente.
**Balance:** no hay lema positivo nuevo para Q; detener ampliación de muestras de esta vía.

E confirma reejecución de `identidades` tras el cambio de firma: caso salida0, camino
sin parámetro d ejercitado; runner1 por baseline ausente, compuerta2, sin PASS.
Confirmación archivada en ronda4/E_recibido/verificacion_identidades_lienzo.txt;
artefactos remotos no inspeccionados aquí. Frente pendiente, sin más mediciones asignadas.

**Frente D, 08/10:** el candidato de abundancia para spread 1 no fue demostrado y es más fuerte que
existencia. No cambia el endgame. Evaluación: `documentos/equipo_2026-10-08/D/REVISION_COORD_03.md`.

## Cadena hacia #82

1. Supuesto de contradicción: para algún K fijo hay grafos arbitrariamente grandes con `F(G)≤K log n`.
2. F2: tomar un cociente primo inducido Q, de tamaño polinomial en n, con `F(Q)≤F(G)`. No requiere F1 §4.
3. **Abierto P_L:** reducir a la mitad el spread en los inducidos H de la cadena, conservando `(1+ε_L)|H|/2`, con `L log(1+ε_L)→∞`. Enunciado y parada: `C3_superlog_reduccion.md`.
   **Filtro 10/10 (sin gate):** sobre hosts arbitrarios, P_L entero con θ=½ y L·ε_L no acotado ya implica #82:
   `H_r(G)=P4[rG,K_r[G],K_r[G],rG]` retiene ≤½+1/r uniforme en G, y F≤4rF(G). Queda abierto sólo
   restringido a inducidos de un primo F-chico, y para otras parejas (ρ_L,θ_L). `documentos/consulta_halving_P4_2026-10-10.md`.
4. **Abierto Q:** endgame de spread pequeño con la cota que necesita esa parada. No esconderlo dentro de «regularizar».

Trabajar dentro de un Q inicial; sus inducidos no tienen por qué ser primos. El argumento de F4 sobre reextracciones usa una garantía inferior de tamaño: su redacción como techo requiere revisión. Tampoco un `o(1)` permite iteración sin uniformidad.

Objeto computacional: `B_H(floor(spread(H)/2))`, máximo orden de un inducido con ese spread. El mejor intervalo de grados del host es sólo un selector. Dual LP de F4 y `N_u(k)` (vecinos de u en cada clase de grado): herramientas todavía sin puente suficiente desde F chico.

## Cinco frentes (reparto del 08/10, cerrado)

| Frente | Blanco |
|---|---|
| COORD, esta sesión | Implicaciones, cuantificadores, mapa y coordinación |
| A, Codex gpt-6.1-sol | Gate y reparación de F1 §4: integral, M→1, inversión asintótica |
| B, Codex gpt-6.1-sol | Selector que mezcla clases, certificado dual, margen y ruido |
| C, Codex gpt-6.1-sol | Adversario del halving óptimo con F certificado; continuación F5 |
| D, Codex gpt-6.1-sol | Endgame spread 1 y costo real de extensión prima |

Encargos y estado real de lanzamiento: `documentos/equipo_2026-10-08/RONDA.md`. Ninguna tarea se marca completada. Pruebas agénticas y code review obligatorios para código; no sustituyen gates matemáticos independientes.
Mientras no hay capacidad para las otras terminales, A continúa con el encargo B en las carpetas B,
tras corregir su nota modular. Son dos terminales lanzadas (A y D), no cuatro. D pendiente de herramientas.

## Filtros y rutas retiradas

- Aplicar copias, complemento, `G⊔Ḡ` y `G⊔(G∨G)`. Invariancia no significa margen.
- Asortatividad global y desvío global caen por el filtro o se vuelven equivalentes a #82. Las búsquedas en fibras no revierten ese diagnóstico.
- Conteos aditivos globales no determinan halving: testigo n=6 de C3. Subsisten identidades ancladas y cotas XOR C1/C2.
- `6(T₀+T₁)≤nF²`: candidato pendiente de revisión específica. `6T₀≤nα²`: refutado.
- F-DENS para todo K equivale a #82; «existe K» puede ser vacuo.
- Lema 4.5 del kernel usa perfil externo, no grados realizados. El puente propuesto en octubre fue retractado.
- M4-j3 bajo Ramsey sola: refutado. Densidad global y de bloque son obstrucciones distintas; no reutilizar «una sola obstrucción» del plan viejo.
- RAM: cierre uniforme por J0 falso en el producto. Raíces y telescopio absoluto conservados, sin prioridad activa ni conclusión incondicional T1/T2.

Certificados históricos: archivo de PARA_EL_QUE_SIGA y notas fechadas. Reabrir una ruta exige identificar qué hipótesis o cantidad cambia.
