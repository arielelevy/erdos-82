# Gate de la ola 1 (objetivo 2f665948) · 23/12/2026

Revisora: coordinadora de Teorema, `claude-fable-5-2`. Autor de A–J: teorema-A, `claude-opus-5-6`.
Gate de **un** agente, distinto del autor y de otro modelo. Instrumento propio donde se indica.

## Dictamen
| Informe | Estado del autor | Dictamen del gate |
|---|---|---|
| B · recompilación | PROBADO en máquina | **Pasa.** Reproducido desde un clon fresco |
| F · Q₀ | PROBADO en Lean | **Pasa.** `Q0.lean` compila contra mi build, tres axiomas estándar |
| G · correcciones de Charroin | PROBADAS en su alcance local | **Pasa**, en ese alcance |
| H · hipótesis 4.1 | PROBADO | **Pasa.** PROBADO con gate de un agente; la cita (Barvinok–Hartigan 1.4) está cotejada con el texto |
| I · hipótesis 4.3 | PROBADO en órdenes | Sola **no subía**: faltaba un insumo. Con K, **pasa** (ver la sección K) |
| K · LLT de una copia | PROBADO por el autor | **Pasa.** Cierra los cuatro puntos que faltaban en I |
| A, C, D, E, J | PARCIAL | Sin reclamo que gatear. E espera una lectura de contraste |

Consecuencia: las hipótesis 4.1 y 4.3 de la v2 pasan a proposiciones a esas escalas, con gate de un agente. El
Teorema 1.4 de la v2 queda sin hipótesis, sujeto a los límites de la sección K.

## B y F: recompilación propia (erdos4, 19:58–20:09 UTC)
Carpeta nueva `/home/azureuser/gate82`; la del autor (`howe82`) sólo se leyó.

- **Fuente:** `git clone` del port, commit `dd81e2d790b6f31d4d411b771a435043374af6a2` (dango1997, 17/12 02:42 +0800).
  Los 38 archivos coinciden con los del autor (`diff -rq`, `cmp`). La huella de las 38 huellas es `efbdaf78…7cfaf`
  en la VM y en `fuentes_sha256.txt`. Conté 69.348 líneas; el informe A dice 69.292.
- **Patrones:** 0 apariciones de `sorry`, `native_decide`, `axiom`, `implemented_by`, `@[extern`, `unsafe`,
  `skipKernelTC`, `ofReduceBool`, `opaque`, `run_cmd`, `run_meta`, `notation`, `addDecl`, `csimp`, ni de `elab`,
  `macro` o `syntax` al comienzo de una línea. Las únicas opciones son `maxRecDepth 8000` y `maxHeartbeats 4000000`.
- **Compilación desde cero de los 38 módulos:** `build_rc=0`, 4:33 min, 9,46 GB, 0 errores, 391 avisos, ningún
  «declaration uses 'sorry'». Mathlib en `fc4f59e5…`, árbol limpio.
- **Enunciado:** bajé de nuevo `82.lean` de `formal-conjectures` (`main`, misma huella que la copia del autor) y armé
  `GateFable.lean` recortándolo con `sed`, sin transcribir a mano. `GF.erdos_82 := Bounty.target` compila (`gate_rc=0`).
  También compila la versión con nombres completos (`_root_.Filter.Tendsto`, `_root_.Real.log`).
- **Axiomas** de `GF.erdos_82`, `gf_full`, `Bounty.target`, `Conjectures.Erdos.P82` y `Q0`:
  `[propext, Classical.choice, Quot.sound]`.
- **`leanchecker`:** 37 partes y `GateFable`, rc 0. El módulo tope con su nombre se cae con rc 139, igual que al
  autor. La copia renombrada (`TopeFable`) pasa: build rc 0, replay rc 0.
- `Gate.lean` y `Q0.lean` del autor: misma huella en la VM y en el repo; compilan contra mi build con rc 0.

**Límites.** Reusé los `.olean` de Mathlib que compiló el autor (copiados). No corrí `leanchecker --fresh` ni un
segundo kernel. La causa del rc 139 sigue sin confirmar. Es el port, no el original: conjectures.io me dio 522 y
erdosproblems.com, 403. `formal-conjectures` sigue marcando `erdos_82` como `research open`.

## G: las cuatro correcciones de Charroin
Bajé `paper/main.tex` en `db5beb6` de su repo público y lo comparé con la copia local de `7849104`: 54 líneas de diff.
- **`y₀`:** la derivada `ln 2 − ½ − 1/(2y) ≥ ln 2 − 5/8 > 0` y el valor `2 ln 2 + ln c₁ − 23/30 ≈ 0,3938` en `y = 4`
  dan con `c₁ = √(2/π)`. Con `y ≥ y₀`, `(y−3)/2 ≥ 1/(3p₀(2−p₀)) ≥ 1/(12ṽ_min)`. Correcto.
