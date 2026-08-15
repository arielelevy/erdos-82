# CLAUDE.md — Erdős #82 (operativo)

> Se lee en **cada** request: **mantenerlo corto**. Nada de narrativa de jornada acá — eso
> va a `historia/`. El detalle vive en documentos que se leen **sólo cuando hacen falta**:
>
> - **`documentos/estado_2026-08-09.md` ← EL ESTADO. Leer PRIMERO, siempre.**
>   ⚠ Regla adoptada: **ninguna nota declara el estado global**, sólo el suyo, y apunta acá.
>   (El 2026-08-09 se declararon tres estados incompatibles el mismo día.)
> - **`MAPA.md`** — mapa de decisión: logrado / vigente / cerrado / retomable.
> - **`documentos/consolidacion_RAM_2026-08-08.md`** — la cadena (RAM) completa con
>   cuantificadores. Pruebas en detalle: `sintesis_RAM_2026-08-08.md`.
> - **(TD) medida**: `port_sigma_julia_2026-08-13.md` §8 (el port, la aceptación 13/13 y
>   `Σ^{1/k}` resuelta). **Ψ-q**: `Psiq_resuelto_2026-08-13.md` (exacto; corrige
>   `Psiq_test_2026-08-13.md`, que medía la variable equivocada).
> - **Línea `k`-swaps**: `kswaps_plan_2026-08-11.md` (plan y criterios prefijados) →
>   `kswaps_B1_clausura`, `kswaps_B2_A1A2`, `kswaps_julia_2026-08-11.md` (medición).
> - Paper: **enviado a arXiv el 2026-08-08** (`submit/7926821`; endorsement de McKay).
>   `paper/arxiv/`, checklist en `ENVIO_arxiv.md`.
>   ⚠ **v1 refutada por crítica Dyson–McKay (12/08); v2 reetiquetada y gateada lista para
>   replace** — correspondencia y pendientes: `documentos/correspondencia_DM_2026-08.md`.
> - Herramientas descartadas (13+2): `nota_structural_intractability_draft_v0.md`,
>   `sintesis_RAM` §7. **No reabrir.**
> - **Histórico**: `historia/` — incluye `claude_jornada_2026-08-08_09.md`, que es el
>   registro narrativo que antes vivía inline acá.
>
> Repo: https://github.com/arielelevy/erdos-82 (privado).

## El problema

**Erdős #82** (Erdős–Fajtlowicz–Staton, ~1980). `F(G) = max{|U| : G[U] regular}` (inducido),
`f(n) = min{F(G) : |V|=n}`. Probar `f(n)/log n → ∞`. Abierto desde ~1980 (~46 años).
Es **#82**, no #81.

Idioma de trabajo: español, términos técnicos en inglés cuando corresponda.

## Estado en cinco líneas — el detalle en `estado_2026-08-09.md`

- **(RAM) `f(n) ≥ (½+δ)log₂n` NO está probada.** Arquitectura completa, `δ ∈ (0,02, ~0,0356)`
  (el `~0,03` de antes era `γ = 0,005`; el supremo en `γ` es **0,0356**, ver abajo).
  Piso heredado a batir: **0,5192** (GNNW 2024), no ½. Abiertos: **(TD)** —cancelación— y
  **(EB-Ψ)**.
- **(TD) no admite abaratamiento** (2026-08-11, tres rutas independientes: `TD_leyk` §6,
  `CVc_ataque` §6, R1). **`δ` y la cancelación son la misma moneda: el teorema *es* la
  cancelación.** Ninguna técnica la regala.
- **Línea `k`-swaps**: viva pero de **prioridad baja**. `c*_k < c_k → ∞` derivado (clausura
  acotada por disponibilidad), falsificador C2 **sin activar**; cae por el **hueco de
  `log m`** en la única rama estructural disponible a escala `ω(log m)` (`kswaps_B2_A1A2`).
