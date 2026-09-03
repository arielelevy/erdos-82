# La película completa de (RAM)/T2: qué separa HOY a T2 de «Probado», nodo por nodo

> **Qué es esto (02/09, tarde).** Ariel: «cerremos RAM; pensá bien antes de seguir si se
> puede mirar la película completa». Ésta es la película: la cadena ENTERA de T2 con la
> etiqueta REAL de cada nodo al 02/09, cruzando el checklist maestro del 15/08
> (`RAM_cierre`), los cierres del 16/08 (`BLOQUE_B_cerrado`, `RAM_simplificacion_v2`,
> `ESTATUS`), el esqueleto del manuscrito (`paper/ram/RAM_esqueleto_2026-08-16.md`) y las
> notas del 01–02/09 sobre la vara. Tres auditorías adversariales independientes (rama
> estructural/bancos; rama probabilística; gate+esqueleto), integradas acá.
>
> **La frase que hay que corregir primero**: «T2 es condicional a la vara y a nada más»
> (`ESTATUS` §2, `BLOQUE_B_cerrado`, `CLAUDE.md`, `MAPA.md`) **no es lo que dice el propio
> esqueleto del manuscrito**, que enuncia T2 sobre la CLASE `𝒞` de hosts que cumplen (H2),
> condicional a (H2), a la vara y a ítems del mecanismo estructural, con dos filas más de su
> tabla en «Reducción validada» y «Medido». La vara es el ítem más cargado, no el único.

---

## 0. Los dos teoremas, como los enuncia el esqueleto (16/08)

- **T1**: `δ < δ* = 0,0356`; todo `G` cuyo host preprocesado (Def. 3.1: P1 densidad, P2 AKS,
  P3 ventana, P4 re-centrado) cumple **(H1)** gap de gemelos unilateral y **(H2)** `B_spec ≤
  m^{b₀}`, `b₀ = 0,20`, tiene `F(G) ≥ (½+δ)log₂n`. Rango con contenido: `δ ∈ (0,01929, 0,0356)`.
  Etiqueta: **Condicional a (H1), (H2) y la vara (Medido)**.
- **T2**: `liminf f_𝒞(n)/log₂n ≥ g + Δ`, `Δ = 0,0031`, con `𝒞` = grafos cuyo host cumple
  (H2). **Sin (H1)** (los bancos la eliminan). Etiqueta: **Condicional a (H2), a la vara y a
  los ítems abiertos del mecanismo estructural**. El propio esqueleto: «**no** es una cota para
  el problema de Erdős tal como se plantea, sino para la clase».

⟹ **Para «cerrar RAM» hay que cerrar T2 sobre `𝒞`** (lo que el manuscrito promete), y
separadamente decidir si (H2) se puede eliminar (hoy NO: «(H2) NO se elimina por esta vía y
queda en los dos teoremas», esqueleto §2).

## 1. Rama estructural / bancos / hipótesis de host — auditoría (02/09)

Tabla resumida (fuente y detalle: informe de auditoría integrado abajo en §1.1):

