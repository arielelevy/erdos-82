# El lema del lado host con la hipótesis casi-regular: descomposición marginal/correlación, el mecanismo de dos puntos, y lo que queda

> **Qué es esto (02/09).** El siguiente paso después del test adversarial
> (`vara_adversario_dicotomia_2026-09-01.md`): atacar el lema que falta —«alineación ⟹
> sesgo `(H_w)`» sobre un host FIJO, `TD_cierre` §4— **usando la casi-regularidad (P2)
> como hipótesis activa**, que es lo que el test dijo que hacía falta. Se parte de la forma
> de paridad de (1r′) (`vara_1r_eta` §2), se descompone el objeto en un término MARGINAL
> (por ancla) y uno de CORRELACIÓN (entre anclas), se mide cuál manda, y se identifica el
> mecanismo exacto del marginal (cociente hipergeométrico de dos puntos en el valor clavado),
> verificado en diez hosts. Con eso el lema queda partido en dos enunciados con contenido
> distinto, uno de ellos ya reducido a maquinaria del repo.
>
> Etiquetas: §1 **Enunciado objetivo** · §2 **Cuenta exacta + Medido** · §3 **Probado
> (familia libre) + Medido (compatible, 10/10) + Reducción** · §4 **Medido + Abierto** ·
> §5 **Reducción (ensamblaje) + lo que falta, nombrado**. Código: `codigo/lema_host_anclas.py`,
> `codigo/lema_host_marginal.py` (criterios L0/L1 prefijados en los docstrings).

---

## 1. El objeto y el enunciado objetivo

Celda `(a, b, J₀)`, `|J₀| = w` par. Core compatible `F = J₀ ∪ R`, `R ⊆ Ω := V∖(J₀∪{a,b})`,
`|R| = r := k − w`, con `q_F` el grado común y `h_i := [deg_F(i) + a_i + b_i = q_F + 1]` el
**bit alto** del ancla `i ∈ J₀`. Por (1r′), el signo es `sg_F = ± (−1)^{Σ_{i∈J₀} h_i}` con
prefactor constante en la rebanada, y el consumidor de la vara es

```
        Λ_w  =  Σ_celdas den² · s²  /  Σ_celdas den² ,        s := | E_{F∈𝔉}[ (−1)^{Σ_i h_i} ] | .
```

Lo que la cadena pide (`TD_cierre` §3.2(b)): para `w` en la franja media, la masa `ν_w`
(peso `den²`) de las celdas con `s ≥ 0,947^{r}` es `≤ m^{−2δ}`, `2δ ≈ 0,04`.

> **(L-host) — enunciado objetivo.** Sea `H` el host preprocesado (P1–P2: densidad
> `q ∈ [½, 0,544]`, `(1+ε)`-casi-regular con `ε ≤ 0,2`), con sesgos `(H_j)` raros para
> `j ≤ w+2` (layer-cake) y sin casi-gemelos ((H1)). Entonces la masa `ν_w` de celdas con
> `s ≥ 0,947^r` es `≤ m^{−2δ}`.

## 2. La descomposición marginal / correlación — **Cuenta exacta + Medido**

Con `b_i := E_𝔉[(−1)^{h_i}]` (sesgo **marginal** del ancla `i` sobre la familia compatible)
y `par := E_𝔉[(−1)^{Σh_i}]`:

```
        par  =  Π_i b_i  +  corr ,        corr := par − Π_i b_i     (exacto, es la definición)
        Λ_w  ≤  2·Λ_marg + 2·Λ_corr ,    Λ_marg := Σden²(Πb_i)²/Σden² ,  Λ_corr := Σden² corr²/Σden².
```

**Medido** (`lema_host_anclas.py`, `k = 6`, `w = 2`, 300 celdas, `#F ≥ 8`, criterios
L0 prefijados), `Λ_marg/Λ`:

```
 host                                      Λ (tasa)          Λ_marg/Λ   Λ_corr    lectura
 gnp m=28 / m=32 (control)                 0,051 / 0,044      0,43/0,38  0,027/0,026
 adv v5 m=28 s2 / s3 (alinean, +0,19/+0,11) 0,441 / 0,150     0,65/0,64  0,042/0,049   MARGINAL
 adv v5 m=32 s3 / s2 (+0,08/+0,05)          0,109 / 0,079     0,77/0,61  0,030/0,034   MARGINAL
 grados dispersos s=0,28 m=28 / m=32        0,180 / 0,195     0,60/0,80  0,047/0,036   MARGINAL
 grados dispersos s=0,20 m=28               0,106             0,53       0,041         MARGINAL
 densidad 0,6 m=32                          0,086             0,80       0,025         MARGINAL
 poder v5 m=28 (hom 14, gemelos)            0,996             1,00       0,000         MARGINAL (bits fijos)
 twin en ventana de grados (hom 8)          0,120             0,31       0,078         CORRELACIÓN
 adv v7frio m=28 (casi-regular, no alinea)  0,055             0,25       0,042
```

