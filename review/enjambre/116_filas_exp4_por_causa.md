# 116 · Las filas en `exp₄`, agrupadas por causa

Encargo 116, tandas 5 a 8 del enjambre, 24/12/2026, objetivo `17442acd`. Un agente (Fable 5.2), sin gate.
Fuentes: tablas `20_…` a `33_…` de `review/enjambre/` y el Lean de `~/howe82` (existe; sólo lectura).
La sesión se cortó una vez por límite de uso; este informe junta las dos mitades.

## Resultado

- **Filas en `exp₄` por cuenta propia: 16**, en Part008, Part009, Part013 y Part014. Los dos lectores (a y b) de cada
  rango coinciden en las 16.
- **Causas: tres primitivos, que son los tres cuellos del informe 16. No hay un cuarto.** Contado por parámetro son
  cuatro grupos, porque `tilt_window` se llama con dos parámetros de altura 2 distintos (`η` y `ρ`).
- **Aguas arriba hay un solo origen: la profundidad de `choose_depth` (Part008:417–421).** Los cuatro parámetros
  heredan su altura 2 de `m`, `g` y `2^{d+1}`, que son los tres `2^{j+1}` con `j` de `choose_depth`. Un solo cambio
  ahí bajaría las 16 filas a la vez. Es lo que dice haber hecho el informe 40 (compila según su autor; el efecto
  sobre las alturas es lectura, y su gate 169 no terminó). Etiqueta acá: **PARCIAL**.
- Cambiando sólo en el punto de uso, en cambio, **ningún cambio único las baja**: son cuatro llamadas con cuatro
  argumentos, y `Post.parameters` (Part014:1526) pertenece a los cuatro grupos.

Las alturas de los parámetros (`1/η`, `1/ρ`, `2^{d+1}/δ`, `(u+1)/δ` de altura 2 en `C`) **no las rehíce**: las tomo
del informe 16 y de su gate 48. Todo lo de abajo está condicionado a eso y a los recortes 02 y 03.

## Qué queda probado

Etiqueta de toda la sección: **PARCIAL** (lectura de un agente; la cadena de llamadas está cotejada contra el Lean,
las alturas no).

### Las 16 filas

Números de línea como en las tablas. En el Lean los tres primitivos empiezan una línea antes (`theorem` en
Part008:945, 1032 y 1339); las tablas citan la línea siguiente.

| # | Fila | Tablas | Grupo |
|---|---|---|---|
| 1 | Part008:946 `sender_log_small` | 22, 23 | S |
| 2 | Part008:1033 `tilt_window` | 22, 23 | T (primitivo de Tη y Tρ) |
| 3 | Part008:1340 `pattern_uniform` | 22, 23 | S |
| 4 | Part008:1356 `restoration_uniform` | 22, 23 | S |
| 5 | Part009:653 `total_uniform` | 22, 23 | S |
| 6 | Part009:1834 `parameter_window` | 22, 23 | Tη |
| 7 | Part009:1890 `uniform` | 22, 23 | Tη y S |
| 8 | Part009:1904 `choose`, segundo filtro | 22, 23 | Tη y S |
| 9 | Part013:22 `Post.envelope` | 24, 25 | Tρ |
| 10 | Part013:236 `prior_density` | 24, 25 | P |
| 11 | Part013:249 `prior_depth` | 24, 25 | P |
| 12 | Part013:266 `prior_moment` | 24, 25 | P |
| 13 | Part013:274 `prior_cost` | 24, 25 | P |
| 14 | Part013:399 `eventually_row_bound` | 24, 25 | P (dos llamadas) |
| 15 | Part013:414 `eventually_prior_bound` | 24, 25 | P |
| 16 | Part014:1526 `Post.parameters` | 26, 27 | Tη, Tρ, S y P |

Reparto: 3 filas sólo de `tilt_window` (2, 6, 9), 4 sólo de `sender_log_small` (1, 3, 4, 5), 6 sólo de
`prior_density` (10–15), 2 compartidas entre Tη y S (7, 8) y 1 de los cuatro (16). `3 + 4 + 6 + 2 + 1 = 16`.

Fuera de las 16, y por qué:

- **Part003:995 `log_power_large`**: es el transportador de T y P. El lector b (21) la cuenta en `exp₄`; el lector a
  (20) la deja «paramétrica». No es una causa: recibe el argumento de altura 2 desde Part008:1037 y Part013:238.
  **`sender_log_small` no pasa por él**: pide `log L ≥ max(2C/ε, 1)` directamente (Part008:948).
- **Part001:1371 `SampleConstruction`**: SIN DECIDIR en 20 y 21; «al menos `exp₄`» por heredar de la fila 16 vía
  Part017:544. No tiene causa propia leída.
- **Part014:1200, 1865, 1931, 1933 y Part015:1540**: «Howe `≤ exp₄`» en 27, sólo en el camino sin el recorte 03.
  Su causa es otra (`1/ξ` que crece en cada extracción) y con 03 salen del camino. El informe 45 las deja sin decidir.
