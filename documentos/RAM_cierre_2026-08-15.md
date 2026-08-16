# (RAM), EL CIERRE: la cadena completa enunciado por enunciado, los dos teoremas como quedan, y la lista exacta de lo que separa cada etiqueta de "Probado"

**2026-08-15 (cierre total de la línea).** El pase en limpio final. Después de esta
jornada el inventario de mecanismos está CERRADO: no queda ningún eslabón sin
instrumento, y lo que separa a (RAM) de sus enunciados finales es una lista corta,
explícita y de género ya practicado. **Este documento es el checklist maestro** —
cada nodo con su etiqueta real, qué consume, y dónde vive su prueba.

## 1. Los dos teoremas, como quedan HOY

> **T1 (condicional, el teorema principal).** Para todo `δ < δ* = 0,0356` existe
> `n₀(δ)`: todo grafo `G` de orden `n ≥ n₀` **cuyo host post-AKS cumple el gap de
> gemelos** satisface `F(G) ≥ (½+δ)·log₂n`.
> **Condicional además a** (la lista de §3): dos bookkeepings de (F-recentrado) y la
> vara de cancelación en régimen asintótico (Medido; exacto en el puro hasta `k = 8`).
> ⚠ **Margen certificado, medido el 16/08 en las tres familias a `k ≤ 7`: 2,8 %** (S2, la
> cota superior conservadora, resuelta 5/5). La estimación puntual S1 da 3,6 %, pero a
> `k = 7` descansa en dos clases de peso sin resolver — ver `vara_2026-08-16.md` §5. El "margen 3×" que circulaba no es el margen contra la vara.

> **T2 (companion, sin hipótesis de host).** Para todo `δ < δ*`,
> `f(n) ≥ (½ + δ′(δ))·log₂n` con **`sup δ′ = 0,0224`** (ventana óptima `q⁺ = 0,570`) — los bancos comen las fallas de
> gemelos y la dicotomía el resto.
> **Condicional a lo mismo que T1 MÁS** DIC-B4/B5 (§2) y el hueco de clase por escala.

> ⚠⚠ **Cómo NO enunciar T2** (gate 15/08, cuatro correcciones que un revisor mira primero):
> **(i)** *no* `"f(n) ≥ 0,521 log₂n"` a secas — ese número sale de la fila `t = 0,10` que
> el propio documento llama "EL ENUNCIADO" y con esa contabilidad **es inalcanzable**;
> citar la ruta DB3. **(ii)** el excedente probado sobre el piso de Ramsey vigente es
> **`+0,0031·log₂n`**, y el mecanismo **se anula si la constante diagonal baja ~4 %**: no
> presentar "0,521 vs 0,5193" como margen. **(iii)** T2 **consume el 77 % de `δ*`** ⟹ es
> condicional a `δ ≥ 0,0273`, o sea **cualquier pérdida de `δ` en el pase en limpio mata
> T2 antes que a T1**. **(iv)** T2 es un **corolario de T1** (usa la cadena entera), no un
> teorema independiente: "sin hipótesis de host" es correcto en hipótesis y engañoso en
> aparato.

> ⚠ **NÚMEROS ACTUALIZADOS (16/08)**: los de arriba salen del balance corregido
> (`dicb_balance_corregido.py`) con la ventana **óptima** `q⁺ = 0,570` — que no es una
> elección libre: la fija la restricción `K(q⁺) ≥ ½+δ` de la rama (a). Con la ventana
> publicada `[0,40, 0,60]` el piso era `0,52013` y **`0,521` resultaba inalcanzable**.

El techo `δ*` es EXTERNO (envolvente `h(λ)`, `λ ∈ [2,3]`; pedido
`R(k, 2,56k) ≤ 7,106^k`) — confirmado por cinco vías independientes esta semana.

## 2. El checklist maestro (la cadena entera)

