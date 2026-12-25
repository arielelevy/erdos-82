# GATE adversarial de `iteracion_raices_2026-09-04.md` (05/09)

**Objeto gateado:** `documentos/iteracion_raices_2026-09-04.md` en su estado del 05/09
(con la cabecera de retracción ya puesta), más lo que sus conclusiones dejaron escrito en
`CLAUDE.md` y `MAPA.md` (commit `0a2aa40` (sha anterior a la reescritura del 25/12) y el árbol de trabajo).
**Contexto leído entero:** `iteracion_MW_2026-09-03.md` (§1, §2, §3, §4, §5, §8, §9, §11),
`torre_filas_2026-09-04.md`, `raices_J0_forzado_2026-09-05.md`, y los cuatro scripts del autor.

**Veredicto: 0 BLOQUEANTES, 5 GRAVES, 8 MENORES.**
El álgebra sobrevive entera. Verifiqué las cuatro piezas etiquetadas *Probado* con instrumento
propio y las cuatro pasan. Lo que no sobrevive es la **contabilidad de la validación** (§6),
la **propagación** de la corrección del 05/09 a los archivos que se leen primero, y el
**alcance** que la nota le sigue dando al abierto: el modo de falla que la refutó no es una
familia exótica, es genérico y se exhibe con un `J0` **gráfico de franja media en la rebanada
central** a `k = 8` — dato que estaba dentro de la corrida del propio autor del 04/09 y no se
imprimió.

## 0. Criterios fijados ANTES de medir

1. La identidad de Lema A se acepta sólo si se verifica **con la restricción de admisibilidad
   puesta** (`𝒯*_ℓ`, `Π*_T`), sobre hosts reales y con pesos con signo. Tolerancia `1e-12`
   relativa. Una sola falla ⟹ BLOQUEANTE.
2. Toda desigualdad que sea consecuencia formal de Cauchy–Schwarz **no cuenta como medición**;
   se la anota como control de código, no como evidencia.
3. Para decidir si el número del modelo por filas (`0,771553`) tiene contenido asintótico:
   se mide el exceso del producto real sobre `1,2071^ℓ` en `k = 6..11` y se ajustan **las dos**
   formas (`k^θ` y `C^k`) antes de leer el resultado. Si los dos ajustes son indistinguibles,
   se declara indistinguible.
4. Para el testigo de §8.1: reimplementación desde la definición de `compat` de
   `iteracion_MW` §1, sin mirar `certificar_raices_j0.jl`. Se acepta sólo si reproduce
   los tres números impresos.
5. No se cambia ningún criterio después de ver los números. No se editan las notas del autor.

**Instrumentos propios** (no importan el DP del autor ni su port):
`codigo/gate_raices.py` (núcleo compat/estado/admisibilidad/`μ̄`/`N_T`/`e_T`/`a`,`b`,`c` escrito
desde §1; bloques G1–G7), `codigo/gate_raices_j0.py` (G8, G9), `codigo/gate_raices_witness.py`
(G10). Logs: `codigo/resultados_funsearch/iteracion_mw/gateR_principal.log`,
`gateR_tope_escala.log`, `gateR_j0_condicionado.log`, `gateR_witness_J0.log`.

---

## 1. Lo que CONFIRMO (y no estaba confirmado por nadie más)

- **(A-raíz) es correcta y la identidad vale con admisibilidad.** G2: hosts `G(m,½)` con
  `m = 13,14,15`, tres semillas, `J0 ∈ {∅, {v}, {u,v}}`, `k=6`, rebanada `(3,0,1)`,
  **69 niveles / 69 identidades**, peor error relativo **`2,880e-15`**, con pesos **aleatorios
  con signo** y dominante `w̄ = |w|`, y con `𝒯*_ℓ`/`Π*_T` realmente impuestos. Se verifica
  también la cadena `|E| ≤ Σ_T √(e_T b_w(T)) ≤ √ē F(c_w) ≤ √(ē F(1) F(b_w))` (peor
  `|E|/Σ_T√(e_T b_T) = 0,8976`, o sea la primera CS no está floja).