```
NODO                            ETIQUETA VIGENTE                 ¿ESCRITA?     LO QUE FALTA
P1 WLOG densidad (Lema COMP)    Probado                          sí            rango q∈[½,0,544]: "falta la línea de concentración"
P2 AKS                          Probado (cita Thm 1.2 AKS)       cita          ε sin fijar (mueve n₀ 4,8×); ★ P2 es hipótesis ACTIVA de la vara (01/09)
P3 ventana / P4 re-centrado     P3 Probado; P4 MEDIDO            P4 no         P4 no entrega (H2) (DEF_host)
Dicotomía perfil/boost          Probado + CUENTA (C_cake)        parcial       C_cake density-free "reescritura pendiente"
Lema 11 GNNW (asimétrico)       BLINDADO (verificado vs PDF)     cita          ⚠ disyunción B∩Z "falta 1 línea" desde 09/08, NUNCA escrita
Conjunta δ* = 0,0356            Cuenta (2 implementaciones)      cómputo       depende de h_GNNW y de (H2): κ = b₀/4 > δ*
(H1) gap unilateral             HIPÓTESIS (T1) / bancos (T2)     sí            tercera rama (c) de la tricotomía: redacción
(H2) clase espectral            ⚠⚠ CONTRADICTORIA               NO            ver §1.2: es HIPÓTESIS en el esqueleto; "por construcción" es tautológico
(H2_i) por escala               Reducción → "Probado mód. red."  3 líneas      ⚠ circular con T2: usa σ = 0,0318 de los bancos de T2 para T1
F.4 residual = clase            Probado                          sí            usa el corte
DIC-B1, B2                      Probado (gate) / cond. re-entrada párrafo      re-entrada
DIC-B3.1 + |B_R−B_B| ≤ 2gL_f    Probado / PROBADA (16/08, 4 líneas) sí         encogimiento por η (∂ℛ): nunca escrito
DIC-B4 both-sides               Probado (cota corregida)         1 línea       "en QUÉ host/normalización se certifica el par": sin respuesta
DIC-B5(a)                        Probado, margen 0,0015           sí            no cierra sola (u_ef = min)
DIC-B5(b′) peel acumulativo     "REPARADO" (16/08)               párrafo       ⚠ HG4 midió que el peel excede 3–47× y "la ventana NO lo arregla"; no re-simulado
Hueco de clase por escala       "cerrado" por HG12 (MEDIDO, 5 celdas) NO       RAM_cierre y DIC_B1B2 siguen diciendo ESQUEMA CON HUECO
Re-entrada B.3 (0,187 b/v)      "Cerrado"                        NO            es un barrido + una afirmación; "F.4 corre por-host sin consumir del padre" sin nota
n₀ (layer-cake + AKS)           Cuenta                           sí            GATE3 #12 parcial: orden P1/P2 en el esqueleto
q⁺ = 0,570 / balance            Cuenta                           cómputo       depende de ε₀ = 0,0440 ("si algún consumidor pide > 0,068, T2 muere")
```

### 1.1 Los NO CERRADOS de esta rama, por gravedad (auditoría literal)

**Bloqueantes para T2**
1. **(H2) no está probada como consecuencia del preprocesamiento.** Lo escrito («el corte
   remueve lo que supera `m^{1+b₀}`») es tautológico; lo que le da contenido —la absorción
   del subespacio removido en R′/árbol con `δ < (1−σ)κ` y la re-derivación RQ rank-r— está en
   «Reducción» / «Esquema-con-evidencia» / «pendiente» (`RQ_rank_r:6`, `RQ_modulado_constante:5`).
   El esqueleto la enuncia como **Hipótesis** en los dos teoremas.
2. **Hueco de clase por escala**: cerrado sólo por medición (HG12, 5 celdas, `η ≤ 0,15`
   contra la ventana operativa `η ≈ 0,044`). Sin él, cada escala de bancado no restablece
   `B_spec` y la inducción de DIC-B2 no puede invocar (RAM) en la escala siguiente.
3. **Re-entrada B.3**: «Cerrado» sin prueba escrita.
4. **La vara** (Medido; margen 2,45 % T2) — ver §3.

**Graves**: DIC-B4 «en qué host se certifica el par»; DIC-B5(b′) no re-simulado tras HG4;
circularidad (H2_i) ↔ bancos para T1; disyunción `B∩Z` del Lema 11 («falta 1 línea», nunca
escrita); encogimiento por `η` de DIC-B3.1; (P3)/(P4) conmutan sin justificar; `ε` de P2 sin fijar.

**Redacción**: rama (c) anti-gemelos; `C_cake(t)` density-free; orden P1/P2 en esqueleto §2;
tabla 2.1 del esqueleto desactualizada respecto de su propio §2.

### 1.2 Contradicciones entre notas (todas del 16/08 salvo indicación)

- **(H2)**: `DEF_host:57-60` «(P4) NO la garantiza… figura como hipótesis» vs `PLAN_T2:11` y
  `ESTATUS:29-32` «el corte la entrega por construcción» vs esqueleto §3.3 «el corte prueba
  (H2) pero cobra `δ < κ`… figura como hipótesis». La salida técnica del esqueleto: corte
  (Probado, cobra) ≠ estimador (Medido, gratis); ESTATUS/PLAN colapsan los dos.
- `ruta_incondicional:57-61` declara «(a) CERRADO» citando `RQ_rank_r` y
  `RQ_modulado_constante`, cuyas etiquetas propias dicen «pendiente» y «Esquema».
- Hueco de clase: `RAM_cierre:172-174`, `DIC_B1B2:360-362` «ESQUEMA CON HUECO» vs
  `huecos_medidos:355` «CERRADO» vs esqueleto:271 «Reducción». Nunca se corrigieron.
