# Encargo 103 · Conciliación de las dos tablas de umbrales de Part028 y Part029

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes y **sin gate**, en dos sesiones (la primera se cortó por
límite de uso). Fuente: `~/howe82/Conjectures/Erdos/P82/`, sólo lectura; nada recompilado. No es ciego: leí las dos
tablas, `45` §2 y `48` antes de decidir, y soy del mismo modelo que el lector b.

## Primero lo malo

- **Filas `> exp₄`: ninguna.** Tampoco hay filas en `exp₄`.
- **Filas que siguen SIN DECIDIR: ninguna.** El lector a dejaba diez en el camino y tres fuera; van decididas abajo.
- **Máximo del rango: `exp₃`.** Vale con el recorte 03 y también en la prueba original, aunque en ésta nueve líneas
  del camino suben de `≤ exp₂` a `exp₃` (§3).
- **Salvedad de todo el informe:** la altura es la de las **elecciones mínimas**. `d₁`, `d_q` y `D₀` salen de `.exists`
  (Part035:1734, 1753, 1847), así que el término compilado no acota esos valores.

`X = C⁵log⁶C`. Altura `k` quiere decir `exp_k(O(X))`, y las constantes absolutas, aun enormes, cuentan como altura 0.
«28 a» y «29 b» son los dos informes conciliados.

## 1. Conteo

`grep -c "∀ᶠ"` da 22 en Part028 y 17 en Part029: **39**. Cada tabla trae 39 filas, en las mismas líneas. Son 45
apariciones, porque seis líneas traen dos: 1694, 1705, 1720, 1979 y 2103 de Part028, y 651 de Part029. 28 a sólo
anota el doble en 1694; en las demás lista las dos condiciones sin decirlo.

## 2. La cuenta que decide las filas SIN DECIDIR

28 a no decidió porque no siguió `divisor`, `Q`, `D`, `B`, `K`, `M`, `t` ni `b`. Los seguí en el Lean.

1. **`q ≤ Q = 2·radius(d₁)+1`** (Part035:1754). `d₁` cumple `ScaleOK` (Part034:697, 705), que sale de `packet_scale`
   (Part033:482): tres `packet_log` con exponentes `1/2`, `1`, `1/2` y constantes polinomiales en `A`, `1/ρ`. El `d₀` que
   entra ahí es **2**, absoluto (`single_lists : SingleLists 2`, Part036:219). Queda `d₁ = C^{O(1)}`, y `Q` polinomial en
   `C`; `Q ≍ C log C` lo tomo de 48.
2. **`d_q`** (Part035:1733) debe cumplir `ScaleOK`, `prefix_packet` y `d^{−α_q/2} ≤ σ` (Part034:113–114).
   - `α_q = −log(1−eps)/log 2`, `eps = 1/(10⁴(64q³+1))` (Part033:250, Part005:603–606, Part034:220): `1/α_q ≍ q³`.
   - `prefix_packet` usa `residue_scale` (Part033:513), o sea `packet_log` con `a = 10M_q(A+4)`, `b = 120M_q`,
     `c = 1/(128·2^{α_q})` y exponente `α_q/2`. Con `y = d^{α_q/2}` pide `y > 2(a log 3+b)/c` y
     `(2/α_q)·log y ≤ (c/2a)·y`. Alcanza `y` del orden de `(a/(cα_q))·log(a/(cα_q))`, polinomial en `C`.
   - Entonces `log d_q = (2/α_q)·log y = O(q³ log C)`. La otra condición, `log d_q ≥ (2/α_q)·log(1/σ)`, es del mismo
     orden. Queda `d_q = exp(O(C³log⁴C))`: **altura 1**.
3. **`divisor = ∏_q (2d_q)!`** (Part034:481, Part035:1775): `log divisor ≤ Σ_q 2d_q·log(2d_q) = exp(O(C³log⁴C))`:
   **altura 2**.
4. **`D₀`** (Part035:1846–1847): umbral de `prefix_packet` con la constante absoluta 512, más el de `large_binary`
   (`d_q ≤ b`, `ScaleOK`, `reserve_large`), más 1. Los que no son `d_q` son polinomiales en `C`: **altura 1**.
