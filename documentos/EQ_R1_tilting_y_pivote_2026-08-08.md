# (R1) inclinación: la identidad exacta, dos negativos probados, y el pivote de escala

**2026-08-08.** Continúa `EQ_regimen_covering_2026-08-08.md`. Resultado: **(R1) no escapa
al problema de dimensión** (probado), **el endgame greedy muere por conteo** (probado), y
de ahí sale un **pivote de escala** que pone la maquinaria de hoy sobre un objetivo
distinto — mover la constante de Ramsey — con un negativo previo que ahorra el intento
ingenuo. Etiquetas: **Probado / Abierto / Pivote**.

## 1. La identidad de inclinación, exacta (Probado)

Sea `P_λ` la medida de Gibbs sobre `t`-subconjuntos de `W`,
`P_λ(R) ∝ ∏_{u∈R} e^{⟨λ,χ_u⟩}`, y `Z_λ = Σ_R e^{⟨λ, Σ_{u∈R}χ_u⟩}`. Entonces

```
N(def) := #{R : Σ_{u∈R}χ_u = def}  =  Z_λ · e^{−⟨λ, def⟩} · P_λ(Σχ = def)      (†)
```

*Prueba.* Insertar `e^{⟨λ,Σχ⟩}e^{−⟨λ,def⟩} = 1` sobre el evento y normalizar. ∎

Eligiendo `λ` por dualidad convexa (`∇ log Z_λ = def`, resoluble porque `def` está en el
interior del politopo de perfiles — no-degeneración, medida en I3), el primer factor de
(†) es exactamente el costo de gran desviación `e^{−Θ(y²/t)}·C(M,t)` de §4 de la nota
anterior, **pagado una sola vez y sin pérdida**.

> **Negativo 1 (Probado).** El factor que queda, `P_λ(Σχ = def)`, es una probabilidad
> **puntual en el centro de la medida inclinada**, o sea exactamente un CLT local en
> dimensión `k` con `t` sumandos. Como `t ≪ k`, (R1) **no elimina** la dificultad de §2 de
> la nota anterior: la traslada del borde al centro. La inclinación es la herramienta
> correcta para el **costo**, y no dice nada sobre la **positividad**.

El segundo momento tampoco salva: `Var_λ` controla desvíos de `Σχ` respecto de `def`, no
la masa en el punto (el objeto es determinista; no hay aleatoriedad externa que promediar).

## 2. Negativo 2: el endgame greedy muere por conteo (Probado)

Construir `R` eligiendo `u_1,…,u_t` con demanda residual
`ρ_i = def − Σ_{j≤i} χ_{u_j}`: para no pasarse, `u_{i+1}` debe cumplir
`χ_{u_{i+1}} ≤ ρ_i` puntualmente, o sea **evitar todas las coordenadas ya saturadas**.

> Si en el paso `i` hay `z_i` coordenadas saturadas, la fracción de columnas admisibles es
> `≈ (1−q)^{z_i}`, luego hacen falta `M ≳ (1−q)^{−z}` columnas. Como
> `M = m^{1−o(1)} = e^{(1−o(1))\log m}` y `z → k = log^{1+ε} m ≫ log m`, en los últimos
> pasos **no queda ninguna columna admisible**. ∎

Corolario: greedy, absorción y correcciones locales (swaps unitarios) están **todos**
muertos en este régimen, por la misma razón — y es la misma que ya se había medido en
`anatomia_testigos.py` ("los testigos son genéricos, no hay estructura que seguir"). El
régimen `t ≪ k` es intrínsecamente no constructivo.

**Balance del nodo (EQ)**: los tres accesos (Fourier/arcos menores, inclinación, greedy)
fallan por la **misma** causa estructural — `t ≪ k`, forzado por el techo de Ramsey sobre
la familia estructurada. No es falta de técnica: es el régimen.

## 3. ★ El pivote: la escala natural de esta arquitectura es `y = Θ(log m)`

`t ≪ k` viene de `y = log^{1+ε} m` con `t = O(log m)`. Si en cambio se toma
**`y = Θ(log m)`**, entonces `t` y `k` son **comparables**, y todo lo que se probó hoy
—Teorema 4 (dicotomía de energía), Lemas A/B/C, arcos mayores— **sí aplica**: el CLT local
en dimensión `k` con `t ≍ k` sumandos es el régimen clásico de McKay–Wormald.

Qué se gana a esa escala: no es #82 (hace falta `ω(log)`), es

> **P21 del plan — mover la constante trivial de Ramsey, `f(n) ≥ (½+δ)·log₂ n`**, que
> sería la **primera mejora en 70 años** de la única cota inferior conocida de `f`.