- **★★★ `δ*` está atado a una ENVOLVENTE de Ramsey off-diagonal en `λ ∈ [2,3]`, y vale
  0,0356 — no 0,0249/0,0302** (2026-08-13 noche, `delta_star_gamma_2026-08-13.md`).
  Dos correcciones a lo que decía acá:
  - **`δ*` es una CURVA en `γ`** y el repo sólo evaluó `γ ∈ {0,02, 0,01, 0,005}`.
    `Hcola_layercake` §3 autoriza `γ → 0` pagando `w₃ = O(c/γ)` **constante**:
    `δ*(γ) = 0,0249 → 0,0302 → 0,0345 (γ=0,001) → 0,0356 (lím)`. **Margen sobre el piso
    GNNW: 1,85×**, no 1,29–1,57×. Binding invariante (`s=0,5, t=0,6225`), spread de
    grilla **0,0**, dos implementaciones independientes, controles del módulo OK.
    ⚠ En `δ = min(2γ₀,…)` de layercake §2(v), **`γ₀` es el gap de gemelos, NO esta `γ`**.
  - **El `λ` que ata es 2,56 (base 7,106), no 3,60/9,304.** El binding está en
    `p = 0,8112`; `p = 0,6125` con `λ=3,60` es el **borde de la zona libre**, donde
    **satura la mejora** (estudio de techo) — otro objeto. ⟹ el pedido externo es
    `R(k, 2,56k) ≤ 7,106^k`.
  - **La diagonal no abre nada**: `λ=1` tiene **+17,9 %** de holgura y `λ_bind` nunca baja
    de ~2,16. Y el mínimo es **plano** (`λ=2,5` y `3,0` a 0,01 % y 0,25 %) ⟹ es una
    **envolvente**, no una cota puntual: mejorar un `λ` solo no compra nada.
  ⟹ **la conjunta sigue CERRADA sin margen interno; el cuello es externo.**
- **★★★ (TD): la medición que decidía ESTÁ HECHA (2026-08-13) y cae del lado Krawtchouk.**
  `Σ^{1/k}` completa sobre la curva, subiendo presupuesto hasta `noresu = {}`:
  `k=4,5,6 → 1,6878 / 1,6140 / 1,6549` (vara 1,947; trivial 2; piso firmado 1,41),
  pendiente **−0,016**, `S4 = 1,20` contra 1,377. Conservador **=** puntual ⟹ sin relleno.
  Control S6 (`twin`) a presupuesto IDÉNTICO y noresu={} en ambos: `k=5` **1,9152 vs
  1,6140** y `k=6` **1,9351 vs 1,6549** ⟹ margen ≈ 0,30, 3× el exigido. **Medido, no Probado.**
  ⚠ La deriva de `ϱ_typ` **no** está pendiente: `TD_leyk` muestra que `ϱ_typ → 1` es la
  firma de *cualquier* ley `1/k`. `port_sigma_julia_2026-08-13` §8.
- **★★★ P1 en el host puro: RESUELTO EXACTO hasta k=8** (`P1_puro_2026-08-13`,
  `p1_puro_dp.jl`). Identidad (`T/ΣH` sin `m`, estrato vacuo, σ cerrada), gate MC 8/8, y:
  ratio `0,116 / 0,064 / 1/9 / 0,127 / 0,094 / 0,066` (k=3..8) — **decae GEOMÉTRICO con
  tasa → 0,68 < 0,947 (margen 28 %)** ⇒ **P1-puro cierra TÉRMINO A TÉRMINO**; el cruce en
  `k≈38` refutado por cómputo exacto. En curva (minado): tasa ≤ 0,82 sin deriva, twin
  0,995. Queda: la TRANSFERENCIA puro → perfil — la misma que (EB-cond) ⇒ los dos
  abiertos de (RAM) son UNO ((TRANS), `plan_5it`).
