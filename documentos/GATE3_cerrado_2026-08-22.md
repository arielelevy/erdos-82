# Gate 3, CERRADO: 2 bloqueantes + 7 graves + 8 menores — y tres de ellos MEJORARON el paper

> **Qué es esto.** El cierre de los hallazgos del tercer gate adversarial sobre
> `paper/unificado/main.tex`. Compila limpio (0 errores, **0 overfulls**, 33 pp) y el
> **PDF renderizado** está verificado con pypdf (0 comandos crudos, 0 `frac`/`ceil` sueltos
> — los 19 hits son las palabras inglesas «ceiling»/«fraction»).
>
> Etiquetas: **cada arreglo lleva la suya abajo. Tres pasaron de «arreglar el texto» a
> RESULTADO NUEVO.**

---

## 1. ★★ Los tres que mejoraron el paper, no sólo lo corrigieron

### (a) La §8 dejó de ser condicional — **Lema E0, nuevo**

El cargo era doble y los dos lados eran ciertos: el testigo (el estrella `K_{1,m-1}`)
**está fuera de clase** (`α = m−1`, `hom/log₂m = 14,4`), y la afirmación «ninguna de las dos
hipótesis está implicada por Ramsey» es **falsa**. Derivación, dos líneas:

```
(B^2)_uu <= 2 d_u + 2 (d_u/2e)^2 sum_w d_w^2      [(a+b)^2 <= 2a^2 + 2b^2]
         <= 2 d_u + 2 d_u^2 Delta / (2e)          [sum d_w^2 <= Delta * 2e]
         <= 2m + 2m/q                             [d_u, Delta <= m;  2e = q m(m-1)]
||B||_F^2 = sum_u (B^2)_uu <= 2m^2 + 2m^2/q
y Erdos-Szemeredi da  q = Omega(1/(C log C))  en clase  ==>  c = O(C log C).
```

⟹ **la §8 es incondicional dentro de la clase**; sólo hereda la dependencia en `C`, que
`rem:quantifier` ya obliga a rastrear. Y el estrella queda **explicado por la misma cota**:
tiene `q = 2/m`, así que `O(m/q) = O(m²)`, que es justo su `(B²)_cc`. Es la densidad y nada
más lo que separa los dos casos.

**Medido** (`codigo/gate3_s8_hipotesis.py`, criterios (S-1)…(S-4) prefijados, cadena
verificada **término a término**, `hom` exacto por CP-SAT):

```
                  host    m      q  max(B2)uu     /m   2m/q   hom  hom/log2m
              G(m,1/2)   96 0.4893       25.0   0.26  392.4     9       1.37
  G(m,1/2) + dominante   96 0.4989       24.8   0.26  384.8    10       1.52
    G(m,1/2) + grado 1   96 0.4783       24.8   0.26  401.4    10       1.52
    estrella K_{1,m-1}   96 0.0208     2280.0  23.75 9216.0    95      14.43   <- FUERA
```

### (b) La banda de `(LOW-W)` tenía una mitad sin cubrir, y también es gratis

`(LOW-W)` se enuncia con `|f_W|`, así que a `j = 2` incluye `f_W = −1`: los
**anti-gemelos** (`r_i ⊕ r_j = 1`). El argumento del paper («los gemelos son una relación de
equivalencia y una clase de gemelos es homogénea») **sólo cubre la mitad `+1`**, y
anti-gemelo **solo** no es transitivo (dos anti-gemelos de un tercero son gemelos entre sí).

★ **Reparación**: `{0, 1}` es **subgrupo** de `F₂^m`, así que `r_i ⊕ r_j ∈ {0,1}` **sí** es
equivalencia. Cada clase es la unión de dos clases de gemelos, cada una independiente, con
todas las aristas cruzadas: un **bipartito completo**, o sea `≤ 2α ≤ 2·hom`. **El caso
exacto sigue gratis, con un factor 2 — y el factor 2 es AJUSTADO (`K_{a,a}` lo realiza).**
Verificado exhaustivamente en `codigo/gate3_antigemelos.py`, (T-1)…(T-4).

### (c) Bukh–Sudakov Lemma 2.2: yo lo había atribuido de más, y el enunciado real es MEJOR

Leído el enunciado exacto (`borisbukh.org/distinct-degrees.pdf`, transcrito):

> *A graph `H` of order `n` is **`c`-diverse** if for every `x` there are at most `n^{1/5}`
> vertices `y` with `|N(x) Δ N(y)| < cn`.* **Lemma 2.2**: `hom(G) ≤ C log n`,
> `K = ⌈c₂C log(C+1)⌉`, `m = 8^{−K}n`, `c = 1/K` ⟹ `G` tiene un inducido `c`-diverso de
> orden `≥ m`.

⟹ el exponente es **`1/5` FIJO**, no «`m^ε` para todo `ε`» como decía el paper. Y eso
**fortalece** el argumento: el conteo es `O(m^{6/5})` contra el presupuesto
`O(m·polylog m)`, o sea la banda a `j=2` está abierta **por una potencia genuina de `m`, no
por un `ε`**.

