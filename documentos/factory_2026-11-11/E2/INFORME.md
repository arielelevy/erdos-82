# Frente E2 — cografos: E3f es FALSO; reducción exacta a un juego finito y constante óptima en grado acotado

> **Procedencia:** frente E2 de la ola 2 de la factory 2026-11-11. Autor: claude (Claude Code).
> Fecha: 2026-11-11. **SIN GATE** (ni cruzado ni multiagente). Etiquetas por enunciado.
> Código: `codigo/factory_2026-11-11/E2/`. Cómputo: censo y validación del DP corridos en local
> antes de la regla «nada de cómputo local»; todo lo demás (filas del juego hasta orden 18, LP
> exactos, certificados independientes, MILP fraccional) en la VM `erdos3`. Ningún proceso vivo.

## 0. Resumen por enunciado

| # | Enunciado | Etiqueta |
|---|---|---|
| R1 | **E3f entero es falso**: hay cografos con `s ≥ 2` y `h < ⌈3m/5⌉`. Orden mínimo 17 (6 cografos, `h = 10 < 11`) | **Refutado**, certificado independiente (fuerza bruta sobre `2^17`) |
| R2 | La falla no es de redondeo: unión disjunta de orden 208 con `h/m = 59/104 = 0,5673`; de orden 31 762 con `h/m = 8951/15881 = 0,5636` | **Refutado**, certificado independiente por componentes |
| T1 | Reducción exacta: para cografos con grados en `[δ, δ+s]`, `inf h_D/m` = valor `t(δ,s)` de un LP FINITO (componentes conexas de orden `≤ 2(δ+s)`) | **Probado** (§3) |
| T2 | Tabla exacta de `t(δ,s)` para todo `δ+s ≤ 9`, `s ≥ 2` (36 pares) | **Probado con asistencia de cómputo** (enumeración completa + LP verificado en racionales) |
| C1 | **Todo cografo con `Δ ≤ 9` y `s ≥ 2` tiene `h ≥ (8951/15881)·m`, y la constante es óptima** (se alcanza). Por complemento: lo mismo si `δ ≥ m − 10` | **Probado con asistencia de cómputo** |
| T3 | Todo GRAFO con `δ = 0` (o `δ = 1` y `s` par), o su complemento, tiene `h ≥ ⌈m/2⌉` | **Probado** (Lovász 1966, prueba incluida) |
| M1 | Censo exhaustivo `n ≤ 18` (47 633 486 cografos a `n = 18`): E3f viola sólo en `n = 17`; **E3d sin violaciones** | **Medido** |
| M2 | La versión FRACCIONAL de E3f (`ρ* ≥ 3/5`) **no** queda refutada: los testigos enteros tienen `ρ* = 0,663; 0,635; 0,635` | **Medido** (MILP); E3f fraccional sigue **Abierto** |
| A1 | ¿`inf_{δ,s} t(δ,s) > ½`? ¿Cuál es la constante de la clase? | **Abierto** (cota superior conocida `0,5636` exacta; `≤ 0,5634` medida) |

Consecuencia para la factory: **«resistir el halving a nivel `ε < 1/5` exige `P₄` inducido» es
FALSO.** Hay hosts `P₄`-libres (uniones de componentes de orden `≤ 16`, o sea ancho modular
acotado) que resisten a nivel `ε = 2·(8951/15881) − 1 = 0,1273`. Lo que sí queda probado es la
versión de grado acotado con la constante exacta (C1).

## 1. Definiciones

`s = Δ − δ`; `h_D(H) = max{|S| : spr(H[S]) ≤ D}`; `h(H) = h_{⌊s/2⌋}(H)`. Para un grafo `C` y
enteros `a ≥ 0`, `D ≥ 0`:

    Φ_C(a,b) = max{|S| : todos los grados de C[S] en [a,b]},      g_C(a) = Φ_C(a, a+D)

(con `S = ∅` permitido, valor 0). `spr(H[S]) ≤ D` ⟺ existe `a ≥ 0` con todos los grados de
`H[S]` en `[a, a+D]` (tomar `a = δ(H[S])`).

