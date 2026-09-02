# El test adversarial de la DICOTOMIA de (RAM): un recocido sobre HOSTS contra la vara, con las restricciones de la rama de conteo

> **Qué es esto (01/09/2026).** El experimento que el repo nunca hizo. Toda la vara cuelga
> de una implicación sobre hosts ARBITRARIOS —«alineación del signo sobre los cores
> compatibles ⟹ sesgo `(H_w)` abundante ⟹ boost» (`TD_cierre` §4, PENDIENTE desde el
> 09/08)— y ningún host medido hasta hoy la testeó: gnp/spread son hosts sin alineación,
> twin/cross tienen sesgos grandes por construcción (prueban el INSTRUMENTO, no la
> dicotomía). Acá se busca activamente, por recocido, un host **en clase, casi-regular, sin
> casi-gemelos y con perfil de sesgos XOR a nivel gnp** que maximice la alineación.
>
> Etiquetas: **Diagnóstico (§0–§1) / Diseño con criterios prefijados (§2–§3) / Medido
> (§4) / Lectura (§5)**. Código: `codigo/vara_adversario_host.jl` (Julia, sin paquetes),
> validado a tolerancia 0 contra `vara_1r_host.py` (`codigo/vara_adv_validar.py`, 16/16);
> verificación independiente de ganadores: `codigo/vara_adv_perfil_py.py` (CP-SAT + numpy).
> Datos: `codigo/resultados_funsearch/adv_dicotomia/`.

---

## 0. Diagnóstico: dónde está la pared (01/09)

**La pared es un solo lema, el mismo desde el 09/08.** `TD_cierre` §4 lo enunció: si una
fracción `≥ m^{−2δ}` de celdas `(J₀,τ)` tiene el signo casi constante sobre los cores
compatibles, hay que convertir eso en un sesgo `(H_w)` del host vía un **lema de
conectividad de 2-swaps sobre la familia compatible de un host FIJO**. Ese lema «no está
escrito» desde entonces. Cambió de nombre cinco veces —(1r), (1r′), término (3), «ventana ⊥
carácter», (3b)— y no cambió de contenido.

**Lo que sí avanzó (23/08–27/08) está todo del otro lado.** T-ens, n1, n2, n3, fibras,
SW-1, SW-2, SW-2w, Ruta A, Ruta B, mini-pinneo: teoremas sobre el **ensemble aleatorio** de
grafos ventana. `vara_1r_eta` §2 lo dice exacto: el ensemble responde «usando la invariancia
por relabeling de `N(d)` — que el host **no tiene**. Eso, y sólo eso, es lo que falta».
Cada herramienta que prueba cosas (MW, switching, colapso Krawtchouk) necesita que el grafo
sea aleatorio; el teorema es sobre un grafo arbitrario. La torre sube por el lado donde hay
escalera.

**Y el puente típico es más angosto de lo que parece.** El Lema (1r-indep) vale «en
cualquier modelo de aristas independientes»: (n3) y sus hijos prueban la vara para hosts
tipo `G(m,q)`. T2 no necesita ese caso como teorema separado —la dicotomía cubre todos los
hosts— y para los aleatorios la vara está medida con margen enorme (tasa 0,52–0,66 contra
0,94). Se pulió el único caso que nunca estuvo en riesgo.

**La dicotomía nunca fue testeada, y el twin dice algo incómodo.** Un blow-up 2× tiene
`m/2` pares gemelos entre `C(m,2)`: la fracción de pares con sesgo `(H_2)` grande es `1/m`,
y para `j`-tuplas `≈ m^{−j/2}`. El layer-cake dispara con fracción `> m^{−C_cake}`,
`C_cake ≈ 0,5`: **no dispara**. Sin embargo el twin SUPERA la vara en `k = 4, 5, 6`
(`vara_2026-08-16`). Lo rescata que los gemelos van por otra rama ((H1) en T1, bancos en
T2). ⟹ la implicación «alineación ⟹ sesgo `(H_w)` abundante» es **falsa en general**; lo que
hay que probar es la restringida: *sin casi-gemelos y con sesgos raros, la alineación está
controlada*. Ésa es la pregunta que este test ataca.

**Lectura estructural del flanco (mía, Abierto).** Las estructuras que actúan por las filas
ancla están cubiertas por la contabilidad: tocar una fracción `m^{−0,04}` de los `J₀` de
tamaño `log m` exige `j`-tuplas abundantes, y abundancia de tuplas ES sesgo `(H_j)`
abundante. El flanco descubierto es la correlación creada del lado de `R`: grados internos
de `G[R]` ligados a los conteos `|N(u)∩J₀|`. Eso es estructura algebraica (Cayley/bilineal:
`deg_F(u) mod 2 = B(u, ΣF)`). Los hosts algebraicos EXACTOS son regulares o tienen
subespacios isótropos (fuera de clase); los aproximadamente algebraicos en clase son el
adversario de (RANK-R) / rama B. **El término (3) y la rama B son el mismo flanco.**

