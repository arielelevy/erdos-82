# Encargo 29 · Umbrales de Part028 y Part029 (lector b)

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes y **sin gate**. Fuente: `~/howe82/Conjectures/Erdos/P82/`,
sólo lectura. No abrí ningún informe `2x_…` ni `3x_…`. Es una lectura de definiciones y pruebas, no un teorema.

## Primero lo malo

- **Filas `> exp₄`: ninguna.** Tampoco hay filas en `exp₄`.
- **Filas SIN DECIDIR: ninguna.** El máximo del rango es `exp₃(O(C³ log⁴ C))`, y ahí `O(·)` esconde constantes absolutas grandes.
- **Conteo:** `grep -c` da 22 y 17, 39 en total, como dice el encargo. Son líneas: seis traen dos `∀ᶠ` (1694, 1705, 1720,
  1979 y 2103 de Part028; 651 de Part029), así que hay 45 apariciones.

| Altura en `n` | Líneas | Cuántas |
|---|---|---|
| `exp₄` o más | ninguna | 0 |
| `exp₃` | Part028: 1508, 1528, 1592, 1601, 1695, 1707, 1721, 1981, 2105, 2131. Part029: 610, 654, 837 | 13 |
| `≤ exp₂` | Part028: 1582, 1654, 1694, 1705, 1720, 1979, 1980, 2103, 2104, 2130. Part029: 550, 551, 560, 651, 652, 653, 663, 835, 836, 848, 852, 857, 861 | 23 |
| No es un umbral en `n` | Part028: 1573, 1645 (sin uso). Part029: 430 (filtro en la escala `d`) | 3 |

**Nueve líneas no están en el camino a `target`:** Part028:1573 y 1645, y las siete de `choices` (Part029:835–861).

## Parámetros que la tabla del informe 16 no trae

Estos filtros no reciben `1/ξ`, `m`, `δ`, `g`, `T`, `η`, `ρ_f`, `u` ni `b` de `Post.parameters`: son de la rama
`SplitLemma`, y los dos recortes no los tocan. Acá `ρ`, `σ`, `A` son los argumentos de `SplitLemma`, y `b` es la escala binaria.

| Parámetro | Dónde se elige | Tamaño, con escalas mínimas |
|---|---|---|
| `1/σ`, `1/ρ`, `A` | `Rich.scales`, `weights` (Part001:1216, 1288); `local_splits` (Part014:1143) los pasa como `σ/4`, `ρ`, `4(2C+1)` | `C log C`, `C² log C`, `C`, por constantes |
| `1/τ` | Fijo, `2048/σ`, en `Flat03` (`const_split`); o `(log L)^{B+4}`, con `B = 83`, en `get_ordinary` (Part015:69) | `C^{O(1)}`, o potencia absoluta de `log L` |
| `C_split` (el `C` de `ready`, `score`, `error`) | Part035:2021 | 4 |
| `Q₀ = 2·radius(d₁)+1` (tope de los primos) | `choose_fixed` (Part035:1753) | `O(C log C)` |
| `d_q`, primos `3 ≤ q ≤ Q₀` | `choose_prime_scale` (Part035:1733). El filtro es `prefix_packet` (Part033:577), con `α_q` de `64q³`: `1/α_q ≍ q³` porque `eps = 1/(100M)`, `M = 100(C+1)` (Part005:603, 606) | `exp₁(O(C³ log⁴ C))` |
| `divisor = ∏(2d_q)!` | Part034:481, Part035:1775 | `exp₂(O(C³ log⁴ C))` |
| `b(L) = ⌈D₀·τ^{−2/α₂}⌉`, `α₂` absoluta | `choose_binary` (Part035:1838); `D₀ ≥ max d_q` por `large_binary` (1786) | `exp₁(O(C³ log⁴ C))`, por `(log L)^{O(1)}` si `τ` varía |
| `H = (4b+2s)·divisor·b⁵` | `length` (Part029:345) | `exp₂(O(C³ log⁴ C))`, por `(log L)^{O(1)}` |
| `W = B + (−log t) + (2b+1)(log 2 + log(1/ρ)) + 1` | `choose_types` (Part035:1885), `loss` (Part029:452), `cut_cost` (Part034) | `C^{O(1)}·b + (log L)^{1102}`: `exp₁`, por una potencia absoluta de `log L` |
| `Z = 4096/τ`; `J ≍ A·Z·H·(W+1)`; `1/rate = 1000JH/θ`; `1/ε = 1000J/θ` | Part028:1755–1758, Part029:697 | `J ≍ H`, `1/rate ≍ H²`, `1/ε ≍ H` (*) |
| `R`, `Y = RJ`, `E`, `Q` (etiquetas), `F` (banco) | Part029:531–537, 752, 658–662 | `H²`, `H³`, `H⁴`, `H⁹`, `H¹⁶` (*) |