- Tablas 28 a 33 (Part028–031, 034–036): cero filas en `exp₄`. La 28 y la 30 tienen 10 filas cada una SIN DECIDIR;
  sus lectores b (29 y 31) las deciden en `≤ exp₃`. Esa diferencia no la resolví.

### Los grupos, con su definición de origen

Leído por mí en el Lean, línea por línea:

**T · `tilt_window A η`** — Part008:1032–1037. Filtro: `log_power_large 56 (6*A/η)`, que por Part003:994–998 es
`log L ≥ max(6A/η, 1)`. El 56 es `80 − 24`: `tol A L = A·L/(log(A·L))^80` (Part003:619) contra
`senders L = 2·⌈raw L 24 / 2⌉₊` (Part003:622), con `raw L p = L/(log L)^p` (Part003:616).

- **Tη** — 5 filas (2, 6, 7, 8, 16). El parámetro sale de `choose_width`, Part009:1799–1802:
  `T := 2δ/α`, `y := δ/(200(exp T + g))`, `σ := y²/(8A)`, `η := y/(4A)`. Se pasa en Part009:1845
  (`tilt_window hA hη`), sube por `parameter_window` (1843), `uniform` (1891, 1894) y `choose` (1907), y entra a
  `Post.parameters` como `hw` (Part014:1543, 1546).
- **Tρ** — 3 filas (2, 9, 16). El parámetro `ρ` sale de `Tilt.eventually_sampling` (Part014:1544), se pasa a
  `envelope hA hρ ξ` (Part014:1546) y de ahí a `CBS.tilt_window hA hρ` (Part013:28).
- Las otras dos llamadas (Part008:1054, con `η` y `1/2`) no llegan a `exp₄` según las tablas 22 y 23.

**S · `sender_log_small C ε`** — Part008:945–948. Filtro: `log L ≥ max(2*C/ε, 1)`. La prueba usa
`2C/ε ≤ (log L)^23` (línea 952); el 23 es `24 − 1`, otra vez el exponente de `senders`.
7 filas (1, 3, 4, 5, 7, 8, 16). Única llamada: `pattern_uniform`, Part008:1343, con `ε = δ/200`; `C = v = u+1` lo pone
`choose` en Part009:1907 (`uniform … (u+1) N`). Cadena: `restoration_uniform` (Part008:1361) → `total_uniform`
(Part009:655) → `uniform` (1894) → `choose` (1907) → `hw` en Part014:1546. `δ` y `u` salen de `ScaleCB.choose`
(Part014:1541).

**P · `prior_density hδ d a`** — Part013:235–238. Filtro: `log_power_large 4 (8*2^(d+1)*a/δ)`, o sea
`log L ≥ max(8·2^{d+1}·a/δ, 1)`. El 4 es el de la hipótesis `K ≤ exp(a*L/(log L)^4)` (línea 236), la escala del banco.
7 filas (10–16). `d` sale de `Ent.choose_depth` (Part008:417), llamado en `prior_depth` (Part013:253) con `δ/4`.
Cadena: `prior_depth` (256) → `prior_moment` (269) → `prior_cost` (278) → `eventually_prior_bound` (415); y
`prior_depth` → `eventually_row_bound` (401, con `ξ/25`). Tres instancias en `Post.parameters`: Part014:1540
(`m`, con `ξ/8`), 1542 (`g`, con `δ`) y 1547 (`eventually_prior_bound`, con `δ`).

### Cuántos grupos

Tres primitivos, **los mismos tres cuellos del informe 16** (`tilt_window`, `prior_density`, `pattern_uniform` vía
`sender_log_small`). Ninguna de las 16 filas queda sin atribuir a uno de ellos, y ninguna tabla trae una fila en
`exp₄` con otra causa en el camino con 02 y 03. Por parámetro son cuatro: `η`, `ρ`, `2^{d+1}/δ` y `(u+1)/δ`.

## Un solo cambio, ¿las baja a todas?

### Sí, si se cambia el origen común: `choose_depth` (PARCIAL)

Los cuatro parámetros no son independientes. Cadena de definiciones, con lo que leí yo en el Lean marcado «L» y lo
que tomo de 16 y 48 marcado «16»:

| Cantidad | Definición | Dónde | De quién hereda la altura 2 |
|---|---|---|---|
| `j` | `j > log(4D/ε)/(l/(100C))` | Part008:417–421 (L) | `1/l`, de altura 1 (16) |
| `m`, `g`, `2^{d+1}` | `2^{j+1}`, con `ε = ξ'/100`, `δ/100` y `δ/4` | Part013:253 y 401–402; Part014:1540, 1542 (L) | `j` |
| `1/δ` | `δ = ξ'/100/(m+1)` | Part009:1134–1136 (L), llamada 1905 | `m` |
| `(u+1)/δ` | `u` de `choose_budget`, altura 1 (16) | Part009:1906–1907 (L) | `1/δ`, o sea `m` |
| `e^T` | con 02, `(1+4000A/δ)^{40000}` (16; no leí `Sparse02`) | Part009:1799 (L) | `1/δ`, o sea `m` |
| `1/η` | `800A(e^T+g)/δ` | Part009:1800–1802 (L) | `m` y `g` |
| `1/ρ` | polinomial en `M`, `1/ξ'` y `1/η₀`, con `η₀ = σ_w = y²/(8A)` (16) | Part012:1155–1160 → `eventual_suite` → `far_global_cost` (L hasta ahí; la fórmula, 16) | `1/η₀`, o sea `m` y `g` |

Entonces los cuatro grupos tienen una sola raíz: **`2^{j+1}` con `j ≍ (C_GGMT/l)·log(D/ε)`**. Con 02 aplicado,
`e^T` deja de ser una causa aparte (sin 02 es de altura 3 y da `exp₅`; tablas 22 y 16).

El informe 40 afirma que alcanza `d ≍ H·log(D/(lδ))`, lo que deja `2^{d+1}` polinomial en `D/(lδ)`, y que con eso
`prior_density`, `pattern_uniform` y las dos llamadas a `tilt_window` bajan juntos a `exp₃` (su tabla, líneas
97–104). Eso es exactamente «un solo cambio que baja a todas». No lo verifiqué: no leí `Prior40` ni lo compilé, y su
gate (169) estaba recién arrancado. La parte que sí cotejé es que los cuatro argumentos dependen de `m`, `g` y
`2^{d+1}` como dice la tabla de arriba.

Salvedad: con ese cambio las filas no bajarían más que a `exp₃` mientras `1/l` y `1/ξ` sigan de altura 1; 40 dice
bajar también eso (`Todo40`), 65 dice que dentro de la arquitectura `1/ξ ≥ exp(c·H·D)`. No concilié esos dos informes.

### No, si se cambia en el punto de uso

| Grupo | Qué habría que tocar | Estado según otros informes (no verificado acá) |
|---|---|---|
| P | el 4 de la escala del banco | 40: cambiar la potencia de `log L` no baja la altura. |
| S | `senders` o el 23 | 39: REFUTADO con `tol` fijo; queda abierto cambiar `tol`. 51: la altura es exacta en `C/δ`. |
| Tη, Tρ | la ventana `tol/senders` (el 56) | 60: toda ventana con `W/senders` polilogarítmico fuerza `exp₄`. 61: `gA²/δ` no se puede quitar de `1/η`. |

Los tres filtros tienen la misma forma, `(log L)^p ≥ x` con `p = 56, 23, 4` y `x` de altura 2; la raíz `p`-ésima no
cambia la altura. Los exponentes salen de `raw L p = L/(log L)^p` (Part003:616) y de la escala del banco. Pasar a
ahorros de potencia quitaría una exponencial, pero 39 y 60 indican que no es libre. **ABIERTO**, y ya no es la vía
más corta si vale lo de 40.

## Qué no

- No rehíce ninguna altura de parámetro: dependen de 16 y 48 (un agente, lectura no ciega).
- De `Tilt.eventually_sampling` (Part012:1155) leí sólo el enunciado y sus filtros; que su umbral propio quede en
  `exp₃` lo tomo de las tablas 24 y 25. El primer filtro de `ScaleCB.choose` (`hb`) no lo leí.
- No resolví la diferencia entre lectores en Part028–031 (10 + 10 filas SIN DECIDIR en a, decididas en b).
- No compilé nada ni corrí cómputo.

## Primer paso que falla o falta

Para `ESTADO: PROBADO` falta rehacer acá las alturas. El primer eslabón sin leer por mí es la fórmula de `ρ` en
`far_global_cost` (Part012:1070; la tomo de 16 y de la tabla 25), y después `e^T` con 02 (`Sparse02`).

## Siguiente paso concreto

1. Cerrar el gate 169 del recorte de 40: es el único cambio que bajaría las 16 filas juntas.
2. Rehacer las tablas 22 a 27 sobre `Prior40`, fila por fila, para ver si alguna de las 16 queda en `exp₄` por otro
   camino (candidato: `e^T` si 02 no está aplicado en esa variante).
3. Conciliar 40 (`Todo40`, `1/ξ` polinomial) con 65 (`1/ξ ≥ exp(c·H·D)` dentro de la arquitectura).

ESTADO: PARCIAL — 16 filas en `exp₄`, todas de los tres cuellos del informe 16 (cuatro llamadas) y ninguna de otra causa; los cuatro argumentos heredan su altura de un solo origen, `2^{j+1}` de `choose_depth` (Part008:417), así que un cambio ahí las bajaría a todas, pero eso descansa en el informe 40, sin gate, y en alturas de 16 y 48 que no rehíce.
