# CLAUDE.md — Erdős #82 (operativo)

> Se lee en **cada** request: **mantenerlo corto**. Nada de narrativa de jornada acá — eso
> va a `historia/`. El detalle vive en documentos que se leen **sólo cuando hacen falta**:
>
> - **`documentos/estado_2026-08-09.md` ← EL ESTADO. Leer PRIMERO, siempre.**
>   ⚠ Regla adoptada: **ninguna nota declara el estado global**, sólo el suyo, y apunta acá.
>   (El 2026-08-09 se declararon tres estados incompatibles el mismo día.)
> - **`MAPA.md`** — mapa de decisión, SÓLO VIGENTE (se reescribe, no se apila; el MAPA
  histórico completo quedó verbatim en `historia/mapa_archivo_2026-08-15.md`).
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

## ►►► LÍNEA (RAM) CERRADA — leer `PARA_EL_QUE_SIGA.md` PRIMERO

**Decisión del 2026-08-16: el manuscrito se cierra acá y la línea NO se persigue más.**
Queda como **base para otro camino a #82**, no como trabajo en curso.

⚠ **La razón, y es estructural**: `hom = max(ω,α)` no pasa de `2·log₂n` (Erdős 1947), así
que **ninguna ruta de Ramsey puede resolver #82** — `f(n)/log n` queda acotado por
construcción. Esta línea llegó a `0,5224`; aunque alguien llegara a `2`, el problema
seguiría abierto. **Subir la constante no es un camino hacia la conjetura.**

⟹ **si se vuelve a #82, empezar por `PARA_EL_QUE_SIGA.md`**: los entierros con
certificado (dieciséis herramientas, cuatro obstrucciones con adversario, Prömel–Rödl, la
vara geométrica), los mecanismos reutilizables, y **la única puerta que no está capeada**
—`k`-swaps / A1–A2 a escala `ω(log m)`, con `τ` potencialmente polinomial y **los criterios
C3/C4 ya fijados**.
  ⚠⚠ **Pero C3 NO está sin correr**: se corrió el 11/08 y **FALLÓ** (`kswaps_B2` §2: `A1` no
  está disponible, `A2` sola da `τ = Ω(2/(1−t)) = O(1)`, `≈18` sin crecer con `m`). `C4` corrió
  el 16/08 y **pasó**. Son ramas DISTINTAS. `R1_C3_ya_estaba_decidido_2026-08-17.md`.

**No reabrir** la optimización de la constante: el techo `δ* = 0,0356` es **externo**
(envolvente de Ramsey off-diagonal, mínimo plano, cinco confirmaciones).

## ⚠⚠ 21/08 — RICHNESS DE KSSS REORDENA R1: `(ND-w)` de TAMAÑO está resuelto

`KSSS_s41_richness_2026-08-21.md` (Def. 4.3 + Lema 4.4 de arXiv:2208.02874, leídas con su
prueba). **Dos cosas salen del mapa de abiertos**: (i) el **Lema 2 (Turán)** queda
DOMINADO en los dos parámetros —richness con `W = V` da `min(deg, m−1−deg) > ρm` salvo
`m^{1/5}` vértices: umbral LINEAL contra `Ω(m/log m)` y excepciones subpolinomiales contra
`Θ(m)`— y se cita en su lugar; (ii) **`(ND-w)` para `w` constante con clases `Ω_C(m)` SALE
por richness iterado** ⟹ el rótulo «el hueco `w ≥ 3` es EL frente» queda **RETIRADO**, y
con él los Lemas 4 y 5 (innecesarios: richness los da sin `(H1)`).
★ Bonus citable: el `α` de richness es libre ⟹ «todos salvo `m^ε` vértices tienen grado en
banda» es un lema externo con excepciones subpolinomiales.
⚠ **Pero el frente NO era ése, y richness no lo alcanza** (aritmética exacta en la nota):
la restricción `ρ^{w−2} ≥ m/n` compra `w` contra tamaño de clase — `w = Θ(log n)` sólo con
clases `m^{1−c}`, y `w = ω(log m)` con clases `Ω(m)` **no sale** (`ρ^w m` se hunde). Y lo
que R1 necesita no es TAMAÑO de clases sino **BALANCE** (anti-concentración conjunta: los
arcos de orden `w`, `(M4-j3)`, `(LOW-W)`) — sobre lo que richness no dice nada.
⟹ **un abierto menos, el frente mejor localizado, y nada de esto toca el paper A.**
⚠ Todo consumidor debe aceptar pasar a un inducido de tamaño `ρn` y constantes que
degradan con `C` (la observación (c) del gate B sigue en pie).

## ►►► LÍNEA NUEVA VIVA: **R1** — leer `documentos/R1_INDICE_2026-08-17.md` (índice único)

**Abierta el 2026-08-16.** Reencuadre: `F ≥ max(ω,α)` ⟹ si `hom = ω(log n)` ya está,
luego **WLOG `hom ≤ C log n`: el grafo es C-Ramsey, y esa hipótesis es GRATIS**. Es la
misma dicotomía de (RAM) leída al revés — (RAM) usó Ramsey como **piso** (y por eso quedó
capeada); R1 lo usa como **hipótesis** (y no capea nada).

- **Techo medido**: `y* ~ m^{0,51–0,67}` sobre 15 perfiles (control: el plano reproduce el
  `m^{2/3}` de KSW). El mínimo cae en `√m`. ⟹ **si cierra, da `n^{Ω(1)}`, no una constante.**
- **Lemas probados**: `R1_lemas_2026-08-16.md` (11 lemas + 6 refutaciones propias).
  El central: **`N(u) ⊆ N(v) ⟹ u ≁ v`**, luego toda cadena de anidación es un
  independiente ⟹ *la degeneración que rompe el conteo y el `hom` grande que la hipótesis
  excluye son el mismo objeto.*
- **★ Lemas 9 y 10 (17/08)**: degeneración mod 2 a nivel `y` ⟹ `A_{uv} = x_u ⊕ x_v ⊕ k`
  ⟹ **`hom ≥ ⌈m/2⌉`**. Verificado exhaustivo. **Degenerar cuesta medio grafo**, y con eso
  (P-3) cierra en la diagonal. Índice de la línea: `documentos/R1_INDICE_2026-08-17.md`.
- **★★ (P-3) CUANTITATIVO reducido (17/08) — `R1_teorema_estabilidad_2026-08-17.md`.**
  El nudo dejó de ser análisis: hay **fórmula cerrada exacta**. Con `t = y−1`,
  `E_T[g̃²]·m = (1/m)Σ_{u,u'} K̂_t(d(u,u'))` — **Krawtchouk normalizado**, verificado a
  `10⁻¹²` por enumeración completa (la diagonal aporta el `1` que `gnp` mide exacto). Más
  `β ≤ √(E[g²])` y la identidad de códigos `g(T) = 1 − 2·w_{fuera de T}(Σ_{i∈T} r_{v_i})/(m−t)`
  (exacta a `10⁻¹⁶`). ⟹ **queda UN enunciado abierto y aislado**: *(CASI-GEMELOS)*, cuántos
  pares con `d(u,u') ≤ m/log m` tiene un `C`-Ramsey (hace falta `O(m·polylog)`).
  **El caso de gemelos EXACTOS sale gratis** (una clase de gemelos es homogénea ⟹ `hom` la
  acota ⟹ `β = O(√(log m/m))`). ⚠ Etiqueta global: **Reducción**, no Teorema.
  ⚠ **El teorema NO pide "no hay casi-gemelos"** —eso es falso: explotar un `C`-Ramsey da
  `m/2` pares de gemelos y sigue siendo `C`-Ramsey— pide **conteo** `O(m·polylog)`.
  ⚠ **La cota multiplicativa `|K̂_t| ≤ |ρ|^t` es FALSA** punto a punto (falla en `k≈m/2`,
  razón hasta `10⁶`); la correcta es la absoluta sobre la banda, `M_t(ε,m)`. **No reabrir.**
- **★ LEY DE INTERCAMBIO `Q(hom)` medida (17/08, VM)** — `Q = E_T[g̃²]·m`, genérico `1`:
  con `hom` **certificado por CP-SAT**, `Q ≈ 4,2–4,6` en `hom ≈ 25–30` **igual a `m=128` y
  `m=256`** (mismo múltiplo del umbral ⟹ mismo `Q` absoluto ⟹ `Q/m` se parte al medio).
  Llegar a `Q = 0,1m` cuesta `hom ≈ 0,3·m`: **lineal contra el `O(log m)` de la clase**,
  margen `m/log m`. ⟹ (CASI-GEMELOS) **sobrevive el ataque adversarial**.
  ⚠ **Verificado, NO Probado**: ningún punto certificado cayó *dentro* de C-Ramsey (el
  adversario nunca bajó el `hom` real a `2,5 log₂m`), y el recocido no es exhaustivo.
  ⚠⚠ **El greedy de `hom` es INSERVIBLE acá — mordió TRES veces el 17/08** (subestima
  40–60 %: decía 16/18/32/64 donde CP-SAT prueba 25/27/43/74). Todo grafo que salga de un
  recocido va a `certificar_hom.py` antes de que se lea su número. **No usar greedy como
  detector de restricción.**
- **★ (P-2) POR COLISIONES: REFUTADA (17/08)** — `R1_p2_colisiones_refutada_2026-08-17.md`.
  La reducción `∫|Φ|² = #colisiones` es exacta, pero la desigualdad que la consume pierde
  **`≈ y^{(y−2)/4}`** (medido `1,2 · 5,0 · 22 · 350` en `y = 4,6,8,10`), es
  **independiente de `m`** y de **la razón `√(p_col)/p_eq`, que no contiene `m` ni al host**
  ⟹ ningún `m` la salva. **Y `gnp` —que maximiza los perfiles distintos— ya la incumple**,
  así que la literatura de «C-Ramsey tiene muchos grados distintos» **no la puede arreglar**:
  la verdad no pasa el criterio. Tampoco la salva localizar ni subir a `L^{2k}` (el pico
  cuesta `p_eq^{1/2k}`). **No reabrir la versión con `L^p` global**; lo que queda en pie es
  Weyl sobre `Φ` (arcos menores, con el pico excisado).
- **★ TECHO DERIVADO `y ≲ 1,3·√m`** (misma nota §4): el blanco `(P-2′)` = `m^{y/2}·polylog`
  **es el piso de fluctuación** `√(C(m,y))`, y sólo está por debajo del término principal si
  `m ≳ (π/2e)y²`. Verificado con conteos exactos (cruce en `y ≈ 7` a `m = 20..30`). ⟹ **el
  extremo `√m` del techo medido `y* ~ m^{0,51–0,67}` queda derivado, no empírico.**
- **★★ EL DETECTOR DE DUALES ERA CIEGO, y ya está arreglado (17/08)** —
  `R1_p2_instrumento_2026-08-17.md`. El recocido en `θ` de `R1_p2_offdiag` **no encuentra
  duales exactos**: a `m=128, y=21` la verdad vale `|Φ(¼𝟙)|/Φ(0) = 1,0000` (aritmética de dos
  líneas: con `y` impar `e(S) = C(y,2) − a(y−a)` es constante mod 2) y el recocido informa
  **`0,0105` = «en el piso, sin degeneración»**. La ceguera crece con `y` (el dual es un
  **punto** en dimensión `y`). ⟹ **`R1_INDICE §10(C)` («la búsqueda adversarial no encuentra
  degeneración a escala») queda RETIRADA, y (D) baja con ella**; sobreviven (A) y (B) en su
  parte positiva. **Cuarta vez que un detector de cota inferior se usa como detector de
  ausencia** — greedy de `hom` (×3) y ahora éste.
  ✅ **Arreglo, y sale de (P-3)**: los duales exactos sólo pueden tener `θ_i ∈ {0,½}` o
  `θ_i ∈ {¼,¾}`, y como `Φ` es **simétrica en las coordenadas de `θ`** sólo importa CUÁNTAS
  toman el valor alto ⟹ la lista completa tiene **`O(y)` puntos, no `4^y`**
  (`R1_p2_estructurado.jl`). Poder demostrado: `1,0000 = 200×` piso en `2cliques`/`bipartito`
  a **todo** `y` y las dos paridades (a `y` par el dual es `0^{y−2}|½²`, que es el caso
  `|W|=2` de (P-3)). Con él, **en la banda** (`m ≤ 4096`, `y` hasta `1,3√m`) los hosts en
  clase se quedan en el ruido (`2–3×`) y `umbral` asoma a `6,6×`.
- **★★ EL BLANCO `(P-2′)` ESTÁ MAL ENUNCIADO** (misma nota §4). «`|Φ| ≤ m^{y/2}polylog` fuera
  de los DOS duales» **es falso, y falla en `gnp`**: con `θ = (t,0,…,0)` la propia fórmula del
  repo da `|Φ|/Φ(0) = |cos πt|^{y−1}`, o sea `2^{−(y−1)/2}` en `t=¼` — a `m=64,y=8` eso es
  `0,088` medido contra un blanco de `1,5·10⁻⁵`: **cuatro órdenes**. No hay dos puntos duales,
  hay una **jerarquía de arcos** (arcos mayores/menores). **El arreglo es el RADIO de
  excisión, no el nivel** (`R1_p2_arcos_2026-08-17.md`).
- **★★ LOS ARCOS SON COLAS GAUSSIANAS ⟹ NO son la obstrucción** (`R1_p2_arcos`). Con
  `log W ≈ −(π²/2)[(y−2)|θ|²+(Σθ)²]` el pico es gaussiano de desvío `σ = 1/(π√(y−2))`, y
  excisando `k` desvíos el arco `w` aporta `Q(w)/Q(0) ≈ λ^w/w!` con **`λ = y·P(|N|>k)`**
  (cola de **Poisson** en `w`). ⟹ con `k = 2√(log y)` —o sea `ρ = 2√(log y)/(π√y)`, un factor
  `√log y` sobre el ancho del pico— **el total de los arcos queda en `O(1/y)` del principal, y
  eso es gratis.** Verificado con muestreo por importancia: `2Q(0)/p_eq = 0,70–0,73` estable en
  `y` (control), `Q(1)/Q(0)` medido **siempre por debajo** de `y·P(|N|>k)` (es cota superior:
  `|cos|` decae más rápido que la gaussiana), y Poisson dentro de `O(1)`.
  ⟹ **lo que queda como obstrucción de `(P-2)` es la FLUCTUACIÓN** `|Φ_G| − |E Φ|`, o sea
  cancelación de raíz cuadrada para el host concreto — donde viven el piso `√(Φ(0))` y el techo
  `y ≲ 1,3√m`, y donde tiene que entrar `λ`/Weyl.
  ⚠ Corrige el cierre de `R1_p2_instrumento` §4 («hay que calcular los arcos con cancelación»):
  es al revés para la parte **coherente**. Lo ajustado de `∫|Φ| = O(1)·N_y` es la fluctuación.
  ⚠ Y sigue siendo el modelo de un host **balanceado**: cuánto vale cada arco depende del host
  (`umbral` da `0,13` contra `2^{−(y−1)/2}` de `gnp`), y **eso** es el contenido de los lemas de
  clases de patrón.
- **★★★ Y LA JERARQUÍA DE ARCOS ES LA JERARQUÍA DE CLASES DE PATRÓN** (misma nota §4). El
  máximo de `S_struct` sobre hosts no degenerados cae **siempre** en un patrón con UNA sola
  coordenada distinta (6/6 tamaños), y por álgebra exacta ahí la fase colapsa a `¼·deg_S(v)`
  ⟹ `|Φ|/Φ(0) = |E_S[i^{deg_S(v)}]|`: **el arco de orden `w` mide la anti-concentración
  conjunta de `w` grados = la clase de patrón de orden `w`.** `w=1` es el Lema 2 (Turán),
  `w=2` el Lema 3 (anidación ⟹ independiente), y **el hueco `w ≥ 3` de los lemas ES el hueco
  de los arcos de orden ≥ 3**. ⟹ **`(P-2)` y `(P-3)` cuantitativo son la misma pieza, y la
  variable que las ordena es `w`.** Y explica que `umbral` (anidación pura) sea el único host
  no degenerado que asoma (`0,05–0,13` contra `2^{−(y−1)/2}` de `gnp`).
