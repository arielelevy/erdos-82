# (H_w) cuantificada: la jerarquía en media colapsa a niveles 1–2, y la cola sale por momentos

**2026-08-09 (madrugada).** El casillero "(H_w) cuantificada — la hipótesis del programa"
(`M2min_ensamblaje` S4, `RAM_Hw_jerarquia`). Dos resultados: la jerarquía **en media** no
es una hipótesis — se prueba desde normalización + gap de gemelos (colapso); y la forma
**en cola** que el Teorema Ψ necesita (`δ_w ≪ 2^{−y}`) se reduce por el método de
momentos a UNA hipótesis limpia de fracción polinomial, (H̄), cuyas fallas son
XOR-módulos. `B_spec` aparece por tercera vez como la constante.
Etiquetas: **Probado / Esquema / Hipótesis / Medido**.

Notación: `c` uniforme de tamaño `w ≤ y−1`; `σ_v(c) = (−1)^{deg(v,c)}`;
`T(c) = Σ_{v∉c} σ_v(c)`; `β_{O_c} = |T|/(m−w)`. Host normalizado
(grados en `[ηm,(1−η)m]`) con gap de gemelos (`|D_uv| ∈ [ε₀m,(1−ε₀)m]` ∀ pares).

## 1. El colapso de la media — **Probado** (dos líneas, el movimiento de G1)

```
E[T²] = Σ_{v,v'} E[(−1)^{|c ∩ (N(v)ΔN(v'))|}]
      ≤ m  +  Σ_{v≠v'} W1(|D'_vv'|; m−2, w)      (Lema W1, verbatim)
      ≤ m  +  m²·poly(w)·(1−2ε₀+o(1))^{w} .
```

Luego `E[β_w] ≤ √(E T²)/(m−w) ≤ (1+o(1))·[m^{−1/2} + poly·(1−2ε₀)^{w/2}]`.

**La jerarquía en media NO es una hipótesis nueva en ningún nivel**: sólo usa grados
(nivel 1) y pares (nivel 2) — las dos hipótesis que (RAM) ya carga. El piso `m^{−1/2}`
es exactamente el medido (`√(2/πm)`, perfiles de `medir_psi_capa2` y `medir_psi_q`, que
clavan `√(λ^{2w}+piso²)`).

## 2. La cola por momentos de orden 2k — **Esquema** (plantilla estándar, constantes pendientes)

El Teorema Ψ pide `δ_w = P(β_w > y^{−2}) ≪ 2^{−y}`. Chebyshev con §1 da sólo polinomial;
el instrumento correcto es `E[(T−ET)^{2k}]` con `k = y`:

```
E[(T−ET)^{2k}] = Σ_{(v_1..v_{2k})} E[Π_j (σ_{v_j} − Eσ_{v_j})] ,
```

y para una tupla, `Π_j σ_{v_j} = (−1)^{|c ∩ D_J|}` con `D_J` = diferencia simétrica de
las vecindades con multiplicidad (los repetidos pares se cancelan). Tres clases:

- **Apareadas** (cada vértice 2 veces): `D_J = ∅`, contribución positiva; su conteo es
  el término gaussiano `≤ (C·k·V)^k` con `V` = varianza efectiva por par. La forma
  cuadrática de covarianzas es `σᵀKσ` con `K = (4/m)·C_codeg + rango 2`, así que
  `V ≤ λ_max(K)·m = O(B_spec)·m` — **la constante es B_spec** (tercera aparición: T2,
  S1, y acá).
- **Distintas con `D_J` balanceado**: `|E[Πσ]| ≤ W1(|D_J|) ≤ (2w/m)^{w/2}·poly` — se
  aplastan contra el conteo de tuplas.
- **Distintas con `D_J` desbalanceado**: contribuyen `≤ 1` cada una; su número es
  `θ_j·m^j` — acá entra la única hipótesis (§3).

Con `k = y`, Markov:

> **Teorema H-cola (esquema).** Normalización + gap de gemelos + (H̄) ⟹
> ```
> δ_w(y^{−2}) ≤ (C·B_spec·y⁵/m)^y + Σ_{j≤2y} θ_j·y^{8y}·m^{j−2y}  ≪  2^{−y}
> ```
> para `m ≥ C'·B_spec·y⁵` y `θ_j ≤ m^{−j/4}` — o sea, **la forma-cola de (H_w) que Ψ
> necesita se deduce; ya no es hipótesis**. La redacción con constantes (multiplicidades
> del emparejamiento, productos centrados) es plantilla estándar de momentos.
>
> ⚠ **Corregido en la redacción (2026-08-09, `Hcola_momentos_2026-08-09.md`)**: (i) las
> colas necesarias son **polinomiales** (`2^y = m^c`), no exponenciales — Chebyshev con
> el colapso §1 alcanza en los extremos; (ii) `B_spec` **se retira** del enunciado (el
> bound crudo basta); (iii) (H̄) **se debilita a orden constante** `j ≤ O(1/cκ̃)` — el
> rango `j ≤ 6` ya medido cubre lo necesario; (iv) el régimen medio NO es plantilla:
> es un **bootstrap convergente en O(1) rondas**, inducción por escribir.

## 3. (H̄) — la hipótesis única que queda — **Hipótesis, medida en j ≤ 6**

> **(H̄)**: para `j ≤ 2y`, la fracción de `j`-subconjuntos `J` con
> `wt(A·1_J) ∉ [ε₀m, (1−ε₀)m]` es `θ_j ≤ m^{−j/4}`.

- Sus fallas son **XOR-módulos de orden `j`** (`RAM_Hw_jerarquia` §1): filas que son
  XOR-combinación aproximada de otras — estructura, con rama (A1/N5/no-step).
- **Medida** (`medir_hw_colas.py`, `j ≤ 6`): hosts reales `P(β > 3·piso) = 0.01–0.04`
  (colas gaussianas); contraejemplo `0.43–0.48` exactamente en sus XOR-módulos. La
  fracción *desbalanceada al nivel ε₀* en hosts reales es indistinguible de 0 a `j ≤ 6`.
- Su prueba estructural es el puente **(H ⟸ no-step)** (P27b): distancia de corte a
  step-graphons ⟹ sin XOR-módulos de orden bajo. Un lema tipo Frieze–Kannan.

## 4. Qué cambia en el programa

```
ANTES:  Teorema Ψ condicional a una jerarquía de hipótesis-cola (H_w), una por nivel.
AHORA:  media  ⟸ niveles 1–2 (PROBADO, §1)
        cola   ⟸ momentos + B_spec + (H̄)  (ESQUEMA con plantilla, §2)
        (H̄)    = UNA hipótesis, fracción polinomial, fallas = XOR-módulos (§3)
```

El casillero "(H_w) cuantificada" queda reducido a: **redactar los momentos (plantilla)
y probar o asumir (H̄)**. Y la constante de todo — cola, S1, T2-contar — es el mismo
`B_spec`, medido `≤ 1.0` en todos los hosts duros: el proyecto tiene ahora **un solo
parámetro de host** del que cuelga la parte probabilística entera de (RAM).

## 5. Estado

```
Colapso de la media a niveles 1–2          PROBADO    dos líneas, sólo normalización+gemelos
Teorema H-cola (δ_w ≪ 2^{−y})              ESQUEMA    momentos 2k=2y; constante = B_spec;
                                                      redacción estándar pendiente
(H̄) (fracción de XOR-módulos ≤ m^{−j/4})   HIPÓTESIS  única; medida ≈ 0 en reales (j ≤ 6);
                                                      prueba candidata: no-step (P27b)
B_spec como parámetro universal             MEDIDO    ≤ 1.0 en hosts duros (T2, S1, H-cola)
```
