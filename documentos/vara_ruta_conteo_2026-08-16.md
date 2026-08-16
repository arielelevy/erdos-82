# La vara como problema de **conteo**: reformulación por Parseval, y el enunciado queda en `N_w ≥ 1,21^{k−w}`

> ⚠⚠ **§2 REFUTADA el mismo día, por cómputo** (`codigo/vara_conteo_refuta.py`). La lectura
> `Λ_w ≈ 1/N_w` —de la que sale el enunciado `N_w ≥ 1,21^{k−w}`— **es falsa**: el número
> real de cores admisibles es astronómicamente mayor que `1/Λ` y **la brecha crece con
> `k`**:
>
> ```
>  k   N real (cores admisibles)   1/Λ implicado   N·Λ
>  3                    8,60e+01            74,0   1,16
>  4                    4,66e+02           241,3   1,93
>  5                    2,30e+04            81,0   2,84e+02
>  6                    5,42e+05            62,0   8,75e+03
> ```
>
> Si los `Π(F)` se dispersaran, `N·Λ ≈ 1`. Da hasta `10⁴` y creciendo ⟹ **se solapan
> masivamente**: el número EFECTIVO de contribuciones independientes es de decenas, no de
> centenas de miles. **El conteo es sobradamente suficiente y aun así `Λ` no baja**, así que
> "basta contar cores" no prueba nada. Y esto explica la anomalía de `w = 0` que la §4
> marcaba: no era una excepción de `w=0`, era el modelo `1/N` fallando en todos lados.
>
> **Lo que SÍ queda en pie**: la identidad de Parseval de la §1 (`Λ_w` = colisión del
> perfil) es exacta y sigue siendo la reformulación correcta. El objetivo es acotar la
> colisión `Σ_π f_{J₀}(π)²`, y eso **exige la estructura real de los `Π(F)`** — el
> solapamiento ES el objeto, no un detalle.
>
> *(Salvedad del cómputo: uso `Λ ≈ ratio²` con el `ratio` de `τ=0`, que es aproximado;
> pero la brecha es de 3–4 órdenes de magnitud, muy por encima de esa imprecisión.)*


**2026-08-16 (noche).** Ruta de prueba propuesta para lo único que quedaba abierto de la
vara. Etiqueta: **reformulación (álgebra)** + **verificada contra el perfil medido**.
Script: `codigo/vara_ruta_conteo.py`. Estado global: `estado_2026-08-09.md`.

---

## 1. La reformulación: `Λ_w` es una **probabilidad de colisión**

De las definiciones de `TD_cierre` §2:

```
ĉ_J(F) = 2^{−(k+2)} Σ_{π∈Π(F)} (−1)^{⟨J,π⟩}      ⟸ coef. de Fourier de 1_{Π(F)} en J
Ĉ_J    = Σ_{F ⊇ J₀} ĉ_J(F)
```

Fijado `J₀`, definamos el **conteo de multiplicidad de perfil**

```
f_{J₀}(π) := #{ F : F ⊇ J₀ ,  π ∈ Π(F) }
```

Entonces `Ĉ_J` es exactamente el coeficiente de Fourier de `f_{J₀}` en `J`, y **por
Parseval** sobre la parte de carácter:

```
Σ_{J'} Ĉ_{(J₀,J')}²  =  c_k · Σ_π f_{J₀}(π)²          ← una COLISIÓN
```

Como `Ĉ_J^{tri} = 2^{−(k+2)}Σ_F|η_F|` **no depende de `τ`**, el cociente queda

```
Λ_w  =  [ Σ_{J₀} Σ_π f_{J₀}(π)² ]  /  [ (#τ) · Σ_{J₀} (Σ_F |η_F|)² ]
```

⟹ **`Λ_w` es la probabilidad de colisión del perfil.** Es chica **si y sólo si** los
conjuntos `Π(F)` de los cores que contienen a `J₀` **se dispersan**. La cancelación deja de
ser una propiedad de signos y pasa a ser una de **solapamiento**.

**Y da inmediatamente la intuición correcta**: si los `Π(F)` fueran disjuntos, `f ∈ {0,1}`,
`Σf² = Σf`, y `Λ_w ≈ 1/N_w` con `N_w := #{F ⊇ J₀}`.

