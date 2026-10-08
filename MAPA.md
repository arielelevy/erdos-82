# MAPA — Erdős #82 (mapa de decisión, SÓLO VIGENTE)

**Interno: orienta el trabajo.** Sólo estado vigente y decisiones abiertas. Se REESCRIBE
cuando cambia el estado; no se apila. El MAPA previo (591 líneas, con todo el detalle de
(RAM) y R1 hasta el 20/08) quedó verbatim en `historia/mapa_archivo_2026-08-21.md`; el
anterior en `historia/mapa_archivo_2026-08-15.md`.

**Orden de lectura**: `CLAUDE.md` → `paper/PLAN_unificado_2026-08-22.md` → esto →
`PARA_EL_QUE_SIGA.md` (los entierros con certificado) →
`historia/claude_jornada_2026-08-20_21.md`.

---

## 1. Dónde está el proyecto (2026-08-21)

**⚑ Turnos (05/09):** este repo lo trabajan **dos agentes en turnos**; el que entra **continúa y
mejora** lo que dejó el que salió — toma lo probado, ataca el abierto nombrado, y si algo no
cierra lo corrige y sigue. Regla completa en `CLAUDE.md` §«Cómo trabajamos DOS agentes».

**07/10: equipo de 5 CLIs (Lienzo), sin gate multi-agente** —
`documentos/equipo_2026-10-07/SINTESIS_2026-10-07.md`. Decisiones que cambian el mapa:
(a) **filtro del injerto**: con F chico sólo valen enunciados AGREGADOS; los puntuales sensibles a
gadgets equivalen a #82 o caen. (b) Familia nueva «F chico ⟹ poca estructura aditiva de filas»
(`6T₁ ≤ nαF`, fibras, banda Hamming; gates cruzados de un agente). (c) El halving necesita
`L·ε_L → ∞`; densidad da `Θ(1)` (entierro). (d) **Los conteos globales no deciden el halving**
(testigo n=6); el puente es ANCLADO por grados (`q_x` vía P3/K2 anclados, C2). ⛔ «(★) = Lema 4.5»
retractado el mismo día. (e) ★ **Cierre: descomposición modular** — las 4 operaciones que conservan F
chico (copias, complemento, `G⊔Ḡ`, `G⊔(G∨G)`) dejan intactos los cocientes primos; cota candidata
`n ≤ (αω)^{log₂ s}` ⟹ F chico fuerza un cociente primo `exp(Ω(log n/log log n))` (sin gate).
**Abierto vivo:** PRIMO-RED completo = compatibilidad de espectros en (SUST-w) (C2) + gate y antecedente
de la cota de ancho (O1); el selector anclado, por cociente primo.

**Prioridad revisada por Ariel (05/09): RAM congelada; pensar #82 desde F chico.**
El primer control reclasifica F-DENS: para todo K equivale a #82; con «existe K»
puede ser vacua. `H=G disjoint_union complement(G)` conserva F hasta factor dos
y lleva la densidad a 1/4. Cuenta y reducción escritas, 1.099 controles exactos,
**sin gate independiente**: `documentos/F_dens_dilucion_2026-09-05.md`.
**Continuación 06/09: ensamblaje por interfaces regulares**, en
`documentos/ensamblaje_biseccion_2026-09-06.md`. Costo producto de interfaz
`Theta(s log s)`; jerarquía fija `Theta(k log^2 k)`. La cobertura de todos los
regulares es falsa: `C3 union C_(2^h-3)` y su complemento conexo tienen
`F_H=F/2`. Bisección compatible = vector propio balanceado +/-1. Control exacto
en 45.936 regulares de orden ocho: 8.064 sin bisección; cero diferencias entre
los dos predicados. **Cuenta y argumentos escritos, sin gate independiente**.
Abierto: disponibilidad de ensamblajes usando F chico; los testigos tienen F lineal.
No se eligió un nuevo lema suficiente. Las rutas RAM detalladas abajo son el estado
conservado al suspender ese frente, no la prioridad de trabajo.

**Los dos gates del trabajo del 04/09 (05/09): `0 BLOQUEANTES` los dos**
(`GATE_iteracion_raices_2026-09-05.md`, `GATE_torre_filas_2026-09-05.md`; 9 graves entre ambos,
cada uno con instrumento propio que no importa el código del autor). Queda en pie:
- **la reparación por raíces**: una sola Cauchy–Schwarz en vez de dos; `(A-raíz)` verificado
  `69/69` con admisibilidad y pesos con signo; `c∘c` **no genera torre**. Corrige una pérdida
  gratuita de la formulación del 03/09.
- **el lema por filas** `X ≤ 0,771553`, **por debajo del requisito de la vara** (`0,870`). ⚠ Es
  un modelo de perfiles: **el transporte al producto real sigue ABIERTO**.
- **la refutación de la formulación vieja** (`X ≥ 0,986826`), que sobrevive 100+ chequeos en
  aritmética exacta. ⚠ Es un `liminf` con `C ≥ 15415`: **vacía hasta `m ≈ 2^{4·10⁵}`**, y en
  todo `k ≤ 22` medido el nodo está muy por debajo del tope (cruces derivados: tope `k ≈ 35`,
  vara `k ≈ 59`, umbral del Teorema C `k ≈ 232`). ★ Hay una versión más barata en la tabla del
  propio autor: `X_2 = 0,926 > 0,870`, con tres vértices.
⚠ **Todo el margen de la reparación vive en la hipótesis `max g ≤ Σg/2`**: separa `1,2071` de
`√2` por fila, y eso acumulado es exactamente la distancia entre `0,7716` y `1`.

