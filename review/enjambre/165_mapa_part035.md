# Encargo 165 · Mapa de `Part035.lean`

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes. **Sin gate.** La sesión anterior no dejó archivo: esto se hizo
entero en la segunda. Fuente: `~/howe82/Conjectures/Erdos/P82/Part035.lean` (2030 líneas, sólo lectura, nada
recompilado). «035:n» es la línea `n` de `Part035.lean`. `L = log n`, salvo donde se avisa.

**Cobertura:** leí las 2030 líneas. Hay 80 declaraciones: 63 teoremas, 12 `def`/`abbrev` y 5 estructuras. No hay
`sorry`. Abajo describo 20 y nombro las seis que nadie usa. De los demás archivos leí sólo lo que cito.

## Respuesta corta

- Es el archivo de **ensamblado** de la rama directa: convierte «cada lista se arma por separado» (`SingleLists`) en
  `Trials`. `Part036` sólo prueba `SingleLists 2` y cierra.
- **No contiene ningún cuello `exp₄`** (coincide con 32, 33 y 45). Su aporte es `exp₃`, por el tamaño de `H`, que
  incluye el producto de factoriales `divisor` (035:1775).
- El único cambio de acá que podría bajar una altura es sacar ese factorial (borrado exacto, 04 §5; el gate 34 lo dejó
  sin decidir). Los otros dos mejoran potencias o vuelven explícitas las escalas, sin bajar altura.

## 1. Qué hace, en cinco líneas

1. **Selección** (11–531): de un conjunto `P` de al menos `n^{1−τ/256}` vértices saca una ley sobre paquetes de largo
   entre `d` y `2d`, con filas y puntajes fijos y control de cortes de tamaño `p` (`select_direct`, `select_eligible`).
2. **Empaque** (533–671): junta un paquete por tipo (binario, sin etiqueta y uno por primo `3 ≤ q ≤ Q`) en una lista de
   largo `H` (`has_bundle`) y arma las leyes para todas las rondas (`assemble`, `encode`).
3. **Existencia** (673–1128): si la agenda sale con probabilidad al menos `1/2 − 0,013` y las fallas son raras, hay una
   corrida buena, o sea `Trial G W k` (`trial_of_laws` → `trial_of_engines` → `trial_of_schedule` → `Program.trial`).
4. **Verificación** (1130–1657): la agenda cíclica cumple las ventanas, y una corrida sin fallas da la evidencia
   `Prepared` que pide el paso 3 (`cyclic_prepared`, `Physical.trial`).
