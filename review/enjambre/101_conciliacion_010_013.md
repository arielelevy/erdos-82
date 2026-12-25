# Encargo 101 · Conciliación de las tablas de umbrales de Part010 a Part013

24/12/2026, objetivo `17442acd`. Un agente (`claude-opus-5-6`), sin subagentes, en dos sesiones (la primera se cortó
por límite de uso). **Sin gate.** Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura, nada recompilado).

## Primero lo malo

- **Filas `> exp₄`: ninguna, con los recortes 02 y 03 aplicados.** Es la hipótesis de las dos tablas.
- **Filas SIN DECIDIR: ninguna** en 24 ni en 25, y ninguna después de conciliar.
- **Sin los recortes, el resultado no vale.** `~/howe82` trae el `choose_sparse` de Howe (Part009:1142–1160, leído):
  `α = δ/(20000d)` con `d = 4000A/δ`, así que `T = 2δ/α` es polinomial en `1/δ` y `e^T` sube un nivel. Con 03 y sin
  02, la fila Part013:22 pide `n ≥ exp₅`. Sin 03 suben además todas las que dependen de `ξ` (informe 16; no rehíce esa cuenta).
  «Camino a `target`» significa acá el camino con los dos recortes, que termina en `target_flat`.
- **Una sola discrepancia de altura:** Part012:952. Se decide `≤ exp₂` (§2).
- Todo es lectura de Lean con elecciones mínimas en los existenciales. Ninguna altura es un teorema.

| Altura en `n` | Filas | Cuáles |
|---|---|---|
| `> exp₄` | 0 | — |
| `exp₄` | 7 | Part013: 22, 236, 249, 266, 274, 399, 414 |
| `exp₃` | 14 | Part011: 2046. Part012: 10, 190, 943, 961, 1070, 1124, 1157, 1647, 1666, 2082. Part013: 216, 230, 562 |
| `≤ exp₂` | 14 | Part012: 94, 117, 127, 229, 280, 952, 1739, 1764, 1778, 1797, 1849, 1856, 1900, 2045 |
| sin usos | 2 | Part012: 51, 1789 |

## Convenciones

`X = C⁵log⁶C`; «altura `k`» es `exp_k(O(X))`; altura 0 es polinomial en `C`; `L = log n`; `ξ' = ξ/8`.
`L ≥ poly(Y)` con `Y` de altura `h ≥ 1` da `n ≥ exp_{h+1}`, y `log L ≥ Y` da `n ≥ exp_{h+2}`. Con `Y` de altura 0, los dos dan `≤ exp₂`.

Alturas de parámetros, tomadas del informe 16 y del gate 48 (un agente, no ciego): `A`, `D`, `1/σ`: 0; `1/ξ`, `1/l`, `u`: 1;
`m`, `g`, `2^{d+1}`, `1/δ`, `1/α`, `1/η₀`, `1/ρ`: 2; `a`: constante absoluta.

**Regla para `raw L p = L/(log L)^p ≥ Y`** (la usan las dos tablas; va la cuenta). Con `t = log L`, pide `t − p·log t ≥ log Y`.
Sea `t_p ≥ 2p` tal que `t ≥ 2p·log t` para todo `t ≥ t_p`. Entonces basta `t ≥ max(2 log Y, t_p)`, o sea
`L ≥ max(Y², e^{t_p})`, con `t_p` absoluta. Así, el paso por `Tendsto` no agrega altura.

## 1. Conteo

| Archivo | `grep -c "∀ᶠ"` | 24 | 25 |
|---|---|---|---|
| Part010 | 0 | 0 | 0 |
| Part011 | 1 | 1 | 1 |
| Part012 | 26 | 26 | 26 |
| Part013 | 10 | 10 | 10 |
| **Total** | **37** | **37** | **37** |

Coinciden, y ninguna línea trae dos apariciones (`grep -o` da los mismos números). Las 37 líneas son las mismas en las dos tablas.

## 2. Discrepancias

**Altura: una fila.**

- **Part012:952 `even_rounds`.** 24 pone `≤ exp₂`; 25 pone `exp₃` por la cota del lema 943, y avisa en su nota 1 que con
  su único argumento baja a `exp₂`. **Decisión: `≤ exp₂`.** Cuenta: la prueba llama a `rounds` con `α/2`, y `rounds β` pide
  sólo `β·L ≥ 1`; queda `L ≥ 2/α`. El único uso es Part012:1084, con la `α` de `far_constants` (Part012:918): `α = ξ'/16 = ξ/128`.
  Entonces `L ≥ 256/ξ`, altura 1 en `L`, y `n ≥ exp₂(O(X))`. La `β` de altura 2 entra por la llamada directa a `rounds`,
  en la misma línea, y pertenece a la fila 943.