- **★★★ (P-2) NO SE PUEDE ACOTAR: ES UN LLT (17/08)** — `R1_p2_es_LLT_2026-08-17.md`. El
  blanco es `p_eq ≈ y^{−y/2}`, **superpolinomialmente chico en `m` en toda la banda**, y las
  **cuatro** rutas por valor absoluto pierden un factor exponencial en `y`:
  `colisiones+CS` → `y^{(y−2)/4}` · `L^{2k}` → `p_eq^{1/2k}` · **Weyl** → da `m^{−1/2}` y es
  **PLANO en `y`** (medido `0,31–0,40`, `cota/blanco` crece `5 → 25 → 100`; e **iterar
  empeora**: el ahorro se degrada doblemente exponencial ⟹ haría falta `ℓ < 0` pasos) ·
  **peel por clases** → `c^y` con `c ≈ 0,6` medido. ⟹ **el error no se acota, se CALCULA**, y
  eso es un **teorema local**: `P(d(S)=c) = (1+o(1))g(c)` uniforme en la ventana central, que
  controla el error **relativo** y nunca compara una cota absoluta contra `y^{−y/2}`.
  ⚠⚠ **No es progreso: es identificar la herramienta.** `(P-2-LLT)` es el mismo enunciado y
  sigue **Abierto**. Lo que se gana son cuatro rutas cerradas con certificado.