- **El testigo de §8.1 se reproduce exacto**, desde cero: **558** completaciones compatibles,
  `Q_puro² = 198976/25947`, `Q_puro = 2,769215616670982`, `Q_mixto = 2,785518379860966`,
  exceso `1,005887141143`. G1. **La refutación del atajo «la cadena pura domina» queda en pie.**
- **El DP del autor se reproduce dígito a dígito** con implementación independiente: 120 y 502
  nodos a `k=6,8`, y **todos** los `sharp_x/k` por nivel del log del autor
  (`1,04518898`, `0,73373454`, …, `0,99278579`, `0,74773062`, …). G4.
- **(RF) es correcto.** Auditado línea por línea: preservación de unimodalidad por el
  argumento del único punto de signo mixto (`q d_j + p d_{j−1}`, con `d` nonneg-luego-nonpos);
  `Σ A_p g = Σ g`, `max A_p g ≤ max g`, `Σ C_p g ≥ Σ g` (por `√(qa²+pb²) ≥ qa+pb`),
  `max C_p g ≤ max g` ⟹ `max/masa` no aumenta; desigualdad triangular en `R²`
  `√(qa²+pb²) ≤ min(a,b)+√q(a−b)_+ +√p(b−a)_+`; `Σ min(g_j,g_{j−1}) = S−M` y
  `Σ(g_j−g_{j−1})_+ = M` para unimodal. Todo cierra. Además el sentido del corrimiento
  (`g_{j−1}`, no `g_{j+1}`) es el correcto: los operadores son **pull-back**, y por eso no se
  pierde masa en el borde. G5: **105.031** perfiles unimodales aleatorios con
  `max ≤ Σ/2` y `p` aleatorio, **0 violaciones** de la cota fina ni de la uniforme, peor
  cociente `1,204578` contra el cap `1,207107`; y **sin** la hipótesis el peor es exactamente
  `√2 = 1,414214`, alcanzado en `g=(1)`.
- **Claim (i) («nunca es peor») también se cumple a nivel de MÁXIMO de familia**, que es más
  de lo que la nota prueba: en 4 rebanadas (`k=6,7,8`) y **todos** los niveles,
  `max_w x_w^{a/c} < max_w x_w^{a/b}`. G4.

---

## 2. Hallazgos

### GRAVE 1 — §6 presenta como *Medido* tres controles que son TEOREMAS

> «familia completa `a/c` … **622 nodos**, cero casos donde la cota por raíces exceda la global»
> «cero violaciones de la cota local, de la cota con `e_bar` o de su comparación con la global»

Las tres desigualdades son consecuencias formales:
`|E| ≤ Σ_T√(e_T b_T)` es Cauchy–Schwarz por tipo; `Σ_T√(e_T b_T) ≤ √ē·F(c)` es `e_T ≤ ē`;
`F(c)² ≤ F(1)F(b)` es Cauchy–Schwarz en `T`. En el código, `iteracion_mw_raices.jl` incrementa
`violations` sólo si `rsharp > rglobal(1+1e-10)` y después hace `@assert violations==0`: **el
contador no puede ser distinto de cero salvo por un bug de tipeo**. Idem
`validar_paso_raices.jl`, cuyos tres `@assert` encadenados (`error<=sharp<=uniform<=globalcs`)
son la misma cadena de teoremas. Valen como control de código; **no son evidencia sobre ninguna
hipótesis abierta** y la nota los cuenta como si lo fueran.
**Arreglo:** reetiquetar §6 separando «control de implementación (cero fallas esperadas por
teorema)» de «medición que podría haber salido mal». La única medición del bloque que podía
fallar es la identidad `lhs == rhs`.

### GRAVE 2 — el «instrumento independiente» NO testea la parte no trivial de Lema A

> «`codigo/validar_paso_raices.jl` … instrumento independiente, **sin importar el DP** … pesos
> de prueba con signo sobre todos los subconjuntos … **48 identidades con signo exactas**»

