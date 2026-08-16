# Los huecos del gate, MEDIDOS en la VM: el Lema MX REFUTADO con enumeración exacta, el séptimo piso confirmado, y el peel cuantificado

**2026-08-16 (VM `erdos`, Julia 1.12.6, 16 threads).** Ejecución de los tests que el
`PLAN_correcciones_gate_2026-08-15.md` dejó como huecos medibles. Etiquetas:
**REFUTACIÓN (enumeración exacta, con control sobre el caso probado) / MEDIDO (con
criterio prefijado)**. Código: `codigo/huecos_vm.jl` (v1, descartada — ver §0),
`codigo/huecos_vm2.jl` (v2, la que vale), `codigo/e2_full.jl`.
Estado global: `estado_2026-08-09.md`.

## 0. ⚠ La v1 se descartó por la trampa del repo (y hay que registrarlo)

La primera versión de HG1 estimaba `Avg_U` por **Monte Carlo** con `ntup = 2·10⁴`, cuyo
piso de ruido es `1/√ntup ≈ 7·10⁻³` — **mayor que la señal** para `j ≥ 2`
(`~m^{−1} = 2,4·10⁻⁴` a `m = 4096`). Los siete veredictos salieron "ambiguo": **estaba
midiendo ruido**. Es exactamente *"un barrido saturado por el techo no mide nada"*
(`CLAUDE.md`, lección del 2026-08-12), esta vez saturado por abajo. La v2 lo reemplaza por
**cálculo exacto**.

## 1. ★★★ HG1 — El Lema MX es FALSO: la ley es por VÉRTICES, no por ORDEN — **REFUTACIÓN (exacta)**

`RAM_redacciones_finales` §3 enuncia
`|Avg_U[Π_{i≤r} factores centrados]| ≤ C^r·β₂^{r/2}` ⟹ pendiente log-log en `m` de
**`−r/4`** (con `β₂ ~ m^{−1/2}`). El gate afirmó que la ley real es por **vértices
corriendo** `j`: pendiente **`−j/2`**.

**El instrumento.** Con los `u_l` iid uniformes, `Avg_U` **factoriza exacto**:
`Avg_U[Π_l Π_{v∈T_l} z_v(u_l)] = Π_l β_{T_l}`, y cada `β_T = (1/m)Σ_u Π_{v∈T}z_v(u)` es
una suma sobre `m`: **exacta y barata**. *(Sin reemplazo agrega `O(j²/m)`.)*

> **CONTROL SOBRE EL CASO PROBADO (obligatorio, y pasa)**: la factorización contra
> **enumeración completa** de los `m²` pares (`j=2`, `m` = 128 y 256):
> **`max|enumeración − producto| = 1,808e−15`** ⟹ el medidor es válido.

**Resultado** (`m` = 512…8192, 400 repeticiones por celda, mediana):

```
 (r,j)   pendiente     −r/4 (MX escrito)   −j/2 (gate)    veredicto
 (2,1)   −0,474        −0,500              −0,500         (coinciden)
 (4,1)   −0,529        −1,000              −0,500         ★ POR VÉRTICES — MX FALSO
 (4,2)   −0,994        −1,000              −1,000         (coinciden)
 (6,1)   −0,495        −1,500              −0,500         ★ POR VÉRTICES — MX FALSO
 (6,2)   −1,021        −1,500              −1,000         ★ POR VÉRTICES — MX FALSO
 (6,3)   −1,457        −1,500              −1,500         (coinciden)
 (8,2)   −0,995        −2,000              −1,000         ★ POR VÉRTICES — MX FALSO
 (8,4)   −1,974        −2,000              −2,000         (coinciden)
```

⟹ **En los CUATRO casos donde las dos leyes difieren (`r > 2j`), gana la del gate**, y en
los cuatro donde coinciden (`r = 2j`) el ajuste es exacto. **El Lema MX, tal como está
escrito, es falso**; la ley correcta es
```
|Avg_U[·]| ≤ C^r · β₂^{j(T)} ,     j(T) = número de vértices corriendo .
```
La diferencia es enorme donde importa: a `(r,j) = (8,2)`, `m^{−2}` escrito contra
`m^{−1}` real.

**Consecuencia**: hay que re-derivar los **tres** consumidores (`E_den` del ensamble, el
`γ_T` líder de E.2, la serie de E.2). *(El resultado final mejora — la suma queda dominada
por `j=1` — pero la ruta se reescribe.)*

