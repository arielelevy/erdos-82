# MAPA — Erdős #82 (mapa de decisión, SÓLO VIGENTE)

**Interno: orienta el trabajo.** Acá vive únicamente el estado vigente y las decisiones
abiertas. El README es el estado vigente completo (sin narrativa); el registro histórico
está en las notas fechadas de `documentos/` y en `historia/` — en particular
`historia/mapa_archivo_2026-08-15.md` (el MAPA completo previo a esta compactación,
verbatim) y `historia/mapa_secciones_4bis_4septies.md`. **Este archivo se REESCRIBE
cuando cambia el estado; no se apila.** Ninguna afirmación nueva nace acá: todo apunta
a su nota, y el estado global manda en `documentos/estado_2026-08-09.md`.

**Orden de lectura**: `documentos/estado_2026-08-09.md` (manda) → esto →
`documentos/RAM_cierre_2026-08-15.md` (checklist maestro) →
`documentos/RAM_simplificacion_2026-08-15.md` (plano del manuscrito).

---

## 0. ►►► LÍNEA CERRADA (decisión del 2026-08-16)

**El manuscrito se cierra y la línea (RAM) no se persigue más.** Queda como base para otro
camino a #82. **Entrada obligatoria: `PARA_EL_QUE_SIGA.md`.**

Lo que sigue en este MAPA es **el registro del estado al cierre**, no una lista de tareas.
La única cosa marcada como puerta abierta es **`k`-swaps** (§3), y está ahí porque **no
está capeada** — no porque sea la continuación de esto.

## 1. Dónde está el proyecto (2026-08-16)

**(RAM): la línea está cerrada en mecanismo. Al cierre del 16/08 queda UNA hipótesis de
host —(H1), y sólo para T1— más el Medido de la vara.**
*(2026-08-16: dos gates adversariales rompieron y repararon cinco piezas; la cadena se
simplificó a 4 lemas maestros y 1 prueba larga, y tres enunciados cambiaron. Ver §2.)*
Los dos teoremas, como quedan:

**Estatus al cierre del 16/08** — tabla canónica en
`documentos/ESTATUS_teoremas_2026-08-16.md`:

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

- **T1**: `F(G) ≥ (½+δ)·log₂n` para todo `δ < δ* = 0,0356`. ⚠ **Nunca fue incondicional, y
  no puede serlo**: §4(d) prueba que quitar (H1) cuesta `δ` — *"T1 sin (H1)" es T2*. Su
  mejor forma posible es un condicional limpio a (H1), y eso se alcanza **probando la
  vara**. ⚠ Y es el **más expuesto**: su vara es `1,90995` (margen `0,79 %`) contra la
  `1,94143` de T2 (`2,45 %`).
- **T2**: `f_𝒞(n) ≥ 0,5224·log₂n`. Al cierre del 16/08 depende **sólo de la vara**. Es el
  que **puede** llegar a incondicional. Excedente `+0,0031` sobre el piso GNNW `0,5193`.
- La cadena (16/08): **4 lemas maestros + 1 prueba larga (S1.1) + 2 hipótesis de host +
  1 Medido**. Bajó de 6 y de 3 respectivamente; ver `RAM_simplificacion_v2_2026-08-16.md`
  y `ensamble_colapsa_2026-08-16.md`. `ε₂(F) ≡ Q(F)` sacó del camino crítico H-cola, el
  colapso-instancia y la hebra (H̄)/B.2 (van a apéndice).
- **(F-recentrado) COMPLETO** ⟹ `B_spec` lo entrega el corte (F.4) por construcción.
- El techo `δ*` es **EXTERNO** (envolvente `h(λ)` en `λ ∈ [2,3]`; pedido
  `R(k, 2,56k) ≤ 7,106^k`; confirmado por cinco vías). Los bancos suben el piso
  incondicional hacia `δ*`, nunca el techo (min-max, `ramaD_gate` §3).
- Piso heredado: **`g = 0,51929`** (GNNW 2024; ⚠ su abstract dice `3,8^{k+o(k)}` — el
  `3,7992` es lectura propia de su Lema 11). Vida útil: ventana `8,2 %` para **T1**;
  ⚠ para **T2** es `0,79 %`, contra un salto histórico CGNW→GNNW de `4,8 %`.

## 2. En curso AHORA (en orden)

> **CIERRE DE JORNADA 2026-08-16.** Dos gates adversariales (uno sobre la cadena, uno
> sobre el manuscrito), la reparación de sus hallazgos, y el esqueleto del manuscrito
> completo. **El estado bajó de "cerrada como línea" a algo más chico y más firme.**
>
> **Lo que se rompió y se reparó**: el Lema MX (refutado con enumeración exacta, y
> después **eliminado** por quedarse sin consumidores) · el apretón de L2.2 (piso
> diagonal) · la cota de E.2 (crecía con `k`; reparada al dejar de expandir) · el peel de
> DIC-B5 · la exención del piso para (SMOOTH).
> **Lo que se simplificó**: la cadena pasó de 6 lemas maestros a **4**, y de 3 pruebas
> largas a **1** (S1.1). Tres objetos —`E_den`, MX, el ensamble— se cerraron **por
> desaparición**: sólo existían dentro de una expansión que no había que hacer.
> **Lo que se corrigió en los enunciados** *(⚠ estado del mediodía; (H2) se cerró esa
> misma noche — ver `ESTATUS_teoremas_2026-08-16.md`)*: T1 tiene **DOS** hipótesis de host, no una
> (hay hosts con gap holgado que violan la clase) · `n₀` no es `2^45` sino
> `log₂n₀ ~ 10⁴–10⁶`, dominado por el layer-cake · T2 se enuncia como `liminf` y en
> términos de `g + Δ` · el umbral `0,0273` no tenía derivación (el real es `g − ½`).
> **Lo medido**: la vara en las tres familias, `k = 3..7` — 5/5 en los hosts sanos, el
> control supera la vara, y el margen **certificado** es **2,8 %** (criterio S2; el puntual
> S1 da 3,6 % pero a `k=7` se apoya en dos clases de peso sin resolver). No el "3×".

