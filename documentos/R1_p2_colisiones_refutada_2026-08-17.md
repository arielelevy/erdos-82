# R1 — La ruta de COLISIONES para (P-2) está refutada, y el Lema 7 hay que re-leerlo

> **Qué es esto.** El `MAPA` recomendaba, como próximo paso de R1, la opción **A: (P-2) por
> colisiones** — la reducción `∫|Φ|² = #{(T,T') : d(T)=d(T')}` (Parseval, exacta) más
> Cauchy–Schwarz, apoyada en la literatura de *«C-Ramsey graphs have many distinct
> degrees»*. **La reducción es correcta; la desigualdad que la consume no sirve, y no por
> una constante: pierde `≈ y^{(y−2)/4}`, que es superpolinomial en las escalas que R1 usa.**
>
> Y el mismo instrumento —el piso de fluctuación— produce un segundo resultado, que va en
> la dirección contraria y vale más: **la ventana operativa tiene techo `y ≲ 1,3·√m`
> derivado, y el certificado del Lema 7 vive justo pasando ese techo**, así que la
> refutación «`λ` no controla el conteo a escala fija» **no está establecida dentro de la
> ventana**.
>
> Etiquetas: **Probado / Derivado / Verificado / Abierto / Refutado**.

---

## 1. La cuenta que decide, antes de medir

La ruta A encadena dos cosas:

```
(i)  ∫_{[0,1)^y} |Φ|² dθ = #colisiones        Parseval, EXACTA  (no se toca)
(ii) ∫_R |Φ| ≤ |R|^{1/2} (∫_R |Φ|²)^{1/2} ≤ √(#colisiones)     ← acá muere
```

Para que (ii) sirva hace falta `√(#colisiones) ≪ N_y`. Las dos cantidades son **lineales en
`C(m,y)`**, porque bajo un CLT local sobre el vector de grados

```
#colisiones / C(m,y)²  ≈  p_col = 2·(Σ_d b_d²)^y            b_d = C(y−1,d)/2^{y−1}
N_y        / C(m,y)    ≈  p_eq  = 2·Σ_{d : yd par} b_d^y
```

y entonces la razón que gobierna todo,

> **`razón_CS = √(#colisiones)/N_y ≈ √(p_col)/p_eq`**,

**no contiene `m`, y no contiene al host**: es una función de `y` sola. Su tamaño:

```
y                 4       6       8      10        forma cerrada
√(p_col)/p_eq   1,72    5,57   21,42   93,62      ≈ y^{(y−2)/4}   (acuerdo 7 %)
```

⟹ si la cuenta es cierta, **ninguna elección de `m` y ningún host salvan la ruta A**, y en
las escalas de R1 (`y ~ log m` … `√m`) el precio es descomunal: `y=20` cuesta `3,4·10⁵`.

## 2. Medido — `codigo/R1_p2_perdida.jl`

Conteo **exacto** de perfiles sobre todos los `y`-subconjuntos (`Σ_p c_p = C(m,y)`
verificado por construcción); `N_y` **exacto**:

```
 host      m   y     #conj   #perfiles     #colisiones     N_y   razón_CS   pred
 gnp      20   4      4845          54          559659     619       1,21   1,72
 gnp      24   4     10626          54         2574874    1317       1,22   1,72
 aks      24   4     10626          54         2711992    1325       1,24   1,72
 gnp      20   6     38760        4795         1141364     238       4,49   5,57
 gnp      24   6    134596        6347        10734960     653       5,02   5,57
 aks      24   6    134596        5994         9484088     524       5,88   5,57
 gnp      20   8    125970       66136          487084      20      34,90  21,42
 gnp      24   8    735471      228272         7869099     125      22,44  21,42
 aks      24   8    735471      246243         5714229      36      66,40  21,42
 gnp      24  10   1961256     1593646         3112044       5     352,82  93,62
 umbral   24  10   1961256         512     13134298320     484     236,79  93,62
```

**(C-3) dispara, las tres condiciones**: `razón_CS > 1` ya en `y = 4`; **crece monótona** en
`y` (`1,2 → 5,0 → 22 → 350`); y es **independiente de `m`** (`y=4`: `1,21` contra `1,22`;
`y=6`: `4,49` contra `5,02` contra `4,96` contra `4,72` en `m = 20,24,28,30`).

⟹ **la ruta A está REFUTADA como está escrita.**

### ★ Y por qué la literatura de «muchos grados distintos» no la puede salvar

El discriminante que la nota original identificaba —*el número de vectores de grado
distintos que el host realiza*— **es real**: `gnp` realiza `1.593.646` perfiles a `m=24,y=10`
y `2cliques` realiza `10`. Pero eso no es lo que falla:

> **`gnp` es el host que MAXIMIZA los perfiles distintos, y ya falla la cota por 350×.**

