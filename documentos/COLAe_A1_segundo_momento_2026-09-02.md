# (COLA-e) por segundo momento: la varianza exacta de `e(S)`, la identidad de 4 filas, y un host EN LA CLASE con `Var/E² → ∞`

> **Qué es esto (02/09, noche).** Ataque a (COLA-e) (`lema_host_casi_regular` §9) por la vía
> más chica: el segundo momento de `e(S) = Σ_{J⊆S,|J|≥2} bias_J²` sobre `k`-conjuntos `S`
> uniformes. Resultado en una línea: **la varianza se escribe exacta, se acota por una
> desigualdad de Cauchy–Schwarz por orden, y TODO el contenido de orden 4 queda aislado en un
> único término (`D_j`, las 4-tuplas de filas DISTINTAS) — y ese término NO está controlado por
> (RB)/(H2)/casi-regularidad: hay un host que cumple (P1)–(P4), (H1), (H2) y el layer-cake, con
> `hom` y grados indistinguibles de gnp, para el que `Var/E² ≈ 2^{1−k} + (g/16)·m·(3/8)^k` —
> lineal en `m` a `k` fijo, `m^{0,26}` en el régimen `k = 0,52·log₂m`.** ⟹ «`Var_S(e) ≤ C·E[e]²`»
> es FALSO en la clase, y (COLA-e) también. Lo que sobrevive es la reducción exacta: el
> segundo momento cierra ⟺ `Σ_j C(k,j)√D_j ≲ E[e]`, con `D_j` nombrado.
>
> Etiquetas: §1 **Probado** · §2 **Probado + Cuenta** · §3 **Probado (±1) + Refutado (la ruta
> op/Frobenius)** · §4 **Construcción + Cuenta + Medido** · §5 **Medido** (criterios A1-0..4
> prefijados en el docstring) · §6 **Reducción / Abierto**. Código: `codigo/colae_a1.py`.

---

## 0. Setup y notación

Host `G` en `m` vértices, `X ∈ ℝ^{m×m}` la matriz de signos `σ = 1 − 2A` (±1) o la re-centrada
por pares `x̃` (entradas `O(1)`, `‖x̃‖²_op ≤ B·m`). Para `J ⊆ V`:

```
  bias_J := (1/m) Σ_u Π_{i∈J} X_ui ,     A_j := avg_{|J|=j} bias_J² ,   Q_j := avg_{|J|=j} bias_J⁴ ,
  V_j := Q_j − A_j² = Var_{|J|=j}(bias_J²) ,      δ_J := bias_J² − A_{|J|} ,
  e(S) := Σ_{J⊆S,|J|≥2} bias_J² ,   S uniforme entre los k-subconjuntos,   p_ℓ := P(L ⊆ S) = C(k,ℓ)/C(m,ℓ).
```

(RB) (`rareza_sesgos_H2` §1): `A_j ≤ 1/m + e√j·m^{−(1−b₀)}`. Objetivo mínimo del encargo:
`Var_S(e) ≤ C·E[e]²` desde (RB)/(H2)/casi-regularidad, o decir exactamente qué estadística de
orden 4 hace falta.

## 1. La varianza exacta y la cota de Cauchy–Schwarz por orden — **Probado**

**(T1) Forma cruda.** `Var(e) = Σ_{J,J'} bias_J² bias_{J'}² [p_{|J∪J'|} − p_{|J|}p_{|J'|}]`.
Para `J ∩ J' = ∅`: `p_{j+j'}/(p_j p_{j'}) = Π_{l<j'} (k−j−l)(m−l)/((m−j−l)(k−l)) < 1` (cada factor,
porque `a ↦ (a−j)/a` es creciente y `k < m`) ⟹ **la parte disjunta es ≤ 0** (asociación
negativa del muestreo sin reposición). Así `Var(e) ≤ Σ_{J∩J'≠∅} bias_J² bias_{J'}² p_{|J∪J'|}`.
⚠ Pero esa cota es `≈ E[e²]`, no `Var`: sin centrar no se gana nada (verificado: a `m=12, k=4`
la parte disjunta es `−0,531`, la intersectante `+0,669`, y la varianza `0,139`).

**(T1′) Forma centrada.** Como `Σ_{|J|=j} δ_J = 0` para cada `j`, `e(S) − E[e] = Σ_{J⊆S} δ_J`
exactamente y
```
        Var(e)  =  Σ_{J,J'} δ_J δ_{J'} · p_{|J∪J'|}          (la parte  p_j p_{j'}  se anula).
```
Verificada contra la varianza sobre TODOS los `S` (`m=12, k=4`): `|dif| = 2,5·10⁻¹⁴`.

