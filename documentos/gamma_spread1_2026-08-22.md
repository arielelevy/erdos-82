# [VM-4] `gamma` en spread 1: tres órdenes certificados, pendiente `0,669` — y el cuarto orden es PRESUPUESTO, declarado por el criterio prefijado

> **Advertencia COORD, 08/10/2026:** se conservan los datos y la narrativa histórica inferior,
> pero se retiran dos inferencias: una pendiente sobre cotas inferiores en tres órdenes NO
> acota un exponente asintótico; tampoco se probó que F de muestras típicas tenga que crecer
> monótonamente entre órdenes. La caída del mínimo observado no identifica por sí sola su causa
> como presupuesto del solver. Los límites de cómputo documentados son evidencia de limitaciones
> del instrumento, no una demostración de aquella causalidad ni del endgame adversarial.

> **Qué es esto.** El slot `[VM-4]` del paper: medir el exponente `γ` de `F` en grafos de
> spread exactamente 1, que es la coordenada del endgame `(Q)`. Tres diseños de instrumento,
> uno de ellos una regresión mía, y un criterio de corte que se cumplió.
>
> Resultado: **`F ≥ 12, 14, 19` certificado por testigo a `m = 24, 32, 48`, pendiente
> log-log `0,669`** — y a `m = 64` el mínimo **baja a 18**, o sea la corrida deja de medir
> `F` y pasa a medir el presupuesto. **No se lee más allá de `m = 48`.**
>
> Etiquetas: **las cotas inferiores: Certificadas por testigo verificado a mano / los
> intervalos a `m ≥ 48`: ABIERTOS (`hi` nunca cerró) / la pendiente: Medida sobre tres
> órdenes, y es de una COTA INFERIOR ⟹ acota `γ` por abajo / ⚠ (V-5): esto es `F` de un
> spread-1 TÍPICO, no el mínimo adversarial que pide (Q).**

---

## 1. El dato

```
    m   n           lo (4 muestras)  min   lo/m  exactas  seg/celda  pendiente local
   24   4     [12, 13, 13, 14]        12  0,500    4/4           1
   32   4     [14, 14, 15, 16]        14  0,438    4/4          29     +0,536
   48   4     [19, 20, 20, 21]        19  0,396    0/4        1633     +0,753
   ------------------------------------------------- corte del criterio -------------
   64   4     [18, 20, 20, 20]        18  0,281    0/4        2799     −0,188   ⚠
   80   2             [20, 21]        20  0,250    0/2        2928     +0,472
```

**Pendiente log-log de la cota inferior mínima:**

```
  hasta m = 48 (3 ordenes):  0,669      <- LO QUE SE LEE
  hasta m = 64 (4 ordenes):  0,463      contaminada
  hasta m = 80 (5 ordenes):  0,419      contaminada
```

## 2. ⚠ Por qué se corta en `m = 48`, y estaba decidido antes de mirar

La regla del repo, fijada esta misma mañana: **si una cota inferior certificada no es
monótona en el tamaño, la explicación por defecto es el presupuesto, no el objeto.** A
`m = 64` el mínimo sobre cuatro muestras es **18**, por debajo del **19** de `m = 48`.
`F` de un spread-1 típico no puede bajar al crecer `m`. ⟹ el ascenso por testigos se está
cortando por el límite de 150 s por decisión, no por `F`.

⟹ **la pendiente que se reporta es `0,669`, sobre tres órdenes.** El discriminante (V-3)
pedía `≤ 0,58` para `γ = 1/2` y `≥ 0,62` para `2/3`: formalmente cae del lado de `2/3`,
**pero con tres puntos y siendo cota inferior, no decide.** Y hay una razón estructural para
no creerle: `lo/m` va de `0,50` a `0,40`, o sea a estos `m` el objeto todavía está en régimen
casi lineal — el mismo muro que R2, R5 y la escalera modular encontraron hoy.

## 3. Los tres diseños, y el que era una regresión mía

```
v1  un modelo CP-SAT por cada d (0..d+1)        hasta 39 solves x 45 s POR CADA k
v2  d como VARIABLE del modelo                  1 solve por k, pero propagacion FLOJA
v3  ventana +-3 alrededor de k*d/m para el      1-2 solves por k, propagacion FUERTE
    testigo, y modelo libre para la infactib.
```

