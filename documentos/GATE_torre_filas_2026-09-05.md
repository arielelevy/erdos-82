# GATE de `torre_filas_2026-09-04.md` — 0 BLOQUEANTES, 4 GRAVES, 6 MENORES

> **Veredicto.** La prueba candidata **sobrevive el gate en su estructura**. La reconstruí
> desde cero con instrumento propio (`codigo/gate_torre_filas.py`, no importa
> `torre_filas.py` ni el DP): árboles construidos aparte, coeficientes por fuerza bruta
> sobre máscaras, balance por involución, bordes contra el predicado literal, aritmética
> exacta en `Fraction`. **0 fallas en 100+ chequeos.** No encontré ni un error de conteo ni
> una relajación en la dirección equivocada. Lo que sí hay son 4 GRAVES de
> escritura/medición/alcance y 6 MENORES.
>
> Log: `codigo/resultados_funsearch/iteracion_mw/gateTF_base.log` (13 puntos de residuo
> leídos de los logs existentes, sin correr el DP).
> ⚠ Lancé además `iteracion_mw_producto.jl 18 9 0 1`: la corrida fue **matada desde afuera
> a los ~12 min sin escribir una sola línea** (Julia bufferea; el log quedó en 0 bytes y lo
> borré para no dejar un log vacío que se lea como corrida terminada). **No falta nada**:
> sólo habría extendido la serie de residuos en un punto, y el `k` que decidiría la cadena
> `M` es `≈ 232` (GRAVE 1). Si se rehace, conviene `PROGRAM` con salida incremental y
> lanzarlo desacoplado (trampa ya registrada en `CLAUDE.md`).

---

## 0. Qué verifiqué, y qué NO encontré

Los cinco criterios que el propio protocolo (§0) fijó antes de medir se cumplen:

| | criterio §0 | veredicto del gate |
|---|---|---|
| 1 | enumeración independiente reproduce `g_d` hasta `d=4` | **OK, 20/20** con árbol y enumerador propios |
| 2 | `B_0 = 3/2` | **OK exacto** (`Fraction`), y `X_0 = 0,792481250` = el exponente PROBADO del tope |
| 3 | comparar `log2 R_d` con `l·log2 B_d + O_d(log k)` | **aplicado a la torre (OK, y mejor de lo que dice §6); NO aplicado a §8** → GRAVE 1 |
| 4 | umbral `X < 1/(2·0,5224)` | aritmética OK; **mal nombrado** → GRAVE 4 |
| 5 | grado y bajos sin pérdida exponencial | **OK: la construcción balanceada la exhibe**, pérdida `n^{-C}` |

**Cadena de la cota inferior, verificada paso por paso y en la dirección correcta:**

- `R_3 = A_n S_b / S_a²` coincide con `⟨b_w⟩/⟨a_w⟩²` del DP: `R = F(1)F(b)/F(a)²` y
  `F^P ∝ E_{P_l}`, de donde `R = A·E[b]/E[a]²`. ✔ (verificado algebraicamente contra
  `iteracion_MW` §1 y §5.6).
- El sandwich pide `A_n` ↓, `S_b` ↓, `S_a` ↑. Las dos primeras vienen de una construcción
  explícita (legítimo: `P(evento) ≥ P(subevento)`); la tercera de relajar restricciones
  globales (legítimo: relajar sube). **Ninguna relajación va al revés.** ✔
- El enunciado **bilateral** extra de §2 (`4809792 | n`) usa las otras tres cotas de `(U)` y
  `(La)`, y todas existen: `A_n ≤ CQ_n6^n` (admisible ⟹ todo déficit en `[0,5]`),
  `S_b ≤ CQ_n(7708/32768)^n`, `S_a ≥ n^{-C}Q_n(208/256)^n`. ✔
- La restricción `π ∈ Π*_T` de `a_w`/`b_w` **es automática** por monotonía: cualquier
  configuración con todas las hojas compatibles pasa por tipos admisibles. Y
  `b_{v_3}(T) > 0 ⟺ T ∈ 𝒯*` (dada una completación compatible, copiarla en todas las ramas
  la hace válida en todas las hojas a la vez). ⟹ `S_a = E[a]`, `S_b = E[b]` sin indicador,
  como la nota los escribe. ✔