- **★★★ La cadena (RAM) quedó SIN mecanismos por descubrir (2026-08-14)**: (TRANS)-rebanado
  PROBADO; compatible ⟸ (RATIO-EQ) ⟸ (SMOOTH) con **(S1) y (S2) RESUELTOS exactos** (Lema
  S1.1: 947 keys 0 fallas; Parseval S2.1: 134k `F₀` 0 fallas) y **(S2b-media) PROBADO**
  con constante `B_spec` (Schur/Hadamard, uniforme en `w`). ⚠ Quinta aparición de la
  moneda en (S2b): positividad cruda exige `c<½`; la salida es **condicionar con el
  rebanado ya probado** ⟹ (S2b-cond) reducido vía Lema D y (S3) probado condicional;
  **BK-K PROBADO como lema** (`SMOOTH_BKK`: recurrencia + Gram/Schur + clase; constante
  `4·B_spec`, spike de densidad real matado por centrado `ξ⊥1`) ⟹ (S2b-media) sin
  módulos. **BK-W PROBADO y ABARATADO** (`SMOOTH_BKW`: la cota trivial `|λ_S| ≤ λ_∅`
  basta — el decaimiento central pasa a margen Medido 5–8×). **Ensamble de (S2b-cond)
  REDACTADO** (`SMOOTH_S2b_cond_ensamble`: base sesgada — la `p=½` divergía —, identidad
  exacta SC1 1,8e−15, la masa se CANCELA algebraicamente; SC2: condicionar es gratis,
  twin discrimina 16–43×). **Lema E.2 PROBADO** (`SMOOTH_E2`: dos regímenes —
  `C^s β₂^{s/2}` + término plano `B_spec·2^{−k}` de soporte-par, PREDICHO y medido exacto
  0,052–0,062 vs 0,0625; kernels bilaterales = Hadamard del Gram ⟹ rebanado-(iii) +
  BK-K.2, sin instrumento nuevo; condicionalidad = la del rebanado) ⟹ **(S2b-cond) y (S3)
  Probados condicionales al stack**. **Y LA INDUCCIÓN DE H-COLA ESCRITA**
  (`Hcola_induccion`: Lema W1-central exacto por la recurrencia de BK-K.1 + ronda única
  con constantes + media→instancia con el cuantificador de (E2)) ⟹ **toda la
  condicionalidad de (RAM) colapsa a UNA hipótesis: (H̄-final)** (orden constante,
  medida a favor, dueño no-step/P27b). Queda redacción: **(S3b)**, `γ*` por orden, pase
  en limpio. Docs: `RATIO_EQ`, `SMOOTH*_2026-08-14.md`, `SMOOTH_BKK`, `SMOOTH_BKW`,
  `SMOOTH_S2b_cond_ensamble`, `SMOOTH_E2`, `Hcola_induccion`.
- **★★ (H̄-final) atacada con techo (2026-08-15, `DIC_techo`)**: la hipótesis se achicó
  (pares gratis a `r ≥ 2`; tope desdoblado a pares torcidos; extremos `t ≤ 0,08` y
  `t ≥ 0,45` cierran) pero hay **GAP REAL en `t ∈ [0,1, 0,45]`**: pivote+parche+K topan
  bajo `C_need ≈ 0,54`. **Gap de mecanismo** (composición lado Ramsey), no bookkeeping.
  (H̄-final) sigue Hipótesis, blanco exacto en el doc. ⚠ Escribir `K(p→1) → 2·0,5193`
  (la región da 0,70; el spread `t→1` no cerraría sin la mejora).
- **(S3b) CERRADO** (`SMOOTH_S3b_2026-08-15.md`: trivial + puro exacto Θ(k) + transferencia
  vía S1.1/(S2b-cond), sin circularidad) ⟹ **(SMOOTH) sin ítems propios pendientes**.
- **★★★ (H̄-final) DESCARGADA (2026-08-15, 4 ramas — `ramas_Hfinal`, `Hbar_espectral`)**:
  Lema B.1 (Probado): `tr(X⁴) ≤ λ_max²m²` ⟹ pares `t`-sesgados `≤ m^{−1+o(1)}/t²` —
  **(H̄) se deduce de `B_spec = O(1)`**; **B.2 (orden j) PROBADO** (`e_j` de ±1 es
  Krawtchouk ⟹ BK-K.1 + B.1; sin gemelos). Respaldo: dicotomía
  DIC corregida (el `3^ℓ` era sobrecargo); reservas: bancos de books (D — cubre gemelos
  también; su `δ′` incondicional POR GATEAR) y Lema 11-3I (A). ⟹ **(RAM) condicional a
  la CLASE de nivel ≤ 2**; frente único: descarga de la clase (lado AKS/dicotomía).
  B.2 ya redactado (Probado, sin gemelos).
- **⚠⚠ Pase en limpio 1ª pasada (2026-08-15, `integracion_RAM`)**: la hipótesis
  `β_c ≤ β₂^{|c|/2}` de `TRANS_rebanado` §0 es **insatisfacible a orden ≥ 3** (piso CLT
  plano, PL1) y sus series divergen para `c > 0,467` ⟹ **rebanado baja a Esquema
  fuerte**. Reparación con plantilla: C-S + Parseval del sublático (converge `c < 0,78`).
  NADA de lo nuevo lo consume (ensamble = U-estadísticas; H-cola umbral plano; B.1/B.2).