**Actualización RAM, 05/09:** el cierre uniforme de la iteración con raíces
para todo `J0` es **falso en el producto**. La familia explícita
`J0=K_{q+2}`, `k=2q+1`, rebanada `(q,1,1)`, fuerza todos los niveles:
`|J0|/k -> 1/2` y `X_top -> 1`. Prueba y controles Julia en
`documentos/raices_J0_forzado_2026-09-05.md` (sin gate independiente).
Sobreviven el álgebra de raíces y el lema por filas; el frente es el
**telescopio absoluto con peso de celdas `nu_w`**. No hay host certificado
en clase ni refutación de RAM; T1/T2 siguen abiertos.

```
LÍNEA               ESTADO                                        QUÉ FALTA
(RAM)               REABIERTA 02/09 para CERRARLA. ⚠ "sólo la   K1/K2 CORRIDOS (ninguno mata).
                    vara" era FALSO: pelicula_completa_RAM       Ruta viva: 𝒞 := (H2) ∧ (H∞).
                    T2 es sobre la clase 𝒞 (H2)                  Abiertos: (a) paso base de la
                    Lema Agregado bajo (H∞): un nivel PROBADO;   iteración con el J₀ real,
                    masa admisible PROBADA en el ensemble        (b) asintótico del árbol
                    (κ = log₂(3/(4√pq))); iteración host→ens     (torre); P1–P8; LaTeX (0 .tex)
                    ESCRITA y gateada ×2, NO ENTREGADA
paper A (spread)    LISTO, gateado 2 veces, 11 pp                 decisión de envío de Ariel
paper B (R1/Ramsey) SUSPENDIDO por su gate (17 bloqueantes)        reescribir el marco
paper unificado     EJE RE-DECIDIDO 22/08: A + B + R1, UNA        escribir §6 y §7; rama B
                    obstruccion con parametro C. PLAN_..._08-22
R1 (marco C-Ramsey) ENTRA al paper. Cuantificador en C RESUELTO   la rama B (estabilidad j=3)
```

**La decisión de Ariel (21/08, reafirmada 22/08)**: **no publicar papers intermedios** — un
paper potente unificando A con B **y R1**, aunque lleve tiempo. El hilo:
*el problema se reduce a una contracción; la contracción exige segundo orden; el segundo
orden funciona en los extremales conocidos; y en el caso general el objeto es una
anti-concentración conjunta a nivel `j=3` que el espectro no ve — y la razón cuantitativa es
que la maquinaria matricial necesita la densidad clavada en `½` (`|1−2q| = O(m^{−1/6})`)
mientras la hipótesis Ramsey sólo la clava en una ventana constante que se ensancha con `C`
hasta desaparecer ⟹ la cadena cierra sólo en `C ↓ 2`, y #82 pide `C → ∞`*.
★ 22/08: **§6 y §7 no son dos obstrucciones paralelas, son UNA con un parámetro** — el
hallazgo que le da al paper un umbral en vez de dos negativos sueltos.
⟹ el paper A **no se envía solo**. Su §2/§3 son la parte positiva del unificado.

## 2. El frente activo: el Lema L2.2-ventana — ⚠ REEVALUADO EL 21/08 (tarde)

`documentos/L22ventana_paso1_2026-08-21.md`. Sigue siendo el único abierto del paper A,
pero **dejó de ser «el de mayor valor esperado del tablero»**: el paso 1 no es lo que la
nota de la mañana decía.

```
PASO 1  ⚠⚠ el «cuesta e^{O(L^2)}, CONSTANTE en k» es FALSO. Cuesta e^{O(k L^2)}.
        El error: k^2 w^2/8 = L^2/8 pide k*w = L; la hipótesis es w*sqrt(k) <= L,
        con la cual k^2 w^2 = k*L^2.                            (aritmética, Probado)
        MEDIDO con script versionado (codigo/l22ventana_paso1.py, exhaustivo,
        2^C(k,2) grafos, k=5,6,7): res/L^2 = 0,0171/0,0200/0,0244 a L=0,5
        => ley c*k^{0,87-1,04}, ajuste al 2,7 % = LINEAL en k, no constante.
        La tabla vieja (k=5,6, «idéntico») no reproduce y tenía la tendencia al revés.
        SOBREVIVE: la estructura (la no-aditividad está toda en f^T A f) y el
        diagnóstico de la pérdida (la cota NO usa el centrado sum f = 0; para A
        completo el costo sí es O(L^2), pero el PEOR A de la fibra cuesta Theta(k L^2)).
        LLEGA al Lema 4.6 (inferior: ya tolera e^{-C k}) — NO al 4.5 (superior:
        pide C independiente de k) => el Teorema 4.8 sigue condicional EN PLENO,
        y esto NO paga el condicional del paper type-based.
PASO 2  max_d [ e^{g(d)} Pr_q[deg=d] ] <= C k^{O(1)} p_k(q)            ABIERTO, sin cambios
        pero ya no es «la mitad que falta»: con el paso 1 en e^{O(k L^2)}, cerrarlo
        deja el producto en e^{O(k L^2)} => no cierra 4.5.
LO QUE  un argumento que explote el centrado UNIFORMEMENTE sobre la fibra, o que
FALTA   restrinja la clase de d. Es una idea nueva, no álgebra ni lectura de LW.
ALCANCE vale para kernels ADITIVOS (= AKS, Dyson-McKay = el modelo del teorema de tipos);
        para W Lipschitz general el término no aditivo no es sólo f_u f_v
```