- `|B_R−B_B|`: `BLOQUE_B` «PROBADA» vs esqueleto tabla «Abierto».
- Re-entrada: `BLOQUE_B` «CERRADO» vs esqueleto:280 y `PARA_CERRAR_RAM` (23/08) «sin escribir».
- Umbral de T2: `RAM_cierre:30-33` «δ ≥ 0,0273» vs esqueleto «el real es g−½ = 0,01929».
- Estatus de (RAM) en `MAPA`/`README`/`CLAUDE` («sólo la vara») vs esqueleto (T2 condicional
  a (H2) + vara + 3 ítems) vs 01/09 (casi-regularidad P2 como hipótesis activa de la vara).

## 2. Rama probabilística — auditoría (02/09)

```
NODO                          ETIQUETA VIGENTE                 ¿ESCRITA?        LO QUE FALTA
LM1 Parseval graduado         Probado exacto                   sí (3 líneas)    pipeline de centrado (host→columna) pedido como Definición, no escrito; demostración del paper [ ]
Lema M                        Probado exacto                   esquema          recurrencia esbozada, no paso a paso
Lema D                        Probado (host producto)          sí               el uso load-bearing (E.2-B) es sobre host FIJO
LM4 Markov masa-típico        "lema maestro"                   ⚠ NO             sin enunciado ni prueba en ningún doc; R′(ii) y el cuantificador lo consumen
Lema E / (H̄) B.1 B.2          Probados                         sí               "arquitectura de consumo" señalizada desde 15/08, nunca auditada
Motor Gram BK-K.2             Probado; K.3a cond. clase        sí               cond. clase
L2.2′ enunciado / paso (2)    Probado cond. clase / VERIFICADO parcial          cierre de la cuadrática sólo MEDIDO (HG6, 44×); "chequeos finos" sin escribir
Puente Q(L∪F) en el árbol     Probado ⚠ "falta escribirlo"     ⚠ NO             identidad verificada 2e−15; sin lema; nadie mostró que recupera 2·2^ℓ/m_j y no m^{0,091}·2^ℓ/m_j
R′(i), R′(iii)                Probado cond. clase              sí, PERO         probadas con el L2.2 del APRETÓN REFUTADO; no re-derivadas sobre L2.2′
R′(ii)                        Probado cond. clase              ½ página         usa LM4 (no escrito)
Árbol A.1 / inducción         A.1 Probado; inducción ESQUEMA FUERTE vs "Probado" 1 párrafo   "falta la redacción fina"; depende del puente
S1.1                          Probado exacto (947 keys)        sí               demostración completa del paper [ ]; es LA prueba larga
S2.1, BK-K, BK-W              Probados                         sí               BK-W.1′ ensamble muerto
Ensamble                      corolario de E.2-B               —                hereda todo de E.2-B
★ E.2-B (núcleo analítico)    REDUCCIÓN ESCRITA                esquema (i)-(v)  paso host-fijo E[·]→Avg "a primer orden"; telescopio sin prueba; exponente O(m^{−k₁/2}) SIN FIJAR (−5,4 vs −1,5, 4 puntos); test k₁=3 m∈{48,64,96} NO corrido
S3 Paley–Zygmund              Probado cond. (S2b = E.2-B)      sí               cond. a E.2-B
Séptimo piso (HG3)            CONFIRMADO; "disuelto" por E.2-B —                reparado SI E.2-B cierra
MX / MX′ / E_den              refutado / Probado / desaparece  sí               —
F.2 F.3 F.4                   Probados                         sí               escritura: F.3c′ (HECHA), tercera rama, FR3-borrado
RATIO-EQ                      Probado                          sí               —
H-cola / layer-cake           Probado cond. (H̄-final)          sí               VUELVE al camino crítico (δ* usa su γ); γ* por orden nunca cerrado
Ψ, M1, M2-min                 cadena vieja, sustituida         —                su residuo ES la vara
La vara                       Medido; T-ens Probado; host ABIERTO   parcial     §3
```

**NO cerrados (bloqueantes)**: (1) la vara lado host; (2) **E.2-B** no es Probado (host fijo,
telescopio, exponente); (3) **puente `Q(L∪F)`** no escrito; (4) toda la cadena «cond. clase»
cuelga de (H2), hipótesis. **Graves**: LM4 sin enunciado; R′(i)/(iii) sobre el apretón
refutado; cuadrática de L2.2′ sólo medida; consumo de (H̄) sin auditar; γ* del layer-cake;
inducción del árbol en esquema. **Redacción**: LM1 y S1.1 completas, centrado, LaTeX.