- **★★★ EL (LLT) NO TRANSPORTA, Y R1 SÓLO NECESITA UNA COTA INFERIOR (17/08)** —
  `R1_LLT_no_transporta_2026-08-17.md`. Chequeado contra los enunciados: MW90/Liebenau–Wormald
  (`arXiv:1702.08373`), la propia `Hyp 4.1` del paper y Sah–Sawhney (`arXiv:2006.11369`) **todos
  tienen la aleatoriedad en las ARISTAS**; en R1 el grafo está **FIJO y adversarial** y lo
  aleatorio es el **`y`-conjunto**, o sea que `d(S)` es un funcional **CUADRÁTICO** de `1_S` con
  suma fija. **No hay independencia ni linealidad ⟹ no hay nada que perturbar**, y la ruta del
  `Remark 4.2` (perturbar el homogéneo de MW90) no sirve para R1. Único puente parcial: la
  *transference fixed-size ↔ independent* de Sah–Sawhney, pero es **escalar** y sobre `G(n,p)`.
  ★★ **Y lo que vale más**: R1 quiere `N_y ≥ c·pred`, **un solo lado**, mientras que las cuatro
  rutas muertas acotan el error de un desarrollo **asintótico** (dos lados). ⟹ **la pared es una
  propiedad de la arquitectura de FOURIER, no del problema**, y `(P-1)+(P-2)+(P-3)` prueba MÁS
  de lo que R1 necesita. ⚠ Con precisión: una cota inferior *por Fourier* choca igual (habría
  que acotar los arcos menores); la esquiva una cota inferior **sin Fourier**.
  ⟹ la ruta es **concentración + movimientos locales** (muchos conjuntos con spread
  `≤ c√(y log y)` sale de concentración sola; arreglarlos es intercambio), o sea **la línea
  `k`-swaps / A1–A2**, que ya opera a escala `ω(log m)`.
  ⚠⚠ **CORREGIDO el mismo día** (`R1_C3_ya_estaba_decidido_2026-08-17.md`): **`C3` NO estaba sin correr — se corrió el
  11/08 y FALLÓ** (`kswaps_B2` §2: `A1` no está disponible, `A2` sola da `τ = Ω(2/(1−t)) = O(1)`,
  `≈18` y sin crecer con `m` ⟹ el hueco de `log m`). Pero **`C3` (rama estructural de la
  dicotomía) y `C4` (disponibilidad de descenso local) son mecanismos DISTINTOS**, y la ruta de
  la cota inferior usa **`C4`, que PASÓ** (16/08: enumeración completa, control `k=1` en
  `0,0–2,0 %`, fracción con bajada `0 % → 77 % → 100 %` en `k = 1,2,3`). ⟹ lo accionable es
  **llevar `C4` a la banda**, y ahí la propia aritmética de `C4` (`c_k = k/log₂(1/p_k)`) pone el
  precio: `c = 2,5 → k = 6`, `c = 3 → k = 7`, `c = 4 → k = 11` ⟹ **`k` tiene que CRECER, pero sólo `O(log log m)`**
  (⚠ el `k ~ √m/log m` que decía antes era el `k` del TECHO, y R1 no necesita el techo:
  `y = c·log₂m` con `c → ∞` tan lento como se quiera ya es #82). La enumeración completa —lo
  que hace legible a `C4`— topa en `k = 4`, pero **la disponibilidad tiene forma cerrada y se
  calcula a cualquier `k`** (`R1_disponibilidad_kswaps_2026-08-17.md`).
- **★★ C4 LLEVADO A LA BANDA (17/08, VM)** — `C4_en_la_banda_2026-08-17.md`. Los puntos son **tres y no es elección**:
  `y > hom`, `y ≤ 1,3√m` y `c = y/log₂m ≤ c_4 = 2,138` dejan **un solo `y` por `m`** (`y=17` a
  `m=256`, `19` a `512`, `21` a `1024`), y la ventana sólo existe para `m ≳ 120` — el punto viejo
  (`m=80, y=12`) **no podía estar adentro ni en principio**.
  **★ `k=3` da 100 % (8/8) a `m=256, y=17`, con mediana 7 pasos** contra los 6 de `m=40` ⟹ **el
  descenso local SOBREVIVE a la banda, y el número de pasos NO crece**. La caída de `k=2`
  (77 % a `m=40` → 75 % a `256` → 33 % a `512`, con el fallo pasando de «cap» a «atascado»)
  **no es el mecanismo muriéndose: es el umbral corriéndose** ⟹ **lo que crece con `m` es el `k`
  necesario**, que es lo mismo que la aritmética `c_k` predice por otra vía (`c=3 → k=7`).
  ⚠ `frac_bajada` está **saturada** (100 % a `k≥2` en todo) y no informa — declarado antes de
  medir. ⚠⚠ **Y la enumeración completa topa en `k=4`** (el `D2` del meet-in-the-middle se
  reconstruye por cada `T_out` ⟹ costo `C(y,k)·C(m−y,2)`: `0,45 s` por paso a `m=80,k=3` contra
  `605 s` a `m=1024`), así que el `k` creciente **no tiene instrumento**. Cruzar a `k≥5` por
  muestreo es la falla registrada de K3'. **No cruzar.**
- **★★★ LA FAMILIA ÚNICA DE R1, ESCRITA (17/08)** — `R1_familia_unica_2026-08-17.md`. El coeficiente de Fourier del perfil
  de clases en la dirección `W` es `Σ_v (−1)^{⊕_{i∈W}A_{iv}} = m − 2·wt(⊕_{i∈W} r_i)` ⟹ **todo lo
  abierto de R1 es la distribución de pesos del código `F₂` de las filas de `A`**:
  `#{W : |W|=j, wt(⊕ r_i) ≤ m/y} = O(m·polylog)` con `j=1` = **Lema 2 (Turán), PROBADO**,
  `j=2` = **(CASI-GEMELOS)**, `j≥3` = **el hueco `w≥3`**.
  **★ Lema (paridad inducida), Probado y elemental**: `⊕_{i∈W} r_i = 0` ⟹ **`G[W]` es PAR**
  (evaluar en `u ∈ W` y usar `A_{uu}=0`). Su caso `j=2` **ES el Lema 3 del repo** (gemelos no
  adyacentes) y su `j=3` da **triángulo o terna vacía**. ⟹ la jerarquía es **un lema con `j` como
  parámetro**, no tres argumentos.
  ⚠ **Y explica el hueco en vez de nombrarlo**: a `j=2` los gemelos son una **relación de
  equivalencia** ⟹ clase ⟹ independiente ⟹ `hom` la acota (gratis); a `j=3` «`r_c = r_a⊕r_b`»
  **no** es equivalencia y «triángulo o terna vacía» **no** es homogeneidad ⟹ `hom` no acota
  nada. **El hueco `w≥3` es CUALITATIVO.**
  Medido: `gnp`/`aks` dan **0 en todo `j`** (pesos mín. `35–49` contra `m/2=64`); el host
  explotado da **exactamente `m/2`** en `j=2` (los pares plantados) y `0` en `j=3` ✓ dientes.
  ⚠ **Ruta vacía, no reabrir**: `rango F₂ = d ⟹ hom ≥ m/2^d` es correcto pero **inútil** — los
  hosts tienen rango casi pleno (`126/128`, `254/256`, siempre par: la matriz es alternante), y
  `umbral` tiene rango `126` con `α = m/2`.
- **★★★ (LOW-W) ES FALSA A `j ≥ 4` (17/08)** — `R1_j4_refuta_2026-08-17.md`. Sobre los mismos grafos con `hom`
  **certificado en OPTIMO** (`j3_m128_d9`: `hom=13≤17,5`; `j3_m256_d11`: `hom=20≤20`), el conteo a
  `j=4` da **`42089` y `171747`** (exponente `2,03`, o sea `Θ(m²)`), contra un presupuesto
  `m·log²m = 6272`: **`6,7×` por encima y creciendo como `m`**.
  **★ Y hay ley cerrada**: el `d` mínimo que queda en clase es `d_in ≈ 2log₂m − 5` (medido
  `9, 11, 13`), así que `2^{d_in} ≈ m²/32` y el extremo a nivel `j` vale
  **`≈ 64·m^{j−2}/j!`** — predice `10,7m` a `j=3` (medido `10,6–10,9`) y `2,67m²` a `j=4`
  (medido a `2–4 %`). **Cada nivel es un factor `m` peor que el anterior.**
  ⚠⚠ **Esto refuta lo que yo mismo escribí horas antes**: «la familia es uniforme en `j`» y
  «cerrar `j=2` no deja un `j≥3` peor atrás» son **falsas**; y la «planitud» de `j=3`
  (`conteo/m = 10,7`) no era coincidencia (`= 64/6`) **ni** evidencia de uniformidad: era el caso
  `j−2 = 1` de una ley que crece.
  **Sobrevive**: `j=1` (probado, Turán), `j=2` (extremo `Θ(m)`: la explosión) y `j=3` (extremo
  `Θ(m)`, cuatro tamaños, dos ataques adversariales certificados fuera). **La falla empieza en
  `j=4`.** ⟹ **la identidad no se toca, pero la FORMA del enunciado sí**: hay que **pesar los
  niveles** (`Σ_j peso(j)·conteo(j)` chico, con `conteo(j)` ya medido). ⚠ Y no hay cancelación
  gratis: el peso `λ^w/w!` de los arcos coherentes por `64m^{w−2}/w!` sigue creciendo.
  ✅ **PESOS DERIVADOS Y MEDIDOS el mismo día** — `R1_pesos_por_nivel_2026-08-17.md`. En `θ = ½·1_W` la fase es
  `½Σ_{i∈W}deg_S(v_i) ≡ e(W,S∖W)`, y promediando sobre `S` queda
  **`|Φ(½1_W)|/Φ(0) = |E_{|T|=w}[K̂_y(wt(⊕_{i∈T}r_i))]|`** ⟹ **el peso es `1/C(m,w)`: un
  PROMEDIO, no una suma**, y **cancela el `m^{w−2}` EXACTO**:
  `count(w)/C(m,w) = 64/m²`, **plano en `w`**. Medido a `2 %` en los grafos certificados
  (`m=128`: `3,981e−03` y `3,945e−03` a `w=3,4` contra `64/m² = 3,906e−03`; `m=256`: `1,011e−03`
  y `9,826e−04` contra `9,766e−04`), y `÷4` al doblar `m`. Control sano: `1,1e−10`.
  ⟹ ⚠⚠ **el CONTEO era el objeto equivocado.** La refutación de `j≥4` vale para el enunciado en
  forma de conteo (que sigue siendo falso), **no** para lo que la cadena usa — donde la jerarquía
  **sí es uniforme**. Y los dos extremos conocidos caen dentro del presupuesto: la explosión da
  `m·E = 1` a `j=2`, y la construcción lineal `m·E = 64/m → 0` a `j≥3`.
  ⚠ **La lección, y es la tercera corrección del día en este hilo**: medí un conteo y lo comparé
  contra un presupuesto expresado en el conteo, cuando el presupuesto verdadero estaba en otra
  normalización. **El error no fue la medición sino el OBJETO.**
- **★★★ (CASI-GEMELOS) SE SIGUE DE `B_spec`, EN DOS LÍNEAS (17/08)** — `R1_casigemelos_de_Bspec_2026-08-17.md`. Con `M = J−2A`
  la matriz `±1`, `G = MMᵀ/m` su Gram (`G_{uu'} = ρ = 1−2d/m`) y `θ = 1−2/log₂m`:
  ```
  (1) #{|ρ| ≥ θ} ≤ (tr(G²) − m)/θ²                    Markov sobre ρ²
  (2) tr(G²) = (Σσ_i⁴)/m² ≤ σ_max²·‖M‖_F²/m² = σ_max²   (‖M‖_F² = m² por ser ±1)
  ⟹ #{casi-gemelos} ≤ σ_max(M)²/θ²  ⟹  basta σ_max = O(√(m·polylog)) = B_spec
  ```
  **Verificado en cinco hosts** (`m=192`): (2) vale en los cinco, y para `gnp` la cota da
  **`7,1·m`, POR DEBAJO de `m·log₂m = 1456`** ⟹ no sólo correcta, **fina**. `explotado` da
  `#casigem = m` exacto; `umbral` (fuera de la clase) `48m`, y la cota los admite.
  ⚠ **Lo que la cadena pide es densidad `≈½` espectral, o sea `B_spec` sobre la RE-CENTRADA**:
  con densidad `p`, `σ_max² ≈ m²(1−2p)²` y la cota se vacía (medido: `densa` con `p=¾` da `9101`
  contra `m²(1−2p)² = 9216`, `1 %`). ⟹ es exactamente lo que `(F-recentrado)` y `(H2)` ya
  entregan. ⚠⚠ **Y `aks` SÍ lo rompe**, `Θ(m²)`.
  ⚠⚠⚠ **CORREGIDO DOS VECES — `R1_bspec_no_es_gratis_2026-08-17.md`.** (a) la constante **NO es
  `1/72`, es `1/48`**: el ajuste viejo usó **dos** tamaños (`m=128,256`), donde el ruido `Θ(m)`
  todavía domina; con cinco (`256..4096`) el `Θ(m²)` se separa y da `λ²/m² → 0,020833 = 1/48`,
  medido `0,02122`. *Un ajuste de dos parámetros con dos puntos no mide nada.* (b) **y «el lema
  va sobre el objeto centrado y ahí cierra» es INSUFICIENTE**: ese centrado es **por filas**
  (`ρ̃ = ρ − c_uc_v`) y por filas `aks` **no** se arregla — `E[M] = f(i)+f(j)` es de **rango 2**,
  las filas quitan `f𝟙ᵗ` y queda `𝟙(f−f̄)ᵗ`, rango 1, con `σ ≥ m·sd(f) = m/√48`. Medido:
  `Σρ̃²/m` (filas) da `1,07·1,18·1,40·2,72` contra la fórmula derivada `1 + m/2304` =
  `1,11·1,22·1,44·2,78` (**~3 %**, cinco tamaños). El `1,13` «plano» de la nota estaba a
  `m ≤ 384`, donde lo estructural vale `0,17` contra ruido `1,0`: **trampa del `m` chico, quinta
  vez.** ✅ **El arreglo es DOBLE CENTRADO** (`X = M − c𝟙ᵗ − 𝟙cᵗ + g𝟙𝟙ᵗ`): `aks` pasa a
  `λ²/m = 3,90` **plano**, el mismo valor que `gnp` (`4,03`), y los cuatro hosts EN CLASE dan
  `δ ∈ [−0,003, +0,006]`. ⟹ **hay que re-derivar la cadena con doble centrado**, y el «empalme con
  `(F-recentrado)` F.4» deja de ser prolijidad: **es esta corrección**.
  ⚠⚠ **Y `B_spec` NO ES GRATIS EN R1**: `(H2)` se cerró en (RAM) porque **el corte construye el
  host**; R1 **recibe** el host de un adversario, así que no hay corte que la entregue. ⟹ `(P-3)`
  cuantitativo queda condicional a **`B_spec` con doble centrado**, que está **Medida** (cuatro
  hosts en clase, `λ²/m ≈ 3,9–4,1`, plano sobre 16× en `m`) y **no Probada**.
  ★ Control con dientes: el centrado **no rescata** lo estructurado — `2cliques` y `umbral` dan
  `δ ≈ +1` (`λ² = Θ(m²)`); sin ese control un «pasa» no significaría nada.
  ⚠ Bug de instrumento pagado: arrancar la iteración de potencia en `𝟙` da `0`, porque `𝟙` está
  **exactamente en el núcleo** de la matriz centrada por filas. Arranque aleatorio con semilla.
- **★★★ EL LEMA, ESCRITO, Y CIERRA CON UN LEMA QUE (RAM) YA PROBÓ (17/08)** — `R1_lema_casigemelos_2026-08-17.md`.
  Con `c_u = 1−2deg(u)/m` y `ρ̃ = ρ − c_uc_v`, la **identidad** `ρ̃ = (4/m)(codeg − deg_u deg_v/m)`
  —**exacta**, verificada a `2,2e−16`— dice que `ρ̃` **es** la desviación de codegree, o sea el
  objeto de `tr(X⁴)`. Con `η = 1−2δ−max_u c_u² > 0`:
  ```
  #{pares con d ≤ δm} ≤ Σρ̃²/η² = (16/(η²m²))·tr(X⁴) ≤ 16K²m/η² = O(m)
  ```
  usando **`tr(X⁴) ≤ λ²m²` = el lema B.1/B.2 de (RAM), YA PROBADO**, más `B_spec` (`λ ≤ K√m`) y
  `p₀`. ⟹ **(P-3) cuantitativo queda condicional a `B_spec` y `p₀`, SIN abiertos propios.**
  ★ **Y el parámetro sensible NO es el umbral, es `p₀`**: `δ` entra sólo por `η` y `δ = 1/t → 0`,
  así que optimizarlo gana una constante (`1,56×` medido, al pasar de `2/log₂m` al `1/t` de la
  banda); el que ata es `max c²`, o sea la densidad lejos de `½`. Medido a `m=384`: `0,021` (gnp),
  `0,115` (aks), `0,365` (densa) — tiende a `0` con la densidad `→½`, así que `η → 1` y la cota
  **mejora** con `m`. Constantes de la cota: `1,4m–4,1m`, y **`explotado` (control de ajuste)
  tiene `m` casi-gemelos y la cota le da `4,1m`**: ni vacía ni excluyente.
  ⚠ Los momentos altos **no compran nada**: por Schur `λ_max(G^{∘k}) ≤ λ_max(G)` (G PSD, diagonal
  unidad), así que la cota espectral es la **misma** `σ_max²` para todo `k`, y
  `Σρ̃⁴/Σρ̃² ≈ 0,01` ⟹ `~100×` de holgura sin usar. **Única palanca visible: una cota mejor para
  `Σρ̃⁴`.**
  ⚠ **El centrado es imprescindible**: sin centrar, `densa` da `Σρ²/m = 8,1 → 16,5 → 25,2`
  (`Θ(m²)`) mientras el centrado se queda **plano en `0,56`**.
  **Falta (y es escritura)**: empalmar `tr(X⁴) ≤ λ²m²` con la convención de re-centrado de
  `(F-recentrado)` F.4 —el `X` de B.1/B.2 y el `codeg − deg·deg/m` de acá tienen que ser el mismo
  objeto, y hay que verificar la constante— y tratar aparte los vértices de grado extremo, que
  son `O(δm)` por el Lema 2, porque `max c²` pide `p₀` **uniforme**.
  ⚠ La cadena es **suficiente, no necesaria**; y `σ_max` es numérico (iteración de potencia).
  ⟹ **`(P-3)` cuantitativo queda condicional a `B_spec`, y `(P-2)` es la ÚNICA pieza abierta.**
  ⚠ El **Lema 7** no lo contradice (acá `λ` acota un **segundo momento**, blanco mucho más débil
  que el conteo, y esa refutación vive fuera de la ventana) — pero la lección vale: `λ` no es
  llave universal, cada uso se justifica aparte.
- **★★★ (P-2): EL ENDGAME NO OBSTRUYE — ERA EL ENCUADRE (17/08)** — `R1_switchings_2026-08-17.md`. Se medía «el
  descenso termina SIEMPRE» (falso: se traba en `φ=2`, y subir `k` desbloquea 33 %) cuando la cota
  inferior sólo pide **UNA**, y el descenso llega con probabilidad `25–100 %` por arranque, con
  `C(m,y)` arranques. ⟹ **el hueco era la diferencia entre terminación garantizada y existencia.**
  ★ **La herramienta correcta son SWITCHINGS** (el método de McKay): contando las aristas del
  bipartito de `k`-swaps de los dos lados, `Σ_{L_j} a = Σ_{L_j'} b ⟹ |L_j'| ≥ (Σ a)/max b`, o sea
  que **entra la SUMA de bajadas, no el mínimo** ⟹ **las trampas dejan de importar** (`a(S)=0` no
  rompe nada, sólo no aporta). Y **un switching es combinatorio, no probabilístico**, así que
  **transporta al grafo FIJO y adversarial — exactamente donde el LLT no transportaba.**
  Medido exhaustivo (`m=16, y=6`): identidad `Σbaja = Σsube = 170037` ✓; `N_y/C(m,y) = 2,25e−03`
  contra `p_eq = 3,78e−03` (factor `0,59`) ✓; y **desde `φ=2` el promedio de bajadas es `0,328`** —
  la mayoría no tiene ninguna, y `> 0` es todo lo que el switching pide.
  ⚠ **Corrección propia**: leí la tabla como escalera de paso 2 y multipliqué ratios por nivel;
  **está mal** — un `1`-swap **salta varios niveles** (el síntoma: `|L_2|·0,328 = 364` contra
  `|L_0|·59 = 1062`, no coinciden). Lo que hay que medir es la **matriz de transiciones**
  `E(j→j')`.
- **★★★ LA MATRIZ, MEDIDA: UN SALTO, Y EL PRECIO ES `ln2/ln(m/y)` → 0 (17/08, VM)** —
  `R1_switch_matriz_2026-08-17.md`. El riesgo que había registrado (`exp(−Θ(y²))` contra
  `exp(−Θ(y log y))`, «la escalera fina PIERDE») era **de la escalera fina, y el método no la
  usa**: la pérdida de UN salto es **un solo cociente** `avg_b/max_b` —medido `0,64–0,86`,
  **plano en `y`**, 13/13— y `max_b ≤ C(y,k)C(m−y,k)` es el grado ⟹ a lo sumo poly. El DP de
  camino más ancho da **UN paso en 13/13** (`m=16..22`, `y=4..8`, `k=1,2`), con `V[0]` en
  `0,10–0,64` de la verdad y controles `(T-1)(T-2)(D-1)` OK en todas.
  ★ **La trampa es EXCLUSIVAMENTE el último peldaño y el switching la saltea**: `frac sin
  bajada` = `0` para todo `j ≥ 6`, `0,02` en `j=4` y **`0,905` en `j=2`**; y `caída max = j`
  en todo `j ≤ 14` ⟹ hay swaps que aterrizan **directo** en `φ=0` y el camino óptimo va
  `φ=6 → 0` **sin pisar `φ=2`**.
  ★★ **Lema (patrón prescrito), Verificado tolerancia 0 (0/600)**: `S−v+w` es `r'`-regular
  **⟺** `A_{uw} = r' − deg_S(u) + A_{uv}` ∀`u ∈ S∖{v}` ⟹ el patrón de `w` está prescrito en
  `y−1` bits, y `(v,r')` es factible sólo si `deg_S(u) − A_{uv} ∈ {r'−1,r'}` ∀`u` (condición
  sobre `S`, no sobre `w`). ⟹ **ley del exponente**: `1 − ln N_y^{cota}/ln C(m,y) ≈ ln2/ln(m/y)`,
  con `α` medido `0,663–0,768` (media `0,7207`) contra `ln2 = 0,6931` — **4 %**, 8 configs. En la
  banda `ln(m/y) → ∞` ⟹ **la fracción consumida → 0 y el margen crece como `log m/log log m`**;
  extrapolada da `N_y ≥ C(m,y)^{0,73→0,93}` en `m = 256..10⁶`, no `N_y ≥ 1` a duras penas.
  ⟹ `(P-2)` por switchings queda reducida a **(A) concentración de `φ`** (cuadrático en `1_S`,
  dos momentos — **falta escribirla**) **+ (B) el conteo local de patrones**, que **es la familia
  `(LOW-W)` de `R1_familia_unica`** ⟹ la ruta aterriza en la MISMA familia que `(P-3)`.
  ⚠⚠ **Y lo que NO es**: `frac{a>0} > 0` **implica** `N_y ≥ 1`, así que **el switching no
  fabrica existencia** — lo que aporta es la **tolerancia** (Fourier necesitaba precisión
  relativa contra `y^{−y/2}`; acá alcanza una estimación gruesa con pérdida exponencial
  permitida). **No inflar esto a «(P-2) resuelta».**
  ⚠ **Subir `k` EMPEORA** (`ρ_esc = 0,367 → 0,598 → 0,733` en `k=1,2,3`, y el cociente de
  `(E-2)` idem): `k` compra alcance —que no es la restricción activa— y paga `log max_b`.
  **La palanca de esta ruta no es `k`: divergencia con `C4`.**
  ⚠ **(F-2) falló como estaba declarado, y el error fue el OBJETO**: la pendiente de
  `log₂(avg_a)` sobre `S` **uniforme** da `−2,457`/`−2,470` (idéntica a dos `m`, ley genuina)
  y no `−1`, porque `avg_a` uniforme cobra además la probabilidad de estar en un nivel bajo,
  que el switching **no paga**. Cuarta vez que el objeto medido no es el objeto del enunciado.
  ⚠ Limitaciones: los 13+13+11 casos son **`gnp`** (los switchings transportan al host fijo,
  pero **(B) es propiedad del host** y ahí sólo está medida), y **todo cae FUERA de la banda**
  (`y ≤ 8` contra `2,5log₂20 ≈ 10,8`) — la trampa de la ventana vacía ya registrada.
- **★★★ SUMAS DE COLUMNA + SPREAD, y `k` NO tiene que crecer (17/08, VM)** —
  `R1_kswap_columnas_2026-08-17.md`. El lema del último paso, para `k`-swaps: con
  `d'_u = |N(u) ∩ (S∖V)|`, `T = (S∖V)∪W` es `r`-regular **⟺** `|N(u)∩W| = r − d'_u` ∀`u`
  (**sumas de columna**) + la condición del lado `W`; y **existe `r` admisible ⟺
  `spread(S∖V) ≤ k`**. Verificado **tolerancia 0** contra enumeración bruta.
  ★ **Reconciliación con `C4`, y con una corrección propia**: `Σ_t C(k,t)² = C(2k,k)`
  (Vandermonde, `0` fallas `k=1..12`) ⟹ **el `p_k = C(2k,k)/4^k` de `C4` es la condición de
  columnas con `t_u` PROMEDIADO**, y la tabla `c_k` sale **igual a la del repo por otro camino**
  (`c=2,5→k=6`, `c=3→k=7`, `c=4→k=11`; asintótico `c_k = 2k/log₂(πk)` a `<2,5 %` desde `k=4`).
  ⚠⚠ Pero **NO es identificación directa**: el promedio sobre `t_u` corresponde a `r = deg_S(u)`,
  o sea **partir de un conjunto ya regular** ⟹ `m^k p_k^y` cuenta swaps que **preservan grados**,
  y el último paso paga aparte la **factibilidad = spread**, que ese conteo no contiene.
  ★ **Y el spread ya estaba en el repo sin engancharse**: `R1_LLT_no_transporta` («muchos
  conjuntos con spread `≤ c√(y log y)` sale de concentración sola») **es** esta condición ⟹ el
  ingrediente (A) no es «concentración de `φ`», es **conjuntos de spread chico**.
  ★★ **El costo de la factibilidad NO VE `m`**: `log(1/P(spread ≤ s))/y` vale `0,5348 · 0,5326 ·
  0,5355 · 0,5325` (`s=1`, `y=8`) a `m = 64,256,1024,4096` —**tres/cuatro cifras sobre 64× en
  `m`**— mientras el presupuesto `ln(m/y)` crece `2,08 → 6,24`. Ley: **`f_k ≈ ½ln y − ln(k+1) +
  O(1)`** (ventana contra `σ = √(y−1)/2`), que reproduce `s=2` a `0,02–0,06` (`s=4` cae fuera del
  régimen `k ≪ σ`). ⟹ la condición es `(3/2)ln y ≲ ln m`, y en la banda `ln y ≈ ln log m`:
  **se paga con margen `ln m/ln log m`, y ya a `k = 1`.**
  ⟹ ⚠⚠ **`k` NO tiene que crecer en esta ruta, y ahora se sabe por qué**: `C4` pedía que el
  descenso **termine** (⟹ `k` creciente, sin instrumento pasado `k=4`); el switching pide un
  **primer momento con tolerancia** y paga `k·log m` **por paso** ⟹ subir `k` es desperdicio.
  Es la razón de lo que dos instrumentos ya habían medido (`ρ_esc 0,367→0,598→0,733`).
  **La pared de `C4` no está en el camino de esta ruta.**
  ⚠ `(K-4)` el factor del host medido es plano en `m` y decae sólo `y^{−k/2}` (predice `×0,60` de
  `y=6` a `10`, mide `×0,58`); regresión ✓. ⚠ **Criterio mal puesto, dicho**: el control de poder
  de `(K-4)` iba sobre `#factibles ≥ 30` cuando **tenía que ir sobre `pred`** (aciertos
  esperados) — las celdas `k=1,y=10` dan `meas=0` contra `pred≈1,8`, que no refuta nada.
  ⟹ **queda UN abierto: (B) sobre un `C`-Ramsey** = `(LOW-W)` con `j = k`, y a `k=1` es «cuántos
  `w` tienen un patrón COMPLETO prescrito sobre un `(y−1)`-conjunto de spread `≤ 1`» — el Lema 2
  (Turán) es el mismo `j` pero para un **grado**, no para un patrón. Ahí está el salto.
- **Lo que falta es #82**: la forma débil («para todo C-Ramsey existe `y = ω(log m)` con
  `N_y ≥ 1`») **es** la conjetura. No es un lema pendiente. La arquitectura de prueba son
  tres piezas: (P-1) hecha, (P-3) cerrada en la diagonal y **reducida a (CASI-GEMELOS)** en
  la versión cuantitativa, **(P-2) abierta y concentra toda la dificultad**.

