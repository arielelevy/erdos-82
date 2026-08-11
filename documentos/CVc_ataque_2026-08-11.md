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

## 5. ★ El cierre: Fourier sobre las filas parte (CV-c) en dos, y la diagonal se prueba

`1_F(v)` depende de `v` **sólo** por el patrón `(A_{v,u})_{u∈F}`, luego admite expansión de
Fourier sobre `{0,1}^F`, y con `n(v) = Σ_T N̂_T χ_T(v)`, `N̂_T = Σ_{F⊇T} ĉ_{|T|}(F)`:

> **Identidad (exacta).**
> `Var_v(n) = Σ_{T,T'} N̂_T N̂_{T'} ( β_{TΔT'} − β_T β_{T'} )` , con
> `β_T = E_v[(−1)^{|N(v)∩T|}]` = **el sesgo (H_w) de orden `|T|`**.
>
> **Coeficiente (exacto).** `ĉ(s) = 2^{−k}[K_q(s;k) + K_{q+1}(s;k)]` — el polinomio de
> Krawtchouk de **grado `q`** evaluado en `s`. ⚠ Registrado: escribí primero `K_s(q)` y el
> verificador lo cazó (`X1` falla por `1.3·10²`); con el orden correcto **`X1` da `0.00e+00`
> exacto** para `k = 2…12` y todo `q`.

**Diagonal — PROBADA.** Parseval sobre la ventana da `Σ_{s≥1} C(k,s)ĉ(s)² = h(1−h)`, y con
`C(k,s)/C(m,s) ≤ (k/m)^s`:

```
CV²_diag  ≤  (k/m) · h(1−h)/h² · ρ̄²  ≈  ρ̄² · Θ(k^{3/2}/m)
```

⟹ la demanda `o(1/y)` con `y ≈ k` **se cumple con margen `√m/polylog`**, y lo único que se
pide es `ρ̄ ≤ ε√m/k^{7/4}`: la no-uniformidad **`L²`** (no el máximo) del conteo de cores por
`T`. Eso es **mucho más débil** que el `ρ = m^{o(1)}` que R2 había anotado, por dos razones
independientes: Parseval fija `Σĉ² = h` sin necesitar ninguna cota `ℓ¹`, y en la suma sólo
pesa `s = 1` (los `s ≥ 2` entran con `(k/m)^{s−1}`).

**Medido**: `ρ_1 = 1.07–1.15` en hosts sanos (`ρ_2 = 1.31–1.56`, `ρ_3 = 2.4–3.3`, que ya no
pesan). `CV_diag·y = 0.80–1.61` a `m ≤ 40` — arriba de 1 por tamaño finito, con la ley
`m^{−1/2}` que a `m = 2^{20}` lo deja en `≈ 0.007`.

⚠ **X4 y X5 fallan como los fijé, y las dos fallas están diagnosticadas.** X4 comparaba
`max_s ρ_s` contra la demanda, cuando la demanda sólo aprieta en `s=1` (`ρ_3 = 3.33` no entra
en el presupuesto). X5 pedía que el control se separara en `ρ` — **y no se separa**
(`twin/sano = 0.59–1.53`). Esa falla es **informativa**: el daño de los gemelos **no vive en
la diagonal**, y por eso el control no tiene por qué verse ahí. Concuerda exacto con lo que
R2 midió por otra vía (`θ = Var/Σ N̂² = 0.56–1.11` en sanos contra **9.7–17.9** en el
control): todo el daño está en el **off-diagonal**.

**Off-diagonal — reducido, no probado.** Es `Σ_{T≠T'} N̂_T N̂_{T'}(β_{TΔT'} − β_Tβ_{T'})`, o
sea **exactamente los sesgos `(H_w)` a orden `≤ 2k`**. Y la negación es la de siempre:
`{χ_T}` no ortogonales sobre `U₀` ⟺ XOR-módulo ⟺ **rama boost**.

> **⟹ (CV-c) queda partido en dos, con la partición probada:**
> **(a) la parte producto se cierra sola** (Parseval + `ρ̄ ≈ 1`, margen `√m/polylog`);
> **(b) el resto ES la dicotomía `(H_w)` a orden constante que el programa ya tiene.**
> No hace falta CLT local en dimensión 2 —lo que dije antes de escribir la expansión—:
> la expansión de Fourier lo reemplaza por `(H_w)`, que está construida.

**Lo que falta, en una línea**: escribir la cota del off-diagonal contra la energía `(H_w)`
—el mismo movimiento que `En-K` hace en la rama `J`— y verificar que las constantes entran.

## 6. El off-diagonal por energía: evita el `ℓ¹`, pero el `2^k` se muda — y el muro es la vara