- **★★★ Reparación L² HECHA** (`TRANS_rebanado_L2`): el Parseval del sublático **es el
  χ² de trazas** (identidad exacta, PL2 1e−14); `E_L[Q]` lo paga el Frobenius de B.2
  (PL3: constante ≈ 1); Markov doble ⟹ R′(i) Probado cond. clase, `c < 0,88`,
  **cuantificador de (E2)**. R′(ii)(iii) Esquema fuerte (calco con ancla). ⚠ Se pierde
  el "sin unión" ⟹ requisito: pivotes oblivious — chequear (EB-Ψ) es el próximo ítem.
- **★★ Árbol de (EB-cond) ESTRUCTURADO, oblivious CERRADA** (`EB_cond_arbol`): tipicidad
  condicional en vez de oblivious — el χ² corre sobre el host entero y el Frobenius
  restringido sólo decrece (PL5: celda/uniforme = 0,96, sin sesgo). Lema A.1 +
  presupuestos del árbol (`c < 0,79`) ⟹ el "Plancherel conjunto" de EB_Psi §4 = A.1 +
  EB-L² + R′(i) encadenados (Esquema fuerte).
- **★★ Rama D GATEADA** (`ramaD_gate`): mecanismo PASA; "δ′ incondicional" REBAJADO —
  el **spike espectral difuso** (`½+ηv_uv_w`) pasa toda la dicotomía sin dar bancos y
  rompe la cadena por `B_spec = Θ(m)` ⟹ δ′ condicional al frente espectral (la MISMA
  condición única de (RAM); D come gemelos y (H̄)). Bancos NO suben δ* (min-max). ⟹
  **EL FRENTE ESPECTRAL es el único frente externo del programa**.
- **★★★ Frente espectral DELIMITADO** (`frente_espectral`): los enunciados fallan de
  verdad en el difuso (cosh, `4η²ℓ`); **Lema F.1 (Probado): el espectro dañino es de
  rank `≤ ℓ/(4tol²) = O(log³m)`** (Frobenius); bloques MUERTA (`2^r`); ruta viva:
  **re-centrado por pares** — las identidades del stack son locales y sobreviven
  (chequeado); carga = referencias por-par (género RQ1/RQ2). **(F-recentrado) ⟹ (RAM)
  incondicional + companion δ′.** Cola: (F-recentrado) (el trabajo grande), redacciones
  ~1 pág. (R′(ii)(iii), nota árbol, momento sin-reemplazo, media mixta).
- **★★ (EB-cond) ⟸ (H_w-cond)**, una sola condición nombrada con auto-similaridad
  (`EB_cond_condiciones`); (F1) probado para gnp; (K1)/(K2) CUMPLEN (gnp PLANO en L_j,
  cola 0) y **el rebanado REGULARIZA a spread** (1,75→1,03) ⇒ el rebanado es aliado.
- **★★ Ψ-q resuelto exacto en el host puro** (`Psiq_resuelto_2026-08-13`): en `G(m,½)` los
  grados internos de `S` son los de `G(y,½)` ⟹ `Ψ_q` **no depende de `m`**; por caracteres,
  `r₃ → 1` a 6 decimales desde `y=13`, `r₅ → 1`, `r₄ → 2` exacto (paridad del handshake).
  **La falla del 08 era `y=6`**: ahí el valor verdadero es **1,5907**, no ≈1.
