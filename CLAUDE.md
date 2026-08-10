# CLAUDE.md — Erdős #82 (operativo)

> Se lee en **cada** request: mantenerlo corto. El detalle vive en documentos que se leen
> **sólo cuando hacen falta**:
> - **`MAPA.md` ← LEER SIEMPRE AL EMPEZAR.** Mapa de decisión vigente (603 líneas): logrado,
>   vigente, cerrado, retomable.
> - **`documentos/consolidacion_RAM_2026-08-08.md` ← la línea de trabajo actual**: la cadena
>   (RAM) completa con cuantificadores, la tricotomía de host (⚠ banda rala = costura nueva),
>   M1+M2-min como núcleo, y el mapa a #82. Las pruebas en detalle: `sintesis_RAM_2026-08-08.md`
>   y las notas del 2026-08-08 (N1, N4, switching, M2, EQ/T2).
> - **Plan operativo**: `documentos/plan_ideas_2026-08-08.md` (10 ideas nuevas N1–N10,
>   BOOT′ primero, sin VM; actualiza a `plan_iteraciones_2026-08-07.md`, cuyas I1–I5 están
>   hechas).
> - Paper: **enviado a arXiv el 2026-08-08** (`submit/7926821`, pendiente de anuncio;
>   endorsement de McKay). McKay avisó por mail que Dyson–McKay preparan v2 con `2.424√n`
>   (peor que nuestro `√(2e) = 2.3316`): el timestamp ya está asegurado. `paper/arxiv/`,
>   checklist post-envío en `ENVIO_arxiv.md`.
> - Techo de la ruta modular, `ρ(n)`: `documentos/reformulacion_rho_2026-08-04.md`.
> - Las 13+2 herramientas descartadas: `documentos/nota_structural_intractability_draft_v0.md`
>   y `sintesis_RAM` §7.
> - **Histórico**: `historia/` (estado hasta 2026-08-01, secciones 4bis–4septies del MAPA, y
>   las notas superadas del 2026-08-08).
>
> Repo: https://github.com/arielelevy/erdos-82 (privado).

## El problema

**Erdős #82** (Erdős–Fajtlowicz–Staton, ~1980). `F(G) = max{|U| : G[U] regular}` (inducido),
`f(n) = min{F(G) : |V|=n}`. Probar `f(n)/log n → ∞`. Abierto desde ~1980 (~46 años). Es **#82**, no #81.

Idioma de trabajo: español, términos técnicos en inglés cuando corresponda.

## ▶▶ ESTADO AUTORITATIVO — leer `documentos/estado_2026-08-09.md` PRIMERO

**(RAM) NO está probada.** Arquitectura completa; todas las piezas cerradas menos
**(TD)**, reducida a una condición numérica constante (`Σ^{1/k} ≤ 1.947`, medido
`1.678–1.787`, **margen 4–6×**) más dos eslabones localizados: (i) `casi-regularidad
interna ⊥ paridad Σ_u|N(u)∩J'|` (η_F no absorbible, Lema η negativo); (ii) conectividad
de 2-swaps entre clases de tipo (herramienta existente, `R1_switching_TD` §1) ⟹ la
negación fuerza XOR-módulo lineal, sesgo `t ≈ 0.89` vs `t_boost ≤ 0.11`, **margen 8×**.
Segundo abierto: **(EB-Ψ)** (entrada blanda bajo el perfil).
**Decisiones vigentes**: WLOG `q ≥ ½` adoptada ⟹ **la cuatricotomía COLAPSA** (las tres
ramas ralas tienen `d < m/2`: vacías; rango operativo `q ∈ [0.500, 0.544]`);
`t_boost(δ)` es función (0.0626 / 0.0871 / 0.1102 — el `0.134` está muerto); un solo
parámetro `B̂_σ` density-free; `ε₀ > 0.088` es constante nueva del sistema.
⚠ **Regla adoptada**: ninguna nota declara el estado global; sólo el suyo, y apunta a
`estado_2026-08-09.md`. (El 2026-08-09 se declararon tres estados incompatibles el mismo
día.) Grilla: **100/108 certificados** (faltan 8, todos `m=48`).

## ▶ Histórico de la jornada — 2026-08-08/09

**Dos metas, deliberadamente separadas** (detalle y pruebas: `sintesis_RAM_2026-08-08.md`):

1. **(RAM) `f(n) ≥ (½+δ)log₂ n` — el blanco alcanzable.** La primera cota inferior de
   `f` con **mecanismo no-Ramsey**. ⚠ Vara recalibrada (2026-08-09): el piso heredado
   vigente es `0.5192·log₂n` (GNNW 2024, `R(k,k) ≤ 3.8^{k+o(k)}`, verificado), no `½` ⟹
   ventana publicable `δ ∈ (0.02, 0.131)`; comparar siempre contra 0.5192, no contra 0.5
   (`documentos/piso_GNNW_2026-08-09.md`). Está probado: el **álgebra de los 1-swaps** (mueven
   exactamente dos grados ⟹ generan el subretículo de suma par = lo que la paridad permite),
   el **teorema de umbral** (`#1-swaps ≈ y²m^{1−c}`, umbral en `c = 1`; unifica cuatro
   negativos viejos del proyecto), el **Lema D** (distancia media entre filas `≤ m/2`) y el
   **Teorema T v2** (`F ≥ ηm` o `E[#swaps] = Ω(y²)`). El steering es un **b-matching**.
   ⚠ **Hueco único, cuantificado**: la clausura falla por un **factor ≈3** y el Lema D es
   ajustado ⟹ hace falta **estructura**, no conteo.
2. **#82**: `(EQ) ⟹ T1-débil` (probado, `ε < 1/2`) más **T2**. Los tres accesos conocidos a
   (EQ) están cerrados por el régimen `t ≪ k`, que **Ramsey fuerza**; T2 sigue abierto y es
   comparable en dificultad a #82. Para avanzar hace falta una idea nueva en `t ≪ k`.