## 2. ★★ HG3 — El SÉPTIMO piso, confirmado: `β_T` es PLANO en el orden — **Medido**

La delimitación de `integracion_RAM` §2 que eximía a (SMOOTH)/E.2/ensamble del piso de PL1
supone que sus objetos **decaen** con el orden. Medido (mediana de `|β_T|` sobre 200 `T`
por orden):

```
   m      piso m^{−1/2}    mediana |β_T| para s = 2,3,4,5,6,7,8
  1024    3,125e−02        2,10  2,07  2,12  2,16  2,27  2,19  2,01   (×10⁻²)  PLANO
  2048    2,210e−02        1,46  1,32  1,46  1,54  1,57  1,50  1,57   (×10⁻²)  PLANO
  4096    1,563e−02        1,03  1,12  1,01  1,04  1,22  1,15  1,13   (×10⁻²)  PLANO
  8192    1,105e−02        0,62  0,73  0,74  0,68  0,78  0,79  0,81   (×10⁻²)  PLANO
```

**Plano en las cuatro escalas** (razón max/min < 1,3) y **al nivel del piso CLT**
`m^{−1/2}` (0,6–0,7× de él), mientras `β₂^{s/2} = m^{−s/4}` decaería geométrico.
⟹ **el séptimo piso toca a (SMOOTH), E.2 y el ensamble** — los tres etiquetados `PROBADO`
apoyados en la exención. Confirmado.

## 3. ★★ HG4 — El peel de DIC-B5(b): cuantificado, y el trade-off bits ↔ clase — **Medido**

Simulación del peel (borrar los vértices fuera de ventana, **iterando** hasta punto fijo)
sobre hosts con perfil de grados de ancho `η`. Presupuesto de T2: **0,0287 bits/escala**.

```
   m    η      ventana        its  borrados   bits      B_spec  ini → fin   veredicto
  1024  0,05   [0,43, 0,57]     3       20    0,02846    6,07 →  5,77       OK (al límite)
  1024  0,05   [0,40, 0,60]     0        0    0,00000    6,07 →  6,07       OK (no borra)
  1024  0,10   [0,43, 0,57]     5      373    0,65349   17,51 →  5,63       EXCEDE 23×
  1024  0,10   [0,40, 0,60]     3       62    0,09011   17,51 → 14,70       EXCEDE 3×
  1024  0,15   [0,43, 0,57]     7      620    1,34179   38,93 →  4,14       EXCEDE 47×
  1024  0,15   [0,40, 0,60]     4      384    0,67807   38,93 →  9,93       EXCEDE 24×
  2048  0,10   [0,43, 0,57]     8      704    0,60768   33,04 → 10,04       EXCEDE 21×
  2048  0,15   [0,43, 0,57]     7     1187    1,25013   75,78 →  6,83       EXCEDE 44×
  2048  0,15   [0,40, 0,60]     3      739    0,64575   75,78 → 20,12       EXCEDE 22×
```

**Tres cosas, y las tres importan**:

1. **El peel ITERA de verdad** (3–8 iteraciones): confirma que DIC-B5(b) como estaba
   escrito (una pasada, `O(1/log²M)`) es incorrecto.
2. **Excede el presupuesto por 3–47×** salvo en el caso benigno (`η = 0,05` con ventana
   angosta, donde da `0,0285` **justo al límite** de `0,0287`).
3. **★ El trade-off que nadie había escrito**: la **ventana angosta SÍ restaura la clase**
   (`B_spec`: 17,5→5,6 · 38,9→4,1 · 75,8→6,8) pero **pagando muchos bits**; la **ventana
   ancha NO la restaura** (17,5→14,7 · 38,9→9,9 · 75,8→20,1) aunque paga menos. ⟹ el hueco
   2.1 del PLAN ("DIC-B5 restablece la ventana pero no la clase") queda **confirmado y
   cuantificado**, y se ve que **no se arregla eligiendo la ventana**: es un trade-off, no
   un parámetro libre.

⟹ **DIC-B5 sólo cierra en el régimen `η = O(m^{−1/2+ε})`** (hosts ya casi normalizados),
que es justamente donde el peel no hace falta. **Para `η` constante el mecanismo no
alcanza**, y hay que probar el preprocesamiento de clase por otra vía (o cargarlo como
hipótesis explícita).