5. **`B = Σ_q |log t_q|`** (Part032:1690). `t_q = σ·tol_q/(4096q²(rankRate+1))` (Part033:287), con
   `tol_q = min(ρ/2q, cos(π/q)/4)/8` (Part033:1863, 1999) y `cos(π/q) ≥ 1/2`; `rankRate` es polinomial en `q`, `A`,
   `log d_q`. Queda `B = O(Q log C)`: **altura 0**.
6. **Exponentes absolutos.** `M` y `B` de `PoolLemma` son 1100 y 83 (Part001:1381). A `split` llegan `M+2 = 1102` y
   `τ = (log L)^{−87}` (Part015:69, Part014:1674), o `τ` constante. `α₂` es absoluta: `1/α₂ ≈ 3,56·10⁶`.
7. **Las funciones del rango.** `b(L) ≤ (D₀+1)τ^{−2/α₂}`, `H = (4b+2s)·divisor·b⁵`,
   `W = B − log u + (2b+1)(log 2 − log ρ) + 1`. Las demás (`J`, `1/rate`, `1/ε`, `R`, `Y`, `E`, `Q`, `F`) son productos
   y sumas de una cantidad absoluta de factores (Part028:1755–1758; Part029:531–537, 699–702, 752, 789).
8. **El umbral.** `Tiny.mul` y `Tiny.add` parten el exponente en dos, `Tiny.pow` se usa con `n ≤ 5` y `Tiny.rpow` con
   exponente absoluto. En las hojas queda `K ≤ L^{a'}`, con `a'` absoluto y `K` de altura `≤ 2`, o `log L ≤ L^{a'}`.
   La primera pide `log L ≥ (1/a')·log K`; la peor hoja es `K = divisor` y da
   **`n ≥ exp₃(O(C³log⁴C))`, dentro de `exp₃(O(X))`**. La segunda da un umbral absoluto.

Con esto quedan en `exp₃` Part028:1592, 1601, 1695, 1707, 1721, 1981, 2105 y 2131, y Part029:610 y 654. **Coincide con 29 b.**
Por separado:

- **2131 (`tiny_cost`).** Tiene tres instancias: `B = log c + n·log L` con `n ≤ 1` (Part030:179), `B = log(2·densityCap^H)`
  (Part030:191) y `B = 2H` (Part032:1989). La segunda es `H·[(H+1)(2+100/ε)+(H+1)²]+log 2` (Part030:696–712),
  polinomio en `H`. La exponencial de `H` entra sólo por su logaritmo.
- **1721 (`cycles_error`).** El margen es `99/50 − 63/32 = 9/800`, absoluto. Achica la constante, no sube la altura.

## 3. La `τ` sin el recorte 03

Ninguna tabla trae la cuenta. 28 a declara abierta la altura de `t`; 29 b usa `1/τ = 2048/σ`, que es la de `Flat03`.
En la prueba original, `get_smalls` (Part014:1934) encadena tres `get_blocks`, y cada uno llama a `split` con otra `τ`:

- Primera: `τ₁ = σ/2048`. `extraction_of_ggmt` (Part015:1713) toma `l = min(1, α/(4d log 2))`, `j = ⌈100·512·log 8/l⌉` y
  `ξ = 1/(128·4^j)`, con `d = K_r(1+log(1/τ))`. Queda `log(1/ξ₁) = O(X)`: `1/ξ₁` de altura 1.
- Segunda: `τ₂ = ξ₁/8`, altura 1. `log(1/ξ₂) = O(K_r·log(1/τ₂)/τ₂)`, así que `1/ξ₂` es de altura 2.
- Tercera: `τ₃ = ξ₂/8`, **altura 2**, y no hay una cuarta. `1/ξ₃`, de altura 3, no vuelve a `split`.