(*) Salvo potencias absolutas de `W`, `1/τ`, `1/ρ`, `A` y `log L`. Los exponentes de `H` coinciden con los de 04 §2; los rehíce.

## La cuenta que fija `exp₃`

1. `Tiny f` dice `0 ≤ f(L) ≤ L^a` para todo `a > 0`, desde un `L` que depende de `a`. Acá siempre se invoca con `a`
   absoluto: `1/128`, `99/100`, `1/100`, `99/50 − 63/32 = 9/800`, `1` y pocos más.
2. Cada `f` es un producto y suma de una cantidad absoluta de factores. `Tiny.mul` y `Tiny.add` parten `a` en dos, y
   `Tiny.pow n` lo hace `n` veces, con `n ≤ 5`. Ningún exponente ni profundidad depende de `C`.
3. En las hojas queda `K ≤ L^{a'}`, o `log L ≤ L^{a'}`, con `a'` absoluto. La peor constante es `K = divisor`. Pide
   `log L ≥ (1/a')·log(divisor) = exp₁(O(C³ log⁴ C))`, es decir `L ≥ exp₂(·)` y **`n = e^L ≥ exp₃(O(C³ log⁴ C))`**.
4. Las potencias de `log L` (hasta `(log L)^{1102}`) cuestan umbrales absolutos: no dependen de `C`.
5. Para pasar de `exp₃` haría falta `log L ≥` una cantidad de altura 2, o sea `Tiny` de algo de altura 3. No hay
   exponencial de `H` en el rango: `densityCap`, que sí es `exp(poly H)`, entra por su logaritmo (`densityCap_tiny`, Part030:701).

Condición más cara: `3F ≤ k^{1/128}` con `k = ⌈AL⌉` (Part029:610). Como condición pide `L ≥ H^{2048}`. **La prueba
de Lean pide más:** por las mitades del punto 2, su testigo es `log L ≥ 2³²·log(divisor)` (script al final). Es un
factor absoluto y no cambia la altura, pero pesaría en `n₀`.

## Tabla: Part028

Variables: `x` y `L` son `log n`; el paso a `n` se hace con `tendsto_log_atTop` en Part030 y Part035. «hip.» es un `∀ᶠ`
que está como hipótesis: su altura es la de la instancia que se le pasa. Las instancias en el camino son las de
`explicit_choices` (Part030:401), con `H`, `W`, `τ` de `direct_for_types` (Part035:1666).