> **GATE 3 (2026-08-16, tarde) — 32 hallazgos sobre las secciones que nadie había
> revisado** (§2 reescrita, §3 en prosa, §5, §4(b)): cuatro referees + un verificador que
> reprodujo diez con código propio y **le bajó el precio a tres**.
> **Lo peor**: (H2) estaba enunciada sobre la matriz de **signos**, donde es falsa en casi
> toda la clase —spike de rango uno `Θ((2q̄−1)²m)`, medido `41,98` a `q̄ = 0,570` contra
> `3,97` a `q̄ = ½`—; va sobre la **re-centrada**, y el sustraendo de la identidad es
> `Σ_u‖x_u‖⁴`, **no `m³`**. Además: T2 condicionaba sobre un antecedente que el propio
> texto declara falso (**enunciado vacío** — ahora va sobre la clase `𝒞`); §4(b) tenía
> **diez slots vacíos** (bash se comió los backticks) y afirmaba una cuantificación que no
> existe en ninguna nota; y **cuatro errores sobre trabajo ajeno** (`3,7992` no está en
> GNNW, prioridad de Bollobás, AKS **sí** es heterogénea en grados, y falta citar
> arXiv:2604.23882, que ataca el mismo problema con clases de traza). Todo arreglado;
> disposición de los 32 en `paper/GATE3_2026-08-16.md`.
>
> **Los dos bloqueantes del LaTeX, CERRADOS el mismo día** (`b0_y_H2_escala_2026-08-16.md`):
> **(a)** `ε₀` nombraba **dos** objetos —el gap de gemelos **y** el exponente del corte
> espectral—, y confundirlos da `κ = 0,068/4 = 0,0170`, por debajo de `δ*` **y** de
> `g − ½`: **mata los dos teoremas por una colisión de nombres**. Bautizado **`b₀`**, con
> banda `(0,1424, 0,45)` **no vacía**, fijado en **`0,20`** (`κ = 0,05`, margen `1,40×`).
> **(b)** (H2) **no es hereditaria por escala** (verificado: `λ_max` casi invariante
> mientras `m` encoge) pero **no necesita serlo**: el corte la **re-establece** en cada
> escala a costo cero bits. `(H2_i)` queda como **Reducción**, con la absorción del
> subespacio removido (rank medido `1–14`) vía cota de unión sobre `O(log m)` escalas.

> **★ LOS 32 DEL GATE 3, CERRADOS (16/08, noche).** Siete bloqueantes, cuatro sobre
> trabajo ajeno, quince de texto, cuatro degradados y dos consolidados. Lo que cambió
> enunciados: (H2) va sobre la matriz **re-centrada** con sustraendo `Σ‖x‖⁴`; T2 sobre la
> clase `𝒞`; `b₀ = 0,20` bautizado y separado del `ε₀` de gemelos; `(H2_i)` por escala como
> Reducción; (P2)=AKS declarado como **segundo generador del `n₀`**; y Prömel–Rödl
> **enterrado con prueba** (`c₂ ≤ c₁`, sin depender de la constante). **Aritmética
> reverificada de punta a punta**: los 13 números del esqueleto recalculados desde las
> constantes, todos OK. Disposición: `paper/GATE3_2026-08-16.md`.

> **LA RUTA A INCONDICIONAL** (`ruta_incondicional_2026-08-16.md`). T1 a `0,5356` sin
> hipotesis **esta probado que no se puede** por esta arquitectura: §4(d) muestra que sacar
> (H1) cuesta `delta` (`0,0356 -> 0,0224`). La pregunta correcta es **T2 incondicional**, y
> ahi el premio es `f(n) >= 0,5224 log2 n` sin hipotesis contra el piso `0,5193`. Le faltan
> tres cosas, y la primera es la unica que puede quitar una hipotesis entera: **(H2) por el
> corte espectral**, que `F_recentrado` F.4 afirma `por construccion` — su costo ya esta
> pagado (`kappa = 0,05` holgado sobre `delta*`), y lo que falta es decidir corte vs
> estimador en la Definicion 3.1 y probar la uniformidad en escala. Despues: los tres items
> del mecanismo (mecanicos) y la vara (computo).

> ★ **EL COMPUTO DE MAYOR VALOR QUE QUEDA** (`vara_caracter_2026-08-16.md`): **extender la
> DFT de la transferencia a `w >= 2`**. La vara es una suma de caracter —la paridad
> `(-1)^{alpha - a1 + d1}` sobre un ensemble con ventana de grados— y su decaimiento en
> `w = 1` esta medido hasta `k = 80`: **polinomial**, `rho_eff -> 1`. Pero `w = 1` es
> regalable; los `w` que SOSTIENEN la vara solo estan medidos a `k <= 7`. **Nadie midio si
> ahi tambien crece.** Si crece, la vara falla asintoticamente y (TD) hay que reformularla
> como se reformulo P1; si se estabiliza, cierra. Es la misma maquinaria que ya llego a
> `k = 80` (62 s), cambiando el `J0`.

> ★★ **PLAN PARA T2 INCONDICIONAL** (`PLAN_T2_incondicional_2026-08-16.md`). Con (H2)
> cerrado, entre el resultado de hoy y `f(n) >= 0,5224 log2 n` **sin hipotesis** quedan
> exactamente **dos bloques**: la **vara** (Medido) y **tres mecanicos** (anti-gemelos,
> la hipotesis de DIC-B3.1, la nota de re-entrada). El plan los ordena **B antes que A**
> porque B son ~2,5 jornadas de riesgo bajo y sin ideas nuevas —y dejan T2 condicional
> SOLO a la vara aunque A no cierre—, mientras que A puede fallar. Dentro de A: medir
> antes que probar (la DFT a `w >= 2` DECIDE, y un negativo ahorra la prueba entera), y
> **pinchar primero la semantica de `σ`**, que es bloqueante y barata. Criterios de corte
> fijados ANTES, y Plan B escrito: si la vara cae, la reformulacion agregada (genero
> P1-frac) es el camino, y si ni eso, el manuscrito sale con la vara como Medido — que es
> lo que hace hoy.

> ★★★ **BLOQUE B CERRADO (16/08, noche) — T2 depende de UNA sola cosa: la vara.**
> Los tres mecánicos, cerrados: **anti-gemelos** (no violan (H1), que es unilateral ⟹ nada
> que bancar), **`|B_R−B_B| ≤ 2g·L_f`** (PROBADA sin hipótesis sobre los colores, margen
> `31,6×`, y es una cuenta, no una medición), y **la re-entrada**
> (presupuesto `0,187` b/v; AKS **no** se re-paga por escala). `BLOQUE_B_cerrado`.
> **Y la vara es `(H_w-cond)`** (`vara_es_Hw`), con la versión **en media probada
> incondicional**. Medido esta noche en la franja media —la única zona que la prueba
> necesita— **`ϱ_eff ≈ 0,087`, plano de `k=12` a `k=24`** (BigFloat, certificado), contra la
> vara `0,910`: **un orden de magnitud**. La patología `ϱ→1` vive en `w = 0,1`, que son
> **regalables**.

**Lo siguiente, en orden:**

1. **Pasar el esqueleto a LaTeX** (`paper/RAM_esqueleto_2026-08-16.md` está completo en
   estructura y prosa). Falta: las **demostraciones completas** de los dos lemas centrales
   (§3.1 y §3.6) y las **referencias formales**.
2. **Resolver las celdas `noresu` de `k = 5` y `k = 7`** en `gnp` y `spread`. ⚠ **No son
   "3 de 9"** —ese conteo era falso—: en `k=7` hay **dos clases de peso enteras** sin
   resolver (`w=2` y `w=3`, 12/12 cada una) en los dos hosts. Mientras sigan así, **no se
   puede escribir "con celdas resueltas"** salvo para `k ≤ 4`. ⚠ **Y vale mucho más de lo
   que se decía**: no es "2,8 % → 3,6 %" —ese 3,6 % salía de leer como puntual un valor que
   ya era conservador—, es **2,8 % → 10,6 %**, o sea `3,8×`. Además el punto que ata el
   resultado **migra a `spread k=4`, que ya está resuelto**: después de esa corrida, más
   muestreo no mejora nada. **Lanzada el 16/08** (VM, 4 procesos: `titan` para `k=5`,
   `bestia` para `k=7`; la perilla es `ncomp`, no el techo de draws).