## 1. Qué se testea, exactamente

El objeto (1r′) con el `η` real (Lema η±), medido como en `vara_1r_host.py`: para una celda
`(a, b, J₀)`, `|J₀| = w` par, `T(τ) = Σ_{F compatible ⊇ J₀} η_F·(−1)^{Σ_{i∈J₀} deg_F(i)}`,
`#F` = número de cores compatibles. El consumidor real de la vara es
`Λ_w = Σ den²s²/Σ den²` (C-S, `TD_cierre` §3.1), así que el objetivo del recocido es la forma
**den²-ponderada y CORREGIDA POR PISO**:

```
        lam  =  Σ_{celda,τ} (T² − #F)  /  Σ_{celda,τ} #F²  ,       tasa_lam = lam^{1/(2(k−w))}
```

(bajo el nulo de signos `E[T²] = #F`, así que `lam` tiene media 0 en un host sin
alineación; la razón cruda `ratio_agg = Σ|T|/(4Σ#F)` de `vara_1r_host` se reporta también).
`k = 6`, `w = 2`, el instrumento del repo.

## 2. El adversario y sus restricciones (las de la rama de conteo, RELATIVAS a gnp)

Recocido simulado sobre la matriz de adyacencia (movimiento: flip de una arista), objetivo
`lam` sobre un **panel fijo** de `P` celdas, con rechazo duro de todo movimiento que viole:

```
(R1) en clase           hom(G) ≤ hom_gnp_med + 1         (ω, α exactos por B&B bitset;
                                                          los ganadores van a CP-SAT)
(R2) sesgos XOR raros   para j = 1..5, sobre TODOS los J con |J| = j:
                          q99_j(G) ≤ 1,15·q99_j(gnp)   y   max_j(G) ≤ 1,25·max_j(gnp)
                        con sesgo_J = |Σ_u (−1)^{Σ_{i∈J} A_ui}|/m.  j=1 es casi-regularidad;
                        j=2 incluye casi-gemelos (más estricto que (H1), que es de UN lado:
                        el adversario tiene MENOS lugar, no más).
(R3) cores gnp-like     Σ#F(panel) ≥ 0,5·Σ#F_gnp   (un host sin cores no viola la vara:
                                                    falla M1/M2, otra rama)
```

Los niveles gnp son medianas sobre 20 hosts `G(m,½)` al mismo `m`, con el mismo panel.
**Control de poder**: la misma SA sin restricciones (`poder`). **Tercera familia semilla**:
Cayley cuadrático sobre `F₂^5` (`A_uv = Q(u⊕v)`, `Q = x₁x₂+x₃x₄+x₅`), perturbado con
`ε = 0,1` para romper la regularidad (`cayley`). Presupuesto **normalizado por el espacio de
búsqueda**: pasos `= 8·C(m,2)` (6 a `m = 48`). Guardado incremental cada 500 pasos.

⚠ **Los umbrales absolutos de la dicotomía (`m^{−C}`, `t_boost`) no significan nada a
`m ≤ 48`** (trampa del `m` chico: los sesgos gnp son `≈ 1/√m ≈ 0,15–0,2 > t_boost`). Por eso
TODO es relativo a gnp al mismo `m`, y la lectura es por ESCALADO en `m`, nunca por
constante.

## 3. Criterios, fijados ANTES de correr (docstring del script)

```
(A-0) port validado contra vara_1r_host.py, tolerancia 0, ≥ 2 hosts × 8 celdas.
(A-1) PODER: poder_oos(m) − med_gnp(m) ≥ 0,10. Si no, nada se lee.
(A-2) RESULTADO: gain(m) := tasa_lam_adv OUT-OF-SAMPLE (panel fresco que la SA nunca
      vio) − max_gnp(m).
        gain ≥ 0,05 en ≥ 2 m y no decreciente en m  ⟹ el adversario infla SIN sesgos:
                                                       la dicotomía está en problemas
        gain ≤ 0,03 en todos los m, o decreciente     ⟹ evidencia A FAVOR
        intermedio                                    ⟹ se declara así
(A-3) estratificar por m (28, 32, 40, 48); nunca poolear.
(A-4) ganadores: certificar_clase.py (CP-SAT) + perfil recomputado en Python ANTES de leer.
(A-5) Cayley perturbado: se reporta contra gnp con las mismas restricciones.
(A-6) trampa del panel: el número citable es SIEMPRE el out-of-sample.
```

## 4. Lo medido

### 4.0 (A-0): port validado — 16/16 celdas, `T` por `τ` y `#F` idénticos, tolerancia 0.

### 4.1 ⚠ v1 (panel de 16 celdas): la trampa (A-6) a plena potencia — ARCHIVADA

