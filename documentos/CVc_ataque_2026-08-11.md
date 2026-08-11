# Ataque a (CV-c): la reducción exacta a un conteo de ventana, el mecanismo de pares, y la ley `m^{−1/2}` medida con control que la rompe

**2026-08-11.** Ataque al único enunciado vivo que dejó la rama R2
(`R2_L2_sobre_v_2026-08-11.md` §6): **(CV-c)** `CV(n_j − g(d_·)) = o(1/y)`. Etiquetas:
**Probado (reducción) / Cuenta (mecanismo) / Medido (criterio prefijado) / Abierto**.
Estado global: `estado_2026-08-09.md`.

## 1. La reducción — **Probada (lectura del Lema Π)**

De `perfiles_local`, un vértice `v` es compatible con `(F,π)` sii
`deg_F(v) + 1[v∼a] + 1[v∼b] ∈ {q, q+1}` con `q = α(F) + p_a`. Por lo tanto

> **`n_j(v) = #{(F,π) ∈ 𝔉_j : |N(v) ∩ F| cae en una ventana de DOS valores}`.**

Es decir: **un conteo de ventana** — cuántos cores de la familia cortan a `N(v)` en un
tamaño prescripto. La posición de la ventana depende de `v` sólo por `(1[v∼a], 1[v∼b])`,
que toma **cuatro** valores. Y la parte suave `g(v)` es la predicción **hipergeométrica**
que usa sólo `d_v` (más esos dos bits): `TD_reparacion` §5 ya probó que `Σ_v ξ_v g(d_v)` se
descuenta **gratis** (sesgo anclado de la familia En-K′/C1-E, margen `m^{1/2}`).

## 2. El mecanismo, y la ley que predice — **Cuenta**

Escribiendo `1_F(v) = h_F(v) + e_F(v)` con `h_F` la predicción hipergeométrica,
`n − g = Σ_F e_F` y `Var_v(n−g) = Σ_{F,F'} E_v[e_F e_{F'}] − (Σ_F E_v e_F)²`.

Con `r = |F ∩ F'|`, descomponiendo `deg_F(v) = X_r + Y`, `deg_{F'}(v) = X_r + Y'`, donde
`X_r = |N(v) ∩ F ∩ F'|`:

```
h = P(ventana) = Θ(k^{−1/2})            (2 valores sobre una binomial de ancho √k)
P(X+Y ∈ W) varía suave en X, escala √k  ⟹  Cov(1_F, 1_{F'}) ≈ h²·(r/k)
#pares con solapamiento r  ≈  |𝔉|²·(k²/m)^r/r!
⟹  CV_c²  ≈  Σ_{r≥1} (k²/m)^r (r/k)/r!  ≈  c·k/m        ⟹   CV_c  ∝  m^{−1/2} .
```

Contra la demanda `o(1/y) = o(1/log m)`: **margen `√m/polylog`**. Y el **modo de falla**
está identificado: que la covarianza **no** esté gobernada por `r` es alineación
sistemática no-grado entre vértices, o sea un **módulo del host** ⟹ rama boost. La
dicotomía se arma sola.

## 3. Medido, criterio prefijado W0–W4 + W1′/W3′ (`codigo/verificar_CVc.py`, `ctrl_cvc.py`)

Enumeración **exacta** de la familia compatible (sin muestreo), `m = 24…48`, `k = 3,4`.

```
CV_c·√m/k   (constante en m  ⟺  CV_c ∝ m^{−1/2}, LA predicción de §2)
                       m=24    m=32    m=40    m=48   | max/min
gnp     k=3           0.192   0.167   0.134   0.161   |  1.43   W1 OK
gnp     k=4           0.134   0.168   0.179   0.193   |  1.45   W1 OK
spread  k=3           0.158   0.136   0.179   0.134   |  1.33   W1 OK
spread  k=4           0.221   0.192   0.128   0.200   |  1.72   W1 OK
────────────────── CONTROL (gemelos con clases ≫ k) ──────────────────
twin ncl=4 k=3        0.306   0.434   0.745   0.458   |  2.43   ROMPE la ley
twin ncl=4 k=4        0.706   0.315   0.325   0.763   |  2.42   ROMPE
twin ncl=3 k=3        0.155   0.214   0.321   0.391   |  2.51   ROMPE, y MONÓTONA
twin ncl=3 k=4        0.449   0.228   0.420   0.428   |  1.97   (al borde)
```

