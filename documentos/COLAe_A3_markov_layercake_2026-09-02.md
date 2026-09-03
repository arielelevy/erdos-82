# (COLA-e) A3: ¿la vara necesita (COLA-e) o le alcanza Markov? — la contabilidad típico/atípico con la medida `ν_w` correcta

> **Qué es esto (02/09, noche).** `lema_host_casi_regular` §9 deja (CONTEO-PRECISO) reducido a
> (COLA-e) porque la ruta CLT local (Ruta B) sólo controla los cores de energía TÍPICA, y para
> el CONTEO los atípicos —fracción `m^{−0,28}/τ` por Markov con (RB)— pesan más que el evento
> ventana `P(W) ≈ (c/√k)^k`. Acá se pregunta lo mismo para la **VARA**, que no cuenta: promedia
> signos. Se hace la contabilidad exacta con la medida `ν_w` de `TD_cierre` §3.2 (peso `den²`
> por celda), se identifica la única desigualdad que hace falta, se testea la estabilidad de
> «típico» bajo el switching de §3.3, y se mide todo a `m = 48` sobre la familia compatible
> COMPLETA de un par `(a,b)` (todas las celdas, no una muestra).
>
> **Veredicto en una línea:** la vara **NO necesita (COLA-e)**; lo que necesita es una
> desigualdad de PRIMER momento sobre la selección de la compatibilidad, **(4a-ν)**, con
> holgura POLINOMIAL `m^{0,207}` — no la precisión `e^{O(1)}` de (CONTEO-PRECISO) — y es la
> misma cantidad que `k3_seleccion_4a` midió `≈ 1`. Markov solo NO alcanza: da la rareza sobre
> `k`-conjuntos UNIFORMES y la vara la pide sobre la familia compatible con peso `den²`; el
> puente es (4a-ν). (COLA-e) sale del camino crítico de la vara.
>
> Etiquetas: §1 **Cuenta (exacta)** · §2 **Probado (identidades) + Cuenta (exponentes)** ·
> §3 **Cuenta + Medido** (estabilidad) · §4 **Reducción** (enunciado) · §5 **Medido** (tabla) ·
> §6 qué falta. Código: `codigo/colae_a3.py` (criterios A3-0..A3-5 prefijados en el
> docstring); logs `codigo/resultados_funsearch/colae_a3_m48_C2.log`, `..._C125.log`.

---

## 1. El objeto y la demanda exacta — **Cuenta**

Par deficiente `(a,b)` fijo; `𝔉 = 𝔉(a,b)` los `k`-conjuntos compatibles de `V∖{a,b}`. Celda
`c = J₀`, `|J₀| = w`, `𝔉_c = {F ∈ 𝔉 : F ⊇ J₀}`, `den_c = |𝔉_c|`, `sg_F = (−1)^{Σ_{i∈J₀} h_i}`
(por `η± = 1`, `Σ|η| = den_c`), `T_c = Σ_{F∈𝔉_c} sg_F`, `s_c = |T_c|/den_c`.

```
   ν_w(c) = den_c² / Σ_c den_c² ,      Λ_w = Σ_c T_c² / Σ_c den_c² = E_{ν_w}[ s_c² ] ,
   ϱ_c := s_c^{1/r} ,  r = k − w ,      demanda (TD_cierre §3.2b):  q_w(u) := ν_w(ϱ ≥ u) ≤ m^{−C_TD(u)}
   para u ∈ (ϱ₀, 1],  ϱ₀ = 2^{1−δ/c} − 1 = 0,947 ,  C_TD(u) = 2δ + 2c·log₂((1+u)/2) ,  C_TD(1) = 2δ = 0,04 .
```

Energía `e(F) = Σ_{J⊆F, |J|≥2} bias_J²` (centrada por pares, como `k3_cola_energia`). Típico:
`e(F) ≤ τ`. `𝔉_c = 𝔉_c^typ ⊔ 𝔉_c^atyp`, `A_c := |𝔉_c^atyp|`, `φ_c := A_c/den_c`, y

```
   s_c ≤ (den_c^typ/den_c)·s_c^typ + φ_c ≤ s_c^typ + φ_c ,     s_c^typ := |Σ_{typ} sg_F| / den_c^typ .      (1)
```

(1) es la desigualdad triangular; verificada celda a celda en todas las corridas (`s ≤ s_typ + φ`
OK, 0 fallas).