Con `P = 16`, a `m = 28` el objetivo sobre el panel saturó a `lam ≈ 0,95`
(`tasa_lam ≈ 0,99`) en 1000–2000 pasos, **en adv y en poder por igual**, mientras el
out-of-sample quedó en `0,63–0,73` (gnp: `0,60–0,68`). Mecanismo visible en el log:
`Σ#F` del panel cae de 2592 a ~1100 — el adversario alinea **matando los cores de paridad
equivocada** de las 16 celdas, hasta el piso de (R3). Con 16 celdas eso es sobreajuste puro
(la vara pide alinear una fracción `m^{−0,04}` de TODAS las celdas, o sea casi todas). ⟹
matado a los 2500 pasos y relanzado con `P = 96` (`v1_panel16/`). Se registra porque
muestra el mecanismo local del adversario y porque calibra el ruido OOS.

### 4.1bis ⚠ v2 (panel FIJO de 96 celdas): el sobreajuste persiste a `m = 28`, y el poder colapsa cores — ARCHIVADA

Con `P = 96` fijo (misma SA, caps 1,15/1,25), `m = 28`, 3024 pasos: panel `lam = 0,47`
(`tasa_lam 0,91`) contra OOS `0,675` — el gap panel/OOS se achicó (0,99→0,91 en panel) pero
el OOS **no se movió** (0,67–0,71 en las tres seeds y en v1): lo que la SA gana sobre el
panel no transfiere. El control `poder` a `m = 28` llegó a OOS `0,90` **matando los cores**
(`Σ#F` OOS = 219 sobre 96 celdas, ≈ 2 por celda, `hom = 9`, fuera de clase): con dos cores
por celda la «alineación» es la del piso (`C4b` de `TD_cierre`), no la de la vara. A
`m = 32, 40, 48` los adv restringidos quedaron en OOS `0,61–0,63` = nivel gnp hasta donde
corrieron (500–1500 pasos); `poder` a `m = 32` subió a `0,71` con `hom = 9` y `Σ#F` a un
cuarto. Matada a los ~1500 pasos (la máquina se quedó sin memoria con v2+v3) y reemplazada
por la **v3 con remuestreo**: panel FRESCO por paso, actual y candidato evaluados sobre las
mismas celdas (números aleatorios comunes) ⟹ no hay celdas fijas que sobreajustar; el
número citable es el OOS del **estado final**, sin selección. Caps relativos subidos a
`1,34/1,5` porque con `1,15/1,25` pasaban sólo 11–18 de los 20 gnp sus PROPIOS caps y las
semillas arrancaban violando (`q99_1`). Logs: `adv_dicotomia/*.log` (v2), `v1_panel16/`.

### 4.2 Baselines gnp (panel 96 / 64 a m=48, 20 hosts por m, OOS) — el nivel que hay que superar

```
  m   hom_med   Σ#F_med   tasa_lam OOS  min / med / max     tasa_agg med
 28      6        4083         0,600 / 0,628 / 0,673           0,646
 32      7        7610         0,611 / 0,630 / 0,646           0,630
 40      7       22234         0,607 / 0,616 / 0,638           0,607
 48      8       35178         0,600 / 0,615 / 0,626           0,600
```

Plano en `m` (0,615–0,630), consistente con el `0,58–0,66` de `vara_1r_host` y con el
`s_∞ ≈ 0,576` del modelo de cero parámetros. La dispersión entre hosts gnp es `±0,02–0,03`:
ése es el ruido del instrumento a 96 celdas.

### 4.3 v3 (remuestreo, caps 1,34/1,5, 8 pasos/arista): el adversario ENCUENTRA algo a m=28 — y es la DENSIDAD

`tasa_lam` OOS del estado final, `gain = OOS − max_gnp(m)`:

```
  m   corrida        hom  Σ#F   tasa_lam  gain      m   corrida        hom  Σ#F    tasa_lam  gain
 28   adv s1          7   2165   0,729   +0,056    32   adv s1          7   3783    0,682   +0,036
 28   adv s2          7   2289   0,734   +0,061    32   adv s2          8   3390    0,699   +0,053
 28   adv s3          7   2875   0,691   +0,018    32   adv s3          8   3926    0,666   +0,020
 28   poder s1        8   1730   0,672   −0,001    32   cayley s1       6  14265    0,650   +0,003
                                                   32   poder s1        8   4118    0,726   +0,079
                                                   32   poder s2        9   4387    0,731   +0,084
```

- **(A-4) certificación**: los cuatro ganadores adv (`m28 s1,s2`; `m32 s1,s2`) están **en
  clase por CP-SAT** (hom 7, 7, 7, 8; UNSAT en las dos direcciones al cap+1) y **pasan el
  perfil XOR recomputado en Python** (`vara_adv_perfil_py.py`), órdenes 1–5.