`checkhost` suma sobre **todos** los subconjuntos `T` y **todos** los patrones `π` (`for mask in
0:npat-1`), sin `𝒯*_ℓ` ni `Π*_T`. Sin admisibilidad, la identidad
`(ℓ+1−w₀)ΣR w(R) = Σ_T Σ_π N_T(π) w(T,π)` es el doble conteo trivial `Σ_T Σ_{x∉T} w(T∪x)`: no
usa la **monotonía de admisibilidad**, que es exactamente el único paso con contenido del Lema A
(y el que el gate A de `iteracion_MW` tuvo que corregir). O sea: el instrumento validó una
identidad más débil que la que la nota necesita, y `CLAUDE.md`/`MAPA.md` la citan como
«verificación independiente del paso en 48 casos de hosts».
**No hay bug**: mi G2 corre la versión restringida sobre hosts reales y da 69/69 con error
`2,9e-15`. **Arreglo:** decir que los 48 casos validan el doble conteo sin restringir, y citar
la versión con `𝒯*/Π*` (G2) para el enunciado real.

### GRAVE 3 — el modo de falla que refutó §5 es GENÉRICO, y estaba en la corrida del 04/09

`raices_J0_forzado_2026-09-05.md` exhibe la obstrucción con una familia a medida
(`k=2q+1`, rebanada `(q,1,1)`, `J0 = K_{q+2}` sin vecinos en las anclas). Eso deja la impresión
de que hace falta una construcción especial. **Es al revés.** En la rebanada **central**
`(k,q,pa,pb) = (8,3,0,1)`, condicionando a cada estado `J0` realizable y admisible (G8):

```
  |J0| = 3 :  84 estados adm.   max_{J0} x/k = 1,061550
  |J0| = 4 : 249 estados adm.   max_{J0} x/k = 1,125000  = (k+1)/k   (SATURA)
  |J0| = 5 : 471 estados adm.   max_{J0} x/k = 1,125000  = (k+1)/k   (SATURA)
```

y con **testigos gráficos literales** (G10, enumeración de los `2^6·2^4·2^4` `J0` etiquetados de
tamaño 4, 9699 con estado admisible): **58 de 9699** `J0` gráficos de tamaño `4 = k/2`
—o sea `w₀/k = 0,5`, el centro de cualquier franja media— **saturan `x/k = (k+1)/k = 1,125`**,
muy por encima del umbral `T2` `0,957121` y del requisito de la vara `0,870`. Ejemplo:

```
aristas = {(0,1),(0,2),(0,3),(1,2),(1,3)},  a_bits = (1,1,1,0),  b_bits = (0,0,1,1),
déficits = (0,0,0,1),   x_top/k = 1,125000
```

⚠ Y en estos testigos la cadena condicionada **no** es de un solo estado
(`cadena_de_un_solo_estado = False`): lo que colapsa no es el número de estados sino
`μ(Π*_T) = 2^{−(ℓ+2)}` (un único patrón admisible) en el soporte del tope. **La condición que
mata `(RF)` es «completación forzada en el tope», no «cadena degenerada».** Eso es más débil, y
por lo tanto más frecuente, que la hipótesis de la nota hermana.

Peor: el script del autor **ya tenía esos datos**. El bloque `if k==8` de
`iteracion_mw_raices.jl` construye `law` = la ley forward condicionada a cada `key0` con
`w0 ∈ {3,4,5}`, y calcula `sa` y `sc` en cada nivel — pero **sólo imprime el cociente
mixto/puro**. Un `x = (l+2+2log2(sc/sa))/(2k)` en ese mismo bucle habría sacado `1,125` el 04/09.
Es la regla del repo «verificar que el objeto medido sea el objeto del enunciado»: se midió una
razón entre caminos donde el enunciado pedía el exponente.
**Arreglo:** agregar el `x/k` condicionado al reporte de §8 y decir en §5/§7 que la falla es
genérica y no asintótica (se ve a `k=8`, `w₀/k = 0,5`, rebanada central), no una construcción.

### GRAVE 4 — la corrección del 05/09 no llegó a todo `CLAUDE.md` ni a `MAPA.md` §5

Regla del repo: *«Una corrección no está hecha hasta que llega a los documentos que se leen
PRIMERO — y se cierra con un `grep` de la afirmación vieja».* No se cerró:

- `CLAUDE.md` línea 154 y siguientes sigue afirmando
  «★★ **Y el bloqueante (1) quedó RESUELTO EN SU FORMA (§11)** … Umbral derivado: **falla ⟺
  `w₀/k > 0,9529 − 2,19/k`**, o sea la zona de falla **se encoge**: queda fuera de la franja
  media desde `k ≥ 15`…», mientras que el propio `iteracion_MW` §11 ya lleva arriba
  «**La inferencia global de esta sección está retirada**». Dos afirmaciones contradictorias en
  los dos archivos que se leen primero. Y mi G8/G10 la contradicen con medición: `w₀/k = 0,5`
  satura a `k = 8`.
