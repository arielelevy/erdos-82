# Consolidación (RAM) → #82 — la cadena completa con cuantificadores

**2026-08-08 (consolidación de cierre).** Documento definitivo de la cadena de (RAM):
unifica `sintesis_RAM_2026-08-08.md` §5–6 con las cinco notas de hoy
(`RAM_clausura_dicotomia`, `N4_eviccion_autocota`, `RAM_switching_flow`,
`M2_ventana1_a_0`, `N1_ventana_angosta`), re-derivado en frío y con los cuantificadores
alineados. **La consolidación encontró una costura nueva** (§3, banda rala) — para eso se
hace. Etiquetas: **Probado / Esquema / Abierto**.

---

## 0. Los dos enunciados objetivo

> **(RAM)** `f(n) ≥ (½+δ)·log₂ n − O(1)` para algún `δ ∈ (0, 0.13)` fijo.
> **(#82 condicional)** (H-typ-débil) ⟹ `f(n) ≥ C·n^{δ'}` ⟹ #82. *(Vía independiente,
> N1/N2 — no pasa por nada de lo que sigue.)*

Parámetros globales de (RAM): `c = ½+δ < c* < 1/log₂3 ≈ 0.6309`, `y = c·log₂ m`,
`x* = 1 − 2^{−1/c*} > 2/3`, peso por testigo cercano `(1−x*)^{y} ≥ m^{−c/c*} = m^{−(1−ν)}`,
`ν = 1 − c/c* > 0`. La restricción `c* < 1/log₂3` viene de necesitar `2(1−x*) < x*`
(Lemas P y E); da exactamente la ventana `δ < 0.13`.

## 1. Reducción de host (Probado, con un caso nuevo a cerrar)

Dado `G` de orden `n`: complementar si hace falta (toda la cadena es invariante por
complemento: los 1-swaps, `D(u,v)`, la regularidad y `Φ` son los mismos en `Ḡ`), aplicar
AKS Teorema 1.2 con `p = ½`: queda `H` inducido, `(1+ε₀)`-casi-regular, `|H| = m ≥ γn`,
`γ = γ(ε₀)` constante. Pérdida: `log₂ m = log₂ n − O(1)` — absorbe en el `−O(1)` de (RAM).
Post-AKS, WLOG `d := δ(H) ≤ m/2`.

> ⚠⚠ **DADA VUELTA (2026-08-09, `centrado_y_conjunta` §5.1 / `consistencia_post_centrado`
> §2).** La WLOG vigente es **`q := p̄ ≥ ½`**, no `d ≤ m/2`: el grado de libertad del
> complemento (`F(G) = F(Ḡ)`, Lema COMP) se gasta del lado del **boost**, que es el
> binding (`dens(candidato) = q + t(1−q)` crece con `q`), y el perfil / el cake / (H_w)
> son complemento-invariantes salvo `O(1/m)`.
>
> **Consecuencia que hay que decidir, no aplicada acá:** con `q ≥ ½` los tres regímenes
> ralos de la tabla de abajo (ultra-ralo, rendija Poisson, CLT-ralo — todos con
> `d < m/2`) **quedan vacíos**, porque un host ralo se complementa. La cuatricotomía
> colapsaría a una sola rama, y el rango útil sería `q ∈ [½, 0.544]`
> (`centrado_y_conjunta` §5.2). Antes de borrar nada hay que chequear el único lugar
> donde el flip cuesta: la existencia del intermediario `a₀` de C2
> (`molienda_C2` §1.4, pide `ε₀ > 0.088`).

**Tricotomía por densidad del host** *(bajo la WLOG VIEJA `d ≤ m/2`)*:

| régimen | qué pasa |
|---|---|
| **ultra-ralo** `d ≤ m/log² m` | `α(H) ≥ m/(2d) ≥ log² m/2 ≥ y`: **gana la independencia**, sin cadena. **Probado** |
| **banda rala** `m/log² m < d < η₁ m` | ⚠ **LA COSTURA NUEVA** (§3): la cadena principal asume direcciones `Θ(m)`; acá `\|N(w)\| = d = o(m)`. A favor: en hosts ralos **todo par es cercano** (`D ≤ 2(1+ε₀)d ≪ x*m`) y el peso es `m^{−κ(η₁)}` con `κ → 0`: los testigos direccionales son `≈ d·m^{−κ} ≫ 1`. Falta la pasada propia de constantes. **Esquema, probablemente el caso fácil** |
| **denso balanceado** `d ∈ [η₁ m, m/2]` | grados y co-grados `Θ(m)`: direcciones `Θ(m)` en ambos sentidos. **La cadena principal (§2)** |