- **★★ Ψ-q RESPALDADO también bajo el perfil** (`Psiq_perfil_2026-08-13`, prefijado):
  (V) `gnp` clava el exacto en los 7 valores de `y` (`|z| ≤ 2,09`); (C2) `|Ψ₃(spread,12)−1|`
  = **0,004** contra vara 0,10 — por **debajo** de un sigma de cero; (C3) `twin` discrimina
  por **4 órdenes** (82,0). ⚠ (C1) falló, pero es **criterio defectuoso**: pedí monotonía
  estricta y la convergencia de `Ψ_q` **no es monótona** — el **host puro exacto**, donde
  Ψ-q está probado, también falla (C1) (sube en `y=9→10` y `12→13`). Registrado como
  defecto de diseño; **no se toca retroactivamente**. Queda abierto lo de siempre:
  **(P1-EQ) con constante explícita** (CLT local en dimensión constante).
  ★★ Y la reserva sobre `spread` quedó CERRADA con el exacto de dos bloques
  (`psi_q_spread_exacto.jl`, control a 6 decimales): **el MC clava el exacto en los siete
  `y` con `|z| ≤ 0,82`** — validación más fuerte que (V), porque es sobre un host CON
  estructura. El `0,043–0,068` de `y=8,9,10` era el valor VERDADERO, no residuo. Y la
  secuencia exacta de `spread` **también sube** ahí ⇒ (C1) lo falla la verdad de `gnp`, la
  de `spread` y el MC: mide monotonía, no convergencia.
- **★★ (EB-Ψ): el único criterio fallado, (E2), quedó RESUELTO** (2026-08-13,
  `EB_cola_2026-08-13.md`). Fallaba porque medía la **media** (3,0× a `ω=32`, vara 5×) y el
  enunciado es sobre la **cola** (*"todos salvo m^-δ"*) — diagnóstico escrito el 10/08, no
  ahora. Con `T := P[R > 2]` (y el 2 es la propia cota `ε₂ ≤ 2·2^ℓ/m`, no una vara nueva):
  sanos `T = 0` en `m = 256..2048` (`max R ≈ 1,30`), contraejemplo `T = 1,00 / 0,88 / 0,61 /
  0,36` en `ω = 8/16/32/64`. **Causa aislada**: en la configuración EXACTA donde falló
  (`m=512, ω=32`) la media da 3,61 y sin embargo **el 59 % de los cores viola la cota**
  contra 0 % en sanos ⇒ era la media, no `m` ni `ω`. ⚠ **NO prueba (EB-cond)**, que sigue
  siendo obligación de demostración (Plancherel conjunto en el árbol).
- **Robustez: la vida útil es 2,4× MAYOR de lo declarado** (2026-08-13, `robustez_gamma.jl`;
  control `η_crit = 0,662`, `B = 3,6719` reproducido exacto). El `3,6719` salía de `γ = 0,01`,
  o sea del `δ*` **más bajo**. Reparametrizado en `γ`:
  ```
  gamma    0,01     0,005    0,002    0,001
  delta*   0,02488  0,03024  0,03345  0,03453
  B diag   3,6719   3,5643   3,5058   3,4873
  margen   -3,35 %  -6,18 %  -7,72 %  -8,21 %   ← cuanto puede mejorar 3,7992 antes de
  ```                                             que el piso heredado nos alcance
  El salto CGMS→GNNW fue **4,8 %**: con la ventana declarada de 3,4 % el teorema **no**
  sobrevivía a otro salto igual; con **8,2 %** sí. ⟹ **la urgencia del manuscrito (§7) baja**
  — el piso sigue subiendo 1,7× más rápido que `δ*`, pero la carrera es más larga.
- **Manuscrito**: §7 lo subió de prioridad por la ventana de 3,4 %. ⚠ **Esa razón se cayó**:
  la ventana real es **8,2 %** ⟹ vale por sí mismo, no por urgencia.
- Grilla: **★ 108/108 CERTIFICADOS — COMPLETA** (2026-08-13: los 4 pendientes cayeron en un
  dia con la receta concentrada; `idx 99` fue el mas caro, F=17 con 34 grados en 2,5 h).
  ⚠ **Certificar `F` se corre CONCENTRADO, no en paralelo**: los 4 puntos a la vez daban
  1,8 threads efectivos cada uno y `--ilp-time` en `1e8` (sin tope por consulta) ⟹ 22,5 h
  adentro de la **primera** consulta dura. Un punto con 10 workers + `lb0 = F_previo` +
  paridad: **69 min**. Sólo 5 de 32 consultas son duras (`d ∈ [8,13]`).
  `repesca_concentrada.py`.

## Reglas de trabajo