## 2. El instrumento: DP de perfiles sobre el cotree (`E2_lib.jl`)

Tabla de `G` de orden `n`: `T[k,a] = min{Δ(G[S]) : |S| = k, δ(G[S]) ≥ a}` (`+∞` si no hay).
Como «`δ ≥ a`» y «`Δ ≤ b`» son monótonos, `T` determina `Φ_G(a,b) = max{k : T[k,a] ≤ b}` y
`h_D = max{k : ∃a, T[k,a] − a ≤ D}`. Recurrencias (`S = S₁ ⊔ S₂`, `k_i = |S_i|`, `S_i = ∅` no impone nada):

- unión: `T[k,a] = min_{k₁+k₂=k} max(T₁[k₁,a], T₂[k₂,a])`;
- join: `T[k,a] = min_{k₁+k₂=k} max(T₁[k₁, a−k₂] + k₂, T₂[k₂, a−k₁] + k₁)`;
- complemento: `T̄[k,a'] = k−1−x*`, `x*` = mayor `x ≤ k−1−a'` con `T[k,x] ≤ k−1−a'`.

Costo `O(n³)` por nodo. **Validación (`E2_valida.jl`, tolerancia cero):** 4 280 cotrees al azar de
orden 1–13, tabla completa contra fuerza bruta sobre subconjuntos, y complemento contra fuerza
bruta hasta orden 11: **0 diferencias**. Los conteos del enumerador por cotrees canónicos
coinciden con A000084 hasta `n = 18`, y `min h` reproduce la tabla de E (`n ≤ 13`).

## 3. Reducción exacta a un juego finito (T1, Probado)

**Lema 1.** Un cografo conexo de orden `n ≥ 2` cumple `n ≤ 2Δ`.
*Prueba.* Es un join `X ∨ Y` con `|X| ≤ |Y|`; todo vértice de `X` tiene grado `≥ |Y| ≥ n/2`. ∎

**Lema 2.** Si `H = ⊔_i C_i`, entonces `h_D(H) = max_{a ≥ 0} Σ_i g_{C_i}(a)`.
*Prueba.* Los grados de `H[S]` son los de `C_i[S ∩ C_i]`; `spr ≤ D` ⟺ ventana común `[a,a+D]`. ∎

Sea `𝒞(δ,s)` el conjunto de cografos conexos (incluido `K₁` si `δ = 0`) con todos los grados en
`[δ, δ+s]`. Por el Lema 1 es **finito** (órdenes `≤ 2(δ+s)`). Con `D = ⌊s/2⌋` y `a ∈ {0,…,δ+s}`:

    t(δ,s) = max_{μ prob. en a} min_{C ∈ 𝒞(δ,s)} Σ_a μ_a g_C(a)/|C|
           = min_{ν prob. en 𝒞(δ,s)} max_a Σ_C ν_C g_C(a)/|C|          (dualidad LP).

**Teorema T1.** (i) Todo cografo `H` (conexo o no) con todos sus grados en `[δ, δ+s]` cumple
`h_{⌊s/2⌋}(H) ≥ t(δ,s)·|H|`. (ii) Hay una unión disjunta `H*` de elementos de `𝒞(δ,s)` con
`h_{⌊s/2⌋}(H*) = t(δ,s)·|H*|`; y `inf{h(H)/|H| : H cografo, δ(H) = δ, Δ(H) = δ+s} = t(δ,s)`.

*Prueba.* (i) Las componentes de `H` están en `𝒞(δ,s)`. Con `μ` óptima,
`max_a Σ_i g_{C_i}(a) ≥ Σ_a μ_a Σ_i g_{C_i}(a) ≥ t Σ_i |C_i|`, y Lema 2. (ii) El LP tiene datos
enteros, así que hay `ν` óptima racional; `λ_C = N·ν_C/|C|` enteros dan `H* = ⊔ λ_C × C` con
`max_a Σ λ_C g_C(a) = t·Σ λ_C|C|`. Si `H*` no realiza los grados extremos, se agregan `K_{δ+1}` y
`K_{δ+s+1}` a `N` copias de `H*` y `N → ∞`. La cota inferior del ínfimo es (i). ∎