O sea que **la verdad no pasa el criterio**, y la regla del repo dice qué se concluye:
*si la verdad no lo pasa, el criterio está mal.* Ningún teorema del tipo «un `C`-Ramsey
realiza muchos vectores de grados distintos» puede arreglar (ii), porque el óptimo de esa
propiedad ya la incumple. **La reducción a colisiones no es un puente a literatura externa.**

### ⚠ Dos instrumentos que NO funcionaron, y hay que declararlo

- **(C-1) el control de dientes falló, y estaba mal pensado.** `2cliques` da `razón_CS` de
  `1,09–1,49`, o sea **mejor** que los sanos. No es una anomalía: la degeneración infla
  `N_y` (`627.396` conjuntos regulares a `m=24,y=10`) tanto como infla las colisiones, así
  que la **razón** no discrimina. Lo que discrimina es `#perfiles`, no `razón_CS`. La
  lectura de §2 no depende de este control (es una medición directa de dos cantidades
  exactas, no un detector que pueda estar ciego), pero el criterio como lo escribí no servía.
- **(D-1) el MC del `L²` a 400 muestras no es legible.** `E_θ[|Φ|²]` es exactamente
  `#colisiones` (θ uniforme), así que el MC se auto-calibra — y **falla el control**: excede
  el conteo exacto hasta `+137 %` en `y=6`. Varianza de cola. ⟹ **la fracción de masa en los
  picos y la ganancia por localizar quedan SIN MEDIR** (la corrida previa con caja de
  `3/(2π√y)` tampoco valía: esa caja captura `≈1,7σ` por coordenada, o sea `~0,6` de la masa
  del pico a `y=6`).

**Pero la localización tampoco alcanza, y eso sí se deriva.** El pico es auto-consistente:
altura `Φ(0) = C(m,y)`, y su `L¹` **es** el término principal, luego su medida es
`≈ N_y/C(m,y) = p_eq` y su masa `L²` es `≈ C(m,y)·N_y`. Entonces

```
√(masa L² del pico) / N_y  =  √(C(m,y)/N_y)  =  p_eq^{−1/2}  ≈  y^{y/4}
```

⟹ **Cauchy–Schwarz sobre cualquier región cuya masa `L²` sea comparable a la del pico
pierde el mismo factor.** Y con momentos `2k` es peor todavía: la contribución del pico da
`(C^{2k}·p_eq)^{1/2k} = C·p_eq^{1/2k}`, que hay que comparar con `C·p_eq`, y
`p_eq^{1/2k} ≫ p_eq` para todo `k ≥ 1`. **Ningún `L^p` global sirve: el pico hay que
EXCISARLO, y ahí Parseval ya no aplica.** Es la estructura de arcos mayores/menores del
método del círculo, o sea que la ruta que queda en pie es la que la nota de lemas ya
señalaba: **diferenciación de Weyl sobre `Φ` directamente**.

## 3. El objeto está bien; es la cota la que falla — `codigo/R1_p2_generico.jl`

Con `θ` uniforme se mide el error genérico de verdad, `E_θ[|Φ|]`, contra `N_y`:

```
 host    m   y     N_y   razón_CS   razón_L1gen         (y = 6 fijo, m creciente)
 gnp    20   6     238       4,49          1,93
 gnp    24   6     653       5,02          1,04
 gnp    28   6    1629       4,96          0,91
 gnp    30   6    2747       4,72          0,85
 aks    20   6     182       5,75          2,19
 aks    30   6    2739       5,08          1,25
```

> **(D-2) dispara**: el **objeto** mejora con `m` y cruza `1`; la **cota** se queda plana en
> `≈5`. La que falla es la desigualdad, no el grafo.

⚠ **`razón_L1gen` es una COTA INFERIOR** del error genérico (el MC uniforme no ve los picos
angostos), así que **no certifica que (P-2) valga**. Sirve exactamente para lo contrario:
para mostrar que la cota está lejos del objeto.

## 4. ★ El techo `y ≲ 1,3·√m` — **Derivado**, y explica el `√m` medido

El error genérico no puede bajar del **piso de fluctuación** `√(Φ(0)) = √(C(m,y))` (el mismo
piso que este repo ya documentó cuatro veces, y que es lo que `(P-2′)` pide como blanco:
`m^{y/2}·polylog ≈ √(C(m,y))·polylog`). Entonces el blanco de `(P-2′)` es **no vacío** sólo
si el piso está por debajo del término principal:

```
√(C(m,y)) ≪ C(m,y)·p_eq   ⟺   C(m,y) ≫ p_eq^{−2}   ⟺   m ≳ (π/2e)·y²  ⟹  y ≲ 1,3·√m
```

**Verificado con los conteos exactos** (`main/piso = C·p_eq/√C`):

```
m = 20    y=4: 8,9    y=6: 1,21   y=8: 0,06        cruce entre 6 y 7   (1,3√m = 5,9)
m = 24    y=4: 12,8   y=6: 1,78   y=8: 0,15        cruce ≈ 7           (6,5)
m = 28    y=4: 17,3   y=6: 2,65                     cruce ≈ 7          (7,0)
m = 30    y=6: 3,57                                                    (7,2)
```