- **(A-1) poder**: FALLA a `m = 28` (−0,001) y queda corto a `m = 32` (+0,08 < 0,10). Con
  remuestreo el gradiente es ruidoso y la SA sin restricciones no explota la palanca de
  matar cores (que en v2 la llevó a 0,90). ⟹ por criterio prefijado, a `m = 28` **no se
  lee**; a `m = 32` se lee con reserva.
- ★ **Y lo que el adversario encontró es DENSIDAD, no estructura.** Anatomía de los
  ganadores a `m = 28` (`numpy`): grado mediano **15–17** contra 13–14 en gnp; triángulos
  **692–761** contra 400–460; pares de 4-ciclos 15–17k contra 7–9k; `λ₂` y sesgos `(H_2)`
  al nivel gnp. El cap de orden 1 (`|m−2deg|/m ≤ 1,34·q99_gnp = 0,57`) deja pasar un
  **corrimiento global de densidad a `p ≈ 0,6`**. Y el control directo lo confirma —
  `G(m,p)` puro, sin optimizar, 4 seeds por punto, OOS 96 celdas:

```
        p = 0,50            p = 0,55            p = 0,60
 m=28   0,628–0,655         0,625–0,646         0,631–0,691
 m=32   0,619–0,635         0,630–0,642         0,635–0,703
```

  **La alineación crece con la densidad**, y `G(m,0,6)` solo ya cubre casi toda la
  ganancia (0,70 contra 0,73). ⚠ Pero `p = 0,6` está **fuera del rango del teorema**: post-AKS
  el host tiene `q ∈ [½, 0,544]` (Lema COMP + rango útil, `TD_cierre` §1.1), y el término
  coherente `(1−2q)^{|J'|}` es exactamente el que la cadena ya paga (`≤ 0,088`). ⟹ la v3 no
  refuta nada: encontró la palanca que el enunciado ya excluye, y muestra que el instrumento
  la VE (útil como control positivo: la alineación responde a `1−2q` como la cadena predice).
- Σ#F cae al piso de (R3) en todos los adv (≈ ½ del gnp): el adversario también poda cores.
- Cayley perturbado: arranca violando `q99_2` (su codegrado es estructurado), la SA lo
  repara y termina en gnp-nivel (0,650) con **el doble de cores** que gnp (14265). Sin señal.

⟹ **v5** (corriendo): (R0) densidad `|p − ½| ≤ 0,044` en adv **y** en poder, panel 192 por
paso y 30 pasos/arista a `m = 28, 32` (potencia), 8 y 6 pasos/arista a `m = 40, 48`.

### 4.4 v5 (con (R0) densidad; panel 192, 30 pasos/arista a m=28,32)

**m = 28 (cerrado, 11340 pasos):**

```
 corrida      hom  dens   Σ#F   tasa_lam OOS   gain    (H2) max  frac|H2|>0,4  deg sd
 gnp (20)      6   0,50   4083   0,600/0,628/0,673       0,43–0,57   0,03–0,06    2,0–3,3
 adv s1        7   0,484  3024   0,761         +0,088    +0,857      0,175        3,49
 adv s2        7   0,511  2643   0,860         +0,188    +0,786      0,130        4,48
 adv s3        7   0,540  2119   0,785         +0,112    +0,643      0,090        3,95
 poder s1     14   0,534  2828   0,998         +0,326    (sin caps salvo densidad)
 poder s2     15   0,50   4816   0,999         +0,327
```

- **(A-1) poder: CUMPLE** con margen (+0,33): con la densidad fijada y todo lo demás libre
  la SA llega a alineación casi total, a costa de `hom = 14–15` (fuera de clase por
  lejos: es la estructura de books/gemelos que la rama boost consume). El instrumento tiene
  poder.
- **(A-4)**: `s2` y `s3` **certificados en clase por CP-SAT** (hom 7, UNSAT al 8 en las dos
  direcciones) y **pasan el perfil XOR independiente** en órdenes 1–5.
- **(A-2) a `m = 28`: gain +0,09 / +0,19 / +0,11 en 3/3 seeds.** El adversario restringido
  infla la alineación con densidad en rango, en clase, y con `Σ#F` a ½–¾ del gnp.
- ★ **Qué hizo (anatomía):** empujó el **codegrado hasta los caps**. Pares con sesgo `(H_2)`
  de `+0,79` y `+0,86` (agreement de 26/28 coordenadas: **casi-gemelos**), y la fracción de
  pares con `|H_2| > 0,4` sube de 0,03–0,06 (gnp) a **0,09–0,175**; la dispersión de grados
  sube (sd 3,5–4,5 contra 2–3,3). Densidad, triángulos, `λ₂`, rango `F₂`: gnp-nivel. ⟹ **el
  mecanismo es exactamente el de la rama boost/(H1): casi-gemelos y masa de codegrado.**