⟹ **(L0-2) decidido: toda la alineación que las palancas de grados y densidad producen es
MARGINAL** (60–100 % de `Λ`); el término de correlación queda en `0,03–0,05` en todos los
hosts, igual que en gnp — al nivel de piso de estas `#F` — **salvo en el twin**, que es
correlación pura (gemelos = anclas con el mismo bit): exactamente la rama boost. ⟹ el lema
se parte en dos con contenido distinto:

```
(L-marg)  el sesgo marginal b_i de cada ancla está acotado lejos de 1 en la clase casi-regular
(L-corr)  la correlación entre anclas es chica salvo casi-gemelos  (= (H_2) / (H1): boost)
```

## 3. (L-marg): el mecanismo es el cociente de dos puntos en el valor CLAVADO

Sobre la familia compatible, `X_i := |N(i) ∩ R|` toma **dos valores** `{j_i, j_i+1}` (la
ventana del ancla; `j_i = q_F − c_i`, `c_i := |N(i)∩J₀| + a_i + b_i`), y `h_i = [X_i = j_i+1]`.

> **Lema (dos puntos, familia libre) — Probado (una línea).** Si `R` es uniforme entre los
> `r`-subconjuntos de `Ω` con la única restricción `X_i ∈ {j, j+1}`, entonces
> ```
>        b_i  =  (1 − ρ_i)/(1 + ρ_i) ,      ρ_i := P(X_i = j+1)/P(X_i = j) = (d_i − j)(r − j) / ((j+1)(M − d_i − r + j + 1)) ,
> ```
> con `d_i = |N(i)∩Ω|`, `M = |Ω|` (cociente hipergeométrico exacto). En particular, en el
> centro (`j ≈ r·d_i/M`) `ρ_i ≈ d_i/(M − d_i)` y **`b_i ≈ 1 − 2p_i`** (`p_i = d_i/M`): el
> término coherente de la base centrada (`TD_cierre` §1.1). A distancia `z` desviaciones
> estándar del centro, `b_i ≈ z/(2√(r p_i(1−p_i)))`.

**Medido sobre la familia COMPATIBLE** (`lema_host_marginal.py`, criterios L1 prefijados:
`b_pred` = promedio del cociente de dos puntos en el `j` observado de cada core):

```
 host                         anclas   corr(b_med, b_pred)   pendiente   |z| med / p90
 gnp m=28  /  m=32             462/578    +0,82 / +0,86        1,04/1,08   0,58/1,66  ·  0,64/1,55
 adv v5 m=28 s2 / s3           210/268    +0,77 / +0,72        1,10/1,06   0,96/2,07  ·  0,67/1,67
 adv v5 m=32 s3                386        +0,82                1,08        0,84/1,97
 adv v7frio m=28 (casi-reg.)   582        +0,85                1,21        0,50/1,34
 grados s=0,28 m=28 / m=32     48/162     +0,77 / +0,84        0,98/1,09   0,62/1,56  ·  0,95/2,00
 grados s=0,20 m=28            254        +0,80                1,02        0,73/1,86
 densidad 0,6 m=32             586        +0,84                0,97        0,79/1,65
 poder v5 m=28 (gemelos)        60        +0,94                1,04        1,83/2,21
 ── m = 48 (#F ≈ 300–1000 por celda: sin piso) ──
 gnp m=48                      240        +0,91                1,04        0,59/1,50
 densidad 0,6 m=48             240        +0,89                1,00        0,75/1,44
 grados s=0,20 m=48            238        +0,89                1,15        0,78/1,69
```

A `m = 48`, donde `#F` es grande y el ruido del sesgo medido desaparece, la correlación sube a
`0,89–0,91` con pendiente `1,00–1,15`: **13/13 hosts, tres tamaños, cuatro familias**.

★ **(L1-1) CUMPLE 10/10**: el sesgo marginal sobre la familia compatible ES el cociente de
dos puntos de la hipergeométrica libre en el valor clavado, con pendiente `≈ 1` en todos los
hosts — **el condicionamiento por el resto de la compatibilidad (las otras anclas, las
ventanas de `R`, el conteo) no corre el cociente**. Y **(L1-2) muestra la palanca**: en los
hosts que alinean, el valor clavado cae en la **cola** de la hipergeométrica del ancla
(`|z|` mediana 0,84–0,96, p90 ≈ 2, contra 0,58–0,64 en gnp; el poder con gemelos, 1,83).
Ésa es la heterogeneidad de grados en acción: un ancla de grado atípico tiene su ventana
`{j, j+1}` lejos de su media `r·p_i`, y ahí `ρ_i` está lejos de 1.

### 3.1 Consecuencia para la clase casi-regular — **Cuenta**

`j_i − r p_i = (q_F − c_i) − r p_i`. En un host `(1+ε)`-casi-regular de densidad `q`:
`p_i ∈ [q(1−ε), q(1+ε)]` y `q_F = (k+2)·q̄_F` con `q̄_F` la densidad del core (todos los
grados iguales ± 1 ⟹ `q_F ≈ (k+1)q_F/(k+1)`…, en la práctica `q_F` está a `O(√k)` de `kq`
para los cores compatibles típicos), y `c_i ~ Bin(w+2, ·)` con media `≈ (w+2)q`. Luego