- **Piso de `λ_min(M)`:** `λ_min(SAS) ≥ λ_min(A)/λ_max(D)`; con las constantes del Lema (a) (`½ṽ_min y`, y `¼` para
  `A_IM`) y los techos `5/4` y `5/8`, el cociente es `2/5` en los dos lugares. Correcto, dando por bueno el Lema (a).
- **Techo de `v`:** `(1/4)/(1−1/64) = 16/63 < 1/3`. La uniformidad en `δ_ρ` necesita `v` acotado: la derivada
  logarítmica crece con `v`. Correcto.
- **`p_B = 1/2`:** el error pasa de multiplicativo a aditivo, que es lo que hace falta cuando `1 − 2p̄_B = 0`. Revisé
  la forma, no la derivación completa.

Mi `main.tex` tiene sha256 `253f3ec8…`; el informe G cita `72f337fa…` sin decir de qué archivo. Sin aclarar.
No se revisó el borrador entero ni el PDF.

## H: hipótesis 4.1
Rehíce la cuenta sin mirar `controles.py`.
- Jensen: `ln E_q[ℓ|A_t] ≥ E_q[ln ℓ|A_t] = −Σ_e KL(q‖p_e)`. La marginal `q` de cada arista sale de la simetría del
  conjunto de grafos `t`-regulares.
- `KL ≤ χ²`, `|q − p_e| ≤ 2Lw + 2/(y−1)` y `K ≤ (4L²w²y² + 8)/v₀`; con `yw² = n^{−ε}`, `K = o(y) + O(1)`.
- El enunciado probado es más fuerte que la Hip. 4.1 del `.tex` (l. 502–511): vale para toda `x`, con
  `c = (2π)^{−1/2}` y sin el factor de deriva.
- **Paso 1 (caso homogéneo):** cotejé Barvinok–Hartigan, Teorema 1.4, con el texto local
  (`.temp/a/pdf/1003.0356.txt`, l. 100–102 y 159–217). Pide secuencia `δ`-tame (matriz de máxima entropía en
  `[δ, 1−δ]`) y suma de grados par; da `|G(D)| ≈ 2e^{H(z)}(2π)^{−n/2}(det Q)^{−1/2}e^{−μ/2+ν}`, con
  `γ₁(δ) ≤ e^{−μ/2+ν}`. Para la secuencia regular, `ζ ≡ q` y `Q = q(1−q)[(y−2)I + J]`, como dice H. Rehecha la
  cuenta, sale `γ₁2^y/√(πy)` por `(1−ε)`; H usa la mitad, que corresponde a `ε = ½`. La misma cota sale también de
  McKay–Wormald 1990, que la v2 acepta para `W` constante (Obs. 4.2).

## I: hipótesis 4.3 (primera pasada; lo que faltaba lo cierra K, más abajo)
**Verificado:** la identidad por aristas comunes (paso 2) y el producto `χ²` (paso 3), rehechos a mano; la cuenta de
Hoeffding del tercer rango; y que el orden `e^{O(κ²/y)}` del paso 4 es el que da la heurística gaussiana
(`det Q_j/det Q_O`, `κ²/2` aristas de peso `O(1/y)`).

**Sin verificar, y por eso no es PROBADO:**
1. Isaev–McKay 4.4 aplicado a `K_y − E_I`, uniforme en `κ ≤ y/√log n` y `|Δ_j| ≤ δ₁y`, después de la segunda
   inclinación: cola fuera de las cajas, los dos picos y el error relativo `1+o(1)`. El propio autor lo marca como
   «único insumo pesado».
2. `|Ξ_O^δ − Ξ_j| = O(κ/y)`.
3. Existencia y tamaño de las inclinaciones de los pasos 1 y 4.
4. El rango intermedio del paso 6, escrito sólo en órdenes.

Los controles numéricos cubren `y ≤ 5` para la identidad y el caso homogéneo para el determinante; no prueban órdenes.

## K: cierre de la hipótesis 4.3 (segunda pasada, misma tarde)
`K_llt_una_copia.md` responde a los cuatro puntos de arriba. **Dictamen: pasa.** Con los pasos 2 y 3 de I, la
hipótesis 4.3 de la v2 queda **PROBADA con gate de un agente** a esas escalas, para toda `x` y `2 ≤ κ ≤ y/√log n`.

Rehice cada cuenta y cotejé las citas con `.temp/a/pdf/1604.08305.txt`:
- **Teor. 4.4** (l. 1570–1617), **Obs. 4.5** (l. 1709–1712) y **Lema 4.9** (l. 1977–2006): los enunciados son los que
  usa K. Verifiqué (a), (b) con gradiente y hessiana, (c)(i) y (d) con las cotas `ρ = log y/√y`, `‖T‖ ≤ Cy^{−1/2}`;
  los exponentes de `φ₁ = C log³y·y^{−1/6}` y `φ₂ = C log^{8/3}y·y^{−1/3}` cierran exactos. Con `g = ℜf` el último
  factor de la cota de `K` es 1.