- Balance, por enumeración propia y **0 fallas**: involución `(j,mask,A) ↦ (largo+1−j,
  complemento, 1−A)` sin puntos fijos; **todas** las columnas y **todas** las hojas exactamente
  a la mitad; déficit medio `(largo+1)/2`.

  | objeto | bits | hojas | tipos | +anclas | columnas | bajos/hoja |
  |---|---|---|---|---|---|---|
  | `a_{v_3}` | 8 | 4 | 208 | 832 | 104 = mitad | 104 = mitad |
  | `b_{v_3}` | 15 | 8 | 7708 | 30832 | 3854 = mitad | 3854 = mitad |
  | `a_M` (d=7) | 8 | 1 | 512 | 2048 | 256 = mitad | 256 = mitad |
  | `b_M` (d=7) | 15 | 2 | 25740 | 102960 | 12870 = mitad | 12870 = mitad |

- Bordes contra el predicado literal `compat_slice` (reescrito desde `iteracion_MW` §1, sin
  tocar código ajeno): **P4** `0-1-2-3`, `a~0`, `b` aislado, `D=(2,2,2,1)` ⟹ compatible con
  `(1,0,1)` ✔; **Q3** (cubo), `|N(a)|=3`, `|N(b)|=2` disjuntos, `D=(4,4,4,4,4,3,3,3)` ⟹
  compatible con `(3,0,1)` ✔. Y verifiqué lo que la nota no chequea explícitamente: **la
  asignación del borde por PROFUNDIDAD induce P4 en las 4 hojas de `a_{v_3}` y en las 8 de
  `b_{v_3}`** (los pares ancestro–descendiente a distancia ≥ 2 son muestreados y quedan en 0;
  los pares entre ramas distintas nunca se muestrean). ✔
- Divisibilidad y paridad: `lcm(24,30832)=92496` ✔, `lcm(24,30832,832)=4809792` ✔,
  `lcm(40,102960)=102960` ✔; `4 | n` en los tres ✔ y `Σdeg(T)=n(n−3)/2` par ✔ (y es la
  **misma** para todas las asignaciones de tipos, porque el multiconjunto de tipos está fijo
  ⟹ **todas** las secuencias del multinomial son gráficas simultáneamente).

**Lo que hace que esto no sea una heurística, y que la nota no escribe** (ver MENOR 9): el
predicado de compatibilidad depende de `T` **únicamente por su secuencia de grados**, por las
incidencias a las anclas y por el conteo de bajos. Ésa es la razón por la que el conteo
factoriza por filas y por la que las únicas restricciones globales son columnas + bajos +
anclas. Sin ese enunciado no se puede afirmar que no falte una restricción.

**Consistencia cruzada con la nota hermana:** `R_sharp ≤ R` (Cauchy–Schwarz) se cumple en
los cinco nodos que calculé, y `B_sharp(g_0) = (3+2√2)/4` exacto (la cota `(RF)` de
`iteracion_raices` §4 es ajustada ahí). ✔

---

## GRAVE 1 — §8 (la cadena M) no tiene ni un punto de datos, y el criterio 3 del propio protocolo no se le aplicó

**Cita.** §0, criterio 3: «*se compara `log2 R_d` con `k log2 B_d + O_d(log k)`, usando los
logs existentes y separando con/sin anclas*». §8, protocolo: «*Primero se enumerarán las
máscaras de dos colas a `d=7`, se verificará el balance … y un borde compatible de ocho
vértices. Sólo si esos controles pasan se aplicará el mismo sandwich*». §8.1: «*El control
pasó*».

**El problema.** Los controles de §8 son **sólo combinatorios**. El criterio 3 nunca se
aplicó a la cadena M, y al aplicarlo yo el resultado es que **no hay régimen medible**:
a `d=7` el nivel es `l = k−8`, o sea `l ≤ 9` en todo el rango del DP, contra un borde de
**8** vértices. Medido (gateTF_base.log §6, todos los logs con anclas, `|q−k/2| ≤ 1`):

```
 exponente efectivo por fila  log2R_l / l   (cadena M, d = k-1-l)
 d    reclamado    k=9     k=11    k=13    k=15    k=17
 0     0,58496   0,9581  0,8937  0,8490  0,8171  0,7927     <- converge (es el tope, PROBADO)
 2     0,64386   0,7003  0,6894  0,6834  0,6802  0,6779
 3     0,71425   0,6048  0,6239  0,6407  0,6512  0,6601
 7     0,97365   0,2150  0,2390  0,3332  0,3749  0,4180     <- la mitad del reclamado
 residuo a d=7: -0,76 -2,20 -3,20 -4,19 -5,00  (ajuste lineal -0,478*k + 3,06)
```

