# H-cola: la inducción ESCRITA — una ronda con constantes explícitas, y el pase media → instancia con el cuantificador de (E2)

**2026-08-14 (noche, cierre).** El bookkeeping que `Hcola_bootstrap_2026-08-09.md` §4
dejó en Esquema ("capa por niveles con constantes") y que era el único eslabón del stack
sin escribir. Resultado: la pieza cuantitativa que faltaba es un **lema de Krawtchouk
central que se prueba con la MISMA recurrencia de BK-K.1** (tres líneas), y con él la
ronda única cierra con constantes explícitas. La cola queda **Probada condicional a
(H̄-final)** — la hipótesis única del programa, sin cambios — y el pase a instancia
entrega el cuantificador `todos salvo m^{−δ}` que (E2)/(EB-cond)/rebanado consumen.
Etiquetas: **Probado (W1-central, exacto incondicional) / Probado condicional a
(H̄-final) (Teorema H-cola) / Probado dado lo anterior (media → instancia) / Hipótesis
((H̄-final), la de siempre)**. Verificación: `hcola_induccion_test.jl` (HB0/HB1/HB2).
Estado global: `estado_2026-08-09.md`.

Notación: `X_ℓ := |Σ_{v∉R}(−1)^{deg(v,R)}|/(m−ℓ)` con `R` uniforme de tamaño `ℓ` (el
desbalance del conjunto impar del nivel `ℓ`); `β̃_J = |1 − 2·wt(A·1_J)/m|` (balance
estático); `y = c·log₂m`; `D_J` = soporte impar de la tupla.

## 1. Lema W1-central — **Probado, exacto, incondicional**

> **Lema W1-central.** `r_ℓ(Δ; m) := K_ℓ^{Kraw}(Δ; m)/C(m,ℓ)`, `μ = 1 − 2Δ/m`,
> `M := max(|μ|, √(ℓ/m))`. Para todo `ℓ ≤ m/2` y todo `Δ`:
> ```
> | r_ℓ(Δ; m) |  ≤  (3M)^ℓ .
> ```

**Prueba.** La recurrencia de BK-K.1: `r_{w+1} = [mμ·r_w − w·r_{w−1}]/(m−w)`. Inducción
`|r_w| ≤ (3M)^w` (con el `M` del nivel final, monótono): base `r_0 = 1`, `r_1 = μ`, y

```
|r_{w+1}| ≤ (3M)^{w−1}·[3m|μ|M + w]/(m−w) ≤ (3M)^{w−1}·4mM²/(m−w) ≤ (3M)^{w+1}
```

usando `|μ| ≤ M`, `w ≤ mM²` (def. de `M`) y `4m/(m−w) ≤ 9` para `w ≤ m/2`. ∎

Es la forma **uniforme** de W1: cubre la banda de gemelos (`M = max(β̃, √(ℓ/m))`) y el
centro (el piso `(ℓ/m)^{ℓ/2}` por orden) con una sola desigualdad. **Verificado exacto**
(HB0, racionales): `m ∈ {60, 200}`, `ℓ ≤ 12`, todo `Δ` — 0 fallas, peor cociente 0,33.

## 2. Teorema H-cola (la ronda única, con constantes) — **Probado condicional a (H̄-final)**

> **(H̄-final)(j₀, γ′, C)**: para todo `j ≤ j₀` par: `P_{|J|=j}(β̃_J > m^{−γ′}) ≤ m^{−C}`.

> **Teorema H-cola.** Sea `γ″ := min(γ′, ½ − o(1))`, `r := ⌈(C_out+1)/(1−2γ′)⌉` y
> `j₀ := max(2r, ⌈(r+1)/γ″⌉)` (todos constantes en `m`). Si el host cumple (H̄-final) con
> `C ≥ C_out + 2rγ′`, entonces para **todo** nivel `ℓ ∈ [j₀, y]`:
> ```
> P( X_ℓ > m^{−γ′} )  ≤  C_r·m^{−C_out} ,
> ```
> y la cola del Teorema Ψ sale con margen: `δ_w ≤ m^{−(C_out − γ′)}` para todo
> `w ≤ y−1`, que vence a la unión `C(y,w) ≤ m^c` en cuanto `C_out > c + γ′`.