**Lo que la ruta típica entrega (hipótesis de trabajo, la deuda está en §6):** fuera de una
masa `ν_w ≤ m^{−2δ}/2`, `s_c^typ ≤ u_typ^r` con `u_typ ≤ ϱ₀(1−κ₀)`, `κ₀ > 0` fijo (medido en
clase: `u_typ = 0,555–0,660` a `k=6`, §5; contra `0,947`). Entonces, para `r ≥ r₀ := ln2/ln(ϱ₀/u_typ)`
(`r₀ ≤ 2` con `u_typ ≤ 0,67`), `u_typ^r ≤ ϱ₀^r/2`, y de (1): `s_c ≥ u^r > ϱ₀^r ⟹ φ_c ≥ ϱ₀^r − u_typ^r ≥ η`,

```
   η := ϱ₀^r / 2 ,      q_w(u) ≤ m^{−2δ}/2 + ν_w( φ_c ≥ η )      para TODO u ∈ (ϱ₀, 1]  a la vez.        (2)
```

⟹ **la única demanda nueva es `ν_w(φ_c ≥ η) ≤ m^{−2δ}/2 = m^{−0,04}/2`**, con `η = ϱ₀^r/2`.
Exponente de `η` en la franja media (`r/k ∈ [0,2, 0,8]`, `k = c·log₂ m`, `c = 0,52`):
`log_m ϱ₀^r = (r/k)·c·log₂ ϱ₀ = −0,0409·(r/k)` ⟹ `η = m^{−0,0327}/2` (peor caso `r = 0,8k`),
`m^{−0,0204}/2` a `w = k/2`, `m^{−0,0082}/2` a `r = 0,2k`.

## 2. La contabilidad con `ν_w` (peso `den²`), y la desigualdad que hace falta — **Probado (identidades) + Cuenta**

**Markov en celdas.** `ν_w(φ_c ≥ η) ≤ E_{ν_w}[φ_c]/η`. Y

```
   E_{ν_w}[φ_c] = Σ_c den_c·A_c / Σ_c den_c²  =  Σ_{F∈𝔉^atyp} D(F) / Σ_{F∈𝔉} D(F) ,      D(F) := Σ_{J₀⊆F,|J₀|=w} den(J₀) = Σ_{F'∈𝔉} C(|F∩F'|, w).   (3)
```

*Prueba.* `Σ_c den_c A_c = Σ_c Σ_{F∈𝔉_c} Σ_{F'∈𝔉_c^atyp} 1 = Σ_{F'∈atyp} Σ_{J₀⊆F'} den(J₀)`, y
`Σ_c den_c² = Σ_{F'∈𝔉} D(F')`. ∎ (Verificada exacta, `|id| ≤ 2e−16`, 16/16 filas — (A3-1).)

O sea: **la media `ν_w` de la fracción atípica es la fracción atípica de los cores bajo el peso
`D(F)`** = número de pares `(F', J₀)` con `J₀ ⊆ F∩F'`, `F'` compatible (el «grado de pares» del
core). Con `ν` uniforme sobre celdas sería `Σ_c φ_c/#celdas`; con uniforme sobre cores sería
`φ_unif := |𝔉^atyp|/|𝔉|`. La diferencia con `φ_unif` es exactamente la variación de `D(F)` entre
cores.

**Markov en energía (por core).** `1_{atyp}(F) ≤ e(F)/τ` ⟹

```
   E_{ν_w}[φ_c] ≤ (1/τ)·Σ_F e(F) D(F) / Σ_F D(F)  =  (1/τ)·E_{ν_w}[ E_{𝔉_c}[e] ]  =:  Λ^D · E_unif[e] / τ ,     (4)
   Λ^D := E_{ν_w}[ E_{F∈𝔉_c}[e(F)] ] / E_{S unif}[e(S)]       (el factor de selección (4a), PONDERADO por den²).
```

(Segunda identidad de (4), verificada exacta — (A3-1).) Con (RB) §2: `E_unif[e] ≤ 2^k(1/m +
e√k·m^{−(1−b₀)}) = m^{−0,28+o(1)}`. Juntando (2)–(4):