| Línea | Lema | Condición | Depende de | Tipo | Altura en `n` y motivo | Camino |
|---|---|---|---|---|---|---|
| 1508 | `Tiny` (def.) | `0 ≤ f x ≤ x^a` | `f`, `a` | Definición; el umbral lo pone cada instancia | **`exp₃`**: la peor instancia es una potencia de `H` con `a` absoluto | sí |
| 1528 | `Tiny.mono`, hip. | `0 ≤ g x ≤ f x` | `f`, `g` | Hip. | **`exp₃`**: la peor instancia es `Tiny.ceil`, que usa `f x ≤ x` con `f` potencia de `H`. Las de Part034 (`τ`, `W`, `b`) son `≤ exp₂` | sí |
| 1573 | `Tiny.absorb` | `f x·x^a ≤ x^b` | `f`, `b−a` | Derivado: `hf (b−a)`, `x > 0` | No es un umbral en `n`: no tiene ningún uso | no |
| 1582 | `original_bounds` | `Ax ≤ k ≤ (A+1)x`, `1 ≤ k` | `A` | Primitivo: `x ≥ max(1, 1/A)` | `≤ exp₂`: absoluto, porque `A > 4` | sí |
| 1592 | `Tiny.original_le` | `f x ≤ k^a` | `f`, `A`, `a` | Derivado: `Tiny` de `f·A^{−a}` en `a`, 1582 | **`exp₃`**: `K = H^{O(1)}`; la peor es `a = 1/128` desde 610 | sí |
| 1601 | `Tiny.original_absorb` | `f x·k^a ≤ k^b` | `f`, `A`, `b−a` | Derivado: 1592 en `b−a`, 1582 | **`exp₃`**: la peor es `b−a = 9/800` desde 1721 | sí |
| 1645 | `Small.scale`, hip. | `0 < τ L` | `τ` | Hip. | No es un umbral en `n`: el lema no se usa (Part035 usa `lengthScale_tiny`) | no |
| 1654 | `control_power` | `max(128, 2/ρ, 1/σ) ≤ k^{1/128}`; `k^{80/128} ≤ L` | `ρ`, `σ`, `A` | Derivado: 1592 y 1601 con constantes, 1582 | `≤ exp₂`: `L ≥ C^{O(1)}` | sí (Part030:460) |
| 1694 | `cycles_large`, 2 hip. | `0 < J L`; `0 < H L` | `J`, `H` | Hip. | `≤ exp₂`: ver «Positividad» | sí |
| 1695 | `cycles_large` | `f ≤ T`, con `T = ⌈k^{99/100}/(JH)⌉` | `f·J·H` | Derivado: 1592 en `99/100`, 1694 | **`exp₃`**: con `f = F+1`, `L ≥ H^{18,2}` | sí |
| 1705 | `cycles_small`, 2 hip. | `0 < J L`; `0 < H L` | `J`, `H` | Hip. | `≤ exp₂`: ver «Positividad» | sí |
| 1707 | `cycles_small` | `z·(T·J·H) ≤ k` | `z`, `J`, `H` | Derivado: 1592 (`JH`), 1601 (`2z`, margen `1/100`), `hz 1`, 1705 | **`exp₃`**: con `z = 8J/θ`, `L ≥ H^{100}` | sí |
| 1720 | `cycles_error`, 2 hip. | `0 < J L`; `0 < H L` | `J`, `H` | Hip. | `≤ exp₂`: ver «Positividad» | sí |
| 1721 | `cycles_error` | `10k(1+f+H+C_split·k^{31/32}) ≤ T²` | `f`, `J`, `H`, `C_split` | Derivado: 1601 (margen `9/800`), 1582, 1720 | **`exp₃`**: el producto que usa la prueba pide `L ≥ H^{1778}`; la condición sola, `H^{356}` | sí |
| 1979 | `ready_eventually`, 2 hip. | `0 < J L`; `0 < H L` | `J`, `H` | Hip. | `≤ exp₂`: ver «Positividad» | sí |
| 1980 | `ready_eventually`, hip. | `100 ≤ θ·H L` | `θ = ρ/100`, `H` | Hip.; sale de `large_binary` por `choose_binary` | `≤ exp₂`: vale para todo `b ≥ D₀`, y `D₀` ya se eligió así. Sólo pide `0 < τ ≤ 1` | sí |
| 1981 | `ready_eventually` | `Ready`: `T ≥ 10, R, F+1`; `TJH ≤ k`; `8J·TJH ≤ θk`; errores | `J`, `H`, `F`, `R`, `θ` | Derivado: 1695 (tres veces), 1707 (dos), 1721, 1979, 1980 | **`exp₃`**: máximo de sus partes | sí |
| 2103 | `message_bound`, 2 hip. | `0 < J L`; `0 < H L` | `J`, `H` | Hip. | `≤ exp₂`: ver «Positividad» | sí |
| 2104 | `message_bound`, hip. | `0 < Z L` | `Z = 4096/τ` | Hip. | `≤ exp₂`: es `τ > 0`, o sea `log L > 0` | sí |
| 2105 | `message_bound` | `(1+Hk)^{T·J·J} ≤ e^{L/Z}` | `H`, `J`, `Z`, `A` | Derivado: 1707 con `z = (A+1)·Z·J·log(1+Hk)`, 1582, 2103, 2104 | **`exp₃`**: `L ≥ H^{100}`, salvo potencias de `log L` | sí |
| 2130 | `tiny_cost`, hip. | `0 < Z L` | `Z` | Hip. | `≤ exp₂`: igual que 2104 | sí |
| 2131 | `tiny_cost` | `B L ≤ L/Z` | `B·Z` | Derivado: `Tiny (B·Z)` en 1, 2130 | **`exp₃`**: la peor es `B = log(densidad) ≍ H³` (Part030:191). Con `B = 2H` (Part032:1989) también `exp₃`; con `log c + n·log L` (Part030:179), `≤ exp₂` | sí |