**Prueba.**

*Paso 1 (momentos al nivel `ℓ`).* `E[X_ℓ^{2r}] = (m−ℓ)^{−2r}·Σ_{tuplas} E_R[(−1)^{|R∩D_J|}]`.
Las tuplas apareadas (`D_J = ∅`) aportan `≤ (2r−1)!!·m^r·(1+O(r²/m))` ⟹ `≤ 2(2r−1)!!·m^{−r}`.
Las de conjunto impar `J` (`|J| = j ≤ 2r`, par) cuentan `≤ K_r·m^{r+j/2}`, y cada una
vale `|E_R[(−1)^{|R∩D_J|}]| = |r_ℓ(|D_J|; m)| ≤ (3·max(β̃_J, √(ℓ/m)))^ℓ` (Lema
W1-central, con `|D_J| = wt(A·1_J)`). **Capa por niveles** sobre `β̃_J`, con (H̄-final)
en el orden constante `j`:

```
E_{|J|=j}[|r_ℓ|] ≤ (3·max(m^{−γ′}, √(ℓ/m)))^ℓ + 1·m^{−C}  =: τ_ℓ + m^{−C} ,
```

> ⚠ **Corregido (2026-08-15, Rama C de `ramas_Hfinal_2026-08-15.md`)**: en las capas de
> sesgo `t ≫ √(ℓ/m)` corresponde **BK-K.1** (`|r_ℓ| ≤ t^ℓ + ℓ²/(m−ℓ)`, el término
> `ℓ²/m` gratis contra colas polinomiales), NO W1-central: el factor `3^ℓ = m^{0,41}`
> era un sobrecargo puro sobre esas capas. W1-central queda para las capas típicas
> (`β̃ ≲ √(ℓ/m)`), donde el 3 es inocuo. Consecuencia aguas abajo: la zona gratis de
> sesgos sube de `t* ≈ 0,08` a `t* = 2^{−2C_q/c} ≈ 0,22` y `C_need(t)` es pendiente,
> no plateau — con lo que la dicotomía de `DIC_techo` cierra sola en el régimen de la
> vara (ver la síntesis).

y `τ_ℓ ≤ (3m^{−γ″})^ℓ ≤ m^{−(r+1)}` para `ℓ ≥ ⌈(r+1)/γ″⌉` (la potencia `r`-ésima se
recupera **por tipicidad**, exactamente como `Hcola_bootstrap` §2 preveía — el peor caso
`(1−2ε₀)^ℓ` no se usa nunca). Sumando (`m^{j/2−r} ≤ 1`):

```
E[X_ℓ^{2r}]  ≤  C_r·( m^{−r} + m^{−C} )         para todo ℓ ∈ [j₀, y].
```

*Paso 2 (Markov).* `P(X_ℓ > m^{−γ′}) ≤ m^{2rγ′}·E[X_ℓ^{2r}] ≤ C_r(m^{2rγ′−r} + m^{2rγ′−C})`,
y las elecciones de `r` y `C` dan los dos exponentes `≤ −C_out`. **Una sola ronda**: la
hipótesis vive en órdenes `≤ j₀` constantes y la conclusión cubre todos los niveles hasta
`y` de un golpe — no hay recursión (la "corrección" de `Hcola_momentos` §3 temía rondas;
`Hcola_bootstrap` §1 ya lo había simplificado y esta redacción lo confirma con constantes).

*Paso 3 (side-swap → `δ_w`).* Para `J` de nivel `w`, `|β_J| ≤ E_R[min(1, |r_{w°}(β_{O_R})|)]`
con `R` el lado grande (`w* ≥ y/2`) y `w°` el chico. Partiendo por el evento del Paso 2:
`E_J[β_J] ≤ (3·max(m^{−γ′}, √(w°/m)))^{w°} + C_r·m^{−C_out}`, y Markov en `J` da
`δ_w(m^{−γ‴}) ≤ m^{γ‴}·(…) ≤ m^{−(C_out−γ′)}` — polinomial, que es lo que el Teorema Ψ
necesita (`2^y = m^c`, `Hcola_momentos` §1). ∎