```
   z_i  =  (j_i − r p_i)/√(r p_i(1−p_i))  =  O(ε√r) + O(√w/√r) + O(1)        (típico)
   |b_i| ≤  c₁·ε + c₂·√(w/r)/√r + c₃/√r   ⟹   para w ≈ r:  |b_i| ≤ c₁ε + c/√r .
```

Con `ε ≤ 0,2` y `r = Θ(log m)`: `|b_i| ≤ ½` holgado, y `Π_i |b_i| ≤ 2^{−w}` — contra la vara
`0,947^{r}`: `2^{−w} ≤ 0,947^r ⟺ w ≥ 0,078·r`, **cierto en toda la franja media**. Las celdas
donde algún `z_i` es grande son las de `c_i` extremo, o sea `|N(i)∩J₀|` lejos de `wq`: un
sesgo `(H)` del ancla contra `J₀` — masa `ν_w` polinomialmente chica por el layer-cake. ⟹
**(L-marg) cierra en la clase casi-regular MÓDULO el paso «el condicionamiento no corre el
cociente» (§3.2)**, que es lo que la tabla midió con pendiente 1.

### 3.2 El paso que falta en (L-marg): «condicionar por la compatibilidad no corre el cociente» — **Reducción, con maquinaria del repo**

Lo medido: sobre la familia compatible, `P(X_i = j+1 | resto)/P(X_i = j | resto) = ρ_i·(1+o(1))`.
Estructuralmente es el **mismo enunciado que (n1)**: la familia compatible es la libre
TILTEADA por la indicatriz de ventana de `R`, y en `vara_n1_tilt` el tilt de MW resultó
**producto por clases**, con el tilt común cancelando entre numerador y denominador y dejando
`1 + O(1/k)` — allí probado para el ENSEMBLE. Para el host, el análogo es el «tilt de
`W̄(c)`» que `termino3_arquitectura` §2 dejó nombrado como (3a). Lo que la heterogeneidad de
grados rompe es justamente la forma producto del tilt: `q_F` (y con él el valor clavado de
CADA ancla) se acopla a qué vértices entraron en `R`. **En la clase casi-regular ese
acoplamiento es `O(ε)`**, y es el lugar exacto donde (P2) entra en la prueba.
Etiqueta: **Reducción probada del mecanismo + Medido 13/13; la escritura del tilt-producto
para el host casi-regular es lo que falta** (género (3a)/MW, no idea nueva).

### 3.3 El switching explícito, y lo que el test por rebanada enseñó — **Esquema + Medido (instrumento)**

El movimiento que flipea `h_i` SOLO, preservando todo lo demás: `R → R − x + y` con `x ∈ R∩N(i)`,
`u ∈ R∖x` **bajo** y no adyacente a `x`, e `y ∉ R∪N(i)` con el patrón de `x` sobre `F∖x∪{a,b}`
salvo bit `i` apagado y bit `u` prendido. Preserva las ventanas de las otras anclas y de todo
`R∖{x,u}`, la de `u` (bajo→alto), la de `y` (= la de `x`), `e(F)` y el conteo (`i` alto→bajo,
`u` bajo→alto). (Los movimientos que intercambian el bit alto entre dos anclas NO cambian la
paridad: es la observación de `TD_cierre` §2.5 en esta forma.) El conteo doble con patrones
uniformes da `ρ̃_i ≈ ρ_i^{libre} · (r−ℓ′)p_int/(ℓ(1−p_int))`, con `ℓ` los bajos de `R` y
`p_int` la densidad interna — un factor `O(1)` que es `≈ 1` en la clase casi-regular a
densidad `≈ ½`; **la uniformidad de patrones agregada sobre `(x,u)` es donde entran los
sesgos `(H_j)`** (segundo momento, género `lem:E0`).

⚠ **El test por rebanada (`lema_host_tilt.py`, criterios L2) NO resuelve la forma del tilt, y
enseñó dos cosas de instrumento**: (a) el `log(ρ̃/ρ_libre)` por rebanada tiene sd `≈ 0,7` en
TODOS los hosts, a `m = 28` y a `m = 48` — no es ruido de Poisson (a `m = 48` sería 0,2): el
cociente compatible **varía de verdad rebanada a rebanada** en un factor `e^{±0,7}` y **promedia
a 1** (mediana `≈ 0` en gnp/casi-regular/adversarios, y (L1) con pendiente 1 en el agregado);
(b) exigir `≥ 5` cores en cada clase **selecciona** rebanadas con `ρ̃ ≈ 1`, lo que produce un
corrimiento espurio `≈ −log ρ_libre` (visible en el host de densidad 0,6: `−0,46`). ⟹ **el
enunciado correcto de (L-marg) es sobre el sesgo AGREGADO por celda** (que es lo que `Λ`
consume), y la ruta de prueba es el switching **agregado sobre rebanadas** (MW-agregado, el
mismo género que el lema de fibras de n3), no un cociente por rebanada.