- ⚠ **Y por qué a `m = 28` eso pasa los caps: trampa del `m` chico, en su forma cuantitativa.**
  Los caps son relativos a la fluctuación gnp, que a `m = 28` es `1/√28 ≈ 0,19` por par ⟹
  `q99_gnp(2) = 0,50` y el cap `1,34×` deja pasar `0,64` en el percentil 99, y `1,5× max`
  deja pasar `0,86`. En el enunciado: (H1) pide agreement `≤ 0,91` (así que `0,86` está
  PERMITIDO por (H1) tal como está escrita), y el layer-cake dispara con fracción
  `> m^{−C_cake} ≈ 28^{−0,5} = 0,19` de pares con sesgo `≥ t` — la fracción medida es
  `0,13–0,175`: **justo por debajo**. ⟹ a `m = 28` el adversario vive en la rendija entre
  (H1) y el layer-cake, que a `m` chico es ancha porque las constantes son asintóticas. **La
  pregunta es si la rendija se cierra al crecer `m`**: eso es (A-3), y lo deciden `m = 32,
  40, 48` a presupuesto comparable.

**m = 32 (cerrado, 14880 pasos = 30/arista), 40 (6240 = 8/arista), 48 (16920 = 15/arista):**

```
  m   corrida      hom  Σ#F     tasa_lam  gain          m   corrida      hom  Σ#F    tasa_lam  gain
 32   adv s1        8   6323    0,675    +0,029        40   adv s1        8   17307  0,630   −0,008
 32   adv s2        7   6175    0,699    +0,053        40   adv s2        8   22545  0,627   −0,010
 32   adv s3        8   5159    0,727    +0,080        40   adv s3        8   14071  0,618   −0,019
 32   poder s1     14   2718    0,999    +0,353        40   poder s1      8   15050  0,628   −0,010  ⚠ SIN PODER
                                                       48   adv s1        8   38660  0,602   −0,024
                                                       48   adv s2        8   33345  0,632   +0,005
                                                       48   poder s1      8   33619  0,600   −0,026  ⚠ SIN PODER
```

- `m = 32`: (A-1) cumple (+0,35, `hom = 14`); ganadores `s2, s3` **certificados** (CP-SAT hom 7,
  8; perfil independiente OK). **gain +0,03 / +0,05 / +0,08: la mitad que a `m = 28`** al
  mismo presupuesto por arista. Anatomía: `(H_2)` max `0,62–0,69`, `frac|H_2|>0,4 =
  0,03–0,08` (gnp 0,01), deg sd `3,9–4,6` (gnp 2,3).
- `m = 40, 48`: **el poder no despegó** (8 y 15 pasos/arista) ⟹ por (A-1) **no se leen**.
  ★ Por qué: las trayectorias muestran que la SA despega **tarde y de golpe** — poder
  `m = 28` pasa de 0,64 a 0,995 entre los pasos 8000 y 9500 (de 11340), poder `m = 32` de
  0,64 a 0,999 entre 12000 y 14500 (de 14880); los adv igual (m28 s2: 0,66 → 0,86 en los
  últimos 2500 pasos). El despegue es cuando la temperatura baja a `T ≈ 10⁻³`: con
  `T₀ = 0,01` la primera mitad es paseo al azar. ⟹ el presupuesto por arista no es
  cosmético, y `m = 36, 40, 48` van a 30/arista (**v6**, corriendo).

### 4.5 ★ Anatomía POR CELDA del ganador (`vara_adv_celdas.py`, 400 celdas al azar, `#F ≥ 5`)

Cruzando `s = |T|/#F` por celda con (i) el máximo sesgo `(H_2)` firmado entre pares de
`J₀∪{a,b}` (casi-gemelos LOCALES), (ii) `x_bias = |1−2|supp x|/m|` con `x = ⊕_{J₀} filas`
(el carácter de la celda: rama (1) de la tricotomía), (iii) la desviación de grado en la celda:

```
                      celdas  lam     tasa_lam   rho(s,cod_max)  rho(s,x_bias)  rho(s,deg_dev)
 adv_m28_s2             166   0,295    0,859        +0,19           +0,04          −0,11
   cod_max bajo (≤0,36)  64   0,248                 ← las celdas SIN casi-gemelos locales
   cod_max medio         59   0,296                    tienen tasa 0,84: la alineación
   cod_max alto (>0,57)  43   0,336                    es GLOBAL, no local
 gnp_m28 (control)      377   0,023    0,623        +0,05           −0,03          +0,11
 adv_m32_s3             288   0,071    0,718        +0,08           +0,05          +0,11
 gnp_m32 (control)      392   0,027    0,637        +0,09           +0,07          +0,07
```