- `MAPA.md` §5 («Ruta actual», línea ~227) sigue diciendo «**Abierto concreto:** transportar
  esta cota a los pesos reales, con grados, bajos, anclas y el `J0` de la celda», sin la
  refutación. La actualización del 05/09 sólo entró en `MAPA.md` §1.

**Arreglo:** un `grep -n "0,9529\|RESUELTO EN SU FORMA\|Abierto concreto"` y reescritura de esos
tres lugares.

### GRAVE 5 — «Cuenta del modelo por filas» sin decir que el modelo **tampoco** acota el producto sin condicionar

§5 dice que `0,771553` «no es una cota ya demostrada para el producto **completo condicionado**».
La restricción sugiere que el problema es el condicionamiento. Medí el producto **sin
condicionar** (`J0 = ∅`), en el tope (G6/G9):

```
  k :   6      7      9     10     11
  F(c)/F(a) / 1,2071^ℓ :  2,6636  2,7537  2,8825  2,9179  2,9946
```

O sea el producto real excede la cota por filas por un factor que **crece con `k`** ya con
`J0 = ∅`. Ajustes hechos según el criterio 3, con las dos formas antes de leer:

```
  polinómico   exceso ~ k^{0,186}     rms(log) = 0,0032
  exponencial  exceso ~ 1,0228^k      rms(log) = 0,0048   ⟹ X_sharp real = 0,7878
```

Con 5 puntos en menos de una década **los dos ajustes son indistinguibles**; el polinómico
ajusta mejor y sería la lectura benigna (corrección `C log k/k`, como la del tope `a/b`), pero
la nota no puede declarar `0,771553` sin este control. Evidencia a favor del modelo: la
diferencia `x_top^{a/c}/k − x_top^{a/b}/k` va `−0,01110, −0,01217, −0,01385, −0,01461, −0,01500`
para `k = 6,7,9,10,11`, y el modelo por filas predice `0,771553 − 0,792481 = −0,020928` (G7).
Es consistente, no concluyente.
**Arreglo:** agregar a §5 el exceso medido, los dos ajustes y el criterio; y escribir
`X_sharp ≤ 0,771553` como límite, no como cota a `k` finito (ver MENOR 2).

---

### MENOR 1 — `N_ℓ` contradice a `iteracion_MW` §2 y la nota no lo dice

> «Sea `N_ell=|Omega \ T|` … si `Omega` excluye `J0`, es `|Omega|-(ell-|J0|)`»

Es correcto (G3: medido en 18 combinaciones `|J0| ∈ {0,1,2,3}`, `ℓ = |J0|..k−1`), y `N_ℓ` sí es
independiente de `T` a nivel fijo (G2 lo verifica con `assert`). Pero `iteracion_MW` §2 define
`m_ℓ := m_Ω − ℓ`, que **es incorrecto para `w₀ > 0`** (difiere en `w₀`). Cancela en todos los
cocientes y se absorbe en `1+O(k/m)` dentro de `ē`, así que no rompe nada — pero la nota corrige
en silencio un enunciado de la nota que dice reparar.

### MENOR 2 — `X_sharp ≤ 0,771553` es el límite, no la cota a `k` finito

Con `ℓ ≤ k−1` filas: `x/k ≤ ((k+1)+2(k−1)log₂((1+√2)/2))/(2k) = 0,771553 + 0,2285/k`. A `k = 20`
son `0,7830`. No cambia la conclusión (`< 0,870`), pero el número que la nota compara contra los
umbrales debería llevar el término.

### MENOR 3 — «nunca es peor» es por peso, no por familia

> «Esto nunca es peor que la cota anterior porque `F(c_w)² ≤ F(1) F(b_w)`.»

La desigualdad es **para el mismo `w`**. Las dos rutas cierran familias **distintas** (`a,b,1`
contra `a,c`), así que el máximo sobre la familia no queda comparado por ese argumento. Lo medí
y da a favor (G4: `a/c < a/b` en 4 rebanadas y todos los niveles) — pero es medición, no prueba.