Esto **no refuta** §8 (con `l ≤ 9` filas y 8 vértices de borde no hay asintótico posible),
pero la nota no puede decir «se aplicará el mismo sandwich» y dejar la impresión de que los
controles cubrieron el número. **Y hay que derivar dónde estaría el cruce** (regla del repo,
trampa del `k` chico). Con el término principal:

```
 cadena M d=7 (X = 0,986826):   cruza el tope 0,792481  en k ~ 35,5
                                cruza la vara 0,870021  en k ~ 59,0
                                cruza 0,957121          en k ~ 232,1     (m ~ 2^444)
```

**Arreglo.** Agregar a §8.1: «criterio 3 **no aplicable** en el rango del DP (`l = k−8 ≤ 9`
contra borde de 8); exponente efectivo medido `0,215 → 0,418`; el cruce derivado cae en
`k ≈ 35 / 59 / 232`. La afirmación descansa enteramente en la prueba, no en la medición, y
en el rango medido la dirección de los datos es la opuesta.»

---

## GRAVE 2 — §3 reusa MW/LW exactamente en el punto que el repo ya había señalado como delicado, y acá `Σdeg` NO está fijo

**Cita §3.** «*Se aplica el mismo `Q_n` a todos los perfiles, **incluso cuando sus sumas
difieren**: la densidad central hace que esa variación cueste sólo `exp(O(1))`.*»

**El problema.** `vara_8b_cita_2026-08-26.md` §2, paso 1, dice textualmente: «`Σd` **fijo**
⟹ `(λ^λ(1−λ)^{1−λ})^{C(k,2)}` idéntico. Se va del ratio», y marca con ★ que «el término
lineal … **cancela exacto** en el ratio» *porque* `Σd` está fijo. En `torre_filas` §3 las
secuencias del barrido tienen `Σd` variando en un rango de ancho `Θ(n)` (`≤ 11n` en la
cadena). Es el mismo insumo, en el régimen que la lectura previa del repo excluía, y la
nota lo despacha en media línea sin la cuenta.

**Lo verifiqué: la afirmación es CIERTA**, pero por un mecanismo que hay que escribir. Con
`d̄ = (n−1)/2 + δ`, `|δ| ≤ L`, `λ = ½ + δ/(n−1)`, `x_i = d_i − d̄`:

- factor de entropía: `H(λ) = 1 − (2/ln2)ε² + O(ε⁴)` con `ε = δ/(n−1)`, y
  `ε²·C(n,2) ≈ δ²/2` ⟹ aporta `2^{-C(n,2)}·e^{+δ²(1+o(1))}`;
- `n·log C(n−1, d̄)` respecto de `n·log C(n−1,(n−1)/2)`: aporta `e^{−2δ²(1+o(1))}`;
- neto `e^{−δ²} = O_L(1)`; y `Π_i C(n−1,d_i)/C(n−1,d̄)^n = e^{−2Σx_i²/(n−1)} = O_L(1)`
  porque `Σx_i = 0` (el lineal se va **por definición de `d̄`**, no por `Σd` fijo) y
  `Σx_i² ≤ 4L²n`;
- `γ₂ = (n−1)^{-2}Σx_i² = O(L²/n)` ⟹ el factor `exp(¼ − γ₂²/(4λ²(1−λ)²))` es `e^{1/4}(1+o(1))`.

**Además:** la nota cita «Liebenau–Wormald, **Corollary 1.5 y fórmula (1.1)**» y dice «*El
enunciado y la uniformidad se leyeron en la fuente primaria el 04/09*», pero **no transcribe
el enunciado** — a diferencia de `vara_8b_cita`, que sí lo hace y es la referencia que el
repo tiene leída. Para densidad ½ y spread `O(1)` **MW1990 alcanza y ya está leído en el
repo**; no hace falta el corolario de LW.

**Arreglo.** Transcribir el enunciado de MW1990 (copiarlo de `vara_8b_cita` §1), hacer las
cuatro líneas de la cuenta de `δ`, y decir explícitamente que **este es el único insumo
externo de toda la prueba**.

---

## GRAVE 3 — «con `C` absoluto» esconde `C ≥ 15415` (torre) y `C ≥ 51479` (cadena M)