```
   ν_w(φ_c ≥ η) ≤ Λ^D · (2/τ) · m^{−0,28 + 0,0327 + o(1)}   ≤  m^{−0,04}/2
   ⟺   (4a-ν):   Λ^D  ≤  (τ/4) · m^{0,207 − o(1)}          (peor w de la franja; 0,22 a w = k/2; 0,232 a w = 0,8k).
```

> **Ésta es la desigualdad que hace falta, y es UNA.** No es (COLA-e): no pide nada sobre la
> cola de `e(S)` en `k`-conjuntos uniformes (ahí Markov ya da `m^{−0,28}`, que sobra). Pide que
> **la familia compatible, pesada por `den²` (= por pares que comparten `w` vértices), no tenga
> energía media más que `m^{0,207}` veces la uniforme.** Es (4a) de `lema_host` §7 con dos
> cambios: el peso `D(F)` en vez de uniforme sobre cores, y **holgura polinomial** en vez de
> `e^{O(j)}` con constante chica. En términos por orden: si `Λ_j^D ≤ C₁^j` para todo `j`,
> `Λ^D ≤ ((1+C₁)/2)^k = m^{c·log₂((1+C₁)/2)}` y (4a-ν) ⟺ `C₁ ≤ 1,636` — el criterio (4a-1) de
> `k3_seleccion_4a` (`Λ_j ≤ 1,65^j`) es, casi al número, la holgura de la vara.

**¿Sale de Markov + Cauchy–Schwarz?** Markov es lo que ya se usó dos veces ((2) en celdas, (4)
en energía). Cauchy–Schwarz SEPARA (4a-ν) en dos factores más familiares pero no la evita:

```
   (i)  vía máximo:      Λ^D ≤ Λ · (D_max/D̄) ≤ Λ · (den_max/den̄)          [D_max ≤ C(k,w)den_max ; D̄ = Σden²/|𝔉| ≥ C(k,w)den̄]
   (ii) vía C–S:         Λ^D ≤ √( E_𝔉[e²] / E_unif[e]² ) · √( E_𝔉[D²] ) / E_𝔉[D]
```

con `Λ = E_𝔉[e]/E_unif[e]` el (4a) uniforme de §8. (i) pide `Λ·den_max/den̄ ≤ m^{0,207}`: el
(4a) uniforme más la **dispersión de tamaños de celda** (el análogo host de (8b), que en el
ensemble es `O(1)`; en un host `(1+ε)`-casi-regular las celdas cuyos `J₀` tienen grado
`q(1±ε)` difieren por `e^{±Θ(ε²r)} = m^{±Θ(ε²c)}`, polinomial chico: `ε = 0,2` da exponentes
`≈ 0,02`, dentro de la holgura). (ii) pide un SEGUNDO momento de `e` sobre cores compatibles
(más débil que (COLA-e), pero ya no de primer momento) y el de `D`. **(4a-ν) directa es lo
más barato: primer momento, una cantidad, medida.** ⟹ en la clase casi-regular la
descomposición (i) cuesta `m^{Θ(ε²c)} ≪ m^{0,207}` y deja TODA la demanda en `Λ ≤ m^{0,18}`.

**Nota sobre el segundo momento de celdas (no hace falta).** `ν_w(φ_c ≥ η) ≤ E_ν[φ_c²]/η²` con
`E_ν[φ²] = Σ_c A_c²/Σden² = #{pares atípicos que comparten ≥ w}/#{pares}`, que sería `≈ φ_unif²`
si los atípicos no se agrupan por `J₀` compartido: ganancia cuadrática, pero exige controlar
la agrupación (dos cores que contienen el mismo `J` sesgado son atípicos los dos). Se deja.

## 3. Estabilidad de «típico» bajo el switching de §3.3 — **Cuenta + Medido**

El movimiento `Φ: (R,x,u) ↦ R − x + y` (`x ∈ R∩N(i)`, `u ∈ R∖x` bajo, `x ≁ u`, `y ∉ F∪{a,b}` con el
patrón de `x` sobre `S_x = (F∖x)∪{a,b}` salvo bit `i` apagado y bit `u` prendido). Con
`e_x(F) := Σ_{J∋x, J⊆F} bias_J²` (energía que se lleva UN vértice),

```
   e(F − x + y) = e(F) − e_x(F) + e_y(F − x + y)          (exacto: los J ⊆ F∖x no cambian).        (5)
```