- **W1 CUMPLE en los cuatro casos sanos**: `CV_c ∝ m^{−1/2}`, dos familias de host y dos
  `k`. Es la predicción central del mecanismo de pares y sale sin ajustar nada.
- **W1′ CUMPLE (control)**: con clases de gemelos **de verdad** (`m/ncl = 6…16 ≫ k`) la ley
  se rompe (2.4–2.5), y en `ncl=3, k=3` el crecimiento es **monótono** — o sea `CV_c` decae
  **más lento** que `m^{−1/2}`, que es exactamente el modo de falla predicho.
  ⚠ Registrado: el primer control (`ncl = 8`) daba clases de **3–6 vértices**, apenas
  mayores que `k` — no era estructura de gemelos sino ruido, y por eso W3 salía ilegible
  (3 de 8). **Octava barra mal calibrada del proyecto.** Corregida, discrimina.
- **W4 CUMPLE**: la varianza residual está dominada por pares de solapamiento `r=1`
  (`73.5 %` de `Σ_{r≥1}`), con `r=2,3` decayendo (`21 %`, `5 %`). El mecanismo de §2 **se
  ve**. ⚠ El término `r=0` aporta el `26 %` del total: el centrado por `g` no elimina del
  todo la parte independiente (queda el efecto de muestreo sin reemplazo, `O(k²/m)`).
- **W2 FALLA a la escala medida**: `CV_c·y = 0.35–1.26` contra la barra `1/3`. Lo había
  declarado antes de medir (a `m ≤ 48` el valor absoluto no es legible) y aun así fijé la
  barra: **falla, y se reporta**. Lo que decide es la ley, no el valor: con `CV_c ∝ m^{−1/2}`
  y la demanda `∝ 1/log m`, el margen crece como `√m/log m`. Extrapolando el peor sano
  (`gnp k=3, m=48: 0.42`) a `m = 2^{20}`: `≈ 0.004`.

## 4. Estado de este ataque

```
n_j(v) = conteo de ventana sobre |N(v)∩F|            PROBADO   reducción exacta, Lema Π
Cov de pares gobernada por r ⟹ CV_c ∝ m^{−1/2}       CUENTA    §2, sin parámetros
Ley m^{−1/2} en hosts sanos                          MEDIDO    W1: 4/4, max/min 1.33–1.72
El control con clases ≫ k ROMPE la ley               MEDIDO    W1′: 3/4, monótona en ncl=3
Dominancia de r=1 en la varianza residual            MEDIDO    W4: 73.5 %
CV_c·y ≤ 1/3 a m ≤ 48                                FALLA     W2 — barra prefijada, falla;
                                                               decide la ley, no el valor
★ (CV-c) como teorema                                ABIERTO   falta el CLT local
                                                               condicional en dimensión 2
```

**Lo que falta para el teorema, y es una sola cosa**: la cota sobre
`Cov_v(1_F, 1_{F'} | d_v)` en función de `r` — o sea el **CLT local para la distribución
conjunta de `(|N(v)∩F|, |N(v)∩F'|)` dado `d_v`**, en **dimensión 2**. Es el mismo régimen
—dimensión constante— que pide `(P1-EQ)` y que `R2` identificó como el precio de la ruta.
Las dos puntas del programa piden el mismo objeto.

**La foto**: (CV-c) pasa de enunciado nuevo a enunciado **con mecanismo, con ley medida y
con control que la rompe en la dirección predicha**. No está probado. Pero a diferencia de
la rama `J` —donde R1 mostró que la herramienta que falta (`sgn(B_J)`) no existe— acá la
herramienta que falta es un CLT local en dimensión 2, que es maquinaria estándar.
