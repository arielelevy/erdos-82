# Encargo 161 · Mapa de `Part031.lean`

Fuente: `~/howe82/Conjectures/Erdos/P82/Part031.lean`, 2175 líneas, leído entero. Tiene 108 teoremas y 43
definiciones, `abbrev` y `structure`; ningún `sorry` ni axioma propio (`grep`). De la sesión anterior no quedó archivo: esto se
hizo de nuevo. Las líneas sin archivo son de Part031. Lo de otras partes se leyó sólo en los tramos citados.

Notación del archivo: `k = |X|` originales, `N = T·J` remitentes, `J` bloques, `T` ciclos, `H = |Z|` tamaño del
grupo de cada remitente. **`L` es `log n` salvo donde se aclara.** El parámetro `l` es la tasa del potencial.

## 1. Qué hace

1. Es la contabilidad entera (no asintótica) que iguala grados. Cada remitente `s` agrega `H` vértices, y la fila
   `r s i` dice cuántos vecinos tiene que tener en ese grupo el original `i`.
2. Los originales se parten en `J` bloques. En los bloques ajenos la fila es la aleatoria. En el bloque «dueño» la fila
   se elige con una deriva `±a` contra el error acumulado, y se redondea a enteros con suma prescrita.
3. El potencial `Σ cosh(l·e_i)` prueba que, con probabilidad `≥ 1 − ε − 13/1000`, el error final es
   `≤ log(2000k)/l`. Los últimos ciclos de cada bloque (la cola) lo llevan a **cero exacto**, de a 1 por fila.
4. También construye la matriz simétrica de aristas entre grupos (el `Plan`): entera, de diagonal nula, con filas
   prescritas y a distancia `≤ 73` del promedio. Y codifica en un mensaje finito lo que hay que saber de antemano.
5. Aparte, al principio: colisiones de paquetes, prefijos con etiquetas en sus reservas (`PoolPrefix`) y la oferta de
   una pasada (`MatrixPass.available`), que se usan recién en Part032 y Part035.

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 72 | `Packet.bundle_excluded` | Si cada punto y cada coincidencia pesan `≤ b`, la tupla no es inyectiva o toca `V` con probabilidad `≤ m(m+\|V\|)b`, con `m` su largo. |
| 147 | `PoolPrefix` | Los primeros `n` grupos usan sus reservas, son inyectivos y evitan lo ya usado (`Safe`, 142). |
| 197 | `MatrixPass.available` | De un `Packet.Pass` con masa `η ≤ γ^(n\|J\|)` y fallo `≤ η/2` sale una ley que cumple el evento, con densidad `≤ C`, `C ≥ 2/η`. Aquí `J` es el índice de paquetes. |
| 254 | `round_sum` | Reales de suma entera se redondean a enteros con la misma suma y error `< 1`. |
| 353 | `tail_correction` | Un vector entero de suma 0 y entradas `≤ \|t\|` es suma de `\|t\|` filas de suma 0 con entradas en `{−1,0,1}`. |
| 471 | `shares` | Reparte entre los turnos de un dueño lo que le falta a su bloque; error `≤ E/turnos + 1` (490). |
| 548 | `phi` | Potencial `Σ_i cosh(l·e_i)`. |
| 591 | `owner_bound` | Un turno del dueño: `phi' ≤ (1+(lH)²−la)·phi + la·\|ι\|`. |
| 640 | `outsideEvent_bound` | Un turno ajeno, en media: `phi' ≤ (1+(lH)²+lδ)·phi`. |
| 923 | `Input.correct` | Si el error final es `≤ B` y la cola tiene `≥ 2B+1` turnos, hay filas de sumas exactas, a `≤ 2a+4` de la media, que cierran en 0. |
| 1040 | `cycles` | Con `U ≤ m·L/6` (aquí `L = la`), el potencial baja de `b·e^U` a `≤ 13b`. |
| 1154 | `Input.budget` | Junta lo anterior: potencial esperado `≤ 13·\|ι\|` al final. |
| 1213 | `joint_rows` | Markov sobre todos los bloques a la vez: todos cierran con probabilidad `≥ 1 − ε − 13/1000`. |
| 1357 | `assemble` | Pega los bloques en una sola matriz `r` con sumas, grados y ventana `4δ`. |
| 1550 | `symmetric_counts` | Hay matriz entera simétrica, de diagonal 0 y filas `C_i`, con entradas a `≤ 73` de `p`, si `ΣC_i` es par y `\|C_i − p(n−1)\| ≤ n`. |
| 1593 | `make_plan` | Lo anterior produce un `Plan`, si se cumplen las ventanas numéricas. |
| 1766 | `recover_message` | El mensaje de sumas por bloque se recupera de su código en `Fin(Hk+1)`. |
| 1921 | `planned` | El plan existe para las bases que se anuncian. |
| 2013 | `graph_schedule` | Versión en el grafo de `joint_rows`. |
| 2116 | `GoodOriginal.schedule` | **Resultado de salida:** con originales buenos, `Scheduled` vale con probabilidad `≥ 1 − N·C·H·η − 13/1000`. |