3. **Verificar `f_recentrado_test.jl`**: FR1b afirma haber verificado una identidad que el
   motor dice imposible; lo más probable es que haya medido una tautología de conteo.
4. **Fijar el exponente** de la fluctuación de muestreo (reserva medible, no bloquea).
5. **Gate adversarial final** sobre el LaTeX, antes de cualquier envío.

⚠ **Antes de enviar, la regla del repo**: checklist enunciado-por-enunciado contra el
estado + pasada adversarial. Los dos gates de hoy encontraron, entre otras cosas, dos
errores que cambiaban enunciados y que **tres revisiones a mano no habían visto**.

## 2bis. ►►► R1 — la línea abierta el 2026-08-16, y es la de mayor prioridad

**Entrada: `documentos/R1_INDICE_2026-08-17.md` (índice único). Estabilidad:
`R1_teorema_estabilidad_2026-08-17.md`; lemas: `R1_lemas_2026-08-16.md`; criterios
prefijados: `R1_criterios_2026-08-16.md`; veredicto original: `R1_veredicto_2026-08-16.md`.**

`F ≥ max(ω,α)` ⟹ **WLOG `hom ≤ C log n`** — la hipótesis C-Ramsey es gratis, y es la
misma dicotomía de (RAM) leída al revés: (RAM) usó Ramsey como piso (capeada por
construcción), R1 lo usa como hipótesis (no capea nada).

```
techo medido      y* ~ m^{0,51–0,67} sobre 15 perfiles; mínimo en √m
                  control: el perfil plano reproduce el m^{2/3} de KSW ✓
techo DERIVADO    ★ 17/08: y ≲ 1,3·√m, y es el piso de fluctuación cruzando el término
                  principal (m ≳ (π/2e)y²). Verificado con conteos exactos, cruce en
                  y ≈ 7 a m = 20..30 ⟹ el extremo √m del techo medido queda derivado
gates corridos    G1 hom exacto (CP-SAT) · G2 conteo exhaustivo + pendiente · G4 clases
                  de patrón hasta m=2048 · G3 adversario dentro de la clase — PASAN todos
probado           11 lemas (R1_lemas): la identidad de clases (10.800/10.800), Turán w=1,
                  cadena anidada ⟹ independiente (ajustado), (ND-2) bajo (H1), promedio
                  Ω(m/log^w m), la cadena usa PARES; + Lemas 9/10 (degeneración mod 2
                  ⟹ hom ≥ ⌈m/2⌉) y la identidad de códigos (exacta a 1e-16)
refutado propio   (BIP) densidad bipartita · «λ chico ⟹ conteo a escala y» (Lema 7, ⚠ y
                  SÓLO fuera de la ventana — ver D abajo) · la cota multiplicativa
                  |Kraw_t| <= |rho|^t (falla en k ~ m/2) · ★ (P-2) por COLISIONES (17/08:
                  Cauchy-Schwarz pierde y^{(y-2)/4}, y gnp ya la incumple)
(P-3) cuantit.    ★ REDUCIDA (17/08) a UN enunciado aislado, con formula cerrada exacta:
                  E_T[g~^2]*m = (1/m) sum K_t(d(u,u')) [Krawtchouk, verificado a 1e-12].
                  Abierto: (CASI-GEMELOS) — cuantos pares con d <= m/log m tiene un
                  C-Ramsey; hace falta O(m polylog). El caso EXACTO sale GRATIS.
                  Detalle: documentos/R1_teorema_estabilidad_2026-08-17.md
ley Q(hom)        ★ MEDIDA 17/08 con hom certificado por CP-SAT: Q ~ 4,2-4,6 en
                  hom ~ 25-30, IGUAL a m=128 y m=256 (Q no crece con m). Llegar a
                  Q = 0,1m cuesta hom ~ 0,3 m: LINEAL contra el O(log m) de la clase.
                  ⟹ (CASI-GEMELOS) sobrevive el ataque. Verificado, NO Probado.
abierto           la forma débil ES #82; y (CASI-GEMELOS)
★ (ND-w) w >= 3   ⚠⚠ RETIRADO 21/08 (KSSS_s41_richness): (ND-w) de TAMAÑO para w
                  constante SALE de richness iterado (KSSS Lema 4.4) y el Lema 2 queda
                  DOMINADO; el frente real es el BALANCE (arcos/(M4-j3)/(LOW-W)), que
                  richness no toca. Lo de abajo queda como registro.
                  (pre-21/08) RE-PRIORIZADO 17/08: ya no es un flanco, es EL frente. La jerarquia de
                  ARCOS de (P-2) es la jerarquia de CLASES DE PATRON (el arco |W|=w mide la
                  anti-concentracion conjunta de w grados: w=1 es el Lema 2 / Turan, w=2 el
                  Lema 3 / anidacion) ⟹ (P-2) y (P-3) cuantitativo son la MISMA pieza,
                  ordenadas por w, y el hueco de tamano w>=3 es el hueco de los arcos de
                  orden >= 3.  R1_p2_instrumento_2026-08-17.md §4
```

**►► EL PRÓXIMO PASO EN R1 — una decisión, no tres.** Las tres piezas quedaron así:
`(P-1)` hecha · `(P-3)` reducida a (CASI-GEMELOS) y con el adversario sobrevivido ·
**`(P-2)` abierta y concentra toda la dificultad**. Las opciones, en orden de valor:

```
A. (P-2) por colisiones     ⚠⚠ REFUTADA el 17/08 (era la recomendada). La reducción
                              ∫|Φ|² = #{(T,T'): d(T)=d(T')} es exacta, pero Cauchy-Schwarz
                              pierde y^{(y-2)/4}: medido 1,2 · 5,0 · 22 · 350 en y=4,6,8,10,
                              INDEPENDIENTE de m (la razón es √(p_col)/p_eq, que no contiene
                              m ni al host), y gnp —el óptimo de "muchos perfiles
                              distintos"— ya la incumple ⟹ la literatura de Bukh-Sudakov /
                              Kwan-Sudakov NO la puede arreglar. Tampoco L^{2k} ni
                              localizar. NO REABRIR con L^p global.
                              ⟹ documentos/R1_p2_colisiones_refutada_2026-08-17.md
B. Cerrar el paso de banda  Escribir la cota clásica de Krawtchouk sobre M_t(ε,m). Es
                              chico, está Verificado, y sube (P-3) de Reducción a algo
                              más firme. Barato pero no decide nada.
C. (CASI-GEMELOS) de frente Probar que un C-Ramsey tiene O(m polylog) pares a distancia
                              ≤ m/log m. El adversario ya no lo rompió; falta la prueba.
                              ⚠ el caso EXACTO ya salió gratis, el casi es el hueco.
D. ★ ¿(P-2) es POR ESCALA?  ← EN CURSO. **Etapa 1 HECHA el 17/08** (R1_p2_instrumento):
                              el detector de duales era CIEGO (informaba el piso donde la
                              verdad valia 1,0000), se arreglo con la lista de candidatos
                              que (P-3) implica —O(y) puntos, no 4^y— y con poder demostrado
                              (200x piso) se midio la banda entera a m <= 4096: los hosts EN
                              CLASE se quedan en el ruido. Queda la ETAPA 2: el adversario
                              sobre el GRAFO con S_struct como objetivo y hom por CP-SAT.
                              El razonamiento original:
                              El Lema 7 (lo que forzaba el enunciado
                              existencial en y, que es el caro) hundió y=7 a m=28, o sea
                              1,32√m: PASANDO el techo derivado y ≲ 1,3√m. Dentro de la
                              ventana el mismo adversario deja ϱ ∈ [0,75, 1,63] = nada, y a
                              m=28 la ventana está VACÍA (2,5log₂m ≈ 12 contra 1,3√m ≈ 7).
                              ⟹ correr el adversario a m = 256..1024 con y DENTRO de la
                              banda, hom certificado por CP-SAT y control de poder. Decide
                              la FORMA del teorema: Weyl por escala, o acoplamiento entre
                              escalas. Todos los instrumentos ya están pagados.
E. ★★★ (P-2) por SWITCHINGS ← LA VIVA (17/08). El doble conteo de McKay esquiva la pared
                              de Fourier: entra la SUMA de bajadas (las trampas dan 0 y no
                              rompen) y es COMBINATORIO ⟹ transporta al grafo FIJO y
                              adversarial, donde el LLT no transportaba.
                              Medido (13+13+11 celdas exhaustivas, m=16..22, y=4..8):
                              escalera de UN PASO en 13/13; perdida por salto 0,64-0,86
                              PLANA en y; la trampa es SOLO el peldano phi=2 (frac sin
                              bajada = 0 para j>=6) y el camino optimo la SALTEA.
                              ★★ Ley del exponente, del lema de patron prescrito
                              (verificado 0/600): 1 - ln(cota)/ln C(m,y) ~= ln2/ln(m/y),
                              alpha medido 0,663-0,768 vs ln2 = 0,693 (4 %) ⟹ la fraccion
                              consumida TIENDE A 0 y la cota extrapolada es
                              N_y >= C(m,y)^{0,73..0,93}, no N_y >= 1 a duras penas.
                              ⟹ reducida a (A) concentracion de phi (dos momentos, FALTA
                              ESCRIBIRLA) + (B) el conteo local de patrones = la familia
                              (LOW-W) de R1_familia_unica ⟹ MISMA familia que (P-3).
                              ⚠⚠ NO fabrica existencia (frac{a>0}>0 implica N_y>=1): lo
                              que aporta es TOLERANCIA. No leerlo como "(P-2) resuelta".
                              ⚠ Subir k EMPEORA (0,367 → 0,598 → 0,733): la palanca no es
                              k. ⚠ Hosts gnp y todo FUERA de la banda (y<=8 vs ~10,8).
                              ⟹ documentos/R1_switch_matriz_2026-08-17.md
```

**►► (E) refinada el mismo día — `R1_kswap_columnas_2026-08-17.md`.** El lema del último paso para
`k`-swaps: `T = (S∖V)∪W` es `r`-regular ⟺ **sumas de columna** `|N(u)∩W| = r − d'_u` + lado `W`,
y existe `r` admisible ⟺ **`spread(S∖V) ≤ k`** (verificado tolerancia 0). Tres consecuencias:

```
1. el p_k = C(2k,k)/4^k de C4 es esa condicion con t_u PROMEDIADO (Vandermonde, 0 fallas
   k=1..12) y la tabla c_k sale IGUAL a la del repo por otro camino (c=3 -> k=7 etc.)
   ⚠ pero NO es identificacion: el promedio corresponde a r = deg_S(u), o sea partir de un
   conjunto YA regular ⟹ m^k p_k^y cuenta swaps que PRESERVAN grados, y el ultimo paso
   paga aparte la FACTIBILIDAD, que es el spread y que ese conteo no contiene
2. ★ el ingrediente (A) NO es "concentracion de phi": es CONJUNTOS DE SPREAD CHICO — que es
   literalmente lo que R1_LLT_no_transporta ya decia ("spread <= c sqrt(y log y) sale de
   concentracion sola") y que estaba sin engancharse con esto
3. ★★ el costo de la factibilidad NO VE m: log(1/P(spread<=s))/y da 0,5348 · 0,5326 ·
   0,5355 · 0,5325 (s=1, y=8) a m = 64..4096 — tres cifras sobre 64x en m — mientras el
   presupuesto ln(m/y) crece 2,08 -> 6,24.  Ley: f_k ~= (1/2)ln y - ln(k+1) + O(1)
   ⟹ la condicion es (3/2)ln y <~ ln m, y en la banda ln y ~ ln log m
   ⟹ SE PAGA CON MARGEN ln m / ln log m, Y YA A k = 1
```

⟹ ⚠⚠ **`k` NO tiene que crecer en esta ruta**: `C4` pedía que el descenso **termine** (⟹ `k`
creciente, sin instrumento pasado `k=4`); el switching pide un **primer momento con tolerancia** y
paga `k·log m` **por paso** ⟹ subir `k` es desperdicio. Es la razón de lo que `ρ_esc` y `(E-2)`
ya habían medido. **La pared de `C4` no está en el camino de (E).**

**►► Lo accionable, y ahora es UNA sola cosa**: **(B) sobre hosts de la clase** — a `k=1`,
*cuántos `w` tienen un patrón COMPLETO prescrito sobre un `(y−1)`-conjunto de spread `≤ 1`*, que
es `(LOW-W)` con `j = k`. El Lema 2 (Turán) es el mismo `j` pero para un **grado**, no para un
patrón: **ahí está el salto.** ⚠⚠ **CORREGIDO 19/08**: (A) **NO** es escritura elemental — es
anti-concentración CONJUNTA de `y` grados dependientes en host fijo, el género que
`R1_LLT_no_transporta` cerró (palomar/Chebyshev/descenso fallan los tres) ⟹ **la ruta de
switchings tiene DOS abiertos, no uno**. Medido: la heterogeneidad cuesta un corrimiento
constante en el exponente (`+0,08–0,12` contra presupuesto `2,7–3,3`): pagable.
`R1_A_no_es_elemental_2026-08-19.md`.

**★★★ Y (P-2) NO SE PUEDE ACOTAR: ES UN LLT (17/08)** — `R1_p2_es_LLT_2026-08-17.md`. Con el
radio arreglado, el blanco es `p_eq ≈ y^{−y/2}`, superpolinomialmente chico en `m` en toda la
banda. **Cuatro** rutas por valor absoluto, cuatro pérdidas exponenciales en `y`: colisiones+CS
(`y^{(y−2)/4}`), `L^{2k}` (`p_eq^{1/2k}`), **Weyl** (da `m^{−1/2}` y es PLANO en `y`; iterar
EMPEORA — el ahorro se degrada doblemente exponencial), **peel por clases** (`c^y`, `c ≈ 0,6`
medido). ⟹ el error **se calcula, no se acota** ⟹ es un **teorema local**.
⚠ No es progreso: es identificar la herramienta. ⚠⚠ **Y el (LLT) NO transporta** (chequeado el
mismo día, §3): en R1 el grafo está FIJO y lo aleatorio es el `y`-conjunto ⟹ `d(S)` cuadrático,
sin nada que perturbar. **Lo que R1 necesita es una cota INFERIOR de un lado, y eso NO pasa por
Fourier** ⟹ la ruta es `k`-swaps (§3) — ⚠ por **C4** (que pasó), no por C3 (que falló el
11/08). Ver `R1_C3_ya_estaba_decidido_2026-08-17.md`.