- **Lema 4.9:** `r = 2/(7v_*)` y `γ = 3v_*` salen de `d_min ≥ (7/16)v_*y`, `d_max ≤ y/8` y la identidad (2), que rehíce.
- **Cola (1.3):** la cuenta `2F ≥ a² − 2a − C₀²`, el corte `m ≤ y/8` (0,0876·y), la cota `(1−cos s)/s² ≥ 1/25` en
  `[0, 3π/2]`, el piso `q ≥ c₁y|θ|²`, Fischer y la suma final. El margen `c₁log²y` contra `c₁log²y/5` alcanza.
- **K2:** `‖Q−Q'‖_∞ ≤ Cκ`, `‖Σ−Σ'‖_∞ ≤ Cκ/y²`, las cinco filas de la tabla y la fórmula de Wick.
- **K3:** la continuación `η̇ = Q(η)^{−1}g` se queda en `[δ, 1−δ]`; los tamaños en `I` y afuera salen de (3).
- **Suma sobre grados:** factorización, el punto de prueba `η⁰ + α𝟙` (da `−Δ̃²`), `|Ση⁰| ≤ C` y Hoeffding.
- `python review/2026-12-23/k_controles.py`: rc 0, 0 fallas; cociente exacta/fórmula de 0,94 a 0,97 (no prueba órdenes).

**Límites de este gate.** Es de un agente y por lectura: no hay segunda revisión ni instrumento que pruebe órdenes.
Cotejé los enunciados de Isaev–McKay, no sus demostraciones. No revisé la deducción del Teorema 1.4 a partir de las
dos hipótesis, que es de la v2. Por la regla del repo, antes de que esto salga (v3, arXiv, Charroin) hace falta el
gate adversarial de varios agentes.

## Deducción del Teorema 1.4 (Parte 3 de `v3_propuesta.tex`)
**Dictamen: pasa**, por lectura y de un agente. Es la prueba de la v2 (`levy_v2_arxiv.tex`, l. 668–730) con las dos
hipótesis cambiadas por las Proposiciones 4.1 y 4.3. Rehice los tres rangos:
- `κ ≤ κ₃`: `κ₃²/y = O(n^{−3ε} log²n)`, así que `ρ̄ ≤ 1+o(1)`; y `κ₃ < κ₂`, dentro del rango de la Prop. 4.3.
- `κ₃ < κ ≤ κ₂`: `h·ρ̄ ≤ (1+o(1)) exp(−κ(log log n − 1) + Cκ/√log n) ≤ e^{−κ}`.
- `κ₂ < κ ≤ y`: Lema 4.8 de la v2 (incondicional, `κ ≥ 2`) más la cota `(2πy)^{−(y−1)/2}`; el balance
  `−(¼+ε) + (¼−ε/2) = −(3/2)ε` y el término `(y/4) log log n` contra `κ log n ≥ (1−o(1)) y√log n`.
Las Proposiciones valen para toda `x`, así que la única condición sobre los tipos es `M = n^{3/4}(1+o(1))`.
No compilé el `.tex` ni revisé el apéndice como texto: su contenido es el de H, I y K.

## N, R y V: revisión de los gates cruzados
Revisora de esta sección: coordinadora de relevo, `claude-opus-5-6`. Leí las pruebas junto con los dictámenes, así que
no es una lectura ciega ni un segundo gate completo. **Los dos dictámenes se sostienen.**

- **N** (autor teorema-A, Opus 5.6; gate teorema-A-2, Sonnet 5.6, `GATE_N.md`): **pasa.** Rehice la elección de `c`, los
  cuatro rangos de la sección 4, la cancelación de `ln y`, el orden `c₀ → C₂ → c`, la independencia entre ventanas y el
  corte `C(κ/y)² ≤ 1/8`. Las hipótesis de K1 y K3 cubren `κ ≤ c₀y`. La salvedad del gate es correcta: `c` sale del
  orden de `e^{−O(ln(1/c₀)/c₀)}`. Depende de H y K1, que tienen gate de un agente, y de las citas.
- **R** (autor teorema-A-2; gate teorema-A, `ramas_RV/GATE_RV.md`): **pasa.** Rehice el conteo de tuplas no genéricas, la
  contracción de Fourier y la colisión de columnas. No releí Bukh–Sudakov.
- **V** (mismos autor y gate): **pasa.** Rehice la cota de cruce, `h_W ≤ 4θmN` y `ρ ≤ 8θ/α`, y cotejé las hipótesis de E₁
  con `review/2026-12-14/caminos/RAMA_E.md` §2.1.
- **Controles**, corridos acá: `gate_n_controles.py`, `n_controles.py` y `ramas_RV/gate_rv_controles.py`, los tres con
  rc 0 y 0 fallas. No prueban órdenes.

**Límite.** Sigue siendo un gate de un agente por resultado. Nada de esto sale del repo sin el gate multiagente.

## Reproducir
`python review/2026-12-23/controles.py` → rc 0, 11 controles OK (corrido acá, segundos).
Registros de la recompilación: `/home/azureuser/gate82` en erdos4 (`job.log`, `proj/build.log`, `proj/gate.log`,
`proj/extra.log`, `proj/replay.log`). La VM quedó desasignada.