5. **Parámetros** (1658–2029): elige `Q`, los `d_q`, `b(L)`, `divisor` y `W`, obtiene `Pretrial` para `n` grande y
   concluye `trials_of_single : SingleLists d₀ → Trials`.

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 37 | `compression_margin` | Con `M ≥ 32(A+2)` rondas y masa `κ^N ≥ e^{−L/4}`, la mitad de la masa más las tres pérdidas (registros, conjuntos, colisiones) no supera `κ^N`. |
| 79 | `deletion_depth` | Con `M = ⌈d/p⌉`: si `M ≠ 0`, `d + Mp ≤ 2d + p`; y `32(A+2) ≤ M` si `A + 2 < d/(32p)`. |
| 113 | `PacketKit` | Estructura: ley de largos, de estados y de paquetes que cumple `OnePacket` (Part027:1952). |
| 157 | `packet_criterion` | Si vale el margen de compresión con `|I| = 2d`, existe un `PacketKit` de densidad `(2^N/(κ^N/2))/t·N^N`, con `N = 2d`. |
| 219 | `SelectionWindow` | Estructura con las seis desigualdades en `L` que pide la selección, uniformes en `N ≤ H`. |
| 291 | `selection_window` | Si `H`, `J`, `Q` son `Small` y `1/ε` es `Tiny`, la ventana vale para `L` grande. |
| 339 | `select_direct` | En la ventana, para `|X| ≤ ⌈AL⌉` y `|P|⁻¹ ≤ e^{−L/2}`, hay `PacketKit` con `κ = ε/100` y `δ = exp(−((A+4)log(2d+1)+10)L)`. |
| 484 | `select_eligible` | Lo mismo para todos los tipos de un `TypeChoice` elegible (`Kits`, 475). |
| 546 | `Spec.has_bundle` | De un `Kits` sale una ley de listas de largo `H`, tipadas, dentro de los fondos, con densidad `≤ 2·densityCap(H,ε)^H` y error `ε·H`. |
| 659 | `Physical.encode` | Si cada ronda y cada `x` tienen su ley local, hay una especificación común a las `T·J` rondas que no mira las coordenadas del bloque propio. |
| 764 | `trial_of_laws` | Si `|Q|·r < g(u − cost)` y toda corrida sin fallas está equipada, hay `Trial G W k`. |
| 996 | `trial_of_schedule` | Versión con la agenda por potencial: toma `Windows` (974) y presupuesto de replay `L` (acá `L` no es `log n`). |
| 1078 | `Program.trial` | Lo anterior para un `Program`, con riesgos `≤ 1/L⁵⁰` por vértice propio y por ronda previa. |
| 1549 | `cyclic_prepared` | Con la agenda cíclica, una corrida sin fallas y con listas `Sound` da `Prepared`. |
| 1593 | `Physical.trial` | De `Pretrial` y una especificación codificada que cumple `Offers` sale `Trial G W k`. |
| 1666 | `direct_for_types` | Para `n` grande, elegibilidad más `J, Q, R, T, E, f` con `SelectionWindow` y `Pretrial` para todo `W` rico de tamaño `n`. |
| 1750 | `choose_fixed` | Existen `Q`, `d_q` y cotas `t_q > 0` que cumplen `FixedOK`. |
| 1834 | `choose_binary` | Existe la escala binaria `b(L) = lengthScale D (τ) α₂`, con su prueba y su constante `K`. |
| 1873 | `choose_types` | Junta las dos en un `TypeChoice` elegible, con `H` y `b` `Small` y `W` `Tiny`. |
| 2019 | `trials_of_single` | `SingleLists d₀ → Trials` (definición de `SingleLists` en 1999). |

**Sin uso** (`grep` de la palabra en los 37 archivos): `selection_polynomial` (386), `packet_delta_inv` (431),
`select_untagged` (501), `select_tagged` (513), `choose_path` (841) y `divisor_eq` (1778). También `direct` (1960):
`trials_of_single` usa `direct_strong`.

## 3. Constantes y parámetros