### MENOR 4 — la familia `a/c` tiene `2^{Θ(k)}` nodos

La condición de cierre es `max` sobre todas las palabras en `{a,c}` desde cada semilla: a nivel
`ℓ` hay `≈ 2^{k−ℓ}` nodos. A `k = 8` son 502 y se enumeran; a `k = 20` no. Ni la nota ni `MW`
dicen que la hipótesis de (C-raíz) es un máximo sobre un conjunto exponencial, ni proponen cómo
acotarlo sin enumerar. Es el mismo problema que (SW-2w) tuvo con `t` grande.

### MENOR 5 — el tipo tiene que ser tal que `w(T,π)` esté bien definido, y no se dice

Para que `Σ_T Σ_π N_T(π) w(T,π)` cuente cada `R` exactamente `ℓ+1−w₀` veces, `w` tiene que ser
función del **tipo** de `R` invariante bajo cuál vértice se saca último (si `w` dependiera del
conjunto etiquetado `R`, `w(T,π)` no está definido). Ni `MW` §1 ni la nota lo enuncian. En mi
G2 uso pesos función del **estado**, que sí lo cumple. Es escritura, pero es escritura que falta.

### MENOR 6 — la cabecera del 05/09 se lee ambigua

> «la demanda uniforme del §5 es **falsa** para todos los J0 gráficos admisibles»

Lo refutado es «la demanda **uniforme sobre todos** los `J0`», no «la demanda es falsa **para
cada** `J0`». Con la redacción actual se lee lo segundo, que sería más fuerte y es falso
(G8: `|J0|=3` a `k=8` da `1,0616`, y la mayoría de los `J0` de tamaño 4 no saturan).

### MENOR 7 — `p` variable por paso: probado, no testeado

§4 afirma «incluso con `p` variable por paso». La prueba lo cubre (el lema es por paso), pero
`perfiles_filas()` fija un `p` por camino (`for width …, p in (0.456,0.5,0.544)`), así que la
corrida no cubre lo que la frase promete. Mi G5 usa `p` aleatorio por perfil, tampoco por paso.

### MENOR 8 — «24564 perfiles» y «622 nodos» no son cantidades comparables entre sí

Ambos son conteos de nodos de árboles binarios truncados (`12·(2^{11}−1)` y `120+502`), no
tamaños de muestra estadística. Aparecen en `CLAUDE.md` y `MAPA.md` como si midieran cobertura.

---

## 3. Respuesta a las cinco preguntas del encargo

**(1) (A-raíz).** Correcta y ajustada. La cota `|E_f| ≤ Σ_T √(e_T b_w(T)) ≤ √(ē_ℓ)F_ℓ(c_w)` es
exacta en el primer paso (CS por tipo) y sólo pierde en `e_T ≤ ē_ℓ`; medido, la primera CS no
está floja (`0,8976`). El dominante `|f| ≤ w` está bien usado en numerador (`w̄ = M_{ℓ+1}`) y
denominador (`w = w̄ = M_{ℓ+1}`), y con eso el error de los dos lados tiene la misma cota, que
es lo que (B-raíz) necesita. `N_ℓ = |Ω∖T|` es independiente de `T` a nivel fijo (verificado) y
vale `m_Ω − (ℓ−|J0|)` con `J0` **fuera** de `Ω` — la fórmula de la nota, no la de `MW` §2
(MENOR 1). La identidad de doble conteo se mantiene **con admisibilidad** (69/69, `2,9e-15`).

