# Análisis en frío de las escaleras alternativas: por qué todas se atascan en el mismo lugar, y las dos cosas que quedan

> **Qué es esto.** Pregunta de Ariel tras reclasificar la escalera modular: *¿hay alguna
> escalera alternativa, algún método distinto?* Barrido de las coordenadas posibles, con el
> criterio que importa —**¿tiene buenas dinámicas de borrado, y tiene caso base?**— más la
> explicación, ahora **probada**, de por qué el caso base modular no sube de `q=2`.
>
> Etiquetas: **la lema de char 2 y su contraejemplo sobre `Z/4`: Probados (verificación
> exhaustiva + testigo explícito) / la dicotomía de coordenadas: Derivada / el resto:
> análisis, y como tal se etiqueta.**

---

## 1. ★ Por qué el caso base modular vive en `q=2` y en ningún otro lado — probado

Gallai se reduce a álgebra lineal, y la reducción es exacta. Con `x` el indicador de `V₁`,
`A` la adyacencia y `D = diag(d_v)`, pedir que **las dos** partes induzcan grados pares es

```
v ∈ V1  =>  (Ax)_v = 0            v ∈ V2  =>  d_v + (Ax)_v = 0
⟹ en las dos ramas:   (A + D) x  =  d     sobre F_2,   con   d = diag(A + D)
```

⟹ **Gallai `⟸` «para toda `M` simétrica sobre `F₂`, `diag(M) ∈ rowspace(M)`».** Y esa lema
sale en tres líneas: si `My = 0` entonces

```
0 = y^T M y = Σ_i M_ii y_i²  +  2 Σ_{i<j} M_ij y_i y_j  =  Σ_i M_ii y_i  =  ⟨diag(M), y⟩
                └── (2) y² = y ──┘        └──── (1) 2x = 0 ────┘
```

así que `diag(M) ⊥ ker(M)`, o sea está en el espacio de filas. ∎

★ **Los dos pasos marcados son de característica 2, y los dos mueren fuera**: sobre `Z/4`,
`2 ≠ 0` y `y² ≠ y` (p.ej. `2² = 0 ≠ 2`), y encima `Z/4` no es cuerpo, así que
«ortogonal al núcleo = espacio de filas» tampoco vale.

**Verificado** (`codigo/gallai_es_caracteristica_2.py`):

```
[G-1] sobre F_2:  1096 simetricas exhaustivas (n <= 4) + 800 aleatorias (n = 5..40), 0 fallos
[G-2] sobre Z/4:  CONTRAEJEMPLO explicito a n = 2,  M = [[0,2],[2,1]],  diag = [0,1]
                  NO esta en el modulo generado por las filas
[G-3] control:    (A+D)x = d resuelto y Gallai verificado A MANO en 200 grafos
```

⟹ **el peldaño `q ≥ 3` no está quieto hace 30 años por falta de esfuerzo: el caso base de
`q=2` es un fenómeno de característica 2, y no es el primer caso de una familia.** Eso
recalibra qué esperar de la coordenada modular.

## 2. La dicotomía que organiza TODAS las coordenadas

Una escalera necesita dos cosas: que el defecto **baje bajo borrado de vértices** y que haya
un **caso base**. Barriendo las coordenadas posibles:

```
coordenada              defecto        dinamica de borrado           caso base
spread  Δ − δ           aditivo        ★ BUENA: borrar un vertice     ninguno -- ES (Q)
                                       mueve cada grado en <= 1
ratio   Δ/δ             multiplicat.   satura y NO compone            AKS, pero pendiente < 1
modular deg mod q       algebraico     ⚠ MALA: los residuos saltan     ★ PROBADO, solo a q=2
                                       arbitrariamente al borrar         (char 2, §1)
#grados distintos k     combinatorio   ⚠ MALA: borrar funde y parte    k=2 medido (F >= m/2)
                                       clases
varianza de grados      continuo       buena                          igual que spread: primer
                                                                      orden da pendiente 1
```

> **★ La dicotomía: las coordenadas con buena dinámica de borrado no tienen caso base, y las
> que tienen caso base lo tienen porque es ALGEBRAICO Y GLOBAL — y la estructura algebraica
> es exactamente lo que no sobrevive al borrado de vértices.**