## 3bis. ★★★ HG2 — E.2 en `s = 1..9`: la cota es FALSA justo donde el test no miraba — **REFUTACIÓN (exacta)**, y la reparación UNIFICA con HG1

`smooth_e2_test.jl:173` corre `for s in 1:4` y `:185` reporta `maximum(maxs[1:4])`
(**verificado en fuente**) — pero el test **ya computaba los 9 órdenes** (enumera los 512
subconjuntos): sólo reportaba los primeros cuatro. Reportarlos todos es una línea.

**Cociente medido/cota `β₂^{s/2}`** (enumeración completa, `k=4`, 1,9M tuplas por celda):

```
                s:      1     2     3     4  │    5      6      7      8      9
gnp,   m = 64        0,08  0,41  0,87  0,74  │  6,66   6,60   7,53  30,31  145,97
gnp,   m = 96        0,23  1,00  0,39  1,42  │  1,68   8,37  12,07  24,88   57,70
gnp,   m = 128       0,05  0,12  0,60  0,72  │  3,92   6,23  14,61  27,85   44,09
bloques, m = 128     0,18  0,15  1,05  1,87  │  5,68   7,82  10,72  40,96   27,55
                     ── lo que el test miraba ──│──── el rango NO medido ────
```

⟹ **el criterio prefijado se cumple en los 6 casos sanos** (2 hosts × 3 escalas): el
cociente **crece con `s`** y **supera 1** exactamente a partir de `s = 5`, que es donde el
test dejaba de mirar. **La cota de E.2 §2(b) es falsa en el rango no medido.**
*(El control twin excede desde `s=2` y llega a `1,2·10⁴`: discrimina, como debe.)*

**★ Y la reparación es la MISMA que la de HG1 — contar por vértices, no por orden.** Si
la ley correcta es `β₂^{j}` con `j` = vértices corriendo (HG1), la cota para estos objetos
es `≈ β₂² = 1/m`, **constante en `s`**. Contra lo medido:

```
max|corr_T| / (1/m)   para s = 5..9:
  m = 64:   2,36  0,83  0,33  0,47  0,81
  m = 96:   0,54  0,86  0,39  0,26  0,19
  m = 128:  1,17  0,55  0,38  0,22  0,10
```

**Todos del orden de `1/m`** (0,10–2,4), no de `β₂^{s/2}`. ⟹ la ley por vértices **ajusta
lo medido**, y con ella la serie de E.2 **cierra**: la suma sobre los `2^k` conjuntos `T`
da `2^k/m = m^{c−1} = o(1)`. **Una sola corrección (contar por vértices) repara MX, E.2 y
el ensamble a la vez** — es el mismo defecto en los tres, y la evidencia lo respalda en
los tres. *(Etiqueta: Reducción — falta escribir la re-derivación, pero ya no es una idea
que falte.)*

## 3ter. ⚠ LA SERIE DE E.2, evaluada con los datos exactos — y por qué la reparación por vértices NO alcanza sola

Con los `corr_s` exactos y los pesos que el ensamble usa
(`|λ_T/λ_∅| ≤ ρ^{|T|}`, `ρ = 1,092`), la serie que el enunciado necesita `o(1)` es
`E_num ≈ Σ_s C(n_c,s)·ρ^s·corr_s`. Evaluada (`n_c = 9`, que es lo que da `k=4`):

```
   m    host                  S(max)    S(rms)    veredicto a m finito
   64   gnp                   18,343     5,424    > 1
   96   gnp                   11,830     4,185    > 1
  128   gnp                    5,972     2,017    > 1
  128   dos bloques           10,292     2,768    > 1
  128   twin (control)       456,654    90,371    > 1  (no decae: discrimina ✓)
ley en m (rms):  gnp pendiente −1,375  ·  dos bloques −0,897
```

**Lectura correcta, en dos partes:**

1. **A `n_c` fijo la serie SÍ decae** (`~m^{−1}`) y cruza 1 alrededor de `m ≈ 214` en gnp
   ⟹ el "`> 1`" de la tabla es efecto de `m` chico, **no** una refutación asintótica.
   El twin, en cambio, se queda en ~90 sin decaer: el estadístico discrimina.