## Tabla: Part029

| Línea | Lema | Condición | Depende de | Tipo | Altura en `n` y motivo | Camino |
|---|---|---|---|---|---|---|
| 430 | `reserve_large` | `1 ≤ d`; `2·need(M,r) ≤ d`; `2r(6M+6)/β ≤ d`; `d³ ≤ H → 100 ≤ θH` | `M = Q₀`, `β = ρ/10`, `θ = ρ/100`, `r = ⌈8/β⌉` | Primitivo: cuatro cotas sobre `d` | No es un umbral en `n`: el filtro corre en la escala `d`. Pide `d ≥ C^{O(1)}`, menos que `max d_q`, y entra en `n` sólo a través de `D₀` | sí (Part035:1797) |
| 550 | `tail_large`, hip. | `0 < l ≤ 1` | `l = rate θ J H` | Hip.: es 663 | `≤ exp₂`: igual que 663 | sí |
| 551 | `tail_large` | `C' ≤ R L` | `C' = 2⌈200/ρ⌉` y `(20/ρ+2)·100/ρ` | Primitivo: `log L ≥ max(C', 1)`, más 550 | `≤ exp₂`: `log L ≥ C^{O(1)}`; `1/l` ayuda, no estorba | sí |
| 560 | `tail_rows` | `∀ l > 0`, `2·log(2000k)/l + 1 ≤ R` | `A` | Primitivo: `log L ≥ max(log(2000(A+1)), 2)`, más 1582 | `≤ exp₂`: `L ≥ 2000(A+1)`; uniforme en `l` | sí |
| 610 | `control_sizes` | `3F ≤ k^{1/128}`; `Q·Y + 2 ≤ k^{1/128}` | `F ≍ H¹⁶`, `Q·Y ≍ H¹²` | Derivado: 1592 dos veces | **`exp₃`**, la más cara del rango: `L ≥ H^{2048}` y `L ≥ H^{1536}` | sí |
| 651 | `scheduled_eventually`, 2 hip. | `0 < J L`; `0 < H L` | `J`, `H` | Hip. | `≤ exp₂`: ver «Positividad» | sí |
| 652 | `scheduled_eventually`, hip. | `100 ≤ θ·H L` | `θ`, `H` | Hip. | `≤ exp₂`: igual que 1980 | sí |
| 653 | `scheduled_eventually`, hip. | `0 < Z L` | `Z` | Hip. | `≤ exp₂`: igual que 2104 | sí |
| 654 | `scheduled_eventually` | existen `R T E f` con `Scheduled` y la cota de mensajes | todos los de arriba | Derivado: 551 (dos veces), 663, 1981, 560, 610, 2105 | **`exp₃`**: lo domina 610 | sí (Part030:429) |
| 663 | `hl`, dentro de 654 | `0 < l L ≤ 1` | `J`, `H`, `θ` | Derivado: 651 | `≤ exp₂`: si `J, H ≥ 1`, `potential_window` lo da sin otro umbral | sí |
| 835 | `choices`, hip. | `0 < τ L` | `τ` | Hip. | `≤ exp₂`: `log L > 0` | no |
| 836 | `choices`, hip. | `100 ≤ (ρ/100)·H L` | `ρ`, `H` | Hip. | `≤ exp₂`: igual que 1980 | no |
| 837 | `choices` | existen `J Q R T E f` con `Choices` | `H`, `τ`, `W`, `ρ`, `A` | Derivado: 654, 857, 861, 852, `Tiny tagFactor` en 1, `L ≥ 1` | **`exp₃`**: lo domina 654; `tagFactor ≤ L` pide `H⁵` | no |
| 848 | `hz'`, dentro de `choices` | `0 < Z L` | `τ` | Derivado: 835 | `≤ exp₂` | no |
| 852 | `hH`, dentro de `choices` | `0 < H L` | `H` | Derivado: 836 | `≤ exp₂` | no |
| 857 | `hd`, dentro de `choices` | `0 < Z·H·(W+1)` | `Z`, `H`, `W` | Derivado: 848, 852, `hw 1` (`0 ≤ W ≤ L`) | `≤ exp₂`: ver «Positividad» | no |
| 861 | `hj`, dentro de `choices` | `0 < J L` | `J`, `A` | Derivado: 857, `L ≥ 1` | `≤ exp₂` | no |