Eso no es casualidad: el caso base de `q=2` existe porque es un enunciado sobre **todo el
grafo** resuelto por un sistema lineal, y un sistema lineal no dice nada sobre sus
restricciones. ⟹ toda escalera se atasca en el mismo lugar, y ahora sabemos por qué.

## 3. Y el palomar sobre clases falla SIEMPRE, no sólo en particiones

El modo de falla que maté ayer con `K_n` para particiones es **universal**:

> Reducir a `k` clases y quedarse con la más grande **no funciona nunca**, porque la
> propiedad que define la clase (grado ≡ `r`, o grado `= d`) **cambia al restringirse a la
> clase**: los grados se recalculan.

Es lo mismo que hunde la ruta de «pocos grados distintos»: llegar a `k=2` clases no da un
regular, porque dentro de una clase los grados ya no son los de antes. **La única coordenada
del cuadro inmune a esto es el spread**, porque es un defecto *métrico* y no de *pertenencia
a clase*, y por eso es la que el paper eligió.

## 4. ⚠ Y hay un teorema publicado que empuja en contra

**Bukh–Sudakov** probaron que todo grafo `C`-Ramsey tiene un subgrafo inducido con
`Ω(√n)` **grados distintos**. O sea: la hipótesis que viene gratis está **probada** que
aleja de la regularidad. Es la tercera aparición del mismo patrón del paper —la reducción
cómoda es lossy— y esta vez con teorema ajeno, no con medición nuestra. **Debería citarse en
el §5**, porque es evidencia independiente de la tesis.

## 5. Lo que queda, y es corto

Después del barrido no tengo una escalera nueva que funcione. Lo que sí queda, ordenado:

**(a) La hipótesis `F` chico, que sigue intacta y sin usar.** Es lo único del mapa que no
choca con nada de lo anterior: no es una coordenada nueva, es la **hipótesis correcta** sobre
la coordenada que ya tenemos. Y nuestro propio teorema dice que Ramsey es demasiado débil, o
sea que el camino pasa por ahí. Grep del repo: cero usos. Sigue siendo el mejor candidato
para `(I)`.

**(b) El endgame `(Q)` como problema de discrepancia EXACTA.** A spread `≤ 1` los grados
toman dos valores `d, d+1`, y buscar un regular inducido es, con `S = V∖U`,

```
|N(v) ∩ S|  =  d_v − c    para todo v ∈ U,     o sea dos valores exactos segun v
```

que es un enunciado de **balanceo de vectores**, y el paper **ya tiene** la herramienta
(Lema de selección balanceada, vía Banaszczyk + LSV). ⚠ Pero la brecha es la de siempre y hay
que decirla: Banaszczyk da balanceo **aproximado**, a `±O(√log m)`, y acá hace falta **cero
exacto**. Esa brecha *es* la tesis del paper —fabricar coincidencias exactas es de segundo
orden— y es lo que el segundo momento de KSW cierra en hosts de aristas independientes.
⟹ no es una victoria gratis, pero **es la formulación más limpia de `(Q)` que tenemos**, y
conecta el endgame con una herramienta que el paper ya usa para otra cosa.

## 6. El balance

```
escaleras alternativas revisadas   5 coordenadas
que sobrevivan al barrido          0
lo que el barrido SI dio           - por que el caso base modular no sube (char 2, PROBADO)
                                   - la dicotomia dinamica-vs-base, que explica el atasco
                                   - que el palomar sobre clases falla SIEMPRE
                                   - Bukh-Sudakov como evidencia ajena de la tesis
```

⟹ **la respuesta honesta a «¿hay otra escalera?» es no**, y el valor de haberlo preguntado es
saber *por qué* no, con una prueba. Lo que queda para `(I)` es lo mismo que a las 22:00: la
hipótesis `F` chico, y `(Q)` reformulado como discrepancia exacta.

## 7. Código

```
codigo/gallai_es_caracteristica_2.py   (G-1) la lema sobre F_2, exhaustiva + aleatoria
                                       (G-2) el contraejemplo sobre Z/4
                                       (G-3) Gallai reconstruido y verificado a mano
```