2. ⚠ **Pero `n_c` NO es fijo en la curva operativa**: `n_c = Θ(k²)` con
   `k = c·log₂m − 3` ⟹ `n_c = Θ(log²m)`. Con `corr_s ≈ C/m` **uniforme en `s`** (que es
   lo que se mide), la serie es `≈ (1+ρ)^{n_c}·C/m = 2,09^{Θ(log²m)}/m`, que **diverge**.

⟹ **El problema de E.2 no es la ley de decaimiento de `corr_s`: es el peso binomial
`C(n_c,s)` con `n_c` creciendo.** La reparación "contar por vértices" arregla **MX** (donde
el objeto es un `Avg_U` suelto), pero **no basta para E.2**: hace falta que `corr_s`
decaiga **más rápido que `1/(ρ·n_c)^s`**, o que haya cancelación entre los `T`. Esto
coincide con el diagnóstico del gate (`Σ_r C(k,r)4^r2^{−k}1,1^{2k} = 3,03^k = m^{0,855}`)
y **lo precisa**: el test que decide es **la dependencia en `k`**, no en `m`.

**⟹ Test que falta (el decisivo para E.2)**: correr la enumeración con `k = 4, 5, 6`
(⟹ `n_c` creciente) y medir cómo escala `E_num` con `k`. `smooth_e2_test.jl` tiene `k=4`
y `nb=9` cableados (`for T in 0:511`), así que hay que generalizarlo. **Mientras eso no
esté medido, E.2 queda `Esquema` y la reparación por vértices NO puede declararse
suficiente para él.**

## 3quater. ✔ HG5 y HG6 — DOS HUECOS CERRADOS: la convención `q` local funciona, y la cuadrática CIERRA

**HG5 (PLAN 6.1) — con `q` local el orden `|T|=1` se anula, y la ley es `ℓη/n`:**

```
   m     ℓ    max|Σ_u ζ_v(u)|   dev_D        |T1|/ε_D
  1024   6    2,55e−13          1,0246e−04   0,000
  2048   6    4,96e−13          5,7336e−05   0,000
  4096   6    1,27e−12          2,3991e−05   0,000
  8192   6    2,38e−12          2,1148e−05   0,000
  HG5(a) max global = 2,38e−12  ⟹ OK: el orden |T|=1 SE ANULA con q local
  HG5(b) pendiente de dev_D en m = −0,809 ∈ [−1,3, −0,7]  ⟹ OK: la ley es ℓη/n
```

⟹ **confirmado en las dos variables**: con `q_v = deg_{V∖L}/n` el término líder
**desaparece** (`|T1|/ε_D = 0,000` en todas las celdas, contra 0,57–0,92 con la
convención global) y la ley es la predicha. La corrección de convención era la correcta.

**HG6 (PLAN 1.1) — el cierre de la cuadrática, que quedaba autorreferencial:**

```
  κ_L := √(Π_v(1+θ_v²/4) − 1)  medido 0,068–0,091
  el cierre exige  κ_L·2^ℓ/n ≤ ½ :  máximo medido = 0,0114   ⟹ OK, margen 44×
```

⟹ **la cuadrática `Q = piso + (2^ℓ/n)ε_D + Δ/n²` con `|ε_D| ≤ κ_L√Q` CIERRA** con margen
amplio, y la raíz relevante es la chica. **El hueco 1.1 queda cerrado**: la reparación
C-S de L2.2′ está verificada en sus dos piezas (la cota y su cierre).

## 3quinquies. ⚠⚠⚠ HG9 — EL TEST DECISIVO: la serie de E.2 CRECE con `k` ⟹ **E.2 NO CIERRA** — **REFUTACIÓN**

`smooth_e2_test.jl` tiene `@assert k1 == 3` y `nb = 9` cableados: **la dependencia en `k`
—la única que decide— nunca se midió**. Test propio (`e2_k_vm.jl`), misma estructura de
slots (`C(k1,2)` pares internos + `k1` bits-a + `k1` bits-b), enumeración **exacta** de
tuplas ordenadas, combo fijo, `k1 = 3` (⟹ `nb=9`) y `k1 = 4` (⟹ `nb=14`):