**Contradicciones**: «revalidar E.2 con ω real» HECHA (`E2_acople:151-181`) vs «falta» en
`RAM_simplificacion_v2:102`; `E_den` pendiente vs desaparece; inducción esquema vs probado;
R′(iii) «cierra por el apretón» (refutado); puente «FALTA» vs «Probado»; RATIO-EQ
«pendiente» vs «PASA»; H-cola fuera vs dentro del camino crítico.

## 3. La vara (01–02/09)

```
T-ens (ensemble)                              PROBADO dado MW/LW leídos
(RB) rareza de sesgos de todo orden (H2)      PROBADO (En-K + W1 + C1-E-c), C' = 1−b₀ = 0,8 > c
k-local RMS-uniforme (Parseval)               PROBADO para S típico, condición c < 1−b₀
(L-marg) mecanismo dos puntos                 PROBADO libre + MEDIDO 13/13 compatible
(L-marg) switching agregado                   ESQUEMA; residuo (4a): fibras débil e^{O(j)}
(L-corr)                                      = (H1)/(H_2); ABIERTO (forma dicha)
test adversarial                              sin contraejemplo en clase; P2 es hipótesis ACTIVA
```

## 4. Gate del manuscrito y numerología — auditoría (02/09)

**Estado del manuscrito**: `paper/ram/` tiene esqueleto (md), 4 revisiones, GATE3 y
validaciones. **No hay ningún `.tex`**: el checklist del esqueleto sigue `[ ]` en LaTeX.

**Bloqueantes/graves de GATE3 y revisiones**: casi todos cerrados en el esqueleto (H2 sobre
`X̃`, T2 sobre `𝒞`, `b₀`, `n₀`, §4(b), §5). Quedan: (i) orden P1/P2 **no invertido** en
Teorema 1 y §3.3 (§5 exige el inverso); (ii) esqueleto §0 sigue diciendo «las cotas
inferiores pasan todas por `F ≥ hom`», refutado en su propio §5 (Prömel–Rödl); (iii) tabla
2.1 contradice al texto del teorema en (H2_i), anti-gemelos, `|B_R−B_B|`; (iv) el umbral
`δ ≥ 0,0273` de `RAM_cierre` vs `g−½ = 0,01929` del esqueleto; (v) `RAM_redacciones_finales`
sigue etiquetando MX «Probado cond. clase» cuando fue refutado.

**Las dos filas de la tabla 2.1 que no son la vara**:
- **Núcleo analítico (§3.6) — «Reducción validada»**: el cociente `Avg_adm[dev²]/Avg[dev²]`.
  Probado en el modelo producto (Lema D). En host FIJO, el paso `E[·] → Avg` está escrito
  «sólo a primer orden» (`O(k₁²β₂)`), **falta el control de órdenes superiores**, y el
  término `O(m^{−k₁/2})` tiene el **exponente sin fijar** (pendiente medida `−5,4` vs `−1,5`,
  4 puntos ruidosos; test propuesto `k₁=3, m∈{48,64,96}` NO corrido). «Validada» = el control
  adversarial separa `6–10×`: evidencia, no prueba. (`E2_acople:95-105,188-198`).
- **Estimador de perfil (§3.3 ii) — «Medido»**: re-centrado por pares con perfil estimado;
  energía `75,8 → 3,99`, `m = 1024, 2048`. Para Probado falta un teorema de que devuelve
  `B_spec ≤ m^{b₀}` sobre toda la clase («no hay teorema», `DEF_host:57-60`). La alternativa
  Probada (el corte) cobra `δ < κ = b₀/4` y arrastra la re-derivación RQ rank-r, que sigue
  «pendiente / Esquema-con-evidencia».

**Escritura pendiente de ESTATUS §6**: (H2) por construcción en la Def. 3.1 → NO (es
hipótesis, y «por construcción» es tautológico sin la absorción); F.3c′ → HECHO 16/08; tercera
rama anti-gemelos → texto en `antigemelos_cerrado`, sin encaje en el esqueleto; re-entrada →
NO escrita; re-etiquetar B.2 → ítem mal especificado (ya figura Probado); LaTeX → NO.
Celdas `noresu` de la vara (`k = 5, 7`) y `k = 8, 9` con el instrumento viejo: nunca
resueltas (A.1 quedó en «5 de 21 corridas»). Exponente de la fluctuación de muestreo (E2_acople): sin fijar.