**▶ Re-derivación en frío HECHA (2026-08-08 noche) — resultado dispar**: el **Lema E
resiste** (nota de borde en `ζ = ½`, cosmética); el **Lema S2 quedó REFUTADO con
certificado** (`C₅`, `y=4`: LHS = 1, RHS = 0; falso en 85–90 % de los grafos chicos —
`codigo/refutar_S2.py`). El paso "itera" no itera: la torre da un solo factor. El objetivo
de R2 sigue vivo medido (`G(m,½)`: sesgo ≈ 0 en `y ≪ m`; `K_m`: ±1 = caso A1,
`codigo/medir_sesgo_slice.py`). **Misma noche, `w=1` PROBADO**: Lema W1
(Krawtchouk + Cauchy, dos regímenes, `κ(η) = log₂ 1/(1−2η)`), verificado 0/560
(`documentos/R2_w1_slice_2026-08-08.md`, `codigo/verificar_w1.py`). **Y la identidad del
flujo re-derivada: resiste** — regla completada (E ✓, S2 ✗, flujo ✓); dos costuras de
cuantificadores para M1 (por-par vs agregado, medida 5–31 %; no-foso = M2)
(`documentos/RAM_flujo_rederivacion_2026-08-08.md`).
**Gauss-rango ABIERTO la misma noche, dos resultados**
(`documentos/R2_G1_dicotomia_slice_2026-08-08.md`): **Lema G1 probado** — primera cota
rigurosa del sesgo cuadrático en el slice, `|E|² ≤ 1/m + media de W1 sobre pares de
filas`, con dicotomía cuantificada y transitiva (G1′); y el eslabón
"gemelos-entre-clases ⟹ A1 ⟹ F lineal" **refutado con certificado** (bloque `K_{A₀,Y}` +
aleatorio en clases: sesgo +0.50 constante, `F = 10,10,11` certificado a `m=24`).
**(R-mod) avanzado la misma noche** (`documentos/R2_Rmod_estructura_2026-08-08.md`):
**Lema R1 probado** — `a ↦ M_a = D_aA + AD_a` es F₂-lineal, `rank(M_a)` es norma de
grupo, núcleo = `{0,𝟙}` = la paridad (¡el centro de la bola de degeneración!), sesgo cubo
`≤ 2^{−rank/2}` (Weyl, verificado exacto). Puente probado: mala-en-slice ⟹ `supp(a)`
esconde las diferencias de una clase grande ⟹ **casi-módulo del host** (= el objeto de
N5; la arquitectura converge). Queda: **(R-count)** conjetura de conteo (#malas ≤
`f(ε,δ,σ₀)` sin casi-módulos; el ejemplo blow-up-estrella la cumple: 6 malas coset, rango
2, sesgo +0.5) y **(R-modulación)** — malas ⟹ factor `Θ(1)` en el conteo, calco del
término de paridad de `(*)`. **(R-modulación) PROBADA la misma noche**
(`documentos/R2_Rmodulacion_2026-08-08.md`): identidad exacta mod-2
(`2^y·P(deg ≡ ε) = Σ_c ±sesgo de partición`), la paridad y las malas son los términos
coherentes, modulación **aditiva** `≤ 2Σσ` — y el test con criterio prefijado CUMPLE
clavado (dif. medida +0.90/+1.01 vs predicción +1.00; control en el baseline teórico 2).
**(R-count) DISUELTO la misma noche**
(`documentos/R2_Rcount_capa2_2026-08-08.md`): era la pregunta equivocada — la capa mod-2
reindexada por particiones da `Ψ = Σ C(y,w)β_w` con cada término W1 puro
(`O_c` = soporte de `Σ filas` sobre F₂), y el **Teorema Ψ** (probado condicional) la hace
converger bajo la jerarquía **(H_w)** de gaps de gemelos generalizados (`w=1` =
normalización, `w=2` = gap de gemelos, `w≥3` = XOR-módulos, nueva). Medido con criterio
prefijado: **6/6 CUMPLE** — minimizadores certificados `Ψ = 2.00–2.06`, contraejemplo
`2.997` vs 3.0 predicho, y (H_w) de hosts reales **en el piso de fluctuación** `√(2/πm)`.
**Capas q>2 hechas la misma noche** (`documentos/R2_capas_q_2026-08-08.md`): **W1-q
probado** (dos regímenes, Cauchy 2º orden; parámetro = Fourier del histograma `ĝ_k`;
`q=3` regala `ĝ₂ = conj ĝ₁`; `q=4` paga la sombra de paridad en nivel 2 y `λ₄ = 0.707`
lento). ⚠ **Ψ-q a `y=6` FALLA prefijada** — autopsia: baseline finito mal calibrado
(indep exacto da 1.555, no 1) + `q=4` dominado por átomos casi-regulares; el mecanismo
intacto: **(H_w, q=3) clava `√(λ₃^{2w}+piso²)` a 2–3 decimales sin parámetros** y la capa
2 era especial (`λ₂ = 0` exacto). El mapa gráfico del camino: **README §15.4ter**.
**Además, misma noche**: **N2 formalizado** (Teorema N2 bootstrap lineal + corolarios;
Ruta B empaquetada — `N2_teorema_condicional_2026-08-08.md`) y **B(G) de T2 medido**
(`T2_B_codeg_2026-08-08.md`): minimizadores codegree-balanceados = `G(m,½)` al decimal ⟹
T2-para-hosts-duros es la rama "contar" = **el mismo núcleo R2**; el parámetro operativo
es `B_spec` (C2 falló en `B_par` — rango bajo se diluye en RMS); N9 baja de prioridad.
**(H_w) FORMALIZADA y el ENSAMBLAJE DE M2-MIN ESCRITO, misma noche**
(`RAM_Hw_jerarquia_2026-08-08.md`, `M2min_ensamblaje_2026-08-08.md`): (H_w) es el
espectro de pesos de entradas ralas de `A` (norma `wt(Ax)`; `w=1,2` = hipótesis
existentes; fallas = XOR-gemelos en cosets; colas medidas finas en hosts reales, gordas
en el contraejemplo exactamente en `w=1,2`; puente P27b: (H ⟸ no-step)). El ensamblaje
reduce M2-min a **cocientes host/sub-host** (identidad exacta) con cada término
adjudicado a una pieza de la noche, y expone **la costura nueva (S1): herencia de la
normalización bajo borrado de `D_ac`** — forma (H_2)-cruzada, medible.
**S1 MEDIDA (2026-08-09 madrugada)**: vale en hosts reales con margen 100× (media
0.0000–0.0003 vs 2 % permitido; contraejemplo elevado 17× relativo — C2 falló por barra
mal calibrada, |D'|≈10 quita potencia a 3σ) **y reducida a `B_spec = O(1)`** (traza de
codegrees centrada sobre `D'×D'` — el parámetro de T2): esquema de dos líneas, formalizar
en la pasada de M1 (`M2min_ensamblaje` §4, bloque S1).
**(H_w) CUANTIFICADA (2026-08-09 madrugada, `Hw_cuantificada_2026-08-09.md`)**: la
jerarquía **en media colapsa a niveles 1–2** (PROBADO, dos líneas — sólo normalización +
gap de gemelos); la **cola** `δ_w ≪ 2^{−y}` sale por momentos `2k = 2y` con constante
`B_spec` (tercera aparición del parámetro) módulo **UNA** hipótesis limpia:
**(H̄)** — fracción de XOR-módulos de orden `j ≤ 2y` acotada `≤ m^{−j/4}` (medida ≈ 0 en
hosts reales a `j ≤ 6`; prueba candidata = no-step/P27b, tipo Frieze–Kannan).
**H-cola redactada en parte (2026-08-09, `Hcola_momentos_2026-08-09.md`) — dos
simplificaciones y una corrección**: (i) las colas necesarias son **polinomiales**
(`2^y = m^c`) — Chebyshev + colapso alcanzan en los extremos; (ii) **side-swap**
(condicionar el lado grande `w* ≥ y/2`); (iii) `B_spec` fuera de H-cola; (iv) **(H̄)
debilitada a orden constante** `j ≤ O(1/cκ̃)` — el rango `j ≤ 6` ya medido la cubre.
⚠ Corrección: el régimen medio es un **bootstrap convergente en O(1) rondas** (inducción
real por escribir), no plantilla — el "estándar" de anoche era optimista en precio.
**Banda rala HECHA en pasada de constantes (2026-08-09, `banda_rala_2026-08-09.md`)**:
piso de independencia sube a `d ≤ m/y` (Turán, probado); rama CLT-rala cuantificada
exacta (`yd/m ≥ ln y/2`, la cadena corre igual); ⚠ **rendija Poisson nueva**
(`m/y < d < m·ln y/(2y)`, ancho loglog): presupuesto sobrado (`y·ln y` vs `1.26y²`),
falta el CLT local en régimen Poisson — tercera parametrización de lo ya construido.
Tricotomía → **cuatricotomía**.
**Bootstrap de H-cola RESUELTO en estructura (2026-08-09,
`Hcola_bootstrap_2026-08-09.md`)**: es **UNA ronda** (hipótesis a orden constante →
momentos al nivel `ℓ` → Markov), sin recursión. ⚠ Pared identificada y esquivada: el
peor caso del gap pediría `ε₀ > 3/8`; la salida es **tipicidad + layer-cake** (el
colapso da el típico `(1−2ε₀)^{j/2}`, elevado a `ℓ` recupera la potencia `r`). Precio:
**(H̄-final)** = `P(β̃_J > m^{−γ'}) ≤ m^{−C}` a órdenes constantes — medida consistente
con `C ≈ 1` a `j ≤ 6`. Queda el layer-cake con constantes (bookkeeping).
**H-cola CERRADA condicional (2026-08-09, `Hcola_layercake_2026-08-09.md`)**: el
layer-cake colapsa a **dos capas** (arriba del umbral paga (H̄-final) `m^{−C}`; abajo,
W1 da `m^{−γ'y/4}` superpolinomial) — **Teorema H-cola PROBADO con constantes
explícitas, condicional a (H̄-final) con `C > c+¼`** (trade-off `γ`), y con él el
Teorema Ψ y la capa mod-2 de M2-min. `C_emp ≈ 1.0–1.2` medido ✓.
**M1 REDACTADO Y MEDIDO (2026-08-09 mediodía, `M1_bulk_2026-08-09.md`) — C2/C3/C4
CUMPLEN, re-derivado en frío en la misma sesión**: telescopio destino-agregado (cierra
la costura (a) del flujo), **Lema M1-P** (pares candidatos; la meseta `(+1,−1)` = mitad
de `𝒮₂`, medida 0.49–0.51 clavada; ⚠ la adyacencia del signo vive en el testigo), calco
del Prop 4.2 **corregido** (`Z` es log-normal, `Var(lnZ) = Θ(y)` vía Efron–Stein + pares
con solapamiento `e^{qr}`; el calco es el método, no la conclusión — y alcanza: el
telescopio tolera `m^{Θ(1)}` por nivel), **Lema S1 PROBADO** (todo par,
`Σdev² ≤ λ/κ₀` con `λ = ‖A−p𝟙ᵀ‖²`, verificado 0/2400, margen 5–12×; parámetro
`B̂_spec = λ/m` ≈ 1 en hosts reales, 2.74 en contraejemplo; ⚠ `λ ↔ B_spec` de T2 queda
como cálculo), **ley de bajadas** `avg-baj_t = 0.3·(t/y)²·E[Z]` universal en tres
escalas. **Corrección v2 (misma jornada): M1 quedó SIN abierto propio** — con la ley
`(t/y)²·E[Z]` el telescopio cierra con la cota **trivial** de subidas (`K < 2/(1−ν')`,
margen en toda la ventana); (M1-tilt) degradado a lectura (medido 1 ± 0.005); el único
condicional de M1 ((M1-desc)) es el kernel (Q) de M2-min con multiplicidad `Θ(t²)`.
**Todo el peso de (RAM) vuelve a un solo lugar: M2-min.**
**Y recalibración del piso (`piso_GNNW_2026-08-09.md`, misma sesión)**: ver meta 1
arriba — ventana publicable `δ ∈ (0.02, 0.131)`, encuadre "mecanismo no-Ramsey",
README (gráficos con banda Ramsey `[0.519, 2]`), MAPA, síntesis y consolidación
actualizados; "~70 años" → "~46 / desde ~1980" en todo lo que circula (paper arXiv
limpio, no menciona la edad).
**Rendija Poisson RESUELTA en marco (2026-08-09 tarde,
`rendija_poisson_2026-08-09.md`)**: (i) la rendija es **vacía para `y ≤ 7`**
(`m ≲ 6700`) y de ancho 4 % en su mínimo — 100 % asintótica; (ii) el marco CLT-Poisson
de la mañana **REFUTADO con criterio prefijado** (producto marginal falla 8.8×: los
pares compartidos son el fenómeno a `λ ≈ 1`); (iii) el marco correcto es **𝓗-conteo**
(`Σ_r |𝓗(y,r)|·p^{yr/2}(1−p)^{…}`, McKay–Wormald 1991 = la cita del paper, sin factor
de paridad) — validado fresco, ratio 1.014 — y **absorbe el tramo bajo del CLT-ralo**:
la cuatricotomía tiende a volver a tricotomía. Queda: patrón-pesos en host
determinístico = kernel (Q)/S1 (el de siempre).
**(Q) MEDIDO = 1 (2026-08-09 tarde, `Q_cociente_medido_2026-08-09.md`)**: el cociente
central de M2-min, exhaustivo con criterio prefijado — CQ1/CQ2 cumplen 10/10
(agregado 0.92–1.01 en minimizadores y `G(40,½)`; contraejemplo apenas 1.08–1.28: el
bloqueo, si existiera, es coherencia, no volumen — lo que Mod-2/Ψ modela). La
contraparte del tilt de M1: patrón ⊥ posición, medido de los dos lados.
**R1 EJECUTADA: (Q)-gaussiano ⟸ (TD), exacto y medido (2026-08-09 tarde,
`R1_switching_TD_2026-08-09.md`)**: el switching de gemelos-sobre-core factoriza por
`(F,π)` **sin residuo** (las dos identidades comparten `Σ|T_π|`) ⟹ ratio
hipergeométrico ⟹ `|𝒲_0| ≥ (1−x)^{y−2}|𝒲|(1−O(yε))` **condicional sólo a (TD)**
(equidistribución de clases de tipo a través de `D'`; clases grandes ⟺ `c < 1`, el
umbral de siempre). (TD) por Fourier = sesgos (H_w) **cruzados** con `D'` (falla ⟺
XOR-módulo que predice `N(a)ΔN(c)`). Medida prefijada CT1/CT2: **CUMPLE** —
`z² = 0.985–1.03` en `G(256/512,½)`, 0 colas; contraejemplo elevado 3× (la predicción
discriminante ✓). **La dureza de M2-min quedó comprimida en (TD) + (H̄-final)** — dos
enunciados de la misma familia espectral.
**(TD) FORMALIZADA y TEOREMA (RAM) REDACTADO (2026-08-09 noche,
`TD_formal_2026-08-09.md` + `teorema_RAM_2026-08-09.md`)**: **Lema TD-X** (exacto,
0/200): `1_{D'} = (1−χ_{ac})/2` ⟹ los sesgos cruzados son (H_w) **puros** en órdenes
`≤ y+1` — no hay familia cruzada; intercambio de sumas + C-S por peso ⟹ (TD) contra la
energía (H_w) con `ε = O(m^{−½})` ⟹ **(TD) condicional a (H̄-final)+B_spec, sin
hipótesis nueva**. Con eso el **Teorema (RAM) quedó enunciado completo y condicional
sólo a (H̄-final) + B_spec = O(1)**, con la lista exhaustiva de pasadas pendientes
(molienda, sin ideas: teorema_RAM §3) y el encuadre de publicación (mecanismo
no-Ramsey vs piso GNNW). README: línea de flotación al tope.
**DECISIÓN (2026-08-09 noche): (RAM) INCONDICIONAL — condicional no sirve como método.**
Ataque abierto en `DIC_Hfinal_2026-08-09.md`: (i) **re-scoping** — en el layer-cake un
`J` con `β̃ ≤ m^{−α}` contribuye `β̃^ℓ` = cuasi-poli-chico GRATIS ⟹ (H̄-final) se achica
a **(H̄-const)** (sólo sesgos a escala CONSTANTE, fracción `≤ m^{−C}`; validar contra el
bookkeeping fino); (ii) falla j=2 ⟹ `m^{1−C}` vértices `(½+ρ)`-alineados a patrón fijo
(trivial por pivote; **Lema DIC-C** centroide probado+verificado para clusters/j≥4);
(iii) **el único eslabón idea-sized que queda**: *alineación a patrón fijo ⟹
`hom > (½+δ)log₂m`* — boost de Erdős–Szekeres, el género de CGMS/books: hay literatura
fresca para calcar. **Molienda pasada 1 (`molienda_RAM_2026-08-09.md`)**: energía =
identidad de Krawtchouk (exacta, 0 fallas) y λ↔B_spec cerrado por unificación
(`B̂_spec = ‖A−p𝟙ᵀ‖²/m`, ratio medido 1.000; typo de TD_formal corregido).
**(BOOST) atacado (`BOOST_ES_2026-08-09.md`)**: caso extremo PROBADO (alineación
completa ⟹ `ω(B)+ω(T)` ⟹ boost `(1−C/2)`); **ganancia por paso PROBADA** (convexidad:
spine aleatorio da `E|B_s| ≥ M(½+ρ)^σ` vs `M2^{−σ}` — exceso exponencial de books =
la moneda de CGMS); discriminante MEDIDO (`hom` exacto a m=40: contraejemplo 9–10 vs
`G(m,½)` 7–8). **La pared con nombre**: la ventaja por fila no hereda al refinamiento
(= el contenido del teorema CGMS). Plan: calcar el key lemma de CGMS/GNNW (leer
2303.09521 con la pregunta "¿corre local sobre (B,Z)?"), o el dilema de incremento
(la caída de densidad por fila = masa de sesgo para la otra rama); la vara es MÁS BAJA
que CGMS (el exceso de books ya viene de hipótesis).
**★★ EL CALCO HECHO (`calco_GNNW_2026-08-09.md` + `K_p_gnnw.py`) — (H̄-final) SE
DISUELVE EN UNA DICOTOMÍA CON LAS DOS RAMAS DEMOSTRABLES**: (i) el **Lema 11 de GNNW
es LOCAL** (candidato = cualquier par; verbatim en la nota) — importa directo;
(ii) sesgo `t` ⟹ candidato `(B,Z)` con densidad `½+t/2` POR FILA (probado, dos líneas
— dos autocorrecciones en la pasada: el factor 2 de densidad y el κ_G lineal falso);
(iii) `K(p)` computado con su propia región `ℛ` (verificado por código): cruce con la
vara en `p ≈ 0.567`, `K(0.625) = 0.5448` — su 0.5192 paga una dicotomía de densidad
que nuestro candidato no paga; (iv) **dicotomía por capas SIN gap**: zona libre del
layer-cake `t ≤ ¼` (sin hipótesis, `(c/2)log₂(1/t) ≥ c`) + zona boost `t ≥ 0.134` —
solapamiento `[0.134, 0.25]`. Precio: la ventana de (RAM) incondicional baja a
`δ ∈ (0.02, ~0.045)` (fina en la frontera `t₁ ≈ 0.23`, justo sobre la vara GNNW).
⚠ Falla registrada: dicotomía de UNA escala imposible (C = 0.8 vs pivote) — misma
lección que la dicotomía métrica de T1.
**Perfil de capas con navaja (`perfil_capas_2026-08-09.md`, cierre)**: `j ≥ 4`
CERRADO (pivote de prefijo → recursión a j=2, DIC-C de repuesto); curvas
`C_boost/C_cake` punto a punto **corrigen el "sin gap"**: bajo `ℓ = y/2` el `δ*` da
≈ 0.017 (✗ debajo de la vara); bajo la estructura real `ℓ = y−w` da ≈ 0.03 (✓).
⚠ Amplificación recursiva del pivote: NO existe (2t−1 < t), registrada muerta.
**EL número que decide: la optimización conjunta `(w,t)`** (30 líneas sobre
`K_p_gnnw.py` + pesos de Ψ, criterio prefijado `δ* > 0.0192`) — el próximo bloque.
**★★★ LA CONJUNTA CORRIDA Y CUMPLE (2026-08-09, cierre real — `perfil_capas` §5)**:
la pared del `+¼` se disuelve (layercake §3: `C > c+4γ`, `γ` chico gratis); primer
intento 0.013 ✗ → autopsia: bug en `K(p)` (`λ>1` pide `λ·G(1/λ)`, no `G(λ)`) →
corregido: **`δ* = 0.025–0.030 > 0.0192`** (γ = 0.01/0.005, binding `t = 0.63`).
**La dicotomía CIERRA incondicional: (RAM) con `δ ∈ (0.02, ~0.03)`, sin ninguna
hipótesis con nombre.** README actualizado (línea de flotación + mapa).
**Cierre de la noche**: Teorema (RAM) v2 redactado (`teorema_RAM` §0); S2 y S3
DISUELTAS (meseta = (Q)·y; DFT de soporte finito — `molienda` §3); suma sobre
plantillas = forma ψ de T v2; **H-cola SIN hipótesis** (`Hcola_layercake` §3bis:
perfil graduado sustituido en tres líneas + conteo `C_r` explícito — el "bootstrap
por escribir" quedó cerrado; la negación del perfil activa la rama GNNW).
**ADVERSARIAL ×3 HECHO (`adversarial_RAM_2026-08-09.md`) — un crítico, dos citas,
framing resuelto**: pasadas 1–2 sobreviven (A1: cuantificar el perfil sobre
sub-hosts — arreglo limpio por monotonía de hom; B2: re-leer el PDF de GNNW para
blindar el Lema 11 asimétrico); **pasada 3 encuentra C1, LA COSTURA**: la demanda de
energía de (TD) (`ΣS² ≤ C(m,w)·O(m)`) no está en el perfil de la conjunta — masa
sesgada `m^{−1}…m^{−0.5}` a escala constante rompe la energía sin ser pivotable;
defensa candidata: descarte de plantillas (pesos `m^{−w_J}`), derivación fresca
obligatoria. **Ventana δ provisoria hasta C1**; fallback: v1 condicional. Framing
"no-Ramsey" escrito en `teorema_RAM` §0.15 (tres capas; fraseo blindado de abstract).
README degradado a la verdad. La entrada blanda NO es host-free (unión-de-cliques la
refuta): va bajo el perfil (`molienda` §4).
**★ C1 RESUELTA (2026-08-09, `C1_energia_TD_2026-08-09.md` +
`verificar_C1_energia.py`, 0 fallas)**: la derivación fresca muestra que la zona
`m^{−1}…m^{−0.5}` rompía el *piso*, no la cadena — el telescopio pide sólo
`yε = o(1)` y hay holgura `m^{½}` (`ε` extra `= t^{w/2}m^{−ρ/2}`; el descarte de
plantillas NO hizo falta). La energía de (TD) colapsa **entera al perfil de orden 2**
(En-K + W1: `μ_w = E[β̃₂^w]`) y el **Lema C1-E** (`16B̂²/m² − 1/m ≤ μ₂ ≤ 4B̂_spec/m`,
espectral de 1 línea, verificado exacto; `B̂ = 1.00` en `G(200,½)` clava la medición)
mata toda masa polinomialmente rara vía Chebyshev (`F₂(t) ≤ 4B̂/(mt²)`). Bonus: (TD)
tolera `B̂_spec ≤ m^{1−ρ}`, ya no pide `O(1)`. **Residuo** (más angosto que C1): masa
Θ(1) a escala `< 0.134` = la rama `B_spec`-grande YA declarada, ahora cuantificada
(rank `O(1)` graphon por traza) con plantilla de cierre: estratificación de
plantillas + cancelación en (Q) (mecanismo Mod-2), compartida con C2. **La ventana
`δ ∈ (0.02, ~0.03)` deja de ser provisoria por C1.** Además: **§0.16 vara
paramétrica** escrita en `teorema_RAM` (pedido de Ariel): enunciado contra
`1/log₂B`, break-even `B ≈ 3.70–3.745` vs 3.8 vigente; la rama de sesgo compone con
mejoras vía interfaz de books, la de conteo es ciega a `B` (estructural:
unión-de-cliques refuta "piso+δ′" host-free).
**★★★ RAMA PARALELA — EL UMBRAL ES MÓVIL (`tecnicas_exportables_2026-08-09.md`,
`medir_kswaps.py` + `medir_kswaps_dinamica.py`)**. Tres auditorías adversariales del memo
de compresión (dinámica / Halász / KSSS) coinciden: **la única pared dura de la
arquitectura es el umbral de swaps `c = 1`** — todo lo demás son constantes. Pero el
umbral está probado sólo para `k = 1`, y la granularidad es **parámetro libre**. Con
`k`-swaps (granularidad 1 sobre los `y−k` intactos): `p_k = C(2k,k)/4^k` ⟹
`#k-swaps ≈ m^{k − c·log₂(1/p_k)}` ⟹ **umbral `c_k = k/log₂(1/p_k) ≈ 2k/log₂(πk) → ∞`**
(`c_1 = 1.000` reproduce exacto el teorema probado; `c_2 = 1.413`, `c_4 = 2.138`,
`c_8 = 3.407`). **K1 CUMPLE 45/45** (obs/pred 0.65–1.38 vs criterio [0.4,2.5], `k=1,2,3`,
certificados + `G(m,½)`); K2 CUMPLE (a `m=40,y=10`: 5.8 → 109 → 1435 movimientos);
K3′ parcial (`k=2` 60 % vs `k=1` 0 % en la escala dura; `k≥3` confundido por cobertura
0.8 %/0.06 % — mide buscabilidad, no disponibilidad; el flujo sólo necesita existencia).
Los `k` recién llegados no heredan grado ⟹ factor `y^{−k/2}` = **polilog, el umbral
sobrevive**; álgebra/paridad/retículo se heredan sin tocar. **La barrera "no hay
constructivo arriba de `log₂m`" — que explicaba cuatro negativos del proyecto — es del
MOVIMIENTO, no del problema.** Escalera (con `c*_k ≈ 0.63·c_k`, conjetura): `k≈8` sería
el primer mecanismo capaz de superar `2log₂n` = techo de TODA ruta Ramsey; **`k = ω(1)`
creciendo arbitrariamente lento ⟹ `f/log n → ∞` = #82**. Precio identificado y finito:
(a) re-derivar la clausura para `k`-testigos, (b) la rama estructural a escala `ω(log)`
debe ir por **A1/A2 (gemelos), no por books** (GNNW topa en `2log₂n`). Además: 7 técnicas
exportables inventariadas con ancestro (cocientes-vs-absolutos = pro-concentración por
switching, la más valiosa; W1/En-K; R1/F₂; eliminación de hipótesis por dicotomía
graduada; Lema 11 local; C1-E). Descartados por las auditorías, no reabrir: "matar la
dinámica" (el CLT local directo es FALSO host-free y probaría `f = Ω(n^{2/3})`), Halász
para C1 (los pesos `m^{−w_J}` son `C(m,w)/m^w ≤ 1/w!`, contabilidad), KSSS a escala log
(su Thm 1.5 pide `|U|` lineal; `m^c` frecuencias dejan la unión en el borde).
**★ RESIDUO CERRADO — (RAM) SIN ASTERISCOS DE IDEA (`residuo_bloques_2026-08-09.md`,
`verificar_residuo_bloques.py`)**: lo habilita el propio C1 (que (TD) tolere
`B̂_spec ≤ m^{1−ρ}` en vez de `O(1)`) ⟹ el residuo sólo tiene que matar correlaciones de
**escala constante y masa constante**, que es exactamente lo que hace **Frieze–Kannan** a
`γ` constante. **Lema RES**: partición en `K = 2^{O(1/γ²)} = O(1)` partes ⟹ bloque
`|W| ≥ m/K` donde (1) la rama de conteo corre (la componente estructurada es constante
sobre `W×W` = traslación de densidad, absorbida por `q`; W1 vale para todo `q` y el
umbral **mejora** al alejarse de ½), o (2) densidad fuera de `[η,1−η]` ⟹ **A1/A2** da
`F ≥ Ω(|W|)`. Monotonía de `F` bajo inducidos ⟹ pérdida `log₂K = O(1)` **bits**, que el
`−O(1)` del enunciado ya lleva. **Profundidad 1** (FK hace todas las escalas de una vez;
la recursión por autovectores, que tendría profundidad `O(log m)`, queda evitada).
Medido: **B1 6/6** (`B_spec` de 4.9–22.9 baja a ≤ 0.9 en 1–2 restricciones), **B3
control ✓** (`G(m,½)`: cero restricciones), B2 falla 1/6 y la falla ES la rama 2 (aterriza
en un independiente de tamaño 10 = A1; 3 de 6 casos terminan en A1, cierre más fuerte).
Pendiente: constante de FK explícita (fea pero `O(1)`, entra en el `−O(1)`, no en `δ`).
**★★ MOLIENDA CORRIDA EN CINCO FRENTES (2026-08-09 noche) — DOS CIERRES, UN HUECO
NUEVO, UNA INCOMPATIBILIDAD**. Cierres: **B2 BLINDADO** (`GNNW_lema11_blindaje`): el
Lema 11 verificado verbatim contra el **PDF v1** — no hay condición sobre `|X|` ni sobre
el split, sólo `|X||Y| ≥ x₀^{−k}y₀^{−ℓ}μ₀^{−t}` y `ℓ ≥ L₀`, y **la asimetría es su caso
FÁCIL** (la otra rama de su dicotomía); el fix `λ>1 ⟹ λ·G(1/λ)` es obligatorio (test de
simetría 1.00000000 con fix, 0.92–0.96 sin él); `h(1) = 0.2632131 ⟹ 3.7992027` reproduce
su constante exacta. ⚠ `t_boost` real es **0.063–0.087**, no 0.134 (la tabla de `calco`
§3 era pre-fix) — corrección **a favor**. **C2 CERRADA** (`molienda_C2_entrada_blanda`):
no es estimación sino **biyección exacta** (0/2341), el factor `(1−x)^{y−2}` se cancela
⟹ `1 ± 585·m^{−½}log₂m`, cinco órdenes de sobra. **Telescopio + integración**
(`integracion_constantes`): sistema de constantes **satisfacible a q = ½** (δ*=0.0249,
margen 29 %; K=1.5 es la media geométrica de sus paredes 1 y 2.26); ⚠ `γ ≤ 0.0152` tiene
pared y fuerza `log₂n₀ ≥ 3.3·10⁴`.
⚠⚠ **EL HUECO (`molienda_TD_constantes`)**: la pasada de constantes de (TD) **NO cierra**.
`TD_formal` §2 usaba `N_w/#F_j ≈ m^{−w}` (tuplas ordenadas); el correcto es
`C(y−3,w)/C(m−3,w)`, y `Σ_w C(y−3,w) = 2^y = m^c`: **la suma sobre pesos es binomial, no
geométrica** ⟹ `yε ≈ 2.72y²m^{c−½}/x` vale para `c < ½` y **falla en toda la ventana
(RAM)**. Los cuatro términos declarados SÍ cerraron ((a) bordes `O(log m/m)`; (b)
exclusiones = exactamente 0; (c) estratos: el factor del estrato se cancela idéntico,
verificado 0/785; (d) `R_Π ≤ 2y−1`), más **En-K′ anclada** (pieza faltante suplida,
0/300). La pérdida está localizada en **UN** paso — la triangular sobre cores
`|Ĉ_J| ≤ Σ_F|ĉ_J(F)|`, que pierde hasta `√#F_j` y está `m^{Θ(y)}` lejos de lo medido
(`z² ≈ 1`): **artefacto, no obstrucción**. Reparación con dirección y sin escribir:
`ε_j ≤ √((1−x)/x)·CV(n_j)` con `n_j(v) = #{F ∈ 𝔉_j : v compatible}` (exacto, dos líneas)
⟹ reduce (TD) a **Lema S1 + sensibilidad del CLT local del estrato**.
⚠ **INCOMPATIBILIDAD DE DENSIDAD**: (TD) con caracteres **no centrados** exige
`q = ½ ± O(1/log m)` (μ₂ → (1−2q)⁴, constante), pero AKS entrega `q ∈ [η₁,½]` y **RES
traslada densidad a propósito**. Arreglo mecánico (centrar los caracteres) verificado que
restaura `μ₂ = Θ(1/m)`, pero toca En-K, C1-E, W1 y `C_cake` ⟹ **obliga a re-correr la
conjunta**. Salida limpia candidata: WLOG `q ≥ ½` por complemento. Ídem: los dos
`B̂_spec` (S1 usa `‖A−p𝟙ᵀ‖²/m`, C1-E usa `‖A−½J‖²/m`) **no son el mismo parámetro** fuera
de `q = ½`.
**⟹ ESTADO REAL: (RAM) NO está "sin asteriscos"**. La rama de conteo vuelve arriba de la
línea de flotación hasta que (TD) se repare (ε por CV) y la conjunta se re-corra centrada.
Todo lo demás de la molienda cerró. **Entrada blanda re-scopeada**: sólo necesita
`m^{−θy}` con `θ ≥ ¼` (no `m^{−O(log y)}`), hay ruta candidata a `m^{−0.15y}`; su hueco
se llama **(EB-Ψ)**.
**★★ REPARACIÓN CORRIDA (2026-08-09, madrugada) — el centrado CIERRA TODO; (TD) pasa de
fatal a dicotomía.**
**(A) Centrado (`centrado_y_conjunta_2026-08-09.md`, `verificar_centrado.py` C1–C8
0 fallas, `conjunta_centrada.py`)**: la base de Fourier `q`-sesgada
(`σ_v = (A_v−p_v)/√(p_v(1−p_v))`) devuelve `μ₂ = Θ(1/m)` a **toda** densidad (medido
`m·μ₂^c = 1.00–1.05` en `q ∈ [0.2,0.8]`, contra `26→54→103` sin centrar) ⟹
**incompatibilidad 2 RESUELTA**, (TD) con margen `m/polylog`. Y **la 1 se disuelve**: los
dos `B̂_spec` eran el mismo objeto mal normalizado ⟹ **un solo parámetro density-free
`B̂_σ = ‖Σ‖²_op/m ∈ [3.87,4.37]`**, con sandwich probado `κ₀B̂_σ ≤ B̂_spec ≤ B̂_σ/4` (el
`1/κ₀` de S1 era el jacobiano del centrado). Las cuatro piezas propagadas: **En-K** →
`q`-Krawtchouk de 4 valores (exacta, err ≤ 5e−14); **C1-E** vale palabra por palabra con
constante **1** en vez de 4 (`μ₂^c ≤ (B̂_σ−1)/(m−1)`, 0/8); **W1** con
`κ(q) = log₂1/|1−2q|` (y `q=½` es su MEJOR caso); **C_cake** queda density-free.
Bonus: la conversión sesgo→densidad centrada es `p = q + t(1−q)` exacta.
**WLOG `q ≥ ½` PROBADO** (Lema COMP: `β₂^c` es complemento-invariante salvo `O(1/m)`,
0/12 ⟹ el perfil no se mueve al complementar, el boost sí) ⟹ la maquinaria **sólo se
necesita en `q ∈ [0.500, 0.544]`**. **Conjunta re-corrida: `δ* = 0.02489` (γ=0.01) /
`0.03024` (γ=0.005), binding `t = 0.624` — dígito por dígito igual que antes**; con
`ℓ/y = 1`: 0.0353/0.0408. **D2 CUMPLE: `δ*(q)` no decreciente ⟹ `q = ½` queda PROBADO
peor caso, ya no supuesto.** La ventana `δ ∈ (0.02, ~0.03)` sobrevive intacta y el
teorema deja de depender de que la reducción entregue `q = ½`.
**(B) (TD) (`TD_reparacion_2026-08-09.md`, `verificar_TD_reparacion.py`)**: el hueco
**deja de ser exponencial**. Descartes confirmados numéricamente (espectro plano: Parseval
gana sólo `√2`; C-S sobre cores no ve signos). El segundo momento **no se acota: se
calcula** — tres identidades exactas nuevas (0 fallas), incluida `𝒞_w` en forma Krawtchouk
(hace automático `w ≤ s`) y `1−2d/s` = **gemelos generalizados** entre `F∖F'` y `F'∖F`
(el análogo exacto del `e^{qr}` de M1). **Lema TD-F (0/4348)**: el signo **factoriza por
vértice del core**, `ĉ_J(F) = ±2^{−(k+2)}η_F·Π_{u∈F∖J₀}χ_{J'}(u)` con `χ_{J'}` **el mismo
carácter de `B_J`** ⟹ la cancelación pedida es **no-alineación (H_w)**, no un objeto
nuevo. Cota reparada: `ε ≤ 1.36(2y−1)(1−κ/2)^{y−3}m^{c−½}/x` (el `(2−κ)^k` reemplaza al
`2^{y−3}`) ⟹ **cierra sii `κ > 2 − 2^{1/(2c)}`** (`κ ≥ 0.078` en `c=0.52`). Medido
`κ_emp = 0.26–0.44` en hosts duros y minimizadores (**margen 3–5×**); el contraejemplo
separa (0.12) y aun así pasa. **Y la negación activa la otra rama**: exige un XOR de
`≤ y+1` filas constante en el 95 % de los vértices (`t ≈ 0.90`), que el boost absorbe
**6.7×** sobre `t_boost`. Pendientes localizados: (a) transferencia "familia libre →
cores compatibles" (registrado un intento muerto: el switching de tipo no sirve); (b)
(TD-NA) es **falsa punto a punto** ⟹ forma agregada + layer-cake (plantilla de
`Hcola_layercake` §3bis). ⚠ Criterios C-TD6a/7a/10 fallan por mala calibración: a
`m ≤ 32` ni (TD) misma vale numéricamente (`n̄ = 0.1–3`) — séptima vez que la barra mal
puesta da falso negativo.
**Lo que queda (lista final, en orden)**: (0) cerrar (TD): forma agregada de (TD-NA) +
layer-cake, y la transferencia familia-libre→cores; (i) bookkeeping
(constantes de (TD), GNNW `ℛ*`/`L₀`/PDF, uniformidad `|𝒲(a,b)|`, sub-hosts,
telescopio, banda rala); (iv) integración final de constantes; (v) manuscrito;
(vi) máquina libre: N10 → N3 → P24. Lunes ~21:00 AR: número de arXiv → foro #82,
README §15.1, respuesta a McKay (aprobado).

**En vuelo**: regeneración de la grilla 107/108 + **repesca automática** detrás (proceso
desacoplado PID 73380, log en `resultados_funsearch/repesca.log`) → al terminar, publicar
el gist (`paper/gist_106/`, README listo) y mandar link a McKay. **Lunes ~21:00 AR**: número
de arXiv → foro #82, README §15.1, respuesta a McKay (borrador aprobado en sesión).

## Reglas de trabajo

**Matemática**
- **Rigor antes que envión.** Toda idea se testea con código antes de creerla.
- Etiquetar todo: **Probado / Reducción / Abierto / Condicional**. No mezclar.
- **Dirección del solver**: un ILP con timeout entrega una cota, nunca optimalidad. Para
  **maximizar** `F` un testigo alcanza; para **minimizar** `F` hace falta infactibilidad
  certificada, y un timeout debe **descartar** el candidato.
- Verificar a mano la propiedad del conjunto que devuelve el solver, siempre.
- **Fijar el criterio de corte ANTES de medir.** Es lo que salvó la lectura de `m=64` (tres
  veces: 16 → 20 → 24, siempre era saturación de búsqueda, no decaimiento).
- **Nunca inferir `f(n)` exacto desde un `F(G)`**: un `F(G)` chico es sólo testigo de cota
  superior. Y siempre tomar el **mínimo sobre `d`**, no una muestra favorable.
- Si algo se va a mandar bajo mi nombre (mail, post, paper), resumen antes.

**Cómo trabajamos**
- **Una decisión a la vez.** Si pido "atacá A, B y C en paralelo", parar y proponer una bien.
- **Nunca usar la palabra "honesto"/"honestidad"** ni variantes. **Preferí ser intrépido**:
  ideas audaces, atacar de frente, arriesgar. La precisión se muestra testeando.
- No mencionar errores ya arreglados como advertencias; arreglar y seguir.
- **Nunca correr un solver o experimento largo en una llamada interactiva.** Siempre en
  segundo plano, con logs, guardado incremental y PID verificado vivo.
- **No commitear en cada cambio.** Commit cuando yo lo pida o al cerrar algo — y
  **después de cada commit, push** (pedido 2026-08-09).
- Al publicar: declaración explícita de uso de IA en agradecimientos (estilo Alexeev–Mixon).
- **Commitear los JSON que respaldan un paper.** El dataset de los 106 certificados se perdió
  por no estar en git ni en el blob, con el paper ya escrito y enviado.

## Infraestructura — trampas ya pagadas

- El proceso de Python acá se llama **`python3.13`**, no `python`.
- El `python3.13` del PATH de Git Bash **no tiene numpy**: usar la ruta completa
  `C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe`.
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
- ⚠ **Al validar contra resultados guardados**: `refute_half` se detiene en la primera
  instancia que refuta, así que su índice no es el 0. Comparar **índice por índice**.
- **Nunca editar un script bash mientras bash lo ejecuta** (lee por offset). Matar y relanzar.
- **VM Azure `erdos2`** (80 cores) vive en **`ERDOS_WUS2`**, no en `ERDOS_GROUP`. `erdos`
  (16 cores) sí en `ERDOS_GROUP`. Chequear con
  `az vm list -d --query "[].{n:name,g:resourceGroup,estado:powerState}" -o table`.
  Clave en `secretos/erdos_key.pem`, usuario `azureuser`, setup en `~/erdos` (venv, ortools,
  gurobipy). Resultados al blob `erdosres5121/resultados` (credenciales en `secretos/`).
  La IP sale de `az vm list -d` (la de `erdos2` fue `<IP-RETIRADA>`).
- **Bajar los resultados de la VM antes de apagarla**, uno por uno con `scp` (el `scp` con
  varias rutas remotas entre comillas falla).

## Estructura

```
README.md                ← documentación completa (ES); §15 = plan histórico
CLAUDE.md                ← este archivo (operativo, corto)
MAPA.md                  ← mapa de decisión vigente
documentos/              ← sintesis_RAM (entrada), plan, notas técnicas
historia/                ← estados y secciones archivadas, NO se cargan en contexto
codigo/                  ← solver, pipeline, experimentos
codigo/resultados_funsearch/  ← datos (JSON + logs)
paper/arxiv/             ← paquete de envío + checklist
```