**Sólo de recuento o de rótulo; no cambian ninguna altura.**

- **Part012:1789 `sum_penalty`.** Las dos leen `L ≥ 256` y las dos ven que nadie la usa. 25 la cuenta en `≤ exp₂`; 24, aparte.
  La dejo en «sin usos». Lo mismo con Part012:51 `eventually_qe`, donde coinciden. `grep` en todo el proyecto confirma los 0 usos.
- **Primitivo o derivado:** 24 llama P a las filas 229, 280 y 1900, y 25 las llama D. Las tres agregan una condición y además
  llaman a un lema con umbral propio (`cutoff_large`, `log_power`, `log_count`, `variance_small`). Las pongo D.
- **Totales:** 24 da 7 + 14 + 14 + 2 y 25 da 7 + 15 + 14 + 1. Con las decisiones de arriba queda el reparto de 24.

## 3. Lo que quedaba abierto en cada tabla

Ninguna tenía filas SIN DECIDIR. 24 dejaba tres salvedades:

1. **`budget_strict` (Part003:1093), ingrediente de Part013:22. Cerrada.** Leí el filtro entero: `L ≥ 16`; `L ≥ 32A`; `log L > 0`;
   `log L ≥ max(4,1)`, `max(8,1)`, `max(4A²,1)` y `max(512A/c²,1)`; `raw L 24 ≥ 2`; `raw L 80 ≥ 1`; `width L > 0`. Con
   `c = 1/5000` (Part003:1342), `512A/c² = 1,28·10¹⁰·A`. Todo es de altura 0 o absoluto: `log L ≥ poly(C)`, con grado 2 en
   `A ≍ C`, da `n ≥ exp₂(O(X))`. Lo que agrega `finish_budget` (Part003:1248) es absoluto: `L ≥ 8` y `log L ≥ 4` en
   `edit_scales`; `L ≥ 2`, `log L ≥ 2` y `raw L 24 ≥ 2` en `test_bound`; `L ≥ 5`. No mueve la fila 22. Coincide con lo que
   anotó 25.
2. **El little-o de Part011:2046. Cerrada.** En el único uso que llega al final, `b = 80` y el exponente es `(2b+2)·3 = 486`.
   Pide `10⁴(log K)^{486} ≤ K`. Con `t = log K` es `t ≥ 486·log t + log 10⁴`. En `t = 4050` el lado derecho es menor que 4047,
   y `t − 486·log t` crece para `t > 486`. Basta `log K ≥ 4050`, con `K = A·L`: absoluto.
3. **Alturas de los parámetros.** El gate 48 las rehízo y pasan. No las rehíce; releí sus definiciones en Part008:417,
   Part009:1134, 1189 y 1794, Part012:912 y Part014:1524, y coinciden con lo que usan las dos tablas.

## 4. Las cuentas que fijan los máximos

**`exp₄`, dos fuentes.**

- **Part013:22 `envelope`.** Llama a `tilt_window hA hρ` (Part008:1032), que usa `log_power_large 56 (6A/ρ)`. Ese lema
  (Part003:994) pide `log L ≥ max(6A/ρ, 1)`, sin sacar la raíz. `ρ = σ_f/M` (Part012:1083), con `1/σ_f` polinomial en `M`, `1/ξ'` y `1/η₀`
  (Part012:912–925). Altura 2 en `log L`: `n ≥ exp₄`.
- **Part013:236 `prior_density`.** Pide `log L ≥ max(8·2^{d+1}a/δ*, 1)`. Llega con `(2^{d+1}, δ*)` igual a `(m, ξ'/25)`, `(g, δ/25)` y
  `(2^{d+1}, δ)`. Las tres dan altura 2 en `log L`: `n ≥ exp₄`. De ahí heredan 249, 266, 274, 399 y 414.

Sacar las raíces 56-ésima y cuarta cambia la constante dentro de la exponencial, no la altura. Ninguna de las dos fuentes
contiene una exponencial de una cantidad de altura 2: por eso no llegan a `exp₅`.

**Candidatos a subir, descartados.**