**Positividad de `J` y `H`.** En el camino estas hipótesis se prueban en `explicit_choices` (Part030:416–428), con el
mismo texto que Part029:848–861.

- `0 < H` sale de `100 ≤ (ρ/100)·H`, que vale desde que `0 < τ ≤ 1` (Part035:1861).
- `0 < J` usa además `hw 1`, o sea `0 ≤ W ≤ L`. La parte constante de `W` es `C^{O(1)}·b`, de altura 1, así que pide
  `L ≥ exp₁(O(C³ log⁴ C))` y `n ≥ exp₂(·)`. La parte `(log L)^{1102}` cuesta un umbral absoluto.
- Si `τ = (log L)^{−87}`, la condición `τ ≤ σ` pide `log L ≥ σ^{−1/87}`: también `≤ exp₂`.

## Camino al teorema final

- **En el camino:** `scheduled_eventually` → `explicit_choices` (Part030:401) → `explicit_prepared` (441) →
  `pretrial_eventually` (622) → `direct_for_types` (Part035:1666) → `direct_strong` (1930) → `trials_of_single` (2019) →
  `direct_trials` (Part036:253) → `target`. Cada flecha está vista con `grep`.
- **Fuera del camino:** `DirectScale.choices` (Part029:833) sólo se usa en `prepared_eventually` (Part030:61) y
  `choices_eventually` (Part030:308), y a esos dos no los llama nadie. `Tiny.absorb` y `Small.scale` no se usan.

## Qué queda probado

Nada sube a PROBADO: es una tabla de lectura de un agente. Queda **leído, con prueba incluida**, cada `∀ᶠ` de las 39
líneas, y vista por `grep` la cadena de usos. El rango no refuta la lectura `exp₄`.

## Qué no

- **PARCIAL:** la altura supone las escalas mínimas. `d_q`, `d₁` y `D₀` se eligen con `.exists` (Part035:1733, 1753,
  1846), así que el término compilado no acota esos valores.
- **Leído fuera del rango sólo para seguir parámetros:** los tramos citados de Part001, 005, 014, 015, 030 y 032 a 036. No
  audité ahí los demás `∀ᶠ`; en particular, los de `n` en `FixedOK.test` y `BinaryOK.test` no están en esta tabla.
- **Dado por bueno:** el factor `log⁴ C` y que `Q₀ ≍ C log C`, que coinciden con 04. Para la altura alcanza con `d_q ≤ exp₁(C^{O(1)})`.
- Leí Part028:1495–2137 y Part029:340–890, que contienen todos los `∀ᶠ`. El resto de los dos archivos no lo revisé.
- No calculé constantes, `c` ni `n₀`.

## Primer paso que falla o falta

No falla ninguno. Falta reemplazar los tres `.exists` por cotas explícitas: sin eso, «altura» es una propiedad de las
escalas mínimas y no del término de Lean.

## Siguiente paso concreto

Comparar esta tabla con la del otro lector, fila por fila. Donde más puede haber diferencias es en las hipótesis (yo les
pongo la altura de su instancia), en 1508 y 1528 (la peor instancia) y en `choices` (fuera del camino).