## 4. (L-corr): la correlación entre anclas — **Medido + Abierto**

`Λ_corr = 0,025–0,049` en TODOS los hosts sin gemelos (gnp incluido) y `0,078` en el twin
en ventana de grados. A estas `#F` (8–200 por celda) ese nivel es piso de fluctuación
(`corr` tiene ruido `~1/√#F`), así que lo medido es **consistente con `corr → 0`** fuera de
los gemelos, pero no lo prueba. Lo que un twin hace es exacto: anclas gemelas tienen
`X_i = X_{i'}` ⟹ `h_i = h_{i'}` ⟹ `(−1)^{h_i+h_{i'}} = 1`: correlación 1. Casi-gemelos al
`1−2ε₀`: `X_i − X_{i'}` es el conteo de `R` en la diferencia simétrica, de tamaño `ε₀m`;
`P(X_i = X_{i'}) ≈ P(Bin(r, ε₀)-diferencia = 0) = 1 − O(rε₀)` ⟹ correlación `1 − O(rε₀)`.
⟹ **(L-corr) es (H1)/(H_2) por construcción**: correlación entre los bits de dos anclas
⟺ codegrado alto ⟺ sesgo `(H_2)` del par. Su versión cuantitativa (correlación
`≤ f(codegrado)` sobre la familia compatible) es el análogo de (L-marg) a segundo orden y
pide la misma maquinaria (§3.2). **Abierto, con la forma dicha.**

## 5. Estado del lema y lo que falta, nombrado

```
(L-host)        =  (L-marg) ∧ (L-corr) ∧ ensamblaje (layer-cake sobre celdas)   Reducción
(L-marg)        mecanismo IDENTIFICADO y verificado 10/10 (cociente de dos puntos en el valor
                clavado); en la clase casi-regular da |b_i| <= c1*eps + c/sqrt(r) => Π|b_i| <= 2^{-w}
                << 0,947^r en la franja media. FALTA: el tilt-producto para el host casi-regular
                (= (3a), genero MW/n1), donde (P2) entra explicitamente.
(L-corr)        = (H1)/(H_2) por construccion; medido consistente con 0 fuera de gemelos.
                FALTA: la version cuantitativa (misma maquinaria).
ensamblaje      celdas con z_i grande = sesgo (H) del ancla contra J0 => masa polinomialmente
                chica (layer-cake). Escritura.
```

★ **Lo que cambió respecto del 27/08**: el ítem de investigación de la vara («ventana ⊥
carácter», término (3)) **dejó de ser monolítico y dejó de ser misterioso**. Sobre la
familia compatible el objeto se factoriza en sesgos marginales por ancla, cada uno con
fórmula cerrada (dos puntos hipergeométricos) verificada en diez hosts de tres familias
distintas, más una correlación que es literalmente la estructura de gemelos. La
casi-regularidad entra en un lugar preciso: acota la distancia del valor clavado a la media
del ancla, o sea `ρ_i` cerca de 1. Y el único paso no escrito —que el condicionamiento por la
compatibilidad preserva el cociente— es el mismo que el repo ya probó para el ensemble (n1)
y ya tenía nombrado para el host ((3a)).

⚠ Alcance de lo medido: `m = 28–48`, `k = 6`, `w = 2`. Lo Probado es la fórmula de dos
puntos en la familia libre y la cuenta de §3.1; lo Medido es que la compatible se comporta
igual (agregado por celda); lo Abierto es §3.2 y §4.

## 7. El switching agregado de (L-marg), con las entradas de (RB) — **Esquema, con el residuo aislado** (02/09 tarde)

Fijada la celda y el ancla `i`, sean `A₁ = {R ∈ 𝔉 : h_i = 1}`, `A₀ = {R ∈ 𝔉 : h_i = 0}` (sobre
TODA la familia compatible: el enunciado es agregado, §3.3). El movimiento `Φ: (R, x, u) ↦
R − x + y` de §3.3 y su inverso dan el conteo doble

```
   Σ_{R∈A₁} N_fwd(R) = Σ_{R'∈A₀} N_bwd(R') ,
   N_fwd(R) = Σ_{x∈R∩N(i)} Σ_{u∈R∖x bajo, x≁u} N_{S_x}(π*_{x,u}) ,     S_x := (F∖x)∪{a,b},  |S_x| = k+1,
   N_bwd(R') = Σ_{y∈R'∖N(i)} Σ_{u∈R'∖y alto, y∼u} N_{S_y}(π**_{y,u}) ,
```

con `π*_{x,u}` el patrón de `x` sobre `S_x` con el bit `i` apagado y el bit `u` prendido (y la
condición `y ∉ N(i)` ya está en el patrón porque `i ∈ S_x`), `N_S(π) = #{v : A_{v·}|_S = π}`.

