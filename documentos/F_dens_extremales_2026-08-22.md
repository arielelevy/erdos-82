# ★★ (F-DENS) gana evidencia real, y con un ARGUMENTO: las construcciones que alcanzan el orden óptimo viven EXACTAMENTE en densidad `½`

> **Lectura direccional retirada, 05/09 (Codex, sin gate):** la transformación
> `G disjoint_union complement(G)` conserva `F=O(sqrt(n))` y da densidad ->1/4.
> Las cuadraturas de los kernels particulares no prueban una preferencia de densidad
> para todas las construcciones del mismo orden. F-DENS universal equivale a #82.
> Ver `F_dens_dilucion_2026-09-05.md`. Los datos originales se conservan abajo.

> **Qué es esto.** `(F-DENS)` —*¿`F(G) ≤ K log m` fuerza `|1−2q| = o(1)`?*— no se puede atacar
> mirando la clase, porque **no existe ningún grafo conocido con `F = O(log m)`** (exhibir uno
> refutaría #82). Pero sí se puede mirar el proxy correcto: **las construcciones extremales**,
> las que de verdad hacen `F` chico. Y ahí el dato es nítido.
>
> Etiquetas: **las densidades: Probadas (cuadratura exacta sobre los kernels transcritos de
> los papers, sin RNG) / la lectura direccional: Evidencia, dos construcciones / el argumento
> de simetría por complemento: Derivado, y es lo que convierte el dato en explicación.**

---

## 1. El dato

Kernels transcritos de los papers el 22/08 (⚠ el de AKS es **multiplicativo**, verificado del
PDF — el manuscrito lo tenía mal hasta hoy):

```
construccion                              q         |1-2q|    rango g_W   lo que logra
AKS      W = p(x)p(y), p = 1/4 + x/2    0,250000    0,5000      0,2500    O(n^1/2 log^3/4 n)
DM §2    W = (a(x)+a(y))/2, a~U[α,1-α]  0,500000    0,0000      0,3090    O(sqrt n)
DM §3    W = σ(x+y), logistica T=1      0,500000    0,0000      0,4397    O(sqrt n), cte optima
DM §3    idem T=2                       0,500000    0,0000      0,7151        "
DM §3    idem T=3                       0,500000    0,0000      0,8718        "
```

> **Las tres construcciones que alcanzan el orden `√n` tienen densidad global exactamente
> `½`. La única que pierde un factor `log^{3/4}` tiene densidad `¼`.**

★ Y la mejora histórica —**Dyson–McKay quitando el factor logarítmico de AKS**— coincide
exactamente con mover la densidad de `¼` a `½`.

## 2. ⚠ El control, que es donde esto se podría malinterpretar

`q = ½` **no** es homogeneidad. Los rangos de `g_W` van de `0,25` a `0,87`: las tres son
**genuinamente heterogéneas**, con el perfil de grados lejísimos de constante, y la densidad
global en `½`. Ésa es exactamente la distinción que `(F-DENS)` necesita: **pide `q` global
cerca de `½`, no pide que el grafo sea casi regular.** Si pidiera lo segundo sería trivial y
falso.

## 3. ★ Y hay un ARGUMENTO detrás del dato, no sólo correlación

El problema extremal es **invariante por complemento**: `F(G) = F(Ḡ)` exacto (un inducido
`d`-regular de tamaño `k` es `(k−1−d)`-regular en el complemento; verificado exhaustivo hasta
`n = 6`). Por lo tanto:

```
si una construccion de densidad q logra F pequeno,
su complemento, de densidad 1-q, logra EXACTAMENTE lo mismo.
```

⟹ el óptimo, si es único en distribución, **tiene que ser autocomplementario**, y eso fuerza
`q = ½`. Y es lo que se ve: los kernels de DM son simétricos en el sentido
`W(x,y) + W(1−x,1−y) = 1` —el logístico por `σ(t) + σ(−t) = 1` con tipos simétricos, el
aditivo por serlo `a` sobre `[α, 1−α]`— mientras que un kernel **multiplicativo no puede
serlo**, y ahí está el `¼` de AKS.

⚠ Con precisión: la simetría **no prueba** que el óptimo esté en `½` (podría haber dos óptimos
en `q` y `1−q`). Pero dice que `½` es el punto natural, y el dato dice que las mejores
construcciones están ahí. **Los dos juntos son la primera evidencia con mecanismo a favor de
`(F-DENS)`.**

## 4. Lo que esto le cambia al frente

```
antes (22/08 mediodia)   (F-DENS) planteada, y con TRES negativos: Caro-Wei no alcanza,
                         Erdos-Szemeredi tampoco, y no es testeable con el corpus porque
                         todo minimizador certificado tiene F >= m/2
ahora                    + las construcciones extremales que alcanzan el ORDEN viven en
                           q = 1/2 EXACTO, y la que no lo alcanza vive en 1/4
                         + un argumento de simetria por complemento que dice por que
                         ⟹ (F-DENS) pasa de «plausible» a «esperable, con mecanismo»
```

Y sube su valor para el paper: si `(F-DENS)` es cierta con tasa `O(m^{-1/4})`, **nuestra
propia barrera se vacía bajo la hipótesis verdadera** y `(M4-j3)` restringida a `F`-chico
vuelve a ser blanco vivo. O sea el resultado que más nos conviene atacar es el que puede
desarmar nuestro propio teorema — y eso es exactamente lo que hay que decir en `§12`.

## 5. Lo que NO dice

- No prueba `(F-DENS)`. Son **dos** construcciones (más las variantes en `T`), y la regla del
  repo sobre doblajes aplica: dos puntos no son una asintótica.
- No dice nada sobre la **tasa**. `(F-DENS)` con `|1−2q| = o(1)` es una cosa; con
  `O(m^{−1/4})`, que es lo que haría falta para vaciar la barrera, es mucho más fuerte, y las
  construcciones están en `q = ½` **exacto**, o sea no informan sobre la tasa.
- ⚠ Y la correlación tiene una lectura alternativa que no puedo descartar: la mejora de DM
  sobre AKS podría deberse a la **forma** del kernel (aditivo/logístico vs multiplicativo) y
  no a la densidad. Las dos cosas se mueven juntas en estos dos puntos.

## 6. Código

```
codigo/F_dens_extremales.py   (X-1)..(X-3) prefijados; cuadratura de Simpson propia
                              (no hay scipy en este host), sin RNG.
```