**Numerología**: `δ* = 0,0356`, `δ′ = 0,0224`, `q⁺ = 0,570`, `Δ = 0,0031`, `g = 0,51929`,
`ε₀(δ*) = 0,04401`, `b₀ = 0,20`, `κ = 0,05`, `(1−σ)κ = 0,0484` ✔ consistentes. ⚠ La vara se
cita como «1,947, margen 2,8 %» en Teorema 1 y tabla 2.1, y el propio §3.7 dice que eso
sobreestima el margen de T1 `3,5×`: los márgenes por teorema son **0,79 % (T1, vara 1,90995)**
y **2,45 % (T2, 1,94143)**; y coexisten DOS varas legadas (`1,94689` a `δ=0,0202`, `1,94739` a
`c=0,52, δ=0,02`), ninguna es `δ*` ni `δ′`. El «3,6 % puntual» del esqueleto fue refutado la
noche del 16/08 (`vara_2026-08-16` §6). Piso diagonal `(2^ℓ−1)/n` vs `2^{|L|}/|U|` en dos
lugares. Precisión de Parseval `6·10⁻¹⁴` es de otra identidad (la de trazas da `1e−13`).

## 5. La lectura: qué separa a T2 de «Probado», ordenado por lo que puede MATARLO

La frase «T2 es condicional sólo a la vara» era falsa por optimista: el propio esqueleto y
las tres auditorías muestran **tres clases de faltantes**, y sólo una es la vara.

### 5.1 Lo que puede matar T2 (hay que TESTEAR antes de escribir nada)

```
K1  Hueco de clase por escala      "cerrado" por HG12 (5 celdas, η ≤ 0,15); HG4 midió que el peel
    (DIC-B5 no restablece B_spec)   excede 3–47× y "la ventana NO lo arregla". Si B_spec no se
                                    restablece por escala, DIC-B2 no puede invocar (RAM) en la escala
                                    siguiente y la ARQUITECTURA DE BANCOS de T2 cae entera.
                                    TEST: simular el peel a la η operativa (0,044) con re-centrado por
                                    pares, medir B_spec por escala hasta m_f = n^{0,968}.  BARATO.
K2  E.2-B, exponente de O(m^{−k₁/2}) "Reducción validada"; pendiente medida −5,4 vs −1,5 con 4 puntos
                                    ruidosos. Si el exponente real es peor que el que la cadena consume,
                                    el núcleo analítico no cierra. TEST propuesto y NUNCA CORRIDO:
                                    k₁ = 3, m ∈ {48, 64, 96}.  BARATO.
K3  La vara, lado host              ESQUEMA con residuo (4a) + (L-corr). Único ítem de INVESTIGACIÓN.
                                    Sin contraejemplo chico; entradas probadas ((RB), Parseval).
```

### 5.2 Lo que hay que PROBAR (técnico, "Reducción" con prueba no escrita)

```
P1  E.2-B en host fijo: E[·] → Avg a todo orden + la cota de telescopio       (≈ 2 pp, género MW/Lema D)
P2  Puente Q(L∪F) como lema, con el exponente correcto (2·2^ℓ/m_j)              (1 p)
P3  Re-entrada B.3: F.4 corre por-host sin consumir del padre; la cadena
    probabilística se omite en escalas de bancado con las constantes de (H2_i)   (1–2 pp)
P4  (H2) como consecuencia: absorción del subespacio removido (Reducción) +
    re-derivación RQ rank-r ("pendiente")  — o dejar (H2) en la definición de 𝒞   (decisión)
P5  R′(i), R′(iii) re-derivadas sobre L2.2′; cierre de la cuadrática de L2.2′    (1 p)
P6  LM4 enunciado y probado (Markov masa-típico)                                 (½ p)
P7  DIC-B4 "en qué host se certifica el par"; DIC-B5(b′) re-simulado tras HG4;
    η-encogimiento de DIC-B3.1; B∩Z del Lema 11 (1 línea); (P3)/(P4) conmutan     (1–2 pp)
P8  Circularidad (H2_i) ↔ σ de los bancos para T1                                (decidir)
```

### 5.3 Lo que hay que ESCRIBIR (sin riesgo matemático)