⚠⚠ **DOS COSAS QUE TOCAN A (RAM)** (la 1 ya chequeada y cerrada; la 2 es accionable)

1. **`λ` (=`B_spec`) NO controla el conteo a una escala fija** — refutado con certificado
   (Lema 7): hay hosts con `λ` dentro del rango de `gnp` que hunden `y=7` **110×**
   (`hom = 6` certificado por CP-SAT, hex guardado). Eso sigue en pie: **(H1)+(H2) no
   impiden que el conteo a una escala se hunda**.
   ⚠⚠ **RE-LECTURA 17/08, y cambia el alcance** (`R1_p2_colisiones_refutada` §5): ese `110×`
   está en `y = 7`, que a `m = 28` es `1,32·√m`, o sea **pasando el techo derivado** — y
   **dentro** de la ventana el mismo adversario deja `ϱ ∈ [0,75, 1,63]`, o sea nada.
   ⟹ la refutación vale **FUERA** de la ventana operativa; **dentro no hay evidencia en
   contra**, y el experimento no puede decidirlo porque a `m=28` la ventana
   (`2,5log₂m ≈ 12` contra `1,3√m ≈ 7`) **está vacía**. Es lo que forzaba el enunciado
   existencial en `y` (el caro, con acoplamiento entre escalas) — así que hay que rehacerlo
   a `m = 256..1024`.
   ⚠⚠ **AVISO 1 — CHEQUEADO Y CERRADO el 2026-08-16 (noche).** Se le corrió al adversario el
   **estadístico propio de la cadena**. ⚠ Primero con el equivocado (`E_rel`), que el
   propio `E2_reparacion` §3 declara **sin poder** (su control R4 falla). Con el que sí
   discrimina —`Σ|λ·corr|`, sanos `0,12–0,88` contra twin `9–43`— el resultado es limpio:
   **los siete adversarios que cumplen (H1)+(H2) dan `0,145–0,537`, o sea el rango sano**
   (`gnp` da `0,371`). El único patológico (`98` y `1680`, peor que el twin) tiene
   `gap(H1) = 1,0000` exacto ⟹ **(H1) lo excluye**. ⟹ **la cadena es robusta a este
   adversario y (H1) tiene poder real.** ⚠ Es evidencia, no prueba: el test usa la `ω`
   simplificada, y esa misma nota dice que hay que rehacerlo con la `ω` real de S1.1.
2. **Redondear `y` al `≡ 1 (mod 4)` más cercano es gratis y compra robustez.** Por el
   handshake `y·r` es par: con `y` impar sólo hay `r` pares (mitad de términos), y con
   `y ≡ 3 (mod 4)` el blanco queda además descentrado. Medido: `log ϱ ≈ +0,30` (par) /
   `−0,20` (`1 mod 4`) / `−0,70` (`3 mod 4`), y **el adversario eligió `y ≡ 3 (mod 4)` en
   23 de 23 corridas** (5 tamaños, 2 modos). Cambiar `y` en `O(1)` sale gratis.

## Estado en cinco líneas — el detalle en `estado_2026-08-09.md`

- **(RAM): estatus al cierre del 2026-08-16 — la tabla canónica está en
  `documentos/ESTATUS_teoremas_2026-08-16.md`, y ninguna otra nota la declara.**

  ```
                       T1 = 0,5356              T2 = 0,5224
(H1) gap de gemelos    HIPÓTESIS, PERMANENTE    eliminada (bancos de books)
                       §4(d): quitarla ES T2
(H2) clase espectral   cerrada 16/08 — el corte la entrega POR CONSTRUCCIÓN
                       (⚠ falta ESCRIBIRLO; el manuscrito aún la enuncia)
tres mecánicos         —                        cerrados 16/08 (Bloque B)
la vara                Medido, margen 0,79 %    Medido, margen 2,45 %
⟹ ESTATUS             Condicional a (H1)       Condicional a LA VARA
                       + la vara                 y a nada más
```

  ⚠ **Ninguno de los dos está Probado**, y **T1 nunca fue incondicional** — el que estuvo
  mal etiquetado así fue T2. **T1 no puede serlo**: §4(d) prueba que quitar (H1) cuesta
  `δ` (`0,0356 → 0,0224`), o sea que *"T1 sin (H1)" ES T2*. Techo `δ* = 0,0356`, **externo**.
  ⚠ **La vara depende de `δ`**: `1,947` es la de `δ=0,0202`; T1 pide `1,90995` y T2
  `1,94143`. **T1 está MÁS expuesto**: si la vara cae, cae primero.
  **Falta: UNA cosa matemática** —la vara, que es `(H_w-cond)`, con la versión en media
  probada incondicional— **y escritura** (el (H2) por construcción, F.3c′, la tricotomía,
  la re-entrada, el LaTeX). Medido en la franja media: `ϱ_eff ≈ 0,087`, **plano de `k=12` a
  `k=24`** (BigFloat), contra la vara `0,910`.
  Validaciones: **`paper/validaciones/`**; gate 3: **`paper/GATE3_2026-08-16.md`**.
  ⚠ **`b₀ = 0,20` NO es el `ε₀` de gemelos** (`b0_y_H2_escala`).
- **La cadena, auditada entera (pase en limpio 14–15/08)**: (SMOOTH) cerrado (S1/S2
  exactos; BK-K y BK-W probados como lemas; ensamble en base sesgada con la masa
  CANCELADA algebraicamente; E.2 con su término plano predicho y medido; S3b);
  H-cola con la inducción ESCRITA (W1-central por la recurrencia de BK-K.1, ronda única);
  **(H̄-final) DESCARGADA** (espectral B.1/B.2: `tr(X⁴) ≤ λ²m²` ⟹ (H̄) se deduce de
  `B_spec`; B.2 sin gemelos); el rebanado DEGRADADO y REPARADO en L² (la hipótesis
  por-instancia era insatisfacible a orden ≥ 3 — piso CLT plano, medido; el Parseval del
  sublático ES el χ² de trazas y el Frobenius de B.2 lo paga; cuantificador de (E2));
  el árbol de (EB-cond) estructurado (tipicidad condicional, sin oblivious); la pata
  compatible consistente (sólo el movimiento-`a` necesita anti-concentración).
  **Todo el lado PROBABILÍSTICO descansa en UN parámetro de host (`B_spec`)** — ⚠ pero el
  teorema tenía **dos** hipótesis de host hasta el 16/08; **(H2) se cerró** (el corte la
  entrega por construcción) y queda **sólo (H1)**, el gap de gemelos, que es combinatoria y
  **sólo para T1**. Ver `ESTATUS_teoremas_2026-08-16.md`.
- **El techo `δ*` es EXTERNO y quedó quintuplemente confirmado**: envolvente de Ramsey
  off-diagonal en `λ ∈ [2,3]`, mínimo plano; pedido externo `R(k, 2,56k) ≤ 7,106^k`
  (`delta_star_gamma`). Ni bancos (min-max), ni pivotes+increment (inclusión en GNNW),
  ni el extremo `K(p→1)` lo mueven. ⚠ `γ₀` en layercake §2(v) es el gap de gemelos, no
  la `γ` de la curva `δ*(γ)`.
- **Mecanismos nuevos con dueño** (`ramas_Hfinal`, `ramaD_gate`, `pivotes_increment`):
  bancos de books — ⚠ *(esta línea es del 15/08)*: hoy el companion es **`δ′ = 0,0224`**
  (no `0,021`) y **(F-recentrado) está cerrado**, así que ya no es "módulo" nada; lo que
  queda es la vara. Come gemelos y (H̄); Lema 11-3I +
  auto-cluster `t>½` (cierran el residuo de la ruta de respaldo salvo `t ∈ [0,4, 0,5]`).
  Enterrados con prueba: DRC, cancelación de signos, bloques espectrales,
  pivotes+increment como palanca de techo.
- **(F-recentrado), el único frente**: el espectro dañino es SIEMPRE de rank
  `O(log³m)` (Lema F.1, Frobenius); la ruta es re-centrado POR PARES (las identidades
  del stack son locales y sobreviven — chequeado); la carga es re-derivar las
  referencias de producto por-par (género RQ1/RQ2). Con él: (RAM) incondicional + el
  companion δ′. **Suite del 14–15 verificada a escala en la VM** (m=2048–8192, k=6):
  todo pasa, constantes ≈ 1.
- Histórico aún vigente: **(TD) Medido no Probado** (Σ^{1/k} = 1,62–1,88 (k≤7, tres familias) lado Krawtchouk,
  ⚠ el margen depende de qué vara: **0,79 % (T1) / 2,45 % (T2)** en unidades de `Σ`, o
  **1,18× / 1,88×** en unidades de `δ` — las dos lecturas son el mismo hecho y hay que dar
  las dos (`vara_probable`). El "2,8 %" era contra la vara de `δ=0,0202`, y el "3×" no era
  margen contra la vara. La cancelación NO es la restricción activa);
  P1-puro exacto hasta k=8 (tasa 0,68); Ψ-q exacto en el puro y respaldado bajo el
  perfil; robustez: ventana 8,2 % sobre el piso (vida útil 2,4×); línea k-swaps viva de
  prioridad baja (hueco de `log m` a escala ω(log m) — sin tocar); grilla 108/108;
  paper type-based v2 submitted (`7951719`, correspondencia D–M en curso).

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
- ⚠ **Un criterio por CONSTANTE no separa hipótesis asintóticas; las separa el ESCALADO.**
  (17/08) Los criterios del adversario de estabilidad se pisaban a `m` chico (`muere si
  Q ≥ 0,1m` = 9,6 contra `sostiene si Q ≤ 5 log m` = 22,8 a `m=96`), y el máximo **sano**
  alcanzable valía `Q ≈ 16` ⟹ habría disparado el criterio de muerte en el régimen bueno.
  Escribir el criterio como pendiente en `m`, y dejar la enmienda en el propio script.
- ⚠⚠ **Un detector que es cota INFERIOR no sirve como detector de RESTRICCIÓN: el
  optimizador lo explota.** (17/08, tres veces en un día) El greedy de `hom` subestima
  40–60 % y el adversario aprendió a satisfacerlo violando la clase por 1,3–1,7×. Todo
  grafo que salga de un recocido va a `certificar_hom.py` (CP-SAT) antes de leer su número.
- ⚠ **Todo recocido lleva control de PODER** (corrida SIN la restricción): si el
  instrumento no alcanza el óptimo conocido sin restricción, un «no encontró» con
  restricción **no significa nada**. Cazó dos diseños muertos el 17/08.
- **Nunca inferir `f(n)` exacto desde un `F(G)`**: un `F(G)` chico es sólo testigo de cota
  superior. Y siempre tomar el **mínimo sobre `d`**, no una muestra favorable.
- ⚠ **Antes de leer un barrido, verificar que no esté saturado por el techo del host.**
  El 2026-08-12 cuatro secciones seguidas leyeron `F` creyendo leer `k`. Regla: medir `F`
  exacto primero y correr sólo donde quede holgura (`≥ 3` vértices).
- ⚠ **Un objeto medido y uno teórico con el mismo nombre no son el mismo objeto.** Antes de
  comparar, escribir de dónde sale cada uno (`kswaps_julia` §7octies).
- ⚠ **Una corrección no está hecha hasta que llega a los documentos que se leen PRIMERO.**
  Regla adoptada el 2026-08-16, después de que el patrón apareciera **cuatro veces en un
  día**: uno corrige donde está trabajando (el manuscrito, la nota técnica) y `CLAUDE.md`,
  `MAPA.md` y `estado` se quedan con la versión vieja — que es justamente la que se lee al
  empezar la sesión siguiente. El caso peor: el gate refutó "T2 incondicional en host" a la
  tarde, se arregló en el esqueleto, y a la noche `CLAUDE.md` y `MAPA.md` **seguían
  afirmándolo**. Por lo tanto: **todo checklist de corrección arranca por `CLAUDE.md` y
  `MAPA.md`, no por el manuscrito**, y se cierra con un `grep` de la afirmación vieja sobre
  todo el repo vivo. Si el grep devuelve algo fuera de `historia/`, la corrección no está
  terminada.
- ⚠⚠ **`printf` de bash TRUNCA el mensaje de commit al primer `%`.** El 2026-08-17 el commit
  `96a6725` quedó cortado en «MEDIDO a 2» porque el cuerpo decía «2 %» — `printf: ',': invalid
  format character`, y el commit se hizo igual con el mensaje mutilado. ⟹ **los mensajes de
  commit van SIEMPRE por heredoc** (`git commit -F - <<'EOF'`), nunca por
  `git commit -m "$(printf ...)"`. Misma familia que los backticks que se come `bash -c`.
- ⚠ **Antes de entregar: barrido programático de slots vacíos** (`, , ` · `ver  y` · dobles
  espacios entre palabras). Bash se come los backticks en `python -c "..."` y en heredocs,
  y el resultado **es invisible al releer** —el texto sigue fluyendo, sólo faltan los
  nombres—. Pasó dos veces el 16/08, la segunda **mientras se documentaba la regla**. Para
  escribir contenido con backticks: archivo `.py` con Write y ejecutarlo por ruta, nunca
  `bash -c`.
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
  ★ **Ese python SÍ tiene ortools: CP-SAT funciona en LOCAL** (verificado 19/08 — testigo
  `α ≥ 26` a `m=1024` en OPTIMAL, < 180 s). Para testigos chicos no hace falta la VM; la
  dirección UNSAT grande sigue siendo de VM.
  ⚠ Y en Windows imprime en cp1252: los scripts con unicode van con `PYTHONIOENCODING=utf-8`.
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
- ⚠⚠⚠ **LA RESTRICCIÓN NO ES LA QUOTA, ES EL CRÉDITO — la suscripción quedó DISABLED el
  2026-08-18** y con ella **las dos VMs**, sin que nadie ejecute un `deallocate`.
  `MPN - Azure PC 6 (Ariel)` es oferta **`MSDN_2014-09-01` con `spendingLimit: On`** ⟹ cuando
  se agota el crédito mensual Azure **desaloca todo y pone la suscripción en read-only**.
  Diagnóstico decisivo (no adivinar por el estado desalocado): `az vm start` devuelve
  **`ReadOnlyDisabledSubscription`**, y
  `az rest --method get --url "https://management.azure.com/subscriptions/<id>?api-version=2020-01-01"`
  da `state: Disabled` + `spendingLimit: On`. ⚠ El activity log **NO** registra la
  desalocación (no hay operación de control plane) y `az account list` sirve estado
  **cacheado** — los dos engañan; el `az rest` y el error de `vm start` son los que valen.
  **Aritmética que hay que tener a mano**: crédito MSDN ~US$150/mes contra **US$ 6,544/h** de
  `erdos2` ⟹ **~23 h de VM grande por MES** (y `erdos` prendida 24/7 ya son ~US$760/mes).
  `erdos2` sólo consumió ~US$2 (corrió 20 min): **lo que agotó el crédito fue el mes
  acumulado, no la VM nueva.** Salidas: quitar el spending limit (pide medio de pago, y ahí
  el gasto es real: US$157/día si queda prendida), esperar el reset del ciclo, o mudarse a
  `innerBI Pay` (`7f0e0391`, **PayAsYouGo con spendingLimit Off**, pero `vm list-usage` en
  `southcentralus` devuelve `[]` ⟹ hay que registrar el provider y **pedir la quota de nuevo**:
  la quota es por suscripción+región y el aumento de 80 cores se otorgó en la MSDN).
  *(`UNICEF_ICTD_DATA` es EA y tiene 350 vCPU Fasv7 en `southcentralus`, pero es de la
  organización — decisión de Ariel, no un default.)*