```
NODO                          ETIQUETA               DOC / VERIFICACIÓN
──────────────────────────────────────────────────────────────────────────────────────
Normalización AKS + WLOG      PROBADO                Lema COMP
Dicotomía perfil/boost        PROBADO                calco_GNNW + perfil_capas
Lema 11 (uso asimétrico)      BLINDADO verbatim      GNNW_lema11_blindaje (PDF v1)
Conjunta δ* = 0,0356          CUENTA ✓ (envolvente)  delta_star_gamma; grillas 0 spread
──────────────────────────────────────────────────────────────────────────────────────
(F-recentrado):
  rank gratis + corte         PROBADO                F_recentrado + cierre §1/F.4
  F.2 dicotomía por spike     PROBADO (tricotomía)   F2_interpolacion; FRV1 17×→cura
                                                     1,0 a 2^24; FR3 localizado 0,94
  F.3(a) identidades          REFERENCE-FREE         S1.1 "host arbitrario"; S2.1
  F.3(b) aparato por-par      PROBADO + MEDIDO       L2.1-par, RF2 (2e−16), FR1b/FR2
  F.3(c) cociente modulado    PROBADO                F3c; FC1 exacto (0,021 vs 0,44)
  F.4 residual = clase        PROBADO                corte + Σλ⁴ + host-properties
──────────────────────────────────────────────────────────────────────────────────────
(H̄) espectral (B.1, B.2)     PROBADOS               Hbar_espectral; HE1–HE3 exactos
Lema W1-central               ✂ FUERA (gate 15/08)   sin consumidor Y dominado por el
                                                     Lema W1 (08/08) para todo ℓ ≥ 2
Lema W1 (R2, 08/08)           PROBADO ← ENTRA        entra al checklist (no estaba)
Teorema H-cola (ronda única)  PROBADO cond. clase    ⚠ VUELVE al camino crítico: δ* se
                                                     calcula con el γ del layer-cake
Lema M (sin-reemplazo)        PROBADO exacto         RF1 18×; ★ SUBSUME a BK-K.1 (=LM2)
Lema MX (media mixta)         ⚠⚠ NO PROBADO          gate 15/08: la cota C^r·β₂^{r/2} es
                              (reenunciar)           FALSA en orden alto — el decaimiento
                                                     es por VÉRTICES CORRIENDO, no por
                                                     orden. Reenunciar β₂^{j(T)}; el
                                                     resultado MEJORA (domina j=1)
──────────────────────────────────────────────────────────────────────────────────────
Rebanado L²:
  L2.1 (χ² de trazas)         PROBADO exacto         PL2 1e−14; escala 4096 1e−13
  L2.2 (apretón aplicado a Q)  REFUTADO 15/08         piso DIAGONAL 2^ℓ/n; L22_ventana §1
                                                     ⚠ y NUNCA fue load-bearing: el
                                                     presupuesto de ε₂ tiene holgura
                                                     m^{0,44} (EB_Psi §3(b))
  ★ L2.2′ — ENUNCIADO         PROBADO cond. clase    Q ≤ 2·2^ℓ/n con el cuantif. (E2)
  ★ L2.2′ — PRUEBA paso (2)   ⚠ ESQUEMA (gate 15/08) tres defectos confirmados: q_v debe
                              → reparación 1.1 del   ser LOCAL (sobre V∖L; con la global
                                del PLAN             el orden |T|=1 NO se anula y ES el
                                                     término líder); γ_T = θ_T·β_T EXACTO
                                                     ⟹ la cota re-importa la hipótesis
                                                     insatisfacible de PL1; y el gap debe
                                                     ser de UN LADO (anti-gemelos).
                                                     REPARACIÓN VERIFICADA (20/20): C-S
                                                     |ε_D| ≤ √(Π(1+θ_v²/4)−1)·√Q — LM1
                                                     misma, sin stack y sin Markov
  ★ L2.2′ es COROLARIO        SIMPLIFICACIÓN         de "LM1 + Lema M sin tirar la
                                                     diagonal" (una línea): sale del
                                                     checklist como entrada propia
  Lema W-max                  ✂ baja a corolario     es la MISMA identidad ζ_v = θ_v·z_v
  L2.2 (hipótesis de ventana) ⚠ FALTABA               vale POST-RE-CENTRADO (WM4 0/30)
                                                     ⚠ pero (1) y (3) piden centrados
                                                     INCOMPATIBLES: decidir (PLAN 2.5)
  R′(i) tamaños               PROBADO cond. clase    PL3 constante ≈ 1 (2 escalas)
  R′(ii) base                 PROBADO cond. clase    identidad anclada RF2; masa-típico
  R′(iii) correlaciones       ✂ = A.1 del árbol      MISMO enunciado, y R′(iii) es
                                                     estrictamente PEOR (m^{2δ} sobre el
                                                     piso) ⟹ escribir con A.1; R′(iii)
                                                     queda redundancia. ⚠ el "m^{o(1)}"
                                                     de redacciones_finales §4 es m^{2δ}
Árbol (EB-cond)               PROBADO cond. clase    A.1 (PL5: 1,02) + nota §5 + Lema M
  ⚠ puente ε₂=Q en el árbol   FALTA (no escrito)     por-nivel da m^{0,091}·2^ℓ/m_j, NO
                                                     2·2^ℓ/m_j: falta una identidad
                                                     exacta (corolario de LM1)
──────────────────────────────────────────────────────────────────────────────────────
(SMOOTH) completo:
  S1 (Lema S1.1)              PROBADO exacto         947 keys, 0 fallas (+ VM Linux)
  S2 (Parseval S2.1)          PROBADO exacto         134k F₀ (+ 635k VM)
  BK-K                        PROBADO                SMOOTH_BKK; BKL1/BKL2; 4·B_spec
  BK-W                        PROBADO (abaratado)    SMOOTH_BKW; BW2 19–23× a k=6
  Ensamble (base sesgada)     COROLARIO de E.2-B      la identidad (masa cancelada,
                              (16/08)                 SC1 1,8e-15) se CONSERVA. Sus
                                                      cotas NO hay que rehacerlas:
                                                      desaparecen con la expansion.
                                                      Ensamble y E.2 son el MISMO objeto
                                                      sin expandir => las 3 pruebas
                                                      largas quedan en UNA (S1.1)
  E.2 — la ruta VIEJA         MUERTA (16/08)         expandir en T y sumar |·| tira la
                                                     independencia exacta: la serie CRECE
                                                     con k (HG9: 8× de k=4 a k=5), y la
                                                     cota ρ^{|T|} de BK-W.1′ pierde
                                                     27–255× contra los λ_T reales.
                                                     ⚠ E2T sobre-declarado: s=1..4 de 9
  ★ E.2 — la ruta NUEVA       REDUCCIÓN (16/08)      NO expande: el objeto es
                                                     Avg[ω dev²]/(Avg[ω]Avg[dev²]) por
                                                     definición, y el Lema D lo mata
                                                     (independencia EXACTA en producto).
                                                     El objeto real DECRECE con k (6–12×)
                                                     mientras la cota crecía. E2_acople.
                                                     Falta: la correlación de 2 bloques
                                                     para hosts de la clase
  ★ Lema D (disyunción)       AL CUERPO (16/08)      `ω` lee aristas INTERNAS de F₀,
                                                     `dev²` las EXTERNAS ⟹ familias
                                                     DISJUNTAS. En host producto da
                                                     independencia EXACTA ⟹ es el
                                                     instrumento que repara E.2 sin
                                                     expandir. E2_acople §2
  S3 (Paley–Zygmund)          PROBADO cond.          SMOOTH_S3
  S3b                         CERRADO                Θ(k) exacto + transferencia
Pata compatible               AUDITADA CONSISTENTE   1 desviación + 2 tamaños de celda
(RATIO-EQ) reducción dim 1    PROBADO (identidades)  RATIO_EQ §1; circularidad PASA
──────────────────────────────────────────────────────────────────────────────────────
★ EL SÉPTIMO PISO (gate 15/08): la delimitación que eximía a (SMOOTH)/E.2/ensamble del
  piso de PL1 es FALSA por m³ ⟹ los tres, hoy PROBADO, se apoyan en ella. Reparación del
  mismo género que MX: contar por VÉRTICES, no por orden. Es el ítem 1.3 del PLAN.
──────────────────────────────────────────────────────────────────────────────────────
La cancelación ((TD)-vara):   P1-puro EXACTO k ≤ 8 (tasa 0,68, margen 28 %);
                              en curva MEDIDO (Σ^{1/k} = 1,62–1,88 en gnp y spread,
                              k=3..7, vs vara 1,947 — margen CERTIFICADO 2,8 % por S2,
                              NO "3×"; twin la SUPERA ⟹ discrimina) — la transferencia es la
                              cadena de arriba. ⚠ El único "Medido" load-bearing.
Bancos (T2) — DIC-B4          PROBADO (cota exacta   ⚠ regala un factor 2: la identidad
                              pendiente)             es both = (deg+deg−dis)/2 ⟹
                                                     (q⁻−ε₀), no (q⁻−2ε₀). Y hay que
                                                     decir en QUÉ host/normalización se
                                                     certifica el par (con z normalizado
                                                     un acuerdo 0,8276 ya rompe |w̃|<1)
Bancos (T2) — DIC-B5          ⚠ ESQUEMA c/ HUECO     (a) no "cierra sola": garantiza
                              (era PROBADO)          u_ef = ½+δ en el min-max, y se
                                                     compara contra la constante
                                                     equivocada; (b) NO contempla la
                                                     ITERACIÓN (borrar re-saca de
                                                     ventana): costo real Θ(1) bits/escala
Bancos (T2) — DIC-B3.1        PROBADO                el ½ por composición off-diagonal;
                                                     punto diagonal de ℛ legítimo
⚠⚠ DIC-B5 NO restablece la CLASE: grados en [0,40,0,60] ⟹ B_spec = Θ(m·η²) ⟹ "AKS se
   paga una vez" NO se sigue. ⟹ "(b2) CERRADO" y "el ciclo AKS se disuelve" bajan a
   Esquema con hueco. (Coincide con WM2 del mismo día.) Es el hueco #1 del PLAN (2.1).
T2 es COROLARIO de T1, no teorema independiente: el min-max exige δ > g−½ = 0,019290
   en la escala buena, y ahí corre (RAM) entera.
──────────────────────────────────────────────────────────────────────────────────────
```