## 2. La cadena principal (host denso balanceado)

| # | pieza | enunciado | estado |
|---|---|---|---|
| 1 | **Umbral** | `#1-swaps ≈ y² m^{1−c}`, abundantes sii `c < 1`; el move-set genera el subretículo de suma par | **Probado + medido** (estático y dinámico: colapso 0–4 % en `c ≈ 1.9`) |
| 2 | **T v2** | `F ≥ ηm` (gemelos, A1) **o** `E_S[Z] = Ω(y²)` | **Probado** |
| 3 | **Lema P** | `a` pobre ⟹ su conjunto lejano vive en `B(z_a, (1−x*)m)` | **Probado** (2 líneas) |
| 4 | **Lema E** | `#{γ(u) < ζ} ≤ ζm + 1` para todo `ζ ≤ ½`; perfil bimodal | **Probado** (2 líneas) |
| 5 | **Corolario E1** | `\|close(a) ∩ {γ ≥ ζ}\| ≥ (γ₀−ζ)m − 1`: clausura por conteo, factor 3 irrelevante | **Probado** |
| 6 | **Dirección por unión (evicción)** | la realización de `Δ` sólo necesita pares mismo-signo sobre la **unión** de direcciones; matar la unión = casi-gemelos = caso A1 de T v2 | **Probado en esperanza**; adversarial de signos → absorbido por M1 |
| 7 | **Flujo de switching** | identidad de doble conteo entre niveles de `Φ`; sólo promedios por nivel; holgura `m^{O(1)}` contra `m^{y}` | **Probado** (identidad) |
| 8 | **M1** | momentos de `Z` condicionados a niveles del grueso: `avg-bajadas ≥ z₀ > 0`, `avg-subidas ≤ O(E[Z])` | **Abierto — técnico** (calco del Prop 4.2 del paper: ultra-log-concavidad, sin CLT local) |
| 9 | **M2-min** | la familia ventana-1 no puede estar toda bloqueada: cocientes `W₁/\|𝒲\|` factorizan CLT-like | **Abierto — el núcleo** (rutas R1/R2/R3 en `M2_ventana1_a_0`) |
| 10 | **Teorema (RAM)** | 1–9 ⟹ `F(H) ≥ y` ⟹ `f(n) ≥ (½+δ)log₂n − O(1)` | condicional a 8+9 (+ §3) |

**Chequeo de costuras hecho en esta consolidación:**
- Invariancia por complemento de toda la cadena: ✓ (swaps, distancias, `Φ`, regularidad).
- `x* > 2/3` se usa en 3, 4 y en el peso; un solo `c*` sirve para los tres: ✓.
- La paridad entra dos veces (targets factibles de `Φ`; subretículo del move-set) y las dos
  usan el mismo lema: ✓. La ventana 1 (M2-min) la evade: ✓.
- Pérdida de la normalización: aditiva `O(1)` en `log₂`, no toca `δ`: ✓.
- **Lo que NO estaba**: la banda rala (§1). Ninguna nota de hoy la miraba; la clausura y la
  dirección se argumentaron con `Θ(m)` en la cabeza. Encapsulada como caso propio.

## 3. La costura nueva: banda rala (Abierto, presumiblemente fácil)

Host `(1+ε₀)`-casi-regular con `d ∈ (m/log²m, η₁m)`. Lo que cambia: `Dir⁺(w) = N(w)` tiene
tamaño `d = o(m)`. Lo que ayuda: **cercanía universal** (`x_{uv} ≤ 2(1+ε₀)d/m ≪ x*` para
todo par ⟹ Lema E trivial, todos ricos), y el peso por testigo es
`(1−x)^{y} ≥ m^{−κ}`, `κ = κ(η₁) → 0`: testigos direccionales esperados
`d·m^{−κ} ≥ m^{1−o(1)−κ} → ∞`. Falta: correr la cuenta de T v2/umbral con estos exponentes
(el `ψ(x)` se evalúa en `x = o(1)`, régimen donde `ψ(x) ≈ x`: primer momento
`E[Z] ≈ y²·x̄·(1−x̄)^{y} = y²·Θ(d/m)·m^{−κ}`… chequear que no se anule para `d` cerca del
piso) y el flujo idéntico. **Tarea concreta y aislada; nada conceptual.**