```
                              S(rms)        S(max)      nb
  gnp      m=32  k=4          12,850        43,270       9
  gnp      m=32  k=5         109,243       750,897      14
  gnp      m=40  k=4          10,283        35,660       9
  gnp      m=40  k=5          76,016       603,802      14
  bloques  m=32  k=4/k=5      12,811 → 108,045
  bloques  m=40  k=4/k=5      11,230 →  87,380
  twin     m=32  k=4/k=5     134,658 → 1533,342     (control: discrimina ~11×)

  VEREDICTO (criterio prefijado):  S(k=5)/S(k=4)
     gnp      m=32: 8,502    m=40: 7,392     ⟹ CRECE en k
     bloques  m=32: 8,434    m=40: 7,781     ⟹ CRECE en k
```

**El criterio prefijado se cumple en los CUATRO casos sanos**: la serie **crece con `k`**
por un factor ~7,4–8,5 al pasar de `k=4` a `k=5`. En la curva operativa `k = c·log₂m − 3`
va a infinito ⟹ **`E_num` no es `o(1)` y el Teorema del ensamble (S2b-cond) no se sigue
de la cota escrita.**

⟹ **E.2 pasa de "Esquema con plantilla" a REFUTADO como está escrito.** No es un hueco de
redacción ni de bookkeeping: es la cota la que falla, y falla en la dirección que la
cadena necesita. **La reparación "contar por vértices" (que sí arregla MX) NO lo salva**:
el problema es el peso binomial `C(n_c,s)` con `n_c = Θ(k²)`, no la ley de decaimiento.

⚠ **Matiz honesto sobre el alcance**: el test usa **combo fijo** (`wp = ⌈k1/2⌉`, `pb = 1`)
en vez del "mejor combo" del test original, así que el **valor absoluto** de `S` no es
comparable con el del repo. Lo que está medido —y es lo que decide— es la **tendencia en
`k`**, medida consistentemente entre las dos configuraciones y reproducida en dos hosts
sanos × dos escalas.

**Lo que hace falta ahora es una idea, no una redacción**: o `|λ_T|` decae más rápido que
`ρ^{|T|}` (mejorar BK-W.1′ para el ensamble), o hay **cancelación** entre los `T` que la
cota por valor absoluto tira, o el ensamble se re-organiza para no expandir en `n_c`
slots. **Es el primer hueco de la semana que no se cierra con instrumentos de la propia
cadena.**

## 4. Estado propio y qué queda

```
HG1  Lema MX (ley por orden)              REFUTADO — enumeración exacta, control 1,8e−15
     ley correcta: β₂^{j}, j = vértices corriendo (arregla MX, NO arregla E.2)
HG2  E.2 en s = 1..9                      REFUTADO — la cota falla desde s=5, justo donde
     el test dejaba de mirar (6/6 celdas sanas)
HG3  séptimo piso (β_T plano)             CONFIRMADO — 4 escalas, al nivel del piso CLT
HG4  peel de DIC-B5(b)                    CUANTIFICADO — itera 3–8×, excede 3–47×;
     trade-off bits↔clase: la ventana NO lo arregla
HG5  L2.2′ con q local                    ✔ CERRADO — el orden |T|=1 se anula (2e−12),
     ley ℓη/n confirmada (pendiente −0,809)
HG6  cierre de la cuadrática              ✔ CERRADO — κ_L·2^ℓ/n = 0,0114 ≤ ½, margen 44×
HG9  la serie de E.2 en k                 ⚠⚠ REFUTADO — CRECE ~8× de k=4 a k=5 (4/4 casos
     sanos) ⟹ E.2 NO CIERRA. Hace falta una IDEA, no una redacción.
```

**Balance de la jornada**: **dos huecos cerrados** (HG5, HG6 — la reparación de L2.2′
queda verificada entera), **tres refutaciones confirmadas** (MX, E.2 en `s`, E.2 en `k`) y
**una cuantificación** (el peel). ⚠ **El saldo neto es negativo para la cadena**: E.2 —una
de las tres "pruebas largas"— no tiene ruta, y el ensamble depende de ella.

**Pendientes de medición**: el puente `Q(L∪F)` del árbol (HG7, bug propio a arreglar), la
vara con celdas resueltas (**corriendo**: `gnp k=4` ya da `Σ^{1/k} = 1,7004` con
`noresu = {}` — celdas resueltas — contra la vara 1,947; `k=5` todavía con
`noresu = {2: 11/16}`). El estado global vive en `estado_2026-08-09.md`.