- `far_global_cost` (1070): `d = 1024M/η₀` es de altura 2, pero `far_constants` usa `e^{−d} ≤ 1/d` y elige `β = αη/(1024Md)`. No entra
  ningún `e^{d}` en el umbral. Quedan `L ≥ 1/β` y `L ≥ poly(1/σ_f)`: `exp₃`.
- `far_grid`: `m = ⌈e^{4X}⌉` con `X = σ_f·L` depende de `L`; es un testigo, no un umbral.
- `eventually_select` (190): `100/e = 400A/ξ' = 3200A/ξ`, altura 1 en `log L`: `exp₃`.

## 5. Tabla única del rango

«Decide»: «los dos» si 24 y 25 dan la misma altura y mi lectura del filtro no la contradice; «101» si decidí yo.

| Archivo | Línea | Lema | Condición que manda | Tipo | Altura acordada | Camino | Decide |
|---|---|---|---|---|---|---|---|
| Part011 | 2046 | `eventually_room` | `log(AL) ≥ 3200A/ξ` | P | `exp₃` | sí | los dos |
| Part012 | 10 | `eventually_scales` | la de 2046 | D | `exp₃` | sí | los dos |
| Part012 | 51 | `eventually_qe` | la de 10, con `c`, `e` libres | D | sin usos (daría `exp₃`) | no | los dos |
| Part012 | 94 | `eventually_power` | `log L ≥ max(log A, 2^a)`, `a ≤ 820` | P | `≤ exp₂` | sí | los dos |
| Part012 | 117 | `eventually_class_count` | la de 94 | D | `≤ exp₂` | sí | los dos |
| Part012 | 127 | `eventually_op` | la de 94 | D | `≤ exp₂` | sí | los dos |
| Part012 | 190 | `eventually_select` | la de 10 | D | `exp₃` | sí | los dos |
| Part012 | 229 | `eventually_window` | `raw(AL) 80 ≥ 20000A/ξ'` | D | `≤ exp₂` | sí | los dos |
| Part012 | 280 | `eventually_tests` | `raw L 1 ≥ 24/ξ'`, `L ≥ 2A` | D | `≤ exp₂` | sí | los dos |
| Part012 | 943 | `rounds` | `L ≥ 1/β`, `1/β` de altura 2 | P | `exp₃` | sí | los dos |
| Part012 | 952 | `even_rounds` | `L ≥ 256/ξ` | D | `≤ exp₂` | sí | **101** |
| Part012 | 961 | `budget` | `raw L 27 ≥ 2/σ_f`, `1/σ_f` de altura 2 | P | `exp₃` | sí | los dos |
| Part012 | 1070 | `far_global_cost` | las de 943 y 961 | D | `exp₃` | sí | los dos |
| Part012 | 1124 | `eventual_suite` | la de 1070 | D | `exp₃` | sí | los dos |
| Part012 | 1157 | `eventually_sampling` | las de 1124 y 190 | D | `exp₃` | sí | los dos |
| Part012 | 1647 | `countWords_le` | `log L ≥ 64/ξ` | P | `exp₃` | sí | los dos |
| Part012 | 1666 | `ratio_lean` | `log L ≥ 32/ξ` | P | `exp₃` | sí | los dos |
| Part012 | 1739 | `sides_size` | `L ≥ 512/σ` | P | `≤ exp₂` | sí | los dos |
| Part012 | 1764 | `nClass_bound` | absoluta | P | `≤ exp₂` | sí | los dos |
| Part012 | 1778 | `sender_bound` | absoluta | P | `≤ exp₂` | sí | los dos |
| Part012 | 1789 | `sum_penalty` | `L ≥ 256` | P | sin usos (daría `≤ exp₂`) | no | los dos; el rótulo, 101 |
| Part012 | 1797 | `gp_comparison` | la de 127 | D | `≤ exp₂` | sí | los dos |
| Part012 | 1849 | `log_power_le` | `raw L 1099 ≥ 8/ξ` | P | `≤ exp₂` | sí | los dos |
| Part012 | 1856 | `small_tiny` | absoluta | P | `≤ exp₂` | sí | los dos |
| Part012 | 1900 | `variance_fits` | absoluta, `log L ≥ 9,2·10¹¹` | D | `≤ exp₂` | sí | los dos |
| Part012 | 2045 | `eventually_caps` | la de 1849 | D | `≤ exp₂` | sí | los dos |
| Part012 | 2082 | `eventually_allowed` | las de 1647 y 1666 | D | `exp₃` | sí | los dos |
| Part013 | 22 | `envelope` | `log L ≥ 6A/ρ` | D | **`exp₄`** | sí | los dos |
| Part013 | 216 | `prior_scalar_pow` | `raw L 1099 ≥ 4/δ` | P | `exp₃` | sí | los dos |
| Part013 | 230 | `prior_scalar` | la de 216 | D | `exp₃` | sí | los dos |
| Part013 | 236 | `prior_density` | `log L ≥ 8·2^{d+1}a/δ*` | P | **`exp₄`** | sí | los dos |
| Part013 | 249 | `prior_depth` | la de 236 | D | **`exp₄`** | sí | los dos |
| Part013 | 266 | `prior_moment` | la de 249 | D | **`exp₄`** | sí | los dos |
| Part013 | 274 | `prior_cost` | la de 266 | D | **`exp₄`** | sí | los dos |
| Part013 | 399 | `eventually_row_bound` | la de 249, dos llamadas | D | **`exp₄`** | sí | los dos |
| Part013 | 414 | `eventually_prior_bound` | la de 274 | D | **`exp₄`** | sí | los dos |
| Part013 | 562 | `eventually_condition` | la de 2082, con `L = log n` | D | `exp₃` | sí | los dos |