## 4. El mapa hacia #82 (las dos rutas, después de hoy)

```
RUTA A — (RAM) incondicional:      §2 completo salvo M1 (técnico) + M2-min (núcleo) + §3
                                   M2-min ← R2 (modular/N7: degeneración ⟹ coset ⟹ hom)
                                          ← R1 (switchings de cociente, molienda)
   Valor: primera cota inferior de `f` con mecanismo no-Ramsey (⚠ vara 2026-08-09: el
   piso heredado ya es `0.5192·log₂n` por GNNW 2024 ⟹ publicable exige `δ > 0.02`,
   ver `piso_GNNW_2026-08-09.md`). NO resuelve #82 por sí sola
   (da (½+δ)log, no ω(log)) — pero la maquinaria (flujo + ventana-1 + no-degeneración)
   es exactamente la antesala de T1-débil: si M2-min cae por R2, la misma técnica
   ataca T1 con g = ω(log) cualquiera, y ahí #82 = T1-débil + T2.

RUTA B — condicional por tipos:    N1 probado (A_ε = √(2e/ε)) + N2 (formalizar)
   (H-typ-débil) ⟹ f ≥ n^{δ'} ⟹ #82 entero de un saque.
   Valor: pone TODO #82 en un enunciado de extremalidad finitario. Atacable por N3
   (construcciones no-graphon: refutar o acumular evidencia).

Se aseguran mutuamente: R2 sirve a A y a T1; N3 sirve a B y a la cota superior de f.
```

**La lectura estratégica**: #82 = `ω(log)`, y (RAM) es `(½+δ)log` — el valor de la Ruta A
para #82 no es la constante, es que **M2-min es el caso base de T1-débil**: la
no-degeneración en ventana 1 es la versión más débil posible del enunciado que, iterado en
ventanas (`1 → 0` acá; `k → k−1` en general, la "escalera de ventanas" del README §15.3),
daría `g = ω(log)`. Cerrar M2-min no es sólo cerrar (RAM): es el primer peldaño del único
mecanismo conocido que sube más allá.

## 5. Orden de trabajo (actualiza el del plan de ideas)

1. **R2 sobre M2-min** — la apuesta central; amortiza el arsenal modular (N7).
2. **§3 banda rala** — aislada, corta, cierra la tricotomía del host.
3. **M1** — molienda con plantilla conocida.
4. **N2 formal** — la Ruta B queda publicable por sí misma.
5. `[CL]` cuando se libere la máquina: N10 (duales) → N3 (no-graphon) → N9 (pelado dirigido).

**Regla para mañana**: antes de construir sobre los lemas de hoy, re-derivar en frío
Lema E y la identidad del flujo (dos líneas cada uno; la disciplina importa más que el
riesgo). Este documento reemplaza a las cinco notas como **entrada de la línea (RAM)**;
las notas quedan como respaldo con las pruebas en detalle.

> **► Actualización 2026-08-08 (noche) — la regla pagó.** Re-derivación en frío hecha:
> **Lema E resiste** (nota de borde en `ζ = ½`, cosmética); el **Lema S2 de R2 quedó
> REFUTADO con certificado** (`C₅/y=4`, LHS = 1 vs RHS = 0; `R2_S2_refutacion_2026-08-08.md`)
> — el ensamblaje de R2 se iba a apoyar en una desigualdad falsa. En la misma pasada quedó
> **probado el átomo `w = 1`** (Lema W1, Krawtchouk + Cauchy, `R2_w1_slice_2026-08-08.md`,
> 0/560 violaciones). Estado neto de la pieza 9 (M2-min): el objetivo sigue vivo (medido:
> sesgo ≈ 0 en `G(m,½)`, `±1` en `K_m` = caso A1), y dentro de R2 la ruta única es el
> **motor Gauss-rango** (sesgo cuadrático vía rango F₂ + gemelos). La **identidad del
> flujo** (pieza 7) también se re-derivó en frío la misma noche: **resiste** (exacta,
> 0 fallas verificadas), con dos costuras de cuantificadores para la redacción de M1 —
> los promedios son por par de niveles y los insumos `E[Z|nivel]` son agregados (medido:
> 5–31 % de las aristas saltan niveles), y la cadena requiere no-foso (= M2, medido vacío
> a escala chica). Salida mínima: bandas + último escalón con destino único.
> Detalle: `RAM_flujo_rederivacion_2026-08-08.md`. **Regla de re-derivación: completada
> (E ✓, S2 ✗ refutado, flujo ✓).**