## 3. Media → instancia: los `L` limpios — **Probado dado §2**

Lo que `TRANS_rebanado`/(EB-cond) consumen es **por instancia**: cotas `β` sobre los
conjuntos que la recursión visita. El pase:

> **Corolario (instancia típica).** Llamá **limpio** a un `L` (`|L| ≤ y`) tal que todo
> subconjunto relevante `J` (de `L` y sus anclas, órdenes `≤ j₀` y niveles `≤ y`)
> cumple las cotas del §2. Entonces la fracción de `L` no-limpios es
> `≤ Σ_j C(y,j)·m^{−C_out} ≤ m^{c−C_out} = m^{−δ₀}`, y sobre los limpios el rebanado
> corre con sus desigualdades deterministas (que es como está escrito: §2(iv) del
> rebanado, sin unión sobre poblaciones). ⟹ **el cuantificador que sale es "todos salvo
> `m^{−δ₀}`" — exactamente el de (E2)/(EB-Ψ)**, con `δ₀ = C_out − c − o(1) > 0`. ∎

⚠ **Compatibilidad de formas, para el pase en limpio**: el rebanado enuncia
`β_c ≤ β₂^{|c|/2}` (decaimiento por orden); el §2 entrega umbral plano `m^{−γ′}` por
conjunto. En órdenes constantes son intercambiables eligiendo `γ′` por orden (el mismo
Markov del Paso 2 con umbral `m^{−jγ*}`), pero la elección de parámetros
(`γ* = ¼ ⟺ β₂ = m^{−1/2}`) debe fijarse UNA vez en la integración enunciado-por-enunciado
— queda señalizado como ítem del pase en limpio, no como hueco: los instrumentos de ambas
formas están en este documento.

## 4. Verificación (HB0/HB1/HB2, criterios prefijados)

```
HB0  W1-central exacto (m=60,200; ℓ≤12; todo Δ)      0 fallas (peor 0,33 — margen 3×)
HB1  E[X_ℓ^{2r}] ≤ 3(2r−1)!!·m^{−r},  m=1024, ℓ∈{4,8,16}, r∈{2,3}, MC 20k:
       gnp ½          E[X⁴] = 2,86e−6 ≈ 3/m² EXACTO (gaussiano)   12/12 OK
       dos bloques    ídem (2,8–3,0e−6)                            OK
HB2  twin t=4 (informativo): E[X⁴] 16×, E[X⁶] 21–23× LA COTA — viola en TODOS los
     niveles: el estadístico detecta los XOR-módulos, que es lo que (H̄-final) excluye
```

## 5. Estado propio

```
Lema W1-central                          PROBADO exacto, incondicional (recurrencia BK-K.1)
Teorema H-cola (cola en todo nivel)      PROBADO condicional a (H̄-final)(j₀,γ′,C) — la
                                         inducción YA NO es Esquema; constantes explícitas
Media → instancia (L limpios)            PROBADO dado lo anterior; cuantificador de (E2) ✓
                                         (queda: fijar γ* por orden en la integración)
(H̄-final)                               HIPÓTESIS — la única del programa; C > c + 2rγ′
                                         explícito; medida a favor (j ≤ 6, C ≈ 1);
                                         dueño estructural: no-step (P27b)
```

⟹ **La cadena de condicionalidad de (RAM) colapsa a UNA hipótesis nombrada**: todo lo
que ayer decía "condicional al stack" (colapso-instancia, rebanado, E.2, (S2b-cond),
(S3), (EB-cond)) ahora dice "condicional a (H̄-final)" — un enunciado medible, de orden
constante, con dueño estructural y primera medición a favor. Más (S3b) y el pase en
limpio de integración. El estado global vive en `estado_2026-08-09.md`.