**Paso 1 (uniformidad de patrones, PROBADO para `S` típico — `rareza_sesgos_H2` §2).**
`N_S(π) = N̄·(1 + Σ_{∅≠J⊆S} (−1)^{⟨π,J⟩} bias_J)`, `N̄ = m/2^{k+1}`, y para `S` típico la RMS
sobre `π` es `≤ m^{−0,07}`. Sustituyendo en el conteo doble:

```
   |A₁|·E_{A₁}[(j+1)·ℓ_bajo·(1−p_x)]·N̄  ·(1 + ε_fwd)  =  |A₀|·E_{A₀}[(r−j)·ℓ_alto·p_y]·N̄  ·(1 + ε_bwd)
```

donde `ℓ_bajo` (bajos de `R∖x` no adyacentes a `x`) y `ℓ_alto` (altos de `R'∖y` adyacentes a
`y`) son estadísticas del core, y los errores `ε` son los promedios ponderados de
`Σ_{J⊆S} (−1)^{⟨π,J⟩} bias_J` sobre los `(R,x,u)`.

**Paso 2 (el cociente).** Con `ℓ_bajo ≈ ℓ(1−p_int)`, `ℓ_alto ≈ (r−ℓ′)p_int` (los bajos/altos
de `R` y la densidad interna) sale la fórmula de §3.3:
`ρ̃_i = |A₁|/|A₀| = ρ_i^{libre}·TILT·(1+ε_bwd)/(1+ε_fwd)`, `TILT = (r−ℓ′)p_int/(ℓ(1−p_int))`.
*(El factor `(d_i−j)/(M−d_i−r+j+1)` del libre aparece porque los `y` viven en `Ω∖N(i)` y los
`x` en `N(i)`: los `N̄` de un lado y otro son `(M−d_i)/2^{k}` y `d_i/2^{k}` — es el mismo
mecanismo de dos puntos, ahora con la ventana de `R` incorporada.)*

**Paso 3 (el TILT es `O(1)` y `≈ 1` en casi-regular — Cuenta).** Por el conteo,
`#bajos(F) = q_F + 1 − p_a − p_b ≈ kq`, así que `ℓ ≈ rq ± O(√r)` y `ℓ′ = ℓ − 1`;
`p_int ≈ q ± O(ε)` en un host `(1+ε)`-casi-regular. ⟹ `TILT = (1 ± O(1/√r))·(1 + O(ε))`, y
en la fórmula de dos puntos `|b_i| ≤ |1 − ρ̃_i|/(1+ρ̃_i) ≤ c₁ε + c₂/√r + |ε_fwd − ε_bwd|`. Con
`ε ≤ 0,2`: `|b_i| ≤ ½` holgado, como en §3.1.

**Paso 4 (el residuo, AISLADO): los errores `ε_fwd, ε_bwd` son promedios de la desviación de
patrones sobre los `S_x` de cores COMPATIBLES, no sobre `S` uniforme.** Lo que (RB)+Parseval
da es `E_{S uniforme}[Σ_{J⊆S} bias_J²] ≤ m^{−0,28}`. Lo que hace falta es lo mismo con `S = S_x`
para `(R,x)` con `R` compatible — y la familia compatible podría, en principio, seleccionar
cores que contienen sub-caracteres sesgados. Dos rutas, ambas del género MW:

- **(4a) factor de selección.** `P(J ⊆ F | F compatible) ≤ Λ_j · P(J ⊆ F)` con `Λ_j = e^{O(j)}`
  (no `C^{j²}`): entonces `E_{compat}[Σ_{J⊆S_x} bias_J²] ≤ Σ_j Λ_j·C(k+1,j)·avg_j bias² ≤
  Σ_j (2e^{O(1)})^{j}·m^{−(1−b₀)}` que sigue siendo `m^{c′−(1−b₀)}` con `c′ = c + O(1)/ln 2`
  — cierra si `c′ < 1 − b₀`, o sea si la constante del `e^{O(j)}` es chica (hay `0,28` de
  margen en el exponente). Es un enunciado tipo lema de fibras (n3 §3) para la condición
  «`J ⊆ F`» en vez de «`G[S₀] = H`»: MÁS débil que el de fibras (no fija aristas internas,
  sólo pertenencia), así que debería salir del MISMO switching de n3 con `C^{j}` en vez de
  `C^{j²}`.
- **(4b) segundo momento directo.** Acotar `Σ_{(R,x,u)} (N_{S_x}(π*) − N̄)` por Cauchy–Schwarz
  sobre `J`: `≤ N̄·√(Σ_J bias_J²·mult_J²)` con `mult_J = #{(R,x,u): J ⊆ S_x}`; cierra si las
  multiplicidades están repartidas (`mult_J ≲ |A₁|r²·C(k,j)/C(m,j)·e^{O(j)}`), que es otra
  vez (4a) en forma agregada.

