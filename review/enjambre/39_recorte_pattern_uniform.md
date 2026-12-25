# Encargo 39 · Sacar el cuello de `pattern_uniform` (los emisores)

> **Fe de erratas (25/12/2026), del gate 168 (un agente). El cuerpo no se reescribió.**
> 1. §2, «en particular el umbral en `L` es al menos `exp(c·((u+1)/δ)^{1/39})`»: falta la hipótesis **`A ≤ L`** (sin ella
>    es falso, con contraejemplo en Lean en el gate 168). Además el 39 usa `rowbound`; sin ese campo la raíz es 79.
> 2. «`w` sólo tiene techos lineales en `L`» (O1'): **falso**. `gap_window` pide también `2560·w ≤ A·L/(10·ln(AL)^325)`,
>    un techo sublineal. No cambia la conclusión.

24/12/2026. Frente 39 (`claude-fable-5-2`), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82` (existe; sólo lectura; nada editado ni recompilado ahí). Rutas relativas a `Conjectures/Erdos/P82/`.
Lean propio: `review/enjambre/_gate39/Obst39.lean` (compila, rc 0, tres axiomas habituales; log en `Obst39.log`).

## Respuesta corta

1. **No se puede** sacar el cuello cambiando sólo `senders`, ni cambiando `senders` y el 27 a la vez.
   `senders` está atado por abajo por tres lemas y por arriba por dos; el hueco entre ellos siempre deja
   `(log L)^{O(1)} ≳ (u+1)/δ`, o sea el mismo nivel `exp₄`.
2. La frase del informe 16 («para cualquier elección de `senders`») queda **PROBADA** con el 27 fijo, con exponente 25.
3. Lo que 16 no estudió (cambiar el 27) **no alcanza**: con el corte libre, la obstrucción pasa a ser
   `count_tolerance` (Part003:1028), que ata `senders` a `tol` (el 80), y da exponente 39.
4. Para que el umbral dependa de `(u+1)/δ` sólo por un logaritmo habría que cambiar **también `tol`** (el 80), que
   viene del banco. Eso es otra tarea y queda ABIERTO.

`s` es el valor de los emisores en `L`; `C' = u+1`, `ε = δ/200` (los de `sender_log_small` en `pattern_uniform`).

## 1. La cuenta: quién ata a `senders`

Leído en la fuente, en esta sesión. `width L ≈ L/(log L)^8`, `tol A L = A·L/(log(A·L))^80`, `k ∈ (A·L/2, 2A·L]`.

| Lema | Dónde | Qué pide de `s` | Sentido |
|---|---|---|---|
| `moment_ratio` | Part003:1048–1058 (usado en `ratio_small`, `budget_strict` 1093) | `k·s·(log L)^8 ≤ 4A·width²`, o sea `s ≲ L/(log L)^24` | techo |
| `sender_log_small` → `pattern_uniform` | Part008:945–958, 1339–1352 | `s·(u+1)·log L ≤ δL/200` | techo |
| `many_regular C` → `mid_uniform` | Part008:1947–1961, 2012–2019 | `s·(log L)^27 ≥ C·L·log L`, con `C = 4+4D'+δ` y `C = δ+16A` | piso |
| `count_tolerance` → `budget_strict` | Part003:1028–1045, 1123 | `k·(1+tol A L) ≤ s²`, o sea `s ≳ A·L/(log L)^40` | piso |
| `tilt_window` | Part008:1032–1045 | `6·tol A L ≤ η·s`, o sea `s ≥ (6A/η)·L/(log L)^80` | piso |
| `matrix`, `variance_small`, `t_small`, `test_bound`, `senders_upper` | Part003:752, 1214, 1022, 1183; Part008:927 | `s ≤ width/(log width)³`, `s·(log L)^16 ≤ 2·width`, `4s ≤ L`: más flojos que `moment_ratio` | techo |
| `senders_large`, `arc_loss_small`, `sender_range`, `prior_depth` | Part008:915, 1964 | `s ≥ X(log L)^p+3`, `s ≥ c·g/ε`: polinomios en `log L` o constantes | piso |

De dónde sale cada exponente:
- **24** = `2·8 + 8`: es el mayor `senders` que admite `moment_ratio` con `width = raw L 8`
  (`L·s·(log L)^8 ≤ L²/(log L)^16`). `senders = 2⌈raw L 24/2⌉` está pegado a ese techo.
- **23** = `24 − 1`: el `log L` es `log d` con `d ≤ L^{u+1}` (la cuenta de patrones `d^n ≤ exp(n(u+1)log L)`).
- **27** = `24 + 1 + 2`: `many_regular` necesita `s·w ≥ C·L·log L`; con `s ≈ L/(log L)^24` es `w ≥ C(log L)^25`, y
  los dos de sobra absorben `2C` (`log_power_large 2 … (2*C)`, Part008:1951). Ahí `log L ≥ O(√C)`, altura baja.

Ventana para `s` con las escalas de Howe (8, 80 y 27 fijos):

> `max( C·L/(log L)^26 , ~A·L/(log L)^40 , (6A/η)·L/(log L)^80 )  ≤  s  ≤  min( ~L/(log L)^24 , δL/(200(u+1)log L) )`.

Howe elige el extremo derecho del primer techo. El mejor movimiento posible de `senders` solo es bajarlo a
`≈ C·L/(log L)^26`, y el umbral de `pattern_uniform` pasa de `(log L)^23 ≥ 400(u+1)/δ` a
`(log L)^25 ≥ 200C(u+1)/δ`: cambia la raíz, no el nivel.

## 2. Obstrucciones (PROBADO, compiladas)

Las cuatro son puntuales: valen en cada `L`, para **cualquier** real `s`, sin usar la definición de `senders`.
Archivo `_gate39/Obst39.lean`, `namespace Gate39`.

- **(O1) `obst_many_regular`.** Si `0 < L`, `0 < log L`, `0 ≤ C'`, `C·L·log L ≤ s·(log L)^27` y
  `s·(C'·log L) ≤ ε·L`, entonces `C·C' ≤ ε·(log L)^25`.
  Con `C ≥ 16A`, `C' = u+1`, `ε = δ/200`: `(log L)^25 ≥ 3200·A·(u+1)/δ`. **Con el 27 fijo no hay `senders` que
  dé un umbral logarítmico en `(u+1)/δ`.**
- **(O1') `obst_cutoff`.** Con el corte `w ≥ 0` libre en lugar de `(log L)^27`: `C·C'·(log L)² ≤ ε·w`.
  Sola no obstruye: `w` sólo tiene techos lineales en `L` (`σ_w·L ≥ 64w`, Part009:1756 y 1775–1789;
  `σ_f·L ≥ w+1`, Part012:961). Dice cuánto hay que subir el corte: `w ≥ 200C(u+1)(log L)²/δ`.
- **(O3) `obst_count`.** Si `0 ≤ s, k, C', log L`, `k·(1+tol A L) ≤ s²` y `s·(C'·log L) ≤ ε·L`, entonces
  `k·tol A L·(C'·log L)² ≤ (ε·L)²`. Con `k > A·L/2` (lo da `budget_strict`): `(log(A·L))^80/(log L)² ≥
  2·10⁴·A²(u+1)²/δ²`, o sea `(log L)^{39} ≳ 141·A·(u+1)/δ`. **No depende del 27 ni de `many_regular`.**
- **(O2) `tilt_needs` y (O2') `obst_tilt`.** La conclusión de `tilt_window` en `L` fuerza `6·tol A L ≤ η·s`
  (testigo `h = s/2 + 3·tol`), y junto con `sender_log_small`: `6·tol A L·C'·log L ≤ η·ε·L`, o sea
  `(log L)^{79} ≳ 1200·A·(u+1)/(ηδ)`. Más débil que (O3) en `(u+1)/δ`, pero muestra que `tilt_window` y
  `pattern_uniform` tiran de `senders` en sentidos opuestos.
- **`moment_ceiling`** (auxiliar): de `moment_ratio`, `k ≥ (A/2)L` y `width ≤ W` sale `s·L·(log L)^8 ≤ 8W²`.

**Lema de obstrucción (enunciado para el repo).** Sea `tol A L = A·L/(log(A·L))^80` como en Part003:619. Para toda
función `s : ℝ → ℝ≥0` y todo corte `w`, si en un `L > 1` valen a la vez la conclusión de `count_tolerance`
para algún `k ≥ A·L/2` y la de `sender_log_small` con `C' = u+1`, `ε = δ/200`, entonces
`(log(A·L))^80 ≥ 2·10⁴·A²·((u+1)/δ)²·(log L)²`. En particular el umbral en `L` es al menos
`exp(c·((u+1)/δ)^{1/39})`: polinomial en `(u+1)/δ` adentro de la exponencial, igual nivel (`exp₄` en `n`) que hoy.

Alcance: son obstrucciones a **reelegir parámetros conservando los enunciados** de `sender_log_small`,
`many_regular`, `count_tolerance` y `tilt_window`. No dicen que no exista otra prueba de esos pasos.

## 3. Respuesta a «cambiar `senders` o el 27»

- Cambiar `senders` solo: **REFUTADO** por (O1). Ganancia máxima: raíz 23 → 25.
- Cambiar `senders` y el 27 (corte `w` libre): **REFUTADO** por (O3). Ganancia máxima: raíz 23 → 39. Además
  habría que tocar todo lo que nombra `(log L)^27`: `innerRadius` (Part009:1756), `near_uniform`, `mid_uniform`
  y el lema de Part008:2048, Part009:637–653, Part010:1409, Part012:782–795, 961, 1073–1076, 1440, Part013:951.
- Un `senders` que dé dependencia logarítmica tendría que ser `L/S(L)` con `S` superpolilogarítmica (por ejemplo
  `exp(√log L)`), y (O3) pide entonces `tol ≲ L/S²`: **hay que cambiar el 80 de `tol`** y, por `moment_ratio`,
  conviene revisar también el 8 de `width`. `tol` entra en Part007:1040–1471 (tamaño de `Pos n` y grados dentro
  de `tol`): no leí si el banco entrega una tolerancia más fina que `L/(log L)^80`. **ABIERTO.**

## Qué queda probado
- (O1), (O1'), (O2), (O2'), (O3) y `moment_ceiling`: compilan (Lean 4.36.0 del proyecto, `propext`,
  `Classical.choice`, `Quot.sound`). Son álgebra de desigualdades: lo que prueban es el enunciado puntual.
- La tabla de §1 como **lectura** de enunciados (un agente). El origen de 24, 23 y 27.
- La frase de 16 §3 sobre `senders`, ahora con lema.

## Qué no
- Que no haya otra forma de probar `pattern_uniform` (otra cuenta de patrones que no sea `d^n` con `d ≤ L^{u+1}`).
- Si `tol` puede achicarse: no leí Part007 ni de dónde sale el 80. **ABIERTO.**
- Reescalar toda la familia `Scale` (`log L` → una `ℓ(L)` más grande en `raw`, `tol`, `width`, corte): bajaría a
  la vez `tilt_window`, `prior_density` y `pattern_uniform`, pero toca cientos de líneas y no lo estudié. **ABIERTO.**
  No encontré este intento en `review/enjambre/` (búsqueda de texto; no revisé `documentos/`).
- Las constantes numéricas de §2 (3200, 141, 1200) son cuentas a mano sobre los lemas; no están en Lean.
- No leí los cuerpos de `matrix`, `variance_small` ni `budget_strict` completos: sólo sus enunciados.
- Sin cómputo: no hay script.

## Primer paso que falla o falta
Al mover `senders` hacia abajo, lo primero que se rompe es `many_regular` (en `C·L/(log L)^26`); liberado el 27,
lo siguiente es `count_tolerance` (`k(1+tol) ≤ senders²`, en `≈ A·L/(log L)^40`). Lo que falta es saber si
`tol` admite un exponente mayor o una forma no polilogarítmica.

## Siguiente paso concreto
1. Leer Part007:1040–1100 y 1390–1471: de dónde sale `|card (Pos n) − A·L| ≤ tol A L` y si vale con
   `L/exp(√log L)` en lugar de `L/(log L)^80`.
2. Si vale: escribir variantes locales de `count_tolerance`, `tilt_window`, `sender_log_small` y `many_regular`
   con `S(L)` y `w(L)` libres y sus umbrales explícitos (mismo estilo que `_gate19/TiltB.lean`).
3. Corregir la lista de cuellos: `pattern_uniform` no es independiente de `tilt_window`; los dos cuelgan del par
   (`senders`, `tol`). No edité nada: el encargo lo prohíbe.

ESTADO: REFUTADO — con `tol` (el 80) fijo, ninguna elección de `senders` ni del 27 da un umbral logarítmico en `(u+1)/δ`: obstrucción compilada (`count_tolerance` + `sender_log_small` dan raíz 39 como mucho); queda abierto cambiar `tol`.