**(T2) Cauchy–Schwarz por orden.** Con `X_j := Σ_{J⊆S,|J|=j} δ_J`, `‖X_j‖₂² ≤ C(k,j)·E[Σ_{J⊆S,|J|=j} δ_J²] = C(k,j)²·V_j`, y la desigualdad triangular en `L²`:
```
        √Var(e)  ≤  Σ_{j=2}^{k} C(k,j) · √V_j .                                              (T2)
```
Sin hipótesis. Su holgura es la de suponer los `δ_J` de un mismo `S` alineados: en gnp los
`δ_J` son casi independientes y `Var ≈ Σ_j C(k,j) V_j ≈ 2^k·2/m²`, mientras `E² ≈ 4^k/m²`, o sea
**`Var/E² ≈ 2^{1−k}` en gnp y la cota (T2) da `≈ 2`: holgura `2^k`** (medido: `50–60×` a `k=6`, §5).

## 2. Qué da cada hipótesis — **Probado + Cuenta**

**(RB) sola: nada.** (RB) es un segundo momento (`A_j`); `V_j` es un cuarto momento, y Markov
no lo controla: `Q_j ≤ M_j·A_j` con `M_j = max_{|J|=j} bias_J²`, sin nada mejor. Cuantitativo:
(RB) permite hasta `N_j ≈ e√j·m^{−0,8}·C(m,j)` conjuntos de sesgo constante por orden; para
romper `V_j ≲ A_j²` (con `A_j ≈ 1/m`) alcanzan `N_j ≈ m^{−2}·C(m,j)`. Hay `m^{1,2}` de
margen — y §4 lo ocupa con una construcción en la clase.

**(T4) Con `L∞`.** `V_j ≤ Q_j ≤ M_j A_j` ⟹ `Var ≤ Σ_{J∩J'≠∅}… ≤ 2^k·M_∞·E[e]` (por (T1) cruda,
AM–GM y el conteo exacto `Σ_{J'∩J≠∅} p_{|J∪J'|} = p_j(2^k − 2^{k−j})`), `M_∞ := max_J bias_J²`:
```
        Var/E²  ≤  2^k · M_∞ / E[e]  ≈  m·M_∞           (E[e] ≈ 2^k/m).                          (T4)
```
Cierra sólo si `max_J |bias_J| ≲ 1/√m` — la norma sup de TODOS los sesgos a escala RMS. Falso
incluso en gnp (`max` sobre `C(m,j)` gaussianas: `M_∞ ≈ 2j·ln m/m`) ⟹ la ruta `L∞` da a lo sumo
`Var/E² = O(k log m)`, nunca constante. Medido: (T4) = `26–43` en gnp/bloques, `2939` en el
perfil re-centrado (`x̃` tiene entradas hasta `2,3`, y `|bias_J|` supera 1).

**Con `Σ_J bias_J⁴` (o sea `V_j`): exactamente lo necesario y suficiente**, vía (T2). La
pregunta se reduce a acotar `V_j`. Eso es §3.

## 3. La identidad de 4 filas: todo el orden 4 en un término — **Probado (±1) + Refutado**

`m⁴ Σ_{|J|=j} bias_J⁴ = Σ_{u,v,w,z} e_j(σ_u⊙σ_v⊙σ_w⊙σ_z)` (`e_j` = polinomio simétrico
elemental). Clasificando las 4-tuplas por coincidencias (`σ² = 1`): todas iguales (`m`), tres
iguales (`4m(m−1)`, vector `σ_u⊙σ_z`), dos pares (`3m(m−1)`, vector `1`), un par + dos sueltos
(`6m(m−1)(m−2)`, vector `σ_w⊙σ_z`), y **todas distintas**. Con `O_j := A_j − 1/m` (la parte
fuera de la diagonal de `A_j`, `m²O_j C(m,j) = Σ_{u≠v} K_j(N_uv;m)`):
```
   Q_j  =  (3m²−2m)/m⁴  +  (6m−8)·O_j/m²  +  D_j ,        D_j := m⁻⁴ Σ_{u,v,w,z DISTINTOS} e_j(σ_u⊙σ_v⊙σ_w⊙σ_z) / C(m,j)
   V_j  =  2A_j²  +  D_j  −  3O_j²  −  2/m³  −  8O_j/m²   ≤   2A_j² + D_j + 6/m³ .                  (T3-id)
```
Verificada contra la suma directa sobre 4-tuplas distintas (`m=20`, `j=2..6`): `|dif| ≤ 1,6·10⁻¹⁸`.

