# ★★★ RAMA B: el «hueco `j ≥ 3`» es el RANGO `F₂`. Un parámetro deriva toda la jerarquía `(LOW-W)`, incluida su refutación a `j ≥ 4`

> **Qué es esto.** El ataque a la rama B (estabilidad/containers a `j=3`), que `R1_RAMAS`
> recomienda como la mejor de las ocho y que `R1_cap_en_C` mostró libre del cap en `C`.
> `R1_familia_unica` §4 dejaba el próximo paso prescrito: *«hace falta un adversario en la
> clase que maximice el conteo a `j=3`»*. Los adversarios **ya existían**; lo que faltaba era
> el **escalado** y, sobre todo, mirar **cómo** lo logran. Y ahí estaba el resultado:
>
> > **el conteo de `(LOW-W)` a nivel `j` es `C(m,j)/2^{r}` con `r = rank_{F₂}(A)`, y el
> > adversario en clase lo maximiza COLAPSANDO EL RANGO hasta `r ≈ 2log₂m − 6`.**
>
> Con eso, **un solo parámetro deriva**: el extremal en clase a `j=3` (`Θ(m)`), el conteo a
> `j=4` que REFUTÓ `(LOW-W)`, el exponente `2,03` medido ahí, la ley empírica
> «`64·m^{j−2}/j!`», el «un factor `m` peor por nivel», y la saturación `Σf³ ≈ 2,6m²`.
> Todo eso era, hasta hoy, seis mediciones separadas.
>
> Etiquetas: **el rango: Probado (eliminación gaussiana `F₂` exacta) / la ley: Derivada +
> verificada a 0,6–3,5 % en cuatro celdas / `hom` de `j3_m128_d9`: Probado (CP-SAT ÓPTIMO en
> las dos direcciones) / `advb` fuera de clase: Probado (testigo verificado) / «el adversario
> no puede bajar de `2log₂m − 6`»: MEDIDO, dos puntos — NO probado.**

---

## 1. El objeto, y que resultó no ser el que la nota decía

`(LOW-W)` a nivel `j` cuenta `#{W : |W| = j, wt(⊕_{i∈W} r_i) ≤ m/y}`. Medido sobre los
adversariales en clase con los tres umbrales de `R1_familia_unica` §4 (`m/15`, `m/log₂m`,
`m/4`):

```
                 host     m     C(m,3)   <=m/15  <=m/log2m    <=m/4   wt_min
                  gnp   128     341376        0          0        0       39
                  gnp   256    2763520        0          0        0       89
                  aks   256    2763520        0          0        0       91
       umbral (FUERA)   256    2763520    29881     110706   422754        1
          j3_m128_d9   128     341376     1359       1359     1359        0
         j3_m128_d19   128     341376        0          0        0       40
         j3_m256_d11   256    2763520     2793       2793     2793        0
    advb_m256_p5000    256    2763520    10841      10841    10841        0
          B_adv_m128   128     341376        0          2      130       18
          B_adv_m256   256    2763520        0          0        0       80
```

Controles: **(B-1) poder** ✓ el diente `umbral` (fuera de clase) explota con exponente `≈3`;
**(B-2) verdad** ✓ `gnp`/`aks` dan `0` en los tres umbrales, con `wt_min` creciendo (`39 → 89`).

⚠ **Y lo primero que salta, que la nota no había visto**: en los adversariales **los tres
umbrales dan el MISMO conteo** y `wt_min = 0`. O sea el conteo **no es de peso bajo: es de
peso CERO** — dependencias `F₂` exactas. `(LOW-W)` está enunciado sobre pesos bajos y lo que
los adversarios explotan es el **núcleo**.