## 3. Constantes y parámetros

El archivo **no elige** `J, H, T, l, a, δ, U, R`: son hipótesis. Fija sólo constantes absolutas:

| Valor | Línea | Origen |
|---|---|---|
| `1/6`, `1/3`, `2L·b`, `13` | 978, 993, 1040, 1154 | Contracción de un ciclo; exige `J((lH)²+lδ) ≤ la/6` (1158) y `lH ≤ 1`. `13 = 1 + 12`. |
| `1000`, `2000`, `13/1000` | 1213–1229 | Markov con umbral `1000k`; `2000 = 2·1000` por `cosh x ≥ e^{\|x\|}/2`. |
| `2·log(2000k)/l + 1` | 1218 | Largo pedido a la cola. |
| `2a+3`, `2a+4` | 746, 923 | Desvío de la fila del dueño. Se pide `2a+4 ≤ 4δ_plan` (1359). |
| `9`, `27`, `72`, `73` | 1452, 1460, 1525, 1550 | Redondeo de la matriz, triángulos para anular la diagonal, y parte entera de `p`. |
| `N ≥ 3`, `73 ≤ δH`, `3 ≤ δ`, `H²/(2P)+1 ≤ δH` | 1593–1601 | Condiciones del `Plan`. |

Valores que reciben después (leídos en la fuente), con `θ = ρ/100`:
`l = θ/(1000JH)` y `δ = θH/(1000J)` (Part028:1755 y 1758, Part035:1382–1383); `a = θH/8` (Part035:1382);
`T = ⌈k^{99/100}/(JH)⌉` (Part028:1670); `U = C·k^{31/32}` (Part028:1673); cola
`R = 2(⌈(log L)²/l⌉+1)` (Part029:531); `J = ⌈4(A+1)r⌉` (Part029:702), con `r = 4096·τ⁻¹·H(w+1)` en el camino
explícito (Part030:380).

## 4. `∀ᶠ`

**Ninguno**, ni `Eventually` ni `atTop` (`grep` = 0). Coincide con los encargos 30, 31 y 104. Los umbrales que
hacen valer las hipótesis de este archivo están en Part028 (`ready_eventually`, `cycles_error`, `message_bound`)
y Part029 (`scheduled_eventually`, `tail_rows`).

## 5. Dependencias

**Usa** (import directo: Part030, que trae las demás):
- Part000: `Law`, `mean`, `prob`, `marginal`, `resample_one`. Part015: `prob_exists_le`.
- Part016: `Plan` (737), `tails`, `prior`, `round_matrix` (515), `count`, `internal_twice`. Part017: `mark`, `records`.
- Part027: `Law.bundling`. Part028: `small_potential` (407), `GoodOriginal`, `GoodScores`, `Linked`,
  `recorded_mean`, `GoodOriginal.specifications` (925).
- Part030: `Packet.Pass`, `visitOn`, `passed`, `admissibleOn`.

**Lo usan** (`grep` en Part032–036):
- `GoodOriginal.schedule` → Part035:1050 (`trial_of_schedule`) y 1420 (`Cyclic.schedule`).
- `planned` y `assemble` → Part032:174 y 179 (`Schedule.profile`), que arma el `Profile`.
- `MatrixPass.available` → Part035:1235; `extend_pool` → Part035:1232; `PoolPrefix` → Part032 y Part035.
- `encode` y `recover_message` → Part032:159, 172, 241, 320; `bundle_excluded` → Part032:550.
- Sin uso encontrado: `message_count` (456; Part030:146 rehace la cuenta) y `Schedule.schedule` (1256;
  `graph_schedule` llama directo a `joint_rows`).

## 6. Dónde se pierde