**(a) La cláusula del encargo `max_x e_x(F) ≤ C′E[e]/k` es FALSA por un factor `≈ k/2`.** Cada
`J` de tamaño `j` aporta a `j` de los `k` vértices y el orden dominante es `j ≈ k/2` (`C(k,j)`
contra `avg_j bias² ≈ 1/m` plano en `j`): `Σ_x e_x = Σ_J |J| bias_J² ≈ (k/2)·e`. **Medido:
`e_x/e` mediana `0,537–0,540` y `max_x e_x/e` mediana `0,644–0,653` en los 4 hosts, 8 pares
(A3-5 OK, 8/8 pares).** La cláusula vertexwise es redundante con `e ≤ τ` (`e_x ≤ e`) y **no controla nada
del switching**: el vértice que SALE sólo puede bajar la energía; el riesgo es el que ENTRA.

**(b) La definición estable.** De (5), `F′` sale de típico sólo si `e_y(F′) > τ − e(F) + e_x(F)`.
Dos niveles: **fuente `typ_{τ/2} = {e ≤ τ/2}`, destino `typ_τ`**; entonces salir exige
`e_y(F′) > τ/2`, y como el switching sólo se consume en AGREGADO (§3.3), el enunciado
correcto es sobre la FUGA

```
   L := #{(R,x,u,y) : R ∈ A₁^{typ}, R′ = R−x+y ∉ typ_τ}  ≤  Σ_{(R,x,u)} N(π*_{x,u})·P_{y∈clase π*}( e_y(S_x∪y) > τ/2 )
      ≤  (2/τ) Σ_{(R,x,u)} N(π*)·A_{π*}(S_x) ,          A_π(S) := avg_{y ∈ clase π sobre S} e_y(S∪y) ,      (6)
```

o sea: **la fuga relativa al conteo principal `Σ N(π*)` es el promedio `N`-ponderado de
`2A_{π*}(S_x)/τ` sobre los movimientos.** `A_π(S)` es la energía de extensión promedio de la
clase de patrón `π`. Su control tiene una identidad gratis y un resto:
- **identidad (size-biased, exacta):** `E_{x∉S}[A_{π(x)}(S)] = Σ_π (N(π)/m)A_π = (1/m)Σ_y e_y(S∪y) =: ext(S)`,
  y `E_S[ext(S)] ≈ E[e]/2 = m^{−0,28+o(1)}` — para la clase PROPIA de `x` la fuga es
  `m^{−0,28}`-rara por Markov, sin selección;
- **el resto:** el switching usa la clase `π(x) ⊕ e_i ⊕ e_u` (distancia Hamming 2), y pasar de
  `A_{π(x)}` a `A_{π(x)⊕δ}` pide la uniformidad `N(π⊕δ) ≈ N(π)` de los conteos de patrón sobre
  `S_x` (RB §2, RMS `√e(S_x)`), en forma de segundo momento sobre `π`. Es el mismo género que
  (4a-ν): **la clase de patrón no selecciona energía de extensión.**

**Medido (A3-3), `m = 48`, `k = 6`, `w = 2`, 60 celdas con `den ≥ 20` por par, 7.000–32.000
movimientos por par:** sanidad de §3.3 **100 %** (toda imagen es compatible, con el mismo
`(q,p_a,p_b)` y `h_i` flipeado — 16/16 filas, 0 excepciones); `e_y(F′)` a lo largo del switching
contra `e_y` promediado sobre TODO `y ∉ F∪{a,b}` para el mismo `(F,x)`: **cociente `0,961–1,027`** (8/8 pares)
(la clase de patrón no selecciona energía de extensión, al nivel del instrumento); salidas
(`R` típico, `R′` atípico): con `C = 2`: `0–1,6 %` (8/8 OK); con `C = 1,25` (≈ 10 % de atípicos, para que
haya masa): `5,7–10,1 %`, **siempre por DEBAJO de la fracción atípica base (`9–14 %`)** —
consistente con (5): el switching parte de `e ≤ τ` y quita `≈ e/2` antes de sumar `e_y`.
⚠ Una fila del instrumento (`bloques`, par 1, `C = 1,25`) da `10,08 %` contra el criterio
`≤ 10 %`: FALLADO como se fijó, y se declara; la lectura correcta a ese `C` es contra la base
(`13,6 %`), pero el criterio no se mueve después de medir.

## 4. El enunciado resultante — **Reducción**