Todo el LaTeX (no hay `.tex`); demostraciones completas de LM1 y S1.1; pipeline de centrado
como Definición; tercera rama anti-gemelos en el teorema; orden P1/P2; §0 vs §5 sobre
`F ≥ hom`; tabla 2.1 alineada con el texto; varas y márgenes por teorema (0,79 % / 2,45 %) y
retirar el «3,6 % puntual»; MX en `redacciones_finales`; `C_cake` density-free; `ε` de P2 y
`ε₀` fijados en un solo lugar; celdas `noresu` de la vara.

### 5.4 Qué es T2 cuando cierre, dicho sin maquillaje

`liminf f_𝒞(n)/log₂n ≥ 0,51929 + 0,0031` **sobre la clase `𝒞`** de grafos cuyo host
preprocesado cumple (H2), con casi-regularidad (P2) usada activamente por la vara. **No es
una cota para `f(n)`** salvo que (H2) se elimine (P4: hoy Reducción + pendiente). El aporte
real es el aparato (LM1, no expandir, Lema D, la vara como objeto Krawtchouk/dos puntos), y
el número es `+0,0031` sobre GNNW con vida útil finita (break-even 0,79 % en `B` para T2).

## 6. K1 y K2, CORRIDOS (02/09 tarde): ninguno mata — y los dos corrigen una etiqueta

### 6.1 K2 — el exponente de E.2-B (`codigo/k2_exponente_e2b.jl`, log en `resultados_funsearch/k1k2/`)

`E_rel` con la ω REAL de S1.1 (copiada literal de `hg13`), `k₁ = 3`, 5 semillas por `m`:

```
              m =   32       48       64       96      128     pendiente log-log
 gnp   media E_rel 0,0402   0,0384   0,0856   0,0214   0,0213     −0,56   (cv 0,5–0,9; m=128 cv 1,78)
 bloques           0,0500   0,0329   0,0573   0,0196   0,0155     −0,84   (cv 0,7–0,9)
 twin m=48         0,233 contra sanos 0,038: ratio 6,1 ⟹ DISCRIMINA (K2-3 pasa)
```

**Veredicto (criterio prefijado)**: decae, pero **más lento que el `m^{−k₁/2} = m^{−1,5}`
declarado** — pendiente `−0,56 / −0,84`. Es `o(1)`, así que **E.2-B no se cae**; y la
pendiente es la que predice el **primer término** del Lema E.2-B (`O(k₁²β₂) = O(m^{−1/2}·log²m)`,
el del stack), no la del muestreo. ⟹ **etiqueta corregida**: el `O(m^{−k₁/2})` de la
fluctuación de muestreo queda como cota no verificada y subdominante; lo medido es el término
del stack. La dispersión entre semillas es alta (cv 0,5–0,9): con 5 semillas la pendiente
tiene error ~±0,3.

### 6.2 K1 — la clase por escala sobre la recursión REAL (`codigo/k1_clase_por_escala.jl`, `k1_plantado.jl`)

Sub-host `G[T]`, `T` = lado común mayor del par más casi-gemelo; tres niveles desde `m = 2048`;
`B_spec` del re-centrado por pares con perfil ESTIMADO contra el gnp del mismo tamaño:

```
 host          nivel 0 → 1 → 2 → 3      |T|: 2048 → …        B_est/B_gnp por nivel     B_signos nivel 0
 gnp           1,00 / 0,95 / 0,95 / 1,01   1024? 181, 67       todos ≤ 1,03              4,0
 perfil η=0,10 1,00 / 1,02 / 1,01 / 1,02   770, 332, 148       todos ≤ 1,03              32,4  (K1-4: infla sin re-centrar)
 perfil η=0,15 1,00 / 0,98 / 1,01 / 1,03   903, 496, 272       todos ≤ 1,03              75,4
 bloques       1,00 / 1,01 / 0,98 / 1,03   611, 213, 70        todos ≤ 1,03              8,2
 PLANTADO (par al 0,951, viola (H1))  1,01 / 1,01 / 0,99 / 0,94   975, 282, 89          4,0
```

**(K1-1) PASA 16/16**: el re-centrado por pares estimado deja `B_spec` **al nivel gnp en
todos los niveles y familias**, incluida la que de verdad dispara el bancado (par plantado
al 0,951: su lado común de 975 vértices queda en clase, razón 1,01). **(K1-4)** el control
no es vacuo (sin re-centrar los hosts con perfil dan 32 y 75). **(K1-2)** «#autovalores con
`λ² > |T|^{1+b₀}` ≤ 14» da 15 en dos celdas — pero es artefacto: a `|T| < 1024`,
`|T|^{0,2} < 4 = B_gnp`, o sea **(H2) con `b₀ = 0,2` no la cumple ni gnp por debajo de
`m ≈ 1024`**; el umbral es asintótico y el estadístico que decide es la razón a gnp.