## Control de cómputo

Menos de un segundo, biblioteca estándar. Sigue las mitades de `Tiny` y cuenta sólo la hoja `divisor`; un `0` quiere
decir «sin esa hoja». No es una prueba.

```python
# Coeficiente c tal que la prueba pide log L >= c*log(divisor), siguiendo las mitades de Tiny.
# Solo cuenta la hoja constante log(divisor); las demas constantes son exp1(poly C) o menores.
Z=lambda a:0.0
mul=lambda f,g:(lambda a:max(f(a/2),g(a/2)))
add=mul
def pw(f,n):
    if n==0: return Z
    p=pw(f,n-1); return mul(p,f)
div=lambda a:1/a
ceil=lambda f:(lambda a:max(add(f,Z)(a),f(1.0)))
H=mul(Z,mul(div,Z))                       # length_tiny: (4d+2s)*(D*d^5)
J=ceil(mul(Z,mul(mul(Z,H),Z)))            # blocks_tiny
rate=mul(mul(mul(Z,J),H),Z)               # 1/rate
tol=mul(mul(Z,J),Z)                       # 1/tolerance
b=mul(mul(mul(Z,pw(H,2)),add(H,Z)),pw(mul(Z,tol),2))   # tagFactor
Q=add(H,ceil(mul(mul(mul(Z,add(H,pw(H,3))),b),tol)))   # tagCount
R=mul(Z,add(ceil(mul(Z,rate)),Z))         # tailCycles
Y=mul(R,J)
K=add(mul(mul(Z,H),Z),H)                  # budget (rpow 1/2 se acota por H)
E=ceil(add(K,mul(H,Y)))
F=mul(Z,add(add(mul(mul(mul(Z,E),Q),Y),mul(H,Y)),Z))
ole=lambda f:(lambda a:mul(f,Z)(a))       # original_le
s=1/128
print("1<=... J,H,R,Y,Q,F con a=1:",[round(f(1.0)) for f in(J,H,R,Y,Q,F)])
print("control_sizes:",round(ole(mul(Z,F))(s)),round(ole(add(mul(Q,Y),Z))(s)))
lg=add(Z,mul(Z,add(Z,Z)))
print("cycles_large(F+1):",round(ole(mul(mul(add(F,Z),J),H))(.99)))
print("cycles_small z=8J/th:",round(max(ole(mul(J,H))(.99),ole(mul(Z,mul(Z,J)))(.01))))
print("cycles_error:",round(ole(mul(mul(Z,add(add(add(Z,F),H),Z)),pw(mul(J,H),2)))(1.98-1-31/32)))
print("message_bound:",round(max(ole(mul(J,H))(.99),ole(mul(Z,mul(mul(mul(Z,Z),J),lg)))(.01),H(1.0))))
# exponentes de la condicion misma (potencia de H)
h,j=1,1; r=h+j; y=r+j; e=h+y; t=2*h+h+2*j; q=3*h+t+j; f=e+q+y
print("potencias de H: J,1/rate,Y,E,tagF,Q,F =",j,r,y,e,t,q,f)
print("control:",128*f,128*(q+y)," error via prueba:",round((f+2*(h+j))/(1.98-1-31/32)),
      " error directo:",round(2*(h+j)/(1.98-1-31/32))," large:",round((f+j+h)/.99,1)," small:",round(j/.01))
```

Salida:

```
1<=... J,H,R,Y,Q,F con a=1: [64, 4, 8192, 16384, 65536, 8388608]
control_sizes: 4294967296 67108864
cycles_large(F+1): 135573463
cycles_small z=8J/th: 51200
cycles_error: 47721858844
message_bound: 102400
potencias de H: J,1/rate,Y,E,tagF,Q,F = 1 2 3 4 5 9 16
control: 2048 1536  error via prueba: 1778  error directo: 356  large: 18.2  small: 100
```

ESTADO: PARCIAL — 39 filas leídas: 0 por encima de `exp₄`, 0 en `exp₄`, 13 en `exp₃`, 23 en `≤ exp₂`, 3 que no son umbral en `n` y 0 SIN DECIDIR; este rango no refuta la lectura.