**★★ Los ARCOS de (P-2) son colas gaussianas y NO son la obstrucción (17/08)** —
`R1_p2_arcos_2026-08-17.md`. El arco de orden `w` aporta `Q(w)/Q(0) ≈ λ^w/w!` con
`λ = y·P(|N|>k)` (Poisson en `w`, `k` = desvíos excisados), así que con `k = 2√(log y)` el
total queda en `O(1/y)` del principal. ⟹ **el blanco se repara cambiando el RADIO de excisión,
no el nivel** (el viejo excisaba dos PUNTOS, de medida cero — por eso era falso), y lo que
queda como obstrucción es la **FLUCTUACIÓN** `|Φ_G| − |E Φ|`: cancelación de raíz cuadrada
para el host concreto, donde viven el piso `√(Φ(0))` y el techo `y ≲ 1,3√m`, y donde entra
`λ`/Weyl. ⚠ Es el modelo de un host balanceado; cuánto vale cada arco depende del host, y eso
es el contenido de los lemas de clases de patrón.

**★ Techo derivado (17/08)**: el blanco `(P-2′) = m^{y/2}·polylog` **es** el piso de
fluctuación `√(C(m,y))`, y sólo está debajo del término principal si `m ≳ (π/2e)·y²`, o sea
**`y ≲ 1,3·√m`** — verificado con conteos exactos (cruce en `y ≈ 7` a `m = 20..30`). ⟹ el
extremo `√m` del techo medido `y* ~ m^{0,51–0,67}` **queda derivado**, y arriba de `1,3√m`
la arquitectura `(P-1)+(P-2′)` no afirma nada (blanco vacío, no falso).

**⚠ Lo que R1 le dice a (RAM), y hay que verificarlo (ítem accionable):**

1. ~~Contraejemplo candidato a `B_spec`~~ — **CHEQUEADO Y CERRADO (16/08 noche)**. Con el
   estadístico que sí discrimina (`Σ|λ·corr|`; `E_rel` no sirve, su control R4 falla), los
   siete adversarios que cumplen (H1)+(H2) dan `0,145–0,537` = rango sano (`gnp` 0,371). El
   único patológico (98 y 1680, peor que el twin) **viola (H1)** con `gap = 1,0000`.
   ⟹ la cadena es robusta y **(H1) tiene poder real**. Sigue en pie el hecho de fondo:
   (H1)+(H2) no impiden que el conteo a una escala se hunda 110×; simplemente eso no llega
   al estadístico de la cadena. Evidencia, no prueba (usa la `ω` simplificada).
   ⚠⚠ **Y el hecho de fondo hay que acotarlo (17/08)**: ese `110×` está en `y = 7` con
   `m = 28`, o sea `1,32√m` — **pasando el techo derivado**, donde el piso de fluctuación ya
   es `5,9×` el término principal. **Dentro** de la ventana el mismo adversario deja
   `ϱ ∈ [0,75, 1,63]`. ⟹ «el conteo a una escala se hunde» está establecido **fuera** de la
   ventana operativa, no dentro. Para (RAM) cambia poco (trabaja a `y = c·log₂m`, bien
   adentro); para R1 cambia la FORMA del teorema. `R1_p2_colisiones_refutada` §5.
2. **Redondear `y` a `≡ 1 (mod 4)` es gratis** y evita la única escala que un adversario
   con `λ` normal puede hundir (23/23 corridas eligieron `y ≡ 3 mod 4`).

## 3. Otras líneas vivas (fuera de (RAM))

- **Paper type-based v2**: submitted (`7951719`); correspondencia D–M en curso
  (`correspondencia_DM_2026-08.md`). Post-anuncio: pedido suave de nota
  "independently announced" (evidencia de fechas en esa nota).
- ⚠⚠ **Línea (LLT): CHEQUEADA EL MISMO DÍA — NO TRANSPORTA a R1**
  (`R1_LLT_no_transporta_2026-08-17.md`). MW90/LW24 (`arXiv:1702.08373`), la propia `Hyp 4.1` y
  Sah-Sawhney (`arXiv:2006.11369`) tienen la aleatoriedad en las **ARISTAS**; en R1 el grafo
  esta **FIJO y adversarial** y lo aleatorio es el **y-conjunto** ⟹ `d(S)` es CUADRATICO en
  `1_S` con suma fija: no hay independencia ni linealidad, y **no hay nada que perturbar**.
  ⟹ (LLT) sigue siendo el camino critico del PAPER type-based, **no de R1**.
  ★★ **Y R1 solo necesita una cota INFERIOR** (`N_y ≥ c·pred`, un lado), mientras las cuatro
  rutas muertas acotan el error de un desarrollo asintotico (dos lados) ⟹ **la pared es de la
  arquitectura de FOURIER, no del problema**. La ruta sin Fourier es concentracion +
  movimientos locales = **`k`-swaps** — ⚠ por **C4** (disponibilidad de descenso, que PASÓ el
  16/08), **no por C3** (rama estructural, que se corrió el 11/08 y FALLÓ: `τ = O(1)`). Lo
  accionable es llevar C4 a la banda, y eso pide `k` creciente. `R1_C3_ya_estaba_decidido_2026-08-17.md`.
- **Línea (LLT) — para el PAPER type-based (17/08).**
  `R1_p2_es_LLT_2026-08-17.md` prueba que `(P-2)` **no se puede acotar** (cuatro rutas por
  valor absoluto, todas con pérdida exponencial en `y`: colisiones `y^{(y-2)/4}`, `L^{2k}`,
  Weyl `m^{-1/2}` plano en `y`, peel por clases `c^y`; blanco `y^{-y/2}`) ⟹ el error hay que
  **calcularlo**, y eso es un teorema local. `(P-2-LLT)` y esta línea son la MISMA pregunta.
  Ruta perturbativa de (LLT) sobre McKay–Wormald/Liebenau–Wormald (ventana casi homogénea);
  pariente directo de (TRANS). Detalle: estado §0quater y archivo del MAPA §4terdecies.
  ⚠ Chequear antes de apoyarse: esos LLT son para grafos **aleatorios**; en R1 el grafo está
  **FIJO** (y adversarial dentro de la clase) y lo aleatorio es el `y`-conjunto. No es
  automático — misma advertencia que la de Bukh-Sudakov en la nota de colisiones.