- **VM Azure — DOS VMs desde el 2026-08-18**, suscripción **`MPN - Azure PC 6 (Ariel)`**
  (`<ID-AZURE-RETIRADO>`; `az account set --subscription` primero: la default del CLI es tenant-level y
  falla con `SubscriptionNotFound`). Misma clave `secretos/erdos_key.pem`, usuario `azureuser`.
  - **`erdos2` — LA GRANDE (2026-08-18)**: `Standard_F80as_v7`, **80 cores / 314 GB**, zona 1,
    RG **`ERDOS_SCUS`**, **`southcentralus`**, IP `<IP-RETIRADA>`, Ubuntu 24.04 LTS (**no Pro**).
    Quota: 80 vCPU regionales + 80 de familia **Fasv7** (⟹ tiene que ser `F*as_v7`; el
    `F16als_v7` de `erdos` es familia **Falsv7**, otra quota, y **la región de una VM no se
    puede cambiar** — por eso los 80 cores exigían VM nueva, no resize de `erdos`).
    ⚠⚠ **US$ 6,544/h Linux prendida** (6,2× `erdos`) ⟹ `az vm deallocate -g ERDOS_SCUS -n
    erdos2` al terminar CADA tanda. **No** tiene auto-shutdown de DevTest Labs.
    Sin Spot (la quota low-priority es 20 y la suscripción MPN no lo soporta).
  - **`erdos` — LA CHICA**: `Standard_F16als_v7`, 16 cores / 31 GB, RG `ERDOSGROUP`,
    `eastus2`, IP `<IP-RETIRADA>`, ~US$ 1,06/h. Quota eastus2: 20 vCPU ⟹ **ahí no entra
    nada más grande**. Tiene auto-shutdown 19:00 (ver abajo). Queda para chequeos cortos.
  - ⚠ **El mirror `azure.archive.ubuntu.com` está roto en `southcentralus`** (algunas IPs del
    pool cuelgan en el puerto 80 ⟹ `apt-get install` falla con `Failed to fetch` mientras
    `apt-get update` pasa). Arreglo aplicado en `erdos2`:
    `sudo sed -i 's|azure.archive.ubuntu.com|archive.ubuntu.com|g'
    /etc/apt/sources.list.d/ubuntu.sources`. Costó dos intentos de provisión.
  - Toolchain de `erdos2`, verificado: python3.12 del sistema + `pip install --user
    --break-system-packages` (ortools 9.15 con CP-SAT OK a 80 workers, numpy 2.5.2,
    scipy 1.18, networkx), **Julia 1.10.4** en `~/julia-1.10.4/bin/julia` (no está en el
    PATH, invocar por ruta; sin paquetes), `~/subir.sh` + `~/vigia_blob.sh` (blob OK, 201),
    y los scripts de `erdos` (`~/*.py`, `~/*.jl`, `~/vm_bundle/`).
  - ⚠ **`certificar_hom.py` tiene `num_search_workers = 8` HARDCODEADO** (y los demás scripts
    del repo lo mismo): en `erdos2` eso deja **72 cores ociosos**. El paydown de la VM grande
    NO es automático — o se sube el parámetro, o se corren muchas instancias en paralelo.
  - Chequear todo con `az vm list -d --query "[].{n:name,g:resourceGroup,loc:location,
    size:hardwareProfile.vmSize,estado:powerState}" -o table`.
- ⚠ **El blob viejo `erdosres5121` está DESHABILITADO** (era de la suscripción anterior);
  `secretos/storage.txt` y `storage2.txt` ya no sirven. **Blob vigente (2026-08-16):
  `arieliastorage` / contenedor `erdos-resultados`** (RG `ariel_ia_rg`, misma suscripción
  que la VM). En la VM está `~/subir.sh <archivos>` (curl + SAS acotado, vence 2026-10-31)
  y `~/vigia_blob.sh` (sube cada 5 min en segundo plano). **Todo resultado va al blob, no
  al disco de la VM**: con la VM apagada el disco no se puede leer, el blob sí.
  Listar desde acá: `az storage blob list --account-name arieliastorage --account-key
  $(az storage account keys list -g ariel_ia_rg -n arieliastorage --query "[0].value" -o tsv)
  -c erdos-resultados -o table`.
- **Bajar los resultados de la VM antes de apagarla**, uno por uno con `scp` (el `scp` con
  varias rutas remotas entre comillas falla).
- ⚠⚠ **La VM `erdos` tiene AUTO-SHUTDOWN de DevTest Labs a las 19:00 (UTC−3)** —
  `Microsoft.DevTestLab/schedules/shutdown-computevm-erdos`, Enabled. **Toda corrida más
  larga que "ahora → 19:00" muere**, y como `sigma_celda.jl` **escribe sólo al terminar la
  celda** (sin guardado incremental), **se pierde entera**. El 2026-08-16 se perdieron
  siete `bestia` de 4–7 h así. Antes de lanzar largo: posponer/omitir la instancia del
  schedule, o agregarle guardado incremental al script. Ver estado con
  `az resource show -g ERDOSGROUP -n shutdown-computevm-erdos --resource-type
  Microsoft.DevTestLab/schedules`.
- ⚠⚠ **En la VM, `setsid nohup ... &` DENTRO de un comando ssh no siempre sobrevive**: si la
  tarea local que lanzó el ssh se mata, el proceso remoto se cae con ella. El 2026-08-17 costó
  **tres** intentos de certificación a `m=512` (log creado, `0 bytes`, y `pgrep` en `0`), y el
  mismo comando **en primer plano funcionó de una**. ⚠ Y no es lo mismo que el desaloque de la
  VM —ése fue un `az vm deallocate` de otro cliente (ver abajo)—: **son dos cosas distintas y
  conviene no confundirlas** (lo confundí una vez).
  ⟹ **Para cómputo largo en la VM que tiene que sobrevivir**: `Invoke-CimMethod`-equivalente no
  existe acá, así que o se usa `systemd-run --user --scope`, o se acepta primer plano en ventanas
  de `< 110 s` (el timeout del tool), o se parte el trabajo en celdas cortas. Y **siempre** con
  salida incremental + `~/subir.sh` por celda: lo que no está en el blob no existe.
- ⚠⚠ **La VM se puede desalocar desde OTRO cliente de esta misma máquina, y mata la corrida.**
  El 2026-08-17 a las 14:26:35 (local) un `az vm deallocate` bajó `erdos` a mitad de tres
  celdas. **No fue** el auto-shutdown de las 19:00, ni Task Scheduler (no hay tarea), ni un
  comando de la sesión que estaba corriendo. Evidencia: `~/.azure/commands/*.log` guarda el
  comando exacto por invocación, y ahí se ve
  `vm deallocate -g {} -n {} --subscription {} -o {}` — **el único `az` del día que pasa
  `--subscription`**, o sea armado programáticamente por otra herramienta/sesión (necesitaba la
  suscripción explícita porque la default del CLI **no** es la que tiene la VM). El mío fue
  `vm deallocate -g {} -n {} --no-wait`. ⟹ **para diagnosticar quién bajó la VM: mirar
  `~/.azure/commands/`, no el activity log** (el activity log da appid `04b07795-…` = Azure CLI
  para todos y no distingue).
  ⟹ **La defensa NO es vigilar la VM, es que el dato no viva en su disco**: `~/vigia_blob.sh`
  en segundo plano (sube cada 5 min) **más** `~/subir.sh` al terminar cada celda, y **salida
  incremental por ensayo** en los scripts largos — los de C4 escriben el JSON sólo al final y
  el `.log` sólo al cerrar cada `k`, así que un corte pierde la `k` en vuelo entera.
  *(El disco SÍ sobrevive a la desalocación: los logs se recuperan al reiniciar.)*
- **Costo por celda de `sigma_celda.jl` (medido 2026-08-16, modo `bestia`)**:
  `lg=12 (k=3) → 11,9 s`, `lg=14 (k=4) → 9 min 04` ⟹ **×46 por cada +2 en `lg`**. Con ese
  factor `k=7/8/9` (lg 20/22/24) no son alcanzables — días a meses. No relanzarlas.

## Estructura

```
README.md                ← estado vigente completo (ES), SIN narrativa histórica
CLAUDE.md                ← este archivo (operativo, corto)
MAPA.md                  ← mapa de decisión vigente
documentos/              ← estado_2026-08-09 (entrada), notas técnicas
historia/                ← archivado, NO se carga en contexto
codigo/                  ← solver, pipeline, experimentos
codigo/resultados_funsearch/  ← datos (JSON + logs)
paper/arxiv/             ← paquete de envío + checklist
```

- **★★ CASI-GEMELOS RE-DERIVADO CON DOBLE CENTRADO (17/08)** — `R1_casigem_doble_2026-08-17.md`.
  `P M P = −2·P A P` (con `P = I − J/m`; `J` se anula por los dos lados) ⟹ **el doble centrado de
  `M` es, salvo el `−2`, el de la adyacencia**, y ahí `tr(X⁴)` tiene el sentido que la nota le
  daba: **la fórmula de `R1_lema_casigemelos` era la del doble centrado y su identidad (ii) la del
  centrado por filas** — eso era la inconsistencia, y es lo que «empalmar con F.4» quería decir.
  **Identidad nueva, verificada con error exactamente `0`** (7 hosts × 3 tamaños; con `m` potencia
  de 2 la aritmética es exacta): con `D_u = Σ_{w∈N(u)}(deg_w−d̄)`, `V = Var(deg)`, `a = c − c̄`,
  `ρ̂ = 4(X²)_{uv}/m = (4/m)[codeg − deg_u deg_v/m − (D_u+D_v)/m + V/m] = ρ̃ + (2/m)[(Xa)_u+(Xa)_v] − ‖a‖²/m`.
  ★ **Y los términos nuevos los controla `B_spec` misma** (`Aa = Xa − (2V/m)𝟙`, luego
  `|(Xa)_u| ≤ λ‖a‖` con `‖a‖ = 2√(V/m)`) ⟹ `η̂ ≥ 1 − 2δ − max c² − 8λ√V/m^{3/2} − 4V/m²`.
  Cadena: `#{d ≤ δm} ≤ (16/(m²η̂²))tr(X⁴) ≤ 16λ²d̄/(mη̂²) = O(m)`; **verificada en 21/21**, con
  `σ_max(PMP) = 2σ_max(PAP)` a error `0` y `λ²_M/m` coincidiendo con la auditoría (`aks`:
  `3,958·3,859·3,902`). Dientes ✓ (`umbral` `448→965`, `2cliques` `255→1023`, crecen como `m`);
  `explotado` admitido y plano (`3,1m` con `m` casi-gemelos reales).
  ⚠ **Sin poder para la versión fina**: `#cerca = 0` en los cuatro hosts EN CLASE ⟹ el `η̂` exacto
  no se puede medir ahí. ⚠ La cota de `η̂` pierde `0,571` en `aks` (Cauchy–Schwarz sobre `(Xa)_u`);
  es **constante**, no creciente, así que la cadena vale con `≈8m` asintótico.