⟹ **(L-marg) queda REDUCIDO a (4a): un lema de fibras débil («la compatibilidad no
selecciona `j`-conjuntos más que `e^{O(j)}`») + la escritura de los pasos 1–3.** En el
ensemble (4a) es trivial (invariancia por relabeling); en el host es donde entra, por segunda
vez y en el lugar preciso, la maquinaria de switching que el repo ya tiene para fibras.
Etiqueta: **Esquema (pasos 1–3 con entradas Probadas; 4a Abierto, con forma y precedente).**

## 8. (4a) MEDIDO: la compatibilidad NO selecciona energía — `Λ_j ≈ 1` (02/09 tarde)

`codigo/k3_seleccion_4a.py`, criterios (4a-1..3) prefijados. `Λ_j = E_{F∈𝔉}[e_j(F)]/E_{S unif}[e_j(S)]`,
`e_j(S) = Σ_{J⊆S,|J|=j} bias_J²`, sesgos crudos y centrados por columna; `Λ_col` = forma de colisión
(Parseval: pares de filas que coinciden sobre `F`). `k = 6`, `w = 2`, 60–150 celdas:

```
 host                       cores    Λ_j crudo j=1..6              Λ_j centrado j=1..6           Λ_col   (4a-1)
 gnp m=28                    4990    0,79 1,00 0,94 1,02 1,01 0,95   0,97 1,00 0,95 1,01 1,01 0,97   0,97    OK
 adv v7frio m=28 (casi-reg) 12690    1,05 1,07 0,99 1,03 1,05 0,93   1,01 1,08 0,98 1,04 1,03 0,95   1,03    OK
 twin en ventana m=28       25909    1,02 1,03 1,04 0,98 1,07 0,91   0,90 1,05 0,98 0,99 0,98 0,91   1,02    OK
 grados s=0,20 m=48         10050    0,76 0,92 0,97 1,01 1,00 0,98   0,83 0,92 1,03 1,01 1,01 1,00   0,95    OK
 densidad 0,6 m=48          26936    1,05 1,06 1,03 0,99 1,00 1,02   1,02 1,09 1,01 0,97 1,01 0,96   1,02    OK
 adv v5 m=28 s2 (ALINEA)     1960    0,71 1,21 1,69 1,38 1,32 1,99   0,91 1,21 1,84 1,45 1,58 2,00   1,24    OK (≤ 1,65^j)
```

★ **En la clase, la compatibilidad no selecciona nada: `Λ_j = 1,00 ± 0,08` en todos los
órdenes**, en gnp, casi-regular, twin, grados dispersos y densidad 0,6, con `Λ_col ≈ 1`. La
única selección visible es en el adversario que alinea con grados libres (`Λ_j` hasta 2,0 a
`j = 3, 6`; `Λ_col = 1,24`) — y aun ahí queda muy por debajo de `e^{0,5j}`. ⟹ **(4a) es cierto
con constante ≈ 1 donde el teorema vive**, y donde falla un poco es exactamente donde la vara
se movía (grados fuera de ventana).

### 8.1 (4a) y el paso faltante de (L-marg) son EL MISMO enunciado — y tiene un precedente en el repo

`Λ_col ≈ 1` dice: para un par `(u,v)` fijo con `D = N(u)ΔN(v)`, `P_{F∈𝔉}[F ∩ D = ∅] ≈ P_unif[F∩D = ∅]`.
Y el paso faltante de (L-marg) (§3.2) dice: para `D = N(i)`, la distribución de `|F ∩ D|` sobre
`𝔉` es la hipergeométrica libre (dos puntos). Los dos son casos de

> **(IND-D)** Para todo `D ⊆ V` de tamaño lineal, la ley de `|F ∩ D|` sobre la familia
> compatible es la hipergeométrica libre `(1 + o(1))`.

**Qué es (IND-D) en términos de conteos.** `P_𝔉[F∩D=∅] = #{cores compatibles dentro de
V∖D}/#{cores compatibles}`: el numerador es el conteo de cores del **sub-host `G[V∖D]`** y el
denominador el del host. (IND-D) en la colisión ⟺ **el conteo de cores compatibles es
uniforme sobre sub-hosts de tamaño lineal con precisión `O(1)`**:
`#cores(G[U]) = (|U|/m)^k·#cores(G)·e^{O(1)}` para `U` de tamaño `Θ(m)`.

⚠ **Esto NO lo da M1.** Leído el enunciado (`M1_bulk` §0): M1 es una **cota INFERIOR** por
telescopio, `|𝒮₂∪𝒮₀| ≥ m^{1−ν+Ω(1)}`, con holgura `m^{Θ(y)}` — no un conteo con precisión
`O(1)`. Así que la reducción honesta es:

> **(L-marg) y (4a) ⟸ (CONTEO-PRECISO): el número de cores compatibles de un sub-host de la
> clase de tamaño `Θ(m)` es el del host por `(|U|/m)^k`, a factor `e^{O(1)}`.**