## 2. Los demás, en una línea cada uno

```
BLOQUEANTES
 [B-1] «C = 2 es el palomar trivial» FALSO -> testigo de 12 vertices, cociente 3 > 2, y NO
       EXISTE palomar a ningun C (restringirse a la clase recalcula los grados).  CERRADO
 [B-2] C_0 = 4,546 dependia de eta~ = 0,9 no definido -> ahora C_0(eta~,theta) con
       «C_0 < 4,82 para todo eta~ < 1» como enunciado limpio + tabla de valores
       (rem:C0value). Propagado a: abstract, intro, Tabla 1, fig_cap, prob:window,
       rem:direction, §7, §12.                                                    CERRADO

GRAVES
 [g-1] §8 «ninguna implicada por Ramsey» + estrella fuera de clase   -> §1(a), Lema E0
 [g-2] BS Lemma 2.2: exponente 1/5 fijo, no m^eps                    -> §1(c)
 [g-3] §7 «las dos cotas de primer momento coinciden» FALSO para G_2 -> coinciden solo en
       C = 2 (h = 1/2). A C = 4,546: clique 4,55 log2 m vs indep 1,04 log2 m. Reescrito: G_2
       satura la cota que ATA (la de clique), y la otra queda floja.               CERRADO
 [g-4] Tabla 1 decia «proved» de un numero con parametro libre       -> ahora C_0 < 4,82
 [g-5] rem:against: cuantificador + contradiccion interna. Dos cargos, los dos ciertos:
       (i) BS/JKLY dan UN inducido con muchos grados distintos, F pide UN inducido regular
           -- no tienen por que ser el mismo;
       (ii) G(n,1/2) tiene AMBOS al mismo exponente n^{2/3} (la propia linea 118 del paper),
            asi que la diversidad NO puede obstruir F.
       Reescrito como «una lectura tentadora y por que falla». Sobrevive lo debil.  CERRADO
 [g-6] §12 «la sombra mod 2 se resolvio asi, con los two-graphs de Seidel» -- ese precedente
       NO EXISTE. Reemplazado por lo que SI es cierto: la relajacion mod 2 esta resuelta
       (Gallai), pero por algebra lineal sobre F_2, NO por estabilidad, y no sobrevive a
       Z/q con q >= 3 (no es cuerpo). bibitem{Seidel} borrado (huerfano).           CERRADO
 [g-7] §11: el 0,5224 en display leia como teorema sin enunciado -> inline, con la
       condicionalidad DENTRO de la afirmacion y «no incluimos ni el enunciado ni la prueba,
       y nada en el paper depende de esto».                                        CERRADO

MENORES
 [m-1] el resto de E[sum f_W^3] era O(m^-2) y es Theta(m^-1): falta el termino de la
       DIAGONAL v in W. E[f_W] = eps^4 + 4eps^3(1-eps)/m EXACTO, y el coeficiente 1/m
       completo es 12 eps^11 (1-eps) + 3 eps^4 (1-eps^8). Monte Carlo (400k, cinco ordenes):
       la formula corregida es mas cercana en 5/5. Es chico (1 % del termino que ya estaba
       a eps_0 = 0,474), por eso la prediccion numerica de §7 no se movio.  codigo/
       gate3_expansion_fW3.py                                                      CERRADO
 [m-2] la mitad anti-gemela de la banda                              -> §1(b)      CERRADO
 [m-3] segunda hipotesis de §8 redundante -> ahora se DERIVA sumando la primera   CERRADO
 [m-4] «slack de 2,0-3,0» leia aditivo -> es un FACTOR, 2,02 a 2,95 en las seis filas
 [m-5] fig_cap «probably false» -> «abierto, y la mejor cota disponible se queda corta por
       un factor log(1/q)»                                                         CERRADO
 [m-6] el simplectico: alpha = sqrt(m+1)-1 da 7,06/15,03, no los 8/16 reportados; y el cruce
       a C = 2,5 es m ~ 570, no 512. ⚠ Ademas Sp(2r) solo existe a m = 4^r - 1, asi que
       64/256/512 NUNCA fueron ordenes simplecticos. Reescrito con los ordenes que EXISTEN:
       m = 255 (alpha = 15 vs cap 19,99, DENTRO) y m = 1023 (alpha = 31 vs 25,0, FUERA).
       ⟹ el primer orden que podria separar es 1023, y es justo donde CP-SAT no cierra.
 [m-7] ⚠ el caveat de la ley heuristica: y ademas las DOS referencias cruzadas apuntaban al
       item equivocado -- la ley de conteo es el item (7), no el (5) ni el (6). Ahora
       las dos dicen (7) y las dos repiten «heuristica, verificada en cuatro celdas, no
       probada».                                                                   CERRADO
 [m-8] bibitems huerfanos: Seidel borrado. CKR ya no estaba. Overfulls: de 2 a 0.
       ⚠ PENDIENTE: los comentarios en castellano del bloque de slots VM (lineas 1493-1520)
       son notas de trabajo VIVAS -- salen antes de enviar, no ahora.
```