**(2) (B-raíz) y (C-raíz).** La recursión y la inducción son correctas. La familia cerrada bajo
`a` y `c` **sí alcanza**: el paso consume exactamente `F_ℓ(a_w)` y `F_ℓ(c_w)`, los dos nodos de
nivel `ℓ`; `b_w` y `1` **dejan de hacer falta** (ése es el punto de la reparación, y es real).
El arranque en el `J0` real está bien tratado como implicación (`ε_{w₀}=0` porque hay un solo
`T`), pero la hipótesis que necesita **es falsa donde se la midió**: `MW` §11 daba
`x_max/k=(ℓ+2)/k` y un umbral `w₀/k > 0,9529 − 2,19/k` que dejaba la franja media a salvo desde
`k ≥ 15`; eso está retirado, y mi G8/G10 lo refutan sin asintótica (`w₀/k = 0,5`, `k = 8`,
rebanada central, 58 testigos gráficos). `ε_ℓ ≤ exp(Σ t_j)−1` **sí** es la forma que hace falta:
con `t_j ≤ m^{−δ}` y `Θ(k) = Θ(log m)` niveles queda `O(k m^{−δ}) = o(1)`; lo que no tolera
`Θ(k)` niveles es la **vara**, que pide `4Σ_ℓ u_ℓ ≤ 0,94143^r`, y eso la nota lo dice.
El contraejemplo `ca` es legítimo: `c(1_compat)=√(M_{k−1})` y `a(c(1_compat))` son nodos que la
inducción **tiene** que transportar.

**(3) El lema por filas (RF).** La prueba es correcta, incluidas preservación y cota; la
verifiqué paso por paso y con 105.031 perfiles. **La hipótesis `max g ≤ Σg/2` no se cumple en el
arranque real y no se preserva con los pesos reales** — y no por un detalle: el modelo de
perfiles es una **relajación sin dirección garantizada** (borra `d_a`, `d_b`, el conteo de bajos
y el `J0`, y esos borrados mueven numerador y denominador a la vez), no una cota superior.
**Cuánto falta, cuantificado:** por fila, la hipótesis separa `1,2071` de `√2 = 1,4142`, o sea
`0,2284` bits por fila; sobre `ℓ ≈ k` filas eso es exactamente la distancia entre
`X_sharp = 0,7716` y `X = 1` que realiza la completación forzada. **La obstrucción es visible**:
es `μ(Π*_T) = 2^{−(ℓ+2)}` (patrón admisible único) en el soporte del tope, y ocurre con
`w₀/k = 0,5` en la rebanada central a `k = 8`. Lo que queda para la ruta agregada, en números:
el exceso a tapar es `(1 − 0,870)·c = 0,0679` para la vara y `(1 − 0,957121)·c = 0,0224` para el
umbral desnudo de T2 (`c = 0,5224`) ⟹ **las celdas de completación forzada tienen que llevar
masa `ν_w` a lo sumo `m^{−0,068}`** (`m^{−0,0224}` si sólo se quiere T2). Ese es el enunciado
concreto que reemplaza al transporte uniforme. *(Etiqueta de este párrafo: Cuenta mía.)*

**(4) El contraejemplo del autor.** Verificado independientemente, dígito a dígito (G1). Vale.
Implica que en (2) la familia **no** se puede podar a la cadena pura: hay que controlar las
`2^{Θ(k)}` palabras `a/c` (MENOR 4). Su peso práctico es chico (exceso `0,59 %` = `0,0085` bits)
y la nota lo dice; el hallazgo estructural, no el número, es lo que importa.

**(5) Etiquetas.** Las de la nota están bien puestas salvo §6 (*Medido*: ver GRAVE 1 y 2).
*Probado* para (A-raíz), (C-raíz) como implicación, la cancelación de cuadrados y (RF) es
correcto. *Reducción/Abierto* para el cierre es correcto. Lo que está mal es lo que la nota dejó
en `CLAUDE.md` y `MAPA.md`: GRAVE 4 (dos afirmaciones vivas ya retiradas) y las citas de
cobertura de la validación (GRAVE 2, MENOR 8). **La etiqueta de la vara, T1 y T2 no sube por
nada de esta nota**, y en eso el autor tiene razón.

---

## 4. Lo que yo haría ahora (no ejecutado)

1. Cerrar GRAVE 4 con `grep` antes de cualquier otra cosa.
2. Imprimir el `x/k` condicionado en el bloque `k==8` de `iteracion_mw_raices.jl` (una línea) y
   dejarlo como control permanente: es el estadístico del enunciado.
3. Escribir el abierto con el número: masa `ν_w` de las celdas de **completación forzada al
   tope** `≤ m^{−0,068}`. Eso es medible en el DP (fracción de estados `J0` con
   `μ(Π*)=2^{−(ℓ+2)}` en el soporte) y es lo que decide la ruta agregada.
4. No prolongar el modelo por filas hasta no tener el control de GRAVE 5 en más `k`.