⟹ **la alineación del ganador NO está en las celdas de casi-gemelos ni correlaciona con el
sesgo del carácter `x`**: no es la rama (1) («`x` sesgado») ni un efecto local de pares.
Es un corrimiento **global** de todas las celdas — el género del **término (3)** («ventana ⊥
carácter»): la familia compatible entera del host se correlaciona con la paridad. Dos
rasgos globales del host lo acompañan: (a) **muchas celdas quedan casi vacías** (166/400 con
`#F ≥ 5` contra 377/400 en gnp, con `Σ#F` total sólo a ⅔): las familias compatibles se
CONCENTRAN en menos celdas, que pesan más por `den²`; (b) **dispersión de grados** sd 4,5
contra 2,3 (usa todo el rango que el cap de orden 1 permite). Hipótesis testeable: la
palanca es la heterogeneidad de grados (orden 1), que a `m` chico el cap deja pasar y que
la casi-regularidad post-AKS del host real acota — ver §4.6.

### 4.5bis v6: escalado a presupuesto IGUAL (30 pasos/arista) — `m = 36` cerrado, y el PODER se apaga

```
  m   corrida     hom  dens   Σ#F    tasa_lam  gain     base gnp min/med/max
 36   adv s1       7   0,532   6965   0,661   +0,013    0,606/0,620/0,649
 36   adv s2       8   0,541  12864   0,617   −0,032
 36   adv s3       7   0,487   8856   0,640   −0,009
 36   poder s1     8   0,543   6665   0,680   +0,031   ⚠ SIN PODER (a m=28/32 llegó a 0,999)
```

A `m = 36`, **con el mismo presupuesto por arista que despegó a `m = 28, 32`, el control de
poder no despega** (+0,03 contra +0,33): cada flip mueve menos el objetivo cuando `m` crece
y la temperatura final `T₁ = 2·10⁻⁴` ya no es fría para la escala de `lam`. ⟹ **por (A-1)
`m ≥ 36` no se lee con este esquema**; el gain ≈ 0 de adv ahí es «sin potencia», no «sin
alineación».

Cerrados después (02/09, 04:30): **`m = 40` a 30/arista**: adv 0,636 / 0,623 / 0,624
(gain −0,00 / −0,02 / −0,01), poder 0,632 (−0,01, `hom = 9`) ⟹ sin poder, no se lee.
**`m = 36` frío** (`T₀ = 0,002`, `T₁ = 5·10⁻⁵`, `v6frio`): poder 0,704 (+0,055, `hom = 9`,
`Σ#F` OOS = 347: despegó por poda de cores, tarde), adv 0,613 / 0,646 (−0,04 / +0,00) ⟹ el
frío recupera algo de poder pero no el que hay a `m ≤ 32`. **`m = 48` a 30/arista (cerrado 02/09 11:00)**: adv 0,619 / 0,612 (gain −0,01 / −0,01),
poder 0,624 (−0,00, `hom = 8`) ⟹ sin poder, no se lee. Serie completa de `m ≥ 36`: el poder
no despega en ninguno.

### 4.5ter v7: HOST CASI-REGULAR (la (P2) del host preprocesado) — `m = 28` cerrado

Ventana de grados `deg ∈ [12, 15]` a `m = 28` (`[0,455(m−1), 0,545(m−1)]`, razón 1,25 ≈ la
fila `ε = 0,2` de AKS), en **baseline** (gnp reparado a la ventana), **adv** y **poder**;
densidad fija; caps relativos al baseline reparado; movimientos: flip y «mover arista»
(conserva el grado del pivote); panel 192, 20 pasos/arista.

```
 corrida         hom  deg      Σ#F    tasa_lam  gain      base reg: 0,598/0,621/0,636, Σ#F 16072
 adv s1           6   [12,15]  17653   0,631   −0,006
 adv s2           7   [12,15]  15694   0,625   −0,011
 adv s3           6   [12,15]  15504   0,654   +0,018
 poder s1         6   [12,15]  20640   0,644   +0,008   ⚠ SIN PODER
```

- Los hosts casi-regulares tienen **el doble de cores** que gnp (16k contra 8k a panel
  igual) y la misma alineación base (0,62).
- **Con la ventana de grados, el adversario no encuentra nada a `m = 28`** (donde con grados
  libres encontraba +0,09 a +0,19). ⚠ Pero el poder tampoco despega (+0,008): con el
  espacio de movimientos restringido a la ventana, 20 pasos/arista y el esquema original
  no alcanzan ni para construir gemelos. ⟹ **no concluyente por (A-1)**; réplica fría a 40
  pasos/arista con dos controles de poder, corriendo (`v7frio`).

### 4.5quater v7frio: casi-regular, esquema frío (`T₀ = 0,002`, `T₁ = 5·10⁻⁵`), 40 pasos/arista, dos poder