> **Teorema A1 (Probado, `X = σ`).**
> ```
>        √Var_S(e)  ≤  √2 · E[e]  +  Σ_{j=2}^{k} C(k,j) · √( D_j⁺ + 6/m³ ) .                      (T3)
> ```
> *Prueba.* (T2) + (T3-id) + `√(a+b) ≤ √a + √b` + `Σ_j C(k,j)√2 A_j = √2 E[e]`. ∎

⟹ Los términos de coincidencia son exactamente el «cuarto momento gaussiano» `2A_j²` y dan la
constante `√2` sin ninguna hipótesis y sin importar cómo varíe `A_j` con `j`. **Toda la
estadística de orden 4 que hace falta es `D_j`, el término de 4 filas distintas**, y el
segundo momento cierra ⟺ `Σ_j C(k,j)√D_j⁺ ≲ E[e]` (por ejemplo `D_j ≤ C/m²` para todo `j ≤ k`,
que da `Var/E² ≤ (√2 + √C)²`).

### 3.1 El intento con `‖x̃‖_op` y Frobenius — **Refutado (dos veces)**

**(i) Término a término (W1 sobre 4-productos).** `|e_j(τ)|/C(m,j) ≤ e√j·e^{j²/(m−j)}·max(|β̄|,√(2j/m))^j`
con `β̄_uvwz = (1/m)Σ_i σ_ui σ_vi σ_wi σ_zi` (correlación de 4 filas). Poner valor absoluto
adentro destruye la cancelación de signos de la suma sobre tuplas, y el piso es explícito:
para `j = 2`, `avg_{u,v,w,z} β̄²_uvwz = m⁻² Σ_{i,i'} β_{ii'}⁴ ≥ 1/m` (la diagonal `i = i'`) ⟹ la
ruta da `|D_2| ≲ e√2/m ≫ 1/m²`, peor que el trivial `Q_2 ≤ A_2`. Para `j ≥ 4` la misma
identidad (`σ` simétrica ⟹ filas y columnas son lo mismo) da `avg_{uvwz} |β̄_uvwz|^j ≥ avg β̄⁴ = Q_4`:
**circular** — la cantidad que se quiere acotar. Productos de Schur y Hadamard (`‖Y‖²_op ≤ Bm²/2`
para `Y = x̃ ⊙ x̃` por pares de columnas) sólo reproducen `Q_j ≤ M_∞ A_j`, o sea (T4).

**(ii) Imposibilidad.** Cualquier cota `D_j ≤ Φ(‖X‖_op, ‖X‖_F, m)` que en gnp valga `≲ 1/m²`
falla en el host de §4: mismo `m`, misma Frobenius (todas las entradas ±1), `B_spec` dentro de
`1,3–1,7×` del gnp (y `O(1)` asintóticamente), y `D_4·m² = +15` contra `±0,03` en gnp (§5).
**No existe una cota espectral/Frobenius para `D_j`.** El cuarto momento de los sesgos es una
estadística genuinamente nueva respecto de (H2).

## 4. Un host EN LA CLASE con `Var/E² → ∞`: el código-ventana — **Construcción + Cuenta + Medido**

**Construcción** (`codigo_ventana(m, seed, g)`). `W ⊆ V`, `|W| = s = m/2`. Un código lineal
aleatorio `𝒞 ⊆ 𝔽₂^W` de dimensión `κ = log₂(s/g)`, un coset `v₀ + 𝒞`, y cada palabra asignada a
`g` filas de `V∖W`: para `u ∉ W`, `σ_{uw} = ε_u·(−1)^{c_u(w)+v₀(w)}` (`ε_u` signo aleatorio por
fila). `G[W]` y `G[V∖W]`: gnp(½). (El coset es para que TODAS las palabras usadas pesen `≈ s/2`;
sin él, la palabra 0 daba `g` filas de grado extremo.)

**Mecanismo (Cuenta).** Para `J ⊆ W` con `J ∈ 𝒞^⊥` y `|J|` par: `Π_{w∈J} σ_{uw} = (−1)^{⟨v₀,J⟩}`
para TODO `u ∉ W`, y aleatorio para `u ∈ W` ⟹ `|bias_J| = ½ + O(m^{−1/2})`. La densidad de
`𝒞^⊥` entre los subconjuntos de `W` es `2^{−κ} = g/s = 2g/m` ⟹ `frac{|J|=j : |bias_J| ≈ ½} ≈ 2^{−j}·g/m`
(la mitad de eso si se cuenta sólo peso par). Verificado exacto sobre los `10,7·10⁶` 4-subconjuntos
de `W` a `m = 256`: fracción `0,01543` (`g=2`) / `0,03079` (`g=4`) contra `g/s = 0,01562/0,03125`,
`|bias|` medio `0,502`, y ningún otro 4-set por encima de `0,398`.