## 3. ⚠⚠ Y un hallazgo que NO es del gate: la corrida `gamma` de la VM era ARTEFACTO

Leyendo el dato mientras corría el gate: la cota inferior certificada salió **NO MONÓTONA**
en `m` — `19, 19, 18` a `m = 48, 64, 80`. `F` de un spread-1 típico no puede hacer eso.

**Causa**: `hay_testigo` resolvía **un modelo por cada `d`** en `0..d+1`, o sea hasta
**39 solves de 45 s = 1755 s para decidir un solo `k`**. El ascenso se frenaba por
**presupuesto**, no por `F`, y la pendiente `0,377` no medía nada. Es la trampa de
«barrido saturado por el techo del host», y acá el techo era el mío.

**Arreglo propuesto**: `d` pasa a ser **variable del modelo** (`D = IntVar`, `deg_i == D`
bajo `OnlyEnforceIf(x_i)`): **un** solve por `k` en vez de `d+2`.

### ⚠⚠⚠ Y el arreglo es una REGRESIÓN. Comparado SEED A SEED, que es como había que mirarlo

```
    m    seed  v1 lo  v2 lo  v1 hi  v2 hi   v1 s   v2 s   veredicto
   24   24082     14     14     15     15      1      1   igual
   24   24083     12     12     13     13      1      1   igual
   24   24084     13     13     14     14      1      1   igual
   24   24085     13     13     14     14      1      1   igual
   32   32082     16     16     17     17     19     47   igual, v2 2,5x mas LENTO
   32   32083     14     14     15     15     27     52   igual, v2 2x mas LENTO
   32   32084     15     15     16     16     26     70   igual, v2 2,7x mas LENTO
   32   32085     14     14     15     15     23     51   igual, v2 2,2x mas LENTO
   48   48083     19     18   None   None    890   1814   v2 PEOR, y 2x mas lento

  intervalos cerrados:  v1  8/20     v2  8/11   (los MISMOS ocho)
```

⟹ **el diagnóstico (presupuesto) sigue en pie; mi arreglo no era el arreglo.** Fijar `d` le
da al solver una propagación mucho más fuerte —cada vértice elegido tiene **exactamente**
`d` vecinos en `U`—; con `d` libre el modelo es flojo y el espacio más grande. El costo de
los `d+2` solves **se paga con creces en propagación**. Lo caro de la v1 no es fijar `d`:
es **barrer los `d` imposibles**.

### ⚠ Y el error de lectura que me llevó ahí, que es el que hay que no repetir

Comparé el `lo` de la v2 contra el **mínimo sobre las cuatro muestras** de la v1
(`m = 24`: v1 min = 12) y no contra **la misma semilla** (`24082`: v1 = 14, v2 = 14).
De ahí salió el «la v1 subcertificaba por 2 unidades ya a `m = 24`», que es **falso**: son
idénticos. También escribí que la v1 «no cerró ni un intervalo», y cerró **8 de 20** — los
mismos ocho que la v2. Las dos afirmaciones estaban en el commit `5776204` (sha anterior a la reescritura del 25/12) y en `CLAUDE.md`,
y quedan corregidas acá.

> **Regla nueva: para comparar dos instrumentos, aparear por SEMILLA. Un mínimo sobre
> muestras no se compara contra un valor.** Es la hermana de la regla de Simpson del 22/08:
> las dos son «agregué antes de comparar».

### El diseño que queda por decidir

La hipótesis viva es que lo caro son los `d` imposibles: en un grafo de grados `{d, d+1}`
un inducido de tamaño `k` tiene grado esperado `≈ kd/m`, así que un barrido en **ventana**
alrededor de ese centro daría propagación fuerte **y** pocos solves.
`codigo/gamma_diseno_comparado.py` mide los tres (todo-`d` / ventana ±3 / `d` variable)
sobre el mismo grafo y el mismo `k`, criterios (D-1)…(D-5) prefijados. **La corrida en
`erdos2` está DETENIDA hasta que eso decida** — no tiene sentido gastar 80 cores a
US$6,5/h en el peor de los tres.

**Y la regla que el diagnóstico sí agrega**: *cuando una cota inferior certificada no es
monótona en el tamaño, el presupuesto es la explicación por defecto — no el objeto.*

## 4. Código

```
codigo/gate3_contraejemplo_escalera.py   [B-1] el testigo de 12 vertices, exhaustivo
codigo/gate3_s8_hipotesis.py             [g-1] (S-1)..(S-4), la cadena termino a termino
codigo/gate3_antigemelos.py              [m-2] (T-1)..(T-4), el factor 2 ajustado
codigo/gate3_expansion_fW3.py            [m-1] (E-1)..(E-3), Monte Carlo a cinco ordenes
codigo/vm_gamma_spread1.py               §3, redisenado: d como variable del modelo
```