**Matemática**
- **Rigor antes que envión.** Toda idea se testea con código antes de creerla.
- Etiquetar todo: **Probado / Reducción / Abierto / Condicional**. No mezclar.
- ⚠ **Nada sale del repo con etiqueta superior a su estado interno** (lección 2026-08-14:
  la v1 del paper type-based enunció como Teoremas lo que el mapa tenía Abierto —
  (P1-EQ)/(TRANS) — y la crítica de Dyson–McKay lo desarmó punto por punto). Antes de
  CUALQUIER envío: checklist enunciado-por-enunciado contra `MAPA.md`/estado (Theorem ⟺
  Probado acá; Medido ⟹ evidencia; Abierto ⟹ hipótesis o conjetura) + pasada adversarial
  independiente (crítica LLM hostil + los tests exactos de rigor) ANTES de que salga.
- **No especular con lo que "la comunidad sabe/espera"**: no estamos en la comunidad y no
  es un dato nuestro. Claims se calibran por estado de prueba; juicios de recepción, sólo
  con señales directas de adentro (p.ej. lo que McKay escriba textualmente).
- **Dirección del solver**: un ILP con timeout entrega una cota, nunca optimalidad. Para
  **maximizar** `F` un testigo alcanza; para **minimizar** `F` hace falta infactibilidad
  certificada, y un timeout debe **descartar** el candidato.
- Verificar a mano la propiedad del conjunto que devuelve el solver, siempre.
- **Todo criterio nuevo se corre PRIMERO sobre el caso exacto/probado: si la verdad no lo
  pasa, el criterio esta mal** (2026-08-13: (C1) lo fallaba la verdad exacta de gnp Y la de
  spread; (T1) pasaba degenerado 0>=0). Y la estadistica debe calzar con el cuantificador
  del enunciado: cola para "todos salvo m^-delta" ((E2)), nivel para convergencia no
  monotona ((C1)), la variable del regimen asintotico (curva, no m chico).
- **Fijar el criterio de corte ANTES de medir.** Es lo que salvó la lectura de `m=64` (tres
  veces: 16 → 20 → 24, siempre era saturación de búsqueda, no decaimiento).
- **Nunca inferir `f(n)` exacto desde un `F(G)`**: un `F(G)` chico es sólo testigo de cota
  superior. Y siempre tomar el **mínimo sobre `d`**, no una muestra favorable.
- ⚠ **Antes de leer un barrido, verificar que no esté saturado por el techo del host.**
  El 2026-08-12 cuatro secciones seguidas leyeron `F` creyendo leer `k`. Regla: medir `F`
  exacto primero y correr sólo donde quede holgura (`≥ 3` vértices).
- ⚠ **Un objeto medido y uno teórico con el mismo nombre no son el mismo objeto.** Antes de
  comparar, escribir de dónde sale cada uno (`kswaps_julia` §7octies).
- Si algo se va a mandar bajo mi nombre (mail, post, paper), resumen antes.

**Cómo trabajamos**
- **Una decisión a la vez.** Si pido "atacá A, B y C en paralelo", parar y proponer una bien.
- **Nunca usar la palabra "honesto"/"honestidad"** ni variantes. **Preferí ser intrépido**:
  ideas audaces, atacar de frente, arriesgar. La precisión se muestra testeando.
- No mencionar errores ya arreglados como advertencias; arreglar y seguir.
- **Nunca correr un solver o experimento largo en una llamada interactiva.** Siempre en
  segundo plano, con logs, guardado incremental y PID verificado vivo.
- **No ejecutar código en local en lo posible: el cómputo va a la VM** (`erdos`, ver
  Infraestructura). Local sólo para chequeos de segundos cuando la VM esté ocupada o
  apagada, y para editar/commitear.
- **No commitear en cada cambio.** Commit cuando yo lo pida o al cerrar algo — y
  **después de cada commit, push**.
- Al publicar: declaración explícita de uso de IA en agradecimientos (estilo Alexeev–Mixon).
- **Commitear los JSON que respaldan un paper.** El dataset de los 106 certificados se perdió
  por no estar en git ni en el blob, con el paper ya escrito y enviado.

## Infraestructura — trampas ya pagadas

- El proceso de Python acá se llama **`python3.13`**, no `python`.
- El `python3.13` del PATH de Git Bash **no tiene numpy**: usar la ruta completa
  `C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe`.