> **(VARA ⟸ TÍPICA + MARKOV + (4a-ν)).** Sean `c = 0,52`, `δ = 0,02`, `b₀ = 0,20`, `ϱ₀ = 0,947`,
> `w ∈ [0,2k, 0,8k]`, `τ = τ(m) ∈ [m^{−θ_τ}, τ₀]`. Supóngase
> **(TÍPICA)**: fuera de una masa `ν_w ≤ m^{−2δ}/2`, `|Σ_{F∈𝔉_c^{typ}} sg_F| ≤ u_typ^{r}·|𝔉_c^{typ}|` con `u_typ ≤ ϱ₀(1−κ₀)`;
> **(RB)**: `E_{S unif}[e(S)] ≤ m^{−(1−b₀−c)+o(1)} = m^{−0,28+o(1)}` (Probado desde (H2), `rareza_sesgos_H2` §2);
> **(4a-ν)**: `Λ^D ≤ (τ/4)·m^{0,207−o(1)}`, i.e. `E_{ν_w}[E_{𝔉_c}[e]] ≤ (τ/4) m^{0,207}·E_unif[e]`.
> Entonces `q_w(u) ≤ m^{−C_TD(u)}` para todo `u ∈ (ϱ₀,1]` y todo `w` de la franja: **la vara
> (T2) queda probada** en la forma que `TD_cierre` §3.2(b) consume.
> *Prueba:* (1)–(4). ∎  Con `τ = m^{−θ_τ}` la holgura de (4a-ν) baja a `0,207 − θ_τ`.

**Dónde queda (COLA-e).** Su papel en §9 era hacer `P(atyp) ≪ P(W)` para que los atípicos no
dominen un CONTEO. En la vara los atípicos entran LINEALMENTE, como fracción `φ_c` sumada a
`s_c^typ`, y la fracción `m^{−0,28}` que Markov ya da le gana a la demanda
`m^{−0,04}·η = m^{−0,073}` con `0,207` de sobra. La cola NO aparece: **(COLA-e) está fuera del
camino crítico de la vara.** Lo que sí está es (4a-ν), que es una afirmación de SELECCIÓN
(compatibilidad vs energía), no de cola; (COLA-e) ⟹ (CONTEO-PRECISO) ⟹ (4a-ν) es UNA ruta de
prueba (la de §9), y la holgura polinomial abre la otra: un lema de fibras débil con constante
por vértice `≤ 1,63` (§2), que es lo que §7(4a) ya nombraba con «hay 0,28 de margen».

⚠ **Deuda preexistente que esta nota hace visible, no crea:** cada paso «fracción de `J₀` con
propiedad `P` chica ⟹ masa `ν_w(P)` chica» del layer-cake (p.ej. `lema_host` §3.1, «celdas con
`z_i` grande = sesgo del ancla, masa polinomialmente chica») paga `ν_w(P) ≤ (den_max/den̄)²·frac(P)`;
en casi-regular eso es `m^{Θ(ε²c)}`, dentro de holgura, pero hay que escribirlo una vez.

## 5. Tabla — **Medido** (`m = 48`, `k = 6`, familia compatible COMPLETA por par `(a,b)`, 2 pares por host)

`|𝔉| = 16.000–49.000` cores por par; `w = 2`: 1035 celdas (todas); `w = 3`: ≈ 14.000–15.000 celdas.
Instrumento validado: (A3-0) enumerador vectorizado = `lema_host_anclas.celda` literal, **0/20
diferencias en los 8 pares**; (A3-1) identidades (3) y (4) exactas a `2e−16`, 16/16 filas por corrida.