⟹ **el extremo `√m` del techo medido `y* ~ m^{0,51–0,67}` deja de ser empírico**: es donde
el piso de fluctuación de `Φ` cruza el término principal. Arriba de `1,3√m` la arquitectura
`(P-1)+(P-2′)` **no afirma nada**, no porque falle sino porque su blanco es vacío.

⚠ Y el **paridad** entra acá otra vez: para `y` impar sólo los `d` pares dan vector
constante, así que `p_eq` cae `≈4×` y el cruce se adelanta. Es la misma aritmética `mod 4`
del Lema 8 y de la regla de redondear `y ≡ 1 (mod 4)`, apareciendo en el techo.

## 5. ★★ Re-lectura del Lema 7 — su certificado vive PASANDO el cruce

El Lema 7 refutó «`λ` chico ⟹ el conteo a escala `y` alcanza su predicción» con dos
adversarios a `m = 28` que hunden `y = 7` por `45×` y `110×` teniendo `λ` en el rango de
`gnp` y `hom = 6` certificado. **La refutación de ese enunciado literal sigue en pie.** Pero
su tabla, leída con el techo de §4 (`m=28 ⟹ ventana y ≤ 6`), dice algo distinto:

```
                    y=4    y=5    y=6  |  y=7    y=8    y=9
advlibre_28        1,38   1,51   0,81  | 0,02   0,95   3,42
advcramsey_28      1,35   1,63   0,75  | 0,01   1,47   2,84
                   └──── DENTRO ────┘  └──── FUERA de la ventana ────┘
```

> **Dentro de la ventana el adversario no hundió nada**: `ϱ ∈ [0,75, 1,63]`. El `110×` está
> en `y = 7`, que a `m = 28` es `1,32·√m`, o sea **justo donde el piso alcanza al término
> principal** — y ahí un hundimiento de `110×` es **compatible** con que `(P-2′)` valga
> (a `m=28, y=7` el piso es `5,9×` el término principal: la cancelación que hace falta para
> `ϱ = 0,01` cabe holgada dentro de lo que `(P-2′)` permite).

⟹ **corrección de etiqueta, y es la que hay que propagar**: *«`λ` no controla el conteo a
escala fija» está refutado FUERA de la ventana operativa; DENTRO de la ventana no hay
evidencia en contra.* La consecuencia arquitectónica es grande, porque el Lema 7 era lo que
forzaba pasar de «toda escala anda» a «alguna escala anda» —y el enunciado existencial
**obliga a usar el acoplamiento entre escalas**, que es lo caro—:

```
si dentro de la ventana un adversario SÍ hunde una escala   ⟹ (P-2) tiene que ser
                                                              existencial en y (caro)
si NO puede                                                 ⟹ (P-2) puede ser POR ESCALA
                                                              (mucho más barato)
```

⚠ **Y el experimento del Lema 7 no puede decidirlo**, porque a `m = 28` la ventana es
`2,5·log₂28 ≈ 12` contra `1,3√28 ≈ 7`: **está vacía**. Con `m = 28` no hay ninguna escala
que sea simultáneamente `ω(log m)` y `≤ 1,3√m`. Hace falta `m` donde la ventana exista:

```
m = 256    banda ≈ [10, 21]      m = 1024   banda ≈ [13, 42]
```

## 6. Lo que queda, y el próximo paso

```
A. (P-2) por colisiones         ★ REFUTADA acá. Pierde y^{(y−2)/4}, m-independiente, y el
                                  host óptimo (gnp) ya la incumple. NO REABRIR la version
                                  con Cauchy-Schwarz/L^p global.
B. cerrar el paso de banda       sigue barato, sigue sin decidir nada
C. (CASI-GEMELOS) de frente      intacto
D. ★ NUEVO — ¿es (P-2) POR ESCALA?  correr el adversario del Lema 7 a m = 256..1024 con y
                                  DENTRO de la ventana [2,5 log2 m , 1,3 sqrt m], con hom
                                  certificado por CP-SAT y control de poder. Decide si la
                                  arquitectura es por-escala o existencial en y, que es la
                                  diferencia entre una prueba de Weyl y una prueba con
                                  acoplamiento entre escalas.
```

**Recomendado: D.** Es la única de las cuatro que cambia la forma del teorema a probar, es
un experimento acotado, y todos sus instrumentos ya existen y ya están pagados
(`certificar_hom.py` para el `hom`, el recocido de `R1_ley_intercambio.jl` como empujador,
el control de poder de la jornada del 17/08).

## 7. Código

```
codigo/R1_p2_perdida.jl     razon_CS exacta contra la prediccion; criterios (C-1..C-5)
codigo/R1_p2_generico.jl    el objeto contra la cota, con theta uniforme; criterios (D-1..D-4)
codigo/resultados_R1/p2_perdida.log · p2_generico.log
```