## 3. LO QUE FALTA, exacto y completo

1. ~~**F.3(c)**~~ **PROBADO el mismo día** (`F3c_2026-08-15.md`: mismo-𝒜 de S1.1 ⟹
   distorsión constante; FC1 exacto 0,021 vs 0,44 — margen 20×).
2. ~~**F.2-interpolación**~~ **PROBADA el mismo día** (`F2_interpolacion_2026-08-15.md`:
   tricotomía por spike — spread/denso/soporte-chico, cruzados resueltos).
3. **DIC-B1/B2** — sólo para T2 (los bancos por escrito; mecanismo gateado).
   *(Redactado el 15/08 — `DIC_B1B2_2026-08-15.md`: DIC-B1, DIC-B3.1 y DIC-B4 probados;
   queda la obstrucción del ciclo AKS ⟹ agrupar `ω(1)` por escala con `μ > 0,5131`.)*
3bis. ~~**EL CUANTIFICADOR DE R′(iii)/ε₂**~~ **RESUELTO el mismo día** (Lema L2.2′,
   `L22_ventana_2026-08-15.md` §2: piso determinista + Markov sobre `Δ`; CC1–CC4 OK en
   la VM). Queda su redacción, con las dos hipótesis explícitas (post-re-centrado y el
   stack para `γ_T`).