| Línea | Constante o elección | Papel |
|---|---|---|
| 13, 194, 350 | `D = e^{L/16}`; presupuesto por ronda `≤ e^{−L/32}` | control de cortes; es el `n^{−1/16}` de `TestAt` (Part034:712) |
| 45, 350 | `δ = e^{−(A'+10)L}`, `A' = A log(2d+1)`; se debilita a `(A+4)log(2d+1)+10` | casa con `packetB` (422) |
| 41, 82 | `M ≥ 32(A'+2)`; `M = ⌈d/p⌉` | número de borrados |
| 42–44, 38 | `κ^N ≥ e^{−L/4}`, `N² ≤ e^{L/8}`, `|P|⁻¹ ≤ e^{−L/2}`, `L ≥ 40` | ventana |
| 351 | `κ = ε/100`; `t = κ/(N+1)` en el cuerpo | corte de masa |
| 279 | `400·M·ε⁻¹ ≤ L` | da `κ^N ≥ e^{−L/4}` |
| 388 | `2·densityCap^H ≤ e^{104y³}`, `tagFactor ≤ 20000y⁵` | sin uso |
| 410, 551 | `|P| ≥ n^{1−τ/256}` | tamaño de los fondos |
| 974–993 | `J((lH)²+lδ) ≤ la/6`, `l(u+2+2m) ≤ T·la/6`, colas `≥ 2log(2000|X|)/l+1` | potencial de la agenda (`l` es la tasa) |
| 1010–1022 | masa buena `≥ 1/2`, `C ≤ 2L`, pérdida `13/1000`, riesgo `1/L⁵⁰` | presupuesto de `trial_of_schedule` |
| 1527–1531 | `m = f/2`, `θ = ρ/100`, `a = θH/8`, `K = budget H (ρ/10)` | instancia cíclica |
| 1606–1607 | presupuesto `n^{τ/4096}`; `η = exp(−k^{1/3})` | instancia física |
| 1679 | `ε = tolerance(ρ/100) J = ρ/(10⁵J)` | error por bloque (Part028:1758) |
| 1754 | `Q = 2·radius(A,d₁)+1` | tope de los primos |
| 1775 | `divisor = ∏_i (2d_i)!`, sobre los tipos fijos | divisibilidad de largos (Part034:481) |
| 1848–1850 | `C = entropyConstant 2 = 512`; `b = lengthScale D τ α₂`; `t = cut 2 τ e^{−(log L)^M} …` | tipo binario |
| 1883–1886 | `W = loss ρ (B − log t) (2b)` | peso de los tipos |
| 2014, 2021 | constante de puntaje `C = 4` | sólo se pide `≥ 3` |

`J` no se define acá: `blockCount` (Part030:379) da `J = ⌈4(A+1)·(4096/τ)·H·(W+1)⌉`. El largo es
`H = (4b+2s)·divisor·b⁵`, con `s` el número de tipos fijos (Part029:342–345).

## 4. Los `∀ᶠ` (19 líneas, igual que `grep -c`)

Alturas en `n`, tomadas de 32 y 45, con escalas mínimas y **no rehechas por mí**.

| Línea | Variable | Condición | Altura |
|---|---|---|---|
| 233 | `L` | registros `(N+1)^k(k+1)^{Nj}q^N ≤ exp((A log(N+1)+1)L)` | `exp₃` |
| 262 | `L` | `2(log 2+(A log(N+1)+10)L) ≤ e^{L/32}` para `N ≤ L` | `≤ exp₂` |
| 293 | `L` | `SelectionWindow` | `exp₃` |
| 1672 | `L` | hipótesis `100 ≤ (ρ/100)H` | no es propio |
| 1673 | `n` | hipótesis `Eligible` | no es propio |
| 1674 | `n` | `Eligible`, `SelectionWindow` y `Pretrial` | `exp₃` según 45 (32 lo dejó sin decidir) |
| 1694 | `L` | `0 ≤ D L` | ninguno (vale siempre) |
| 1720 | `n` | `TestAt` para todo `0 < τ ≤ σ` (definición `FixedTest`) | `≤ exp₃` |
| 1746 | `n` | lo mismo para todos los tipos fijos | `≤ exp₃` |
| 1788 | `b` | `Parameters`, `ScaleOK` y `100 ≤ (ρ/100)·length` | escala, no `n` |
| 1795 | `b` | `d_i ≤ b` para todo `i` | escala, no `n` |
| 1830 | `n` | `t > 0`, `0 < τ ≤ σ` y `TestAt` binario | `≤ exp₂` |
| 1838 | `b` | hipótesis `P b` | no es propio |
| 1840 | `L` | `P (b L)` | `≤ exp₂` |
| 1844 | `L` | `0 < f L ≤ 1` | `≤ exp₂` |
| 1878 | `L` | `100 ≤ (ρ/100)·H L` | `≤ exp₂` |
| 1879 | `n` | `Eligible` | `exp₃` (incluye el costo lineal en `b` y `TestAt`) |
| 1935 | `n` | conclusión de `direct_strong` | como 1674 |
| 1965 | `n` | conclusión de `direct` | como 1674; sin uso |