Observaciones. (a) Un cografo conexo con `(δ,s)` es el complemento de uno disconexo con
`(m−1−δ−s, s)`, y `h`, `s` son invariantes por complemento: **la constante de toda la clase es
`inf_{δ ≥ 0, s ≥ 2} t(δ,s)`**. (b) El juego dice exactamente qué falta para un teorema uniforme:
una medida `μ_{δ,s}` sobre posiciones de ventana que sirva a TODA componente conexa. Las `μ`
óptimas calculadas (logs) cargan sobre todo `a = 0` y `a = δ`, con cola en `a = δ+1,…`, y sus
pesos no siguen una fórmula visible: es el «invariante que falta» de E, ahora con forma precisa.

## 4. Tabla exacta y teorema de grado acotado (T2, C1)

`E2_dual_stream.jl` (VM) enumera TODOS los cografos conexos de orden `≤ 18` y guarda, por par
`(δ,s)`, las filas distintas `(|C|; g_C(0),…,g_C(δ+s))`. `E2_exacto.py` resuelve el LP y verifica en
`Fraction`: `t_inf = min_C Σ μ_a g_C(a)/|C|` con `μ` racional y `t_sup = max_a Σ ν_C g_C(a)/|C|` con
`ν` racional (cada una es cota válida por sí sola). **En los 36 pares `t_inf = t_sup`.**

| `δ \ s` | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| 0 | 2/3 | 18/29 = 0,6207 | 16/25 | 160/263 = 0,6084 | 180/287 = 0,6272 | 252/419 = 0,6014 | 448/723 = 0,6196 | **1764/2953 = 0,5974** |
| 1 | 9/13 | **59/104 = 0,5673** | 5/8 | **416/731 = 0,5691** | 252/419 | **8951/15881 = 0,5636** | **1764/2953 = 0,5974** | |
| 2 | 2/3 | 35/58 = 0,6034 | 55/83 | **35/59 = 0,5932** | 16405/27052 = 0,6064 | **3509/6101 = 0,5752** | | |
| 3 | 2/3 | 22/35 | 32/49 | **55/92 = 0,5978** | 35/57 | | | |
| 4 | 165/247 | **126/211 = 0,5972** | 15/23 | 100/163 | | | | |
| 5 | 21/31 | 3/5 | 128/203 | | | | | |
| 6 | 240/383 | **52920/91789 = 0,5765** | | | | | | |
| 7 | 56/87 | | | | | | | |

En negrita los pares con `t < 3/5` (10 de 36). `s = 2` nunca baja de `0,6266`.

**Corolario C1.** Sea `H` un cografo con `s ≥ 2`. Si `Δ(H) ≤ 9`, entonces
`h(H) ≥ t(δ(H), s(H))·m ≥ (8951/15881)·m`; si además `(δ,s)` no está en negrita, `h(H) ≥ 3m/5`.
La constante `8951/15881` se alcanza (§5). Por complemento vale lo mismo si `δ(H) ≥ m − 10`.

## 5. Testigos certificados

**Orden mínimo (R1).** Censo: 0 violaciones de E3f para `n ≤ 16` y `n = 18`; en `n = 17`, tres
disconexos (y sus complementos), todos con `s = 3`, `h = 10 < 11`:

    K_{4,4} ⊔ (I₃ ∨ K₂) ⊔ K_{1,3}          grados 4; 2,4; 1,3
    K_{4,4} ⊔ ((P₃ ⊔ K₁) ∨ K₁) ⊔ K_{1,3}
    K_{4,4} ⊔ K_{1,4} ⊔ (I₂ ∨ K₂)

Cuenta a mano del primero (`D = 1`): ventana `[0,1]`: `4+3+3`; `[1,2]`: `4+3+3`; `[2,3]`: `6+4+0`;
`[3,4]`: `8+0+0`. `E2_certifica.py` (Python, sin DP: adyacencia propia, test de `P₄`, fuerza bruta
`2^17`) confirma los tres: `E2_certifica_n17.log`.