**Está en la clase.** (P1) densidad ½ · (P2) grados `min/max = 102/149` contra `101/149` del gnp
al mismo `m` (`ε = 0,2`, igual que gnp) · (P3) ✓ · (P4) `x̃ ≈ σ` · **(H1)** las `g` filas de una
misma palabra correlacionan `β = s/m = ½ ≤ 1 − 2ε₀ = 0,86–0,91` ✓ · **(H2)** `B_spec` = `O(1)`
(bloques de clase de autovalor `≤ gs/m·m`; medido `5,6/7,3` contra `4,3` del gnp a `m = 256`;
a `m ≥ 512` ver §5; `m^{0,2}` es asintótico y ya gnp lo excede a estos `m`) · **layer-cake y
(RB)** con margen: `frac ≈ 2^{−j}g/m ≪ m^{−C_cake}` y `A_j ≤ 1,84/m` · `hom` greedy
(clique, indep) `10–12` contra `10, 10` de gnp (`2log₂m = 16`): no hay estructura homogénea que
lo saque por Ramsey. ⚠ `hom` es greedy (cota inferior, no certificado); no es hipótesis de la
clase (`DEF_host_preprocesado`: C-Ramsey es consecuencia, no parte de la definición).

**La varianza (Cuenta).** `P(S∩W contiene una palabra dual no nula de peso par) ≈ (g/m)·E[2^{|S∩W|}] = (g/m)(3/2)^k`
(primer momento, válido mientras sea `≪ 1`); en ese evento `e(S)` salta `≈ bias² = ¼`.
`E[e] ≈ 2^k/m` (los `A_j` suben `≤ 1,84×` sólo en `j = 2`). Luego
```
        Var/E²  ≈  2^{1−k}  +  (g/16)·m·(3/8)^k .                                                (pred)
```
A `k` fijo: **lineal en `m`**. En el régimen del teorema, `k = c·log₂m`: `(3/8)^k = m^{−1,415c}` ⟹
excedente `(g/16)·m^{1−1,415c}`, que **diverge como potencia para todo `c < 0,707`** — `c = 0,52`
da `m^{0,264}`. (Con `|W| = θm` el exponente es `1 + c·log₂((1+θ)/4)`; `θ → 1` lo lleva a `1 − c`,
o sea cubre todo `c < 1 − b₀`, a costa de la constante `(1−θ)⁴` y de `β = θ ≤ 0,86` en (H1).)

⟹ **«`Var_S(e) ≤ C·E[e]²` en la clase» es FALSO.** Y **(COLA-e) es FALSO** en la clase tal como
está enunciado: `P(e ≥ t·E)` para cualquier `t ≤ m^{1−c}/4` vale `≈ g·m^{0,585c−1} = g·m^{−0,70}`
(`c = 0,52`), que no bate `P(W)^{−1} = e^{Θ(k log k)} = m^{Θ(log log m)}`.

## 5. Tabla numérica — **Medido** (`colae_a1.py --n 2000`; criterios A1-0..4 prefijados)

*(Tabla completada el 03/09 por el coordinador desde `codigo/resultados_funsearch/colae_a1.log`
— la corrida original del agente murió por límite de sesión; relanzada con `--n 2000 --rapido`.)*

```
 host           m    k  matriz   B_spec  max|bias|  E[e] (med/exacto)  cv     Var/E²   2^{1−k}  medido/pred(A1-3)
 gnp            48   6  σ / x̃    4,1/3,7  0,50       1,22 / 1,13         0,19   0,038/0,035  0,031   —
 perfil η=0,15  48   6  σ / x̃    4,5/3,9  0,54/0,49  1,22 / 1,19         0,20/0,63  0,039/0,39   0,031   — (x̃: cola por entradas hasta 2,3)
 bloques        48   6  σ / x̃    3,9/3,4  0,54       1,20 / 1,08         0,19   0,036/0,036  0,031   —
 gnp           256   6  σ / x̃    4,3/4,1  0,26       0,225 / 0,223       0,18   0,034/0,033  0,031   —
 código g=2    256   6  σ / x̃    5,5/5,3  0,63       0,252 / 0,248       0,39   0,151/0,149  0,031   1,26 / 1,24
 código g=4    256   6  σ / x̃    7,2/6,9  0,65       0,285 / 0,280       0,46   0,216/0,213  0,031   1,03 / 1,02
```