## 3. Los abiertos que SON el problema

```
(P)  el paso uniforme: existe rho > 1/2 constante tal que todo grafo con spread > 1
     admite un (rho, 1/2)-step?                      evidencia: r* >= 0,70 certificado
(Q)  el endgame: todo grafo de spread <= 1 en m vértices tiene F = omega(log m)?
     (= #82 localizado; con gamma > 0 polinomial la reducción da f >= n^c)
(bal) el BALANCE de clases de patrón: (M4-j3) <== sum_{|W|=4} f_W^3 = O(m^2 polylog),
     de un solo lado. Es el núcleo de R1 y el objeto que ninguna herramienta espectral ve.
     ★ 22/08: la parte matricial de esa descomposicion tiene FORMA CERRADA
     (matricial/m^5 = 3 + 18mu + 6m mu^3, mu = (1-2q)^2) => es O(m^5) SI Y SOLO SI
     |1-2q| = O(m^{-1/6}), y la ventana que la clase C-Ramsey da es una CONSTANTE que
     crece con C => la cadena cierra solo en C -> 2. §6 y §7 del paper son la MISMA
     obstruccion vista dos veces. documentos/R1_matricial_cruda_2026-08-22.md
```

⚠ **`r*` está sin decidir**: a presupuesto normalizado (~1 paso/arista) la serie adversarial
es PLANA en `0,750 = ¾` (la aritmética del borrado dirigido); con `1,5–2×` más presupuesto
baja a `0,700`. La evidencia **no separa** `¾` de `2^{−1/2}`. Lo decide presupuesto `≥ 2`
pasos/arista a `m ≥ 32` (VM).

## 4. Correcciones del 21/08 — leer antes de usar el corpus R1

1. **`B_spec` global NO está refutada en clase**: el contraejemplo `2com` tenía bug de
   construcción y, bien construido, está fuera de clase con certificado (clique 26 vs cap
   25). La cadena de casi-gemelos vuelve a UNA hipótesis. `GATE_paperB_2026-08-21.md` §1a.
2. **`(ND-w)` de tamaño resuelto por richness de KSSS**; el Lema 2 (Turán) dominado. «El
   hueco `w≥3` es EL frente» RETIRADO: el frente es el balance.
   `KSSS_s41_richness_2026-08-21.md`.
3. ✅ **El WLOG C-Ramsey: el cap en `C` está RESUELTO (21/08), y es un resultado.**
   No hay que extrapolar la tabla `κ_max = 0/0,074/0,130`: hay **forma cerrada**
   `κ_max(C) ≥ 2^{−2/C} − ½` (rincón anti-comunidad + grid exhaustivo a error 0,00 %) ⟹
   el mecanismo de deslocalización se **vacía en `C₀ = −2ln2/ln(κ*+½) = 4,546`**, y #82
   pide `C → ∞`. ⚠ Toca **una** rama de las ocho de R1 (la D), re-encuadra dos (E, F) y
   **no toca las otras cinco** — la recomendada por `R1_RAMAS` (B, estabilidad a `j=3`) es
   libre del cap. `documentos/R1_cap_en_C_2026-08-21.md`.
   ⚠ Y corrige código: `R1_deloc.py` usa el cap **débil** `2^{−1/C}` (que su propia nota
   declara equivocado) y el umbral `0,1768` (`η̃=0,5`) donde la nota usa `0,2372`.
   ⚠⚠ **Corrección de DIRECCIÓN, 22/08** (`R1_cap_worstcase_2026-08-22.md`): el enunciado es de
   **achievability** («existe un `C`-Ramsey que llega al borde»), no de **restricción** («todo
   `C`-Ramsey está dentro»); la brecha entre las dos crece como `log C` (razón `2,13 → 8,15`).
   §7 usa sólo la achievability ⟹ **intacta**, y el worst-case (Erdős–Szemerédi) **sale del
   camino crítico**. ★ Y el rincón quedó **certificado a `m` finito**: CP-SAT **UNSAT en las
   dos direcciones** a `m = 128, 256`, con `κ₁` medido `> κ*` — 6/6 filas; los testigos con
   margen real son `C = 6` y `8` (23 % y 44 %). ⟹ abierto nuevo: **tierra de nadie
   `2 < C < 4,55`**, donde el mecanismo no está ni probado muerto ni probado vivo.

## 5. Enterrado con certificado — NO REABRIR

```
del proyecto viejo   cruce modular (techo rho ~ 1) · N_{>=7} >= 31 · Fourier L1 sobre Z4 ·
                     lift de Gallai · (H)/floor(m/2) · dicotomía métrica de T1 ·
                     ruta algorítmica · 13+2 herramientas clásicas
de (RAM)             DRC e incremento de densidad · cancelación de signos ·
                     pivotes+increment como palanca de techo · bancos para subir delta* ·
                     quitar gemelos de T1 vía bancos · matar a Schur · Chuffed ·
                     subir l/y (no alcanzable) · re-derivación barata de (TD) (tres rutas
                     -> m^{c-1/2}: delta y la cancelación son la misma moneda)
de R1                (P-2) por Fourier (4 rutas, pérdida exponencial en y) · familia
                     SECUENCIAL (pinch de bits + holgura y^{3/2} => pide f >= N^{2/3}) ·
                     no-hay-local (gadgets 2^{-ky}) · método polinomial (Chevalley-Warning:
                     falla por conteo de variables) · K(q)-al-revés (vacía para C >= 0,76) ·
                     Prömel-Rödl como caja negra (c2 <= c1)
del paper A/B        el paso suave no-graphon (Esquema: dos términos Theta(sigma sqrt m)) ·
                     B3 por anidación (falso: es el preorden vicinal clásico) ·
                     A1 como reemplazo de (A) (confunde conteo con existencia)
```

