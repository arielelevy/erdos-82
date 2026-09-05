# (F-DENS) de frente: soporte DÉBIL, y el veredicto que el script imprimió está contaminado por mi propia regla de desempate

> **Reclasificación 05/09 (Codex, sin gate):** el respaldo de construcciones de §5
> no sobrevive la dilución por unión con el complemento. F-DENS universal es equivalente
> a #82 y no un escalón independiente; ver `F_dens_dilucion_2026-09-05.md`.
> Se conservan las mediciones finitas y sus limitaciones.

> **Qué es esto.** El test directo de `(F-DENS)`: en vez de mirar construcciones conocidas
> (proxy), medir el objeto — **¿el mínimo de `F` sobre grafos de densidad `q` se minimiza en
> `q = ½`?** Recocido con la densidad fija exacta (double swap), `F` exacto por CP-SAT.
>
> Resultado: el script imprimió **«3/3 SOSTIENE (F-DENS)»** y **eso está mal**. El veredicto
> lo decidió mi regla de desempate, no el dato. Lo honesto es **1 de 3**, y con el control
> `(A-4)` parcialmente en contra.
>
> Etiquetas: **el dato: Medido, exacto / el veredicto impreso: CONTAMINADO, y corregido acá /
> el alcance: `m ≤ 26`, régimen trivial.**

---

## 1. El dato

```
             F minimo alcanzado por el recocido            F de la inicializacion aleatoria
   m    q=0,20  q=0,30  q=0,40  q=0,50           q=0,20  q=0,30  q=0,40  q=0,50
  18       8       8       8       8                10       8       9       9
  22      10      10       9       8                11      10      10      10
  26      12      10      10      10                14      13      12      12
```

**(A-1) poder ✓** el recocido bajó `F` en 10/12 celdas.

## 2. ⚠⚠ Y acá el veredicto impreso es mío y está mal

El script eligió el argmin con la clave `(F, |q − 0,5|)`, o sea **desempata hacia `0,5`**. Con
eso:

```
m = 18:  8, 8, 8, 8      empate a CUATRO   -> el «argmin en 0,50» lo puso el desempate
m = 26:  12, 10, 10, 10  empate a TRES     -> idem
m = 22:  10, 10, 9, 8    minimo ESTRICTO en 0,50   <- el unico dato real
```

⟹ **de los tres órdenes, uno solo tiene mínimo estricto en `½`.** El «3/3» es un artefacto de
la regla de desempate.

⚠ **Es la segunda vez hoy que un desempate decide un veredicto mío** (la primera fue el
discriminante de `F_chico_vs_densidad`, donde la meseta iba de `q = 0,35` a `0,44` y el
veredicto cambiaba según qué punto de la meseta se reportara). Regla nueva, y que quede:

> **Si el discriminante puede quedar decidido por la regla de desempate, no es un
> discriminante: hay que reportar el empate.**

## 3. Y el control `(A-4)` va parcialmente en contra

La inicialización **aleatoria** ya tiene su mínimo en `q = 0,50` en 2 de 3 órdenes. O sea
buena parte del patrón no es del **mínimo**: es de que los grafos aleatorios más densos
(dentro de este rango) tienen `F` más chico. El experimento estaba diseñado para separar esas
dos cosas y el control dice que **no las separa** a estos tamaños.

## 4. Por qué está subpotenciado, y no es arreglable a estos `m`

`F ≈ m/2` en todo el rango medido, y `F` es **entero**: entre `q = 0,20` y `q = 0,50` la
diferencia disponible es de **1 o 2 unidades**. Con esa granularidad no hay forma de leer una
tendencia. Es la misma pared del resto del día: **el régimen medible no es el régimen de la
pregunta.**

## 5. Dónde queda `(F-DENS)`

```
a favor    - las construcciones que alcanzan el ORDEN optimo viven en q = 1/2 EXACTO,
             y la que pierde un log vive en 1/4      [F_dens_extremales, solido]
           - el argumento de simetria por complemento: F(G) = F(complemento) fuerza que
             un optimo unico en distribucion este en 1/2      [derivado]
           - un unico orden (m = 22) con minimo ESTRICTO en 1/2      [debil]
en contra  - nada
sin decidir - el control (A-4): a estos m no se separa «el minimo vive en 1/2» de
             «los aleatorios densos tienen F mas chico»
```

⟹ `(F-DENS)` **sigue siendo lo mejor que tenemos para `(I)`**, y su respaldo real son las
construcciones extremales y la simetría, **no** este experimento. Lo que este experimento
aporta es saber que la ruta empírica directa está cerrada a los tamaños alcanzables — que es
la cuarta vez que aparece la misma pared, y ya conviene tratarla como un hecho estructural
del problema y no como mala suerte.

## 6. Código

```
codigo/F_dens_adversarial.py   (A-1)..(A-5) prefijados. ⚠ Su [A-2] imprime un veredicto
                               contaminado por el desempate; la lectura correcta es §2.
```