**Veredicto**: el hueco de clase por escala **no mata**: la recursión real, en cinco familias
y tres niveles, conserva la clase a 0 bits con el estimador. Sigue siendo **Medido** (ahora
16 celdas, 3 niveles, con el par que viola (H1)), no Probado — y la observación de escala
(`m^{b₀} < B_gnp` para `m < 1024`) hay que escribirla en el enunciado de (H2).

### 6.3 Consecuencia para el orden

K1 y K2 no matan la arquitectura. Lo que queda es K3 (la vara, lado host: switching agregado
+ (4a)) como único ítem de investigación, y P1–P8 + LaTeX como escritura con riesgo. Ambos
tests dejaron una etiqueta corregida cada uno (exponente de E.2-B; umbral de (H2) a `m` chico).

### 5.4bis ⚠⚠ P1 NO es escritura (03/09): E.2-B comparte el núcleo abierto de la vara

Al ir a escribir P1 (E.2-B en host fijo): el «telescopio arista por arista» de `E2_acople` §4(v)
condiciona una `k₁`-tupla a su patrón interno COMPLETO (`C(k₁,2)+2k₁` bits) y afirma que cada bit
cuesta `Cβ₂`. Con **`k₁ = |F₀| = k−1 = Θ(log m)`** (`SMOOTH_S2`, `E2_acople:120`) eso es un evento
`2^{−C(k₁,2)} = m^{−Θ(log m)}` y la afirmación es sobre la **familia de copias inducidas etiquetadas
de un grafo de `Θ(log m)` vértices** con un estadístico externo — el mismo objeto `k`-local que el
lema de fibras de n3 (allí en el ensemble) y que (IND-D)/(4a-ν) en la vara. **No lo controla (H2)**
(orden 2) y la forma `max_π` **no puede valer puntualmente** para `c > ½` ni bajo (H∞) (CS da
`2^k·m^{−1/2} = m^{0,02}`); la cota de covarianza sólo necesita la forma **`L¹` sobre `π` pesada
por `P(π)`**, que es la que hay que enunciar. ⟹ **P1 pasa de «escritura» a «mismo núcleo abierto
que la vara»**: un único lema agregado del tipo «los estadísticos externos condicionados al
patrón interno de una `Θ(log m)`-tupla son `L¹`-cercanos a los no condicionados» serviría a los
dos (E.2-B y (L-marg)). La etiqueta «Reducción sin ítems abiertos» de `E2_acople` estaba
sobre-declarada; la auditoría ya lo había marcado («host fijo sólo a primer orden»).

## 7. VISTA DESDE ARRIBA (03/09): qué cierra RAM, qué cuesta, y qué se pierde

Después de dos días de auditoría, tests y tres intentos de prueba, la cadena de T2 tiene **UN
solo núcleo abierto**, que aparece con cinco nombres — (1r′)/término (3), (4a)/(4a-ν), (IND-D),
(CONTEO-PRECISO)/(HEAVY), y el telescopio de E.2-B (P1) —: **que las estadísticas externas de una
`Θ(log m)`-tupla condicionada a su patrón interno son las del modelo producto**, en `L¹`. Todo lo
demás es escritura con riesgo de gate (P2–P8) o LaTeX.

**Lo que lo cierra: redefinir la clase con (H∞).** Con `k`-wise small bias a orden `K = k+3`
(`|bias̃_J| ≤ m^{−1/2+o(1)}`), el **Lema Agregado** (`lema_agregado_Hinf_2026-09-03.md`) prueba ese
núcleo con margen `m^{−0,11}` (contra el `−0,01` de la ruta por (H2) sola), sin `b₀`, sin pesados,
sin selección: cierra (L-marg), (L-corr), (IND-D), y con la misma maquinaria E.2-B (§6 del lema,
Esquema). (HEAVY), (4a-ν) y (COLA-e) **salen del enunciado**. Costo: un gate del lema (una sesión),
E.2-B reescrito en `L¹`, una cláusula en (P3) (densidades del host en `L = O(1)` niveles, o
`ε ≲ 0,07`), y `𝒞 := {hosts preprocesados con (H2) y (H∞)}`.