- **★★ BARRIDO DE RUTAS NUEVAS PARA (P-2) (17/08)** — `R1_p2_rutas_nuevas_2026-08-17.md`.
  ⛔ **El MÉTODO POLINOMIAL (AFK / Chevalley–Warning) está ENTERRADO CON CERTIFICADO**: CW pide
  `(p−1)·#restricciones < #variables`; en la versión **aristas** hay `m·d̄/2` variables contra `m`
  restricciones ⟹ `d̄ > 2(p−1)`, **que ES el umbral de AFK** (control reproducido para
  `p=2,3,5,7,11`); en la versión **inducida** (#82) hay **exactamente una variable por
  restricción** ⟹ `p < 2`, imposible. **Falla por conteo, no por destreza. No reabrir**, y
  cualquier reformulación que no gane variables cae por la misma cuenta.
  ★★ **LA GRIETA — Prömel–Rödl al revés**: P–R (enterrado) da **todos** los grafos de `c·log n`;
  #82 pide **UNO regular**, y la familia objetivo tiene `2^{C(y,2)}·y^{−y/2}` miembros ⟹ el
  debilitamiento es **exponencial en `y²`** y nadie chequeó qué da la maquinaria de P–R bajo él.
  ⚠ A `y ≫ log n` un grafo **específico** no puede aparecer (`C(n,y) ≪ 2^{C(y,2)}`), así que el
  enunciado tiene que ser existencial sobre la familia desde el arranque — eso lo hace no trivial.
  **Única ruta del barrido sin capear ni amurallar; sin instrumento.**
  ✅ **AUDITORÍA DE (P-1) CORRIDA EL MISMO DÍA: SOBREVIVE, y mi predicción era falsa** —
  `R1_p1_auditoria_2026-08-17.md`. Yo predije que con `p_u` variable pedir todos los grados `= r`
  cuesta `e^{−Θ(y²)var(p)}` ⟹ muerte en `y = Θ(log m)`. **Medido: el costo es `e^{−Θ(y)}`** —un
  factor **constante por vértice**, gratis contra `e^{y·ln(m/y)}`— y mi predicción falló por
  `2,91× · 6,86× · 17,77×` (criterio `(A-2)`, declarado antes). `aks` va `0,834 → 0,666` de `y=6` a
  `y=8`, o sea `0,894` por unidad de `y`; el modelo `y²` predecía `0,58`.
  ★ **La razón, y es una lección**: `E_S[e^{−c·var_S(p)}] ≫ e^{−c·E[var_S]}` (Jensen) ⟹ **el primer
  momento se AUTO-SELECCIONA sobre los `S` atípicamente homogéneos**, y yo evalué el exponente en un
  `S` **típico**, que es exactamente lo que un promedio no hace. ⟹ **la banda no hace falta**: medido,
  compra `1,04–1,33×`, no el `≥5×` del criterio `(A-3)`. Control cruzado que valida el modelo: la
  predicción **para la banda** acierta a `1,02–1,24×`, o sea que el gaussiano exchangeable es correcto
  **condicionado a homogeneidad**. ⚠ Aritmética que también corregí: el ancho de banda es `1/y`, no
  `1/√y` (el costo se acumula sobre los `y` vértices). ⚠ Sigue siendo **Medido** (`y ≤ 8`, `m = 64`);
  el enunciado limpio —«para todo perfil con `p₀ ≤ p ≤ 1−p₀` el término principal pierde a lo sumo
  `e^{−C(p₀)y}`»— hay que derivarlo (Laplace, no una idea nueva).
  ★ **Y el certificado de entierro de P–R es ESPECÍFICO DE CLIQUES**: dice «universal en `c₂log n`
  incluye `K_N` ⟹ `hom ≥ c₂log n` ⟹ `c₂ ≤ c₁`», y el objetivo relajado (**algún** grafo regular)
  **no** incluye `K_N` ⟹ entierra **P–R como caja negra** y **no toca la maquinaria con objetivo
  relajado**. Segunda razón, independiente: por conteo de información la universalidad pide `y²/2`
  bits contra un presupuesto `y·log(n/y)` ⟹ `y = Θ(log n)`, **tight**; la regularidad pide
  `(y/2)log y` ⟹ no ata hasta `y ≈ n^{2/3}`. **El cap de P–R es el contenido de información de su
  propio enunciado, y #82 está exponencialmente por debajo.**
  ⛔ El **palomar de perfiles** mejora `(A)` (los perfiles con spread `≤ s` son `poly(y)`) pero
  **no alcanza el perfil constante**: los típicos son `e^{Θ(√y log y)}` y el constante vale
  `e^{−(y/2)log y}` ⟹ exponencialmente por debajo. ○ `y` es libre (`√m` valores, sólo se usó la
  paridad); techo bajo (Dirichlet alinea `O(1)` clases, no `m`).
- **★★★ LA GRIETA DE P–R ES REAL, PERO NINGÚN MÉTODO SECUENCIAL LA ALCANZA (17/08)** —
  `R1_PR_secuencial_2026-08-17.md`. La pregunta era si sirve la **maquinaria** de P–R con el
  objetivo relajado. **No, y es estructural.**
  ★ **El cuello: el último paso está PINCHADO.** Fijados `v_1..v_{y−1}`, el patrón del último
  vértice queda **prescrito** (`y−1` bits, `≤ y` valores de `r` admisibles ⟹ `≤ y` patrones de
  `2^{y−1}`; verificado tolerancia 0 en `R1_switch_matriz` §5), y el conteo genérico es
  `n·y·2^{−(y−1)} ≪ 1`. ⟹ **la libertad `2^{C(y,2)}y^{−y/2}` está en QUÉ grafo regular, y una
  construcción secuencial la GASTA al fijar los primeros `y−1` vértices.** La relajación no alivia
  el cuello.
  ★★ **La única salida secuencial es holgura, y su precio está medido**: cubrir el déficit pide
  `log₂C(y+t,t) ≥ (y/2)log₂y` ⟹ **`t/y ≈ √y/e`** (verificado a `5 %` en `y = 100..1000`:
  `3,31/3,69`, `7,80/8,26`, `11,19/11,70`) ⟹ **`t = Θ(y^{3/2})`** y el conjunto ampliado tiene
  `|W| ≈ y^{3/2}`. ⟹ con `y = |W|^{2/3}` la ruta pide **`f(N) ≥ N^{2/3}`**, que es
  **incomparablemente más fuerte que #82** ⟹ **ENTERRADA: pide como insumo mucho más de lo que
  produce.** ⚠ Y `N^{2/3}` es **exactamente el exponente extremal de KSW** que el repo usa como
  control del techo — la holgura no cae en un exponente arbitrario, cae en el techo conocido.
  ⟹ **la lectura que ordena el mapa**: la libertad **es real** (el cap de P–R es contenido de
  información, no obstrucción), los métodos **secuenciales** (embedding, greedy, P–R, absorción sin
  holgura `y^{3/2}`) **no la alcanzan**, y los **globales** (switchings) **sí**, porque cuentan
  sobre todos los `S` a la vez y la libertad entra como la **suma** sobre el nivel.
  **⟹ explica desde afuera, sin usar la contabilidad del switching, POR QUÉ el switching es la
  forma correcta.** ⚠ No dice que cierre: `(B)` sigue abierta.
- **★★★ (B) ENFRENTÓ UN ADVERSARIO POR PRIMERA VEZ Y SOBREVIVE (17/08, VM)** —
  `R1_B_sobrevive_2026-08-17.md`. `(B)` es el único ingrediente de host de la ruta de switchings y
  nunca había sido atacada. Medida **directo, dentro de la banda** (`m = 128..512`, `y = 15,17,19`,
  hasta `6·10⁸` muestras/celda), sobre hosts con `hom` **certificado en óptimo por CP-SAT**.
  ⚠ **El conteo exacto NO tiene poder** (`pred` crece `0,01` por `200k` ⟹ pediría `4·10⁸`/host);
  ✅ **el instrumento es `d_min` = distancia de Hamming mínima del patrón prescrito a la fila más
  cercana** — el exacto es el caso `d_min = 0`, y **cada bit vale un factor 2 en el conteo**.
  **(Y-1) el predictor es EXACTO**: `gnp` a `0,004` y `0,031` bits del genérico teórico.
  **(Y-2) dientes**: `2cliques` da `+4,59` y `+5,38` bits, con `d_min = 7,00`/`8,00` = `(y−1)/2`
  exactos. **(Y-3) VEREDICTO: `(B)` SOBREVIVE** — el peor caso EN CLASE es `aks` (el extremal
  canónico) con **`+0,128`** contra un criterio de `0,3`, fijado antes.
  ★★ **Y los adversariales en clase la AMPLIFICAN**: `j3_m256_d11` (`hom = 20 ≤ 20`, óptimo probado)
  da **`ρ = 56×`** y `advb_p5000` **`ρ = 260×`** (`d_min` en `−0,63` y `−1,80` bajo el genérico).
  **(Y-4) no se degrada con `m`**: `aks` va `+0,128 → +0,164 → +0,067` y el propio `gnp` marca
  `+0,046` a ese poder ⟹ piso de ruido `±0,05`.
  ⚠⚠ **Salvedades**: (i) esos adversariales se recocieron contra **otro** objetivo (el conteo `j=3`
  de la familia `F₂`), así que `(B)` aguantó adversarios **de otra cosa** — falta uno propio;
  (ii) las celdas `aks` a `m=256/512` están **bajo poder** (88 y 11 ternas contra 300); (iii) `aks`
  da muchas menos ternas factibles que `gnp` (88 vs 541), que es la heterogeneidad de
  `R1_p1_auditoria` haciendo raro el spread chico.
- **★★★ NO HAY MOVIMIENTOS LOCALES — y explica los TRES fracasos con una causa (17/08)** —
  `R1_no_hay_local_2026-08-17.md`. **Lema (no-localidad), Derivado**: todo `w` fuera de `S` afecta
  `|N(w)∩S| ~ Bin(y,p)` grados (`~py`), y `#{w : |N(w)∩S| ≤ t} = m·e^{−Θ(y)}` está **vacío** para
  `y ≥ C log m` con `p = Θ(1)`. Tres consecuencias:
  **(a) la ABSORCIÓN (RRS) no tiene tracción, derivado**: un gadget aditivo **unitario** cuesta
  `k·2^{−ky}` contra `m^k` ⟹ existe sólo si `y < log₂m`, **debajo de la banda**; y los que sí
  abundan —tuplas de **desplazamiento uniforme**, hasta `y ≲ 2k log m/log(πk/2)`— **preservan el
  perfil relativo** y no arreglan nada. *No falla por destreza: los únicos gadgets locales que
  existen no sirven.*
  **(b) la familia SECUENCIAL** es el mismo cálculo en el último vértice (`R1_PR_secuencial`).
  **(c) ★ sólo el INTERCAMBIO mueve el perfil**: en un `k`-swap el cambio es
  `|N(u)∩W| − |N(u)∩V|`, diferencia de dos `Bin(k,½)`, cero con probabilidad `p_k = C(2k,k)/4^k`
  — **la única forma de no pagar `2^{−y}` por coordenada**, y `p_k` es exactamente la constante de
  `C4`. ⟹ **«¿todas las rutas terminan en `k`-swaps?» es un TEOREMA, no una coincidencia**: son los
  únicos movimientos locales que pueden mover el perfil relativo de grados.
  ★ **La única escapatoria es densidad baja** (ahí `(B)` cuesta `y·p·ln(1/p)` en vez de `y·ln2`, o
  sea `o(y)` con `p = 1/log m`), y Caro–Wei la acota (`p ≥ 1/hom`), tipo-Shearer más
  (`p = Ω(1/log log m)`). ⚠⚠ **Pero el argumento que cierra es LÓGICO, no cuantitativo**: R1 debe
  valer para todo host, y los ralos —si existen— son el caso **FÁCIL** ⟹ **el caso duro es densidad
  `Θ(1)` de todas formas**, y ahí no hay localidad. **La dicotomía aclara, no reduce.**
  ⟹ el esfuerzo va a `(B)`, **no a buscar la sexta técnica**: absorción, secuencial y método
  polinomial quedan enterrados con certificado, y los métodos globales son la única familia viva.
- **★★★ EL ADVERSARIO PROPIO DE (B): puede suprimirla 2 bits, pero SÓLO saliéndose de la clase
  (17/08, VM)** — `R1_B_adversario_propio_2026-08-17.md`. Recocido que maximiza la supresión de
  `(B)`, con sustituto en las mismas unidades (`D = E_{R,τ}[min_w Hamming(A_w|_R, τ)]`) y
  **movimientos fuertes a propósito** (copia parcial/total de filas = fabricar casi-gemelos, su
  palanca real).
  **(Z-1) CONTROL DE PODER: PASA** — sin restricción de `hom` el recocido sube `D` en **`+2,0625`
  bits** (techo de `2cliques`: `+2,2083`), con `hom = 48`. **El instrumento SÍ puede romper `(B)`.**
  **(Z-2) `hom` CERTIFICADO POR CP-SAT EN ÓPTIMO** sobre los finalistas en clase:
  `m=128` → `ω=15`, `α=15` **ambos ÓPTIMO**, `hom=15 ≤ 17,5`; `m=256` → `ω=17`, `α=16` ÓPTIMO,
  `hom=17 ≤ 20`. **Dentro de la clase, probado.**
  **(Z-3) VEREDICTO con el instrumento REAL: `(B)` SOBREVIVE** — `delta = +0,1898` (`m=128`, 817
  ternas, `ρ = 1,047`) y `+0,1168` (`m=256`, 293 ternas, `ρ = 4,986`), contra un criterio de `0,3`
  fijado antes. **(Z-4) no crece con `m`.** **(Z-5)** el sustituto correlaciona y es conservador.
  ★ **El número que importa: libre `+2,06` contra en clase `+0,19` (real) ⟹ factor `≈ 11×`, y lo
  que se lo saca es la hipótesis `hom ≤ 2log₂m`.** Encaja con el mecanismo **predicho antes de
  medir**: su palanca es fabricar casi-gemelos, que es exactamente lo que `(CASI-GEMELOS)`/`B_spec`
  controla.
  ⚠⚠ **El greedy de `hom` mordió una CUARTA vez**: sin guardián el recocido dio `+0,785` bits con
  `hom` real `25 > k=14` (y `21 > 16` a `m=256`) mientras el greedy de 2 reps del loop informaba
  `13–15`. **Lo cazó el criterio `(Z-2)`.** ✅ Arreglo: **`HomGuard`, un plano de corte** que
  recuerda los conjuntos homogéneos hallados y los re-chequea en `O(|S|²)` antes de gastar greedy.
  ⚠ **Defectos declarados**: (i) hay **UN** recocido por tamaño, no dos — la semilla está fija en el
  código y `rec2b` es idéntico a `rec2`; (ii) la celda `m=256` tiene `293` ternas contra las `300`
  del criterio; (iii) el sustituto promedia sobre **todos** los `τ`; (iv) el recocido arranca de
  `gnp` — un adversario que arranque de una **construcción estructurada** y baje `hom` podría llegar
  más lejos (el rediseño que el repo ya documentó una vez, y acá no se hizo).
- **★★★ `j=3` ES UN TENSOR — y por eso el 2º momento no lo ve (19/08)** —
  `R1_tensor_j3_2026-08-19.md` + `R1_estabilidad_j123_2026-08-17.md`.
  **La ley del momento (Derivada)**: con `f_W = 1 − 2wt(⊕_{i∈W}r_i)/m ~ N(0,1/m)` genérico, Markov
  con el momento `2k` da `#{|f_W| ≥ θ} ≈ m^j/(j!m^k)` y pedir `O(m)` obliga **`k = j−1`** ⟹
  `j=1` trivial (Turán, **probado**), `j=2` **2º momento** (= Krawtchouk = casi-gemelos, **cerrado**
  vía `B_spec`), `j=3` **4º momento** (el objeto nuevo).
  ★★★ **Y el 4º momento es un TENSOR**: `M₄(j=3)·m² ≈ (1/m⁵)Σ_{ijk}T₃(i,j,k)⁴` con
  `T₃(i,j,k) = Σ_v(−1)^{A_iv+A_jv+A_kv}`; a `j=2` el objeto es `T₂(i,j)`, una **matriz**, y
  `ΣT₂⁴ = tr(X⁴) ≤ λ²m²` está **probado en (RAM)**. ⟹ **el hueco `j ≥ 3` es el salto MATRIZ →
  TENSOR**, y eso explica por qué toda herramienta espectral (traza, valor singular, Schur) se
  detiene en `j=2`. Lo que falta es un **cuarto momento** de un 3-tensor — un **promedio**, no una
  norma (las normas de tensores son NP-duras, los momentos no).
  **Verificado**: la identidad `ΣT₃² = m³Σρ³` da **`1,000000` en 7/7**; `gnp` da `ΣT₃²/m³ = m`
  exacto y `ΣT₃⁴/m⁵ = 2,974/2,998` (el gaussiano `3`, a `1 %`).
  ★★★ **DIENTES, y es el hallazgo**: los adversariales `j3_*` (con `hom` certificado, en clase)
  tienen el **2º momento exactamente genérico** (`0,998` y `1,005` veces `m`) y el **4º inflado
  `21–22×`** (`64,3` y `67,3` contra `3`) ⟹ **el 2º momento NO LOS VE**; `explotado` (gemelos)
  infla **los dos** (`2,000×` y `4×`). **Por eso `j=2` se cerró y `j=3` no**: los adversarios de
  `j=3` son invisibles al nivel donde `B_spec` opera.
  Y la cota con el 4º momento da `O(m)` en TODOS los hosts (constante `1,6` a `41`, y **bajando con
  `m`**: `41,19 → 35,47`) ⟹ el 4º momento **alcanza**, no hace falta `k=3`.
  ⚠ La identidad del tensor es **aproximada**: razón `0,977–0,999` en cinco hosts pero `1,14`
  (`B_adv`) y `1,32` (`aks`) — el `O(1/m)` de `K̂₃` contra `t³`, **mayor justo donde las filas están
  correlacionadas**. ⚠ Y el «`k = j−1` alcanza» se apoya en que `M_{2k}` no se infle por una
  **potencia** de `m`: eso está **medido**, no probado.
  ⚠⚠ **INFRA**: la suscripción de Azure quedó **`ReadOnlyDisabledSubscription`** ⟹ la VM `erdos`
  está desalocada y **no se puede prender** hasta que se re-habilite la cuenta. Nada se perdió
  (todo bajado y pusheado). Esto se corrió en local, que es lo que la regla permite con la VM caída.
- **⚠⚠ CORRECCIÓN (19/08): el ingrediente `(A)` NO es «escritura elemental»** —
  `R1_A_no_es_elemental_2026-08-19.md`. Lo escribí **tres veces** (`R1_kswap_columnas` §6,
  `R1_switch_matriz` §1, `R1_RAMAS` §A) sin intentar la prueba. `(A)` pide
  `#{S : spread(S) ≤ k} ≥ C(m,y)e^{−y f_k}`, y eso es **anti-concentración CONJUNTA** de `y` grados
  **dependientes** en un host **fijo** — el género que `R1_LLT_no_transporta` cerró. Las tres rutas
  elementales fallan: el **palomar** sobre perfiles da uno *popular* y no *estrecho* (los de spread
  chico son `poly(y)` pero los demás `4^y`); **Chebyshev** no alcanza una desviación grande hacia
  abajo (`E[spread] ~ √(y log y)` y queremos `O(1)`); y el **descenso** es `C4`, Medido y no
  Probado. ⟹ **la ruta de switchings tiene DOS abiertos, no uno y una escritura.**
  ⚠ A favor, y hay que decirlo: es una **ventana** y un **solo lado**, dos debilitamientos respecto
  del LLT puntual. **Medido** (subproducto de las corridas de `(B)`, hasta `6·10⁸` muestras):
  `f₃ = ln(1/P(spread≤3))/y` da `0,365 → 0,394` (`gnp`, `m=256→512`) contra `0,446 → 0,514`
  (`aks`) — o sea que la heterogeneidad cuesta un **corrimiento constante** (`+0,08`, `+0,12`)
  contra un presupuesto `ln(m/y) = 2,7` y `3,3`: **pagable**. Y `aks` baja las ternas factibles
  `6,1×` y `7,4×`, con la supresión **creciendo** (`3,9× → 9,7×` en `spread≤3`) pero **siempre como
  constante en el exponente**. ★ Los adversariales **en clase NO la suprimen** (`j3_m256_d11`
  `3,39e−06` y `advb_p5000` `3,80e−06` contra `gnp` `2,70e−06`).
  ⟹ **La lección: «es elemental» no es una etiqueta, es una afirmación, y hay que testearla
  intentando la prueba.** La regla del repo («toda idea se testea con código antes de creerla»)
  vale también para las pruebas que se declaran fáciles.
- **★★ EL EMPALME CON (RAM) NO ES DIRECTO: hace falta el centrado por PRODUCTO (19/08)** —
  `R1_empalme_producto_2026-08-19.md`. El pendiente de `R1_lema_casigemelos` §5, resuelto.
  **(RAM) Lema B.1** (`Σ_{u≠v}⟨x_u,x_v⟩² = tr(X⁴) − m³ ≤ λ²m²`) va, por `(F-recentrado)` §b,
  **sobre el residuo `Ā′ = Ā − M` con `M` el PRODUCTO modulado** ⟹ centrado **multiplicativo**;
  mi cadena usa `PAP` ⟹ **aditivo**. Difieren en `−4·ε⊗ε` (rango 1, norma `4m·var(ε)`), que el
  doble centrado **no quita**, y contra el piso `2√m` **cruzan en `m = 1/(4var²) ≈ 4400`**.
  **Medido** (`mult2`, host multiplicativo sin clipeo, `q ∈ [0,245,0,845]`): `doble/m` va
  `3,844 · 3,812 · 3,873 · 4,106 · **5,576**` en `m = 256..4096` —plano hasta `2048` y **creciendo a
  `4096`, justo donde el cruce predicho lo pone**— mientras `producto/m` queda **plano en `3,81`**
  (`δ = −0,002`). ⟹ **el doble centrado FALLA y el de (RAM) es el correcto.**
  ⚠⚠ **Trampa del `m` chico, SEXTA vez, y con la secuencia completa dicha**: predije el fallo; el
  primer test *pareció* confirmarlo pero estaba **confundido por mi propia construcción** (el host
  multiplicativo obvio tiene `q` hasta `1,125` y al clipear **planta un casi-clique** en el `6 %`
  superior ⟹ `ω ≈ 0,06m`, fuera de clase); el segundo *pareció* refutarlo (plano a `m ≤ 2048`);
  y recién **derivando el punto de cruce** y midiendo ahí se confirmó. **Sin la derivación, el
  «plano» habría cerrado el asunto en falso.**
  ⟹ **Consecuencia**: la **estructura** de la cadena sobrevive (Markov + `tr(X⁴) ≤ λ²‖X‖_F²`), pero
  hay que **reescribir la identidad de `R1_casigem_doble` §2** —`ρ̂ = (4/m)[codeg − deg·deg/m −
  (D_u+D_v)/m + V/m]`, que es la convención **aditiva**— sobre el residuo de **producto**, y
  verificar la constante de nuevo. ★ Lo bueno: el empalme deja de ser incógnita — `tr(X⁴) ≤ λ²m²`
  **es** el lema que hace falta, sobre **su** `X`; falta reescribir una identidad, no hallar un lema.
  ⚠ `mult2` es **plausiblemente** en clase (mismo género que `aks`) pero **sin `hom` certificado**:
  la VM está caída (`ReadOnlyDisabledSubscription`).
- **★★ LA CADENA DE CASI-GEMELOS, REESCRITA EN LA CONVENCIÓN DE (RAM) (19/08)** —
  `R1_casigem_producto_2026-08-19.md`. Cierra el pendiente que `R1_empalme_producto` abrió.
  ★ **El objeto resulta ser conocido**: con `Q_{uv} = 1 − 2deg_u deg_v/(2|E|)`,
  `Y = M − Q = −2[A − dd^T/(2|E|)]` ⟹ **el centrado por producto ES la matriz de MODULARIDAD**.
  **Identidad nueva, verificada a `2,41e−15`** (precisión de máquina, 7 hosts × 3 tamaños): con
  `s_u = Σ_{w∈N(u)}deg_w` y `S₂ = Σ_w deg_w²`,
  `(X_c²)_{uv} = codeg − (deg_v s_u + deg_u s_v)/(2|E|) + deg_u deg_v S₂/(2|E|)²`, y
  `ρ̌ = 4(X_c²)_{uv}/m`. La cadena mantiene la estructura (`Markov + tr(X_c⁴) ≤ λ_c²‖X_c‖_F²`) y
  **vale 21/21**, con dientes (`umbral`/`2cliques` crecen como `m`) y `explotado` admitido
  (`3,1–3,3·m` con `m` casi-gemelos reales).
  ⟹ **el empalme con B.1/B.2 de (RAM) queda HECHO**: mismo objeto, misma convención.
  ⚠ A `m ≤ 1024` las dos convenciones dan lo **mismo** en los hosts en clase (`0,961` vs `0,961`;
  `0,970` vs `0,968`) — coherente, porque divergen recién a `m ≥ 4096`. ★ Y una salvedad no
  esperada: para `umbral` la de **producto es 2,3× PEOR** que la aditiva ⟹ **ninguna domina**: la
  de producto gana contra estructura multiplicativa y pierde contra umbral (las dos fuera de clase).
  ⚠ Sin poder para la versión fina (`#cerca = 0` en clase), y `B_spec` sigue **Medida no Probada**,
  ahora sobre `X_c`.
- **⚠⚠⚠ RETIRADO EL 21/08 POR EL GATE B — `B_spec` global NO está refutada en clase**
  (`GATE_paperB_2026-08-21.md` §1a). Dos hallazgos independientes tumban el contraejemplo:
  (i) **BUG de código propio**: `R1_deloc.py comunidades(m,[0.75])` tomaba `k=1` ⟹ el host
  llamado `2com` era un **`G(m,0.75)` HOMOGÉNEO** (verificado; corregido); (ii) el `2com`
  bien construido está **FUERA de clase con certificado** (testigo CP-SAT: clique de 26
  verificado a mano contra el cap `2,5log₂1024 = 25`; primer momento `ω ≈ 43` en el bloque
  denso). Y con `p_in` dentro del cap de densidad (`2^{−2/C} = 0,574`) la modularidad da
  `κ = 0,044/0,031/0,024` a `m = 512/1024/2048` — **muy por debajo del escape `0,237`** y
  decreciendo. ⟹ **la cadena de casi-gemelos vuelve a colgar de UNA hipótesis (`B_spec`,
  Medida) en vez de tres**; deflación y deslocalización quedan como robustez, no necesidad.
  ⚠ No prueba `B_spec` en clase: dice que su refutación no valía. Lo que sigue abajo queda
  como registro histórico de esa refutación retirada.
- **⚠⚠⚠ `B_spec` GLOBAL ES FALSA DENTRO DE LA CLASE — y la reparación es DEFLACIÓN = el F.1 de
  (RAM) (19/08)** — `R1_bspec_falsa_en_clase_2026-08-19.md`. Al ver el centrado de (RAM) como
  **modularidad** apareció el contraejemplo: **`2com`** (mitad con densidad interna `¾`, resto `½`)
  es `C`-Ramsey (`hom_greedy = 21` contra `2log₂m = 22` a `m=2048`; todo aleatorio con densidades
  constantes) y su modularidad tiene **autovalor `Θ(m)`**: `E[A]` es rango 2 y `ddᵗ/2|E|` sólo
  cancela UNA dirección ⟹ residuo `±1/18` de rango 1 ⟹ `λ = m/18`. Medido:
  `λ/m = 0,0691 → 0,0572` hacia `1/18 = 0,0556` ✓. ⟹ **la hipótesis de la que `(P-3)` cuantitativo
  colgaba es falsa como estaba enunciada** (su cota se vacía sobre un host con CERO casi-gemelos).
  ✅ **Pero NO mata a (CASI-GEMELOS), y la reparación está medida**: el rango bajo infla el
  **espectro**, no las **entradas** (`ρ̌ ≈ 4λ²/(324m·...) ≈ 0,012 ≪ 1`) — los gemelos viven en
  entradas. **DEFLACIÓN**: quitar los top-`r` autovectores (`r = O(polylog)`). Medido con `r=8`:
  `2com`/`4com` bajan al nivel de `gnp` (`0,84–0,93`) y **`explotado` RETIENE `ρ̃_max = 0,98/0,99`**
  — los gemelos sobreviven porque entrada-concentrado ⊥ espectro-concentrado.
  ★★ **El enunciado corregido ES el Lema F.1 de (RAM)** («el espectro dañino es SIEMPRE de rango
  `O(log³m)`»), reencontrado desde R1 con contenido nuevo: el rango bajo **es** la estructura de
  comunidades que un `C`-Ramsey puede tener sin subir su `hom`.
  ⟹ `(P-3)` cuant. ⟸ **(B_spec-defl)** + **deslocalización del top-r** (hipótesis NUEVA: un
  autovector localizado rompería el aporte por entrada) + `p₀`. **Dos hipótesis donde había una,
  pero sin contraejemplo obvio y coincidiendo con lo que (RAM) ya usa.**
  ⚠ `hom` de `2com` sin certificar (VM caída) y el segundo momento sin deflactar **parece sano a
  `m ≤ 1024`** (`1,07`) porque `16c⁴m` recién domina a `m` grande — el contraejemplo se estableció
  por el AUTOVALOR, no por el segundo momento. Trampa del `m` chico, y van siete.
- **★★★ LA DUALIDAD DE MOMENTOS: momento y nivel son la MISMA escalera (19/08)** —
  `R1_dualidad_tensor_2026-08-19.md`. Tres lemas Probados, verificados con error **exactamente 0**
  (int64): **Lema D (dualidad)** `Σ_{i⃗}T_j^p = Σ_{v⃗}T_p^j` (3 líneas; el caso (3,2) es la
  identidad ya verificada, el (3,4) es nuevo: `ΣT₃⁴ = Σ T₄³`); **Lema C (coincidencias)**
  `ΣT₃⁴ = (3m−2)m⁴ + (6m−8)(ΣT₃²−m⁴) + D` con `D = 24Σ_{|W|=4}(mf_W)³` CON SIGNO ⟹ todo lo que
  no es `D` es maquinaria `j=2` (`|Σ'ρ³| ≤ Σ'ρ² ≤ σ_max²`) ⟹ **(M4-j3) ⟺ Σ_{|W|=4}f_W³ =
  O(m²polylog), de UN SOLO LADO** (`ΣT₃⁴ ≥ 0` regala el otro); **Lema S (Schur nivel 2)**
  `σ_max(H)² ≤ m·σ_max(M)²` — la `B_spec` de los productos de Hadamard de pares sale GRATIS de la
  de filas (cociente medido `0,17–0,58`).
  ★★ **DIENTES**: el 100,0 % de la inflación de los `j3_*` vive en `D` (matricial `2,97–3,02` =
  `gnp`); la predicción prefijada de `explotado` (matricial `8,97`, gemelos = visibles a `j=2`)
  acertó a tres cifras (`8,964`); `advb_p5000` da `D = 249` (el objeto más tensorial del repo);
  `2com` es mayormente matricial (`4,0` vs `D = 1,1`) — comunidades = espectro, como debía.
  ⚠⚠ **La versión con VALOR ABSOLUTO del blanco es FALSA hasta en `gnp`**: `Σ|f|³ = Θ(m^{5/2})`
  (medido `0,066m^{5/2}` = exacto el gaussiano `E|N|³/24`); `gnp` cancela `1400×` con signo y los
  adversariales NO cancelan (`0,91`) y SATURAN el blanco en `2,6m²` = la ley `64m^{j−2}/j!` de
  `R1_j4_refuta` leída acá (`64/4! = 2,67`) ⟹ el abierto es de **anti-alineación** (masa `f>0` =
  casi-dependencia F₂ de 4 filas del lado alineado), género (CASI-GEMELOS) pero en `j=4`.
  ⚠ Y la dualidad ENTIERRA «subir el momento»: `M(j,p) = M(p,j)` ⟹ Markov con momentos más altos
  recorre la jerarquía, no la esquiva — es la versión teorema del «cada nivel un factor `m` peor».
  Las herramientas `j=2` en nivel 2 topan en `m^{1/2}–m` de pérdida (la MISMA pared de las cuatro
  rutas de (P-2)). **(M4-j3) sigue Abierto** — aislado, reducido y con el peso correcto.
- **★★★ LA DESLOCALIZACIÓN DEL TOP-r, CUANTIFICADA: lo que queda es DENSIDAD (19/08)** —
  `R1_deloc_cuantificada_2026-08-19.md`. La hipótesis nueva de `B_spec-defl` cambia de especie:
  **Lema E1 (Probado)** `λ²v(u)² ≤ (B²)_{uu} ≤ m` ⟹ localización en `O(1)` coordenadas
  IMPOSIBLE para `λ ≫ √m`; **Lema E2 (Probado)** con la cadena partida en θ, para
  `λ ≤ m^{3/4}` **no hace falta ninguna hipótesis** (Chebyshev por autovector, `O(m·polylog)`
  pares escondibles); y en la ventana macroscópica el escape pide `κ = λ/m ≥ 0,237`, que el
  **cap de densidad de la clase** excluye para bloques aleatorios: grid exhaustivo de dos
  bloques bajo `p ∈ [1−2^{−2/C}, 2^{−2/C}]` da `κ_max = 0,074` a `C=2,5` (**margen 3,2×**) y
  la ventana **degenera a `{½}`** a `C=2`. ⟹ queda ABIERTO sólo el cap **worst-case**:
  ¿existe grafo de densidad lejos de `½` sobre `Θ(m)` vértices con `hom ≤ 2,5log₂m`? —
  **Erdős–Szemerédi cuantitativa / biased-Ramsey = el género K(q)/GNNW que (RAM) ya maneja.**
  ⚠⚠ Dos criterios prefijados FALLARON y están declarados: (V-4) usé el cap del greedy
  (pierde un factor 2 — el bueno es `2^{−2/C}`) y predije la esquina equivocada (el máximo
  está en ANTI-comunidad: bloques ralos + cruce denso, no en la comunidad densa); (V-2) pedía
  flags = 0 y el presupuesto real es `O(m·polylog)` (los `j3`/`advb`/`B_adv` dan `0,07m–11,7m`,
  dentro). ★ La esquina del cap débil (`bip_cap` 0,242/0,758) está **FUERA de clase con
  certificado**: testigo CP-SAT `α ≥ 26 > 25 = 2,5log₂m`, verificado a mano — **y el greedy
  mintió por QUINTA vez** (`hom_greedy = 20`, «dentro»). Diente: `2cliques` flaggea los
  `C(m,2)` pares (poder ✓); `explotado` flaggea exactamente sus 6 gemelos reales.
- **★★★ LA GRIETA DE P–R TIENE SU PRIMER INSTRUMENTO: EL ENSAMBLE POR BLOQUES (19/08)** —
  `R1_PR_bloques_2026-08-19.md`. Arquitectura nueva que **ningún certificado de entierro
  cubre** (auditados los cinco, uno por uno): `S = B₁∪…∪B_L` con bloques de `b = c·log₂n`
  (la escala natural de P–R), donde **por vértice se prescribe UNA SUMA** (`deg_B(u) =
  r − c(u)`, el grado interno que compensa los cross-degrees), **nunca un patrón en bits**
  — y el pinch de `R1_PR_secuencial` es exclusivamente de bits. Los cross se concentran
  (`±√(y·polylog) ≪ b` en la banda `y = ω·log n`) y se dirigen eligiendo entre bloques
  candidatos (steering tipo Spencer/Steinitz).
  ★★ **La primitiva, medida con dientes: 100/100** — el problema del bloque es feasible
  10/10 (`b = 10, 12`) en `gnp`, `aks` **y los tres adversariales en clase** (`j3`, `advb`,
  `B_adv` — los que inflan el tensor `21×` no la tocan), con testigo verificado a mano; y el
  **control negativo** (patrón en bits sobre el mismo `P`) da `0/10` en los cinco: la
  diferencia bits/sumas hecha experimento. CP-SAT local.
  ⟹ **reemplaza el ingrediente `(A)` (el abierto duro) por (N2) steering de discrepancia +
  (N3) endgame por switchings con `k = polylog`** — la dificultad cambia de la pared LLT a
  paredes de género clásico. ⚠ **Esquema, no prueba**: (N2) y (N3) Abiertos; la simultaneidad
  (los bloques nuevos cambian los `c(u)` viejos) es el riesgo y el steering existe para eso.
  **Próximo experimento decisivo y barato: la RIQUEZA de la nube de candidatos** (§6 de la
  nota) — si la nube es degenerada en algún host en clase, la arquitectura muere rápido.
  ⚠ Devueltos con razón escrita: el bridge de Doob (re-deriva el LLT ⟹ cae en `(A)`) y
  Farkas/LP (re-aterriza en switchings). No re-inventarlos.
- **★★ CONTABILIDAD + PIPELINE DEL ENSAMBLE, CORRIDOS (19–20/08)** —
  `R1_PR_contabilidad_2026-08-19.md` y `R1_PR_pipeline_2026-08-20.md`. La contabilidad
  (Derivada): el equilibrio del steering da error `Θ(√ω)` **independiente de `m`**
  (`Φ* = n²σ₁²/8lnN`), el endgame cuesta `½ln b`/vértice contra presupuesto `ln m` ⟹ **los
  exponentes cierran con margen `log m/log log m`** y ventana hasta `y = o(log²m)`.
  Vida-o-muerte: la VARIANZA de la nube. **Medido: la nube pasa** (60+ bloques/pasado,
  steerabilidad 1,00, `gnp` Y `j3` certificado) y el **steering acierta la predicción
  prefijada** (spread 5 contra 7 del control, banda predicha 4–6). El cierre exacto a `φ=0`
  topa en `φ = 2–4` a `y=24` (`c=3`) = **la pared `c_k` conocida** (`c=3 ⟹ k=7`, enumeración
  topa en 4); control de instrumento: CP-SAT no encuentra NI un regular de 36 libre en 550 s
  (peor caso del ILP, regla vieja). ⟹ la arquitectura entrega conjuntos dirigidos en
  `spread 2` en la puerta del switching; **lo que falta es lo que siempre faltó: (B)**.
  ⚠ A `m=256` la banda está casi vacía (`1,3√256 = 20,8` vs `hom ≈ 17–20`): la validación
  asintótica pide `m ≥ 1024` (VM caída).
- **★★ HALLAZGO DE MAPA (20/08): la REDUCCIÓN POR RETENCIÓN estaba viva y FUERA del mapa**
  desde el 08/08 — (RAM) la desplazó sin entierro; no estaba ni en `MAPA.md` ni en
  `PARA_EL_QUE_SIGA.md`. **Restaurada** (MAPA §3). Lo que es *(forma corregida por el
  GATE del 20/08)*: **#82 ⟸ un paso `(ρ,θ)` con constantes UNIFORMES y `p > 1`, MÁS el
  endgame `γ > 0` en spread ≤ 1** — dos hipótesis: el endgame es condición, no decorado
  (sin él la cadena da `c·log n`, no #82), y la cuantificación uniforme es obligatoria
  (con el existencial adentro la hipótesis es VACUA — bloqueante del gate, confirmado).
  Probado como implicación; NO capeada. Retención de un halving **medida adversarialmente
  en `r = 0,70–0,75`** (pendiente `p ≈ 1,9`; daría `f ≳ n^{0,32}` CON `γ = 2/3`).
  ⚠ El techo es CONDICIONAL: `r ≤ 2^{−1+1/(2γ)}` (`γ=2/3` ⟹ `0,841`; `γ=½` ⟹ SIN techo)
  y **el soporte de `γ = 2/3` es débil**: caso duro certificado sólo a `m ≤ 28` con
  `F = ⌊m/2⌋` exacto (no separa exponentes), pendiente adversarial de 3 puntos `0,536`
  ≈ `√m`. ⚠ La serie asienta en `¾` = la aritmética del borrado dirigido — en TENSIÓN
  con `2^{−1/2}` como asintótico (cuál es `r*`: abierto). Conexión nueva: es un problema
  de SELECCIÓN-DISCREPANCIA — el género del steering de bloques.
  ★★ **Su primer experimento decisivo SE CORRIÓ el 20/08 y SOBREVIVE**
  (`retencion_paso_2026-08-20.md`): retención adversarial `0,750` a `m = 32` y `36` —
  serie `0,70/0,71/0,75/0,75/0,75`, margen `50 %` sobre el umbral (⚠ asienta en `¾`, no
  en `2^{−1/2}` — la tensión de arriba). El `0,750` de `m=36` quedó **CONVERGIDO**
  (resume: 400 pasos más desde el mejor grafo, cero mejoras). Salvedades (ampliadas por
  el gate): sin control de poder formal, `m` chico, `m=32` con 300 pasos (serie no
  homogénea), semilla ÚNICA por tamaño, y el «650 totales» con el prefijo `250+`
  hardcodeado en el resume (procedencia no verificable desde artefactos). Y la nota entierra con medición las rutas LINEALES del
  paso `(ρ,θ)` (random da `p = 1` exacto; el tilt lineal se CANCELA: assortatividad `≈ 0`
  en `gnp` Y `aks`) ⟹ **el contenido del paso es SELECCIÓN CUADRÁTICA**.
  Falta: `F` adversarial sobre spread 1 a más `m`.
- **★★★ LOS DOS MECANISMOS DE LA SELECCIÓN CUADRÁTICA, MEDIDOS — y las dos constantes
  DERIVADAS (20/08)** — `seleccion_cuadratica_2026-08-20.md`. **(1) BANDA** (perfiles
  suaves): `S` = banda central por rango de grado, retención `β` ⟹ `θ ≈ β²` —
  **pendiente 2, medida en los DOS hosts aditivos**: a `β = 0,71`, `θ = 0,484/0,495` en
  `aks`/`dm12` (¡la escalera enemiga!), contra `0,70–0,77` del control aleatorio.
  ⚠ *(gate 20/08)*: la fila `gnp` NO es diente (ancho de banda real `0,292·s`, el `0,496`
  es fluctuación residual — coincidencia numérica con `β²`), y el factor `β` del lado `v`
  sólo está verificado en kernels ADITIVOS; la banda p=2 para graphons ya estaba probada
  en `teorema_pendiente` §3.1 (citar). Y `θ = ½ ⟺ β = 2^{−1/2}` — ⚠ en TENSIÓN con el
  `¾` del borrado como asintótico del recocido (cuál es `r*`: abierto). **(2) BORRADO
  DIRIGIDO** (atómicos): borrar `m/4` de adentro del bloque denso de `2com` halvea el gap
  de medias EXACTO (`128 → 65` medido) con retención `¾` ⟹ **el piso adversarial `0,75`
  es la aritmética de este mecanismo** — el recocido encontró su extremal. La fluctuación
  no se borra sola (spread total `0,63`): ese es el paso de DISCREPANCIA VECTORIAL
  (Banaszczyk sobre el residuo `X` de `B_spec-defl`, filas `‖X_u‖ ≤ σ_max`).
  ⟹ **Fase 1 ensamblada (Esquema)**: WLOG C-Ramsey ⟹ rank-bajo + espectral ⟹ dicotomía
  suave/atómico ⟹ paso `(ρ,θ)` con `p ≈ 2–2,4` para `s ≥ √m·polylog`; la Fase 2 es el
  endgame `1,4·m^{2/3}` ya medido robusto. Abiertos: atómico general (⟸ ventana de
  densidad de la clase — la MISMA pieza de siempre), Banaszczyk formal con masa fija,
  y `B_spec-defl` (Medida). `codigo/seleccion_cuadratica.py`.
- **★★ LA VENTANA DE DENSIDAD, MEDIDA ADVERSARIALMENTE: NO SE APLANA (20/08)** —
  `ventana_densidad_2026-08-20.md`. La pieza compartida por los tres consumidores, atacada
  con recocido de `min-hom` EXACTO (CP-SAT, sólo óptimos) a densidad fija, `m = 64`.
  ⚠ La v1 (swaps ciegos) NO tenía poder y el criterio prefijado (D-1) la mató sin leerse;
  ✅ la v2 (movimientos dirigidos a testigos: borrar arista del clique máximo + agregar
  dentro del independiente máximo) baja `q=½` a `hom = 6` ≈ mínimo Ramsey (poder ✓).
  **La curva: `6 / 9 / 12 / 17` en `q = 0,5/0,65/0,75/0,85`** — el adversario afeita `~2`
  puntos ADITIVOS uniformes y **no puede aplanar** (ratio `0,75/0,5 = 2,00 ≥ 1,8`,
  monotonía ✓). ⚠ Salvedades: son cotas SUPERIORES de `min-hom` (testigos certificados);
  y la ventana es BLANDA a `m` chico (el afeite `2 = 0,33·log₂64` mete densidad `¾` en la
  clase `C=2,5` a este tamaño — la evidencia fuerte es la FORMA aditiva, la confirmación
  cuantitativa pide `m ≥ 256` UNSAT = VM). ⚠ **La dicotomía greedy elemental NO alcanza**
  para el lema (tope `¼·log₂s`, declarado): el lema afilado es **leer las curvas
  `K(q)`/GNNW de (RAM) al revés** — empalme con maquinaria propia, Abierto con dueño.
- **⚠⚠ EL K(q)-AL-REVÉS, HECHO — Y «ERA ESCRITURA» RESULTÓ FALSO OTRA VEZ (20/08)** —
  `ventana_Kq_alreves_2026-08-20.md`. Al ir a escribir el lema: la curva `K` probada del
  repo **topa en `0,75`** (evaluada; la mejora `p→1` pendiente daría `1,04`) ⟹ leída al
  revés es **VACÍA para `C_R ≥ 0,76`** — sirve del lado (RAM) (`C ≈ ½+δ`), no del lado R1
  (`C_R = 2,5`). ✅ Lo que SÍ quedó **Probado**: la ventana débil con constantes, vía
  Erdős–Szemerédi explícito (**Liu 2026, arXiv:2602.03865**, `c = 0,01`):
  `q̄₀(C_R=2,5) ≈ 3,5·10⁻⁴` — constante, cierra lo cualitativo (primera ventana con
  constantes del repo). ⚠⚠ Pero los consumidores piden `q̄₀ ≈ 0,26–0,43` y **ni la
  constante optimista `c_ES = 1` llega** (`0,14`): en densidad moderada la mejor cota
  inferior probada de `hom` es `≤ 1·log₂m` contra el random `2log₂m/log₂(1/q̄)` — **la
  ventana FUERTE es equivalente-en-dificultad a mejorar las tasas biased-Ramsey** (la
  barrera ½-vs-2, abierta desde 1947). ⟹ pasa a **HIPÓTESIS de host** (Medida por la
  curva adversarial de `ventana_densidad`, no Probada), misma categoría que `B_spec-defl`,
  exógena y compartida como `δ*` lo era para (RAM); cualquier mejora biased-Ramsey
  transfiere directo a los tres consumidores. Segunda lección «es escritura»-es-una-
  afirmación en dos días (la primera: `R1_A_no_es_elemental`).
- **★★ EL PASO SUAVE (20/08) — ⚠ DEGRADADO A ESQUEMA POR EL GATE** —
  `paso_suave_teorema_2026-08-20.md`. **Lema SEL** (selección balanceada con masa fija):
  Banaszczyk 1998 + LSV + masa — Probado módulo clásicos, **con enunciado corregido**:
  `D = C₀·max(σ,1)·√log m` (con `σ` chico el original era falso) y la hipótesis
  `|X_uv| ≤ 1` explícita. **El «Teorema» del paso suave NO entrega `O(σ√log m)`**
  (bloqueante confirmado): omite dos términos `Θ(σ√m)` — la coordenada de `(X𝟙)_u` en la
  conversión banda→`g`, y el rango de `f_u(B)` que SEL no toca. Reparaciones
  identificadas: `M` = ajuste aditivo por grados (⟹ `X𝟙 = 0` mata el primero) +
  deslocalización de sumas parciales (género `R1_deloc`) para el segundo. ⚠ Y
  `p = log(1/ρβ²)/log(1/ρβ) < 2` ESTRICTO (el «> 2 eligiendo ρ» era falso); el proxy
  medido `2,46` rinde MÁS que banda+SEL ⟹ explota otra cosa. ★ La banda p=2 para
  graphons Lipschitz ya estaba PROBADA en `teorema_pendiente_2026-08-07.md` §3.1 —
  citar, no re-derivar; lo genuinamente nuevo (no-graphon vía `σ_max`) es lo que quedó
  en Esquema.
- **★★★ KSSS TRANSPORTA — corrección de alcance de `R1_LLT_no_transporta` (20/08)** —
  `KSSS_transporta_2026-08-20.md`. El paper de Erdős–McKay (Kwan–Sah–Sauermann–Sawhney,
  arXiv:2208.02874) **no estaba en el chequeo del 17/08 y trabaja en EL espacio de R1**:
  grafo C-Ramsey FIJO, subconjunto de vértices aleatorio. **Thm 1.2: cota inferior PUNTUAL**
  `Pr[e(G[U])=x] ≥ κn^{−3/2}` en el bulk — el teorema local de un lado EXISTE probado para el
  escalar a escala `Θ(n)`. **Seis correspondencias estructurales** con lo que R1 construyó
  independiente: buckets de grados = clases de patrón · rango robusto de Ramsey (su Lemma
  10.1) = `B_spec-defl` · CW cuadrático con excepción rango ≤ 2 (Thm 1.6) = la degeneración
  de los Lemas 9/10 (¡rank 2 ⟺ 2cliques/bipartito!) · **switchings promediados por momentos
  (§1.2.4) = `R1_switch_matriz`** · two-scale/spike = mod 4 · su contraejemplo tamaño-fijo
  `G(n,¼)⊔G(n,¾)` = `2com`. ⟹ la arquitectura de R1 tiene template PROBADO en el escalar.
  Gaps: dimensión (escalar → vector) y escala (`Θ(n) → ω(log n)`). **Accionable #1: leer su
  §10 (rango robusto con partición) contra `B_spec-defl` — puede subirla de Medida a Probada.**
  Y citar KSSS en toda salida escrita de la línea.
  ⚠ **§10 LEÍDA EL MISMO DÍA — la expectativa era FALSA y queda declarada**
  (`KSSS_s10_2026-08-20.md`): la Lemma 10.1 es la dirección OPUESTA (cola de σ GRANDE =
  anti-estructura; `B_spec-defl` pide tope CHICO = pseudoaleatoriedad) ⟹ **`B_spec-defl`
  sigue Medida, sin atajo externo — EL condicional de la línea**. Lo que la §10 SÍ regala:
  (i) **anti-degeneración ROBUSTA Probada** (10.1 con `r=2` + 10.4: un C-Ramsey está
  `Ω(m²)`-lejos en edición de los degenerados de los Lemas 9/10); (ii) una **arquitectura
  de 4 pasos para (M4-j3)** (violación ⟹ colisiones de XORs de pares en bolas de Hamming ⟹
  [ESLABÓN ABIERTO: colisiones→estructura en régimen de energía RALA, `m²h` de `m³`, BSG
  clásico no aplica — Ruzsa en bolas] ⟹ Prop 10.2+10.4 ⟹ contradice 10.1); los `j3_*`
  saturan exactamente el nivel `h = O(1)` permitido ✓. (iii) segunda fuente de la ventana
  débil (su Thm 4.1 = ES).