- **Julia**: `C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe`.
  **No hay paquetes instalados** (`SpecialFunctions` NO está): escribir `lgamma` propio
  (Lanczos, en `sigma_celda.jl`) o usar binomios exactos en `BigInt`. **139×** en conteo
  exhaustivo, 700–800× en dinámica, **44–124×** en el medidor de `Σ`. ⚠ `ORTools.jl` roto SOLO en Windows
  (JLL mingw); **en Linux `ORTools_jll` instala y carga** (verificado en la VM,
  2026-08-14) — CP-SAT nativo desde Julia es viable ahi si hiciera falta.
- ⚠ **Julia no admite `cond && f()` con `@__FILE__` al top level** ni `x = ...` en soft
  scope dentro de `for` al top level: envolver en `if ... end` y en funciones.
- **★ Para validar un port contra Python con tolerancia 0, replicar el RNG** (`pyrandom.jl`:
  MT19937 de CPython, `seed`/`getrandbits`/`_randbelow`/`sample`, 20/20 validado). Con el
  stream idéntico, **todos los acumuladores enteros coinciden bit a bit** y la aceptación
  deja de ser estadística. Alternativa más barata: grabar los sorteos de Python y
  consumirlos desde Julia (`Replay` en `sigma_core.jl`).
- **`pkill` no existe** en este Git Bash: usar `Stop-Process -Id <pid> -Force` (PowerShell).
  Y si se usa `pkill -f` en la VM, **poner el patrón entre corchetes** (`certify[_]boot64`) o
  el comando se mata a sí mismo.
- **`secretos/storage.txt` tiene BOM**: `az` falla con `Failed to parse: https://\ufeff...`.
  Limpiar con `tr -d '\357\273\277\r'`.
- Para procesos que **sobrevivan** a la shell: `Invoke-CimMethod -ClassName Win32_Process
  -MethodName Create` con `cmd /c ... > log 2> err`. `nohup` no sobrevive a que suspenda.
- `rng.integers(0, 1 << C(m,2))` **crashea** en `m ≥ 12`. Usar moneda por par.
- Grafos casi-regulares son el **peor caso** del ILP de `F`.
- `F` exacto barato: preguntar **"¿existe inducido `d`-regular de tamaño ≥ k?"** (`Σx ≥ k`) en
  vez de maximizar. `exact_F_fast.py`.
- **CP-SAT (OR-Tools) es el backend más rápido, validado 10/10** (`exact_F_cpsat.py`): 2.5× en
  probar infactibilidad y 10–300× en encontrar testigos vs Gurobi. Paraleliza solo
  (`workers=`). Gurobi queda para `computeIIS`. HiGHS se queda sin RAM antes que sin tiempo.
  Chuffed le gana 1,47× en UNSAT pero pierde 3,16× en SAT.
- ⚠ **Al validar contra resultados guardados**: `refute_half` se detiene en la primera
  instancia que refuta, así que su índice no es el 0. Comparar **índice por índice**.
- **Nunca editar un script bash mientras bash lo ejecuta** (lee por offset). Matar y relanzar.
- **VM Azure**: la vigente (2026-08-14) es `erdos` (16 cores, 31 GB) en **`ERDOSGROUP`**
  (sin guion — VM nueva; la clave del repo se inyecto por `az vm run-command`). Historicas:
  `erdos2` (80 cores) en `ERDOS_WUS2`, `erdos` vieja en `ERDOS_GROUP`. Chequear con
  `az vm list -d --query "[].{n:name,g:resourceGroup,estado:powerState}" -o table`.
  Clave en `secretos/erdos_key.pem`, usuario `azureuser`, setup en `~/erdos` (venv, ortools,
  gurobipy). Resultados al blob `erdosres5121/resultados` (credenciales en `secretos/`).
- **Bajar los resultados de la VM antes de apagarla**, uno por uno con `scp` (el `scp` con
  varias rutas remotas entre comillas falla).

## Estructura

```
README.md                ← documentación completa (ES); §15 = estado y plan
CLAUDE.md                ← este archivo (operativo, corto)
MAPA.md                  ← mapa de decisión vigente
documentos/              ← estado_2026-08-09 (entrada), notas técnicas
historia/                ← archivado, NO se carga en contexto
codigo/                  ← solver, pipeline, experimentos
codigo/resultados_funsearch/  ← datos (JSON + logs)
paper/arxiv/             ← paquete de envío + checklist
```