**Cita §2.** «`R_3 >= n^{-C} (5781/2704)^n` … **con `C` absoluto**.»

**El problema.** `C` sale del multinomial central: con `M` tipos usados `n/M` veces cada uno,
`n!/((n/M)!)^M = M^n · n^{-(M−1)/2} · e^{O(M log M)}` ⟹ `C = (M−1)/2`, y

```
 S_b torre    M = 30832   =>  C = 15415,5
 S_a torre    M =   832   =>  C =   415,5
 A_n torre    M =    24   =>  C =    11,5
 S_b cadena   M =102960   =>  C = 51479,5
```

Tres consecuencias que hay que declarar: **(a)** `C = C(d)`, no absoluto sobre `d`;
**(b)** la desigualdad probada es **vacía** (lado derecho `< 1`) hasta
`n·log2 B > C log2 n`, o sea `n ≳ 2,4·10⁵` (torre) y `n ≳ 1,3·10⁶` (cadena M) — muy por
encima del primer múltiplo `92496` / `102960` que la nota nombra como si fuera el punto de
entrada; **(c)** por lo tanto la Proposición es **estrictamente un `liminf`** y no dice nada
en ningún `k` computable ni remotamente cercano a los `k` de RAM (`k = c log2 m` ⟹ `n ≈ 2·10⁵`
significa `m ≈ 2^{4·10⁵}`).

Nada de esto invalida el enunciado (es una cota inferior asintótica y está bien declarada
como tal). Pero «`C` absoluto» invita a leerla como cuantitativa, y §5 dice «*no se promete
un umbral finito pequeño*» sin dar el orden de magnitud que sí se puede dar.

**Arreglo.** Reemplazar «con `C` absoluto» por «con `C = C(d)` explícito, `C ≥ (M−1)/2`
(`15415` en `d=3`, `51479` en la cadena `d=7`); la desigualdad es informativa recién a
`n ≳ 2,4·10⁵` / `1,3·10⁶`».

---

## GRAVE 4 — el umbral `0,957120980` es el de la HIPÓTESIS del Teorema C, no el de la vara; y la nota deja sin usar un resultado más barato que tiene en su propia tabla

**Cita §2.** «*su **cierre de T2** pide `X<0,957120980...` incluso con `eta=0`*». §0
criterio 4: «*El cierre de T2 por el Teorema C requiere `X<1/(2*0.5224)`*».

**El problema.** `iteracion_MW` tiene **dos** umbrales distintos y la nota mezcla los nombres:

- **Teorema C** (§4, hipótesis del transporte): `max_w x_w/k < (½−η)/c = 0,957121`;
- **la vara** (§4, lo que T2 realmente necesita): `max_l x_l/k ≤ (½−η)/c − 0,0871 ≈ 0,870021`.

Elegir el más flojo es **conservador** para una refutación (`0,986826 > 0,957121 > 0,870021`
⟹ caen los dos) y la conclusión no cambia. Pero el nombre está mal («cierre de T2» es el de
`0,870`), y sobre todo se pierde un resultado **más barato y más robusto** que la nota ya
tiene calculado en la tabla de §1:

```
   X_2 = 0,926221406  >  0,870021   =>  el nodo d=2 de la torre YA refuta el requisito
                                        de la vara, con B_2 = 65/36 (5 deficits, 3 bits,
                                        arbol de 3 vertices: la construccion mas chica
                                        de toda la nota)
```

y `d=2` es justamente el nodo que el gate B midió cruzando al tope (`0,8203` a `k=16`).
El sandwich de §4–§5 se aplica igual a `d=2` (`A`: 5 déficits; `a_{v_2}`: 4 bits, `Σ = 24`;
`b_{v_2} = g_3`: 7 bits, `Σ = 104`; `5·(104/128)/(24/16)² = 65/36` ✔ verificado) con
**período `lcm(20,416) = 2080`** en vez de `92496`, y `6240` para la versión bilateral.

**Arreglo.** Nombrar los dos umbrales por separado en §0 y §5; agregar la línea de `d=2`
contra `0,870`.

---

## MENOR 5 — §6 cita la columna `--noab`, que el gate B RETIRÓ

**Cita §6.** «*sin anclas, `k=12..24`: aproximadamente `[−0,856,−0,671]`*».