Y peso cero a nivel `j` es exactamente *«vectores de peso `j` en `ker_{F₂}(A)»*, porque
`⊕_{i∈W} r_i = A·1_W` sobre `F₂`.

## 2. ★★★ La ley: el conteo es `C(m,j)/2^{rank}`

Si `ker(A)` se comporta como un subespacio aleatorio de su dimensión `m − r`, la fracción de
vectores de peso `j` que caen adentro es `2^{m−r}/2^m = 2^{−r}`, o sea

```
#{ W : |W| = j,  ⊕_{i∈W} r_i = 0 }  ≈  C(m,j) / 2^{r},      r = rank_{F₂}(A) .
```

**Rangos medidos** (eliminación gaussiana `F₂`, exacta):

```
host                    m    rank F2   dim ker    #j3 peso 0
gnp                   128        126         2             0
gnp                   256        254         2             0
B_adv_m128_clase      128        126         2             0
B_adv_m256_clase      256        254         2             0
j3_m128_d9            128          8       120          1359
j3_m128_d19           128         18       110             0
j3_m256_d11           256         10       246          2793
advb_j3_m256_p5000    256         10       246         10593
```

⟹ **los hosts que consiguen conteo distinto de cero colapsan el rango a `8` y `10`**, contra
`126`/`254` de `gnp` y de `B_adv`. Y `j3_m128_d19` (rango `18`) da `0`: la predicción es
`C(128,3)/2^18 = 1,3`, o sea cero redondeando. ✓

## 3. ★★★ Y con eso se derivan SEIS mediciones separadas del repo

El rango medido es **exactamente** `2log₂m − 6`:

```
   m     rank medido    2log2(m) − 6
 128           8             8,0
 256          10            10,0
```

Poniendo `2^r = m²/64` en la ley del §2 sale `C(m,j)/2^r ≈ 64·m^{j−2}/j!` — **que es
literalmente la «ley cerrada» que `R1_j4_refuta` había medido y declarado empírica.** Contra
los números que el repo tiene guardados:

```
nivel   predicho C(m,j)/2^r      medido en el repo         error
j=3, m=128        1334            1359 (esta nota)          2,0 %
j=3, m=256        2699            2793 (esta nota)          3,5 %
j=4, m=128       41672           42089 (R1_j4_refuta)       1,0 %
j=4, m=256      170696          171747 (R1_j4_refuta)       0,6 %
Σf³/m², m=128      2,54            2,56 (R1_dualidad_tensor) 0,8 %
Σf³/m², m=256      2,60            2,68 (R1_dualidad_tensor) 3,0 %
```

⟹ **un solo parámetro explica todo el cuadro**, y de paso:

- **el exponente `2,03` medido a `j=4`** es `C(m,4)/2^r ∝ m⁴/m² = m²`: exponente **2**, exacto.
- **el «un factor `m` peor por nivel»** es `C(m,j+1)/C(m,j) ≈ m/(j+1)`: aritmética, no fenómeno.
- **la REFUTACIÓN de `(LOW-W)` a `j ≥ 4`** (que el repo tiene con host certificado) es la misma
  ley: `C(m,4)/2^r = Θ(m²)` contra el presupuesto `m·polylog`.
- **por qué el salto está en `j=3`**: es donde `C(m,j)` cruza `2^r·m`. Con `2^r = m²/64`,
  `C(m,j)/2^r` vale `o(m)` para `j<3`, `Θ(m)` en `j=3` y `Θ(m^{j−2})` creciendo para `j≥4`.
  ⚠ Con precisión: esto **no** contradice el §3 de `R1_familia_unica` («el hueco es
  CUALITATIVO»), que hablaba del **mecanismo** —los gemelos son una equivalencia y los
  triángulos no— y sigue en pie. Lo que ahora está derivado es el **conteo**.

## 4. ⟹ La rama B cambia de pregunta, y la nueva es UN ESCALAR

```
ANTES  «¿pueden las 2^w clases de patrón estar desbalanceadas a orden sqrt en un C-Ramsey?»
       -- una pregunta de anti-concentración conjunta, vaga, sin instrumento
AHORA  «¿cuán bajo puede ser rank_{F2}(A) para un grafo C-Ramsey?»
       -- un escalar, con respuesta medida (~2log2 m - 6) y con literatura propia