```
 C = 2 (criterio prefijado)     E_unif[e]  cv    Λ     típicos k-sets/cores   w  den_max/den̄  E[D²]/E[D]²  Λ_w (u_typ)   Λ_w^typ   φ_unif  E_ν[φ]  E_ν[φ]/φ_unif  Λ^D/Λ   ν(φ≥η)   E_ν[φ]/η
 gnp        (8,36)   |𝔉|=44953   1,132  0,19  1,007   1,000 / 1,000          2   3,46   1,036   0,0319 (0,650)  0,0319   0,0000  0,0000   —        1,003   0        6,5e−5
                                                                              3   8,55   1,072   0,0303 (0,558)  0,0303   0,0000  0,0000   —        1,004   0        3,2e−5
 gnp        (33,20)  |𝔉|=49122   1,136  0,19  1,006   1,000 / 0,9999         2   2,97   1,031   0,0347 (0,657)  0,0347   0,0001  0,0001   1,38     1,006   0        3,5e−4
                                                                              3   7,25   1,066   0,0292 (0,555)  0,0292   0,0001  0,0002   1,57     1,009   0        3,8e−4
 perfil η=0,15 (8,36) |𝔉|=16285  1,216  0,50  0,935   0,985 / 0,991          2   4,03   1,054   0,0288 (0,642)  0,0288   0,0090  0,0091   1,00     1,007   0        2,3e−2
                                                                              3  12,74   1,122   0,0528 (0,613)  0,0529   0,0090  0,0090   0,99     1,009   3,0e−4   2,1e−2
 perfil η=0,15 (33,20) |𝔉|=25016 1,213  1,09  0,997   0,978 / 0,983          2   5,14   1,070   0,0329 (0,653)  0,0329   0,0173  0,0161   0,93     1,001   1,2e−3   4,0e−2
                                                                              3  10,39   1,126   0,0446 (0,596)  0,0446   0,0173  0,0157   0,91     1,001   1,7e−3   3,7e−2
 bloques    (8,36)   |𝔉|=25005   1,082  0,19  1,033   1,000 / 0,999          2   4,98   1,067   0,0362 (0,660)  0,0360   0,0009  0,0013   1,37     1,016   0        3,1e−3
                                                                              3  11,06   1,137   0,0477 (0,602)  0,0477   0,0009  0,0014   1,58     1,022   1,0e−7   3,4e−3
 bloques    (33,20)  |𝔉|=44645   1,064  0,19  1,015   1,000 / 1,000          2   3,67   1,041   0,0350 (0,658)  0,0350   0,0001  0,0001   1,10     1,002   0        2,5e−4
                                                                              3   8,14   1,078   0,0333 (0,567)  0,0332   0,0001  0,0001   1,15     1,003   0        2,4e−4
 gnp p=0,6  (8,36)   |𝔉|=42078   1,090  0,19  0,998   1,000 / 1,000          2   3,91   1,045   0,0280 (0,640)  0,0280   0,0002  0,0001   0,83     0,998   0        3,5e−4
                                                                              3   8,93   1,096   0,0302 (0,558)  0,0302   0,0002  0,0001   0,72     0,998   0        2,8e−4
 gnp p=0,6  (33,20)  |𝔉|=38750   1,086  0,19  1,002   1,000 / 1,000          2   3,92   1,060   0,0284 (0,641)  0,0284   0,0001  0,0001   1,00     1,001   0        1,3e−4
                                                                              3   8,41   1,115   0,0386 (0,581)  0,0386   0,0001  0,0001   0,98     1,002   0        1,2e−4
```

```
 switching §3.3 (w=2, 60 celdas/par)   movimientos   sanidad   h_i flip   salidas C=2      salidas C=1,25 (base atíp.)   e_y switching / e_y todo y
 gnp (8,36) / (33,20)                  31690 / 31998  1,000     1,000      0,000 / 0,000    0,067 (0,103) / 0,081 (0,101)  0,998 / 1,016
 perfil (8,36) / (33,20)                6991 / 15477  1,000     1,000      0,0045 / 0,016   0,057 (0,090) / 0,077 (0,109)  0,961 / 1,027
 bloques (8,36) / (33,20)              17520 / 31723  1,000     1,000      0,0002 / 0,000   0,101 (0,136) / 0,069 (0,105)  0,998 / 0,994
 gnp p=0,6 (8,36) / (33,20)            26787 / 28825  1,000     1,000      0,000 / 0,000    0,075 (0,091) / 0,071 (0,092)  1,001 / 0,992
```