- **★★★ (CASI-GEMELOS) ⟸ `B_spec`, EN DOS LÍNEAS (17/08)**: con `G = MMᵀ/m` la Gram de las
  filas `±1`, `#{|ρ|≥θ} ≤ (tr(G²)−m)/θ²` y `tr(G²) ≤ σ_max(M)²` (porque `‖M‖_F² = m²`), luego
  **basta `σ_max = O(√(m polylog))` = `B_spec`**. Verificado en cinco hosts; para `gnp` la cota da
  `7,1m`, **debajo** de `m log₂m`. ⚠ Pide densidad `≈½` espectral (`densa` con `p=¾` la vacía:
  `σ_max² ≈ m²(1−2p)²`, medido a `1 %`) ⟹ es lo que `(F-recentrado)`/`(H2)` ya entregan.
  ⟹ **`(P-3)` cuantitativo condicional a `B_spec`; `(P-2)` es la única abierta.**
  ⟹ `documentos/R1_casigemelos_de_Bspec_2026-08-17.md`
  ⚠⚠⚠ **AUDITADO Y CORREGIDO el 17/08 — `R1_bspec_no_es_gratis_2026-08-17.md`.** Dos cosas:
  **(1) `B_spec` NO es gratis en R1.** `(H2)` se cerró en (RAM) porque **el corte construye el
  host**; R1 **recibe** el host de un adversario ⟹ no hay corte que la entregue, y `B_spec` es
  una **hipótesis añadida**. ⟹ `(P-2)` **no** es la única abierta: `(P-3)` cuantitativo queda
  condicional a un enunciado de host **Medido y no Probado**.
  **(2) Y la convención estaba mal**: con centrado por **filas** `aks` la rompe con `Θ(m²)`
  (`E[M] = f(i)+f(j)` es de rango 2; las filas dejan rango 1 con `σ ≥ m/√48`), medido
  `λ²/m² → 1/48 = 0,020833` sobre cinco tamaños — y la constante del repo (`m²/72`) venía de un
  ajuste de dos parámetros con **dos** puntos. `Σρ̃²/m` (filas) crece como `1 + m/2304`, medido a
  ~3 %; el `1,13` «plano» era `m ≤ 384`. ✅ **Con DOBLE centrado** (`M − c𝟙ᵗ − 𝟙cᵗ + g𝟙𝟙ᵗ`) `aks`
  da `λ²/m = 3,90` plano = el valor de `gnp`, y los cuatro hosts en clase dan `δ ∈ [−0,003,+0,006]`
  mientras `2cliques`/`umbral` (excluidos por la hipótesis) dan `δ ≈ +1` ⟹ el observable tiene
  dientes. ⟹ **re-derivar la cadena de casi-gemelos con doble centrado** (es el «empalme con
  `(F-recentrado)` F.4», que deja de ser prolijidad).
  ⚠⚠⚠ **SUPERADO POR LA TANDA DEL 19/08 — tres pasos, cada uno corrige al anterior:**
  (1) el doble centrado **FALLA** contra estructura multiplicativa (cruce derivado y medido en
  `m ≈ 4400`; el centrado correcto es el por PRODUCTO de (RAM)) — `R1_empalme_producto_2026-08-19.md`;
  (2) reescrita en la convención de producto, el objeto **es la MODULARIDAD** y el empalme con
  B.1/B.2 queda HECHO (identidad exacta a `2,4e−15`, 21/21) — `R1_casigem_producto_2026-08-19.md`;
  (3) ⚠⚠ **`B_spec` global sobre esa matriz es FALSA dentro de la clase** (contraejemplo `2com`:
  comunidades con densidades distintas, `λ = m/18`, C-Ramsey, CERO casi-gemelos) y la reparación
  es **DEFLACIÓN** (= el Lema F.1 de (RAM)): quitar top-`r` autovectores mata la estructura y
  RETIENE los gemelos (`explotado` conserva `ρ̃_max = 0,99`) — `R1_bspec_falsa_en_clase_2026-08-19.md`.
  ⚠⚠⚠ **RETIRADO 21/08 (gate B)**: el contraejemplo `2com` estaba MAL CONSTRUIDO (bug:
  era `G(m,0.75)` homogéneo) y, bien construido, está **FUERA de clase con certificado**
  (clique 26 > cap 25). Dentro del cap de densidad `κ ≤ 0,044 ≪ 0,237` ⟹ **no hay
  contraejemplo conocido a `B_spec` global en clase**; la cadena vuelve a UNA hipótesis.
  `GATE_paperB_2026-08-21.md` §1a. El texto que sigue queda como registro.
  ⟹ **(P-3) cuantitativo ⟸ (B_spec-defl) + deslocalización del top-r + p₀** (dos hipótesis de
  host donde había una; Medidas, no Probadas).
  ★★ **Y la deslocalización quedó CUANTIFICADA Y ACHICADA el mismo día**
  (`R1_deloc_cuantificada_2026-08-19.md`): dos lemas Probados (E1: localización `O(1)` imposible
  para `λ ≫ √m`; E2: para `λ ≤ m^{3/4}` no hace falta hipótesis) + grid con certificado: bajo el
  cap de densidad correcto (`2^{−2/C}`) la familia de dos bloques da `κ_max = 0,074 ≪ 0,237`
  (escape), margen `3,2×` a `C = 2,5`, y la ventana degenera a `{½}` a `C = 2`. ⟹ **lo que queda
  no es espectral: es la ventana de densidad de Erdős–Szemerédi cuantitativa (biased-Ramsey,
  género K(q)/GNNW) para bloques worst-case + el perfil en `m^{3/4} < λ < εm`.** ⚠ Dos criterios
  prefijados fallados y declarados (cap del greedy; flags = 0 donde el presupuesto es
  `m·polylog`). ⚠⚠ Quinta mordida del greedy de `hom` (decía «dentro» donde CP-SAT certifica
  `α ≥ 26 > 25`). ★ Infra: **CP-SAT funciona en el python LOCAL** (testigos chicos sin VM).
- **★★★ LA FAMILIA ÚNICA, ESCRITA (17/08)**: `Σ_v (−1)^{⊕_{i∈W}A_{iv}} = m − 2·wt(⊕_{i∈W}r_i)`
  ⟹ todo lo abierto de R1 es la **distribución de pesos del código `F₂` de las filas**, con
  `j=1` = Lema 2 (PROBADO), `j=2` = (CASI-GEMELOS), `j≥3` = el hueco. **Lema (paridad inducida)**:
  `⊕r = 0 ⟹ G[W] par`; su `j=2` **es** el Lema 3 del repo. Y explica el hueco: a `j=2` hay
  relación de equivalencia (⟹ clase ⟹ independiente ⟹ `hom` acota), a `j≥3` **no** ⟹ el hueco es
  **cualitativo**. ⚠ El rango `F₂` es ruta vacía. ⟹ `documentos/R1_familia_unica_2026-08-17.md`
- **★★★ EL HUECO `j≥3` ES UN TENSOR, Y LA DUALIDAD LO AÍSLA (19/08)**: `j=3` pide el 4º momento
  del 3-tensor `T₃` (`R1_tensor_j3_2026-08-19.md`: los adversariales `j3_*` tienen 2º momento
  EXACTAMENTE genérico y 4º inflado `21×` ⟹ invisibles a `B_spec`). Y la tanda de la dualidad
  (`R1_dualidad_tensor_2026-08-19.md`, tres lemas Probados con error 0): `Σ T_j^p = Σ T_p^j`
  (momento ⇄ nivel: la MISMA escalera ⟹ «subir el momento» enterrado), la descomposición
  `ΣT₃⁴ = matricial(j=2, ⟸ σ_max) + D` con `D = 24Σ_{|W|=4}(mf_W)³`, y Schur nivel 2
  (`σ_max(pares)² ≤ m·σ_max(filas)²`, gratis). El 100 % de la inflación adversarial vive en `D`.
  ⟹ **(M4-j3) ⟺ `Σ_{|W|=4} f_W³ = O(m²polylog)`, con signo y de UN SOLO LADO** — los
  adversariales lo saturan en `2,6m²` sin romperlo; la versión con valor absoluto es FALSA hasta
  en `gnp` (`Θ(m^{5/2})`). El abierto queda como **anti-alineación F₂ a `j=4`** (género
  (CASI-GEMELOS), un nivel más arriba). **Sigue Abierto.**