`1/τ₃` entra en `b`, y por ahí en `H`, `W` y `J`, con potencias absolutas. Es una hoja más de altura 2, así que el paso 8
da otra vez `log L ≥ O(log(1/τ₃))` y **`n ≥ exp₃(O(X))`**. Ninguna fila pasa de `exp₃`. Cambian las que piden `0 ≤ W ≤ L`
para tener `J > 0`: como `W ≥ b`, suben de `≤ exp₂` a `exp₃`. En el camino son siete: Part028:1694, 1705, 1720, 1979 y
2103, y Part029:651 y 663. También sube 550, que es la hipótesis que 663 prueba, y 551, que filtra por 550: **nueve en total**.

Esto no decide las cinco filas de `45` §2.4, que están fuera del rango; sólo da la altura de `1/τ` que llega acá.

## 4. Las demás discrepancias

| Líneas | 28 a | 29 b | Decisión |
|---|---|---|---|
| 1508, 1528 | definición; hipótesis | `exp₃` | **`exp₃`** por su peor instancia. No aportan umbral propio. La de 1528 es `Tiny.ceil` (1567), que usa `f ≤ x` con `f` potencia de `H` |
| 1694, 1705, 1720, 1979, 2103; 651 | «no es umbral propio» | `≤ exp₂` | **`≤ exp₂`**. Se descargan en Part030:416–428: `H > 0` vale desde `0 < τ ≤ σ`; `J > 0` pide `W ≤ L`, con `W` de altura 1. Original: `exp₃` (§3) |
| 1980; 652 | «vale para todo `L` con `0 < f ≤ 1`» | `≤ exp₂` | **`≤ exp₂`**. `100 ≤ θH` está en `large_binary`, pero `choose_binary` filtra por `0 < τ ≤ σ` (Part035:1861); con `τ = (log L)^{−87}` eso es `log L ≥ σ^{−1/87}`: `n ≥ exp₂(σ^{−1/87})` |
| 2104, 2130; 653, 835, 848 | «no es umbral propio» | `≤ exp₂` | **`≤ exp₂`**: es `τ > 0`, gratis si `τ` es constante y `log L > 1` a lo sumo si no |
| 550, 663 | «sin umbral propio» | `≤ exp₂` | **`≤ exp₂`**: 663 es `J, H ≥ 1` más `potential_window`, y 550 es 663. Original: `exp₃` (§3) |
| 551 | `≤ exp₃` «si `1/ρ` es de altura 0», `≤ exp₂` «laxo» | `≤ exp₂` | **`≤ exp₂`**. Pide `log L ≥ max(C',1)` con `C' ≤ 2200/ρ²`. `ρ` llega sin cambio de `Rich.scales` (Part001:1284) y `1/ρ = O(C²log C)`, así que `C' = O(C⁴log²C) = O(X)`: `n ≥ exp₂(O(X))`. Original: `exp₃`, por la hipótesis 550 (§3) |
| 1573 | «no decidido: sin consumidores» | no es umbral | **No es umbral en `n`**: `grep` no da usos en Part028–036 |
| 836, 852 | «no es umbral propio» | `≤ exp₂` | Como 1980. Fuera del camino |
| 837 | SIN DECIDIR | `exp₃` | **`exp₃`**: hereda 654; `tagFactor ≤ L` es una potencia de `H`. Fuera del camino |
| 857 | SIN DECIDIR (`0 ≤ W`) | `≤ exp₂` | **`≤ exp₂`**: el filtro es `hw 1`, o sea `0 ≤ W ≤ L`, con `W` de altura 1. Fuera del camino |
| 861 | `≤ exp₂` «dada 857» | `≤ exp₂` | **`≤ exp₂`**: 857 y `L ≥ 1`. Fuera del camino |

Ninguna discrepancia es de la forma «uno dice `≤ exp₄` y el otro más».

**Dos correcciones a los informes, sin efecto en las alturas:**
- 29 b dice que las potencias de `log L` llegan «hasta `(log L)^{1102}`». Con `τ = (log L)^{−87}` hay una mucho mayor:
  `b(L)` lleva `(log L)^{2·87/α₂}`, con `2·87/α₂ ≈ 6,2·10⁸`, y `H` lleva `b⁶`. Es absoluta: no cambia la altura,
  pero pesaría en `n₀`.