```
 C = 1,25 (instrumento: ≈10 % atípicos para medir cocientes con masa)   φ_unif   E_ν[φ] (w=2 / w=3)    E_ν[φ]/φ_unif    Λ^D/Λ          Λ_w^typ vs Λ_w (w=2)
 gnp (8,36) / (33,20)                                                    0,103 / 0,101   0,105,0,105 / 0,107,0,109   1,02–1,08    1,003–1,009   0,0316 vs 0,0319 / 0,0343 vs 0,0347
 perfil (8,36) / (33,20)                                                 0,090 / 0,109   0,092,0,093 / 0,109,0,109   1,00–1,03    1,001–1,009   0,0290 vs 0,0288 / 0,0320 vs 0,0329
 bloques (8,36) / (33,20)                                                0,136 / 0,105   0,157,0,166 / 0,107,0,107   1,02–1,21    1,002–1,022   0,0308 vs 0,0362 / 0,0345 vs 0,0350
 gnp p=0,6 (8,36) / (33,20)                                              0,091 / 0,092   0,087,0,087 / 0,091,0,092   0,95–1,00    0,998–1,002   0,0284 vs 0,0280 / 0,0286 vs 0,0284
```

**Lectura (con la trampa del `m` chico declarada).**
1. **La ponderación `den²` no concentra atípicos**: `E_ν[φ]/φ_unif = 0,95–1,21` con masa real
   (`C = 1,25`), y `Λ^D/Λ = 0,998–1,022` en 16/16 filas por corrida (A3-4 OK, 32/32). A este `m` la dispersión de
   celdas es grande (`den_max/den̄ = 3–13`) y aun así `D(F)` está concentrado (`E[D²]/E[D]² =
   1,03–1,14`), que es lo que la cota (i) de §2 tira y la identidad (3) no necesita.
2. **La cancelación sobre típicos es la de la familia entera**: `Λ_w^typ = Λ_w` a 3 cifras con
   `C = 2` y dentro del 2–15 % con `C = 1,25`; `u_typ = 0,555–0,660` contra `ϱ₀ = 0,947`: el
   margen `κ₀` que (2) usa existe con holgura en la clase.
3. **`ν(φ_c ≥ η)` medido es 10–1000× menor que la cota de Markov `E_ν[φ]/η`**: Markov es floja
   acá, como se espera; no se lee nada asintótico de eso.
4. ⚠ A `m = 48`, `E[e] ≈ 2^k/m` es puro término diagonal (`avg bias² ≈ 1/m`) y `cv ≈ 0,19` es la
   fluctuación χ² de `2^k` sumandos: la concentración de `e` es trivial y NO es evidencia de
   (RB) ni de (COLA-e). Lo que se verifica a `m` chico son las IDENTIDADES (3)–(5), la sanidad
   del switching y que los cocientes de selección (`Λ^D/Λ`, `e_y` clase/todo, `E_ν[φ]/φ_unif`)
   están en `1 ± 0,2`. El contenido de (4a-ν) es asintótico (`2^k ≪ m^{0,8}` pide `m ≫ 10⁶` a
   `k = 6`).

## 6. Qué falta exactamente (≤ 10 líneas)

```
(4a-ν)   Λ^D ≤ (τ/4)·m^{0,207}: la familia compatible pesada por den² no tiene energía media más que m^{0,207}
         veces la uniforme.  PRIMER momento, holgura polinomial. Medido Λ^D = 0,94–1,06, Λ^D/Λ = 0,998–1,022 (16/16 filas, 4 hosts). ABIERTO; dos rutas:
         (COLA-e) ⟹ CONTEO-PRECISO ⟹ (4a-ν) [§9], o fibras débil con C por vértice ≤ 1,63 [§7(4a)].
(TYP-1)  el cociente de dos puntos sobre 𝔉_c^{typ} (§7 pasos 1–3 restringidos a típicos): u_typ ≤ 0,947(1−κ₀)
         fuera de masa m^{−0,04}/2. Deuda: el error por patrón ESPECÍFICO π* vs la RMS √τ (el (4b) de §7), y fijar τ.
(TYP-2)  la fuga (6): promedio N-ponderado de A_{π*}(S_x)/τ sobre los movimientos típicos = o(1). Identidad
         size-biased para la clase propia (gratis); el paso a la clase ⊕e_i⊕e_u pide RB §2 en 2º momento sobre π.
(TYP-3)  (L-corr) sobre típicos: correlación entre anclas o(1) salvo casi-gemelos ((H1)). Sin cambio (§4 de lema_host).
(ENS)    fracción de J₀ → masa ν_w: (den_max/den̄)² ≤ m^{o(1)} o versión pesada de (RB). Deuda de TODO el layer-cake.
(COLA-e) FUERA del camino crítico de la vara. Sigue siendo lo que cierra (CONTEO-PRECISO) con precisión e^{O(1)}.
```