- **★★★ LA GRIETA DE P–R TIENE INSTRUMENTO: EL ENSAMBLE POR BLOQUES (19/08)** —
  `R1_PR_bloques_2026-08-19.md`. Bloques de `b = c·log₂n` con el grado interno prescrito como
  **SUMA** (`deg_B(u) = r − c(u)`), nunca en bits ⟹ **ningún certificado de entierro lo cubre**
  (auditados los cinco: pinch secuencial, holgura `y^{3/2}`, no-hay-local, P–R-caja-negra,
  Fourier). Primitiva medida **100/100 en cinco hosts** (adversariales en clase incluidos),
  control negativo en bits `0/10` — la diferencia bits/sumas hecha experimento (CP-SAT local).
  Reemplaza `(A)` (el abierto duro) por **(N2) steering de discrepancia + (N3) endgame por
  switchings `k = polylog`** — Abiertos, pero de género clásico, no LLT. **Esquema, no prueba.**
  Próximo experimento decisivo y barato: la **riqueza de la nube de candidatos** (nota §6).
  Devueltos con razón: bridge de Doob (cae en `(A)`), Farkas/LP (re-aterriza en switchings).
  ★★ **CONTABILIDAD DERIVADA (19/08)** — `R1_PR_contabilidad_2026-08-19.md`: el equilibrio del
  steering da error `Θ(√ω)` **independiente de `m`** (`Φ* = n²σ₁²/8ln N`), el endgame cuesta
  `½ln b` por vértice contra presupuesto `ln m` ⟹ **los exponentes cierran con el margen
  `log m/log log m`** y la ventana llega a `y = o(log²m)`. Vida-o-muerte: la VARIANZA de la
  nube (un adversario que la correlacione mata el steering sin tocar la feasibility) —
  medida: steerabilidad `1,00` y `≥ 60` bloques distintos por pasado, en `gnp` Y en `j3`
  certificado. La arquitectura reemplaza `(A)`, **no** `(B)`.
- **★★ C4 EN LA BANDA, medido (17/08)**: `k=3` da **100 % (8/8)** a `m=256, y=17`, con mediana
  **7 pasos** contra 6 a `m=40` ⟹ **el descenso sobrevive a la banda y los pasos NO crecen**; lo
  que crece con `m` es el **`k` necesario** (`k=2`: 77 % → 75 % → 33 % a `m=40/256/512`, con el
  fallo pasando de «cap» a «atascado»). Coincide con la aritmética `c_k` (`c=3 → k=7`).
  ⚠ La enumeración completa —lo que hace legible a C4— **topa en `k=4`**.
  ⟹ `documentos/C4_en_la_banda_2026-08-17.md`
- **★★★ k-swaps — PRIORIDAD MÁXIMA desde el 17/08, y ahora por DOS razones que convergen.**
  A la de siempre (no está capeada) se le suma que **es la ruta sin Fourier para la cota
  inferior que R1 necesita** (`R1_LLT_no_transporta` §4): «muchos conjuntos casi-regulares»
  sale de concentración sola, y arreglarlos a spread `0` es exactamente intercambio a escala
  `ω(log m)`. ⟹ **la cota inferior de R1 y la maquinaria de `k`-swaps son el mismo objeto**, y
  ⚠⚠ **pero por `C4`, no por `C3`**: `C3` (rama estructural A1/A2) **se corrió el 11/08 y
  FALLÓ** (`τ = O(1)`, hueco de `log m`); `C4` (disponibilidad de descenso local) **pasó** el
  16/08. Llevar `C4` a la banda pide `k` creciente (`c=3 → k=7`) y la enumeración completa topa
  en `k=4`. `R1_C3_ya_estaba_decidido_2026-08-17.md`. Lo de antes sigue valiendo:
- **k-swaps**: ⚠ **RE-PRIORIZAR** (`SUBIR_la_cota_2026-08-16.md`). Es la **única línea
  viva que NO está capeada**: opera a escala `ω(log m)`, donde la dicotomía por books **no
  puede** cerrarse —`ninguna ruta Ramsey pasa de 2·log₂n`, Erdős 1947— y se re-arma sobre
  A1/A2 con `τ` **potencialmente polinomial**. O sea que subir `0,5224 → 0,5356` y
  reanimar swaps **son preguntas distintas**: la segunda es la que corresponde a #82.
  ⚠ **C4 YA SE CORRIÓ (2026-08-16) y CUMPLE**: enumeración completa validada par por
  par contra fuerza bruta, control `k=1` en `0,0–2,0 %` (reproduce el `0–4 %` de
  `medir_steering`), y el greedy revive **0 % → 77 % → 100 %** en `k = 1,2,3` con los
  testigos verificados regulares a mano. ⚠⚠ **Y `C3` NO «queda»: se corrió el 11/08 y FALLÓ**
  —`kswaps_B2` §2 da `τ = Ω(2/(1−t)) = O(1)`, `≈18`, sin crecer con `m`— así que la consecuencia
  que `C3` prescribía («rediseñar la dicotomía, no ajustar constantes») **ya está disparada**.
  `R1_C3_ya_estaba_decidido_2026-08-17.md`. Hueco conocido: `log m` en la rama
  estructural a escala `ω(log m)`. Plan y criterios: `kswaps_plan_2026-08-11.md`.
- **(BOOT′ v2) / T1-RLCD**: retomables si (RAM) se traba. `F ≥ 2,34√m` en la ventana
  estrecha (serie `F/m^{2/3}` plana 1,25–1,53, `m ≤ 64`); T1 ⟸ RLCD vía determinante de
  codegrees (sd 0,160). Archivo del MAPA §4octies/§5.