- **(A1-1)** cotas T2 (Cauchy–Schwarz) y T3 (4 filas) ≥ medido en TODAS las celdas (holgura 42–60×;
  11× en perfil/x̃). **(A1-3)** la predicción `Var/E² ≈ 2^{1−k} + (g/16)·m·(3/8)^k` da
  `medido/pred = 1,02–1,26` en el código-ventana. En gnp y bloques `Var/E² ≈ 2^{1−k}` (gaussiano).
- Descomposición del código g=4 a `m=256` (σ): `D_j·m² = +56,8 / −0,02 / +14,4 / −0,01 / +3,9`
  para `j = 2..6` — **todo el exceso está en los `j` PARES** (los duales tienen peso par), en el
  término de 4 filas distintas; `A_j·m = 1,85 / 0,98 / 1,23 / 1,00 / 1,06` (RB apenas se mueve).
- ⚠ A `k = 6` fijo el exceso `(g/16)·m·(3/8)^6 ≈ 0,0035·g·m/16`… crece linealmente en `m`:
  a `m = 256` ya es 5–7× el gaussiano; en el régimen `k = 0,52 log₂m` es `m^{0,26}`.

## 6. Qué significa para (CONTEO-PRECISO) y la Ruta B — **Reducción / Abierto**

- El segundo momento **no es una ruta** a (COLA-e), ni con hipótesis extra: Chebyshev da
  `P(e ≥ tE) ≤ Var/((t−1)²E²)`, polinomial en `t`; batir `e^{Θ(k log k)}` pide momentos de orden
  `p ≈ k log k/log t`, o sea estadísticas de `2p` filas. Y el momento 2 ya falla en la clase.
- (COLA-e) era un intermedio DEMASIADO FUERTE. En el host de §4, los `F` atípicos (`F∩W ⊇ J ∈ 𝒞^⊥`)
  no son «energía grande y nada más»: tienen una restricción de PARIDAD (`|N(u)∩J|` par para todo
  `u ∉ W`), que mueve la probabilidad de ventana-regularidad de `G[F]` por un factor `e^{O(j)}`
  plausible, no `e^{Θ(k log k)}` — pero eso es Cuenta, no está probado. Lo que la Ruta B necesita
  de verdad es una cota de **RAZÓN**: `P(W(F) | F ∈ 𝒜) ≤ e^{O(1)}·P(W(F))` para las clases atípicas
  `𝒜` de masa `≥ P(W)`, no una cola de `e(S)`. Enunciado nuevo, con el host de §4 como primer test.
- Alternativa: agregar a la clase la hipótesis **(H4)** `Σ_{|J|=j} bias_J⁴ ≤ C·C(m,j)/m²` para
  `2 ≤ j ≤ k` (= layer-cake con exponente `2` en vez de `0,8` para sesgos constantes). Da
  `Var ≤ (√2+√C)²E²` por el Teorema A1 — pero (a) no da (COLA-e), y (b) **su negación no es
  homogénea** (el host de §4 tiene `hom` de gnp): no la entrega ninguna dicotomía Ramsey. Sería
  hipótesis, no lema.

## 7. Qué falta exactamente (≤ 10 líneas)

1. **Nada del segundo momento cierra (COLA-e)**: la reducción exacta es `√Var ≤ √2E + Σ_j C(k,j)√D_j⁺`
   (Teorema A1) y `D_j` (4 filas distintas) no lo controlan (RB), (H2), `L∞` ni casi-regularidad.
2. **(COLA-e) es falso en la clase** (host código-ventana, §4–§5): hay que RETIRARLO de
   `lema_host_casi_regular` §9 como hipótesis intermedia y reemplazarlo por la cota de RAZÓN
   `P(W | F atípico)/P(W) ≤ e^{O(1)}` — que es lo único que la Ruta B usa.
3. Para probar esa razón, el primer paso es calcular `P(W(F))` condicionado a `F ⊇ J` con `J`
   de sesgo `½` (paridad de `|N(u)∩J|` sobre media población) y ver si es `e^{O(j)}` — test
   concreto en el host de §4, con CP-SAT a `m = 256`.
4. Si se prefiere la hipótesis, la que hace falta es (H4) (cuarto momento de sesgos a nivel
   gaussiano), y hay que declararla como hipótesis nueva de la clase, no como consecuencia.