## 5bis. ★★ (RAM) / la vara — 01–02/09: TEST ADVERSARIAL de la dicotomía (`documentos/vara_adversario_dicotomia_2026-09-01.md`)

```
FRENTE REAL          el lema «alineación ⟹ sesgo (H_w)» sobre host FIJO (TD_cierre §4, desde 09/08)
                     = término (3). La torre de switching del ensemble queda CONGELADA.
TEST                 recocido sobre hosts (Julia, validado 16/16) maximizando (1r') con eta real,
                     bajo en-clase + sesgos XOR gnp-nivel + densidad en rango + cores gnp-like.
RESULTADO            grados libres: infla a m=28 (+0,09..+0,19) y m=32 (+0,03..+0,08), decreciente;
                     palancas = DENSIDAD y HETEROGENEIDAD DE GRADOS, ambas fuera del host
                     preprocesado (P1/P2). Con la ventana de grados: NADA (6 corridas, |gain| <= 0,02),
                     y gemelos exactos solo +0,10. Sin contraejemplo chico; (P2) casi-regular pasa a
                     HIPOTESIS ACTIVA del lema faltante. Alineación, cuando hay, es GLOBAL y viene con
                     concentración de cores.
ALCANCE              m <= 32, k = 6. A m >= 36 la SA de flips pierde poder: hace falta buscador de
                     2-swaps (= el objeto del lema).
PROXIMO (una decisión) escribir el lema host con la hipótesis casi-regular explícita; antes, v7 a
                     m = 32, 36 con movimientos de 2-swap.
★ 02/09 LEMA HOST     documentos/lema_host_casi_regular_2026-09-02.md. par = Π b_i + corr.
                     MEDIDO 10 hosts: alineacion de grados/densidad es MARGINAL (60-100 %),
                     correlacion en piso salvo twin. (L-marg) con formula cerrada verificada
                     10/10: b_i = cociente hipergeometrico de dos puntos en el valor clavado;
                     casi-regular => |b_i| <= 1/2 => Π|b_i| <= 2^{-w} << vara. FALTA: el
                     tilt-producto host (= (3a), genero n1/MW). (L-corr) = (H1)/(H_2).
★ 02-03/09 COLA-e    documentos/COLAe_sintesis_2026-09-02.md. (COLA-e) FALSO en la clase (host
                     codigo-ventana, A1) pero la vara NO lo necesita (A3): basta (4a-nu), L1 con
                     peso den^2, holgura m^{0,207}, medido ~1 en 7 familias incl. la de cola pesada;
                     la clase atipica (sesgo 1/2) no mueve la ventana (r_J ~ 1, RZ 6/6). Forma sup
                     de (4a) FALSA (A2). ABIERTO = (4a-nu); rutas: razon por clase atipica (ii) o
                     kappa_j = O(1) = rama B (iii); switching agregado cierra solo si c < 0,533.
★ 03/09 PRUEBA 4a-nu documentos/prueba_4a_nu_2026-09-03.md. NO cierra. Queda: (4a-nu) = (IND-D)
                     sobre conjuntos de acuerdo de pares; switching cierra sii c < (2/3)(1-b0);
                     ★ b0 = 0,20 NO cierra T1: banda comun b0 in (0,1424, 0,1966) => FIJAR b0 = 0,17;
                     residuo (HEAVY): k-conjuntos con deficiencia de rango F2 (e >= m^{0,44}),
                     uniforme <= m^{-0,72}, falta no-seleccion m^{0,69} o exclusion por la clase.
```

## 5ter. ★★ 03–04/09: el Lema Agregado bajo (H∞) y su ITERACIÓN — dónde está parada la vara del lado host

Ruta elegida el 03/09 (`pelicula_completa_RAM` §7): **redefinir `𝒞 := {(H2) ∧ (H∞)}`**, porque
es lo único que cierra T2. Estado tras dos jornadas y **cuatro gates** (G1/G2/G3 del lema, A y B
de la iteración):

```
 Lema Agregado, UN NIVEL          PROBADO modulo la cota de masa   documentos/lema_agregado_Hinf_2026-09-03.md §8
 cota de masa (Paso 4)            PROBADA EN EL ENSEMBLE           documentos/lema_masa_admisible_2026-09-03.md
                                  kappa(p) = log2(3/(4 sqrt(pq))), kappa(1/2) = 0,58496
 Lema A (paso con peso)           PROBADO                          documentos/iteracion_MW_2026-09-03.md §2
 Teorema B (identidad paridad)    PROBADO (constante 4)            §3
 Teorema C (induccion arbol)      PROBADO modulo el asintotico     §4
 x_top/k -> (1+kappa)/2 = 0,7925  CONFIRMADO (ajuste, gate B)      §5.1, §9.1
 instrumento (DP)                 VERIFICADO por fuerza bruta      gate B §1 (2^27 config, 0 fallas)
 par_host = par_ens               NO ENTREGADO                     §10
 vara del lado host               SIN CAMBIO DE ETIQUETA
```

**Los DOS abiertos, aislados y medidos** (esto es lo que hay que atacar):

