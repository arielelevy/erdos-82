# Erdős Problem #82 — cotas, reducciones y medición certificada

**El problema.** Sea `F(G) = max{|U| : G[U] es regular}` (mayor subgrafo *inducido* regular) y
`f(n) = min{F(G) : |V(G)| = n}`. Erdős, Fajtlowicz y Staton (~1980) conjeturaron
`f(n)/log n → ∞`. Abierto desde ~1980 (~46 años). La única cota inferior conocida es la
heredada de Ramsey vía `F ≥ max(ω,α)`: hoy `f(n) ≥ (0.5192−o(1))·log₂n`, por
`R(k,k) ≤ 3.8^{k+o(k)}` (Gupta–Ndiaye–Norin–Wei 2024, optimizando el breakthrough de
CGMS, Annals 2026). Y esa ruta tiene **techo estructural** `(2+o(1))·log₂n` (Erdős 1947):
ni una cota de Ramsey perfecta resuelve #82 — hace falta un mecanismo no-Ramsey. La
superior es `f(n) ≤ (√(2e)+o(1))·√n = 2.3316√n` — **Teorema A propio (Levy 2026,
[arXiv:2608.08169](https://arxiv.org/abs/2608.08169))**, que mejora la de Dyson–McKay
(4.257, y 2.424 en su v2 anunciada).
⚠ **2026-08-14: la prueba de v1 fue refutada por la crítica de Dyson–McKay (la cota `√(2e)`
es ahora teorema de ellos, su v3); la v2 propia reetiqueta todo (conjetura + teorema
condicional) — ver `documentos/correspondencia_DM_2026-08.md`.**
**Toda la dificultad está en la cota inferior.**

**¿Querés entender la técnica sin entrar en el detalle?** →
**[`LA_LOGICA_DE_RAM.md`](LA_LOGICA_DE_RAM.md)** — la lógica de (RAM) en prosa: por qué
Ramsey topa en `2·log₂n`, por qué hay que contar cocientes en vez de conteos, y cómo una
hipótesis se disuelve en una dicotomía.

Mapa de decisión vigente: **[`MAPA.md`](MAPA.md)**. Plan detallado: §15 de este archivo.

---

> [!TIP]
> ## 🏆 Los logros, en una pantalla
>
> | | logro | estado |
> |:--:|---|---|
> | 📄 | **Teorema A: `f(n) ≤ (√(2e)+o(1))·√n = 2.3316·√n`** — mejora la cota superior de Dyson–McKay (4.257; 2.424 en su v2) | ✅ **publicado**: [arXiv:2608.08169](https://arxiv.org/abs/2608.08169) (anunciado 2026-08-10), endorsement de McKay, anunciado en el foro |
> | 🎯 | **`F(G)` es UNA ecuación**: `G[S]` regular ⟺ `‖S‖·Σdeg² − (Σdeg)² = 0` — Cauchy–Schwarz apretado ⟹ `F` = mayor submatriz principal con `𝟙` de autovector | ✅ **probado** + 53.580 subconjuntos, 0 fallas |
> | 🧩 | **`F = M_{q*}` es identidad, no cota** — reformula #82 en lenguaje modular | ✅ **probado** + 34.584 grafos, 0 fallas |
> | 🏗️ | **Arquitectura (RAM)**: dicotomía completa para `f ≥ (½+δ)log₂n` con **mecanismo no-Ramsey**, `δ* = 0.0356` (sup en `γ`) sobre la vara GNNW `0.0193` | 🟡 **arquitectura cerrada; `δ*` cuelga de una ENVOLVENTE de Ramsey off-diagonal en `λ ∈ [2,3]`** (2026-08-13: el pedido es `R(k, 2.56k) ≤ 7.106^k`, **no** `R(k,3.6k) ≤ 9.304^k` — eso era el *techo*, no el binding; la diagonal tiene **+17.9 %** de holgura ⟹ no la abre). **`δ* = 0.0356`**, no 0.0249–0.0302: es una **curva en `γ`** y sólo se habían evaluado 3 puntos. (TD): **`Σ^{1/k}` medida sobre la curva y totalmente resuelta** — ver abajo |
> | 🔓 | **El umbral de movimientos es MÓVIL**: `c_k = k/log₂(1/p_k) → ∞`. La barrera «no hay constructivo arriba de `log₂m`» es del **movimiento**, no del problema — `k = ω(1)` ⟹ #82 | ✅ ley medida **45/45**, criterio prefijado |
> | 🧰 | **10 técnicas exportables** con ancestro clásico (§15.4quater) — la mejor: *cocientes en vez de absolutos* = pro-concentración por switching, donde la literatura sólo tiene la dirección contraria; las tres últimas son de 2026-08-10 (TD-MOD, G1-q, ancla de orden 2) | ✅ inventariadas |
> | 🔬 | **Máquina de medición**: `F` exacto **certificado** (CP-SAT, infactibilidad probada), grilla de minimizadores | ✅ **★ 108/108 CERTIFICADOS — GRILLA COMPLETA** (2026-08-13: los 4 pendientes cayeron en un dia con la receta concentrada). Los 4 pendientes estuvieron **22,5 h cada uno sin decidir** por correr **en paralelo** (1,8 threads efectivos) y **sin tope por consulta**; **concentrando** un punto con 10 workers se certificó en **69 min**. Sólo 5 de las 32 consultas son duras (`d ∈ [8,13]`); 21 salen en 0,0 s |
>
> **Estado autoritativo**: [`documentos/estado_2026-08-09.md`](documentos/estado_2026-08-09.md).
> **(RAM) no está probada.**
>
> ⚠ **2026-08-13 — (TD) medida y resuelta sobre la curva.** El port a Julia del medidor
> (`sigma_core.jl` + `sigma_celda.jl`, MT19937 de CPython replicado ⟹ aceptación **13/13
> celdas con tolerancia 0**, 44–124× más rápido) permitió subir el presupuesto hasta que
> **no queda ninguna plantilla sin resolver**, que es lo que Python nunca pudo:
> ```
> gnp, curva k = c·log₂m − 3, celdas con noresu = {} :
>    k            4        5        6        vara 1,947 · trivial 2 · piso firmado 1,41
>    Σ^(1/k)    1,6878   1,6140   1,6549    pendiente en k = −0,016
>    S4            —      1,200    1,208    vara 1,377
> control S6 (twin, mismo k):  1,9054 — pegado a la vara ⟹ margen 0,29 sobre el 0,10 exigido
> ```
> Conservador y puntual **coinciden** en las tres (no queda relleno conservador). El
> criterio prefijado era binario: `Λ_w ≍ (C/k)² ∀w ⟹ Σ^{1/k} → 2` y **(TD) muere**; perfil
> Krawtchouk `⟹ → 1,41` y **cierra**. Lo medido es 1,61–1,69 sin tendencia a subir: **el
> lado Krawtchouk**. Etiqueta **Medido**, no Probado.
> Detalle: [`documentos/port_sigma_julia_2026-08-13.md`](documentos/port_sigma_julia_2026-08-13.md) §8.
>
> ⚠ **La alarma de deriva de `ϱ_typ` queda explicada, no pendiente.** `TD_leyk` (11/08
> 18:50, posterior a `TD_lambda_deriva`) muestra que **`ϱ_typ → 1` es la firma de
> *cualquier* ley `1/k`** ⟹ la subida `+0.046/k` no discrimina nada, y por eso el
> observable decisivo pasó a ser `Σ^{1/k}`. Los datos de `E[s²]` siguen siendo válidos; lo
> que se corrige es su lectura.
>
> ⚠ **2026-08-13 — Ψ-q resuelto exacto en el host puro.** En `G(m,½)` los grados internos
> de un `S` de tamaño `y` dependen **sólo de las `C(y,2)` monedas de adentro** ⟹ `Ψ_q`
> **no depende de `m`**, y sale exacto por caracteres: `r₃ → 1` con seis decimales desde
> `y = 13`, `r₅ → 1`, y `r₄ → 2` **exactamente** (la paridad del handshake, constante
> conocida, no falta de equidistribución). **La falla del 2026-08-08 era `y = 6` y nada
> más**: ahí el valor verdadero es **1,5907**, contra una banda puesta en `[0,85, 1,15]`.
> Detalle: [`documentos/Psiq_resuelto_2026-08-13.md`](documentos/Psiq_resuelto_2026-08-13.md).

---

**La línea de flotación** (al 2026-08-13) — todo lo de arriba **no** está demostrado;
todo lo de abajo sí (o está medido con criterio prefijado):

```
        ERDŐS #82:  f(n)/log n → ∞                        ABIERTO — ruta nueva: umbral
                                                          móvil por granularidad
                                                          (k = ω(1) ⟹ #82; §15.4quater)
        T2 (paso de contracción, spread > 1)              ABIERTO (≈ tamaño de #82)
        T1-débil (F ≥ ω(log) en spread ≤ 1)               ABIERTO (M2-min es su caso base)

        (RAM) f ≥ (½+δ)log₂n — ★★★ 13/08 madrugada: falta UN SOLO
        enunciado, (TRANS), que UNIFICA los dos de abajo    (RAM) ⟸ (TRANS) + stack probado
                                                            — reduccion ESCRITA. (TRANS) =
                                                            las cotas (H_w) valen (1+o(1)) en
                                                            las subpoblaciones condicionadas
                                                            que las recursiones visitan
                                                            (rebanado por trazas; familia
                                                            compatible del Lema Pi).
                                                            Y (TRANS) ⟸ (H_w) a orden corrido
                                                            + bookkeeping, por EXPANSION del
                                                            indicador: perdida
                                                            (1+β₂^{1/2})^L = 1+o(1).
                                                            3 items de bookkeeping listados,
                                                            ninguno conceptual.
                                                            TRANS_2026-08-13.md
        Los dos costados que (TRANS) unifica — P1 y (EB-cond):
          · P1  — el ÚNICO eslabón sin probar de (TD).   ⚠⚠ 2026-08-13: LOS DOS COSTADOS
            Se ataca por dos costados, y los dos            DE P1 SE MOVIERON.
            se movieron el 2026-08-13:
              (i) condición NUMÉRICA:                    (i) Σ^{1/k} completa (todos los w)
                  P1-frac ⟹ E[s²] = Λ₁ ⟹ Σ^{1/k}            sobre la curva k = c·log₂m − 3,
                                                            subiendo presupuesto hasta
                                                            noresu = {}:
                                                              k          4      5      6
                                                              Σ^(1/k) 1.6878 1.6140 1.6549
                                                              S4         —    1.200  1.208
                                                            vara 1.947 (S4: 1.377); trivial
                                                            2; piso firmado 1.41. Pendiente
                                                            en k = −0.016. Conservador =
                                                            puntual en las tres ⟹ NO queda
                                                            relleno. Criterio prefijado:
                                                            Λ_w ≍ (C/k)² ⟹ → 2 y (TD) MUERE;
                                                            Krawtchouk ⟹ → 1.41 y CIERRA.
                                                            Medido: el lado Krawtchouk.
                                                            S6 (twin, mismo k) = 1.9054 ⟹
                                                            margen 0.29 sobre el 0.10
                                                            exigido. MEDIDO, no probado.
              (ii) contenido ESTRUCTURAL:                (ii) Ψ-q es la instancia mod q de
                  P1 ⟸ (P1-EQ) = equidistribución             (P1-EQ), y quedó RESUELTA
                  de los grados internos de w = O(1)          EXACTA en el host puro: Ψ_q no
                  vértices (P1_histograma §4).                depende de m (los grados
                  Falta: CLT local en dimensión               internos de S son los de
                  CONSTANTE, con constante explícita.         G(y,½)), r₃ → 1 a 6 decimales
                                                              desde y = 13, r₅ → 1, r₄ → 2
                                                              exacto (paridad del handshake).
                                                              La falla del 08 era y = 6: ahí
                                                              el valor VERDADERO es 1.5907,
                                                              no ≈1 — la vara estaba mal
                                                              puesta, no el mecanismo. Falta
                                                              el host bajo el perfil.
                                                          ⚠ La deriva de ϱ_typ (+0.046/k) NO
                                                            está pendiente: TD_leyk muestra
                                                            que ϱ_typ → 1 es la firma de
                                                            CUALQUIER ley 1/k ⟹ no
                                                            discrimina. Los datos valen; la
                                                            lectura no.
                                                          ★★★ 13/08 madrugada: P1 EN EL HOST
                                                            PURO, RESUELTO EXACTO hasta k=8:
                                                            T/ΣH no depende de m (identidad),
                                                            ratio decae GEOMÉTRICO con tasa
                                                            → 0.68 < 0.947 (margen 28 %) ⟹
                                                            P1-puro cierra TÉRMINO A TÉRMINO.
                                                            El cruce en k≈38 quedó refutado
                                                            por cómputo exacto. Lo que queda:
                                                            la TRANSFERENCIA puro → perfil
                                                            (la misma que (EB-cond)).
                                                            P1_puro_2026-08-13.md
          · (EB-cond)  clausura del perfil bajo rebanado  ⚠ 2026-08-13: REDUCIDO. El Lema
            (antes: "Plancherel conjunto en el arbol")      EB-L2 usa del host UNA sola cosa,
                                                            eps2 <= 2*2^l/m. La recursion lo
                                                            aplica a la poblacion condicionada
                                                            P = {u : traza(u,L) = pi*}, asi que
                                                            (EB-cond) = (EB-Psi) aplicado a P:
                                                            el perfil cerrado bajo REBANADO.
                                                            No es mecanismo nuevo.
                                                            ★ En G(m,1/2) es EXACTA y GRATUITA:
                                                            las aristas u-L y las internas de P
                                                            son DISJUNTAS => G[P] ~ G(|P|,1/2)
                                                            exacto. Toda la dificultad es que el
                                                            rebanado SELECCIONE estructura donde
                                                            el perfil no la tenia.
                                                            + (E2), el unico criterio fallado de
                                                            la suite, RESUELTO: fallaba por medir
                                                            la MEDIA cuando el enunciado es sobre
                                                            la COLA. Causa aislada en la config
                                                            exacta (m=512, w=32): media 3.61 pero
                                                            59 % de los cores viola la cota,
                                                            contra 0 % en sanos.
                                                            ★ 13/08 madrugada: (EB-cond) ⟸
                                                            (H_w-cond), UNA condicion nombrada
                                                            con AUTO-SIMILARIDAD (punto fijo);
                                                            (F1) PROBADO para gnp; (K1)/(K2)
                                                            CUMPLEN con 1000 cores/celda (gnp
                                                            PLANO en L_j, cola 0 — el control
                                                            duro de la disjuncion, verificado)
                                                            y (K3): el rebanado REGULARIZA a
                                                            spread (1.75 -> 1.03, cola 0.08 -> 0)
                                                            => el rebanado es ALIADO.
                                                            EB_cond / EB_cola / EB_cond_condicionesd
════════════════════ LO DEMOSTRADO LLEGA HASTA ACÁ ════════════════════════════
        Dicotomía perfil ↔ boost, incondicional           δ*(γ) es una CURVA, no un número:
                                                            γ     .01   .005  .001   →0
                                                            δ*  .0249 .0302 .0345 .0356
                                                          (layercake §3 autoriza γ→0 pagando
                                                          w₃ = O(c/γ) constante; el repo sólo
                                                          había evaluado 3 puntos)
                                                          ⇒ sup δ* = 0.0356 = 1.85x la vara
                                                          GNNW 0.0193 (no 1.29–1.57x).
                                                          Binding: s = ½ (DERIVADO, no
                                                          supuesto), t = 0.6225, p = 0.8112,
                                                          λ* = 2.56, base pedida 7.106.
                                                          ⚠ NO es λ = 3.6 / 9.304: eso es el
                                                          TECHO (borde de la zona libre,
                                                          p = 0.6125), otro objeto.
                                                          ⚠ La diagonal tiene +17.9 % de
                                                          holgura y λ_bind nunca baja de
                                                          ~2.16 ⟹ no la abre. Y el mínimo
                                                          sobre λ es PLANO ⟹ es una
                                                          ENVOLVENTE sobre λ ∈ [2,3], no una
                                                          cota puntual: mejorar un λ solo no
                                                          compra nada.
                                                          δ*(q) no decreciente ⟹ q = ½ es
                                                          peor caso PROBADO. Lema 11 de GNNW
                                                          blindado contra el PDF v1.
                                                          delta_star_gamma_2026-08-13.md
        Base centrada (q-sesgada)                         μ₂ = Θ(1/m) a toda densidad; UN
                                                          parámetro density-free B̂_σ;
                                                          WLOG q ≥ ½ ⟹ la cuatricotomía de
                                                          host COLAPSA (rango operativo
                                                          q ∈ [0.500, 0.544])
        (TD) — toda la cadena salvo P1                    TD-X, TD-F, TD-Prod, TD-C, TD-MOD
                                                          (mod-q = combinación exacta de
                                                          mod-2), TD-DIAD (recursión
                                                          diádica, pérdida constante 2),
                                                          B0 (≤ 5 clases, nº absoluto),
                                                          B1 (e(F) queda FIJO), Teorema B
                                                          (cota por clase, familia libre),
                                                          G1-q (Gauss cuadrático)
        Entrada blanda — todo salvo (EB-cond)             Lema EB-L² (Plancherel); ε₂ = la
                                                          energía de Krawtchouk ya probada;
                                                          schedule con margen 9.6×–543×
                                                          sobre m^{−y/4}; barrera c<1 ✓
        M2-min: (Q), R1-switching, S1, C2, RES, C1        C2 por biyección exacta (0/2341);
                                                          C1-E-c con constante 1; RES cierra
                                                          el residuo por Frieze–Kannan
        M1 (telescopio, K = 1.5)                          sin abierto propio; sistema de
                                                          constantes satisfacible (29 % de
                                                          margen sobre la vara)
        Ψ, W1, W1-q, En-K, R1, layer-cake graduado        el núcleo analítico
        T v2 · umbral de swaps · flujo · banda rala       probados (+ medidos)
        Teorema A: f(n) ≤ 2.3316·√n                       enviado a arXiv (submit/7926821)
        piso heredado 0.5192·log₂n (GNNW) y techo 2·log₂n de toda la ruta Ramsey
```

---

## Resultados concretos de este repositorio

**Hechos nuevos, medidos con `F` exacto y certificado**

| resultado | detalle |
|---|---|
| **★ la regularidad es UNA ecuación** | `G[S]` regular ⟺ `Q(S) := \|S\|·Σdeg_S² − (Σdeg_S)² = \|S\|²·Var(deg_S) = 0`, o sea **Cauchy–Schwarz apretado**. Luego `F(G)` = mayor submatriz principal de `A` con el vector de unos como autovector. **Verificado: 53.580 subconjuntos, 0 fallas, y `max{\|S\|:Q=0} = F` en 180/180 grafos.** `historia/mapa_secciones_4bis_4septies.md` §4sexies |
| **spread 1: `F = ⌊m/2⌋` exacto hasta `m=28`, y REFUTADO en 32 y 36** | mínimo certificado `= ⌊m/2⌋` en `m = 20, 24, 28` (75 instancias); refutado con infactibilidad certificada en `m=32` (`F ≤ 15 < 16`) y `m=36` (`F ≤ 17 < 18`). §15.5 |
| **el mecanismo del testigo** | todos tienen `\|S\| = m/2` y grado `d' = d/2` exacto: cada superviviente conserva **la mitad** de su vecindad. Reformula el objetivo como un problema de **grados prescriptos**, no de regularidad |
| **`F ≥ ⌊m/2⌋` es falso con 2 clases de grado** | `9¹³19¹³` en `m=26` da `F = 8 < 13`. El parámetro es el **tamaño del hueco**, no el número de clases |
| **las extremales conocidas SON casi regulares** | AKS `Δ/δ = 3.0`, Dyson–McKay `Δ/δ = 1.894`. Su heterogeneidad está en el perfil de probabilidades, no en los grados |
| **el funcional de Dyson–McKay, en forma cerrada** | `f(n) ≤ √(e·X(α))·√n` con `X(α) = 2(1−α)/((1−2α)√(α(1−α)))`; reproduce `9/163` y `4.2557` a cuatro cifras. Da el costo de angostar la ventana de grados |
| **★ el conteo de conjuntos regulares lo gobierna un determinante de codegrees** | `log N_y ≈ log C(m,y) − (y−1)/2·log(2π(σ²−ρ)) − ½log y + [y par]·log 2`, con `ρ ≈ q(1−q)·codeg`. Contra conteo **exhaustivo**: sd del desvío `0.510 → 0.160` y **desaparece la deriva**. El término de paridad sale de que `Σ deg_S(v) = 2e(G[S])` es par (subretículo de índice 2): razón par/impar = 2 exacta, medida `1.043 × log 2`. §15.4bis |
| **★ los testigos regulares máximos son genéricos** | `d_reg/d_host = 0.517` y `d_reg ≈ d·\|S\|/m` (grado **medio**, no extremo); `dist(S)/dist(host) = 1.015`. Mata la ruta algorítmica y **desactiva la interpretación del `0.5`** heredada de la familia H. §15.4bis |
| **`(BOOT′)` confirmada: la serie `F/m^{2/3}` no decae** | el aparente 1.00 en `m=64` era **artefacto de búsqueda saturada**; con presupuesto real el mínimo denso da `F = 20`, no 16. Serie **1.25–1.53** de `m=20` a `m=64`. §15.3 |
| **★ la cadena (RAM) medida de punta a punta** (2026-08-08) | clausura del steering **vacía** en instancias reales (0 vértices pobres en 57 grafos certificados, `γ_min = 0.903`); steering por 1-swaps **99–100 % de éxito en 2–4 pasos** bajo el umbral (`c ≤ 1`), colapso a **0–4 %** en `c ≈ 1.9` — el teorema de umbral confirmado **en la dinámica**, y la paridad como única degeneración (visible como modo de falla del potencial ingenuo). Teoría: dicotomía por pobreza (Lema P + Caso A cierran; queda el Caso B adversarial). `documentos/RAM_clausura_dicotomia_2026-08-08.md` |

**Reducciones probadas**

- **`F = M_{q*}` es una identidad**, no una cota (34.584 grafos, 0 fallas): el mayor regular tiene
  los grados iguales, luego es `q`-modular para todo `q`.
- **El techo de la ruta del cruce es `ρ(n) = F_mod(n)/f(n)`** y nada más. Medido `ρ(20) ≤ 1.40`,
  `ρ(26) ≤ 1.60`, contra `log₂n` de 4.3 y 4.7 — con `ρ = O(1)` la ruta es un retroceso neto. §15.2
- **Normalización libre**: por Alon–Krivelevich–Sudakov Teor 1.2 más `F(G) = F(Ḡ)`, **WLOG el
  grafo es casi regular y denso**, y la reducción es de tamaño **lineal**, así que **una ganancia
  constante se compone** hasta `f(n) ≥ n^δ`. §15.4
- **`N_{≥7} ≥ 31` se reduce a SAT sobre 29 variables** — sin ILP por candidato.
  `historia/mapa_secciones_4bis_4septies.md` §4quinquies
- **Lema A1**: una clase de gemelos exactos de tamaño `τ` es clique o independiente ⟹ **todo**
  subconjunto suyo es regular ⟹ `F ≥ τ`. Corolario: **los gemelos no son el enemigo**. §15.4bis
- **Lema A2**: `τ` vértices con vecindades mutuamente `s`-cercanas en Hamming ⟹
  `F ≥ (τ−1)/(2(s+1))`. Prueba de diez líneas por partición según la vecindad de un `u₀` fijo. §15.4bis
- **T1 ⟸ RLCD**: como la varianza efectiva es `O(y)` automáticamente (`σ² ≤ y/4`), lo único que
  falta para T1 es **no-degeneración de retículo** — un enunciado inverso de Littlewood–Offord, o
  sea la tecnología de Kwan–Sah–Sauermann–Sawhney. §15.4bis

**Ramas evaluadas: 7 abiertas, 11 cerradas** (2026-08-07) — inventario con calidad en
`historia/mapa_archivo_2026-08-15.md` §5, detalle de cada una en
`historia/mapa_secciones_4bis_4septies.md` §4sexies. ⚠ "Abierta" no es "prometedora": de las
siete sólo tres valen inversion real: T1, (BOOT') y la Rama 9.

| rama | veredicto |
|---|---|
| 1. Cauchy–Schwarz: regularidad = una ecuación | **verificada**; convierte existencia combinatoria en optimización `min Var(deg_S) = 0` |
| 9. Motzkin–Straus / programa cuadrático estándar | ★ **la única que evade el Teorema 5.1**: la condición KKT sobre el soporte **es** la regularidad inducida, y la existencia sale de que el máximo se alcanza, no de un conteo. Límite: da conjuntos regulares **fraccionarios**, así que toda la dificultad queda en la integralidad |
| 5. Método del círculo / punto de silla | **CERRADA con razón**: el producto limpio cuenta los `S` donde **todo** `v ∈ V` tiene `r` vecinos en `S`; la autorreferencia rompe el producto, y el salvataje acota por el mayor código perfecto, que es vacío |
| 2. Método polinomial (Alon–Friedland–Kalai) | falla por **factor 2 exacto** en Chevalley–Warning: la autorreferencia vuelve las ecuaciones de grado 2 |
| ★ **el patrón** | las tres maquinarias — círculo, Chevalley–Warning, Fourier mod 4 — se detienen **en el mismo lugar**: el factor `x_v`. Por eso el análogo **no inducido** sí es teorema (la condición es lineal en las aristas) |
| 3. Weisfeiler–Leman / particiones equitativas | **MUERTA por medición**: refinamiento totalmente discreto (`k = m`) en los 6 minimizadores certificados |
| 6. Entrelazado espectral | débil: `λ₁ ∈ [10.1, 15.7]` contra `F ∈ [9,14]`, no restringe. Star complements sin probar |
| 7. Minar certificados duales de infactibilidad | sin hacer; ruta empírica a la cota **superior** |
| 8. Dualidad de los `n^{2/3}` (Bukh–Sudakov vs KSW) | sin cerrar; mismo exponente por el mismo conteo de fluctuaciones |
| — cuerdas, física, TDA, graphons, ergódica | descartadas: pasan al continuo, donde se pierde la integralidad de los grados |

**Negativos medidos, que cierran ramas**

- Las cotas de `C*` de julio (2.24–3.64) están **saturadas en el piso de Ramsey**: `F = max(ω,α)`
  exactamente en **21 de 22** testigos. No informan sobre crecimiento.
- **Mod 4 sola no restringe `F`**: 196 grafos con `M₂ = M₄ = n` exacto y `F` indistinguible de
  `max(ω,α)`.
- **Fourier L1 sobre `Z₄^V`**: criterio cierto y **vacío** (techo `0.097n` vértices).
- **Lift de Gallai `Z/2→Z/4`**: libertad `O(1)` contra déficit `≈ n/4`, plano hasta `n=1024`.
- **Dilución con 20 copias**: la familia de núcleos FK equivale al problema general.
- **Cambiar la distribución de Dyson–McKay no mejora su constante**: la uniforme minimiza `sup ρ`,
  que es lo único que entra. `historia/mapa_secciones_4bis_4septies.md` §4quater
- **13 herramientas clásicas** catalogadas con su razón de falla.

Ramas cerradas con su motivo: §15.6. Estado anterior completo: `historia/`.

Autor: **Ariel Levy**. Experimento computacional y análisis realizados con asistencia de IA
(estilo Alexeev–Mixon 2025). La cota superior `f(n) ≤ √(163n/9)` de Dyson–McKay elimina el factor
logarítmico de la de Alon–Krivelevich–Sudakov. El plan de julio quedó en
[`documentos/estado_y_plan_2026-07-25.md`](documentos/estado_y_plan_2026-07-25.md), superado por §15.

---

## Desarrollo

### 1. Valores pequeños y frontera computacional

Dyson–McKay (arXiv:2604.08215v2) determinan `N_{≥5}=17` y prueban `N_{≥6}≥21` y
`N_{≥7}≥30`, donde `N_{≥k}` es el menor `n` tal que todo grafo de orden `n` contiene un
regular inducido de orden al menos `k`. Como `f(n)=max{k:n≥N_{≥k}}`, se obtiene:

```
f(16)=4,       f(17)=f(18)=f(19)=f(20)=5,
5 ≤ f(n) ≤ 6  para 21 ≤ n ≤ 29.
```

Los grafos de este repositorio con `F(G)=6` en órdenes 21, 22 y 23 son testigos independientes
de la cota `f(n)≤6`, no valores exactos nuevos. Una versión anterior confundía `F(G)` con el
mínimo `f(n)` y partía de valores incorrectos para `f(16),f(17)`; esa conclusión queda retirada.

### 2. La reformulación del cruce modular

Se define `M_q(G)` = mayor subgrafo inducido cuyos grados internos son **todos congruentes
mod q**. Entonces:

- **Criterio terminal** *(demostrado)*: si `U` es q-modular y `|U| ≤ q`, entonces `G[U]` es
  regular *(grados congruentes mod q dentro de un rango de longitud < q ⟹ iguales)*.
- **Corolario** *(demostrado)*: si `q* = min{q : M_q(G) ≤ q}` (el **cruce** de la curva
  decreciente `M_q` con la diagonal `q`), entonces `F(G) ≥ M_{q*}(G)`.

Es decir: **#82 se reduce a acotar por abajo `M_q` hasta `q` grande** — pero ⚠ sólo en **forma de
cociente** (`M_{2q} ≥ M_q/C`); acotar `M_q` como densidad absoluta no alcanza (§4). Y además
`F = M_{q*}` es una **identidad**, no una cota: el mayor regular tiene los grados iguales, luego
es q-modular para todo `q`, luego `M_q ≥ F` siempre.

### 3. La base ya es un teorema (y sale de Gallai, no de FK)

Dos resultados clásicos dan la base de la escalera, **incondicionalmente y sin asumir estructura**:

- **Gallai** (ver Lovász, *Combinatorial Problems and Exercises*, Problema 5.17): todo grafo
  admite una partición `V = V₁ ∪ V₂` con `G[V₁]` y `G[V₂]` de grados **todos pares**. Tomando la
  parte mayor:

```
M₂(G) ≥ n/2      para todo grafo — es MD en q=2 con la constante EXACTA c=1
```

- **Ferber–Krivelevich** (2021, Adv. Math., arXiv:2009.05495): todo grafo sin vértices aislados
  tiene un subgrafo inducido de tamaño `≥ n/10000` con todos los grados **impares**. Es el
  enunciado *impar*, más difícil; da una constante peor pero es el que se necesita cuando el
  residuo importa (p.ej. en la Prop B).

Esto es clave: las 13 herramientas estándar evaluadas antes (DRC, containers, regularidad,
espectrales, etc.) fallan porque asumen estructura que los candidatos difíciles no tienen.
Gallai y FK cruzan ese muro.

### 4. ★ Conjetura de Densidad Modular (resultado central)

```
Conjetura MD:   M_q(G) ≥ c · n/q     para todo grafo G y todo q
```

- **Su caso `q=2` es TEOREMA con la constante exacta `c=1`**, y ni siquiera necesita FK: el
  Teorema de Gallai da una partición en dos partes de grados pares, así que la parte mayor es un
  conjunto 2-modular de orden ≥ n/2, o sea `M₂(G) ≥ n/2`. (FK es el enunciado *impar*, más duro;
  MD admite cualquier clase de residuo.) ⟹ MD *generaliza un teorema clásico y elemental*.
- ⚠ **En forma ABSOLUTA no implica nada sobre `f`** *(corregido 2026-07-31)*. La versión anterior
  de esta sección decía "implica `f(n) = Θ(√n)`" identificando `q*` con el cruce de la curva de
  cotas inferiores supuesta; son objetos distintos. `M_q ≥ c·n/q` aplicada al inducido sobre el
  testigo de `M_q` entrega el cociente sólo con pérdida `q/c`, o sea `O(1)`. Lo que sí implica
  `f ≥ √n/4` es la **forma de cociente** `M_{2q}(G) ≥ M_q(G)/C`, que es un enunciado **distinto**
  y sin ataque diseñado. La misma desigualdad en forma absoluta da `O(1)` y en forma de cociente
  da `√n`: toda la ruta depende de esa diferencia.
- **La tasa `n/q` es la natural** (primer momento): el número esperado de conjuntos
  q-modulares de tamaño `m` es `≈ C(n,m)·q^{-m} ≈ (en/mq)^m ≥ 1 ⟺ m ≲ n/q`.
- **Medida en una muestra finita:** peor `c = 1.45` en 24 puntos de candidatos de bajo `F`
  (n=16..24, q=2..16, ILP verificado) y `c = 1.8` en la familia de cliques disjuntas hasta
  **n = 53.248** (M_q exacto por fórmula).
- Detalle notable: `c` es **mínimo en q=2** (1.45–1.60) y crece con q (2.3–5.3) ⟹ **la
  instancia más ajustada de MD es justamente la que ya es teorema**.

### 5. El umbral: MD puede ser mucho más débil

| tasa supuesta `M_q ≥` | `f(n) ≥` | ¿resuelve #82? |
|---|---|---|
| `c·n/q` | `n^{1/2}` | sí — iguala el orden de Dyson–McKay |
| `n/q^{10}` | `n^{1/11}` | **sí** (polinómica) |
| `n/2^{√q}` | `(log n)²` | **sí** (≫ log n) |
| `n/2^{q}` | `log n` | no (cota trivial) |

**El umbral NO es "sub-exponencial en q"** *(corregido 2026-07-31; la versión anterior de esta
sección usaba la fórmula sólo-cumulativa y clasificaba mal)*. La clase correcta es
**cuasi-polinomial**: `M_q ≥ n/q^β` con `β = o(√log n)`. En términos de pérdida por nivel
diádico el umbral exacto es

```
C ≤ 2^{√(log₂ n)}
```

Fallan `2^{(log n)^{0.9}}`, `n^{1/loglog n}` y `n^{0.1}`. Del lado bueno, **pérdida polylog por
nivel alcanza con margen enorme**: da `f ≥ n^{Θ(1/loglog n)} = 2^{Θ(log n/loglog n)}`. Y las
constantes van al revés de como se decía: `f = O(n^{2/3})` fuerza `C ≥ √2`, y `f = O(√n)` —que es
lo que da Dyson–McKay— **fuerza `C ≥ 2`**, así que la ruta no tiene holgura.

### 6. Estructura del ascenso: Hensel 2-ádico y el acarreo cuadrático

Subir de mod `2^k` a mod `2^{k+1}` **no** es álgebra lineal bit a bit: hay **acarreos**
(`Z/2^k` no es cuerpo), así que es un **lift de Hensel**. El acarreo se escribe exacto:
para `s = |N(v) ∩ R|`,

```
s mod 4 = 2·Q_v(1_R) + L_v(1_R)  (mod 4),    Q_v(y) = Σ_{u<u' ∈ N(v)} y_u y_u'  (mod 2)
```

O sea: **el acarreo es una forma cuadrática sobre F₂** (la 2ª simétrica elemental).

### 7. Cómo funciona realmente Ferber–Krivelevich, y las tres fallas mod 4

Leyendo la prueba, sus dos motores son el **Teorema de Gallai** (partición en dos partes de
grados pares — álgebra lineal sobre F₂) y el **truco de paridad aleatoria**
(`Pr[grado impar en D' aleatorio] = ½` exacto). La arquitectura es una dicotomía sobre
`L(G;β) = {v : ∃u∼v con |N(u)∖N(v)| ≥ β|N(u)∪N(v)|}`.

Y la prueba de Gallai usa **tres** hechos de cuerpo, y `Z/4` rompe **los tres**:
1. Los términos cruzados `2·Σ_{i<j}` se anulan (`2=0` en F₂). En `Z/4` sobreviven como `2Q(z)`
   — exactamente el acarreo.
2. `δ ⊥ ker(M) ⟹ δ ∈ Im(M)` es dualidad de **espacios vectoriales**; falla sobre el anillo `Z/4`.
3. `x ∈ {0,1}` es gratis sobre F₂ (`{0,1} = F₂`), pero es restricción real sobre `Z/4`.

Por eso parchear una sola no alcanza.

### 8. Los dos lemas de absorción y el testigo conjunto

- **Lema 7.1** *(demostrado)*: si cada vértice "malo" tiene ≥3 vecinos **privados** en el
  absorbedor, cualquier objetivo mod 4 es alcanzable (incluir 0–3 privados; al ser privados las
  correcciones son independientes).
- **Lema 7.2** *(demostrado, vía sumas de Gauss sobre F₂)*: si las formas lineales son
  independientes y toda combinación `Q_T` tiene rango ≥ 4k+2, el sistema tiene solución. Más
  débil que 7.1: pide solo ~4k vecinos en el absorbedor, sin privacidad.
- **Testigo conjunto** *(derivado vía Ramsey clásico)*: `R(4,t)=O(t³)` ⟹ un host con
  `α ≤ d^{o(1)}` no puede ser K₄-libre ⟹ `#K₄ ≥ d^{4−o(1)}` ⟹ por la identidad de promediado
  (`Σ_{triángulos} |vecinos comunes| = 4·K₄`, exacta) **algún triángulo tiene ≥ d^{1−o(1)}
  vecinos comunes**.

### 9. La torre 2-ádica: la cuenta, y el umbral

Dos pérdidas por nivel: selección de residuo (factor 2, **independiente de k**) y escape
(`c·d/log¹²n` en host Ramsey, **polilogarítmica**). Con factor `L` por nivel,
`M_q ≥ n/L^{log₂q}` y el cruce da

```
log q* = log n / (1 + log₂ L)
```

| pérdida por nivel | log q* | veredicto |
|---|---|---|
| `log^a n` (polylog) | Θ(log n / log log n) | ✅ **gana**: `q* = n^{Θ(1/log log n)} = ω(log n)` |
| `2^{(log n)^b}`, b<1 | Θ((log n)^{1−b}) | ✅ gana |
| `n^ε` (ε fijo) | Θ(1/ε) = O(1) | ❌ **destruye el argumento** |

O sea: **si la cadena se completara, daría `f(n) ≥ n^{Θ(1/log log n)}`** — muy por encima de
`log n`. *(Caveat: asintótico con umbral enorme; `q*/log n` recién pasa 1 cerca de `n ≈ 10³²⁰`.)*

### 10. Estado actual: qué está probado y dónde está el hueco

| pieza | estado |
|---|---|
| valores pequeños y cotas `21≤n≤29` | **Probado externamente** (Dyson–McKay) |
| criterio terminal, cruce e invariancia por complemento | **Probado** |
| `M₂(G)≥n/2` | **Probado** (Gallai) |
| reducción por multiplicidad para blow-ups | **Probado** |
| lemas de absorción privada y de rango | **Probado**, sólo para núcleos fijados |
| rama de expansión mod 4 | mecanismo y contabilidad **cerrados** con pérdida polylog |
| extracción exacta del Lema 2.5 de FK | **Probado**; ver `documentos/extraccion_lema_2_5_FK.md` |
| rama de baja degeneración del complemento | **Probado** por coloreo |
| reducción de dilución con 21 copias | **Probado**; elimina la supuesta ventaja de los núcleos FK |
| formulación conjunta de borrado total | **Exacta**, pero abierta |
| identidad de Fourier conjunta | **Probada y validada** hasta orden 7 |
| cota `M₄(G)≥n/polylog(n)` | **Abierta**, y **ya no es el hueco activo**: mod 4 sola no restringe `F` (§15) |
| uniformidad `q→2q` en forma **absoluta** | **Abierta** e **insuficiente**: da `O(1)`, no `√n` |
| uniformidad `q→2q` en forma de **cociente** (`M_{2q} ≥ M_q/C`) | **Abierta**; es una de las dos piezas que faltan |
| gap del cruce `C*` acotado, vía `ρ(n)` | **Abierta**; es la otra pieza, y la medición está en curso (§15) |
| L1 de Fourier sobre `Z₄^V` | **Cerrada 2026-07-30**: el criterio es cierto y **vacío** |
| lift de Gallai `Z/2 → Z/4` dentro del coset | **Cerrada 2026-07-30**: libertad `O(1)` contra déficit `Θ(n)` |

#### La extracción FK y la barrera de dilución

La fuente primaria da bloques `U_i` disjuntos y anticompletos que cubren al menos `n/14`. Cada
uno contiene un núcleo `R_i=({v_i}∪N(v_i))∖L`, con centro universal,
`|U_i|≤39|R_i|/20`; los núcleos suman al menos `10n/273` y satisfacen

```
Δ(complemento(G[R_i])) < (10/171)(|R_i|-1).
```

Esto parecía reducir el problema a una familia densa especial. No lo hace. Para cualquier grafo
`J` de orden `n`, sea

```
D* = 21 copias disjuntas de J + un vértice aislado,
H  = complemento(D*).
```

Entonces `H` es un único núcleo FK válido: tiene centro universal, `L(H;1/20)=∅` y el cap
`10/171`, pero

```
21 M₄(J) ≤ M₄(H) ≤ 21 M₄(J)+1.
```

Por tanto, demostrar `M₄≥n/polylog(n)` para los núcleos FK equivale, salvo constantes, al
teorema general. Tampoco ayuda exigir conectividad: si `G` es desconectado, `Ḡ` es conexo y
`M₄(G)=M₄(Ḡ)`; además, el grafo diluido `H` ya es conexo.

#### Lo que sí elimina la baja degeneración

Sea `D=Ḡ[R_i]` y `K=polylog(n)`. Si el `(K+1)`-core de `D` tiene menos de `|R_i|/2` vértices,
el resto es `K`-degenerado y contiene un conjunto independiente de tamaño
`≥|R_i|/(2(K+1))`. En `G[R_i]` es un clique, luego es 4-modular. El único caso difícil tiene un
core lineal de defectos con grado mínimo polilogarítmico, pero la dilución muestra que ese caso
sigue siendo equivalente al problema general.

#### Barrido computacional de la familia FK correcta

`fk_core_m4.py` impone centro universal y el cap estricto
`Δ(complemento)<10(s-1)/171`. El barrido desacoplado terminó con:

| `s` | cotas verificadas para `M₄/s` |
|---:|---|
| 40 | 0.800, 0.750, 0.700 |
| 60 | 0.600, 0.600, 0.667 |
| 80 | 0.525, 0.600, 0.575 |

Todos los estados son `optimal=False`: son incumbentes 4-modulares verificados bajo timeout, no
óptimos certificados. El experimento es una calibración del generador y del solver; por la
reducción de 21 copias, no demuestra que la familia FK sea asintóticamente más fácil.

### 11. El blanco exacto: soporte conjunto y borrado total — **RAMA CERRADA 2026-07-30**

> ⚠ Esta sección se conserva por trazabilidad. La rama de Fourier L1 sobre `Z₄^V` está
> **cerrada**: el criterio ponderado es cierto y **vacío** — su hipótesis es falsa para todo host
> todo-par de orden ≥ 7 y todo `z > 0` (`E ≥ 11.10` en n=7, `E ~ 1.41^n` en `z=1`), y el techo del
> criterio es `ρ·n ≤ 0.097` vértices sin importar cómo se elija `z`. El "Lema inverso de carácter
> grande" tiene hipótesis que cumple **todo** host, luego es equivalente al objetivo completo: la
> dicotomía tiene una sola rama. Y `Z₀` resulta ser exactamente el número de conjuntos
> independientes en todo host no completo testeado, así que ningún momento sobre `Z_r(z)` ve
> soportes grandes.

Gallai reduce el problema general, perdiendo sólo un factor 2, a un host `A` de orden `m` con
todos los grados pares. Escriba

```
b_A(v) = d_A(v)/2 mod 2.
```

Hay que elegir **simultáneamente** el soporte final `P` y borrar toda la cola `T=A∖P`. Para
`p∈P`, defina `ρ_T(p)=|N(p)∩T|`. Como `d_P(p)=d_A(p)-ρ_T(p)`, la condición exacta es

```
[2 b_A|_P - ρ_T] = 0  en  (Z/4Z)^P / <1_P>.
```

Equivale a encontrar `ε∈{0,1}` tal que

```
ρ_T = ε·1_P mod 2,
[b_A|_P] = [(ρ_T-ε·1_P)/2]  en  F₂^P/<1_P>.
```

Este **lema conjunto de borrado total** evita las dos fallas del absorbedor de núcleo fijo:

- `P` no se fija de antemano;
- ningún vértice de la cola sobrevive, por lo que no existe una self-layer que corregir.

La absorción por pares de trazas de [RHdQ] da un certificado exacto para un núcleo fijo, pero no
resuelve este enunciado conjunto. Si falla, su corte dual puede dejar, tras sólo dos excepciones,
una cola que induce cualquier grafo arbitrario; no produce un separador ni una recursión.

#### Restricciones auxiliares descartadas exhaustivamente

Se enumeraron todos los grafos todo-par etiquetados hasta orden 7, es decir,
`2^{C(n-1,2)}` grafos por orden.

| `n` | mínimo `M₄` | mejor soporte con cola emparejada por trazas | mejor soporte que además es corte Gallai | mínimo número total de soportes 4-modulares |
|---:|---:|---:|---:|---:|
| 4 | 3 | 2 | 3 | 11 |
| 5 | 3 | 3 | 0 | 16 |
| 6 | 3 | 2 | 1 | 26 |
| 7 | 4 | 1 | 0 | 38 |

Consecuencias:

- imponer otro corte Gallai puede eliminar todos los soportes no vacíos;
- exigir multiplicidades pares para todas las trazas puede reducir la mejor salida a un vértice;
- el número total mínimo de soluciones parece apenas polinómico, no exponencial, así que
  “muchas soluciones + entropía” no es por sí solo el motor.

#### Identidad de Fourier conjunta

Para un residuo `r`, defina

```
Z_r(z) = Σ_{S: grados de G[S] todos ≡ r (mod 4)} z^|S|.
```

La expansión de caracteres sobre `Z₄` puede reagruparse por `T=supp(t)`:

```
Z_r(z) = Σ_t (z/4)^|T|
         i^{-r Σ_{v∈T}t_v + Σ_{u,v∈T}t_v A_vu}
         ∏_{w∉T}(1 + (z/4)i^{Σ_{v∈T}t_v A_vw}).
```

El término principal `t=0` es `(1+z/4)^n`; todas las variables fuera de `T` se factorizan. La
identidad coincide exactamente con enumeración directa para todos los residuos en las pruebas
hasta orden 7 (`joint_fourier.py`).

**Criterio probado.** Si la suma de valores absolutos de los términos `t≠0`, normalizada por
`(1+z/4)^n`, es menor que `1/2`, entonces

```
Z_r(z) ≥ ½(1+z/4)^n.
```

Para `z=1`, la entropía binaria convierte esto en una salida lineal: fuerza un soporte de orden
`>ρn` para todo `ρ<0.058616`. Lo que falta es una dicotomía:

> **error Fourier pequeño**, que ya da una salida lineal, **o carácter grande**, cuya estructura
> debe convertirse en un testigo 4-modular grande.

La auditoría independiente da la magnitud exacta. Para `T=supp(t)`, sea `k_j(t)` el número de
vértices `w∉T` cuya traza ponderada `Σ_{v∈T}t_vA_vw` vale `j mod 4`. Entonces

```
|Φ_r(t;1)| / (5/4)^n
  = 5^{-|T|} (√17/5)^{k₁+k₃} (3/5)^{k₂}.
```

La magnitud no depende del residuo `r`; éste sólo cambia la fase. Los grados pares producen
algunas simetrías (`t↔-t` y ciertos shifts por `2·1`), pero no una cancelación general.

> **Lema inverso de carácter grande (Abierto).** Si en un host todo-par existe `t≠0` cuya
> magnitud normalizada es al menos `1/[2(4^n-1)]`, entonces existe un soporte 4-modular de orden
> `n/polylog(n)`.

Este lema es suficiente por palomar: si el error total no es menor que `1/2`, algún carácter
alcanza ese umbral. El valor `4^{-n}` hace que el enunciado sea deliberadamente débil en su
hipótesis; el trabajo real es demostrar que la concentración de trazas codificada por un término
grande produce estructura utilizable.

### 12. Auditoria: el marco del cruce no pierde nada

Nunca habiamos chequeado si el corolario `F(G) >= M_{q*}` es **ajustado** o si pierde. Auditado
(`audit_combinatorial.py`), con `F` exacto por ILP y la escalera recalculada con HiGHS:

| grafo | n | `M2` | `M4` | `M8` | `M16` | `q*` | `F` | `F - M_{q*}` |
|---|---|---|---|---|---|---|---|---|
| circulante | 16 | 16 | 16 | 16 | 16 | 16 | 16 | **0** |
| candidato bajo `F` | 16 | 12 | 8 | 6 | 6 | 8 | 6 | **0** |
| candidato bajo `F` | 18 | 15 | 10 | 7 | 7 | 8 | 7 | **0** |
| candidato bajo `F` | 20 | 14 | 10 | 8 | 8 | 8 | 8 | **0** |
| candidato bajo `F` | 22 | 18 | 11 | 8 | 8 | 8 | 8 | **0** |
| candidato bajo `F` | 24 | 18 | 10 | 9 | 9 | 16 | 9 | **0** |

**`F = M_{q*}` exactamente, 6 de 6.** No es una cota inferior floja: da el valor exacto. O sea
que **el marco del cruce no pierde información en estas instancias**: si se prueba el teorema del
ascenso, se cobra el resultado completo, sin una perdida escondida entre `M_{q*}` y `F` que se
coma la ganancia. Es la validacion mas fuerte que tiene el enfoque.

**Correccion de atribucion (hallada en la misma auditoria).** Se venia diciendo que *el caso q=2
de MD es exactamente Ferber-Krivelevich*. **Es incorrecto.** MD en `q=2` pide grados `= mismo
valor mod 2`, y **todo-par ya lo satisface**: eso es **Gallai**, `M2 >= n/2`, elemental, algebra
lineal sobre `F2`. FK prueba todo-**impar**, que es mas difícil y da `n/10000`. Para MD, Gallai es
5000x mejor *y* mas elemental. Corta en dos direcciones:

- **(+)** la base de MD es mas solida y elemental de lo que decia el writeup;
- **(-)** se debilita el argumento "MD generaliza un teorema difícil ya probado": en `q=2` el
  teorema que generaliza es elemental. El salto real sigue estando en `q >= 3`.

El valor de FK para este ataque es **metodologico** (la arquitectura de dicotomia que estamos
levantando), no el enunciado.

### 13. El camino por la ruta modular, y su techo

Con `C` = pérdida por nivel diádico, en **forma de cociente**:

```
f(n) >= n^{1/(1+log2 C)}
```

- `C = polylog(n)` implica `f(n) >= n^{Theta(1/log log n)}` implica **#82 resuelto** (aplasta `log n`)
- `C = n^eps` implica `f(n) >= O(1)` implica nada
- umbral exacto: `C <= 2^{sqrt(log2 n)}` (§5)

> **TEOREMA DEL ASCENSO (el objetivo de esta ruta):** para todo `q`,
> `M_{2q}(G) >= M_q(G) / polylog(n)`. Es un **cociente**, no una densidad.

| # | hito | estado |
|---|---|---|
| 1 | `M₄(G)≥n/polylog(n)` | **abierto**, y **no suficiente**: mod 4 sola no restringe `F` |
| 2 | rama Fourier: error normalizado `<1/2` | **probado** que produce salida lineal, pero la hipótesis **nunca se cumple** (§11) |
| 3 | rama estructural: carácter Fourier grande | **cerrada**: equivalente al objetivo completo |
| 4 | uniformidad `q→2q` en forma de cociente | **abierto**, sin ataque diseñado |
| 5 | gap del cruce `C*` acotado | **abierto**; su techo es `ρ(n)`, medido `≈ 1` (§15) |

⚠ **El techo de esta ruta entera es `ρ(n)`** (§15.2): con `β=1` la salida es `≤ A√(ρ·f)`, así que
`ρ = O(1)` la vuelve un retroceso neto. Por eso la prioridad pasó a la ruta de la
normalización libre (§15.4; registro completo en `historia/mapa_archivo_2026-08-15.md` §4).

La teoría de suma cero y pair-trace sigue siendo válida para núcleos fijados, pero ya no es el
frente principal: la dilución y la cola arbitraria muestran que no eliminan la autorreferencia
global. El soporte debe elegirse conjuntamente.

**Resultados computacionales históricos de autorreferencia.** El modelo corregido coincide
288/288 con fuerza bruta. En hosts `G(n,1/2)`:

- `|P|=8`: 8/8 factibles en razón 9 y 8/8 en razón 12; corrida terminada.
- `|P|=10`: corrida terminada; 8/8 factibles en razón 9 y 8/8 en razón 12
  (`selfreference_scale_exact_p10.log`).
- `|P|=12`: detenido durante el primer trial para liberar CPU; sin conclusión.

Esto es evidencia finita, no un lema uniforme. La auditoría CBC de un candidato sintético con cap
`0.15s` fue terminada manualmente después de casi dos días: queda fuera del régimen FK y el
enunciado “todo `P` se extiende” ya no es objetivo.

### 14. Próximos pasos — **reescrito 2026-08-04**

El plan de julio (cerrar `2→4` con `M₄ ≥ n/polylog(n)`) **ya no es la prioridad**: mod 4 sola no
restringe `F` en absoluto (medido: 196 grafos con todos los grados `≡ 0 mod 4`, luego
`M₂ = M₄ = n` exacto, y `F` queda indistinguible de `max(ω,α)`), y la pérdida mod-4 que la
escalera realmente necesita es cuasi-polinomialmente más débil que `|H|/polylog`. Bajar de
`2^{√log n}` a polylog es esfuerzo desperdiciado. El plan vigente está en §15.

<details>
<summary>Plan de julio 2026, conservado para trazabilidad (ya no vigente)</summary>



1. **Atacar el teorema mod 4 conectado.** La extracción de FK reveló una barrera de dilución:
   para cualquier grafo `J`, el complemento de 21 copias de `J` más un aislado es un único núcleo
   FK válido (`L=0`, centro universal y cap `10/171`), mientras su `M₄` es `21M₄(J)+O(1)`. Por
   tanto el lema local FK equivale, salvo constantes y polilogaritmos, a demostrar
   `M₄(J)≥|J|/polylog(|J|)` para todo `J`. Basta probarlo para grafos conexos **sin pérdida**:
   si `J` es desconectado, `Ḡ` es conexo y `M₄(J)=M₄(Ḡ)`. La demostración completa está en
   [`documentos/extraccion_lema_2_5_FK.md`](documentos/extraccion_lema_2_5_FK.md).
2. **Cerrar la auditoría del contraejemplo candidato.** Exigir coincidencia independiente de
   HiGHS, CBC y Z3; si se confirma, guardar matriz, semilla y hash.
3. **Elegir soporte y absorbedor conjuntamente.** Abandonar el lema demasiado
   fuerte “todo `P` fijado se extiende”. Buscar directamente `P,A` con `G[P∪A]` 4-modular y
   `|P∪A|≥|R_i|/polylog(n)`. Una alternativa intermedia es contar pares `(P,A)` o probar que una
   proporción positiva de soportes estructurados admite absorción.
4. **Atacar una dicotomía rango-estructura.** Escribir
   `x_v=1 ⇒ deg_U(v)≡c (mod 4)`. El factor `x_v` es la autorreferencia y no debe omitirse.
   Después escribir el segundo bit como `L_v(x)+2Q_v(x)` y separar:
   rango cuadrático alto, tratado por Fourier/sumas de Gauss con control del tamaño de `U`; o
   una combinación certificada de rango bajo, analizada mediante sus perfiles de incidencia.
   En rango alto, intentar primero obtener exponencialmente muchas soluciones y excluir por
   entropía que todas tengan peso pequeño; usar Fourier en una rebanada sólo si eso no alcanza.
   En rango bajo, buscar una partición en pocas clases donde la mayoría de restricciones sean
   equivalentes, no saltar directamente a gemelos exactos.
5. **Convertir obstrucciones de trazas en testigos.** Un absorbedor requiere que sus perfiles
   vecinales detecten toda combinación par no trivial del soporte. FK no garantiza esa expansión:
   la dilución por copias produce trazas nulas aun con `L=0`. El blanco es usar una obstrucción de
   rango/trazas para descomponer el grafo y extraer directamente una salida modular grande.
6. **Ensamblar las dos ramas de FK.** La rama `|L|` grande debe conservar la pérdida
   polilogarítmica; la rama `|L|` chica debe aportar el lema local nuevo.
7. **Generalizar sólo después.** Una vez probado `2→4`, estudiar uniformidad `q→2q`; no antes.

Normalización local clave: si `R_i` es un núcleo y `H=Ḡ[R_i]` es su grafo de defectos, entonces
para `S⊆R_i` se tiene
`deg_{G[S]}(v)=|S|-1-deg_{H[S]}(v)`. Por tanto `G[S]` es 4-modular si y sólo si `H[S]` es
4-modular. Aquí `H` tiene un vértice aislado y `Δ(H)<(10/171)(|R_i|-1)`, además de provenir de
las desigualdades globales de vecindarios de FK. Un grafo disperso puede tener rango lineal, así
que grado máximo pequeño por sí solo no implica rango bajo.

La condición de alto rango debe revisarse para **toda combinación no vacía** de formas. Su
negación sólo produce una combinación concreta `T` con rango bajo, posiblemente por cancelación;
no implica que toda la familia sea de rango bajo. El objeto inverso relevante tiene forma
`AᵀD_TA` sobre `F₂` (con corrección diagonal) y registra paridades de vecinos comunes respecto
de `T`.

La extracción de FK descarta “pocos tipos vecinales” como conclusión automática: no hay cota al
número de patrones. El objeto exacto es un grafo de defectos de grado máximo `0.0585s`, con un
aislado. La bifurcación útil queda entre rango alto, tratado por anticoncentración y conteo, y
estructura adicional de rango bajo que haya que demostrar.

**Reducción nueva, probada.** Sea `D=Ḡ[R_i]` y tome `K=polylog(n)`. Si el `(K+1)`-core de `D`
tiene menos de `|R_i|/2` vértices, el resto es `K`-degenerado y contiene un independiente de
tamaño `≥|R_i|/(2(K+1))`; en `G[R_i]` ese conjunto es un clique, luego es 4-modular. Por tanto el
único caso difícil tiene un core lineal de defectos con grado mínimo polilogarítmico. Sin embargo,
21 copias permiten diluir cualquier grafo dentro de ese régimen, así que la rama difícil sigue
siendo equivalente al teorema `M₄` general.

**Frente actual.** El soporte final debe elegirse conjuntamente dentro del host todo-par de
Gallai, borrando toda la cola para evitar la self-layer. Un censo exhaustivo hasta orden 7 descartó
dos restricciones tentadoras: cortes Gallai adicionales y colas completamente emparejadas por
trazas. La identidad de Fourier conjunta sí sobrevive: tiene término principal `(5/4)^n` para
`z=1`, y una suma de error menor que la mitad forzaría una salida de tamaño `>0.058n`. Falta una
dicotomía entre error Fourier pequeño y estructura inducida por un carácter grande.

En paralelo, pero como objetivo independiente, `extend_rge7.py` intenta encontrar un grafo en
`R_{≥7}(30)` y mejorar `N_{≥7}≥30` a `N_{≥7}≥31`. Sería un resultado computacional publicable,
pero no sustituye el ataque a la cota inferior asintótica de #82.

Plan detallado y reglas de evidencia:
[`documentos/estado_y_plan_2026-07-25.md`](documentos/estado_y_plan_2026-07-25.md).

</details>

### 15. Estado al CIERRE de la línea (RAM) — 2026-08-16

> ►►► **Decisión del 2026-08-16: el manuscrito se cierra acá.** La línea no se persigue
> más y queda como **base para otro camino a #82**. Entrada:
> [`PARA_EL_QUE_SIGA.md`](PARA_EL_QUE_SIGA.md).
>
> ⚠ **La razón es estructural, no de cansancio**: `hom = max(ω,α)` no pasa de `2·log₂n`
> (Erdős 1947), así que **ninguna ruta de Ramsey puede resolver #82**. Esta línea llegó a
> `0,5224·log₂n`; aunque alguien llegara a `2`, `f(n)/log n` seguiría acotado. Lo que este
> trabajo ofrece es **el aparato** —que genera la ganancia sin usar Ramsey— y **los límites
> con certificado**, no un paso hacia la conjetura.



**El documento que manda es [`documentos/estado_2026-08-09.md`](documentos/estado_2026-08-09.md)**
(su **§0quinquies** tiene las actualizaciones del 14–16/08). Mapa de decisión (sólo
vigente): `MAPA.md`. Registro día a día: `historia/mapa_archivo_2026-08-15.md` y
`historia/`.

#### 15.0 Dónde estamos, en prosa

**Qué se logró.** Hay una cota inferior para `f(n)` que **supera al piso heredado de
Ramsey**, con un mecanismo que no es Ramsey. En números: el piso conocido es
`0,5193·log₂n` (Gupta–Ndiaye–Norin–Wei 2024, vía `R(k,k) ≤ 3,7992^k`); nuestro resultado
incondicional da `0,5224·log₂n`. **El excedente probado es `+0,0031·log₂n`** — medio punto
porcentual. Con las hipótesis de host (gap de gemelos **y** clase espectral — son **dos**, no una) sube a `0,5356`.

**Por qué el número es chico y por qué igual importa.** El resultado está encajado entre
dos cotas de Ramsey: hereda el piso de Ramsey **diagonal**, y su techo `δ* = 0,0356` es
una envolvente de Ramsey **off-diagonal** sobre toda la banda `λ ∈ [2,3]`. O sea que la
arquitectura no puede dar mucho más aunque se optimice — y eso lo probamos, no lo
suponemos. Lo que sí es nuestro es **el aparato que genera la ganancia**, que cuenta
subgrafos regulares clasificándolos por su patrón de adyacencia ("traza") a un conjunto
testigo, y que no invoca Ramsey en ningún paso.

**Qué es el aparato, en una frase.** Una identidad exacta convierte energías de sesgos de
Fourier en un estadístico χ² de equidistribución por celdas; sobre esa identidad se montan
una transferencia de momentos, un input espectral de host, y un argumento de Markov. Con
eso se cuenta cuántos subconjuntos inducen subgrafos regulares, y se muestra que hay más de
los que el piso de Ramsey garantiza.

**Los aportes que creemos reutilizables** (están en `paper/RAM_esqueleto_2026-08-16.md` §1,
escritos para leerse sueltos):

- **la identidad de Parseval para trazas**, que traduce entre dos lenguajes que suelen
  usarse por separado — y su límite medido: si reemplaza al argumento espectral, pierde `√m`;
- **el principio de no expandir**: expandir en una base y acotar término a término puede dar
  una cota que **crece cuando el objeto decrece** (medido: la cota crece 8× mientras el
  objeto decrece 6–12×), porque destruye independencia estructural o identidades exactas;
- **matar una suma sobre patrones condicionando**, que baja una dependencia exponencial a
  polinomial;
- **los pisos de fluctuación**: cuatro veces en este trabajo una cota resultó insatisfacible
  por estar debajo de un piso (CLT plano en el orden, o multinomial/diagonal), y una de esas
  veces el defecto estaba escrito *dentro del lema que reparaba la vez anterior*;
- **re-centrado por pares con perfil estimado**, que saca estructura espectral sin costo;
- **both-sides** y **composición off-diagonal**, del lado combinatorio.

**Qué NO se logró.** El problema de Erdős #82 pide `f(n)/log n → ∞` y esto mueve una
constante. Además probamos que **esta arquitectura está capeada por construcción**. En
`paper/RAM_esqueleto_2026-08-16.md` §4 están los cuatro entierros con certificado, y el más
útil es un adversario explícito que bloquea toda una familia de técnicas **y a la vez
certifica que nuestra hipótesis espectral es ajustada**.

**El estatus de los dos teoremas, al cierre del 16/08.** ⚠ *Ninguno está probado, y **T1
nunca fue incondicional** — el que estuvo mal etiquetado así fue T2.*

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

**Y la asimetría importa**: **T2 puede llegar a incondicional** —le falta sólo la vara—,
mientras que **T1 no puede**, y eso está probado: quitar (H1) cuesta `δ`, y lo que queda
tras pagarlo *es T2*. No son dos resultados independientes: son el mismo con y sin pagar el
peaje. T1 es además el **más expuesto a la vara** (margen `0,79 %` contra `2,45 %`).

**De qué depende el resultado, dicho sin vueltas.** ⚠ *(Corregido el 16/08: esta sección
decía que `0,5224` era incondicional y que dependía de la combinatoria y del piso de Ramsey
"de nada más". Es falso, y era el error de etiquetado más caro del README.)*

Hay **dos** hipótesis sobre el host, independientes entre sí —un **gap de gemelos** (H1) y
una **clase espectral** (H2)—, y hay hosts que cumplen la primera con holgura y violan la
segunda, así que no se puede hablar de "una hipótesis de host". Ahora bien:

- `0,5224` **elimina (H1)**, no (H2). El mecanismo estructural (bancos de books) se come las
  fallas del gap de gemelos, pero **(H2) queda**, y (H2) es una hipótesis de host. Por eso
  el enunciado correcto va **sobre la clase `𝒞`** de grafos cuyo host la satisface, y no
  sobre `f(n)` a secas: `f(n)` es un mínimo sobre *todos* los grafos, y hay grafos que
  violan (H2).
- `0,5356` pide **las dos**.
- Y **las dos cotas comparten la vara**, que es la única pieza con etiqueta **Medido, no
  Probado** — la vara de cancelación: en las tres
familias sobre la curva operativa (`k = 3..7`), `Σ^{1/k}` da `1,62–1,88` en los dos hosts
sanos, **5/5**. ⚠ **La vara depende de `δ`** y no es `1,947` a secas: T1 (`δ*`) pide
`1,90995` y T2 (`δ′`) pide `1,94143`, así que los márgenes son **`0,79 %` (T1)** y
`2,45 %` (T2) en unidades de `Σ`, o `1,18×` y `1,88×` en unidades de `δ` — que es lo que el
teorema pide, y hay que dar las dos lecturas. Y el control
adversarial (`twin`) **supera** la vara (`1,9554`), lo que muestra que el criterio no se
cumple por vacuidad. `Σ^{1/k}` crece con `k`, pero **la vara crece más rápido**, así que el
margen relativo no se cierra — las dos cosas hay que leerlas juntas.

**Estado de la escritura.** El esqueleto del manuscrito
(`paper/RAM_esqueleto_2026-08-16.md`) está **completo**: enunciados con sus etiquetas, los
mecanismos escritos para leerse sueltos (§1), la sección técnica **en prosa** (§3), los
entierros con certificado (§4) y el trabajo relacionado (§5). Cuatro revisiones a mano y dos
gates adversariales encontraron y corrigieron, entre otras cosas, dos errores que cambiaban
enunciados. **Falta pasarlo a LaTeX** con las demostraciones completas de los dos lemas
centrales y las referencias formales. Las validaciones numéricas, con sus scripts y logs,
están empaquetadas en [`paper/validaciones/`](paper/validaciones/) (y los datos crudos en
`codigo/resultados_funsearch/`).

#### 15.0bis El registro técnico del 15–16/08 (para quien siga la cadena)

> **★★★ 2026-08-15 (noche) — el octavo hueco, abierto y cerrado el mismo día**
> (`documentos/L22_ventana_2026-08-15.md`, VM `erdos`, 16 cores): la pasada de la ventana
> **refutó el apretón de L2.2** — `E_L[Q]` tiene un piso **diagonal** `2^ℓ/n` que el gap
> de gemelos no puede tocar (álgebra exacta; `Q_diag` predicho = medido a todas las
> cifras) —, y el **Lema L2.2′** lo reparó: **el piso es determinista** (`ε_D = O(ℓη√β₂)`,
> con el orden 1 anulándose exacto; lo paga el stack, sin Markov) y **Markov se aplica
> sólo a la fluctuación off-diagonal `Δ`**, donde el gap de gemelos sí aplica y el
> apretón sí vale. ⟹ el cuantificador de (E2) queda recuperado y **el apretón queda
> rehabilitado en su lugar correcto** (gobierna `Δ`, no `Q`). Medido: `C_R` decae
> 0,88 → 0,032 mientras `C_Q` crece 0,28 → 1,86 — la separación exacta que predice la
> prueba. Se agregan dos hipótesis explícitas al enunciado (post-re-centrado; stack para
> `γ_T`), ninguna nueva.
>
> **⟶ CIERRE 2026-08-15 (tarde): (RAM) quedó CERRADA como línea.** (F-recentrado)
> se COMPLETÓ (F.2 tricotomía probada, F.3(c) probado vía el mismo-𝒜 de S1.1 — margen
> 20×, F.4), y el recorrido de simplificación pre-manuscrito (3 ramas paralelas)
> encontró **`ε₂(F) ≡ Q(F)`** — la energía de (EB-Ψ) ES el χ² de trazas — con lo que
> H-cola, el colapso-instancia y la hebra (H̄)/B.2 salen del camino crítico. **La cadena
> final: 6 lemas maestros + 3 pruebas largas + 1 hipótesis de host (gap de gemelos) +
> 1 Medido (la vara, ⚠ margen **0,79 % (T1) / 2,45 % (T2)**, porque la vara depende de
> `δ`; el "2,8 %" era contra la de `δ=0,0202` — el "3×" que decía esta línea del
> 15/08 no era el margen contra la vara; y el 16/08 la cadena bajó a **4 lemas + 1 prueba
> larga + DOS hipótesis de host**)** *(⚠ estado del 15/08: (H2) se cerró el 16/08 y el
> "incondicional" de T2 era erróneo — `ESTATUS_teoremas_2026-08-16.md`)*. T2 (`f(n) ≥ 0,521·log₂n` incondicional) sólo espera
> DIC-B1/B2. Checklist maestro: `documentos/RAM_cierre_2026-08-15.md`; plano del
> manuscrito: `documentos/RAM_simplificacion_2026-08-15.md`. Lo de abajo es el estado
> de la mañana, vigente como registro.


**(RAM) `f(n) ≥ (½+δ)log₂n` no está probada**, pero al cierre del 2026-08-15 quedó
**condicional a UN solo enunciado externo, (F-recentrado)** (`frente_espectral`), con
`δ` hasta `δ* = 0,0356` sobre el piso heredado **0,5192** (GNNW 2024) — y con un
**companion incondicional `f(n) ≥ 0,521·log₂n`** (bancos de books) colgando del MISMO
enunciado. *(⚠ **Entrada del 15/08, superada**: hoy el piso se cita como `0,51929`, el
companion es `0,5224` y **no es incondicional** —depende de la vara—, y (F-recentrado)
está cerrado. Estatus vigente: `documentos/ESTATUS_teoremas_2026-08-16.md`.)* El árbol quedó **auditado entero** y verificado a escala en la VM.

##### ★★★ 2026-08-14/15: el cierre — dos jornadas que comprimieron toda la condicionalidad en un enunciado

```
(RAM) ⟸ (TRANS) + stack ⟸ ... ⟸ (F-recentrado)          [el ÚNICO frente externo]
  (SMOOTH) ............ CERRADO: S1/S2 exactos; BK-K y BK-W probados como lemas
     (BK-K: Gram/Schur, constante 4·B_spec; BK-W ABARATADO: la cota trivial basta);
     ensamble en base sesgada — la masa de ventana SE CANCELA algebraicamente (la
     moneda, excluida por álgebra; identidad 1,8e−15); Lema E.2 con su término plano
     PREDICHO y clavado (0,052–0,062 vs 2^{−k} = 0,0625); (S3)/(S3b) cerrados
  H-cola .............. la inducción ESCRITA (Lema W1-central por la recurrencia de
     BK-K.1; ronda única; media→instancia con el cuantificador de (E2))
  (H̄-final) .......... DESCARGADA (4 ramas paralelas): espectral B.1/B.2 —
     tr(X⁴) ≤ λ_max²m² ⟹ (H̄) SE DEDUCE de B_spec; e_j(±1) = Krawtchouk, sin gemelos
  rebanado ............ DEGRADADO y REPARADO en L² (pase en limpio: la hipótesis
     por-instancia era INSATISFACIBLE a orden ≥ 3 — piso CLT plano, medido; el
     Parseval del sublático ES el χ² de trazas, y el Frobenius de B.2 lo paga)
  (EB)-árbol .......... estructurado (tipicidad condicional — sin hipótesis oblivious:
     el χ² corre sobre el host entero y el Frobenius restringido sólo decrece)
  compatible .......... auditado consistente (sólo el movimiento-`a` necesita
     anti-concentración; `b` y arista son comparaciones de tamaños de celda = R′(i))
```

**Los gates dijeron la verdad**: la Rama D pasó el gate mecánico pero su "δ′
incondicional" se rebajó — el **spike espectral difuso** pasa toda la dicotomía sin dar
bancos y rompe la cadena por `B_spec` (y ahí los ENUNCIADOS fallan, no sólo las
pruebas). El frente quedó delimitado: **Lema F.1 — el espectro dañino es SIEMPRE de rank
`O(log³m)`** (Frobenius, una línea); la ruta es **re-centrado por pares** (las
identidades del stack son locales y sobreviven — chequeado). Enterrados con prueba: DRC
(adversario explícito), cancelación de signos (lema de mismo signo), bloques
espectrales (`2^r`), pivotes+increment como palanca de techo (inclusión en GNNW —
**quinta confirmación de que el techo `δ*` es externo**: la envolvente `h(λ)` en
`λ ∈ [2,3]`, pedido `R(k, 2,56k) ≤ 7,106^k`).

**Verificación a escala (VM, 15/08)**: BW2 `k=6` margen 19–23× (crece con `k`);
rebanado χ² a `m=4096` (`Q·m/2^ℓ = 0,81–0,95`); árbol a `m=2048` (celda/uniforme 1,02);
E2T exacto a `m=96` (ambos criterios); piso plano 0,66 a `m=8192`. **Cinco cotas nuevas
con constante medida ≈ 1.** Todo el lado probabilístico descansa en UN parámetro de
host: `B_spec`.

**Lo que queda**: (F-recentrado) — la modulación de rank polylog re-centrada por pares
(re-derivación mecánica de las referencias, género RQ1/RQ2) — y redacciones de ~1
página (R′(ii)(iii), nota del árbol, momento sin-reemplazo, media a órdenes mixtos).
Docs del cierre: `SMOOTH_BKK/BKW/E2/S3b`, `Hcola_induccion`, `Hbar_espectral`,
`ramas_Hfinal`, `integracion_RAM`, `TRANS_rebanado_L2`, `EB_cond_arbol`, `ramaD_gate`,
`frente_espectral`, `pivotes_increment`; narrativa en
`historia/claude_jornada_2026-08-14_15.md`.

##### ★★★ (TD): la medición que decidía vida o muerte ESTÁ HECHA (2026-08-13)

Durante meses el ítem fue *"medir `Σ^{1/k}` completa sobre la curva"*, declarado barato y
nunca hecho — el cuello era Python. El **port a Julia** (aceptado **13/13 celdas con
tolerancia 0**, no ±0,01 estadístico, replicando el **MT19937 de CPython**) dio 44–124× y
permitió subir presupuesto **hasta que no queda ninguna plantilla sin resolver**:

```
gnp, curva k = c*log2(m) - 3, celdas con noresu = {} (conservador = puntual):
   k            4        5        6      vara 1.947 | trivial 2 | piso firmado 1.41
   Sigma^(1/k) 1.6878   1.6140   1.6549  pendiente en k = -0.016
   S4            -      1.200    1.208   vara 1.377
control S6 (twin, mismo k): 1.9054 (pt 1.905)  =>  margen 0.29 sobre el 0.10 exigido
```

El criterio estaba **prefijado y era binario**: `Λ_w ≈ (C/k)² ∀w ⟹ Σ^{1/k} → 2` y **(TD)
muere**; perfil Krawtchouk `⟹ → 1,41` y **cierra**. Lo medido son **1,61–1,69**, planas y
con pendiente negativa: **el lado Krawtchouk**. ⚠ Etiqueta **Medido, no Probado**.
⚠ Y donde este README diga que el lado probabilístico "descansa en un solo parámetro":
eso vale para **esa rama**, no para el teorema, que tiene **dos** hipótesis de host.
Detalle: `port_sigma_julia_2026-08-13.md` §8.

⚠ **La alarma de deriva de `ϱ_typ` NO está pendiente**: `TD_leyk` (11/08 18:50, posterior a
`TD_lambda_deriva`) muestra que **`ϱ_typ → 1` es la firma de *cualquier* ley `1/k`** ⟹ la
subida `+0,046/k` no discrimina nada. Los datos de `E[s²]` valen; su lectura no.

##### ★★ Ψ-q resuelto EXACTO en el host puro (2026-08-13)

En `G(m,½)` los grados internos de un `S` de tamaño `y` dependen **sólo de las `C(y,2)`
monedas de adentro de `S`** ⟹ la ley conjunta es la de `G(y,½)` y **`Ψ_q` no depende de
`m`**. Por caracteres sobre `(Z_q)^y`, exacto y `O(y^{q−1})`:

```
q=3   y:   4     5     6     7     8      9      13    17    20
     Psi3: 8.00  1.97  1.591 0.884 1.037  1.0055 1.000 1.000 1.000
q=5:  Psi5 -> 1 (mas lento)        q=4:  Psi4 -> 2 EXACTO (paridad del handshake)
```

⟹ **Ψ-q vale para `q` impar**, y **la falla del 2026-08-08 era `y = 6` y nada más**: ahí el
valor **verdadero** es **1,5907**, contra una banda que se había puesto en `[0,85, 1,15]`.
El `Ψ₃ = 1,883` medido entonces cae sobre el exacto del ensemble (1,9133). **El mecanismo
nunca estuvo en duda; la vara estaba mal puesta.** Para `q` par la desviación es la
constante exacta `1/P[suma par] = 2`, no falta de equidistribución. Y el test diseñado esa
misma mañana (convergencia en `m`) medía **la variable equivocada**: `r_q` es constante en
`m`. Detalle: `Psiq_resuelto_2026-08-13.md`. Falta el host **bajo el perfil**
(`Psiq_perfil_2026-08-13.md`, criterio prefijado, corriendo).

##### ★★★ `δ*` valía 0,0356, no 0,0249–0,0302 — y el `λ` que ata no es 3,6

Dos correcciones a lo que este README declaraba (`delta_star_gamma_2026-08-13.md`):

**(a) `δ*` es una CURVA en `γ`.** `Hcola_layercake` §3 autoriza `γ → 0` pagando
`w₃ = O(c/γ)` **constante**, pero sólo se habían evaluado `γ ∈ {0,02, 0,01, 0,005}`:

```
gamma    0.02     0.01     0.005    0.002    0.001    -> 0
delta*   0.01417  0.02488  0.03024  0.03345  0.03453  0.035596     sup = 0.0356
vs vara   0.73x    1.29x    1.57x    1.73x    1.79x    1.85x
```

Controles: `K(0,614) = 0,557317` exacto contra numpy, los dos `δ*` publicados reproducidos,
**dos implementaciones independientes** a 6 decimales, **spread de grilla = 0,0**, y el
binding **invariante** (`s = 0,500`, `t = 0,6225`) en las nueve filas.
⚠ Trampa de símbolos: en `δ = min(2γ₀, ½, C−c−½, w₃/16−c, 3/2−c)` de layercake §2(v),
**`γ₀ = cκ̃/4` es el gap de gemelos**, no esta `γ`. Leerlo mal hace creer que `δ ≤ 2γ`.

**(b) El `λ` que ata es 2,56 (base 7,106), no 3,60 (9,304).** El binding de la conjunta está
en `p = 0,8112` / `t = 0,6225` — el mismo `t ≈ 0,624` que ya escribían `perfil_capas` §5 y
`teorema_RAM`. El `p = 0,6125` con `λ = 3,60` es el **borde de la zona libre**, donde
**satura la mejora**: es el estudio de **techo**, otro objeto.

| | `p` | `t` | `λ*` | base pedida |
|---|---|---|---|---|
| **binding de la conjunta** (fija `δ*` HOY) | **0,8112** | **0,6225** | **2,56** | **7,106** |
| borde de la zona libre (donde SATURA la mejora) | 0,6125 | 0,225 | 3,60 | 9,43 |

**(c) La diagonal NO abre esto, con número.** Holgura de cada `λ` sobre el mínimo, en el
binding: `λ=1` **+17,9 %**, `λ=1,5` +4,4 %, `λ=2` +0,8 %, **`λ=2,5` +0,01 %**, `λ=3` +0,25 %,
`λ=3,6` +1,07 %. Y `λ_bind(p)` **nunca baja de ~2,16** (`p` de 0,505 a 0,97 ⟹ 4,58 a 2,16):
la arquitectura vive **estructuralmente off-diagonal**. Además mejorar la diagonal **sube el
piso heredado** `1/log₂B` ⟹ juega en contra.

**(d) Y el mínimo es PLANO ⟹ es una ENVOLVENTE, no una cota puntual.** Mejorar sólo
`λ = 2,56` no compra nada porque `λ = 2,5` está a 0,01 %. Para ganar 1 % en `ymax` hace falta
mejorar `h(λ)` ~2,6 % en **toda** la banda `λ ∈ [2,3]`. **Esto ENDURECE el cierre**: "cuelga
de UNA cota" era optimista.

✗ **Ruta propia descartada con criterio prefijado**: cubrir la franja de `t` chico con otro
mecanismo **no compra nada** (`δ*` idéntico para todo `t₀ ≤ 0,6`). El binding está arriba.

**Las tres rutas de margen internas, todas con veredicto:**

| ruta | veredicto |
|---|---|
| subir `ℓ/y` | **no existe**: `ℓ/y = 1` sólo donde el peso binomial `H(s) → 0` |
| mejorar `K(p)` | **externa**: es mejorar la envolvente `R(k, λk)` en `λ ∈ [2,3]`, problema abierto |
| lado azul del candidato | **no es margen**: el Lema 11 ya es bicolor (es molienda) |

⚠ **Registro de dos autocorrecciones**: un primer estudio dio "la ruta `K(p)` satura en
+26 %", artefacto de fijar `p₀ = 0,70` (el binding llegaba a **ese borde artificial**). E
ídem una palanca `dδ*/dK = 7,4`, artefacto de la forma de la rampa: la real es **0,66**, y
la cruzan dos mediciones independientes.

##### ★★★ P1 en el host puro: la dicotomía RESUELTA por cómputo exacto (2026-08-13, madrugada)

P1 es el único eslabón sin probar de (TD). La jugada que destrabó Ψ-q, aplicada a P1
(`p1_puro.jl` + `p1_puro_dp.jl`, `P1_puro_2026-08-13.md`):

- **Identidad**: el aparato de P1 por core depende de `C(k,2)+2k` monedas y el **estrato es
  vacuo** en el ensemble ⟹ `T/ΣH` en `G(m,½)` **no depende de `m`**; `σ = (−1)^{(α−a₁)+deg₁}`
  en forma cerrada. Gate MC contra host perezoso: **8/8** dentro del error.
- **Exactos hasta `k=8`** (DP con canonicalización, valida la enumeración bruta a 7 dígitos
  y corre en segundos; `ratio(5) = 1/9` exacto):

```
k        3       4       5       6       7       8
ratio  0.1163  0.0644  0.1111  0.1270  0.0939  0.0665
tasa   0.341   0.401   0.577   0.662   0.674   0.679     (vara 0.947)
```

> **La tasa converge a ≈ 0.68 y el ratio decae GEOMÉTRICO** (cocientes ×0.739, ×0.708 → la
> propia tasa) ⟹ **P1 en el host puro cierra TÉRMINO A TÉRMINO, margen 28 % sobre la
> vara.** El escenario malo (`ratio → const`, cruce en `k≈38` — el eco de la alarma de
> `ϱ_typ`) queda **refutado por cómputo exacto** hasta `k=8`.
> Consistencia: curva minada rms 0.59–0.68; `Σ^{1/k} = 1.61–1.65 ⟹ ϱ ≈ 0.61–0.65`.

Y **P1 sobre la curva quedó medido por minado** de los JSON ya validados (`P1_curva` §4bis):
tasa ≤ 0.82 en todo `w,k`, **sin deriva** (0.821 → 0.803 → 0.811), `twin` en 0.995.

##### ★★ (EB-cond) reducido a UNA condición nombrada, y su medición CUMPLE (2026-08-13)

`(EB-cond)` = *el perfil es cerrado bajo rebanado por trazas* (`EB_cond_2026-08-13.md`). Las
cuatro condiciones del perfil restringidas a `P` son **el mismo objeto** (correlaciones de
orden corrido en `L`) ⟹ **(EB-cond) ⟸ (H_w-cond)**, una sola condición, con
**auto-similaridad** (punto fijo de la recursión). **(F1) probado** para `gnp` (Chernoff +
unión). Medición (K1)–(K3), 1000 cores/celda (`verificar_EB_cond.py`):

```
                Lj:   0      1      2      3      4        cola P[R>2]
gnp  mediana        0.962  0.968  0.968  0.965  0.965      0 0 0 0 0     ← PLANO (K1 ✓)
spread              1.747  1.340  1.167  1.073  1.025      0.08 0 0 0 0  ← REGULARIZA
cliques             ~19.5 → 17.6                           0.60–0.64     ← saturado (K2 ✓)
```

**(K3), el hallazgo**: en `spread` el rebanado **regulariza** — separa parcialmente los
bloques y cada sub-bloque es más homogéneo ⟹ para estructura mansa, el rebanado **mejora**
el perfil. `(H_w-cond)` tiene al rebanado de aliado.

##### ★ Los dos abiertos de (RAM) son ahora UNO (la observación unificadora)

> *Una propiedad que vale sobre el objeto libre, necesitada sobre el condicionado*:
> P1 = familia libre → compatible; (EB-cond) = host → población rebanada. En el host puro
> los dos están resueltos **exactos**. Lo que queda de (RAM) es **la transferencia
> puro → perfil** — una sola clase de enunciado, dos instancias, con evidencia medida a
> favor en las dos. Plan de 5 iteraciones y tablero: `plan_5it_2026-08-13.md`.

##### ★★ (EB-Ψ) el 2026-08-13: el único criterio fallado resuelto, y (EB-cond) reducido

`(EB-Ψ)` estaba reducido a **un** ítem, `(EB-cond)`, y arrastraba **un criterio fallado**,
`(E2)`. Los dos se movieron.

**(a) `(E2)` fallaba por la estadística, y la causa quedó AISLADA.** Pedía que el
contraejemplo (unión de `ω` cliques) diera `R ≥ 5×` el del sano, evaluado con la **media**
sobre 40 cores: `ω=32` dio 3,0× ✗. Pero `(EB-Ψ)` dice *"para todos salvo `m^{−δ}`"* — es un
enunciado **sobre la cola**, y se midió el centro. Con `T := P[R > 2]` (y el 2 es la propia
cota `ε₂ ≤ 2·2^ℓ/m`, el mismo tope que `(E1)` ya usaba, no una vara nueva):

```
                                  media   mediana   T = P[R>2]
sanos, m = 256..2048              ~0.965   ~0.963    0.00000   (max R ~ 1.30)
cliques w=8/16/32/64 (m=2048)   235/124/24/9         1.00 / 0.88 / 0.61 / 0.36

AISLAR LA CAUSA — la configuracion EXACTA donde (E2) fallo:
  m=512, w=32:  media 3.611  (debajo de la vara 5x)  pero  T = 0.5867  vs 0 en sanos
  m=1024      : media 8.217                                T = 0.5850
  m=2048      : media 16.800                               T = 0.5833
```

**No era `m`, no era `ω`: era la media.** `T` es constante en `m` (propiedad estructural),
mientras la media crece porque mezcla la cola con el bulto. ⟹ la suite pasa entera:
`(E1)` ✓ · `(E2)` ✓ por cola · `(E3)` ✓ exacta (`1,6e-15`) · `(E4)` descriptivo.
Detalle: `EB_cola_2026-08-13.md`.

**(b) `(EB-cond)` reducido: no es mecanismo nuevo, es una CLAUSURA.** El Lema EB-L² usa del
host **una sola cosa**: `ε₂(F) ≤ 2·2^ℓ/m`. La recursión lo aplica a la población
condicionada `P = {u : traza(u,L) = π*}`, así que

> **`(EB-cond)` = `(EB-Ψ)` aplicado a `P`**, o sea *el perfil es cerrado bajo rebanado por
> trazas*.

Y eso localiza la dificultad: **en `G(m,½)` es exacta y gratuita**, porque las aristas
`u–L` y las aristas internas de `P` son **conjuntos disjuntos** ⟹ `G[P] ~ G(|P|,½)` exacto
(la misma identidad estructural que hizo exacto a `Ψ_q`). ⟹ toda la dificultad es que el
**rebanado seleccione estructura** donde el perfil no la tenía, y eso es medible.
Detalle y criterio prefijado: `EB_cond_2026-08-13.md`.

##### ★★ Robustez: la vida útil es 2,4× mayor de lo que este README decía

La vara (Ramsey **diagonal**) y `δ*` (**off-diagonal**) salen de la **misma** `G` de GNNW y
juegan al revés: el piso sube **1,7× más rápido** que `δ*`, y por eso hay break-even incluso
dentro del interfaz de books. Pero el `B = 3,6719` se calculó con `γ = 0,01`, o sea con el
`δ*` **más bajo**. Reparametrizado (`robustez_gamma.jl`; control `η_crit = 0,662` y
`B = 3,6719` reproducidos exacto):

```
gamma    0.01     0.005    0.002    0.001
delta*   0.02488  0.03024  0.03345  0.03453
B diag   3.6719   3.5643   3.5058   3.4873
margen  -3.35 %  -6.18 %  -7.72 %  -8.21 %   <- cuanto puede MEJORAR el 3.7992 vigente
```                                              antes de que el piso nos alcance

El salto CGMS→GNNW fue **4,8 %**: con la ventana declarada de 3,4 % el teorema **no**
sobrevivía a otro salto igual; con **8,2 %** sí. ⟹ **se cae la razón de urgencia** que
`estado` §7.4(i) daba para el manuscrito. Lo que **sube** es la razón de contenido: el
enunciado paramétrico hay que escribirlo con `δ*(γ)` y con `λ = 2,56`
(**`teorema_RAM` §0.16bis, reescrita**), donde `δ*` deja de ser un número del teorema y pasa
a ser el valor de un programa de optimización con `A(·)` de entrada ⟹ **el enunciado no
caduca cuando Ramsey mejore**.

**Lo que quedó validado en el camino:**

- **La optimización conjunta `(w,t)` quedó hecha** — nunca se había implementado; los dos
  scripts barrían `ℓ/y` como parámetro libre. Con peso `C(y,w) = m^{c·H(s)}` y nivel de
  side-swap `ℓ/y = max(s, 1−s)`: **peor punto en `s = ½` exacto** ⟹ `s = ½` pasa de
  supuesto a **derivado** (ahí el peso es máximo y el nivel mínimo, y pican juntos).
- **`δ*` no es artefacto de discretización**: `K(p)` refinado **100×** se mueve `≤ +0,00004`
  y siempre del lado conservador. Importaba porque `K(p)` discretiza un máximo (`μ`) y un
  **mínimo** (`λ`), y el segundo sesga hacia arriba.

**Otras líneas:**

- **Línea `k`-swaps**: viva, prioridad baja. `c*_k < c_k → ∞` derivado, falsificador C2 sin
  activar; cae por un hueco de `log m` en la única rama estructural disponible a escala
  `ω(log m)`.
- **Medición: ★ 108/108 CERTIFICADOS — COMPLETA** (2026-08-13: 95/96/98 en 69/69/43 min y
  `idx 99` — F=17, 34 grados — en 2,5 h). ⚠ La receta
  importa: los 4 pendientes estuvieron **22,5 h cada uno sin decidir** por correr **en
  paralelo** (1,8 threads efectivos) y con `--ilp-time` en `1e8`, o sea **sin tope por
  consulta** ⟹ los cuatro adentro de la **primera** consulta dura. **Concentrado** — un
  punto, 10 workers, `lb0 = F_previo`, paridad exacta (`d` impar ⟹ tamaño par) —: **69 min**
  cada uno. Sólo **5 de 32** consultas son duras (`d ∈ [8,13]`); 21 salen en 0,0 s.
  **Chuffed para esto: idea cerrada en negativo** — su 1,47× en UNSAT no sobrevive a que
  CP-SAT paralelice; sirvió de reconocimiento del rango duro.
- **Infraestructura**: núcleo de medición portado a **Julia** (§15.4quinquies).

#### 15.1 Contribución pública

**★ Paper publicado en arXiv — [arXiv:2608.08169](https://arxiv.org/abs/2608.08169)**
(enviado 2026-08-08, anunciado 2026-08-10 ~20:00 ET): *Sharp asymptotics for regular induced subgraphs
of type-based random graphs* — `math.CO` + cross-list `math.PR`, licencia
default de arXiv, endorsement de Brendan McKay. Anunciado en el foro
([erdosproblems.com/82](https://www.erdosproblems.com/82), comentario del 2026-08-11 14:04).
Contenido: Teorema A (`f(n) ≤ (√(2e)+o(1))√n = 2.3316…√n`,
45 % de mejora sobre Dyson–McKay), Teorema B (toda la familia por tipos cumple
`F ≥ (√(2e)−o(1))√n` c.a.s.) y Corolario C (`√(2e)` es óptima para la familia: cualquier
mejora ulterior debe salir de las construcciones por tipos). Declaración de uso de IA en
los agradecimientos. Paquete y checklist: `paper/arxiv/`.

**Contexto de prioridad**: McKay confirmó por mail (2026-08-08) que Dyson–McKay preparan
una v2 con `f(n) ≤ 2.424√n` — hicieron "los mismos dos cambios, por la misma razón", pero
`2.424 > √(2e)`: nuestro valor sigue siendo el mejor, y el Teorema B les pone el techo.
El timestamp del envío asegura la prioridad. McKay cargó él mismo el endorsement.

**Dataset de los 106 certificados**: grilla regenerada **completa** (108 puntos,
`transicion_heterogeneidad.py --seed 82`, ahora guarda cada grafo en el JSON, campo
`grafo_hex`; lectura: `F/pred ≈ constante` en toda la grilla, consistente con el Teorema B);
repesca de certificación **COMPLETA: 108/108 al 2026-08-13** (`idx 99` corriendo con la receta
concentrada; ver §15.0). Al cerrar se publica como gist con README, verificador
independiente (`verificar_106.py`) y el solver. Paquete: `paper/gist_106/`.

**Comentario publicado en [erdosproblems.com/82](https://www.erdosproblems.com/82)**
(07-ago-2026), respondiendo el pedido de Brendan McKay de un test rápido de extensión por
un vértice:

- **Método**: los únicos `T` peligrosos son los de spread inducido ≤ 1, cada uno aporta una
  sola cláusula prohibida sobre la vecindad nueva; los órdenes ≥ 8 van perezosos (CEGAR)
  con SAT exacto. Segundos por grafo.
- **Resultados**: 66/66 grafos de la muestra de orden 29 certificados no-extensibles a 30;
  censo de **10.000 grafos**: cláusulas en `[4.467, 5.343]` contra el umbral `≈ 1.276`
  bajo el cual una extensión tendría chance — ninguno debajo. Evidencia de `G(7) = 30`
  exacto (con la cautela de que la muestra no es la colección completa).
- **Código público**: [gist con README + extensor + verificador](https://gist.github.com/arielelevy/0968dfbd5395921ea73a725259c3d36c),
  ejecutable end-to-end. Declaración de uso de IA incluida.

#### 15.2 Los dos teoremas en construcción

**(a) La constante exacta de la familia por tipos — ★ ESCRITO Y ENVIADO A ARXIV
(2026-08-08, ver §15.1).** Dos enunciados, una sola cuenta leída en las dos direcciones:

> **A (superior)**: `f(n) ≤ (√(2e)+o(1))·√n ≈ 2.34·√n` (DM publican 4.257; su v2 en
> preparación llega a 2.424).
> **B (inferior, misma constante)**: todo modelo tipo graphon cumple
> `F ≥ (√(2e)−o(1))·√n` c.a.s. ⟹ **`√(2e)` es óptima para toda la familia**; bajar de
> ahí exige salir de los graphon.

Mecanismo de A: en la escala que domina la integral (`s² = Θ(1)`) rige la curvatura
**local** `1/(2λ(1−λ))` vía la forma cuadrática exacta `yᵀQ_H y` integrada por
determinante; los autovalores típicos de `A_H` dan la mezcla ideal para todo `H` (ratio
verificado numéricamente: `0.962 → 0.992` al crecer `k`) y la traza acota los extremos en
`O(1)` direcciones, constante en `k`. B sale del mismo umbral: el primer momento es
**crítico exactamente en `y = m^{1/2}` con ventana `m^{−1/4}`** — que coincide con el
`s² = Θ(1)` de A, por dos derivaciones independientes.

**Estado: sin huecos de arquitectura.** L1 y L3 probados; L2 estándar con control que
reproduce el Lema 2.3 de DM; Prop 3.4 (la constante) **probada** con doble control;
Prop 3.5 (ralo + empalme) **probada** con constante explícita `M > max(6.51, 1/ε₅)`;
Prop 3.6 (outliers) resuelta con `δ = (log k)^{−1/2}`; Prop 4.2 (segundo momento)
**probada** vía Efron–Stein + ultra-log-concavidad, **sin CLT local**. Dependencias
externas verificadas rango por rango (McKay–Wormald 1991 para `d = o(√k)`,
Liebenau–Wormald 2024 para el medio, McKay–Wormald 1990 para denso) — ⚠ citar sólo a
Liebenau–Wormald dejaría un hueco en `c₄log k ≤ d ≤ √k`. **Escrito (9 páginas, 1 figura),
compilado limpio y enviado**: `paper/arxiv/erdos82_arxiv.tar.gz`.
Vías evaluadas y **cerradas**: mejora puntual-en-y (tope 4.2494) y factor de gran desvío
de `ā` (sólo polinomial). Detalle: `documentos/paper_type_based_formal_EN.md`.

**(b) La reducción por retención** *(reemplaza a toda la familia H — (H) y (H′)
refutadas con certificado, (H″) falsa a escala, (H‴) vacua; razón estructural: targets
exactos contraen el spread pero chocan con paridad, targets con ventana evitan la
paridad pero no contraen — punto fijo en spread ≈ 2)*.

> **Paso de contracción**: un inducido de tamaño `≥ ρm` con `spread ≤ θ·spread`.
> Con **pendiente** `p = log(1/θ)/log(1/ρ)` y el endgame medido (`F ≈ 1.4·m^{2/3}` en
> spread 1), la iteración en dos fases da `f(n) ≳ n^{(1−1/p)·(2/3)}`. Luego
> **`p > 1` ⟹ #82 resuelto**, la selección **aleatoria** da `p = 1` clavado (umbral
> inútil), y `f ≤ 4.26√n` (DM) fuerza `p ≤ 4`.

**#82 queda reducido a superar la selección aleatoria por un `ε` en la pendiente.**
Medido (mínimos certificados, aleatorios y adversariales): **`p ∈ [1.8, 5.2]`**, y la
retención adversarial de un halving da 0.70 / 0.708 / 0.75 en `m = 20/24/28` contra el
umbral 0.5. El pelado por cores (algoritmo demostrable) alcanza retención 0.749 media
contra el óptimo exacto 0.817. **Probado para la familia tipo graphon**: pendiente 2
exacta por cancelación grado–pérdida, y `F ≥ m^{1/2−o(1)}` iterando bandas + conteo, que
se toca con la cota de DM. Detalle: `documentos/teorema_pendiente_2026-08-07.md` y
`documentos/nota_reduccion_retencion_2026-08-07.md`.

#### 15.3 La medición decisiva y `(BOOT′)`

- **`m = 48`: decaimiento de la serie REFUTADO.** Mínimo denso ≥ 22 (CP-SAT); `d=11`:
  `F = 23` exacto. `F/m^{2/3} ∈ [1.67, 1.74]`, arriba de la banda 1.36–1.53.
- **`m = 64`: CERRADO — `(BOOT′)` sobrevive** (07-ago-2026, 12/12 puntos, VM `erdos2`,
  CP-SAT, 2,5 h por punto). El criterio de decisión anotado era "exacto denso ≥ 20 ⟹
  `(BOOT′)` viva; ~16 ⟹ la serie cae":

  | `d` | `F` (semillas) | `F/m^{2/3}` |
  |---|---|---|
  | 15 (ralo) | 26, 27, 28 | 1.625–1.750 |
  | 28 | 22, 22, 23 | 1.375–1.438 |
  | 29 | 20, 22, 23 | 1.250–1.438 |
  | 30 | 20, 21, 22 | 1.250–1.375 |

  **Mínimo denso `F = 20`, ratio 1.250.** El 16 era artefacto de búsqueda saturada, tal
  como se sospechaba. Serie final **1.25–1.53** de `m=20` a `m=64`: plana con deriva leve,
  no decayendo a 1.00. Y hay margen extra a favor: todos son `cert=False`, o sea **cotas
  inferiores**, mientras que los puntos chicos de la serie estaban certificados — comparar
  certificado contra cota inferior **subestima** `m=64`, así que el 1.250 es un **piso**.
  ⚠ No relanzar `spread1_scaling --ns 96,128`: más cotas inferiores débiles a `m` grande
  exagerarían el decaimiento por artefacto, que es justo el error recién corregido.
- La escalera de ventanas (medida, certificada a escala): targets con ≥ 2 valores dan
  tamaño lineal (ventana 1: `0.55m` en `G(36,1/2)`, `0.57m` en `G(44,1/4)`); la ventana 0
  colapsa. **Toda la dureza de #82 es el último escalón de ventana.**
- **★ `(BOOT′ v2)` — la forma suficiente con el Teorema A propio**: con
  `f(m) ≤ (√(2e)+o(1))√m`, alcanza **`F ≥ 2.34·√m`** en la ventana estrecha (cualquier
  constante `> √(2e) = 2.3316`). El umbral empírico `1.4·m^{1/6} > A` queda en
  **`m ≈ 34`** — región ya medida: `m=48` min denso `≥ 22` vs objetivo 16.2 ✓;
  `m=64` `≥ 20` vs 18.7 ✓. La comparación `F/√m` es estructuralmente posible desde
  `m ≈ 34`, y certificar el `≥ 20` de `m=64` es un punto en la región viva.
  ⚠ Muestras que cumplen no prueban el ∀ de la clase — sólo dejan de refutar, con margen.
  Detalle: `historia/mapa_archivo_2026-08-15.md` §5.

  La foto de la carrera — la serie medida (arriba, plana: la escala `m^{2/3}` de KSW)
  contra lo que `(BOOT′ v2)` necesita (abajo, decayendo como `2.34·m^{−1/6}`); los puntos
  `m = 48, 64` de la serie son **pisos** (cotas inferiores, no exactos):

  🔵 **azul = la serie medida** (`F/m^{2/3}`, mínimo sobre `d`; `m = 48, 64` son pisos) ·
  🔴 **rojo = el objetivo de (BOOT′ v2)** (`2.34·m^{−1/6}`, decayendo):

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#1565c0, #c62828"}}}}%%
xychart-beta
    title "F/m^(2/3), minimo sobre d  —  medido vs objetivo (BOOT' v2)"
    x-axis "m" [20, 24, 28, 32, 36, 48, 64]
    y-axis "F / m^(2/3)" 1.0 --> 1.8
    line [1.36, 1.44, 1.53, 1.50, 1.46, 1.67, 1.25]
    line [1.42, 1.38, 1.34, 1.31, 1.29, 1.23, 1.17]
```

  Desde `m ≈ 24` la serie medida corre **por encima** del objetivo, con margen creciente
  salvo el piso de `m=64` (aún sin certificar; la repesca lo está subiendo).

#### 15.4 Infraestructura vigente

- **Backend `exact_F_cpsat.py` (OR-Tools CP-SAT), validado 10/10**: 2.5× en probar
  infactibilidad, 10–300× en testigos vs Gurobi-indicadoras. Gurobi queda para
  `computeIIS`. SAT puro con totalizers: descartado por benchmark.
- **VM Azure**: `erdos` (16 cores, `ERDOS_GROUP`) y `erdos2` (80 cores, **`ERDOS_WUS2`** —
  west US 2; ojo que el resource group **no** es `ERDOS_GROUP`, y ese fue el motivo de un
  `ResourceNotFound` al apagarla). Cola autónoma con sync a blob (`erdosres5121/resultados`)
  y auto-deallocate. Clave y credenciales en `secretos/` (fuera de git). **Ambas
  deallocated** al 07-ago-2026.

#### 15.4bis El programa T1 + T2 hacia #82, y la tecnología que ya existe

```
T1 (rama fluctuante) + T2 (paso de contracción) = #82
```

> **T1**: todo grafo de spread acotado tiene `F ≥ m^{2/3−o(1)}` — sería la **primera cota
> superlogarítmica para una clase natural**. Evidencia: `F ≈ 1.4·m^{2/3}` en spread 1,
> exactos certificados hasta `m=48`, robusto bajo minimización adversarial.
> **T2**: todo grafo tiene un inducido con `≥ r·m` vértices (`r > 1/2`) y la mitad del
> spread. Evidencia: retención adversarial `0.70 → 0.75 → 0.80 → 0.796` (`m = 20…44`),
> estable y muy por encima del umbral; el pelado por cores alcanza 0.749 vs óptimo 0.817.

★ **La dicotomía que T1 necesita ya está desarrollada y publicada**: Kwan–Sah–Sauermann–
Sawhney (Forum Math. Pi 2023, demostración de la conjetura de Erdős–McKay) proceden vía
una *"additive structure dichotomy on the degree sequence"* — RLCD chico ⟹ los vértices
caen en pocos **buckets** de grado casi igual (nuestro caso casi-gemelos/blow-up, donde el
proyecto ya tiene el caso resuelto); RLCD grande ⟹ **CLT local** (lo que el conteo
necesita). Distancia real: ellos controlan `e(G[U])` (escalar cuadrático), T1 pide el
**vector de grados completo** constante. Programa detallado, con las vías de ataque y las
referencias operativas: `documentos/programa_T1_T2_2026-08-07.md`.

##### Avance de T1 — 07-ago-2026 (`documentos/T1_dicotomia_gemelos_2026-08-07.md`)

**Probado** (elemental, no encontrado en la literatura):

> **Lema A1**: una clase de gemelos exactos de tamaño `τ` es clique o independiente, luego
> **todo** subconjunto suyo es regular ⟹ `F ≥ τ`.
> **Lema A2**: `τ` vértices con vecindades mutuamente `s`-cercanas en Hamming ⟹
> `F ≥ (τ−1)/(2(s+1))`. Prueba de diez líneas: fijar `u₀` y partir `T` por su vecindad;
> en la parte no-vecina el grado máximo es `≤ s` (da un independiente grande), en la vecina
> el complemento tiene grado máximo `≤ s` (da un clique grande). Ambos son regulares.

**Cerrado con razón** (resultado negativo sobre la propia ruta): la dicotomía **métrica**
(bolas de Hamming) **no funciona** — el Caso A necesita `s` constante y el Caso B necesita
`s ≈ d = Θ(m)` (separación grande ⟺ codegrees chicos, y para imitar al aleatorio hace falta
`codeg ≈ d/2`). No hay `s` que sirva a los dos lados. Corolario conceptual: **los gemelos no
son el enemigo** — vecindades iguales dan grados iguales en todo `S`, o sea que *ayudan*.

**Medido — los testigos son genéricos** (`anatomia_testigos.py`, testigos máximos
certificados en spread 1): `d_reg/d_host = 0.517` de media y se verifica `d_reg ≈ d·|S|/m`
(el testigo tiene el grado **medio**, no uno extremo); `dist(S)/dist(host) = 1.015` (las
vecindades dentro del testigo **no** son más parecidas que en el host). Consecuencias: muere
la ruta algorítmica (no hay estructura que seguir), se refuerza la ruta de
conteo/anticoncentración, y se **desactiva** la interpretación del `0.5` que el proyecto
arrastraba de la familia H: `d_reg/d_host = |S|/m ≈ 1.4·m^{−1/3} → 0`, no es constante.

★ **Medido — el conteo lo gobierna un determinante de codegrees** (`abundancia_det.py`,
conteo exhaustivo contra predicción). Para `S` aleatorio de tamaño `y` el vector
`(deg_S(v))_{v∈S}` es intercambiable con `σ² = Var`, `ρ = Cov`, y `ρ` es a primer orden
`q(1−q)·codeg(u,v)`: la matriz `(A²)_{S,S}`. La covarianza de las `y−1` diferencias es
`(σ²−ρ)(I+J)`, con `det = (σ²−ρ)^{y−1}·y`, y el CLT local en `ℤ^{y−1}` da

```
log N_y ≈ log C(m,y) − (y−1)/2·log(2π(σ²−ρ)) − ½·log y + [y par]·log 2        (*)
```

| modelo | desvío medio | **sd** | rango |
|---|---|---|---|
| binomial (el viejo) | +0.693 | 0.510 | [−0.26, +1.55] |
| determinante | +0.143 | 0.388 | [−0.62, +0.59] |
| determinante + paridad | −0.273 | **0.160** | [−0.62, +0.12] |

La dispersión cae **3,2×** y desaparece la **deriva** (el modelo viejo se degradaba de +0.7
a +1.5 al crecer `y`; el nuevo no): lo que queda es un corrimiento constante, no un error de
forma. El término de paridad está **demostrado, no ajustado**: `Σ_{v∈S} deg_S(v) = 2e(G[S])`
es par, luego el vector de grados vive en un subretículo de índice 2; `y` par duplica la masa,
`y` impar exige `d'` par y el factor se cancela. Razón par/impar = 2 exacta, medida
**1.043 × log 2**. Control independiente: `σ² = y·p(1−p)(1−y/m)` (hipergeométrica) predice
1.17 a `m=20, y=8` contra 1.169 medido.

> **Reducción de T1.** Como `σ²−ρ ≍ y` (y `σ² ≤ y/4` siempre), el umbral de `(*)` sigue
> dando `y ≍ m^{2/3}`; sólo se mueve la constante. Luego **T1 ⟸ (a)** varianza efectiva
> `O(y)` — *automático* — **más (b)** ausencia de degeneración de retículo más allá de la de
> paridad. Y **(b) es exactamente un enunciado inverso de Littlewood–Offord / RLCD**, la
> tecnología de KSSS. T1 pasa de "hay que inventar un argumento" a "hay que aplicar una
> herramienta que existe, a un enunciado concreto". Confirma además que la dicotomía correcta
> es **aritmética**, no métrica.

Esto **no toca el paper**: `(*)` corrige por un factor `O(1)`, invisible contra la escala
exponencial que fija la constante `√(2e)`.

#### 15.4ter La línea (RAM) — la primera cota no heredada de Ramsey (2026-08-08)

**Objetivo**: `f(n) ≥ (½+δ)·log₂ n − O(1)` — la primera cota
inferior de `f` cuyo **mecanismo no es Ramsey** (swaps, steering, conteo directo de
inducidos regulares). La ventana de `δ`: superar el piso heredado `0.5192·log₂n`
(GNNW 2024) exige `δ > 0.0193`. En la **v1 condicional** el techo `c < 1/log₂3` daba
`δ < 0.1309`; en la **v2 incondicional** el techo real lo fija la dicotomía conjunta:
`δ* = 0.0249–0.0302`
(`documentos/piso_GNNW_2026-08-09.md`). Documento de entrada:
`documentos/consolidacion_RAM_2026-08-08.md` (la cadena completa con cuantificadores).

> **Estado al 2026-08-10**: la versión **incondicional** (v2) quedó con
> `δ ∈ (0.02, ~0.03)` — el techo real lo fija la dicotomía conjunta, no `1/log₂3`.
> **C1 resuelta** (`C1_energia_TD_2026-08-09.md`) y **residuo cerrado** por el Lema RES
> (`residuo_bloques_2026-08-09.md`): no queda ningún asterisco de idea, sólo molienda.
> ⚠ **Vara paramétrica** (`teorema_RAM` §0.16, **reescrita 2026-08-13**): la vara `0.0192`
> es `1/log₂B − ½` con `B = 3.8`. El break-even correcto es **conjunto** —las dos
> constantes salen de la misma `G` de GNNW— y vale **`B = 3.6719`** (margen **3.4 %** — ⚠ con
> `γ = 0,01`; con `γ = 0,001` es `B = 3.4873`, margen **8,2 %**), no
> `3.70–3.745` (que fijaba `δ*` mientras movía `B`). La rama de sesgo **compone** con
> mejoras de `B` vía el interfaz de books, **pero no al mismo ritmo**: el piso sube
> **1.7× más rápido** que `δ*`, así que hay carrera incluso ahí y la perdemos — despacio.
> La de conteo es ciega a `B`, y eso es estructural, no redaccional (unión-de-cliques
> refuta "piso + δ′" host-free). Por eso la contribución primaria es el **mecanismo**.

**La brecha de #82 — lo probado en ~46 años, en un gráfico** (escala log-log:
`x = log₂n`, `y = log₂f`). Arriba: la cota superior — **Teorema A propio (Levy 2026),
`f(n) ≤ 2.3316·√n`** — una recta de pendiente ½. Abajo: la cota inferior — **heredada de
Ramsey**: Erdős–Szekeres 1935 daba `½·log₂n`; tras CGMS (Annals 2026) y la optimización
de Gupta–Ndiaye–Norin–Wei 2024 (`R(k,k) ≤ 3.8^{k+o(k)}`, arXiv 2407.19026), el piso
vigente es `(0.5192−o(1))·log₂n`. Y la ruta Ramsey entera tiene **techo**: la construcción
probabilística de Erdős da grafos con `max(ω,α) ≤ (2+o(1))·log₂n`, así que todo argumento
que pase por `F ≥ max(ω,α)` vive en la banda `[0.519, 2]·log₂n` y **ni una cota de Ramsey
perfecta resuelve #82**. Ésa es la justificación estructural del programa: #82 exige un
mecanismo no-Ramsey, que es exactamente lo que (RAM) construye:

🔵 **azul = cota superior** (Levy 2026, `2.3316√n`) · 🟠 **naranja = techo de toda la ruta
Ramsey** (`2·log₂n`, Erdős 1947) · 🔴 **rojo = piso heredado vigente** (GNNW 2024,
`0.5192·log₂n`) — la banda naranja–roja es todo lo que Ramsey puede dar:

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#1565c0, #ef6c00, #c62828"}}}}%%
xychart-beta
    title "Cotas probadas de f(n) — log2 f  vs  log2 n"
    x-axis "log2 n" [8, 16, 24, 32, 40, 48, 56, 64]
    y-axis "log2 f(n)" 0 --> 35
    line [5.2, 9.2, 13.2, 17.2, 21.2, 25.2, 29.2, 33.2]
    line [4.0, 5.0, 5.6, 6.0, 6.3, 6.6, 6.8, 7.0]
    line [2.1, 3.1, 3.6, 4.1, 4.4, 4.6, 4.9, 5.1]
```

**Zoom del piso — cómo lo levantaría la campaña.** A la escala de arriba, la subida de
(RAM) es invisible (+0.28 en `log₂f` contra el piso GNNW): ésa es exactamente la
dimensión del problema. En el zoom: abajo el **piso heredado** (`0.5192·log₂n`, GNNW 2024
); al medio la subida de **(RAM)** (`(½+δ)·log₂n`,
`δ = 0.13` — paralela, apenas arriba, pero con **mecanismo propio**: publicable exige
`δ > 0.02`); arriba la **etapa 2** (T1-débil, `f ≥ log^{1.5}n` como ejemplo de `ω(log)`)
— ahí la curva **se despega del régimen logarítmico**, sale de la banda Ramsey
`[0.519, 2]·log₂n` y #82 queda resuelto:

🟢 **verde = etapa 2, T1-débil** (`log^{1.5}n`, se despega) · 🟡 **amarillo = (RAM)**
(`(½+δ)log₂n`, la subida) · 🔴 **rojo = piso heredado** (`0.5192·log₂n`, GNNW 2024):

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2e7d32, #f9a825, #c62828"}}}}%%
xychart-beta
    title "El piso, ampliado: piso heredado (GNNW) vs (RAM) vs T1-debil"
    x-axis "log2 n" [8, 16, 24, 32, 40, 48, 56, 64]
    y-axis "log2 f(n)" 0 --> 10
    line [4.5, 6.0, 6.9, 7.5, 8.0, 8.4, 8.7, 9.0]
    line [2.3, 3.3, 3.9, 4.3, 4.7, 4.9, 5.1, 5.3]
    line [2.1, 3.1, 3.6, 4.1, 4.4, 4.6, 4.9, 5.1]
```

**El mapa, y dónde estamos** (estado al 2026-08-10):

```
                          ERDŐS #82 :  f(n)/log n → ∞
                                      ▲
            ┌─────────────────────────┴─────────────────────────────
            │ RUTA A — incondicional  ★ LA CAMPAÑA                  │ RUTA B — condicional
            │                                                       │
      (RAM) f ≥ (½+δ)·log₂n  →  M2-min = caso base de T1-débil      │ (H-typ) ⟹ f ≥ n^δ ⟹ #82
      →  T1-débil + T2  =  #82      δ ∈ (0.02, 0.03), vara GNNW     │  ✅ N1: A_ε = √(2e/ε)
            ▲                        0.0193; δ* = 0.0249–0.0302     │  ✅ N2: Teorema bootstrap
            │                                                       │  ⬜ N3: no-graphon [CL]
  ┌─────────┴─ LA CADENA (RAM) ─────────────────────
  │  ✅  normalización AKS + WLOG q ≥ ½ (Lema COMP)  ⟹ la cuatricotomía de host COLAPSA:
  │                                                  las 3 ramas ralas quedan vacías;
  │                                                  rango operativo q ∈ [0.500, 0.544]
  │  ✅✅ umbral de swaps + álgebra del move-set      paridad = única degeneración; y el
  │                                                  umbral es MÓVIL: c_k → ∞ (§15.4quater)
  │  ✅  Teorema T v2 (A1 ∨ E[Z] = Ω(y²))
  │  ✅  Lemas P / E / E1 (clausura por conteo)      re-derivados en frío ✅
  │  ✅  identidad del flujo (switching)             re-derivada ✅
  │  ✅✅ M1: telescopio por niveles                  SIN abierto propio; K = 1.5 es la
  │                                                  media geométrica de sus dos paredes
  │  ✅✅ dicotomía perfil ↔ boost (incondicional)    Lema 11 de GNNW blindado contra el
  │                                                  PDF v1; δ*(q) no decreciente ⟹ q = ½
  │                                                  es peor caso PROBADO
  │  ✅✅ M2-min                                      (Q), R1-switching, S1, C2 (biyección
  │                                                  exacta 0/2341), RES, C1, C1-E-c
  │  🟡  (TD) — falta P1                             todo probado salvo la transferencia
  │                                                  a la familia compatible ◄── ACÁ
  │  🟡  entrada blanda — falta (EB-cond)            Lema EB-L² probado; falta el
  │                                                  Plancherel conjunto en el árbol
  │  ⬜  molienda + integración + manuscrito         sin ideas adentro
  └─────────────────────────────────────────────────
            ▲
  ┌─────────┴─ EL NÚCLEO ANALÍTICO (construido 2026-08-08/10) ─────
  │  ✅  Lema W1 (átomo w=1, Krawtchouk)  probado, verificado 0/560
  │  ✅  W1-q (capas q > 2)               dos regímenes; (H_w,q=3) clava √(λ²ʷ+piso²)
  │  ✅  Lema G1 (sesgo cuadrático)       probado, verificado 0/9
  │  ✅  Lema G1-q (2026-08-10)           G1 a nivel mod-Q: pela un vértice ⟹ W1-q.
  │                                       Verificado 0/23, ambos lados exactos
  │  ✅  identidad En-K                   energía = distribución de distancias entre filas
  │  ✅  Lema R1 (malas = bola de norma)  el centro de la bola es LA PARIDAD
  │  ✅✅ Teorema Ψ (capa mod-2)           6/6 prefijado
  │  ✅✅ layer-cake graduado              disuelve la hipótesis: su negación activa el boost
  │  ✅✅ Lema S1 (herencia bajo borrado)  todo par, verificado 0/2400, margen 5–12×
  │  ✅  Lema C1-E-c (base centrada)      μ₂ ≤ (B̂_σ−1)/(m−1), constante 1; B̂_σ density-free
  │  ✅  Lema RES (residuo por bloques)   Frieze–Kannan + A1; medido 6/6
  │  ✅✅ Lema TD-MOD (2026-08-10)         el sesgo mod-q es combinación EXACTA de los
  │                                       sesgos mod-2; identidad, verificada 6e−14
  │  ✅✅ Lema TD-DIAD (2026-08-10)        recursión diádica con ancla de orden 2: sin
  │                                       restricción de rango en Q; pérdida constante 2
  │  ✅  Lemas B0 / B1 / Teorema B        ≤ 5 clases (nº absoluto); e(F) queda FIJO
  │                                       (0/5320 + 96.884 re-verificados); cota por
  │                                       clase sobre la familia libre, con constante
  │  ✅  Lema EB-L² (2026-08-10)          Plancherel: ε₂ = la energía de Krawtchouk
  └─────────────────────────────────────────────────────────────────
  ✅ probado · ✅✅ probado y medido · 🟡 en curso · ⬜ abierto
```

**Lo que separa a (RAM) de teorema** (estado autoritativo:
[`documentos/estado_2026-08-09.md`](documentos/estado_2026-08-09.md)): **dos enunciados**,
y ninguno de mecanismo nuevo.

- **P1 — la transferencia a la familia compatible.** El objeto es una suma *pesada sobre
  la familia libre* (el peso se anula en los cores incompatibles). El Teorema B ya la
  acota por clase sobre la familia libre; el gap es el condicionamiento cuadrático **de
  entrada** (el de adentro lo disuelve B1, que **fija** `e(F)`). Cuatro vías registradas
  muertas con certificado (CV, gemelos generalizados, L², expansión del indicador — ésta
  con exponente: la tasa tiende a `8/π = 2.55` por vértice, independiente de cuán buena
  sea la cota de Gauss). ⚠ El **enunciado es cierto y está medido**: el objeto exacto
  agregado da `0.567–0.759` contra la vara `0.947`, 7/7, con control `twin` en 0.87 — lo
  que falla son los métodos, no la afirmación.
- **(EB-cond) — el Plancherel conjunto en el árbol.** El Lema EB-L² está probado para
  host fijo y `ε₂` resultó ser la energía de Krawtchouk ya probada; la recursión lo aplica
  a poblaciones condicionadas, y ahí falta el Plancherel conjunto. La barrera de sanidad
  **pasó exacta**: la condición vale si y sólo si `c < 1`. ⚠ Registrado para no volver: la
  versión **L¹** de (EB-Ψ) **es equivalente a T1** — el `Ψ = 2.00–2.06` medido está clavado
  en ese umbral, así que bajarlo sería probar T1.

Después de esos dos: molienda declarada (constante de Frieze–Kannan en RES, `masa→sesgo`,
`ε₀ > 0.088` en el sistema, condición (A) de plantilla) + integración final de constantes
(ya verificada satisfacible, 29 % de margen sobre la vara) + manuscrito.

**La convergencia — todas las rutas vivas terminan en el mismo núcleo** (por eso R2 es
la apuesta central; medido el 2026-08-08: los hosts duros son codegree-balanceados al
decimal, `B_spec ≤ 1.0`):

```mermaid
flowchart LR
    classDef ruta fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
    classDef nuc fill:#fff59d,stroke:#f9a825,color:#4e342e,stroke-width:3px

    M2["M2-min (RAM):<br/>cocientes ventana-1"]:::ruta
    T1["T1: escalera de<br/>ventanas k → k−1"]:::ruta
    EQ["(EQ) 4º acceso:<br/>birthday j*-columnas"]:::ruta
    T2["T2 rama «contar»:<br/>B_spec chico ⟹ (*)"]:::ruta
    NUC{{"EL NÚCLEO<br/>no-degeneración / anticoncentración<br/>en versión cociente-ventana<br/>= R2 (Gauss-rango) + arsenal M_q"}}:::nuc

    M2 --> NUC
    T1 --> NUC
    EQ --> NUC
    T2 --> NUC
```

**Probado + medido en la cadena**: el **teorema de umbral** de los 1-swaps
(`#swaps ≈ y²m^{1−c}`, umbral en `c = 1`; confirmado estático y dinámico — colapso del
steering 0–4 % en `c ≈ 1.9`, éxito 99–100 % en `c ≤ 1`); el álgebra del move-set (los
1-swaps generan exactamente el subretículo de suma par — la paridad es la única
degeneración, confirmada por el modo de falla de la dinámica); **Teorema T v2**
(`F ≥ ηm` por gemelos/A1 **o** `E[#swaps] = Ω(y²)`); **Lemas P y E** (pobreza ⟹ bola;
auto-cota `#{γ<ζ} ≤ ζm+1`) que disuelven el viejo factor 3 de la clausura por conteo;
el steering como **b-matching** realizado en 2–4 pasos sobre instancias reales.
**Arquitectura restante**: M1 (momentos condicionados, técnico) + **M2-min** (el núcleo:
la familia ventana-1 no puede estar toda bloqueada) + la **banda rala**
(`m/log²m < d < η₁m`, costura aislada, presumiblemente fácil).

**2026-08-08 (noche) — la disciplina de re-derivar pagó.** La re-derivación en frío
prescrita antes de ensamblar R2 (la ruta central a M2-min) dio: **Lema E resiste**;
**Lema S2 refutado con certificado** — `B = C₅`, `y = 4`: todo 4-subconjunto induce `P₄`
(3 aristas), el signo es constante y LHS = 1, mientras el sesgo por paso se anula y
RHS = 0. Falso en 85–90 % de los grafos chicos (`codigo/refutar_S2.py`): **ninguna cota
"producto de sesgos por paso" es cierta**, el paso "itera" de la prueba entrega un solo
factor. En la misma pasada quedó **probado el átomo `w = 1`**:

> **Lema W1** (`documentos/R2_w1_slice_2026-08-08.md`): para `X ~ Hyp(M,D,Y)`,
> `β = |1−2D/M|`, `Y ≤ M/8`:
> `|E[(−1)^X]| ≤ e√Y · e^{Y²/(M−Y)} · max(β, √(2Y/M))^Y`.
> Prueba: identidad de Krawtchouk + estimación de Cauchy en `|z| = r`, dos regímenes.
> Verificado contra el valor exacto: 560 puntos, 0 violaciones (`codigo/verificar_w1.py`).
> Corolario: en hosts normalizados el átomo decae `m^{−c·κ(η)}`, `κ(η) = log₂ 1/(1−2η)`.

El objetivo de R2 sigue vivo donde importa (medido: sesgo ≈ 0 en `G(m,½)` con `y ≪ m`;
`K_m` da `±1` = exactamente el caso que la rama de gemelos/A1 absorbe,
`codigo/medir_sesgo_slice.py`). **Cuello de botella único**: el sesgo cuadrático
`|E[(−1)^{Q_B(S)}]|` en el slice vía rango F₂ (motor Gauss-rango) — fenómeno algebraico,
no de martingala. Detalle de la refutación: `documentos/R2_S2_refutacion_2026-08-08.md`.

#### 15.4quater Lo que (RAM) deja como herramienta — y el umbral móvil (2026-08-09)

Detalle: `documentos/tecnicas_exportables_2026-08-09.md`. Tres auditorías adversariales
(dinámica / Halász / KSSS) contra los textos concluyen que **la única pared dura de la
arquitectura es el umbral de movimientos locales `c = 1`**; todo lo demás son constantes.

**El umbral está probado sólo para `k = 1`, y la granularidad es parámetro libre.** Un
`k`-swap intercambia `k` vértices por `k` dejando intactos los `y−k` grados restantes
salvo uno (misma álgebra `±(e_w+e_slot)`, mismo subretículo de suma par, misma paridad):

```
p_k = C(2k,k)/4^k ≈ 1/√(πk)          #k-swaps ≈ m^{k − c·log₂(1/p_k)}
UMBRAL:  c_k = k/log₂(1/p_k) ≈ 2k/log₂(πk) → ∞
  k:      1       2       3       4       6       8
  c_k:  1.000   1.413   1.788   2.138   2.793   3.407
```

`k = 1` reproduce **exacto** el teorema ya probado. **Medido con criterio prefijado**
(`codigo/medir_kswaps.py`; portado a Julia en `medir_kswaps.jl`, §15.4quinquies): la ley de conteo acierta **45/45 puntos**, `obs/pred ∈
[0.65, 1.38]` (criterio `[0.4, 2.5]`), `k = 1,2,3`, sobre minimizadores certificados y
`G(m,½)`; y la disponibilidad crece con `k` como predice (a `m=40, y=10`: 5.8 → 109 →
1435 movimientos). Los `k` recién llegados no heredan grado, lo que cuesta `y^{−k/2}` =
**polilog**: el umbral sobrevive.

> **La barrera "no hay argumento constructivo arriba de `log₂m`" — que explicaba cuatro
> negativos del proyecto con una sola cuenta — es del MOVIMIENTO, no del problema.**
> Escalera (con `c*_k ≈ 0.63·c_k`, conjetura): `k ≈ 8` sería el primer mecanismo capaz de
> superar `2·log₂n`, el techo de **toda** ruta Ramsey; y **`k = ω(1)` creciendo
> arbitrariamente lento ⟹ `f/log n → ∞` = #82**. Precio identificado y finito: re-derivar
> la clausura para `k`-testigos, y sustituir la rama de books por A1/A2 en el lado
> estructural (GNNW topa en `2log₂n`; A1/A2 no).

> ⚠ **ACTUALIZACIÓN 2026-08-11/12 — las dos mitades del "precio" se pagaron, y una salió
> mal.** Detalle: `kswaps_B1_clausura`, `kswaps_B2_A1A2`, `kswaps_julia` §7septies–octies.
>
> - **La clausura (mitad 1): se derivó, y mejor de lo esperado.** `x*_k = 1−2^{−k/c*_k}`
>   (reproduce exacto `k=1`), y **`c*_k < c_k`**: la clausura está acotada por la
>   disponibilidad. El candidato `c*_k = k/log₂3` queda **REFUTADO** (viola esa cota desde
>   `k=4`). El falsificador de la línea **no se activa**: `c_k → ∞`.
>   ⚠ Pero el **Lema P no transfiere** a `k ≥ 2` (no hay involución complemento; medido
>   `diam/(1−x*) = 2,44/2,62 > 2` contra el `≤ 2` que daría el lema). ⟹ la conjetura
>   `c*_k ≈ 0,63·c_k` conserva la **forma** correcta pero **perdió el origen de su
>   constante**. No hay hoy un `c*_k` con valor.
> - **La rama estructural (mitad 2): REFUTADA.** A escala `y = ω(log m)` sólo queda A2
>   (el eslabón «gemelos-entre-clases ⟹ A1» ya estaba refutado con certificado), y A2 da
>   `Ω(2/(1−t)) = O(1)` contra los `Θ(log m)` del boost. **El hueco es `log m`, no una
>   constante**, y está en la única rama disponible en el régimen objetivo.
> - ⟹ **La línea sigue abierta pero baja a prioridad baja.** Lo que cae es la prioridad,
>   no la línea.
>
> ⚠ **Y una advertencia sobre la medición**: el `c*_k` **medido** (cruce de éxito del
> greedy, `medir_kswaps`) **no es** el `c*_k` **teórico** (umbral de clausura). Son objetos
> distintos con el mismo nombre; el medido resultó ser `F/log₂m` desde `k ≥ 6` (§15.4sexies).
> Ninguna medición publicada acá tocó nunca al teórico.

**¿Sirve para (RAM) mismo?** No para el número: (RAM) vive en `c = ½+δ < 1`, donde los
1-swaps ya abundan (`m^{½−δ}` por conjunto), y lo que ata `δ` es la conjunta de la
dicotomía, no la disponibilidad de movimientos. **Sirve para el paper**: es la sección
*outlook* que convierte (RAM) de teorema aislado en programa — publicar (RAM) junto con
las técnicas que apuntan a T2 y a #82, que es la decisión tomada.

**Las diez técnicas exportables** (cada una con ancestro clásico y alcance; T8–T10 son de 2026-08-10):

| # | técnica | qué es nuevo | dónde más sirve |
|---|---|---|---|
| T1 | **cocientes en vez de absolutos** | pro-concentración vectorial por switching, donde la literatura sólo tiene cotas superiores (`sup` vs `inf`) | existencia de cualquier objeto exactamente balanceado |
| T2 | umbral de granularidad | criterio general de disponibilidad de métodos constructivos | cualquier local-search sobre subconjuntos |
| T3 | W1 + identidad **En-K** | Fourier en el *slice* (hipergeométrico) con constantes; energía = distribución de distancias | conteo de patrones en subconjuntos de tamaño fijo |
| T4 | **Lema R1** sobre F₂ | el teorema inverso de degeneración, por álgebra lineal en vez de importado | degeneración de retículo en CLT locales sobre grafos |
| T5 | **eliminación de hipótesis por dicotomía graduada** | un condicional pasa a incondicional sin probar la hipótesis | cualquier teorema bajo hipótesis de cuasialeatoriedad |
| T6 | Lema 11 de GNNW **local** | densidad certificada ⟹ el lema rinde más que el teorema que lo contiene | donde se invoque una cota Ramsey global con densidad local certificable |
| T7 | **Lema C1-E** | "cuasialeatorio en nivel 2, o `O(1)` direcciones", en una línea y con constantes | sustituto barato de regularidad débil |
| T8 | **Lema TD-MOD** (2026-08-10) | el sesgo **mod-`q` es una combinación lineal EXACTA de los sesgos mod-2** (`ĝ₁ = Σ_J(Πb)(Πa)S_J`, por `A_{uv}∈{0,1}`) — identidad, no estimación | colapsa toda la torre modular sobre la capa F₂: donde haya capas mod-`q` sobre una matriz 0/1 |
| T9 | **Lema G1-q** (2026-08-10) | el sesgo **cuadrático** en el slice a nivel mod-`Q`: la prueba de G1 pela un vértice y cae en W1-q | cualquier conteo con fase cuadrática sobre subconjuntos de tamaño fijo |
| T10 | **ancla de orden 2** (TD-DIAD) | una coordenada de orden exactamente 2 anula el término coherente (`a_v = 0`) y **elimina la restricción de rango en `Q`** | sumas de caracteres mixtos mod-`2^j`: elegir `Q` par no es cosmético |

**Cerrado por las auditorías, no reabrir**: *matar la dinámica* (el CLT local directo es
**falso host-free** — unión-de-cliques da `P(Φ ≤ Ky) = m^{−Θ(y)}` — y probaría demasiado:
daría `f = Ω(n^{2/3−o(1)})`); *Halász para C1* (los pesos `m^{−w_J}` son `C(m,w)/m^w ≤
1/w!`, contabilidad; el rol de la función característica lo cumple W1/En-K); *KSSS a
escala log* (su Thm 1.5 pide `|U|` **lineal**, y a escala log hay `m^c` frecuencias que
dejan la unión en el borde: la escala log **encarece**, no abarata).

#### 15.4quinquies Julia: el núcleo de medición portado, y qué habilitó (2026-08-11/12)

`codigo/medir_kswaps.jl` porta a Julia el núcleo de conteo y dinámica de `k`-swaps. No
necesita paquetes; se corre con
`C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe --threads=N`.
Validado **exacto** contra Python sobre las 225 entradas de `kswaps_inputs.txt`.

| | Python | Julia | speedup |
|---|---|---|---|
| conteo exhaustivo (4,55 M pares, 1 hilo) | 2,843 s | 0,020 s | **139,5×** |
| dinámica, `k=3` | 75 k ev/s | 60,3 M ev/s | **799×** |

**Lo importante no es el tiempo: es qué se puede medir.** Python muestreaba 4000
movimientos por paso; Julia **enumera exhaustivo**. Eso eliminó el sesgo de muestreo que
había producido la lectura de K3′.

Modos: `validar` / `k1` / `k3` / `bench` / `k3sweep` / `k3fine` / `k3hosts` / `k3sem` /
`exportar_sem`. El barrido de semillas (`k3sem`) evalúa el criterio prefijado por código y
emite el veredicto, en vez de dejarlo a lectura.

##### ★★ 2026-08-13: el medidor de `Σ` portado, y la aceptación con **tolerancia 0**

`sigma_core.jl` + `sigma_celda.jl` portan el medidor de (TD). La decisión de diseño que lo
volvió concluyente: en vez de aceptar el port con acuerdo **estadístico** (±0,01, que era lo
que pedía la spec), se replicó el **Mersenne Twister de CPython** (`pyrandom.jl`:
`seed(int)` vía `init_by_array`, `getrandbits`, `_randbelow`, `sample`; validado **20/20**,
incluido el `randrange` **posterior** al `sample`, que es el que detecta un desfasaje de una
sola palabra). Con el stream de sorteos idéntico, **todos los acumuladores enteros salen bit
a bit iguales** y la aceptación pasa a ser una identidad:

| host | `k` | Python | Julia | × |
|---|---|---|---|---|
| gnp | 4 | 131 s | 3 s | 44× |
| gnp | 5 | 536 s | 7 s | **77×** |
| gnp | 6 | 7.913 s | 110 s | **72×** |
| twin | 4 | 578 s | 6 s | **96×** |
| twin | 5 | 5.086 s | 41 s | **124×** |

**13/13 celdas** de la tabla de aceptación reproducidas exactas, más los controles internos
`G0`/`G1`/`G2` con los **mismos conteos de fallas** (0). Eso es lo que permitió subir el
presupuesto hasta `noresu = {}` y cerrar la medición de (TD) (§15.0).

⚠ **Sin paquetes**: `SpecialFunctions` **no** está instalado. Escribir `lgamma` propio
(Lanczos, en `sigma_celda.jl`) o usar binomios exactos en `BigInt`.

⚠ **Trampas de sintaxis ya pagadas**: `cond && f()` con `@__FILE__` al top level no parsea
(usar `if … end`); y `x = …` dentro de un `for` al top level cae en soft scope (envolver en
función).

⚠ **No perseguir `ORTools.jl`**: el problema no es la plataforma sino el wrapper y el JLL
mingw. **Y Chuffed quedó cerrado en negativo (2026-08-13)**: su 1,47× en UNSAT —la única
dirección donde ganaba— **no sobrevive a que CP-SAT paralelice**. Sobre los `m = 48` sin
certificar dejó seis consultas seguidas indecisas a 120 s y no cerró `d=10` en 53 min,
mientras CP-SAT con 10 workers la probó infactible en 26. Sirvió de **reconocimiento** —
mapeó la franja dura `d ∈ [8,13]` — y nada más.

#### 15.4sexies ⚠ La lección de 2026-08-12: un barrido saturado por el techo no mide nada

Cuatro secciones consecutivas de `kswaps_julia_2026-08-11.md` (§7ter → §7sexies) midieron
`c*_k` —el cruce de éxito del greedy— y sacaron **dos conclusiones opuestas** sobre si la
escalera diverge. `F` exacto sobre los mismos siete hosts (**7/7 certificados**,
`F ∈ {12,13,14}`) mostró que ninguna de las dos tenía contenido:

> **`media(c_F) = 2,686` contra `μ₈ = 2,681`.** El greedy no estaba cerca del óptimo del
> host: estaba **en** el óptimo. Desde `k ≥ 6`, `c*_k` medido **es** `F/log₂m`.

Y la "dispersión entre semillas" que se había leído como ruido era el techo de cada host:
`F` varía 2 vértices ⟹ rango en `c` de **0,400**, contra el **0,396** medido.

Dos reglas que quedan:
1. **Medir `F` exacto antes de leer un barrido**, y correr sólo donde quede holgura
   (`≥ 3` vértices). El observable no saturado es la **holgura `F − y*(k)`**, no `c*_k`.
2. **Un objeto medido y uno teórico con el mismo nombre no son el mismo objeto.** El
   `c*_k` teórico es un *umbral de clausura* (condición suficiente para una técnica de
   prueba); el medido es *el alcance de una heurística*. Compararlos hizo aparecer un
   "refutado" que era un error de categoría.

#### 15.5 Blancos públicos abiertos donde este repo ya tiene máquina

- **α(n) mod 3 de Zach Hunter** (planteado en el thread 82 el 19-sep-2025, "debería ser
  lineal"): es exactamente la pregunta `M₃` worst-case de la escalera modular de este
  repositorio.
- El marco modular publicado por Ramos–Hulak–de Queiroz (arXiv:2604.23882) se cita donde
  corresponde; su Conjecture 7.1 (lift en cociente) está capada por nuestra medición
  `ρ ≈ 1` (§13).

#### 15.6 Ramas cerradas — no volver a abrirlas

**De antes**: ruta del cruce modular (techo `ρ ≈ 1`) · Fourier L1 sobre `Z₄` · lift de
Gallai en coset · rama FK / núcleo fijo · maximizar `M_q` como densidad · minimizar `F` a
`n ≤ 22` · Weisfeiler–Leman · método del círculo · Chevalley–Warning directo · entrelazado
espectral · transplante KSSS · `log` de Caro–Yuster · extensión por un vértice para
`N_{≥k}` · `(H)`, `F ≥ ⌊m/2⌋` y (H′)-piso (refutadas con certificado) · simplex recortado
y flujo espectral · SAT puro con totalizers · las 13 herramientas clásicas del catálogo ·
steering como *trayectoria* (reemplazado por switching estático).

**De la campaña (RAM), con certificado**:

| rama muerta | cómo murió |
|---|---|
| Lema S2 (supermartingala) | contraejemplo `C₅`, `y=4`; falso en 85–90 % de los grafos chicos |
| «entre-clases ⟹ A1 ⟹ F lineal» | `F = 10` certificado |
| CLT local directo sobre `N_y` | **falso host-free** (unión-de-cliques: `m^{−Θ(y)}`); y probaría `f = Ω(n^{2/3})` |
| Halász / inverse-LO para C1 | dirección invertida (`sup` vs `inf`) y frontera `Q ≥ 0` |
| KSSS a escala log | su Thm 1.5 pide `\|U\|` **lineal**; y `m^c` frecuencias dejan la unión en el borde |
| ruta CV para (TD) | `n_j(v)` depende del grado exponencialmente en `y` |
| gemelos generalizados (I2/I3) | el estrato dominante `s=w` da `\|K_w(d;w)\| = 1` |
| Parseval / C-S sobre cores | el espectro es plano: la triangular ya era ajustada |
| Lema TD-S (caminata de swaps) | **vacuo**: `χ_{J'}` es constante en cada clase de tipo, 40/40 |
| salida (b) (no-cancelación entre clases) | refutada con certificado exacto (numerador 0, denominador 16) |
| L² para P1 | déficit `m^{0.30}`; y la energía no ayuda (`‖σ‖₂² = \|familia\|` exacto) |
| expansión del indicador para P1 | la tasa tiende a `8/π = 2.55` por vértice, sea cual sea la cota de Gauss |
| identidad de dígitos para mod-`2^s` | contraejemplo con brecha **polinomial** (razón ×2.03 al duplicar `m`) |
| CRT con primos impares | `Q` debe ser **par** para absorber el ancla |
| (EB-Ψ) en versión L¹ | **es equivalente a T1** — no es una ruta, es el problema |

## Estructura del repositorio

```
MAPA.md                    ★ mapa de decisión, SÓLO VIGENTE (se reescribe, no se apila;
                             el registro previo: historia/mapa_archivo_2026-08-15.md)
CLAUDE.md                  contexto operativo corto (se lee en cada sesión)
historia/                  estados anteriores completos; no se cargan en contexto

documentos/
  reformulacion_rho_2026-08-04.md  ★ el techo de la ruta del cruce: ρ(n) = F_mod/f
  refutacion_marco_cruce_2026-07-30.md  refutación de julio y su retractación
  extraccion_lema_2_5_FK.md        ★ estructura exacta FK, dilución y frente Fourier (ES)
  writeup_crossover_attack_EN.md      ← ★ Nota formal (EN) para circular; afirmaciones
                                         etiquetadas Probado / Reducción / Abierto / Condicional
  demostraciones_paso_a_paso.md      ★ cada demostración desarrollada línea por línea (ES)
  idea_crossover_modular.md              Desarrollo completo del ataque (ES)
  nota_structural_intractability_draft_v0.md
                                         Catálogo de 13+ herramientas y por qué fallan
  resultados_funsearch_v1.md             Resultados computacionales y validación
  erdos82_partial_resolution.md          Teoremas 1–3 (triangle-free, K_r-free) y reducción
  roadmap.md, novelty_check.md, ...

codigo/
  erdos82_core.py            Núcleo: F(G) por fuerza bruta, generadores (Paley, Turán, G(n,p))
  solver_ilp.py              F(G) EXACTO por programación entera (+ versión con testigo)
  verify_result.py           Re-verificación rigurosa (60–90 s por grado, sin poda)
  validate_solver.py         Validación del solver: 124/124 vs fuerza bruta
  true_fn.py                 f(n) verdadero por enumeración exhaustiva (n ≤ 7)

  funsearch.py               Búsqueda evolutiva / recocido simulado con fitness EXACTO
  gap_closer.py              Energía (F, #testigos) — da gradiente donde F es plano
  polish.py                  Pulido con tunneling: mata los últimos testigos
  solve_pipeline.py          Pipeline completo (gap_closer → polish)
  frontier_to30.py           Frontera de valores f(n) (resumible)

  modular_ladder.py          Escalera modular M_q (con verificación de la solución del ILP)
  redo_ladder.py             Reproceso de toda la escalera con el solver verificado
  exact_Mq_structured.py     M_q EXACTO por fórmula en cliques disjuntas (salta el ILP)
  minimize_m4.py             Búsqueda adversarial que intenta destruir M₄
  test_all_claims.py         ★ suite de verificación: TODAS las afirmaciones (16/16 pasan)
  gallai_mechanism.py        Gallai derivado y verificado (Mx = diag(M) sobre F₂)
  twin_reduction.py          Prop C: Gallai mod 4 en blow-ups
  expansion_mod4.py          rama expansión mod 4 (3 privados + X independiente)
  expansion_bookkeeping.py   contabilidad de la rama de expansión (degradación polylog)
  nearclique_mod4.py         M_4 en casi-cliques (documenta los 5 sesgos eliminados)
  step1_M4_scale.py          cotas inferiores de M_4 hasta s=400 sin ILP
  longrun_M4_exact.py        M_4 exacto por ILP, corrida larga con guardado incremental
  bench_solvers.py           CBC vs HiGHS en el MIP de M_4
  certify_f24.py             búsqueda de testigo F=6 en n=24
  joint_witness.py           testigo conjunto: escape sobre triples independientes
  averaging_proof.py         identidad de promediado (Σ = 4·K₄)
  ramsey_closes.py           el conteo de K₄ vía R(4,t)=O(t³)
  tower_calculation.py       la cuenta de la torre 2-ádica y su umbral
  route5_pair_reduction.py   ruta 5: mod 4 = dos condiciones mod 2 sobre pares
  fk_core_m4.py              barrido fiel a núcleos FK (centro universal + cap 10/171)
  all_even_joint_attack.py   censo exhaustivo de hosts todo-par y borrado total
  joint_fourier.py           identidad Fourier conjunta + umbral entrópico 0.058616

  ── 2026-07-30 en adelante: el invariante del cruce y su medición ──
  verify_crossover_identity.py  F = M_{q*} verificado en 34.584 grafos, 0 fallas
  exact_F_fast.py            ★ F exacto CERTIFICADO por factibilidad con umbral (Σx ≥ k):
                               testigo ⟹ cota inferior, Infeasible ⟹ F_d < k probado
  cstar_search.py            minimiza F en la familia modular (--q) y de spread acotado
                               (--spread t); rechazo por factibilidad, 65× medido
  rho_measure.py             ★ ρ y α: minimiza F con el MISMO recocido en modos
                               libre / modular / casi_regular, para que el piso de Ramsey
                               se cancele en el cociente
  witness_audit.py           ★ ω y α exactos sobre los testigos guardados: detecta
                               saturación en el piso de Ramsey (21/22)
  scale_separation.py        cotas inferiores de F en la familia modular pseudoaleatoria
                               hasta n=224, por la dirección barata del solver
  two_degree_witness.py      perfil de F en grafos con dos clases de grado
  wq_first_moment.py         primer momento de W_q; calibrado contra exactos hasta m=7
  min_m4_exact.py            mínimo de M₄ exacto (n=6,7 exhaustivo)
  gallai_lift_corank.py, gallai_lift_scaling.py   corank(A+D) y déficit de acarreo
  quad_rank_spectrum.py, quad_rank_dichotomy.py   rango de la forma cuadrática de acarreo

  ── 2026-08-05 en adelante: backends exactos, la VM y el programa T1 ──
  exact_F_cpsat.py           ★ backend CP-SAT (OR-Tools), el más rápido; validado 10/10
  exact_F_gurobi.py          backend Gurobi con restricciones INDICADORAS (no big-M);
                               queda para computeIIS, que CP-SAT no tiene
  validar_cpsat.py, validar_gurobi.py   validación índice por índice contra HiGHS
  spread1_certified.py       mínimos certificados de F en la familia de spread 1
  un_punto.py                un solo (m,d,semilla) exacto: la unidad de paralelización
                               de BOOT′ en la VM
  transicion_heterogeneidad.py  la grilla (m,h) de la transición de heterogeneidad
  figura_transicion.py       figura de dos paneles + tabla LaTeX, para el paper
  anatomia_testigos.py       ★ estructura de los testigos máximos: mide d_reg/d_host,
                               dist(S)/dist(host), fracción por clase de grado.
                               Resultado: los testigos son GENÉRICOS
  abundancia_spread1.py      conteo exhaustivo de conjuntos regulares vs primer momento
  abundancia_det.py          ★ el conteo por DETERMINANTE de codegrees + paridad;
                               reduce la sd del desvío 3,2× y elimina la deriva

  ── 2026-08-13: el medidor de (TD) en Julia, y la conjunta ──
  sigma_core.jl              núcleo portado (host perezoso + perfiles_core + muestrea_J0)
                               + los controles G0/G2. Validado bit a bit contra Python
  sigma_celda.jl             driver de celda (estima_x, analiza_plantilla, celda, JSON) y
                               los modos rapido / normal / vm / bestia / titan
  pyrandom.jl                ★ MT19937 de CPython replicado (seed/getrandbits/_randbelow/
                               sample). Es lo que vuelve la aceptación TOLERANCIA 0
  val_pyrandom.jl, val_adj.jl, val_perfiles.jl, val_muestrea.jl   los cuatro niveles de
                               validación del port (20/20, 800/800, 3/3)
  conjunta.jl                ★ la conjunta (w,t): K(p), δ*, binding y λ*. Modos
                               validar / precio / techo / gamma / lambda
  robustez_gamma.jl          break-even reparametrizado en γ (la vida útil del teorema)
  psi_q_exacto.jl            ★ Ψ_q EXACTO de G(y,½) por caracteres sobre (Z_q)^y, O(y^{q−1})
  psi_q_perfil.jl            Ψ_q bajo el perfil, sobre la curva, con host perezoso
  repesca_concentrada.py     ★ certificar F CONCENTRADO: un punto, todos los workers,
                               lb0 = F_previo, paridad exacta y log por consulta (d,k)
  repesca_chuffed.jl         Chuffed por FlatZinc — idea CERRADA en negativo, se deja
                               por el mapa de la franja dura

  resultados_funsearch/      Todos los datos (JSON + logs), incluidos boot64_*.json
```

## Uso rápido

```bash
pip install numpy pulp

cd codigo
python validate_solver.py          # valida el solver contra fuerza bruta
python solve_pipeline.py 17 6 3    # busca un grafo concreto con F(G)<=6
python verify_result.py resultados_funsearch/polished_n16.json   # verificación rigurosa
python redo_ladder.py              # escalera modular M_q verificada
python exact_Mq_structured.py      # M_q exacto a n grande, sin ILP

python test_all_claims.py          # ★ verifica TODAS las afirmaciones (16/16)
python gallai_mechanism.py         # deriva y verifica el Teorema de Gallai
python twin_reduction.py           # Prop C: Gallai mod 4 en blow-ups
python expansion_mod4.py           # rama expansión mod 4
python averaging_proof.py          # identidad de promediado (Σ = 4·K₄)
python ramsey_closes.py            # el conteo de K₄ vía R(4,t)=O(t³)
python tower_calculation.py        # la cuenta de la torre y su umbral
python all_even_joint_attack.py --max-n 7  # censo exhaustivo todo-par
python joint_fourier.py            # valida la identidad Fourier conjunta

# el invariante del cruce y su medición (2026-07-30 en adelante)
python verify_crossover_identity.py         # F = M_{q*} en 34.584 grafos
python witness_audit.py                     # ★ ω, α exactos: detecta saturación de Ramsey
python cstar_search.py --n 32 --q 16        # minimiza F en la familia modular
python cstar_search.py --n 32 --spread 2    # minimiza F con Delta-delta <= 2
python rho_measure.py --n 20 --modo libre --pasos 2000
python rho_measure.py --n 20 --modo modular --q 8 --pasos 2000
python rho_measure.py --n 20 --modo casi_regular --c 2.5 --pasos 2000   # ★ mide alpha
python scale_separation.py --ns 40,56,80    # cotas inferiores de F hasta n grande

# backends exactos y el programa T1 (2026-08-05 en adelante)
python validar_cpsat.py                     # CP-SAT contra HiGHS, índice por índice
python un_punto.py --m 64 --d 29 --seed 505 --ilp-time 600 --presupuesto 9000
python anatomia_testigos.py --ms 24,28,32 --por-m 3      # ★ los testigos son genéricos
python abundancia_det.py --m 20 --ys 4,5,6,7,8 --muestras 2   # ★ conteo por determinante
```

```bash
# Julia: nucleo de k-swaps (sin paquetes). JL = ...\Julia-1.12.6\bin\julia.exe
cd codigo
$JL --threads=6 medir_kswaps.jl validar          # 225 entradas contra Python, exacto
$JL --threads=6 medir_kswaps.jl bench            # speedup contra Python (139x / 799x)
$JL --threads=12 medir_kswaps.jl k3sem 32 1,2,3,4,5,6,7,8 24 2e8 6 1
                                                 # barrido de semillas + veredicto por codigo
$JL --threads=1 medir_kswaps.jl exportar_sem 32 6 resultados_funsearch/hosts_k3sem.txt

# Julia: el medidor de (TD) — la aceptacion es con TOLERANCIA 0 (MT19937 de CPython)
$JL val_pyrandom.jl                              # el RNG replicado, 20/20 bloques
$JL sigma_celda.jl twin --rapido --celda=12      # celda de aceptacion (1.8731 / 1.874)
$JL --threads=4 sigma_celda.jl gnp --vm --celda=18   # la que resolvio (TD): noresu = {}

# Julia: la conjunta y Psi-q
$JL --threads=4 conjunta.jl validar              # K(0.614)=0.557317 + los dos delta*
$JL --threads=4 conjunta.jl gamma                # ★ delta*(gamma): sup = 0.0356
$JL --threads=4 conjunta.jl lambda               # el lambda que ata, por p
$JL --threads=4 robustez_gamma.jl                # break-even vs gamma (vida util)
$JL psi_q_exacto.jl                              # Psi_q EXACTO de G(y,1/2), sin MC
$JL --threads=4 psi_q_perfil.jl 4000             # Psi-q bajo el perfil, sobre la curva

# certificar F: CONCENTRADO, nunca 4 puntos en paralelo (2026-08-13)
python repesca_concentrada.py resultados_funsearch/transicion_heterogeneidad.json \
       --idx 95 --workers 10                     # 69 min; en paralelo eran 22,5 h sin decidir

# y el control que hay que correr ANTES de leer cualquier barrido (2026-08-12):
python F_exacto_k3sem.py resultados_funsearch/hosts_F_exacto.txt 60 300 8
                                                 # F exacto certificado + holgura F - y*(k)
```

⚠ Las corridas de minimización son largas: lanzarlas **desacopladas** con logs y guardado
incremental, nunca en una llamada interactiva.

---

## Lecciones metodológicas (por si le sirven a alguien)

1. **Para *minimizar* F(G), un fitness barato es el fitness equivocado.** La primera versión
   usaba una cota inferior heurística de F; el buscador aprendió a *engañar al heurístico*
   (reportaba F≈5 en grafos con F real 12) y terminó peor que el baseline aleatorio. Hay que
   usar el valor **exacto**.
2. **F(G) es entero con mesetas ⟹ hace falta un gradiente.** Minimizar además el *número* de
   subgrafos regulares de tamaño F convierte la meseta en descenso (`gap_closer.py`), y una
   fase de tunneling remata los últimos (`polish.py`). Produjo grafos con `F=5` en `n=16` y
   `F=6` en `n=17`; Dyson–McKay muestran que los mínimos son 4 y 5. El pipeline mejoró la
   búsqueda, pero quedó una unidad por encima del óptimo.
3. **Verificar siempre la solución que devuelve un ILP con límite de tiempo.** En el ILP de
   `M_q` la variable auxiliar `k_v` es entera; si el solver corta por tiempo y entrega la
   relajación, `k_v` pasa a ser continua y `deg = c + q·k_v` se satisface para *cualquier*
   grado. Por eso todo el código comprueba explícitamente la propiedad del conjunto devuelto
   (`is_q_modular`) antes de aceptarlo: así el valor es siempre una cota inferior válida.
4. **Los grafos simétricos son inútiles acá.** Los 256 circulantes de n=16 dan todos `F = 16`:
   un circulante es vértice-transitivo ⟹ regular ⟹ el grafo entero es un subgrafo regular.
5. **Un test puede estar sesgado de cinco maneras distintas antes de medir lo que se cree.** En
   el test de casi-cliques hubo que eliminar: complemento regular (volvía el host casi-regular),
   vértices de grado 0 (formaban un clique escondido), tope fijo que no escalaba con `s`,
   veredicto emitido antes de tiempo, y un heurístico de peeling **más débil que la cota trivial
   del clique** (reportaba `0.048s` donde el clique da `0.20s`). Regla que salió de ahí: toda
   cota inferior se reporta como el **máximo** con la cota trivial, así un fallo del buscador
   nunca se confunde con una señal.

6. **Para escalar, buscar fórmulas antes que más cómputo.** En familias estructuradas `M_q` se
   calcula exacto (`exact_Mq_structured.py`), lo que dio datos a `n = 53.248` — 2000× más
   grande que el alcance del ILP — y validó el diccionario del exponente.

## Limitaciones

- **No se resuelve la conjetura.** Por la ruta modular faltan **dos** piezas: acotar el gap del
  cruce `C*` y la densidad modular en **forma de cociente** (de la segunda no hay ataque
  diseñado), y el **techo** de esa ruta es `ρ(n)`, medido `≈ 1` donde hace falta `≫ log n`. Por la
  ruta de la normalización libre (§15.4; `historia/mapa_archivo_2026-08-15.md` §4) falta la
ganancia constante `α > 1 + O(1/c)`.
- **Las cotas inferiores de `C*` de julio no informan**: están saturadas en el piso de Ramsey
  (`F = max(ω,α)` en 21 de 22 testigos).
- A `n ≤ 64` las escalas `2log₂n`, `n^{2/3}` y `0.3n` coinciden numéricamente: **ninguna búsqueda
  en ese rango separa `Θ(n)` de `Θ(log n)`**. Toda conclusión de crecimiento sacada de ahí es
  inválida.
- **La suite computacional verifica identidades y modelos, no teoremas universales por sí sola.**
  Las afirmaciones matemáticas deben apoyarse en una demostración independiente del solver.
- El programa daría `f(n) ≥ n^{Θ(1/log log n)}`, no el `√n` del MD fuerte, y con **umbral
  asintótico enorme** (`q*/log n` recién pasa 1 cerca de `n ≈ 10³²⁰`).
- **Cuello de botella computacional: es el solver, no la CPU.** CBC hace `F(G)` exacto hasta
  `n ≈ 30` y no cierra el MIP de `M_4` más allá de `s ≈ 56`. Es un MIP con big-M: el árbol de
  búsqueda crece exponencialmente, así que **más núcleos no lo arreglan** (paralelizar un
  branch-and-bound da un factor constante, no cambia el régimen). Lo que sí mueve la aguja es
  cambiar de solver — HiGHS (libre, `pip install highspy`) o Gurobi. `bench_solvers.py` mide el
  head-to-head en el MIP concreto.
  > ⚠ **Matiz medido el 2026-08-13, y va contra la intuición de arriba.** Eso vale para
  > *branch-and-bound* clásico. **CP-SAT no paraleliza así**: corre un **portfolio** de
  > estrategias distintas con cláusulas compartidas, y en **UNSAT** eso no da "un factor
  > constante" en la práctica. Medido sobre los `m = 48` de la grilla: la misma consulta
  > (`d = 10`, `k = 19`) estuvo **22,5 h sin decidir** con ~1,8 threads efectivos y se probó
  > **infactible en 26 min** con 10 workers. ⟹ para certificar `F`, **concentrar** un punto
  > con todos los workers, no repartir puntos en paralelo. `repesca_concentrada.py`.

## Referencias

- **[Gallai]** El teorema de Gallai (partición en dos partes de grados pares); demostración en
  L. Lovász, *Combinatorial Problems and Exercises*, 2ª ed., AMS Chelsea, Problema 5.17.
- **[Caro]** Y. Caro. *On induced subgraphs with odd degrees.* Discrete Math. 132 (1994), 23–28.
- **[Scott]** A. D. Scott. *Large induced subgraphs with all degrees odd.* Combin. Probab. Comput.
  1 (1992), 335–349; y *On induced subgraphs with all degrees odd.* Graphs Combin. 17 (2001).
- **[DM]** P. W. Dyson, B. D. McKay. *Ramsey numbers for regular induced subgraphs.* (2026)
  [arXiv:2604.08215v2](https://arxiv.org/abs/2604.08215v2)
- **[AKS]** Alon, Krivelevich, Sudakov. *Large nearly regular induced subgraphs.* SIAM J.
  Discrete Math. 22 (2008). [arXiv:0710.2106](https://arxiv.org/abs/0710.2106)
- **[FK]** Ferber, Krivelevich. *Every graph contains a linearly sized induced subgraph with
  all degrees odd.* Adv. Math. (2021). [arXiv:2009.05495](https://arxiv.org/abs/2009.05495)
- **[FHK]** Ferber, Hardiman, Krivelevich. *On subgraphs with degrees of prescribed residues in
  the random graph.* RSA (2023). [arXiv:2107.06977](https://arxiv.org/abs/2107.06977)
- **[KSW]** Krivelevich, Sudakov, Wormald. *Regular induced subgraphs of a random graph.*
  [arXiv:0808.2023](https://arxiv.org/abs/0808.2023)
- **[KS]** Kwan, Sauermann. *Quadratic Littlewood–Offord / anticoncentración.*
  [arXiv:2312.13826](https://arxiv.org/abs/2312.13826)
- **[KSSS]** Kwan, Sah, Sauermann, Sawhney. *Anticoncentration in Ramsey graphs and a proof of
  the Erdős–McKay conjecture.* Forum of Math. Pi 11 (2023).
- **[RHdQ]** Ramos, Barros Hulak, de Queiroz. *Pair-Trace Absorption Certificates for Regular
  Induced Subgraphs.* (2026) [arXiv:2604.23882](https://arxiv.org/abs/2604.23882)
- Datos y muestras de `N_k,N_{≥k}`: Dyson–McKay y
  [erdosproblems.com/82](https://www.erdosproblems.com/82)