En 1879 la altura es una cota: sale de los campos `TestAt` de los tipos fijos.

## 5. Dependencias

**Importa** `Part034`. Lo que usa, según `grep` de las definiciones:

- **027:** `OnePacket`, `budget`. **028:** `Tiny`, `Small`, `original`, `tolerance`, `Single`, `Encoded`, `draw_single`.
- **029–030:** `length`, `copies`, `loss`, `Choices`, `densityCap`, `tagFactor`, `Pretrial`, `pretrial_eventually`,
  `Controller.margin`, `Engine`.
- **031–032:** `GoodOriginal.schedule`, `Scheduled`, `Physical`, `Program`, `common_cost`, `uniform_priority_cost`.
- **033–034:** `packetB`, `priority`, `radius`, `lengthScale`, `cut`, `ScaleOK`, `TestAt`, `Eligible`, `raw_exists`,
  `Parameters`, `eventual_fixed_bound`, `eventual_binary_bound`. **016–017:** `Plan`, `Bank`, `cost`, `Trial`, `Trials`.

**Quién lo usa:** sólo `Part036`.

| De Part035 | Uso |
|---|---|
| `select_eligible` | Part036:240, en `single_lists` |
| `Spec.has_bundle` | Part036:244, en `single_lists` |
| `trials_of_single`, `SingleLists` | Part036:253 y 219 |
| `PoolPrefix.safe_tail`, `PoolPrefix.labels` | Part036:197 y 206 |

Cadena final: `single_lists` → `trials_of_single` → `direct_trials : Trials` → `target` (Part036:262).

## 6. Dónde se pierde

1. **`divisor = ∏(2d_i)!` (1775).** Entra en `H` como factor. Con `d_q = exp(poly C)`, `log H` es `exp(poly C)`. Es la
   única pérdida de este archivo que sube una altura, y fija su `exp₃`.
2. **`b ≥ max d_i` (1795–1796).** La escala binaria hereda la exponencial de los `d_q`, y `H ≥ b⁶`.
3. **Densidad (369, 1684, 1689).** `F = 2·densityCap(H,ε)^H`. Con la definición de Part030:693,
   `log F = log 2 + H[(H+1)(2+100/ε)+(H+1)²]`, y `100/ε = 10⁷J/ρ`. Queda `log F ≈ 10⁷·J·H²/ρ`: polinomial en `H`, pero
   exponencial como factor de densidad. Se exige `F ≤ n^{τ/4096}` (`ReplayBudget`, pedido en 1086).
4. **`−log(ε/100) ≤ 100/ε` (281–283).** Cambia un logaritmo por un lineal; `Part030:715` repite el mismo paso.
5. **Registros (24–34, 48–77).** El término `(N+1)^k`, con `k ≈ AL`, cuesta `exp(A log(N+1)·L)`. Se paga con
   `M ≥ 32(A log(2d+1)+2)` borrados, y de ahí salen `δ = n^{−O(A log d)}` y `radius ≍ A log d`.
6. **Mensajes (1088).** `(1+H·k)^{T·J·J} ≤ n^{τ/4096}`, con `N·|U| = T·J·J`: polinomial en `J`, con un factor `log k`.
7. **Unión sobre fallas (1018, 1022).** Riesgo `L⁻⁵⁰` con `L = n^{τ/4096}`, o sea `n^{−50τ/4096}`. Sólo cuesta en `τ`.
8. **Escalas por `.exists` (1734, 1753, 1847).** `d_q`, `d₁` y la escala binaria `D` no tienen cota en el término
   compilado. No es una pérdida de tamaño: es la falta de un número.

## 7. Tres cambios baratos

Ninguno está compilado por mí. Todos van como **PARCIAL**.

