# Encargo 34 · Gate del informe 04 (tamaños, `Tiny`, Part028–030, factorial)

24/12/2026. Sesión única, sin subagentes, 45 minutos. **Gate de un agente** (Fable 5.2), de otro modelo que el autor
de 04. Lean leído en `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura, sin recompilar). Las líneas son
`PartNNN:línea`. No repito la refutación de la l. 103 de 04 (informe 16).

## Veredicto por punto

| Punto de 04 | Veredicto | En una línea |
|---|---|---|
| §1 `divisor = exp₂(Θ(C³log⁴C))`, `b ≥ exp(Θ(C³log⁴C))` | **no se pudo decidir** | La estructura y la aritmética pasan; el insumo `log d_q ≍ q³ log C` y `Q ≍ C log C` no está citado a una línea y no lo pude rehacer. |
| §2 umbral `Tiny`: `L ≥ H^{2048}` | **pasa como cota inferior, con tres correcciones** | Los nueve exponentes de la tabla coinciden con el Lean. `W` no es constante, `cycles_error` es `H^{1778}` y no `H^{356}`, y el `Θ` por arriba depende del tamaño de `b`, sin leer. |
| §3 Part028–030 sin umbrales mayores que `exp₃` | **pasa**, con una salvedad | Los 112 renglones con `∀ᶠ`/`eventually` caen en los tramos citados. Hay `Tiny` fuera del tramo en Part030:702–709. |
| §5 «el factorial no es necesario» | **no se pudo decidir** | El lema local de borrado exacto cierra en papel. El encaje cambia tres datos de la prueba (`n`, `|I|`, interfaz de `layout_fits`) y no está verificado. |

Ningún punto falla. Dos pasan con correcciones y dos quedan sin decidir.

## Qué queda probado (rehecho desde el Lean)

### Punto 1 — estructura PROBADA, tamaño PARCIAL

Leído:
- `fixedUnit d = ∏ i : T, (2·d (some i))!` (Part034:481) y `divisor d = fixedUnit (splice d 1)` (Part035:1775). El
  producto recorre `T = FixedKind Q`; la escala binaria (`none` exterior) no entra. Coincide con 04.
- `FixedKind Q` es `Option` de los primos `3 ≤ q ≤ Q` (Part035:1754–1757, `choose_fixed`), con `Q = 2·radius A d₁ + 1`.
- `b ≥ d_i` para todo tipo fijo: `hdom` en `large_binary` (Part035:1795–1796). Coincide.
- La aritmética: si `log d_q ≍ q³ log C` y `Q ≍ C log C`, entonces `log max d = Θ(C³ log⁴ C)` y
  `log log D = log max d + O(log log max d)`. Pasa.

No decidido:
- **`log d_q ≍ q³ log C` no tiene línea citada en 04.** Lo que encontré: `d_q` sale de un `.exists` sobre
  `scale_ok_eventually ∧ eventual_fixed_bound` (Part035:1733–1734); la condición es `PrefixOK` (Part033:386),
  `∃ d', 2^{d'} ≤ h ∧ 10·M(C_q)·(B+1)·(1−eps C_q)^{d'} ≤ σ/128`, con `C_q = entropyConstant q = 64q³` (Part034:220).
  Da `log d_q ≍ log(M·B/σ)/eps(C_q)`. Para llegar a `q³ log C` hace falta `eps(C) ≍ 1/C`, `M(C)` polinomial y
  `1/σ = C^{O(1)}`. No leí las definiciones de `eps` ni de `M`, ni la prueba de `eventual_fixed_test` (Part034:100).
- `Q ≍ C log C` pide `A ≍ C` y `log d₁ ≍ log C`; `d₁` es el umbral de `packet_scale` (Part033:482), sin leer.
- Es el tamaño **mínimo admisible** (04 lo dice en su notación): el Lean toma un testigo de un filtro, no el mínimo.

### Punto 2 — exponentes PROBADOS (cuenta), con correcciones

Rehechos desde las definiciones, con `τ` fijo y `h = H(L)`:

| Cantidad | Definición leída | Tamaño | ¿Coincide con 04? |
|---|---|---|---|
| `J = blocks A (Z·H·(W+1))` | Part029:699 y 702 | `H·(W+1)/τ` | sí, si `W = O(1)` (ver abajo) |
| `1/ε`, `ε = θ/(1000J)` | Part028:1758 | `J` | sí |
| `1/rate`, `rate = θ/(1000JH)` | Part028:1755 | `JH` | sí |
| `tagFactor = 2H²(H+1)(100/ε)²` | Part029:789 | `H³J²` | sí |
| `Q = H + ⌈8(H+H³)·b·ε⁻¹⌉` | Part029:752 | `H⁶J³` | sí |
| `R = 2(⌈(log L)²/rate⌉+1)` | Part029:531 | `JH(log L)²` | sí |
| `Y = R·J` | Part029:660 | `J²H(log L)²` | sí |
| `E = ⌈K + H·Y⌉`, `K = 2H/β+√H` | Part029:534, 661 | `J²H²(log L)²` | sí |
| `F = 100(4EQY + HY + 10)` | Part029:537, 662 | `J⁷H⁹(log L)⁴` | sí |

Con `J ~ H` queda `F ~ H¹⁶(log L)⁴`, y `3F ≤ k^{1/128}` (Part029:610) da `L ≥ H^{2048}(log L)^{512}`. La segunda,
`Q·Y + 2 ≤ k^{1/128}`, da `H^{1536}`. **La tabla de 04 es correcta bajo su convención.** Las líneas citadas son
exactas salvo `J`, que 04 pone en 699 (`denominator`) y está en 702 (`blocks`).

Correcciones:
1. **`W` no es una constante.** En la instancia, `W = loss ρ (B − log u) (2b)` (Part035:1884–1886 con Part029:452), de
   tamaño `≍ b·log(2/ρ) − log u`, donde `b = b(L)` es la escala binaria. Entonces `J ≍ H·b/τ`, no `H`. El umbral real
   es `L ≥ H^{2048}·b^{896}`, y como `b⁶ ≤ H` queda entre `H^{2048}` y `H^{2198}`. Además `−log u` trae `(log L)^M`
   (`cut 2 τ exp(−(log L)^M) …`, Part035:1850): otro factor polilogarítmico. 04 descartó «factores polinomiales en
   `W`» como si `W` fuera un parámetro. No cambia la altura.
2. **`cycles_error` no es `H^{356}`.** La condición (Part028:1719–1729) es `10(1+F+H+C)(JH)² ≤ k^{9/800}`, y el `f` de
   la instancia es el banco `F` (Part028:1988, vía Part029:674). Da `H^{20·800/9} ≈ H^{1778}`. 04 omitió `F`. Sigue por
   debajo de 2048: el máximo no cambia.
3. **El `Θ` es sólo cota inferior verificada.** `n ≥ exp₃(Θ(C³log⁴C))` por abajo sale de `H ≥ D`. Por arriba hace
   falta `log b = O(log D)`, y `b` lo fija `choose_binary` (Part035:1833–1860) con el umbral de
   `eventual_binary_bound` (Part034:316) y de `large_binary`. Ninguno de los dos informes lo leyó.

Las demás condiciones que 04 lista como chicas las rehice y lo son: `cycles_small` con `z = 8J/θ` da `H^{100}`;
`message_bound` da `(H log L)^{100}`; `probability_budget` (Part030:581) pide `log D' ≤ k^{1/3}` con
`log D' ~ H²/ε`, o sea `H⁹` aproximadamente; `control_power` (Part028:1653) pide `k ≥ 128^{128}`, absoluto.

Alcance: el caso `τ = (log log n)^{−b'}` no se rehízo (04 tampoco: lo declara PARCIAL).

### Punto 3 — PROBADO por conteo, con una salvedad

```
cd ~/howe82/Conjectures/Erdos/P82
for f in Part028 Part029 Part030; do
  grep -n -E '∀ᶠ|[Ee]ventually|∃ᶠ|[Ff]requently' $f.lean | awk -F: '{print $1}' | tr '\n' ' '; echo; done
```

| Archivo | Renglones | Primero–último | Tramo de 04 |
|---|---|---|---|
| Part028 | 33 | 1508–2131 | 1507–2137 |
| Part029 | 31 | 430–869 | 430–890 |
| Part030 | 48 | 61–643 | 61–660 |

No hay `∃ᶠ`, `IsLittleO` ni `IsBigO` propios fuera de esos tramos. Son 29 declaraciones con `∀ᶠ`: 14 en Part028, 6 en
Part029 y 9 en Part030. Leí los enunciados de las 29 y las pruebas de las que fijan exponentes. Todas tienen la forma
que dice 04.

Salvedades:
- `Tiny`/`Small` son un `∀ᶠ` por definición (Part028:1507) y aparecen **fuera del tramo** en Part030:702–709
  (`densityCap_tiny`). No fija umbral propio: lo consume `pretrial_eventually`, ya contado.
- Los lemas de Part028–030 son paramétricos en `H`, `τ`, `W` y `D`. «Ningún umbral mayor que `exp₃`» sólo tiene
  sentido con la instancia de Part035:1870–1960, que está fuera de los tres archivos. Con ella vale lo del punto 2.

### Punto 4 — lema local PROBADO en papel; la afirmación, PARCIAL

Leí `Pruned`, `exists_pruned`, `Cut`, `families`, `miss`, `stuck`, `stuck_cut`, `stuck_bound`,
`success_or_small_or_stuck` y `survivor_bound` (Part027:546–935) y seguí los cuatro pasos de 04.

- **Paso 1 (el control exacto da el corto): cierra.** El evento de un corte en `T₀` es la unión disjunta, sobre las
  etiquetas de `T∖T₀`, de cortes en `T`; `controlled` (Part027:551) es lineal en `P(V_k)`, así que se suma. Pide
  `|S| ≥ p`, que vale por `|S| ≥ d ≥ p` (`priority_bounds`, Part034:699).
- **Paso 2: cierra.** `exists_pruned` (Part027:559) es para una familia `V` cualquiera, con la clausura `hdel`.
- **Paso 3: cierra.** `stuck_cut` (Part027:715) es monotonía en `S` y no depende de `Λ`. En `stuck_bound`, `hz` usa
  `miss` con `U = S`, y `|S| ∈ Λ`. Tras un corte exacto, `|S∖T| = d+(m−2)p`; el caso `m = 1` cae en la base trivial.
  La independencia (`cylinder_probability`) no cambia.
- **Paso 4: cierra.** En `success_or_small_or_stuck` (Part027:865) el `S` sale de negar `miss`, así que `|S| ∈ Λ`.

Lo que no pude decidir es el **encaje**, y ahí 04 afirma más de lo que muestra:
1. El Lean usa `n = ⌈d/p⌉` rondas (`deletion_depth`, Part035:78–82), no `n = ⌈32(A log(2d+1)+2)⌉`. Con el `n` del Lean,
   `|Λ| ≈ √(d/2)` y `log mcm(Λ)` puede valer `√d·log d`: no se gana ningún nivel. **El ahorro depende de cambiar
   `n`**, no sólo de borrar exacto. Que alcance `32(A+2) ≤ n` está en la conclusión de `deletion_depth`, pero no
   seguí dónde se consume.
2. `|I|` pasa de `2d` a `d+(n−1)p`. Tres lemas toman `Fintype.card I = 2*d` como **igualdad** en la hipótesis
   (Part035:144, 160 y 181). 04 dice que sólo se usa como cota superior o positividad; no lo verifiqué.
3. `layout_fits` (Part034:503) recibe `d ≤ card ≤ 2d`; habría que reenunciarlo con `card ∈ Λ_i` y llevar esa
   pertenencia desde `success` hasta `J (some i) l`. No está escrito.

La cuenta de tamaño, dados `n_i = O(C log d_i)` y los insumos del punto 1, es correcta:
`Σ_q C·q⁶·log²C ≍ C·Q⁷·log²C/log Q = Θ(C⁸ log⁸ C)`. Hereda la salvedad del punto 1.

## Qué no

- **PARCIAL:** `log d_q ≍ q³ log C` y `Q ≍ C log C` (punto 1). Plausibles por `entropyConstant q = 64q³`; sin rehacer.
- **ABIERTO:** el tamaño de `b` por arriba (punto 2, corrección 3).
- **PARCIAL:** el encaje del borrado exacto (punto 4, ítems 1 a 3). Sin Lean.
- No hice controles numéricos: no hacían falta para lo decidido.

## Primer paso que falla o falta

No falla ninguno. El primero que **falta** es la fuente de `log d_q ≍ q³ log C` (§1 de 04, l. 38): de ella cuelgan el
`C³log⁴C` de los puntos 1 y 2 y el `C⁸log⁸C` del 4. En el punto 4, falta además mostrar que el cambio de `n` es
admisible aguas abajo.

## Siguiente paso concreto

1. Leer `eps`, `M` y `eventual_fixed_test` (Part033:240–290, Part034:100) y escribir `d_q` mínimo con su línea.
2. Corregir en 04: `W ≍ b` (umbral `H^{2048}b^{896}`), `cycles_error ≈ H^{1778}`, y `J` en Part029:702.
3. Para el factorial: seguir `hI : card I = 2*d` en Part035:144–212 y el uso de `32(A+2) ≤ M`. Si los dos aguantan,
   el lema se puede formalizar como recorte local, igual que 02 y 03.

## Qué leí y qué doy por bueno

- **Leído:** 04 entero; Part028:1495–2137; Part029:335–350 y 425–900; Part030:40–135, 160–215, 296–330 y 380–720;
  Part034:470–535 y 690–712; Part035:78–82, 140–146, 443–460 y 1700–1960; Part027:546–570 y 618–940; Part033:240–290
  y 386–395; Part034:232–335.
- **Dado por bueno, sin leer:** `eps`, `M`, `packet_scale`, `eventual_fixed_test`, `eventual_binary_bound` y el uso de
  `card I = 2d` en `select_packet`.

ESTADO: PARCIAL — ningún punto falla: 2 y 3 pasan con correcciones menores (`W ≍ b`, `cycles_error ≈ H^{1778}`), y 1 y 4 quedan sin decidir por el insumo `log d_q ≍ q³ log C` sin fuente y por el encaje del borrado exacto, que además exige cambiar `n`.