- **★★ LA REDUCCIÓN POR RETENCIÓN — RESTAURADA AL MAPA el 20/08** (estaba viva y FUERA del
  mapa desde el 08/08: la desplazó (RAM) sin entierro; sólo quedó en `historia/`).
  `nota_reduccion_retencion_2026-08-07.md` + `teorema_pendiente_2026-08-07.md`
  *(forma corregida por el GATE del 20/08 — `GATE_paperA_2026-08-20.md`)*:
  **#82 ⟸ un paso `(ρ,θ)` con constantes UNIFORMES y `p > 1`, MÁS el endgame `γ > 0` en
  spread ≤ 1** — DOS hipótesis (la uniformidad es obligatoria: con el existencial adentro
  la hipótesis es vacua — bloqueante confirmado; y sin endgame polinomial la cadena da
  `c·log n`, no #82). Probado como implicación; **NO capeada**. **Medido adversarial
  (certificado)**: retención de un halving `r = 0,70–0,75` a `m = 20–36` — pendiente
  `p ≈ 1,9`, daría `f ≳ n^{0,32}` CON `γ = 2/3`. ⚠ Techo CONDICIONAL `r ≤ 2^{−1+1/(2γ)}`
  (`γ=2/3` ⟹ 0,841; `γ=½` ⟹ sin techo), y el soporte de `γ = 2/3` es DÉBIL (caso duro
  certificado sólo `m ≤ 28` con `F = ⌊m/2⌋`; pendiente adversarial de 3 puntos `0,536` ≈
  `√m`). ⚠ La serie asienta en `¾` (aritmética del borrado), en tensión con `2^{−1/2}`.
  ★ **Conexión nueva (20/08)**: elegir `ρm` vértices que contraigan el spread es un problema
  de SELECCIÓN-DISCREPANCIA — el mismo género (Spencer/steering) del ensamble por bloques; y
  la moneda del repo («bajar `F` cuesta spread») dice que ésta es la coordenada que gobierna.
  **Los dos experimentos decisivos quedaron especificados en la nota §4 y NUNCA se corrieron**
  (retención adversarial a más `m`; `F` adversarial sobre spread 1 a más `m`).
  ★★ **EL PRIMERO SE CORRIÓ EL 20/08 Y SOBREVIVE** (`retencion_paso_2026-08-20.md`): retención
  adversarial `0,750` a `m = 32` Y `m = 36` (serie completa `0,70/0,71/0,75/0,75/0,75` —
  ⚠ asienta en `¾`, la aritmética del borrado, en tensión con `2^{−1/2}`), margen `50 %`
  sobre el umbral; `m=36` **convergido** por resume (cero mejoras en 400 pasos más).
  Salvedades (ampliadas por el gate): sin control de poder formal, `m` chico, `m=32` con
  300 pasos, semilla ÚNICA por tamaño, «650» con prefijo hardcodeado. Y la nota entierra
  las rutas lineales (⚠ alcance corregido: lo enterrado es lo afín EN EL GRADO — random
  garantiza sólo `θ ≤ ρ + o(1)`, exactamente 1 en suaves) ⟹ **el contenido del paso es
  SELECCIÓN CUADRÁTICA** — la familia del steering/(A)/(B).
  ★★★ **Y LOS DOS MECANISMOS ESTÁN MEDIDOS (20/08, con las correcciones del gate)** —
  `seleccion_cuadratica_2026-08-20.md`: **BANDA** (suaves): `θ ≈ β²`, pendiente 2 medida
  **en los dos hosts ADITIVOS** (`0,484/0,495` en `aks`/`dm12`; ⚠ `gnp` NO es diente —
  su `0,496` es fluctuación residual, coincidencia numérica; y la banda p=2 para graphons
  ya estaba PROBADA en `teorema_pendiente` §3.1); **BORRADO DIRIGIDO** (atómicos): halvea
  el gap de medias exacto con retención `¾` ⟹ **el piso `0,75` del recocido es la
  aritmética de este mecanismo**. La fluctuación queda para discrepancia vectorial —
  ⚠ cuyo «Teorema del paso suave» quedó DEGRADADO A ESQUEMA por el gate (dos términos
  `Θ(σ√m)` sin acotar; `p < 2` estricto; reparaciones identificadas en la nota). Fase 1:
  Esquema; Fase 2 = endgame, con el soporte de `γ = 2/3` DÉBIL (ver arriba). Abiertos:
  atómico general (⟸ ventana de densidad), el Esquema del paso suave, `B_spec-defl`.
  ★★ **Y LA VENTANA DE DENSIDAD, MEDIDA (20/08)** — `ventana_densidad_2026-08-20.md`:
  recocido de `min-hom` exacto a densidad fija (`m=64`, poder certificado: `q=½` baja a
  `hom=6` ≈ mínimo Ramsey): curva `6/9/12/17` en `q = 0,5..0,85` — **el adversario afeita
  ~2 aditivos y NO APLANA** (ratio `2,00 ≥ 1,8`, criterios D-1..3 prefijados: pasan).
  Salvedades: cotas superiores de `min-hom`; ventana blanda a `m` chico (densidad `¾` con
  `hom = 2log₂64` entra en clase a este tamaño — la señal fuerte es la FORMA aditiva).
  La dicotomía elemental NO alcanza para el lema (tope `¼log₂s`, declarado): el lema
  afilado = **leer las curvas `K(q)`/GNNW al revés** — empalme con maquinaria de (RAM).
  ⚠⚠ **CORREGIDO 20/08** (`ventana_Kq_alreves_2026-08-20.md`): el K-al-revés se HIZO y
  «era escritura» resultó falso — la curva `K` probada topa en `0,75` ⟹ **vacía para
  `C_R = 2,5`**. Lo Probado: ventana débil vía ES explícito (Liu 2026, `c = 0,01`):
  `q̄₀ ≈ 3,5·10⁻⁴` (constante, cierra lo cualitativo). La ventana FUERTE (`q̄₀ ≈ 0,26–0,43`)
  es **equivalente-en-dificultad a mejorar tasas biased-Ramsey** (barrera ½-vs-2) ⟹ queda
  como HIPÓTESIS de host Medida (curva adversarial), categoría `B_spec-defl`, exógena y
  compartida por los tres consumidores.

## 4. Cerrado — NO REABRIR (línea y dónde está su prueba)

- **Del proyecto viejo**: cruce modular (techo `ρ ≈ 1`) · `N_{≥7} ≥ 31` (método de D–M,
  pide ≫10⁸ testigos) · Fourier L1 sobre `Z₄` (vacío) · lift de Gallai · (H)/`⌊m/2⌋`
  (refutadas con certificado) · dicotomía métrica de T1 · ruta algorítmica (testigos
  genéricos) · **13+2 herramientas clásicas**
  (`nota_structural_intractability_draft_v0.md`, `sintesis_RAM` §7).
- **De (RAM)**: DRC e incremento de densidad (adversario explícito, `ramas_Hfinal`) ·
  cancelación de signos (lema de mismo signo) · pivotes+increment como palanca de techo
  (inclusión en GNNW, `pivotes_increment`) · bancos para subir `δ*` (min-max) · quitar
  gemelos de T1 vía bancos (capea `δ` — T1 sería falso) · matar a Schur (pierde
  `2 ≤ w ≪ log m`) · subir `ℓ/y` (no alcanzable) · Chuffed (no sobrevive a CP-SAT
  paralelo) · re-derivación barata de (TD) (tres rutas → `m^{c−½}`: "δ y la cancelación
  son la misma moneda").
- La mejora de la diagonal de Ramsey **no abre nada** (+17,9 % de holgura en el binding;
  y sube el piso heredado: juega en contra). `delta_star_gamma_2026-08-13.md`.

## 5. Reglas de este archivo

- Sólo lo vigente; se reescribe al cambiar el estado, no se apila narrativa.
- Cada afirmación apunta a la nota donde vive su prueba/medición.
- El estado global es `documentos/estado_2026-08-09.md`; las jornadas van a `historia/`.