1. **El paso base con el `J₀` real** (BLOQUEANTE del gate A). Los teoremas arrancan en la celda
   con su `J₀`, un solo `T`, y ahí `R_{w₀}` es un cociente **puntual**. El peor `J₀` da
   `x/k = 1,000` a `k = 13`, `w₀ = 11` — **dentro** de la franja media — contra el requisito
   `0,944`. ⟹ **«el tope domina el árbol» está REFUTADO: gana la base.**
   ⛔⛔ **05/09 — es PEOR de lo que decía esta entrada, y mi «resuelto en su forma» está
   RETRACTADO** (`GATE_iteracion_raices_2026-09-05` GRAVE 3): (a) el `§11` de `iteracion_MW`
   medía el **objeto equivocado** (máximo sobre estados del nivel, sin condicionar, en vez de
   máximo sobre `J₀` de la cadena condicionada), así que el umbral `w₀/k > 0,9529 − 2,19/k` es
   **falso**; (b) con el objeto correcto la falla es **genérica y central**, no una familia a
   medida: en la rebanada **central** `(8,3,0,1)`, **58 de 9699 `J₀` gráficos con `|J₀| = k/2`**
   (`w₀/k = 0,50`) saturan `x/k = (k+1)/k = 1,125`, contra `0,957` (T2) y `0,870` (vara);
   (c) lo que colapsa es **completación forzada en el tope** (`μ(Π*) = 2^{−(ℓ+2)}`, patrón
   único), condición **más débil** que «cadena degenerada» y por eso más frecuente; y el `J₀`
   central puede forzar **todos** los niveles (`raices_J0_forzado_2026-09-05.md`, `X_top → 1`).
   *Ruta*: `μ(Π*)` mínimo ⟺ completación forzada; hay que acoplar el término base al peso
   `den_c` de la celda (contabilidad `ν_w` de `COLAe_A3_markov_layercake`, holgura `0,207`) en
   vez de exigir que cada celda cierre sola. ⚠ El gate cuantificó qué hace falta: esas celdas
   deben llevar masa `ν_w ≤ m^{−0,068}` (vara) o `m^{−0,0224}` (T2 desnudo). ⚠⚠ Y advierte que
   **patrón de completación único NO implica `den_c = 1` en el host**: el puente de la ruta
   todavía no está escrito.
2. **El asintótico del árbol** (BLOQUEANTE del gate B). La torre `d = 2..4` sube sin plateau
   (`d=2`: `0,753 → 0,820` en `k = 10..16`) y **a `k = 22` cruza al tope**. Si el límite supera
   `0,87`, el Teorema C no sirve como está.
   *Ruta*: por §5.7 es **decorrelación de dos réplicas con solapamiento `k−O(1)`** — el `P_t/P²`
   de (n3), en el régimen que (n3) dejó con la cota cruda. El repo tiene switching agregado MW y
   el lema de fibras para `t` chico; falta el régimen `t = k−1`.

**04/09, después de esos gates:** la identidad del Teorema B permanece válida;
la dominancia por el tope de su cadena era **medición finita**. La prueba candidata de
`torre_filas_2026-09-04.md` da, con `J0` vacío, `X_3>=1,048112` para la torre y
`X_7>=0,986826` para la propia cadena M, en subsucesiones explícitas. **Sin gate**,
sin transporte de ese negativo a `J0` grande. Los presupuestos anteriores de `eta`
eran cuentas condicionadas al control asintótico; no constituyen un cierre.

**Ruta actual:** conservar `sum_T sqrt(e_T b_w(T))` y transportar los pesos bajo
`a(w)=Kw`, `c(w)=sqrt(Kw^2)`. La identidad y la inducción están escritas; las raíces
evitan los cuadrados iterados. En el modelo por filas, el lema unimodal da
`sum C_p g/sum A_p g <= (1+sqrt(2))/2`, **uniforme a toda profundidad** (`X<=0,771553`).
Julia: 24.564 perfiles y 622 nodos DP; verificación independiente del paso en
48 casos de hosts, cero fallas. **Abierto concreto:** transportar esta cota a los
pesos reales, con grados, bajos, anclas y el `J0` de la celda. Nota:
`documentos/iteracion_raices_2026-09-04.md`. Sin subagentes por directiva de Ariel;
revisión independiente pendiente. La vara no cambia de etiqueta.

**Atajo descartado con certificado:** reducir puntualmente todos los caminos mixtos
a la cadena pura falla con un `J0` gráfico de cinco vértices, `k=8`: camino `ca`,
`Q=2,785518 > 2,769216`. Enumeración independiente del DP, separación por intervalos
racionales y comparación entera. No refuta una comparación con factor controlado.
Testigo y alcance: `iteracion_raices_2026-09-04.md` §8.

⛔ **Entierros del 04/09** (`iteracion_MW` §5.5, van a `PARA_EL_QUE_SIGA`): colapsar el árbol por
`L^∞` (cierre `c < 0,516`, no cierra) y el Lema D por masa de conjunto de nivel (`c < 0,42`).
**El margen no tolera desigualdades groseras entre `L¹`, `L²` y `L^∞`.**

## 6. Otras líneas vivas (sin trabajo asignado)