## 2. El enunciado a probar, en forma de conteo

La condición suficiente es `Λ_w ≤ ε^{2(k−w)}` con `ε = VARA − 1 = 0,90995` (T1). Con
`Λ_w ≈ 1/N_w`:

```
   basta      N_w  ≥  (1/ε²)^{k−w}  =  1,2077^{k−w}
```

**Un número de cores exponencial en los slots libres, con base `1,21`.** Para calibrar: si
los cores admisibles fueran una fracción constante de los `2^{k−w}` subconjuntos, la base
sería `2` — **`1,66×` más de lo que hace falta**.

En números absolutos la exigencia es diminuta:

```
k−w:      7     6     5     4     3     2     1     0
N_w ≥   3,7   3,1   2,6   2,1   1,8   1,5   1,2   1,0
```

**A siete slots libres alcanza con cuatro cores.**

## 3. ★ El perfil medido cumple la condición — en los ocho pesos

```
  w   k−w   Λ_w medido   cota ε^{2(k−w)}   holgura   N implicado (1/Λ)
  0     7        0,260             0,267     1,03×          4
  1     6        0,010             0,322    32,2×         100
  2     5        0,000             0,389        ∞        >1000
  3     4        0,000             0,470        ∞        >1000
  4     3        0,020             0,568    28,4×          50
  5     2        0,210             0,686     3,3×           5
  6     1        0,670             0,828     1,2×           1,5
  7     0        1,000             1,000     1,00×          1
```

Tres cosas que salen de esta tabla y que valen por separado:

**(a) La forma de la cota está bien calibrada.** En `w = k` la cota vale exactamente `1` y
`Λ_k = 1` exactamente — **igualdad forzada**, porque ahí hay **un solo core** (`F = J₀`), no
hay suma y no hay nada que cancelar. La cota no pide nada donde no hay nada. Ese encaje no
es casualidad: es la misma potencia `ε^{k−w}` que hace que el binomio dé `(1+ε)^k`.

**(b) La holgura es enorme donde importa el peso.** Los `w` medios —que llevan el `C(k,w)`
grande— tienen holgura `28×`, `32×`, `∞`. **El agregado no está ni cerca de tensionar la
condición** ahí.

**(c) ⚠ Y lo apretado está en los extremos, no en el medio** — al revés de lo que yo
supuse antes de mirar. `w = 0` da `1,03×` y `w = 6` da `1,24×`. Pero ésos son precisamente
los `w` que la §2 de `vara_enunciado_minimo` mostró que **se pueden regalar gratis**: con
`Λ_w ≤ 1` (probado) y `C(k,w)` exponencialmente chico, no hace falta la cota fina ahí.

⟹ **la condición fina sólo se necesita donde tiene holgura de 28× o más.**

## 4. La anomalía que queda, y hay que decirla

El modelo `Λ_w ≈ 1/N_w` **falla en `w = 0`**: da `N ≈ 4`, cuando `w = 0` debería tener el
**máximo** de cores. Es decir que ahí los `Π(F)` **no se dispersan** como el modelo ingenuo
predice — hay alineación estructural. No rompe nada (la cota se cumple igual, y `w = 0` es
regalable), pero **marca que la dispersión no es uniforme en `w`** y que una prueba tendrá
que tratar `w = 0` aparte o descartarlo por peso.

## 5. Dónde queda

```
reformulación       Λ_w = colisión del perfil / normalización     ✔ álgebra, Parseval
enunciado mínimo    N_w ≥ 1,2077^{k−w}                            ← lo que hay que probar
calibración         base 1,21 contra la base 2 del caso genérico  → margen 1,66×
evidencia           el perfil medido lo cumple 8/8, con 28–∞× de
                    holgura en los w que llevan el peso
lo que falta        probar la dispersión de los Π(F) — un conteo,
                    no una estimación de cancelación
⚠ excepción         w = 0 no sigue el modelo 1/N_w: tratar aparte o descartar por peso
```

**El cambio de naturaleza es el punto**: se pasa de *"probar que una suma con signos
cancela"* —que es difícil y donde la medición ya falló una vez al extrapolar— a *"probar
que hay al menos `1,21^{k−w}` cores admisibles"*, que es un conteo y se ataca con las
herramientas de siempre.