- La regla de 28 a, `máx(altura(K)+1, altura(c)+2)`, es correcta. Con `K` de altura 2 y `c` absoluta da `exp₃`. Su
  condición «`b/α`, `M` de altura ≤ 2» se cumple con altura 0.

## 5. Tabla única

«Quién»: **2** = los dos lectores coinciden; **103** = decidida acá, con la cuenta en la sección indicada. La altura es
con el recorte 03; «(O: `exp₃`)» marca las que suben en la prueba original.

| # | Archivo | Línea | Lema | Altura acordada | Camino | Quién |
|---|---|---|---|---|---|---|
| 1 | Part028 | 1508 | `Tiny` (def.) | `exp₃`, por instancia | sí | 103 §4 |
| 2 | Part028 | 1528 | `Tiny.mono`, hip. | `exp₃`, por instancia | sí | 103 §4 |
| 3 | Part028 | 1573 | `Tiny.absorb` | no es umbral en `n` | no | 103 §4 |
| 4 | Part028 | 1582 | `original_bounds` | `≤ exp₂` | sí | 2 |
| 5 | Part028 | 1592 | `Tiny.original_le` | `exp₃` | sí | 103 §2 |
| 6 | Part028 | 1601 | `Tiny.original_absorb` | `exp₃` | sí | 103 §2 |
| 7 | Part028 | 1645 | `Small.scale`, hip. | no es umbral en `n` | no | 2 |
| 8 | Part028 | 1654 | `control_power` | `≤ exp₂` | sí | 2 |
| 9 | Part028 | 1694 | `cycles_large`, hip. | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 10 | Part028 | 1695 | `cycles_large` | `exp₃` | sí | 103 §2 |
| 11 | Part028 | 1705 | `cycles_small`, hip. | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 12 | Part028 | 1707 | `cycles_small` | `exp₃` | sí | 103 §2 |
| 13 | Part028 | 1720 | `cycles_error`, hip. | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 14 | Part028 | 1721 | `cycles_error` | `exp₃` | sí | 103 §2 |
| 15 | Part028 | 1979 | `ready_eventually`, hip. `hj`, `hh` | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 16 | Part028 | 1980 | `ready_eventually`, hip. `hm` | `≤ exp₂` | sí | 103 §4 |
| 17 | Part028 | 1981 | `ready_eventually` | `exp₃` | sí | 103 §2 |
| 18 | Part028 | 2103 | `message_bound`, hip. `hj`, `hh` | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 19 | Part028 | 2104 | `message_bound`, hip. `hz'` | `≤ exp₂` | sí | 103 §4 |
| 20 | Part028 | 2105 | `message_bound` | `exp₃` | sí | 103 §2 |
| 21 | Part028 | 2130 | `tiny_cost`, hip. | `≤ exp₂` | sí | 103 §4 |
| 22 | Part028 | 2131 | `tiny_cost` | `exp₃` | sí | 103 §2 |
| 23 | Part029 | 430 | `reserve_large` | no es umbral en `n` (escala `d`) | sí | 2 |
| 24 | Part029 | 550 | `tail_large`, hip. | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 25 | Part029 | 551 | `tail_large` | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 26 | Part029 | 560 | `tail_rows` | `≤ exp₂` | sí | 2 |
| 27 | Part029 | 610 | `control_sizes` | `exp₃` | sí | 103 §2 |
| 28 | Part029 | 651 | `scheduled_eventually`, hip. `hj`, `hh` | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 29 | Part029 | 652 | `scheduled_eventually`, hip. `hm` | `≤ exp₂` | sí | 103 §4 |
| 30 | Part029 | 653 | `scheduled_eventually`, hip. `hz'` | `≤ exp₂` | sí | 103 §4 |
| 31 | Part029 | 654 | `scheduled_eventually` | `exp₃` | sí | 103 §2 |
| 32 | Part029 | 663 | `hl`, dentro de 654 | `≤ exp₂` (O: `exp₃`) | sí | 103 §4 |
| 33 | Part029 | 835 | `choices`, hip. `ht` | `≤ exp₂` | no | 103 §4 |
| 34 | Part029 | 836 | `choices`, hip. `hm` | `≤ exp₂` | no | 103 §4 |
| 35 | Part029 | 837 | `choices` | `exp₃` | no | 103 §4 |
| 36 | Part029 | 848 | `hz'`, dentro de `choices` | `≤ exp₂` | no | 103 §4 |
| 37 | Part029 | 852 | `hH`, dentro de `choices` | `≤ exp₂` | no | 103 §4 |
| 38 | Part029 | 857 | `hd`, dentro de `choices` | `≤ exp₂` | no | 103 §4 |
| 39 | Part029 | 861 | `hj`, dentro de `choices` | `≤ exp₂` | no | 103 §4 |