**Constante (R2).** Mezclas óptimas del juego, certificadas por `E2_certifica_mezcla.py`
(fuerza bruta por componente, sin DP; `E2_certifica_mezclas.log`):

- `(δ,s) = (1,3)`, orden 208: `10×K_{1,4} ⊔ 11×K_{4,4} ⊔ 8×((P₃⊔K₁)∨K₁) ⊔ 5×K_{2,2,2}`.
  Totales por ventana `a = 0..4`: `118` en las cinco. `h = 118`, `h/m = 59/104`, `⌈3m/5⌉ = 125`.
- `(δ,s) = (1,7)`, orden 31 762: seis tipos (`K_{1,8}`, `K_{8,8}`, `K_{2,2,2,2,2}` y tres de la forma
  `((I₄∨K_j) ⊔ I_{4−j}) ∨ K₁`): totales `17 902` en las nueve ventanas; `h/m = 8951/15881`.

En ambas el adversario iguala TODAS las ventanas: componentes regulares grandes (`K_{p,p}`,
multipartitos) que se achican en proporción, contra estrellas y «estrellas engordadas» que mueren
en cuanto `a > 1`.

## 6. Teorema T3 (todo grafo; Probado)

**T3.** Si `Δ(H) ≤ 2D+1` hay partición `V = V₁ ⊔ V₂` con `Δ(H[V_i]) ≤ D`; luego
`h_D(H) ≥ ⌈m/2⌉`. Con `D = ⌊s/2⌋` la hipótesis vale si `δ = 0`, o `δ = 1` y `s` par.
*Prueba (Lovász).* Partición que minimiza `e(V₁) + e(V₂)`. Si `v ∈ V₁` tiene `≥ D+1` vecinos en
`V₁`, tiene `≤ D` en `V₂` y moverlo baja el total. El lado mayor tiene grados en `[0,D]`. ∎
Por complemento: lo mismo si `m−1−δ ≤ 2D+1`. Consistente con la fila `δ = 0` de la tabla.

## 7. Lo fraccional (M2) y la grilla

`E2_frac_eval.py` (MILP, soporte binario, `x ∈ [0,1]`, ventana `s/2` sin piso, `a` real): los
testigos de §5 y la mezcla óptima de `(1,8)` tienen `ρ* = 0,6635; 0,6354; 0,6353` (óptimo
probado por el solver, `E2_frac_eval.log`). **E3f fraccional no queda tocado**: la falla entera vive
en spread chico, donde `⌊s/2⌋` y el `−1` del grado de una clique pesan. No es sólo paridad de `s`:
con `s` par también se baja de `3/5` (`t(1,8) = 1764/2953`).
El juego con «cografos con lazos» (`E2_lib_loop.jl`, selección 0/1 de átomos) da valores `< 0,6`
(`0,558` en `(3,2)`), pero **no es cota fraccional**: en `(K₁⊔K₁)∨(K₁⊔K₁)` con lazos la selección
`x ≡ 2/3` da `8/3 > 2`. Queda como instrumento descartado, no como evidencia.

## 8. Censo (M1)

`E2_censo.jl`, `n ≤ 18` (`E2_censo_n18.log`): `min h` con `s ≥ 2` =
`3,4,4,5,6,6,6,7,8,8,9,9,10,10,11` para `n = 4..18`; `⌈3n/5⌉` = `3,3,4,5,5,6,6,7,8,8,9,9,10,11,11`.
**E3d** (`h_D ≥ ⌊m(D+1)/(s+1)⌋`, todo `0 ≤ D ≤ s`): 0 violaciones en los 47,6 M de cografos de
orden 18 y en todos los menores. E3d no implica más que `⌊m/2⌋` y sigue **Abierto**.

## 9. Qué queda abierto y cotas medidas