**Cotejo con `M_umbrales.md` y `45_…`:** las alturas son las mismas en las 37 filas, incluida la 952. No fue ciego: los
consulté antes de cerrar este informe. Única diferencia de rótulo: `M_umbrales.md` pone 1789 en `≤ exp₂` sin marcar que nadie la usa.

## Qué queda probado

Como lectura de Lean, no como teorema:
- las 37 filas tienen altura: 36 acordadas por los dos lectores y una (952) decidida acá con la cuenta;
- ninguna supera `exp₄`, dados los recortes 02 y 03 y las alturas del informe 16 (gate 48);
- quedan cerradas las salvedades de 24 sobre `budget_strict` y sobre el little-o de `eventually_room`.

## Qué no

- Las alturas de los parámetros no las rehíce. Si `1/ρ`, `1/δ` o `2^{d+1}` subieran un nivel, las siete filas de `exp₄` pasarían a `exp₅`.
- Las alturas usan testigos mínimos; el término compilado no los acota.
- No reviso los `∀ᶠ` de otras partes ni si el máximo global es `exp₄`. `45_…` deja cinco filas sin decidir fuera de este
  rango y sólo en el camino original.

## Primer paso que falla o falta

No falla ninguno en el rango. Falta componer en Lean las dos cuentas de `exp₄` con sus parámetros: 49 y 50 dan los umbrales
explícitos de `tilt_window` y `prior_density`, pero no su altura en `C`.

## Siguiente paso concreto

Marcar 1789 como «sin uso» en `M_umbrales.md`. Después, acotar en Lean `1/ρ` y `2^{d+1}/δ` en función de `C` y aplicarlo
a los umbrales de 49 y 50.

## Control numérico

Segundos, un núcleo. No prueba asintótica: controla las constantes de §3, un `t_p` posible para la regla de `raw`, y que la
tabla de §5 tenga las mismas 37 líneas que `grep`.

```
486*log(4050)+log(1e4) = 4046.156 <= 4050
512A/c^2 = 12800000000*A ;  36/d = 921600000000
t_p ~ 269, 1125, 21989, 47355  para p = 24, 80, 1099, 2198
tabla: 37 filas; exp3 14, <=exp2 14, exp4 7, sin usos 2; lineas iguales a las de grep: True
```

```python
from math import log
import glob, os
from collections import Counter
print(486*log(4050)+log(1e4)); print(512*5000**2, 36*1024*5000**2)
for p in (24,80,1099,2198):
    t=2*p*3.0
    while t<2*p*log(t): t*=1.001
    print(p, round(t))
rows=[l.split("|") for l in open("review/enjambre/101_conciliacion_010_013.md")
      if l.startswith("| Part01") and l.count("|")==9]
print(len(rows), Counter(r[6].strip().replace("*","") for r in rows))
L={(f[-12:-5],i) for f in glob.glob(os.path.expanduser("~/howe82/Conjectures/Erdos/P82/Part01[0-3].lean"))
   for i,l in enumerate(open(f),1) if "∀ᶠ" in l}
print(L=={(r[1].strip(),int(r[2])) for r in rows})
```

ESTADO: PROBADO — las 37 filas tienen altura (36 acordadas por los dos lectores, Part012:952 decidida acá en `≤ exp₂`) y ninguna supera `exp₄`; es lectura, vale con los recortes 02 y 03 y con las alturas de parámetros del informe 16.