El BLOQUEANTE del gate B (`iteracion_MW` §9) retiró esa serie. Para el residuo de `log2 R`
(no de `x`) el `+2` no interviene, así que el uso es defendible; y verifiqué que el modelo
por filas **sin anclas da el mismo `B_d`** (los factores 4 de anclas cancelan entre `A_n` y
`a,b`). Pero (i) eso hay que decirlo, no darlo por hecho, y (ii) el residuo sin anclas es
**3× el de con anclas** (`≈ −2,5..−3,1` contra `≈ −0,9..−1,1`) y la nota no lo explica. Tal
como está, un lector la lee como un segundo control independiente que confirma; no lo es.

## MENOR 6 — §8 no exhibe las máscaras de completación de `A_n` para el borde de 8 vértices

§4 sí las exhibe para 4 vértices (`0000,1000,1100` y complementos — las verifiqué: columnas
3/6, bajos 3/6, `j` medio 5/2). §8 dice «*El resto del balance es el de §4 con ocho vértices
y el borde Q3*», y eso **no es automático**: hay que elegir 10 máscaras de 8 bits (una por
`j = 0..9`) con suma en `{j−1,j}`, cerradas por complemento bajo `j ↦ 9−j`, con las 8
columnas a la mitad y 5 bajos. **Existen** (exhibí y verifiqué `m_j = 1^j0^{8−j}` para
`j ≤ 4` y sus complementos para `j ≥ 5`: columnas 5/10, bajos 5/10, `j` medio 9/2).
Escribirlas, son dos líneas.

## MENOR 7 — el alcance «`J0` vacío» merece decir que `w0 = 0` está FUERA de la franja media

§7 dice bien que no se transporta a `J0` grande. Falta el corolario: `w0/k = 0` no está en
`[0,2 , 0,8]` (la franja de `COLAe_A3`) ni en la de `ε = 0,1`, así que lo refutado es **el
modelo del DP y el "lema uniforme del árbol"**, no ninguna celda que el layer-cake de RAM
use. Y el punto quedó **superado el 05/09** por `raices_J0_forzado_2026-09-05.md`, que sí
exhibe un `J0` de franja media (`|J0|/k → ½`) con `X_top → 1` — conviene el reenvío, porque
esa nota vuelve irrelevante la reserva de §7 en la dirección contraria a la que §7 sugiere.

## MENOR 8 — etiqueta del encabezado de §1

«*El conteo de una fila — **Probado**; verificado en enteros*». Lo Probado es la identidad
combinatoria (la recurrencia y su enumeración), no los `X_d` de la tabla ni el transporte.
La tabla ya marca «candidato salvo el caso demostrado abajo» ✔, pero el encabezado no. El
`20/20` es correcto (`2+3+4+5+6 = 20`).

## MENOR 9 — falta el enunciado que convierte «modelo por filas» en «modelo exacto»

`compat_slice` depende de `T` **únicamente** por (i) su secuencia de grados internos, (ii)
las incidencias a las anclas y (iii) el conteo de bajos. Ésa es la razón por la que el conteo
factoriza y por la que las únicas restricciones globales son columnas + hojas + anclas. Sin
escribirlo, la nota no puede afirmar que no falte ninguna restricción, y es exactamente lo
que el criterio 5 del protocolo pide auditar. Va antes de §3.

## MENOR 10 — la nota subdeclara sus propios corroborantes

§6 sólo reporta `d=3` («*compatible con una corrección logarítmica*»). Mi barrido sobre
**todos** los logs con anclas (13 puntos, `k = 6..17`, `|q−k/2| ≤ 1`) da bastante más:

```
 d   log2 B_d   residuo log2R - l*log2B_d          mejor ajuste (rms)
 0    0,58496   +2,75 -> +3,33                     log: +0,400*log2k +1,713  (0,032 vs 0,041 lineal)
 1    0,58496   +1,06 -> +1,57                     log: +0,345*log2k +0,165  (0,026 vs 0,032)
 2    0,85586   +0,086 .. +0,186   CASI CONSTANTE   log: +0,021*log2k +0,075  (0,025)
 3    1,09622   -0,17 .. -1,14                     log: -0,552*log2k +1,122  (0,114 vs 0,134)
```

Tres cosas que la nota podría reclamar y no reclama:

1. **`X_1 = X_0 = 0,792481` exacto** (`B_1 = 3/2` igual que el tope), y el DP mide el nodo
   `d=1` en `0,798–0,805` para `k = 10..17`, bajando hacia `0,7925` **por arriba**. Es un
   **segundo ancla independiente** contra un exponente probado, además del `d=0` del
   criterio 2.