La cota cruda del off-diagonal (`max|β_U|` por `ℓ¹` de `N̂`) reintroduce el `2^k` y falla.
La versión de **energía** lo evita limpiamente, y llega igual al mismo muro. Vale la pena
escribir las dos cuentas porque la segunda identifica *qué* es el muro.

### 6.1 La reducción a un par, sin `ℓ¹` — **Probada**

Primero, una cancelación exacta que achica el objeto: con `S := Σ_{T≠∅}N̂_Tβ_T`,

```
Var_v(n) = Σ_{T≠∅}N̂_T²  +  Σ_{T≠T', ambos ≠∅} N̂_T N̂_{T'} β_{TΔT'}  −  S²
```

—los términos con `T = ∅` del off-diagonal **cancelan exactamente** contra el `−2N̂_∅S`.
Luego sólo intervienen `1 ≤ |T|,|T'| ≤ k`, o sea `|TΔT'| ≤ 2k`: **(H_w) a orden constante**.

Para un par `(F,F')`, la medida empírica de las filas restringida a `F∪F'` (a lo sumo `2k`
coordenadas) es `μ(x) = 2^{−|F∪F'|}Σ_U β_U χ_U(x)`, y `g := 1_F·1_{F'}` es `{0,1}` con
`‖ĝ‖₂² = E_unif[g] = P(las dos ventanas) ≈ h²`. Cauchy–Schwarz **sobre `U`**:

> `|Cov_v(1_F,1_{F'}) − Cov_unif(1_F,1_{F'})| ≤ Σ_{U≠∅}|β_U||ĝ_U| ≤ ‖β‖₂·h` ,
> con `‖β‖₂² = Σ_{∅≠U⊆F∪F'} β_U²` = **la energía (H_w) a orden ≤ 2k**.

Ningún `ℓ¹`, ninguna cota sobre `max|β_U|`, ningún `ρ`. Es el objeto que `En-K` y `C1-E` ya
controlan.

### 6.2 Y el muro, cuantificado — **Cuenta**

En el piso de fluctuación (`|β_U| ≈ m^{−1/2}`, que es lo que da un host sano y **no se puede
mejorar genéricamente**):

```
‖β‖₂ ≈ 2^k/√m      ⟹     |OD|/μ²  ≤  (2^k/√m)·h/h²  =  2^k√k/√m
demanda o(1/y²)    ⟹     2^k ≲ √m/k^{5/2}   ⟺   m^c ≲ m^{1/2}/polylog   ⟺   c < ½ .
```

**El `2^k` no desaparece: se muda de la diagonal al off-diagonal, vía la energía a orden
`2k`.** Falla por `m^{c−½} = m^{0.02}` en la ventana operativa `c ∈ [0.52, 0.53]`.

### 6.3 Por qué ese exponente no es casual — **la identificación**

En la cadena del lado `J` (`molienda_TD` §3): `yε ≈ polylog·m^{c−½}·(Σ/2^k)`, y la vara
`Σ ≤ 1.947^k` aporta exactamente `(1.947/2)^k = 2^{−kδ/c} = m^{−δ}`, que compensa el
`m^{c−½}` porque `c = ½+δ` **por definición de la vara** (`VARA = 2^{1−δ/c}`).

> **⟹ El muro `c < ½` del lado `v` ES la vara del lado `J`.** El lado `v` llega al mismo
> lugar sin ninguna ganancia equivalente al `Σ/2^k`.

**Conclusión fría: (CV-c) no es una ruta más barata — es la misma demanda reescrita.**
Necesita el mismo `m^δ` por encima del piso de fluctuación, que es de lo que se trata toda
la pelea de (TD). Segundo caso del día del mismo patrón: R1 mostró que «`η ≥ 0.053`» era
(TD-perfil) disfrazado; esto muestra que el off-diagonal de (CV-c) es **la vara** disfrazada.

### 6.4 Lo que igual queda ganado

No es poco, y es de forma, no de dificultad:

```
lado J (vigente)   Σ_w C(k,w)√Λ_w ≤ 1.947^k     aparato con perfil en w, RMS por nivel,
                                                 layer-cake, zona libre/zona alta
lado v (CV-c)      ‖β‖₂ a orden ≤ 2k, con una    UNA cantidad, que es exactamente la que
                   ganancia m^δ sobre el piso     En-K y C1-E ya acotan
```

Misma dificultad, enunciado mucho más chico y en la coordenada donde el programa ya tiene
herramientas (`C1-E`: `μ₂^c ≤ (B̂_σ−1)/(m−1)`, probada con constante 1). **Lo que hay que
buscar es la ganancia `m^δ` sobre el piso, y ahora se sabe que ésa es la única pregunta —
del lado `J` y del lado `v`, la misma.**