En el ensemble es MW (trivial por relabeling). En el host es la afirmación de que los
conteos de `k`-subconjuntos ventana-regulares dependen de `U` sólo por su tamaño, y ahí es
donde debe entrar la uniformidad `k`-local de patrones de (RB) (los conteos de `k`-sets
regulares dentro de `U` son función de los patrones de las filas de `U` sobre `k`-sets).
**Sigue siendo el único enunciado técnico abierto**, ahora con TRES formas equivalentes
(dos puntos / selección `Λ_j` / conteo preciso en sub-hosts), medido `≈ 1` en la clase, y
con su insumo natural nombrado. K1 aporta que `G[U]` sigue en clase (16/16), que es la
hipótesis que (CONTEO-PRECISO) necesita del sub-host. Etiqueta: **Reducción + Medido**.

## 9. (CONTEO-PRECISO): las dos rutas de prueba y dónde se rompen las dos (02/09, noche)

**Ruta A — Fourier de patrones.** `W(F) = Σ_{E′⊆C(F,2)} Ŵ(E′)·Π_{e∈E′} x̃_e` (expansión ortogonal
respecto del modelo producto con el perfil `q̂_uv`; `|Ŵ(E′)/Ŵ(∅)| ≤ 1,2^{e}`). El término
`E′ = ∅` es el conteo del modelo producto; un patrón con `e` aristas y `j` vértices aporta
`≲ (k/m)^j·hom_{x̃}(E′)`, y el **lema de conteo espectral** da, para `E′` ralo (bosque),
`|hom|/m^j ≤ (B/m)^{e/2} = m^{−(1−b₀)e/2}`; con `C(C(k,2),e)` patrones la serie converge porque
`k⁴·m^{−(1−b₀)/2} → 0`. ⚠ **Se rompe en los patrones DENSOS**: la cota `m·‖X‖^e` no decae ya
para `K₄` (`m^{1−4+6·0,6} = m^{+0,6}`), y hay `2^{C(k,2)}` patrones; controlarlos pide normas
más finas que la operador (Frobenius de potencias = estadísticas de filas de orden ≥ 4).

**Ruta B — CLT local `k`-dimensional (MW sobre el host).** `W(F)` es una condición sobre el
vector de `k` grados de `G[F]`; su densidad conjunta sobre `F` uniforme es un CLT local en
dimensión `k` con covarianza = matriz de codegrados restringida a `F`. Para `F` TÍPICO
(energía `e(F) ≈ E[e]`) la desviación de la covarianza es `o(1)` y la densidad es la del
modelo producto por `e^{O(k³/m)}` ✓. ⚠ **Se rompe en los `F` ATÍPICOS**: Markov con (H2) sólo da
fracción `≤ m^{−0,28}/t`, y `P(W) ≈ (c/√k)^k = m^{−Θ(log log m)}` es MENOR que eso a `m`
grande, así que los atípicos podrían dominar el conteo si fueran ventana-regulares con
probabilidad `O(1)`.

**Las dos rutas convergen en la COLA de la energía sobre `k`-conjuntos**, que (H2) —
segundo orden — no controla: hace falta `E_S[e(S)²]` o más, o sea correlaciones de filas de
orden 4 (`Σ_i x̃_ui x̃_vi x̃_wi x̃_zi`), o una idea distinta.

**Medido** (`codigo/k3_cola_energia.py`, criterios T-1..4 prefijados; `e(S)` centrada por pares
con el estimador de HG12, 2000 `S` por celda):

```
 host            m    k   E[e]    2^k B/m   cv     E[e²]/E[e]²  max/med  frac ≥ 4·med
 gnp            48    6   1,14    4,90      0,19   1,03         1,8      0,000
 perfil η=0,15  48    6   1,20    5,19      0,51   1,26        15,2      0,003
 bloques        48    6   1,07    4,51      0,19   1,03         1,8      0,000
 gnp p=0,6      48    6   1,09    5,10      0,18   1,03         1,7      0,000
 gnp           256    8   0,949   3,86      0,09   1,01         1,4      0,000
 perfil η=0,15 256    8   0,943   3,81      0,11   1,01         1,6      0,000
 bloques       256    8   0,946   3,89      0,09   1,01         1,4      0,000
 gnp p=0,6     256    8   0,936   3,92      0,09   1,01         1,4      0,000
```

⟹ en la clase **no hay cola**: `e(S)` está concentrada en su piso diagonal (`E[e] ≈ 2^k/m`,
la cota `2^k·B/m` es 4× floja), `cv ≈ 0,1` a `m = 256`, ningún `S` de 16.000 sobre `4·media`.
**T-1..T-4 pasan 8/8.** La obstrucción de las dos rutas no se manifiesta en ningún host de la
clase; lo que falta es PROBAR la concentración de `e(S)` desde las hipótesis, y (H2) no alcanza
para eso. Es el enunciado abierto en su forma más chica:

> **(COLA-e)** En un host de la clase (P1–P4 + (H2)), `P_S(e(S) ≥ t·E[e]) ≤ e^{−Ω(t)}` (o
> cualquier decaimiento que bata a `P(W)^{−1} = e^{Θ(k log k)}` en `t ≈ polylog`).