- ⚠ **(RAM) / la vara, 23/08: REDERIVACION, no hallazgo.** Leí
  `documentos/vara_krawtchouk_2026-08-23.md` — y su cabecera lleva **dos correcciones
  mayores**. Lo que anuncié como hallazgo («la vara es un Krawtchouk», «la asintótica
  `ρ^t` falla») **ya estaba probado en el repo**:
  • `TD_reparacion_2026-08-09.md` §3 — **Lema TD-F**, la factorización del signo, *0 fallas
    sobre 4348 tests*; y el contraste de control con `T = e_{k−w}(χ) = K_{k−w}(N;|Ω|)`
    **incluyendo** la forma `ρ^{k−w}` **con su término de error**.
  • `R1_teorema_estabilidad_2026-08-17.md` §3 y §5 — «es el **mismo** Krawtchouk del lado de
    `Σ^{1/k}`» y la refutación de `|K̂_t| ≤ |ρ|^t` punto a punto.
  • `sigma_core.jl` ya tenía `kraw()` como **control G2, tolerancia cero**.
  ⚠ **Causa raíz: no grepeé `Krawtchouk` antes de anunciarlo.** La regla del repo aplicada
  cinco veces bien ese mismo día, salteada en lo más grande.
  ✓ **Lo que SÍ aporta la jornada**, y es poco pero real:
    • **(8b)** `N_max/N_min = O(1)` en la rebanada, vía McKay–Wormald más la observación
      `Σ(d−d̄)² ≤ 16k` — la cota predice el medido dentro del 10 %.
    • un **lema elemental** para el Krawtchouk binario (`|K_n^{(M)}(m)| ≤ (2^M/π)B(·,·)`,
      uniforme en `n`, tres líneas) — correcto y autónomo, **pero ajustado sólo en
      `t ≈ m/2`**, e **inútil para el `M_t` del teorema de estabilidad**, donde
      `t ≈ log m`. ⛔ Eso vale como **entierro**: ahorra intentar por ahí.
    • verificaciones exhaustivas independientes (0 fallas contra las del repo).
  ⇒ **el estado real de la vara NO cambió hoy**: sigue donde lo dejó
  `R1_teorema_estabilidad` el 17/08, con `M_t` **medido** y no probado.
- ★★ **P16 (Lasserre/SOS) EJECUTADO (22/08)** — `documentos/P16_lasserre_2026-08-22.md`.
  Era un **activo dormido** con condición de activación («único mecanismo independiente del
  conteo; se activa si el frente central se atasca») y la condición se cumplió.
  El objeto: `Var(deg_S)` es un **cuártico no negativo**, cero exactamente en los regulares
  ⇒ #82 es minimizar un cuártico no negativo sobre el cubo, y el certificado de que el
  mínimo es `> 0` **es un certificado SOS**.
  **Resultado a `m = 22` (`F = 10`), cuatro celdas no vacuas:** el SDP **no certifica** en
  `s = 11, 12` (da `−0,146` y `−0,007`) y **sí** en `s = 13, 14`, siendo **exacto** en 14.
  ⇒ **brecha de ceguera = 2**: certifica desde `F+3`, la verdad empieza en `F+1`.
  ★ La lectura no es «funciona» ni «es ciega»: **el nivel 2 certifica lo fácil y falla lo
  difícil**, y falla exactamente en la franja que decide. ⚠ A `m = 18` la brecha era `0`,
  pero esa corrida tenía **una sola celda no vacua** — dos puntos no son tendencia; medir a
  `m = 26, 30`.
  ⚠ Nivel 3 es `~m⁶` variables: inviable en local ya a `m = 14`. La vía realista es
  **explotar la simetría** para reducir el SDP.
  ⚠ Tres trampas de instrumento registradas: **(L-6) no-vacuidad** (a `m=10` el SDP daba el
  óptimo exacto y era vacuo: más variables que puntos) · **CLARABEL fue 36× más lento que SCS
  y peor** (mi plan de «más precisión» estaba al revés) · el indexado *fancy* de cvxpy
  **densificaba** la matriz de momentos y pedía 10 GB (arreglado con `scipy.sparse`).

- ★★★ **LA BARRERA DEL CRECIMIENTO INCREMENTAL (22/08)** —
  `documentos/barrera_crecimiento_2026-08-22.md`. **Lema del Paso Unitario, PROBADO en dos
  líneas**: si `U` es inducido `d`-regular y `U ∪ {v}` también es regular, entonces
  `U ∪ {v}` es **homogéneo** (independiente o clique) — porque `A_uv` tiene que ser
  constante sobre `U`, y las dos ramas dan `d = 0` o `d = k−1`. Verificado
  **exhaustivamente** sobre todos los grafos etiquetados `n ≤ 6`: **563.428 casos, 0
  contraejemplos, y 0 casos de grado medio**.
  ★★ **Cierra el diagnóstico del perfil por grado**: todo método incremental construye
  agregando de a un vértice ⇒ lo que construye es homogéneo ⇒ capeado por
  `hom ≤ 2log₂n` ⇒ **no puede tocar el grado medio, que es donde vive toda la ganancia**.
  ⇒ Ramsey no es una coincidencia del método: es el **techo exacto de toda una familia**,
  identificada por una propiedad sintáctica. Es una barrera del §9, del tipo fuerte: se
  aplica a métodos que ni se inventaron.
  ★ **Y deja el filtro barato para juzgar ideas nuevas sin implementarlas**: *si el método
  construye agregando de a un vértice, está capeado en `2log₂n` antes de empezar.*
  ⛔ **Y mata la idea 3 de `ideas_ataque`** (el gadget de crecimiento): el cap por bloques de
  tamaño `w` es `k ≤ 2w log n / log(πw/2)`, que crece **linealmente** en `w`, así que llegar a
  `n^{2/3}` pide `w = Θ(k)` — no es crecimiento, es construir todo de una. Es el MISMO
  primer momento que `R1_no_hay_local` ya tenía enterrado.
  ⚠ El chequeo numérico de (C-2) es sólo de orden de magnitud (razón 0,61–3,79, conteos < 1);
  lo que sostiene el argumento es el escalado, no esos números.
  ⇒ de las tres ideas de `ideas_ataque_2026-08-22` sobreviven **§1 (dualidad tipo Tutte)** y
  **§2 (el palíndromo `N_{k,d}(G) = N_{k,k−1−d}(Ḡ)`)**, y la §1 sale **reforzada**: si ningún
  método incremental sirve, hay que ir a uno GLOBAL, y la dualidad es la única familia global
  que el repo nunca tocó.