```
 corrida         hom  deg      Σ#F    tasa_lam  gain      base reg 0,598/0,621/0,636
 adv s1           6   [12,15]  17548   0,639   +0,003
 adv s2           6   [12,15]  17955   0,657   +0,020
 adv s3           6   [12,15]  15381   0,614   −0,022
 poder s1         7   [12,15]  21553   0,675   +0,038   q99_2 = 0,64, max_2 = 0,79
 poder s2         6   [12,15]  15643   0,653   +0,016   q99_2 = 0,71, max_2 = 0,79
```

Con el doble de presupuesto y frío, **el poder sigue sin despegar (+0,04)** — y mirá qué
hizo: llevó el codegrado a los caps (`q99_2 0,64–0,71`, `max 0,79`, tanto como en v5) **y no
consiguió alineación**. Lo que en v5 (grados libres) daba 0,86, en la clase casi-regular no
da nada. ⟹ **la masa de codegrado sola no inflá; inflaba en combinación con la
heterogeneidad de grados.**

**Poder del INSTRUMENTO en la clase casi-regular** (construcciones explícitas, sin SA):
blow-up 2× de un `G(14,½)` reparado a grados {6,7} (gemelos EXACTOS, grados {12,14}), y su
versión de casi-gemelos (cada par difiere en 2 coordenadas: agreement `0,857`, permitido por
(H1) `≤ 0,91`):

```
                    hom   tasa_lam (3 seeds)   gain      caps
 twin exacto        8     0,714–0,743          +0,08..+0,11   VIOLA hom (y q99_2)
 casi-twin 0,857    6–7   0,655–0,676          +0,02..+0,04   VIOLA q99_2 (14 pares al 0,86 = 3,7 % > 1 %)
```

⟹ el instrumento **ve** los gemelos en la clase casi-regular (+0,10), pero el efecto es
**cinco veces menor** que con grados libres (v5 poder: 0,999), y los casi-gemelos que (H1)
permite dan **+0,03** y ya violan el cap de codegrado. En la clase casi-regular a `m = 28`
la alineación es **rígida**: ni el adversario ni las construcciones canónicas de la rama
boost la mueven más de 0,1.

### 4.6 La palanca de grados, aislada: hosts aleatorios con propensiones `p_ij = ½ + e_i + e_j`, `e_i ~ U(−s, s)`

Sin ninguna optimización, 4 seeds por punto, OOS 96 celdas (`hom`, `Σ#F`, `tasa_lam`):

```
          s = 0 (gnp)           s = 0,12              s = 0,20                   s = 0,28
 m=28  hom 6–7  Σ#F 2,9–5,4k   hom 6–8  1,7–3,2k     hom 7–8  1,0–2,7k          hom 8  0,2–0,7k
       0,624–0,639             0,626–0,641           0,648–0,718                0,631–0,814
 m=32  hom 7    7,1–9,0k       hom 7    4,5–6,6k     hom 8–9  2,1–3,6k          hom 8–10  0,6–1,9k
       0,625–0,640             0,630–0,653           0,645–0,663                0,662–0,797
```

- **La heterogeneidad de grados sola inflá la alineación**, monótona en `s`, y llega a
  `0,80` — pero **pagando**: los cores colapsan (a `s = 0,28` quedan 5–20 % de los de gnp) y
  `hom` sube (a `m = 32`, 9–10 > cap 8: fuera de clase). Y `q99_1` sube a `0,57–0,79`:
  a `s = 0,28` viola el cap de orden 1; a `s = 0,20` (0,50–0,57) lo roza.
- El adversario hizo **más que esto**: `0,86` con `hom = 7` y `Σ#F` a ⅔ de gnp. O sea: usó la
  heterogeneidad de grados hasta el cap (deg sd 4,5) **y** algo más que no destruye cores ni
  sube `hom`. Ese «algo más» es lo que no está identificado.
- ⚠ Lectura de alcance: el host de (RAM) es **casi-regular post-AKS** — si la casi-regularidad
  del enunciado es una ventana `d ± O(√(m log m))` o más angosta, la dispersión sd 4,5 a
  `m = 28` (contra binomial 2,6) está en el borde, y la mitad de la palanca está fuera de
  alcance como lo estuvo la densidad. Lo decide la definición exacta del host (§5).

## 5. Lectura (02/09, 04:00)

**Sobre el criterio (A-2) tal como se prefijó, el veredicto es «zona intermedia, declarada»**:
con caps relativos a gnp el adversario infla a `m = 28` (+0,09..+0,19, 3/3) y a `m = 32`
(+0,03..+0,08), **decreciente en `m`**, y a `m ≥ 36` el instrumento pierde poder. Pero el
resultado útil no es ese número: es **qué palancas usó y dónde están respecto del
enunciado**.