1. **`η ≤ γ^(n·|J|)`, `C ≥ 2/η` (210–211).** Es la única pérdida exponencial grande que el archivo pide: `n` marcas por
   `|J|` paquetes en el exponente. Part035:1014 la recibe como densidad `C ≤ 2L'`, donde `L'` es el presupuesto
   de repetición: `exp(τ·log n/4096)` en Part030:316 y 346.
2. **Mensaje `(1+Hk)^{N·J}` (456, 1761).** `log = N·J·log(1+Hk)`, con `N·J ≈ k^{99/100}·J/H`. Tiene que ser
   `≤ L/Z` (Part028:2102). Según el encargo 29 pide `L ≥ H^{100}`, salvo potencias de `log L`: umbral `exp₃`.
3. **Cola `2·log(2000k)/l + 1` (1218).** Con `l = θ/(1000JH)` son `≈ 2000·JH·log(2000k)/θ` ciclos. El banco crece como
   `R²`: `f = 100(4EQY + HY + 10)` con `Y = RJ` y `E ≈ K + HY` (Part029:534, 537, 657–663). Entra en
   `cycles_error`, donde el encargo 29 lee `f ~ H^{16}` y umbral `L ≥ H^{1778}`. El encargo 34 (l. 55)
   da además `3f ≤ k^{1/128}` (Part029:610), o sea `L ≥ H^{2048}(log L)^{512}`: es el umbral mayor de esta rama y sale de esta cola.
4. **`(lH)²` por turno (555, 591, 608).** Se acota cada incremento por su máximo `H`, no por su varianza. Eso
   obliga a `l ≲ θ/(JH)`.
5. **`e^{lU}` inicial (667, 1040).** No cuesta: se paga con `T·la/6 ≥ lU`, lineal en `U`.
6. No hay factoriales ni potencias altas de logaritmo. El `log(2000k)` es el único logaritmo propio.

Ninguna de estas pérdidas llega a `exp₄`, según los umbrales que leyeron 28, 29 y 45. Los cuellos en `exp₄` están en otras partes.

## 7. Tres cambios baratos

**(a) Subir la tasa `l`. PROBADO el paso algebraico; el resto, PARCIAL.** Para todo `0 < θ ≤ 1`, `J ≥ 1`, `H ≥ 1`, la
hipótesis de contracción (1158) y `lH ≤ 1` valen con `l = θ/(51JH)` en lugar de `θ/(1000JH)`, sin tocar `a` ni `δ`. La cota
sale de `J·l·H² ≤ θH(1/48 − 1/1000)`, es decir `l ≤ θ/(50,43·JH)`. La cola se acorta unas 19 veces y el banco, que va como `R²`,
unas 380. Con `a = θH`, la contracción sola vale con `l = θ/(7JH)`. `assemble` lo admitiría (`2θH+4 ≤ 4θH`), pero
Part028:1793 prueba la ventana sólo para `a = θH/8` y habría que rehacerla. Son mejoras de **constante**: no cambian
exponentes. Pero la constante entra a la potencia 128 en `3f ≤ k^{1/128}`, así que ese umbral baja por un factor `≈ 380^{128}`. Con el mismo
espíritu, `tailCycles` (Part029:531) usa `(log L)²` donde esta parte pide `2·log(2000k) = O(log L)`: cambiarlo
llevaría `(log L)^{512}` a `(log L)^{256}`. Esto último es cuenta en papel.

**(b) No tirar un factor `J²` en la cota del reparto. PARCIAL.** Las hipótesis `hs` (1743) y `hnum` (1930)
piden `(b·e + N·f)/T + 1 ≤ b` y `d + g + (b·e + N·f)/T + 1 ≤ N`, con `b ≈ k/J`, `N = TJ`, `e ≈ U + f_banco` y
`f = HU`. Alcanza, salvo constantes, con `kU ≤ T²J²`, `k·f_banco ≤ T²J²`, `T ≥ C'·HU`, `T ≥ C'·(U + f_banco)/θ` y
`H(H + f_banco) ≤ N`. En cambio Part028:1903–1945 (`local_window`) usa `b ≤ k` y `N ≥ T`, y exige
`10k(1 + f_banco + H + U) ≤ T²`. Además, `cycles_error` multiplica `f_banco` y `U` en vez de tratarlos por separado. Con
`T = k^{99/100}/(JH)`, y si `J ~ H` y `f_banco ~ H^{16}` (encargo 29):
- `kU ≤ T²J²` pide `k^{9/800} ≥ C'·H²`, o sea `L ≳ H^{178}`;
- `T ≥ C'·HU` pide `k^{17/800} ≥ C'·JH²`, o sea `L ≳ H^{142}`;
- los términos del banco no llevan `U` y piden `L ≳ H^{19}` como mucho.