- ★★ **EL PERFIL POR GRADO (22/08), y la reformulación que sale de él.**
  `documentos/perfil_por_grado_2026-08-22.md`. Descomponer `F = max_d F_d` grado por grado
  —que el repo nunca hizo— separa las dos familias con el discriminante prefijado:
  en `G(m,½)` el medio aporta `R = 1,67..2,12` (6/6) y **en los minimizadores no aporta
  nada** (`R = 1,25 / 1,11 / 1,20 / 1,20`, PLANO en cuatro órdenes; a `m=32`, `α = 9` y
  `F = 10`). ⭐ Lectura: **toda herramienta capeada del repo es de grado EXTREMO**
  (homogeneidad, Ramsey, gemelos, palomar, escalera modular, Prömel–Rödl) y el único
  resultado polinomial (KSW, `n^{2/3}`) vive en el MEDIO, que el 2º momento no ve (§6/§7).
  ⇒ **#82 reformulado: ¿puede un `C`-Ramsey ser POBRE EN EL MEDIO**, o sea tener
  `max_d F_d = O(log m)`? Enunciado falsable y nuevo; su negación es la conjetura.
  ★ Y de ahí una relectura de un entierro propio: `R1_no_hay_local` enterró absorción/RRS
  porque **no hay gadgets aditivos unitarios** en la banda, y anotó que los de
  **desplazamiento uniforme** (que SÍ abundan) «no arreglan nada». Eso vale para REPARAR y
  **es falso para CRECER**: un desplazamiento uniforme es justo lo que agranda un regular.
  ⇒ absorción como reparación sigue enterrada; **como crecimiento la pregunta nunca se
  hizo**, y es de grado medio (`C_s` tiene tamaño `~ m/√k` por TLC local).
  ⚠ Obstrucción dicha de entrada: pide `W` internamente regular **y** uniformemente adjunto
  —la primera sola es #82 sobre `G[C_s]`, o sea **puede ser circular como R2**.
  ⚠ Alcance: `m ≤ 40`, minimizadores DE LA GRILLA, no globales.
  ⛔ Descartados en el camino, con razón: **blow-ups/sustituciones** (multiplican `hom`, salen
  de clase por un `log`) y **matchings inducidos** (`G(n,½)` los tiene `Θ(log n)`: mismo cap
  de Erdős; medido `F_1 ≈ F_0` en 10/10).

- **La vara de (RAM)** (`(H_w-cond)`): lo único que reabriría T2 a incondicional. Cómputo:
  la DFT de la transferencia a `w ≥ 2`. VM.
- **La arquitectura de bloques P–R**: primitiva validada 100/100 (sumas vs bits), steering
  `Θ(√ω)` medido, pipeline hasta spread 2. Su abierto es (B), el mismo de siempre.
  ⚠ El gate B mostró que no reemplaza (A) (conteo vs existencia). `R1_PR_*`.
- **`k`-swaps / C4**: el descenso local sobrevive a la banda (`k=3` da 100 % a `m=256,
  y=17`); la enumeración completa topa en `k=4`.
- **(BOOT′ v2) / T1-RLCD**: retomables. Archivo del MAPA §4octies/§5.
- ★★★ **RAMA B, 22/08 (tarde): el CRUCE, y por que los datos de j=3 del repo son ILEGIBLES.**
  El extremal de rango F2 minimo es explicito (el grafo SIMPLECTICO, `A_uv = B(u,v)` con `B`
  simplectica sobre `F2^n`): rango `= n = log2 m` exacto, twin-free, y `hom` certificado
  OPTIMO `8` a `m=64` y `16` a `m=256`, o sea **EN CLASE**. ⚠ Pero su `alpha = 2^{n/2} = √m`
  es TEOREMA, y `√m > 2,5log₂m` desde `m = 1024` ⟹ **la familia sale de la clase en 1024**.
  ⟹ **el cruce cae en `m ~ 512`, y TODOS los datos de `j=3` del repo estan a `m <= 256`**, o
  sea en el regimen donde rango-minimo y C-Ramsey son compatibles y los dos modelos
  (`r = log₂m + O(1)`, que REFUTA (LOW-W) a `j=3`, contra `r = 2log₂m − O(1)`, que la
  sostiene) son ambos realizables ⟹ **ninguno de esos datos puede distinguirlos.**
  ★ Predicción falsable para la VM: a `m = 1024` un grafo EN CLASE no deberia poder llegar a
  `rank_F2 = 10`. Si el recocido lo consigue, (LOW-W) a `j=3` esta refutada; si se estanca en
  `~20`, (RANK-R) gana evidencia por primera vez.
  `documentos/R1_simplectico_2026-08-22.md`