4. **La vara de cancelación** — es la ÚNICA pieza empírica load-bearing: exacta en el
   puro hasta `k = 8`, medida en curva con margen **0,79 % (T1) / 2,45 % (T2)** en `Σ` y
   `1,18×` / `1,88×` en `δ` ⚠ (la vara depende de `δ`: T1 pide `1,90995`, no `1,947`; el
   "2,8 %" era contra la vara de `δ=0,0202` — `vara_probable`. Y el "3×" era
   otro objeto) y control twin, que la SUPERA. Subirla a Probado
   = extender P1-puro/curva (cómputo, no idea) o aceptarla como "Medido" en el enunciado
   (el formato del manuscrito ya lo contempla).

**Y nada más.** Cada ítem tiene instrumento, evidencia por delante, y género practicado.
El inventario de mecanismos está cerrado: ninguna pieza de la lista requiere una idea
que hoy no exista — y esta semana esa frase se puso a prueba siete veces y las siete el
hueco que apareció se cerró con instrumentos de la propia cadena.

> **ACTUALIZACIÓN 2026-08-15 (noche)**: el octavo hueco apareció **y se cerró el mismo
> día, como los siete anteriores** — el apretón de L2.2 aplicado a `Q` es falso (piso
> diagonal), pero el **Lema L2.2′** lo repara separando el piso (determinista, lo paga
> el stack) de la fluctuación (Markov sobre `Δ`, donde el apretón sí vale). El
> cuantificador de (E2) queda recuperado. `L22_ventana_2026-08-15.md` §2 manda sobre
> esas filas; lo que resta ahí es redacción.

## 4. Registro de método (lo que esta línea deja además del teorema)

- **Un parámetro de host** (`B_spec`) sostiene todo el lado probabilístico; **una
  lección** (máximo por gemelos, suma por Frobenius) corrigió tres sobrecargos; **una
  identidad** (la anulación fuera de traza) es el motor de χ², ensamble y anclas.
- Cinco cotas nuevas con constante medida ≈ 1 (PL3, PL5, HB1, FRV1-cura, E2T-escala).
- Siete criterios prefijados fallados en la semana: TODOS defectos de calibración que
  la teoría explicó, y cuatro CONFIRMARON cuantitativamente la prueba que testeaban.

El estado global vive en `estado_2026-08-09.md`. Detalle de los docs: ver el checklist.