**Recuento:** 13 en `exp₃`, 23 en `≤ exp₂`, 3 que no son umbral en `n`. Es el mismo recuento que 29 b y coincide con
las 39 filas de `M_umbrales.md`. Los dos lectores coinciden sin más en 5 filas; decidí 34, de las que 13 tenían algo sin
decidir en 28 a y las otras 21 eran, en casi todos los casos, diferencias de rótulo.

**Camino.** Nueve líneas no están en el camino a `target`: 1573, 1645 y las siete de `choices`. `choices` sólo se usa en
Part030:77 y 321, dentro de `prepared_eventually` y `choices_eventually`, que no llama nadie (`grep` en Part028–036). El
camino pasa por `explicit_choices` (Part030:401). Los dos lectores coinciden en esto.

## Qué queda probado

- **PROBADO, en el sentido del criterio del encargo (lectura, no teorema de Lean):** las 39 filas tienen altura acordada
  o decidida con la cuenta, y ninguna supera `exp₃`, con escalas mínimas, con el recorte 03 o sin él.
- **Leído por mí en la fuente:** Part028:1500–1780 y 1965–2137 (el enunciado de `Ready`, desde su segundo campo);
  Part029:420–890; Part030:165–215, 372–470 y 615–730; Part033:395–625; Part034:1–350 y 690–725; Part035:1655–2035;
  Part014:1125–1170 y 1850–1990; Part015:1–130 y 1530–1760; Part036:100–262.

## Qué no

- No es una cota sobre el término compilado, por los tres `.exists`.
- `1/σ = O(C log C)`, `Q ≍ C log C` y `K_r = O(C⁴log⁴C)` los tomo de 48. Para la altura alcanza con que sean polinomiales en
  `C`, y eso se ve en las definiciones. El `X` exacto del argumento sí depende de 48.
- No revisé los `∀ᶠ` de otros archivos que aparecen en la cuenta, como `FixedOK.test` y `BinaryOK.test`; son de otros rangos.
- No rehíce los exponentes de `H` de 29 b (`2048`, `1536`, `1778`) ni su script. No influyen en la altura.
- §3 es la lectura de un agente, sin segundo lector.

## Primer paso que falla o falta

No falla ninguno. Para que la altura sea un enunciado falta reemplazar los `.exists` de Part035:1734, 1753 y 1847 por
testigos explícitos.

## Siguiente paso concreto

Pasar §3 a quien cierre las cinco filas de `45` §2.4: la cadena `τ₁, ξ₁, τ₂, ξ₂, τ₃, ξ₃` da `1/ξ₃` de altura 3, y con
eso se puede decidir Part014:1933 en la prueba original. Conviene que la relea un agente del otro modelo.

## Control numérico

Una línea, instantánea; no prueba nada asintótico. Con `eps = 1/(10⁴·513)`, `log 2/(−log(1−eps)) = 3555844,7 = 1/α₂` y
`2·87/α₂ = 6,187·10⁸`.

ESTADO: PROBADO — las 39 filas de Part028 y Part029 tienen altura acordada o decidida con la cuenta: 13 en `exp₃`, 23 en `≤ exp₂`, 3 que no son umbral en `n`, ninguna por encima de `exp₃` y ninguna sin decidir; es lectura de un agente, sin gate y con escalas mínimas.