- **A1.** `c_cog = inf_{δ,s} t(δ,s)`. Probado: `c_cog ≤ 8951/15881`. Medido (corrida local previa a
  la regla, componentes de orden `≤ 17`, juego INCOMPLETO ⇒ sólo cota superior; datos
  intermedios borrados, no reproducido en la VM): `t(2,11) ≤ 0,5666`, `t(2,13) ≤ 0,5634`,
  `t(3,9) ≤ 0,5732`. La serie `δ = 1`, `s` impar es `0,5673; 0,5691; 0,5636`: sin tendencia clara.
  No hay ninguna cota inferior uniforme probada para cografos, ni siquiera `½` (T3 la da con
  `δ ≤ 1`). Ruta: el juego de §3 con `g_C` de un conexo `C = ∨X_j` escrita por la recurrencia
  `g_C(a) ≥ k` ⟺ el disconexo `C̄` tiene selección de tamaño EXACTO `k` en la ventana
  `[k−1−a−D, k−1−a]` (la posición depende del tamaño: ése es el acople que impide la inducción).
- **E3f fraccional** (`ρ* ≥ 3/5`): Abierto, con la evidencia de E intacta.
- Extensiones pedidas: a ancho modular acotado o `P₄`-sparse **no** se extiende la constante
  `3/5` (los testigos ya tienen ancho modular `≤ 16`); la reducción T1 sí se extiende a cualquier
  clase hereditaria cerrada por unión disjunta cuyas componentes de grado acotado sean finitas.

## 10. Pasos frágiles

1. **Completitud de las filas** (T2, C1): depende de que el enumerador liste todos los conexos de
   orden `≤ 18`. Control: conteos = A000084 hasta 18. El Lema 1 da el tope de orden.
2. **Un solo instrumento del lado inferior**: `t_inf` usa `g_C` del DP para TODAS las filas. El DP
   está validado contra fuerza bruta sólo en muestras al azar (orden `≤ 13`); la certificación
   independiente cubre las componentes de las mezclas óptimas (lado superior), no todas las filas.
   Un gate debería recomputar las filas de un par (p. ej. `(1,7)`, 1 482 filas) con otro código.
3. Las filas se guardan sin duplicados y se descartan ventanas `a < 0` (dominadas por `a = 0`).
4. El enunciado usa `D = ⌊s/2⌋` del `(δ,s)` REAL de `H`; para aplicar la tabla hay que leer el par exacto.
5. M2 es un MILP en flotante (brecha `10⁻⁹`), no un certificado racional.
6. `E2_dual_lp_N15.log` y `E2_dual_export*.log` son de una versión con rango de ventanas truncado
   (`a ≥ δ−D`): sus valores con `δ > D` NO valen; quedan sólo como registro. Vale `E2_exacto_D9.log`.

## 11. Código y corridas

| Script | Qué hace | Salida |
|---|---|---|
| `E2_lib.jl`, `E2_valida.jl` | DP de perfiles; validación contra fuerza bruta (local) | 0 diferencias |
| `E2_censo.jl` | censo `n ≤ 18`, E3f y E3d (local, 235 s) | `E2_censo_n18.log` |
| `E2_certifica.py` | certificado independiente por fuerza bruta (local) | `E2_certifica_n17.log` |
| `E2_dual_stream.jl` | filas del juego, conexos de orden `≤ 18` (VM) | `dualD9/`, `E2_dual_streamD9.log` |
| `E2_exacto.py` | LP + verificación racional (VM) | `E2_exacto_D9.log` (y `_D8`) |
| `E2_certifica_mezcla.py` | certificado independiente de mezclas (VM) | `E2_certifica_mezclas.log` |
| `E2_frac_eval.py` | `ρ*` fraccional por MILP (VM) | `E2_frac_eval.log` |
| `E2_lib_loop.jl`, `E2_frac_export.jl`, `E2_mezcla.py`, `E2_dual_lp.py`, `E2_dual_export.jl` | exploración (grilla con lazos, LP en flotante) | registro |

Procesos: ninguno vivo, ni local ni en `erdos3`. Temporales locales grandes borrados (quedan
`dualD8/`, `dualD9/`, 3 MB, que son las filas de la tabla).