- ⚠ **Y el posicionamiento en literatura, hecho** (`R1_ramaB_rango_LITERATURA_2026-08-22.md`):
  el «rank-Ramsey» publicado (Beniamini-Linial-Shraibman, arXiv:2405.07337) es rango **REAL**
  del **COMPLEMENTO** con solo `omega` chico ⟹ **no es nuestro objeto**. Y el puente que yo
  esperaba (`rank -> #filas distintas -> hom`, analogo de Kotlov-Lovasz) esta **MUERTO**: sobre
  `F2` no vale (teorema, arXiv:2206.11625: el minimo twin-free a `m=2^n` es `n` si `n` par y
  `n+1` tight si impar) y lo refuta el propio `j3_m128_d9` (rango 8, 128 filas distintas).
  ⟹ el palomar de gemelos da `alpha >= 1`: vacio, como `R1_familia_unica` §5 ya decia.
- ★★★ **RAMA B, 22/08: el «hueco j >= 3» es el RANGO F2.** El conteo de (LOW-W) a nivel
  j es C(m,j)/2^r con r = rank_F2(A), y el adversario en clase lo maximiza colapsando el rango
  a r ~ 2log2(m) - 6 (medido 8 a m=128 y 10 a m=256, exacto). Con ese único parámetro se
  derivan SEIS mediciones que el repo tenía separadas: el extremal a j=3, el conteo a j=4 que
  refutó (LOW-W), su exponente 2,03, la ley 64m^{j-2}/j!, el «factor m por nivel» y la
  saturación Sum f^3 ~ 2,6m^2 — todo a 0,6-3,5 %.
  => **la rama B cambia de pregunta y la nueva es UN ESCALAR**: (RANK-R) ¿cuán bajo puede ser
  rank_F2(A) en un C-Ramsey? ⚠ Primer movimiento: **LEER** — la línea *rank-Ramsey*
  (Beniamini-Nisan y otros) parece tener el objeto. documentos/R1_ramaB_rango_2026-08-22.md
  ⚠⚠ Y dos correcciones al estado: advb_j3_m256 está **FUERA de clase** (alpha>=24 vs cap 20,
  testigo verificado) y es el host estrella de §6; y CLAUDE.md afirmaba que j3/advb estaban
  certificados y no lo estaban (ahora j3_m128_* sí, y están DENTRO).
- ★★ **Las ocho ramas de R1 (A–H) se CONSERVAN** — decisión de Ariel (22/08): no descartar
  las alternativas. Clasificadas por el cap en `C` en `R1_cap_en_C_2026-08-21.md` §6, y con
  su perfil de riesgo en `R1_RAMAS_2026-08-17.md`. **La ruta viva es la B** (estabilidad /
  containers a `j=3`): sin certificado de entierro, con precedente de éxito acá (Lemas 9/10),
  libre del cap, y produce teorema aunque #82 no cierre.
- ⚠⚠ **Y el barrido de las rutas R2–R6 del brainstorm dejó TRES huecos** (22/08,
  `PLAN_unificado_2026-08-22.md` §3bis) — se repite el patrón del 20/08:
  ✅ **R5 LEÍDA (22/08)** — `documentos/R5_frontera_2026-08-22.md`. Tres resultados: la
  pregunta original (`h*(m)`) es **ILEGIBLE** a `m ≤ 48` (las tres escalas dentro de `1,3×`)
  y pide `m ≳ 100` certificado = VM; la ley que el paper necesita **SÍ está y ahora tiene
  número** (`rho(F,spread) < 0` en 6/6 órdenes, media `−0,625`, `p = 0,016`, pendiente
  `−0,241` vértices de `F` por unidad de spread) y **entró al manuscrito** (§5.2 nuevo);
  y ⚠ el spread **empata con `h`** (3/6, `|rho|` 0,625 vs 0,606) ⟹ la coordenada la sostiene
  el argumento estructural, no esta grilla ·
  ✅ **R2 CERRADA (22/08)** — `documentos/R2_minimizadores_2026-08-22.md`, y el resultado
  **no es el que el plan esperaba**. (a) La ventana es `1 < α ≤ √2` (el borde derecho lo
  fuerza `f = O(√n)`), y **no se colapsa**: crucé el control de parada temprana que mató a
  la escalera modular y el exponente no mejora. (b) ★ Pero la ruta es **CIRCULAR**: si el
  esquema vale con `α`, entonces `α ≤ f(n)/f(n/2)` (dos líneas, usando que `f` es no
  decreciente) ⟹ su conclusión nunca supera lo que `f` ya es. **R2 es una reformulación
  EQUIVALENTE de #82, no una reducción**, y `α > 1` no es falso: es *equivalente* a la
  conjetura. (c) Medido en 18 minimizadores certificados con `F` exacto: `α = 1,82` medio,
  **`> √2` en 18/18** ⟹ si valiera uniformemente daría `f ≥ n^{0,86}`, imposible ⟹ **la
  ganancia de un paso NO ES ITERABLE**, y el déficit es `1,82` contra `1,41`. Control
  independiente: la pendiente log-log global de `F` da `2^{0,614} = 1,53`, el mismo exceso
  del ~19 %. ⟹ va al **mapa negativo del §9**, no se reabre. ★ Y deja el objetivo
  computacional **más cercano** del mapa: `α_min` cruza `√2` en `m ≈ 268` (contra `m ≈ 570`
  del simpléctico y `m ≥ 1024` de (RANK-R)) ·
  **R3** (Motzkin–Straus regularizado) queda abandonada por **falla de instrumento**, no por
  matemática, y es ahora **la única de las tres que sigue abierta**.

## 7. Reglas de este archivo

- Sólo lo vigente; se reescribe al cambiar el estado.
- Cada afirmación apunta a la nota donde vive su prueba o medición.
- Las jornadas van a `historia/`; el plan de paper manda en `paper/PLAN_unificado_*`.