El umbral bajaría de `H^{1778}` a cerca de `H^{178}`. **No baja el máximo:** queda `3f ≤ k^{1/128}`, con
`H^{2048}`, que (b) no toca. Ambos son `exp₃`. No está escrito en Lean, y `sender_error` (Part030:770) usa la forma actual.

**(c) Varianza en lugar de máximo en `outsideEvent_scalar` (608). ABIERTO.** Si la fila ajena tuviera varianza
`≤ C'·H` (condicional al pasado), el término `(lH)²` pasaría a `C''·l²H`. Alcanzaría `l ~ θ/J` siempre que
`l ≤ 1/H`: la cola perdería un factor `H` y el banco `H²`, y
`3f ≤ k^{1/128}` pasaría de `H^{2048}` a `H^{1792}`. Falta la hipótesis: los paquetes de `Law.bundling` son
independientes entre sí, pero dentro de un paquete no hay independencia, y la fila también varía con la especificación. No verifiqué el
tamaño de los paquetes ni esa segunda varianza. Sin eso no hay mejora.

Lo que descarté: codificar el mensaje sólo en su ventana `±HU`. Cambia `log(Hk)` por `log(HU)`, con
`U = Ck^{31/32}`, y el logaritmo queda del mismo orden.

### Control de (a)

Compilado aparte con el Lean y la Mathlib de `~/howe82`, sin escribir ahí: `rc = 0`, sólo un aviso por una variable sin usar.

```lean
import Mathlib
-- contracción con rate θ/(51JH), mismo a = θH/8 y misma tolerancia
example {θ J H : ℝ} (hθ : 0 < θ) (ht : θ ≤ 1) (hJ : 1 ≤ J) (hH : 1 ≤ H) :
    (θ/(51*J*H)) * H ≤ 1 ∧
    J * (((θ/(51*J*H)) * H)^2 + (θ/(51*J*H)) * ((θ/(1000*J)) * H))
      ≤ ((θ/(51*J*H)) * (θ*H/8))/6 := by
  have hj : 0 < J := by linarith
  have hh : 0 < H := by linarith
  constructor
  · field_simp; linarith
  · field_simp; nlinarith [sq_nonneg θ]
-- con a = θH: rate θ/(7JH)
example {θ J H : ℝ} (hθ : 0 < θ) (ht : θ ≤ 1) (hJ : 1 ≤ J) (hH : 1 ≤ H) :
    J * (((θ/(7*J*H)) * H)^2 + (θ/(7*J*H)) * ((θ/(1000*J)) * H))
      ≤ ((θ/(7*J*H)) * (θ*H))/6 := by
  have hj : 0 < J := by linarith
  have hh : 0 < H := by linarith
  field_simp; nlinarith [sq_nonneg θ]
```

## Qué queda probado

- PROBADO (control en Lean, arriba): la contracción con `l = θ/(51JH)`, y con `a = θH` para `l = θ/(7JH)`.
- Por `grep`: 0 apariciones de `∀ᶠ`, y los usos listados en §5.

## Qué no

- El mapa es lectura de un agente, sin gate. No recompilé Part031.
- Los exponentes `H^{100}`, `H^{1778}`, `H^{2048}` y `f ~ H^{16}` son de los encargos 29 y 34: los doy por buenos.
- Los exponentes de (b) son cuenta en papel. Nada de §7 mejora la altura `exp₄` ni da una tasa nueva.

## Primer paso que falta

Para (b): reescribir `local_window` (Part028) con `b ≤ k/J + 1` y `N = TJ`, y separar `f_banco` de `U` en `cycles_error`.

## Siguiente paso concreto

No atacar la tasa por este archivo: sus pérdidas son `exp₃` o menores. Si se bajan los cuellos `exp₄`, conviene empezar por (a), que
es un cambio de constante en Part028:1755 y toca el umbral mayor de la rama. Después, (b), que toca Part028 y Part030, y decidir (c).

ESTADO: PARCIAL — mapa de lectura: archivo leído entero, 20 entradas en la tabla principal (17 teoremas y 3 definiciones) sobre 108 teoremas y 43 definiciones; 0 `∀ᶠ`, y ninguna mejora de §7 baja la altura del umbral.