```

Todo `(LOW-W)` es consecuencia de ese escalar. Y el enunciado que la rama B querría es:

> **(RANK-R)** Para todo `G` `C`-Ramsey de `m` vértices, `rank_{F₂}(A(G)) ≥ ρ(C)·log₂ m` —
> o, en la forma que el paper necesita, `2^{rank} = Ω(m²/polylog)`.

⚠⚠ **Y esto hay que chequearlo contra la literatura ANTES de trabajarlo** — es la regla del
repo (*«ya está en la literatura» es una AFIRMACIÓN*), y acá hay señal fuerte de que el objeto
tiene dueño: la línea **rank-Ramsey** (grafos de rango bajo sobre `F₂`/`R` sin clique ni
independiente grande) es un tema activo, con trabajo reciente de Beniamini–Nisan y otros. El
primer movimiento de la rama B es **leer**, no computar.

## 5. ⚠⚠ Dos correcciones al estado, y una toca al §6 del paper

### (a) `advb_j3_m256` está FUERA DE CLASE — y es el host estrella de §6

Testigo verificado arista por arista: **`α ≥ 24` contra el cap `2,5·log₂256 = 20`**. Vale para
las dos versiones (`piso3000` y `piso5000`). Y es el host que `R1_dualidad_tensor` §3 llama
*«el supresor de (B): EL objeto más tensorial del repo»* (`D/m⁵ = 249`, la fila más extrema de
su tabla). ⟹ **esa fila no puede usarse como evidencia en clase**, y §6 del paper tiene que
citar `j3_*` (que sí está en clase) en su lugar.
*(Es el mismo género que el bug de `2com` que cazó el gate: un host citado como en-clase que
no lo está. Tercera vez en el repo.)*

### (b) `CLAUDE.md` dice que estos hosts están certificados, y no todos lo están

La línea *«los j3/advb/B_adv ya están certificados»* es cierta para `B_adv` y `gnp`
(`certificacion_hom.json` y `B_adv_certificacion_hom.json`), y **falsa para `j3_*` y
`advb_*`** — no aparecían en ningún archivo de certificación. Certificados ahora:

```
j3_m128_d9    omega=9 (OPTIMO)  alpha=13 (OPTIMO)  hom=13  <= 17,5   DENTRO de la clase
j3_m128_d19   omega=10(OPTIMO)  alpha=10 (OPTIMO)  hom=10  <= 17,5   DENTRO de la clase
advb_m256     alpha >= 24 (testigo verificado)              > 20     FUERA
j3_m256_d11   omega,alpha >= 21 ambos UNSAT (CP-SAT)         <= 20    DENTRO  ✅ 22/08
```

★ Y el `j3_m128_d9` es, por sí solo, un objeto interesante: **rango `F₂` = 8 sobre `m = 128`
vértices y `hom = 13` certificado óptimo**. O sea rango `F₂` casi mínimo **es compatible con
`C`-Ramsey** — que es justo lo que hace que `(RANK-R)` sea una pregunta y no un corolario.

★★ **Y el `j3_m256_d11` quedó DENTRO, en local, el 22/08 — y la lección es de instrumento.**
Estaba «sin decidir → VM» desde el 17/08 porque se lo atacaba **maximizando** `α` (greedy
daba 19 contra el cap 20, y CP-SAT tenía que cerrar el gap hasta el óptimo). Pero la pregunta
de clase no necesita el valor: necesita el **umbral**. En modo **decisión** —*¿existe clique o
independiente de tamaño 21?*— dio **UNSAT en las dos direcciones en 1,6 s y 5,0 s**. Cinco
días de cola de VM por una pregunta mal formulada. `codigo/certificar_clase.py`.
⟹ con esto la afirmación estrella del §6 del paper (*el 100 % de la inflación adversarial vive
en `D`*) tiene **dos órdenes certificados**, `m = 128` y `256`, en vez de uno.

## 6. Alcance, dicho

- **La ley del §2 está verificada en cuatro celdas** (`j = 3,4` × `m = 128,256`) a `0,6–3,5 %`.
  Es una ley de *conteo* bajo la hipótesis «el núcleo se comporta como subespacio aleatorio»;
  los hosts la cumplen, pero no está probado que un adversario no pueda concentrar pesos bajos
  en el núcleo y batirla (`advb` la excede `3,9×` — y está fuera de clase, lo cual es
  consistente con que salirse de la clase es lo que permite concentrar).
- **`r ≈ 2log₂m − 6` son DOS puntos**, o sea un doblaje. La regla del repo aplica en pleno: no
  es una asintótica. Lo que decide es un adversario que minimice el rango con `hom`
  certificado, a `m = 512, 1024` — **cómputo, va a la VM.**
- El `−6` de `2log₂m − 6` es la constante que el adversario alcanzó, no un techo probado.

## 7. Código

```
codigo/R1_ramaB_j3_escalado.py   el conteo a j=3 con los tres umbrales, criterios
                                 (B-1)..(B-5) prefijados, controles de poder y verdad.
codigo/certificar_hom.py 150 j3_m128_d9.txt j3_m128_d19.txt   las certificaciones de §5(b)
(el rango F2 y la ley del §2: eliminación gaussiana exacta, sesión 22/08)
```