**Comparación apareada POR SEMILLA** (que es como había que hacerla desde el principio):

```
    m    seed  v1 lo  v2 lo  v3 lo    v1 s    v2 s    v3 s
   24   24082     14     14     14       1       1       1
   32   32082     16     16     16      19      47      29
   48   48083     19     18     19     890    1814     754
```

⟹ **la v2 era una REGRESIÓN**: igual o peor que la v1 y hasta 2× más lenta. Fijar `d` le da
al solver una propagación mucho más fuerte —cada vértice elegido tiene *exactamente* `d`
vecinos en `U`—; con `d` libre el modelo es flojo. **Lo caro de la v1 no era fijar `d`: era
barrer los `d` imposibles.**

Y el mecanismo exacto de la regresión, medido (`codigo/gamma_diseno_comparado.py`, `m = 48`,
criterios (D-1)…(D-5)):

```
   k  d~=kd/m |  TODO d              |  ventana +-3        |  d variable
  16        7 |  SAT  7 solves   50s |  SAT  1 solve  2,6s |  SAT   1,1s
  17        8 |  SAT  9 solves  128s |  SAT  1 solve  7,4s |  --- TIMEOUT   <-- aca
  18        8 |  SAT  8 solves   70s |  SAT  1 solve  3,2s |  SAT  27,9s
  19        9 |  --- 19 solves  228s |  SAT  2 solves 70s  |  SAT  30,7s
   TOTAL        476,2s                 83,3s (5,7x)          99,8s
```

El modelo con `d` libre **hace timeout en `k=17` pero resuelve `k=18` y `k=19`**: no es
monótono, así que en un ascenso corta en 16 y reporta un `lo` falso.

## 4. ⚠ El error de lectura que me llevó a la v2, y la regla que lo cubre

Comparé el `lo` de la v2 contra el **mínimo sobre las cuatro muestras** de la v1
(`m = 24`: v1 min = 12) en vez de contra **la misma semilla** (`24082`: v1 = 14, v2 = 14).
De ahí salieron dos afirmaciones falsas que llegué a commitear: «la v1 subcertificaba por 2
unidades ya a `m = 24`» (son idénticos) y «la v1 no cerró ni un intervalo» (cerró 8 de 20).

> **Regla: para comparar dos instrumentos, aparear por SEMILLA. Un mínimo sobre muestras no
> se compara contra un valor.** Es la hermana de la regla de Simpson del 22/08: las dos son
> «agregué antes de comparar».

## 5. Qué le deja al paper, y qué haría falta

- El slot `[VM-4]` se **declara con lo que hay**: `γ ≥ 0,669` sobre tres órdenes, cota
  inferior, spread-1 típico. **No separa `1/2` de `2/3`** y hay que decirlo así.
- Lo que lo separaría es `m ≳ 100` con intervalos **cerrados**, y eso pide dos cosas que no
  tenemos: presupuesto por decisión que escale con `m`, y una manera de cerrar la
  infactibilidad —que a `m = 48` ya no cerró en ninguna de las 4 celdas—.
- ⚠ Y aun con eso, (V-5) sigue en pie: **esto mide un spread-1 típico, no el mínimo
  adversarial**, que es lo que `(Q)` pregunta. El experimento que responde `(Q)` es otro.

## 6. Costo, y la trampa de infraestructura que apareció

`erdos2` (F80als_v7, ~US$6,5/h) corrió ~2,5 h hoy, y **más de la mitad se fue en los dos
diseños que no servían**. Desalocada al cerrar.

⚠ **`~/subir.sh` NO EXISTE en la `erdos2` reconstruida** (`CLAUDE.md` lo daba por presente).
Los resultados se bajaron por `scp` a mano y están en el repo. Con la VM apagada el disco no
se lee, así que **cualquier corrida futura tiene que bajar por `scp` o recrear el script**.

## 7. Código y datos

```
codigo/vm_gamma_spread1.py                          v3: ventana + modelo libre
codigo/gamma_diseno_comparado.py                    (D-1)..(D-5), los tres disenos
codigo/resultados_funsearch/gamma_spread1_vm_v3.json            <- el que se lee
codigo/resultados_funsearch/gamma_spread1_vm_v1_ARTEFACTO.json  <- NO se lee
codigo/resultados_funsearch/gamma_spread1_vm_v2_REGRESION.json  <- NO se lee
```