2. **`d=2` tiene residuo esencialmente constante en 13 puntos** — la mejor corroboración del
   archivo, y `d=2` es el nodo que el gate B midió cruzando al tope.
3. **Los cruces con el tope caen donde el modelo los predice, a un `k`**: término principal
   más residuo ajustado da `k ≈ 12,7` (`d=2`) y `k ≈ 14,5` (`d=3`); el DP los mide entre
   `k=12` y `13`, y entre `k=14` y `15`.

Y, en la otra dirección, los cruces que **no** se midieron y hay que declarar (trampa del
`k` chico):

```
 torre d=3:  vara 0,870021 -> k ~ 21,7 ;  0,957121 -> k ~ 45,7   (medido hasta k=22)
 torre d=2:  vara 0,870021 -> k ~ 30,1 ;  0,957121 -> nunca (X_2 < 0,957)
 cadena d=7: tope -> k ~ 35,5 ; vara -> k ~ 59,0 ; 0,957121 -> k ~ 232,1
```

---

## Sobre la consecuencia (¿qué queda refutado, exactamente?)

**El objeto de §8 ES el que consume el Teorema B.** Verificado contra `iteracion_MW` §1/§3:
`w = M_{l+1}` (la cadena pura de `a`), `a_w = M_l` = una continuación de 8 vértices
(cuenta por fila `C(9,j)`, `Σ = 512`, 8 bits ⟹ factor 2), `b_w = M2_l` = vértice compartido
más dos colas de 7 (15 bits, `2·C(16,8) = 25740` tipos). ✔ No es la torre auxiliar; es la
cadena `M`.

**Cae:** la lectura asintótica de `iteracion_MW` §9.1 («la cadena de la paridad **sí** está
dominada por el tope en toda la serie») **como enunciado para todo `k`, en la celda
`J0 = ∅`**. Nótese que §9.1 ya se autodeclara «**Lectura finita** del gate B», así que la
nota está corrigiendo algo que el gate B ya había etiquetado como finito; el aporte real es
convertir «no está decidido» en «el límite está por encima del umbral, con prueba».

**No cae:** la identidad del Teorema B, el Lema A, la implicación del Teorema C, la vara, T1,
T2, ni el enunciado para `J0` de franja media (que quedó atacado por otra vía en
`raices_J0_forzado_2026-09-05.md`).

**Los resúmenes de `CLAUDE.md` y `MAPA.md` NO se pasan.** `CLAUDE.md` líneas 56–57 y
`MAPA.md` líneas 223–226 dicen «prueba candidata **sin gate**», «con `J₀=∅`», «en
subsucesiones explícitas», «no se extrapola a `J₀` grande ni se refuta la vara» — todo
correcto y correctamente hedgeado. Lo único que les falta (MENOR): decir que es un `liminf`
con prefactor `n^{-15415}`, y que **en todo el rango medido (`k ≤ 22`) el nodo de la cadena
`M` está muy por debajo del tope** — o sea que el enunciado y la medición apuntan en
direcciones opuestas, y eso hay que verlo desde el índice.

---

## Recomendación

Etiqueta propuesta, tras el gate:

```
 recurrencia g_d y su enumeracion                     PROBADO (2 instrumentos independientes)
 B_d, X_d, B^M_d, aritmetica de umbrales              PROBADO (exacto en Fraction)
 balance por involucion + bordes P4/Q3                PROBADO (enumeracion, 0 fallas)
 X_3 >= 1,048112 (torre, J0 vacio, subsucesion)       PROBADO modulo GRAVE 2 (escribir el
                                                      paso MW con Sum(deg) variable)
 X_7 >= 0,986826 (cadena M, J0 vacio, subsucesion)    idem, y SIN corroboracion medida
                                                      (GRAVE 1): la medicion apunta al reves
 «cae la lectura asintotica de §9.1»                  correcto, con el alcance J0=∅
 vara / T1 / T2                                       SIN CAMBIO DE ETIQUETA
```

Trabajo mínimo para subir de «prueba candidata» a «Probado»: **GRAVE 2** (cuatro líneas de
cuenta y transcribir MW1990 desde `vara_8b_cita`) y **GRAVE 3** (declarar `C`). **GRAVE 1** y
**GRAVE 4** son de declaración, no de matemática, pero los dos cambian lo que un lector
entiende que se probó.