Con (COLA-e), la Ruta B cierra (CONTEO-PRECISO) con maquinaria MW estándar; sin ella, ambas
rutas quedan en Esquema. Etiqueta: **Reducción (a COLA-e) + Medido (8/8 sin cola)**.

> ⛔ **(COLA-e) RETIRADO como intermedio (02/09 noche, `COLAe_sintesis_2026-09-02.md`).** Es
> FALSO en la clase: el host código-ventana de A1 (en clase: P1–P4, (H1), (H2), layer-cake, (RB))
> tiene `Var_S(e)/E[e]² ≈ m^{0,26}`. Pero **la vara no lo necesita**: A3 mostró que basta
> **(4a-ν)** `Λ^D ≤ (τ/4)·m^{0,207}` (primer momento, peso `den²`, holgura polinomial), y el host
> código-ventana, pasado por los tres instrumentos, da alineación al nivel gnp y `Λ_j ≈ 1`.
> La forma `sup` de (4a) es falsa (A2); la `L¹` es la que vale. Ver la síntesis.

## 6. ⚠⚠ Evaluación de viabilidad (02/09, mediodía) — ⛔ RETRACTADA a la tarde: ver `rareza_sesgos_H2_2026-09-02.md`

> **RETRACTACIÓN (02/09 tarde).** Lo de abajo usa sólo el layer-cake y **olvida (H2)**, que es
> hipótesis de T1/T2. Con (H2), En-K + W1 + C1-E-c dan rareza de sesgos de TODO orden con
> exponente `1 − b₀ = 0,8 > c`, y Parseval da la uniformidad `k`-local de patrones en RMS.
> El paso que falta es el switching agregado (técnico), no estructural. Se conserva como
> registro del error (hipótesis olvidada al evaluar viabilidad).

El switching de §3.3 (y cualquier variante que flipee un bit de ancla) necesita contar los
vértices `y` con un **patrón prescripto sobre `k+1` coordenadas** del core: una estadística
`k`-LOCAL del host. Lo que la rama de conteo de (RAM) tiene como hipótesis es el layer-cake
(`teorema_RAM` §0.1): para cada orden `j ≤ 2r` y escala `t`, la fracción de `j`-conjuntos con
sesgo `≥ t` es `≤ m^{−C_cake(t)}`, `C_cake(t) = c(1 − log₂(1/t)/2) + 4γ`, `c = 0,52`.

**La cuenta.** Un core tiene `2^{k+2} ≈ m^{c}/2` subconjuntos. Para `t = 1` el exponente
`c + 4γ` está diseñado exactamente para que una celda típica no contenga NINGÚN subcarácter
degenerado: `m^{c}·m^{−c−4γ} = m^{−4γ} < 1`. Pero para `t = ½`, `C_cake = c/2 + 4γ ≈ 0,26`, y
una celda típica contiene `≈ m^{c/2 − 4γ} ≈ m^{0,26}` subcaracteres con sesgo `≥ ½` (si los
sesgados están repartidos). Eso deforma los conteos de patrones de la celda por factores
`O(1)`: **la entrada del switching no está disponible bajo la hipótesis.** (H2) (`B_spec ≤
m^{0,2}`) mata los PARES sesgados — fracción `≤ 16 m^{−1,8}` por Frobenius — pero no
controla los órdenes `j ≈ 5–10`, que son los que pesan en un patrón de `k+1` bits.

**Consecuencia.** Con la arquitectura actual, lo que se puede probar es:

```
T-ens                                   PROBADO (ensemble)
(L-marg), (L-corr) bajo «familia compatible k-localmente cuasi-aleatoria»   PROBABLE (switching
                                        agregado, genero MW; el mecanismo esta verificado 13/13)
«las hipotesis de la rama de conteo ⟹ cuasi-aleatoriedad k-local»          NO SE VE COMO:
                                        el layer-cake deja m^{0,26} subcaracteres de sesgo 1/2
                                        por celda tipica; y agregar la hipotesis no sirve porque
                                        su negacion es una estructura k-local, no un homogeneo:
                                        no hay Ramsey que la convierta en hom grande.
```

⟹ **T2 queda condicional a una hipótesis de cuasi-aleatoriedad `k`-local del host**, más
fuerte que la vara medida y más débil que el ensemble. Toda la evidencia dice que es
verdadera (sin contraejemplo en clase en el test adversarial; margen 0,63 contra 0,94 en la
clase casi-regular), pero no es teorema.

**La única salida que veo, y no es chica**: probar que en un host casi-regular en clase, con
(H1) y (H2), los sesgos de orden `j ≤ k` son mucho MÁS raros que lo que el layer-cake permite
— subir `C_cake(t)` por encima de `c` para todo `t` (o sea: cada celda típica sin subcaracteres
de sesgo constante). Es un lema de Ramsey cuantitativo NUEVO (estructura `j`-local ⟹ `hom`
grande, con constantes que dependan sólo de `C`), no escritura. Si sale, la vara cierra con el
switching de §3.3. Si no sale, (RAM) se publica condicional, con la hipótesis nombrada así.