1. **Las dos palancas que el adversario encontró están FUERA de la clase del teorema.**
   (i) Densidad: la subió a `0,6` y el enunciado la tiene en `[½, 0,544]` (Lema COMP);
   `G(m,0,6)` puro reproduce la ganancia (§4.3). (ii) Heterogeneidad de grados: usó `deg ∈
   [6, 22]` a `m = 28` (sd 4,5) y el host preprocesado es `(1+ε)`-casi-regular con
   `ε ≤ 0,2`, o sea `deg ∈ [12, 15]`; hosts aleatorios con esa heterogeneidad reproducen
   buena parte de la ganancia (§4.6), y **con la ventana de grados impuesta (v7, v7frio) la
   ganancia desaparece** a `m = 28` (−0,02..+0,02 en 6 corridas). La tercera palanca, masa
   de codegrado hasta los caps, **sola no inflá** (v7frio poder: `q99_2 = 0,71` y +0,04).
2. **La dicotomía sale del test sin contraejemplo**, pero con una advertencia de alcance
   precisa: a `m ≤ 32` el adversario encontró alineación con `hom` en el cap y sesgos XOR a
   nivel gnp **sólo** usando estructura de orden 1 (grados) que el preprocesamiento (P1)+(P2)
   excluye. Lo que esto dice del enunciado es que **la casi-regularidad del host no es un
   detalle técnico de AKS: es una hipótesis que la vara CONSUME** — sin ella, un host en
   clase y con sesgos raros puede alinear. Vale la pena escribirlo así en el manuscrito.
3. ★ **En la clase casi-regular la alineación es rígida** (§4.5quater): gemelos exactos dan
   +0,10 (y salen de clase), casi-gemelos al 0,857 dan +0,03 (y violan el cap de codegrado),
   el adversario no pasa de +0,02. Contra la vara `0,94` el margen a `m = 28` es de `0,63`
   a `0,94`: **enorme**, y ningún mecanismo probado lo achica más de 0,1. Es la primera
   evidencia ADVERSARIAL a favor de la implicación «alineación ⟹ boost» en la clase del
   teorema — a `m` chico y `k = 6`, con el instrumento del repo.
4. ⚠ **Lo que el test NO puede decir**: nada sobre `m ≥ 36` (el poder se apaga: la SA de
   flips con objetivo remuestreado no encuentra ni gemelos; §4.5bis), y nada asintótico
   (las constantes `m^{−C}`, `t_boost`, `1−2ε₀` no se activan a estos `m`; la rendija entre
   (H1) y el layer-cake a `m = 28` es ancha y el adversario de v5 vivió ahí). Para `m` grande
   hace falta otro buscador (movimientos estructurados, o recocido sobre el ESPACIO DE
   COCIENTES tipo `(RANK-R)`), no más pasos de éste.
5. **Lo que sí cambia en el mapa de la vara**: (a) el frente NO es el puente típico (n3 y
   su torre de switching): es el término (3) y quedó sin contraejemplo chico en la clase
   correcta; (b) el análisis por celda (§4.5) mostró que cuando hay alineación es **global,
   no local ni del carácter `x`** — exactamente el género del término (3) — y que viene con
   **concentración de la familia compatible en menos celdas**; ése es el rasgo a modelar;
   (c) la casi-regularidad (P2) sube de «normalización» a **hipótesis activa** del lema de
   conectividad de 2-swaps que falta: el lema tiene que USAR que los grados están en
   ventana, porque sin eso es falso a `m = 28` con `hom` en el cap.

## 6. Qué sigue (propuesta, una decisión)

Dejar la torre de switching congelada y escribir el lema del lado host **con la hipótesis
casi-regular explícita**, usando el rasgo medido: la alineación global viene acompañada de
concentración de cores. Antes, un solo cómputo más, barato: repetir v7frio a `m = 32` y
`36` con un buscador con movimientos de PAR (2-swaps que preservan grados, el objeto del
lema) en vez de flips — es el mismo espacio del lema y le da poder al poder.

## 7. Código y datos

```
codigo/vara_adversario_host.jl        el adversario (Julia, sin paquetes): modos baseline/adv/poder/eval/validar
codigo/vara_adv_validar.py            (A-0) port vs vara_1r_host.py, 16/16 tolerancia 0
codigo/vara_adv_perfil_py.py          (A-4) CP-SAT + perfil XOR independiente
codigo/vara_adv_resumen.py            tabla por m desde los *_best.json
codigo/vara_adv_celdas.py             anatomía por celda (§4.5)
codigo/resultados_funsearch/adv_dicotomia/
   base_m{28,32,36,40,48}.txt/.jsonl  baselines gnp (panel 96/64)     base_reg_m{28,32}.*  casi-regulares (192)
   v1_panel16/ (v1)  *.log (v2)  v3/  v5/  v6/  v6frio/  v7/  v7frio/   densidad/  grados/  poder_instr/
   lanzar_v*.sh                        cada lanzador con su cabecera de cambios
```