1. **Sacar el factorial (1775 y 79–98).** `divisor` sólo se usa por divisibilidad (`layout_fits`, Part034:519–524):
   hace falta que el largo de cada paquete fijo divida a `copies D b`.
   - Con `mcm` en vez de `(2d)!` se gana un factor `log d` en `log divisor` y ninguna altura (04 ya lo dice).
   - Con el borrado exacto de 04 §5 los largos posibles son pocos y el bloque bajaría a `exp₂`.
   - En este archivo habría que cambiar `M = ⌈d/p⌉` (79–82) por el mínimo que cumpla `32(A'+2) ≤ M`, y la hipótesis
     `|I| = 2d` (144, 160, 181). El gate 34 dejó ese encaje sin decidir: **no lo doy por bueno**.
2. **Densidad con `2b` y con logaritmo (279–288, 351, 369).** `select_direct` trabaja con `N = 2d ≤ 2b` y después sube a
   `densityCap H ε` (369). La cuenta de Part030:714 sin su paso `hl` da, para cada paquete,
   `log ≤ (N+1)(2+log(100/ε)) + (N+1)²`. Entonces alcanzaría
   `log F ≤ log 2 + H[(2b+1)(2+log(100/ε)) + (2b+1)²]`: lineal en `H` en vez de `≈ J·H²`. De paso, 279 pediría
   `4N·log(100/ε) ≤ L`.
   - Qué da: baja el grado en `H` de una condición. **No baja ninguna altura**: `control_sizes` (Part029:607) sigue
     pidiendo `k^{1/128}` por encima de un polinomio en `H`.
   - Qué falta: rehacer `Spec.margin`, `has_bundle` y `pretrial_eventually` con la cota nueva.
3. **Escalas explícitas (1734, 1753, 1847).** Reemplazar los `.exists` por escalas cerradas convierte las alturas en
   enunciados. No mejora ninguna cota, pero sin eso no hay tasa. El informe 55 declara haberlo compilado (`DenC.lean`:
   `D ≤ c·C^k`, sin número para `c` y `k`); no lo verifiqué ni vi un gate.

**Lo que no conviene tocar.** Las constantes 32 y 1/16 de 11–77 no mandan en `d₁`. `ScaleOK.count` pide
`A log(2d+1)+2 < d/(32p)`, y `ScaleOK.small` pide `radius ≤ (ρ/1000)·p`, con `p ≈ √(2d)`. La segunda es más fuerte por un
factor del orden de `1/ρ`. Bajar el 32 no mueve `d₁` ni `Q`.

## Qué queda probado

Nada nuevo: es un mapa. Leído en la fuente: los enunciados de §2, las constantes de §3, las 19 líneas de §4 y los usos
de §5.

## Qué no

- Las alturas de §4 son de 32 y 45, no mías.
- No comprobé que los cambios de §7 compilen, ni seguí los consumidores fuera de los nombrados.
- El `grep` de usos es por palabra. Para nombres repetidos (`trial`, `schedule`, `lower`, `encode`) resolví el espacio
  de nombres leyendo, no con Lean.

## Primer paso que falla o falta

Para bajar la altura de este bloque: decidir si `|I| = 2d` (144, 160, 181) se puede reemplazar por `|I| = d+(M−1)p`.
La conclusión de `packet_from_raw` usa `|I|` en la densidad y en las dos cotas de etiquetas.

## Siguiente paso concreto

Escribir en Lean `Raw.finish` (Part034:2090, que también pide `|I| = 2d`), `packet_from_raw` y `packet_criterion` con `|I| ≤ 2d` en lugar de la igualdad. Si pasa, el encaje que el
gate 34 dejó abierto se reduce al lema de borrado exacto de Part027. Para `tilt_window` y los otros cuellos `exp₄`, este
archivo no es el lugar.

ESTADO: PARCIAL — mapa de lectura: leí las 80 declaraciones (63 teoremas, 12 definiciones, 5 estructuras) y describo 20; ningún cuello `exp₄` acá, y su `exp₃` sale del factorial de `divisor` (035:1775).