**Lo que se pierde, dicho claro.** La clase se achica de «sesgos raros a escala layer-cake» a
«pseudoaleatorio a orden `log m`». La franja entre las dos —hosts con sesgos constantes en una
fracción `≤ m^{−C_cake}` de conjuntos, como el código-ventana— queda FUERA del teorema aunque la
vara se MIDA ahí (alineación gnp-nivel, `Λ_j ≈ 1`, `r_J ≈ 1`); en esa franja el enunciado que falta
es exactamente (HEAVY)/(IND-D), que se declara como conjetura con su evidencia adversarial y su
equivalencia con la frontera de la rama B ((RANK-R)). Y bajo (H∞) el host ES ensemble a escala `k`,
así que la parte probabilística de T2 es «T-ens + una transferencia que (H∞) hace rutinaria»: el
aporte real es el aparato y el mecanismo, y el número (`+0,0031`) sobre una clase pseudoaleatoria.

**¿Hay otra cosa que lo cierre sin (H∞)?** No la vi. (i) Bajar el umbral del boost para que
capture cualquier `J` de sesgo constante no funciona: un `J` sesgado parte `V` por paridad de
`|N(u)∩J|`, no da homogéneo. (ii) La clase no excluye pesados por Ramsey (§7a de `prueba_4a_nu`).
(iii) (H4) (cuarto momento) cierra hasta `m ≈ 2^{250}` pero no asintóticamente. (iv) El switching
por (H2) sola cierra sii `c < (2/3)(1−b₀)`, con `b₀ ∈ (0,1424, 0,1966)` y exponente `−0,01`: viable
en el papel, sin holgura numérica, y aun así deja (HEAVY) abierto. ⟹ **(H∞) es la única salida que
convierte lo abierto en escritura.**

**Post-gate del Lema Agregado (03/09 tarde, `lema_agregado_Hinf` §8).** El lema sobrevive como
**un nivel** (forma (DIR), exponente `−0,080+η`, paridad como conteo firmado directo con error
absoluto que decae más rápido que la vara), módulo la **cota de masa media** (medida, sin prueba). Lo
que el gate agregó al camino: **la iteración host→ensemble de `k` niveles** (el término principal
es el modelo producto sobre las sub-cores del HOST, no T-ens; Esquema, inducción MW, costo agregado
`k·m^{−0,08}`). ⟹ el punto 1 del camino pasa a ser: (1a) probar la cota de masa `⟨μ(Π_T)⟩ ≥
m^{−0,62c}` (combinatoria de la ventana), (1b) escribir la iteración, (1c) segundo gate. Suma
1–2 semanas al total: **6–9 semanas**.

**El camino y su costo, sin maquillaje.**
```
 1  gate adversarial del Lema Agregado (Pasos 4, 5′b, 6)                        1 sesión (2–3 agentes)
 2  E.2-B en L¹ con la misma maquinaria (§6 del lema)                            3–5 días
 3  (L-corr) escrito + empalme layer-cake (celdas vacías, franja de w)           2–3 días
 4  P2 puente Q(L∪F) · P3 re-entrada · P5 R′ sobre L2.2′ · P6 LM4 · P7 · P8     1–2 semanas
 5  enunciado: 𝒞 con (H2)+(H∞), (P3) con L niveles, b₀ libre en su banda,
    (HEAVY) como conjetura, márgenes por teorema, tabla 2.1 alineada             2–3 días
 6  LaTeX desde cero (0 .tex hoy) + gate del manuscrito                          2–3 semanas
                                                                         total  5–7 semanas si nada se rompe
```
Riesgo principal: el gate del punto 1 (prueba de una sesión) y el historial del repo con «es
escritura» (P1 acaba de caer de escritura a núcleo). Lo que NO cambia con nada de esto: T2 es
sobre una clase, `+0,0031` sobre GNNW, y no toca #82.

### 5.5 Orden propuesto (una decisión)

**K1 y K2 primero, porque son baratos y pueden matar la arquitectura antes de invertir en
K3.** Si K1 falla, T2 pierde los bancos y vuelve a T1 (con (H1)); si K2 falla, hay que
reescribir el núcleo analítico. Si los dos pasan, se ataca K3 (el switching agregado y (4a))
y en paralelo se escriben P1–P8. Recién ahí el LaTeX.