La maquinaria de hoy (dos rondas, familia tripartita, supersaturación, defectos) queda
apuntada ahí, y con la ventaja de que la entropía sobra: para `T` dentro de una clase de
defecto de tamaño `m^{1−o(1)}` y `k = γ log₂ m`, la supersaturación da
`e^{Θ(log² m)}` elecciones contra un costo de `(c/2)·log k = Θ(log m·log log m)`.

## 4. Negativo 3 (ahorra el intento obvio): no se puede atornillar un conjunto genérico a una clique máxima (Probado)

La versión ingenua de P21 sería: tomar `C` clique de tamaño `c ≥ ½log₂ m` (Ramsey) y
agregarle un independiente `T` de tamaño `k` para llegar a `c + k > ½log₂ m`.

> **Imposible.** Si `S = C ⊔ T` es `r`-regular con `T` independiente: para `u ∈ C`,
> `r = (c−1) + |N(u)∩T|`, luego `r ≥ c−1`; para `v ∈ T`, `r = |N(v)∩C| ≤ c`. Entonces
> `r ∈ {c−1, c}`.
> - `r = c−1` ⟹ `|N(u)∩T| = 0` ∀`u ∈ C` ⟹ no hay aristas `C`–`T` ⟹ `|N(v)∩C| = 0 = c−1`,
>   o sea `c = 1`.
> - `r = c` ⟹ `|N(u)∩T| = 1` ∀`u`, y `|N(v)∩C| = c` ∀`v ∈ T` ⟹ `Σ` doble cuenta da
>   `c·1 = k·c` ⟹ `k = 1`: es la clique de tamaño `c+1`, trivial. ∎

**La razón conceptual**: una clique está **saturada en grado**; todo lo que se le agregue
debe tener grado interno comparable a `c`. Por eso la familia tripartita con clases de
defecto emparejadas (Lema E1) no era un adorno técnico: es la **única** forma de mezclar
piezas de grados distintos. El conjunto que bata a Ramsey tiene que ser `r`-regular "de
una pieza" con `r ≍ y/2`, no un pegado clique+ralo.

## 5. El enunciado balanceado a atacar (Abierto, y es el nuevo blanco concreto)

> **(RAM)** Existe `δ > 0` tal que todo grafo `G` de orden `m` con
> `ω(G), α(G) ≤ C log₂ m` contiene un inducido regular de orden `≥ (½+δ)·log₂ m`.

Arquitectura propuesta, con los parámetros en el régimen bueno (`t ≍ k`):
`y = (½+δ)log₂ m`, `t = y/2`, `k = y/2`; `T` en una clase de defecto (pigeonhole: alguna
clase tiene `≥ (m−c)/(c+1) = m^{1−o(1)}` vértices); `R` de la familia tripartita con
`c, ν, |I| = Θ(log m)` — todos dentro del techo de Ramsey y de la supersaturación
(`c ≤ ½log₂ M`). El conteo de condiciones (`k ≍ t`) es el de McKay–Wormald, y el costo de
gran desviación de la ronda 1 cae a `e^{−Θ(k·y/t)} = e^{−Θ(y)} = m^{−Θ(1)}`: **afordable
con la entropía `e^{Θ(log² m)}`**, sin el cuello del régimen anterior.

Lo que hay que probar es el CLT local de la ronda 2 a escala `t ≍ k` — donde el Teorema 4
sí muerde, y donde la energía `Q_s` hay que medirla **en el régimen correcto** (el control
`energia_vs_k.py` mostró que `k ≈ 8` es la zona de cruce; para `t ≍ k ≍ log m` con
`m` grande hay que medir con `k` creciendo *junto con* `M`, no a `M` fijo).

## 6. Estado

```
(EQ) a escala log^{1+ε}      ABIERTO y con los tres accesos cerrados por t ≪ k.
                             No es falta de técnica: es el régimen (Ramsey lo fuerza).
(RAM), escala Θ(log m)       NUEVO BLANCO. Régimen t ≍ k: la maquinaria de hoy aplica.
                             Premio: primera mejora de la cota de Ramsey para #82 en 70 años.
Negativos probados hoy       tilting no da positividad · greedy/absorción muertos por
                             conteo · clique + genérico imposible (saturación de grado).
```

⚠ La cadena `(EQ) ⟹ T1-débil ⟹ #82` **sigue válida como reducción** (todo lo demás está
probado); lo que se cerró hoy son las tres rutas conocidas hacia (EQ), y lo que se abrió
es un blanco alcanzable con la misma maquinaria. Para #82 por esta vía haría falta una
idea nueva **en el régimen `t ≪ k`**, o bien romper el techo de Ramsey sobre la familia
estructurada (o sea: familias `R` con grados internos controlados y tamaño `≫ log m` —
que es pedir regulares grandes, circular).
