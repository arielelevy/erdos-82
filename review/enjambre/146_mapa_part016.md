# 146 · Mapa de `Part016.lean`

Fuente: `~/howe82/Conjectures/Erdos/P82/Part016.lean` (existe; 2242 líneas; 110 `theorem`, 80 `def`/`abbrev`/`structure`).
Sólo lectura, sin recompilar. Autor: un agente (Fable 5.2), sin gate.

**Alcance de la lectura.** Leí los **enunciados** de los 110 teoremas y las 80 definiciones (barrido del archivo
entero con las líneas de táctica filtradas). Pruebas leídas completas: `Replay.play`, `pass_step`, `deviation`,
`crossing_bound`, `bank_exists`, y los tramos de `advance`/`online` donde aparecen las constantes. El resto de las
pruebas **no** se leyó línea por línea: lo que digo de ellas sale del enunciado.

## 1. Qué hace el archivo

Es la **caja de herramientas determinista del ensamblado final**: no tiene probabilidad, ni asintótica, ni ningún `∀ᶠ`.
(a) Un *controlador/replay* abstracto (`Controller`, `Replay.play`) que arma una familia `w : Fin N → Z → V` de `N`
grupos de vértices, uno por paso, mientras un test «pasa». (b) Una *contabilidad entera* (`Update.after`, `Plan`) que
fija cuántas aristas debe haber entre cada par de grupos para que todos los vértices de los `B` grupos «bulk» tengan
grado exacto `D` y los de la cola `N−B` queden a distancia `≤ K + (N−B)|Z|`. (c) Un *banco/gadget* (`Control.Bank`,
`bank_exists`) de `2m` posiciones con tres variantes cada una que repara ese error residual de la cola, y
`Control.finish`/`Plan.finish`, que devuelven un conjunto `S` con `Regular G S` y
`|S| = |X| + N·|Z| + 2m`. (d) Un lema de *balance en línea* (`Packet.online`) con discrepancia por columna
`≤ 2|ι|/β + √|ι|`.

## 2. Definiciones y lemas principales (leídos en la fuente)

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 10, 19 | `Path82.Controller`, `trace` | Máquina con `start/emit/advance`; `trace m ω n` es el estado tras `n` pasos (o `none` si un `emit` falló). |
| 2 | 66, 82 | `Passes`, `fails_iff` | `Passes B`: ningún par `i<j` con `i<B` dispara el test; `fails_iff`: existe par que falla ⟺ `¬Passes`. |
| 3 | 104, 142 | `Update.Replay`, `Replay.play` | Si la máquina pasa, el invariante `R 0` vale, y hay paso «bulk» (`i<B`, vía `emit`) y paso «tail» (`i≥B`, libre) que preservan `R` bajo `valid`, entonces `∃ w, R N w`. |
| 4 | 187–237 | `Event`, `left`, `right`, `delta`, `after` | Evento `(s,k) ∈ Fin B × Fin P` ↦ triángulo `s < s+1+k < s+2P−k`; `after c q t` suma a la tabla `c` `+z` en el lado opuesto y `−z` en los dos lados que tocan `s`, para los `s<t`. |
| 5 | 315, 335 | `deviation`, `crossing_bound` | Si `0 ≤ q ≤ a` entonces `|after − c| ≤ a`; con `|c−μ| ≤ a` da `|after − μ| ≤ 2a` (cada par está en a lo sumo un evento que sube y uno que baja: `raises_unique`/`lowers_unique`, l. 217/223). |
| 6 | 378 | `row` | Suma de la fila `i` de `after` = suma de fila de `c` menos `2·Σ_k q(i,k)` si `i<B` e `i<t` (pide `B+2P ≤ N`). |
| 7 | 408–472 | `part`, `spread`, `spread_sum`, `spread_error` | Reparto entero de `a` en `n` partes por pisos: suma exacta `a`, cada parte a `<1` de `a/n`. |
| 8 | 515 | `round_matrix` | Dados márgenes enteros `r`, `c` con igual suma, hay matriz entera con esos márgenes y cada entrada a `≤ 3` del valor de producto `r_i/|Y| + c_j/|X| − Σr/(|X||Y|)`. |
| 9 | 638 | `prescribe` | Con `δ ≥ 3`, `K+|Z| ≤ δ|Y|`, pasado `K`-cercano a su media, columnas `c_y` a `≤ 2δ|Z|` de `μ|Z|`: hay `A : Z→Y→ℤ` con filas que completan `D`, columnas `c`, y `|A−μ| ≤ 4δ`. |
| 10 | 672 | `tail_error` | En la cola: `|past z + extra z − D| ≤ K + L` si `extra ∈ [0,L]` y el resto `R ∈ [0, L|Z|]`. |
| 11 | 737 | `structure Plan N B P Z` | Tabla simétrica `c`, `base`, grados objetivo `D`, parámetros `μ, δ, K` y siete desigualdades (ver §3). |
| 12 | 767, 783, 792 | `Plan.table`, `table_bound`, `table_interval` | `table e = after c (pieces P e) B`; `|table − μ|Z|| ≤ 2δ|Z|` y `0 ≤ table ≤ |Z|²` si `e` son conteos de aristas internas (`EdgeCounts`, l. 757: `0 ≤ e_s ≤ |Z|²/2`). |
| 13 | 809, 856 | `Plan.bulk`, `Plan.tail` | Bulk: existe la «orden» `A z j` hacia los grupos futuros con grado exacto `D s` y `|A−μ| ≤ 4δ`. Tail: `|v z + d z − D s| ≤ K + (N−B)|Z|`. |
| 14 | 1021, 1052 | `Control.routes`, `activate` | Dado `d : T→ℤ` con `|d_t| ≤ E` y suma par, hay variantes `w` en las ranuras `T×Bool×Fin E` con efecto total 0 y efecto neto `−d_t` por tipo. |
| 15 | 1099, 1106 | `Crossing`, `crossing_exists` | Matriz 0/1 simétrica sobre un bloque de tamaño `b` con todas las filas de suma `b − g`, para todo `g ≤ b` (circulante). |
| 16 | 1129, 1171 | `expand`, `expand_total` | Grafo sobre `Bool×Bool×Block` (4 copias) cuya suma de fila es `2|Block| − g + localAdjustment`. |
| 17 | 1306, 1375 | `structure Bank`, `bank_exists` | Si `4·|T|·E + 1 ≤ b` y `g ≤ b`, existe un banco con `2m = 4b` posiciones que, para toda inmersión balanceada `Z ↪ T` y demandas `l_z` con `|l_z − m| ≤ E` y suma par, elige variantes que dan `l_z` a cada `z` y grado `m` dentro del banco. |
| 18 | 1456, 1508 | `Control.finish_in`, `finish` | Con el banco inducido en `G` (`hg`), los `Y` vistos enteros o nada (`full`), los `Z` de la cola vistos por `word`, `D` par y `|deg z + m − D| ≤ E`: hay `S ⊆ W` regular con `|S| = |Y|+|Z|+2m`. |
| 19 | 1636, 1729, 1790 | `Plan.Done`, `run`, `degrees` | Invariante por grupo; si `R` se puede extender (`Extends`, l. 1720) cumpliendo conteos pedidos a `≤ 4δ` de `μ` y `Close K`, se llega a `N` grupos con grado exacto `D s` en el bulk y error `≤ K + (N−B)|Z|` en la cola. |
| 20 | 1813–1881 | `feasible`, `command`, `request`, `accepted`, `ready.bound`, `ready.advance` | La orden se elige por `Classical.epsilon` y depende sólo del pasado (`command_eq`); `ready` se propaga si el grupo nuevo es `accepted`. |
| 21 | 1957, 1967 | `Placed`, `Plan.finish` | Junta todo: con `Done` en todos los grupos, banco colocado, `D` par, `p.D = D` en bulk y `D − m` en cola, y `K + (N−B)|Z| ≤ E`: hay `S ⊆ W` regular con `|S| = |X| + N|Z| + 2m`. |
| 22 | 2033, 2094 | `Packet.Realizes`, `directional` | `Realizes β P`: para todo `S` de densidad en `[β,1−β]` hay `w` binario con `P w`, misma suma y pérdida lineal `≤ (β/2)‖b‖₁`. `directional`: ganancia `≥ (β/4)·√energy(a)`. |
| 23 | 2143, 2147, 2183 | `budget`, `advance`, `online` | Si cada paso es `Realizes β`, hay elecciones binarias con sumas `u_i` y, por columna, `|Σ_i (w_ij − t_ij)| ≤ 2|ι|/β + √|ι|`. |

(Son 23 filas porque agrupé; los «principales» para un grep son `Plan.finish`, `Packet.online`, `bank_exists`,
`Replay.play`, `round_matrix`.)

## 3. Constantes y parámetros (leídos en la fuente)

- **Triángulos:** `left = s+1+k`, `right = s+2P−k` (l. 190, 193); se pide `B + 2P ≤ N` (l. 202, 744).
- **`Plan` (l. 744–754):** `groups: B+2P ≤ N`; `pos: 0<P`; `margin: 3 ≤ δ`; `lower: 2δ ≤ μ`;
  `upper: μ+2δ ≤ |Z|`; `slack: K + |Z| ≤ δ·(N−B)`; `small: (|Z|²/2)/P + 1 ≤ δ·|Z|`;
  `window: |c_ij − μ|Z|| ≤ δ|Z|`.
- **Errores acumulados:** `2a` (l. 339), `2δ|Z|` (l. 785), `≤ 3` en `round_matrix` (l. 519), `4δ` en
  `prescribe`/`bulk`/`Extends` (l. 647, 816, 1722), `<1` en `spread_error` (l. 473).
- **`EdgeCounts`:** `e_s ≤ |Z|²/2` (l. 758, 1568).
- **Cola:** error `K + (N−B)·|Z|` (l. 861, 1760, 1797); `Plan.finish` pide `K + (N−B)|Z| ≤ E` (l. 1978).
- **Banco:** `4·|T|·E + 1 ≤ b`, `g ≤ b` (l. 1376); tamaño `|P| = 2m` con `m = 2b` (l. 1309, 1377); el bloque es
  `Tile = Option(Bool × T×Bool×Fin E) ⊕ Fin n` con `n = b − (4|T|E+1)` (l. 1378), `Posn = Bool×Bool×Tile` (l. 1125);
  3 variantes por posición (`Variant = Option Bool`, l. 903), o sea `12b` vértices del host para el banco.
- **Tamaño final:** `|S| = |X| + N·|Z| + 2m` (l. 1981).
- **`Packet`:** pérdida `β/2` (l. 2037), ganancia `β/4` (l. 2098), `budget = 2|ι|/β + √|ι|` (l. 2144); `centeredL1`
  con factor 2 (l. 2069).
- Opciones de compilación: `maxHeartbeats 4000000`, `maxRecDepth 8000` en cada declaración (no son matemáticas).

## 4. `∀ᶠ`

**Ninguno.** `grep -nE "∀ᶠ|atTop|Filter|Real\.(exp|log)|factorial"` sobre el archivo: cero apariciones. Todo el
archivo es finito y exacto; no aporta umbrales a la cuenta `exp₄`/`exp₇`.

## 5. Dependencias

- **Hacia atrás:** `import Conjectures.Erdos.P82.Part015` (l. 1) solamente. De archivos anteriores vi usado
  `Regular` (`Part000.lean:42`), en l. 1439, 1469, 1520, 1981. No verifiqué identificador por identificador que no
  use nada más de Part001–015; por los enunciados, el resto es Mathlib.
- **Hacia adelante** (`grep` en `Part0*.lean`):
  - `Packet.online`: `Part017.lean:90`. `Realizes`: Part017 (2), Part030 (6).
  - `Replay.play`: `Part017.lean:331`. `Replay`: Part017, 030, 032, 034, 035. `Controller`: Part017, 030, 035.
  - `Plan.finish`: `Part017.lean:287`. `Plan.ready.bound`: `Part017.lean:335`. `Extends`/`accepted`: Part017.
  - `bank_exists`: `Part029.lean:1971`, con `T = U × Q`, `hb: 4·E·|Q|·|U| + 1 ≤ b` y `g = |U|/2·|Z|`.
  - `round_matrix`: `Part031.lean:1531` (directo). `Plan` como tipo: Part017, 030, 031 (`choosePlan`, l. 1789), 032, 035
    (l. 1466: `P = DirectScale.triangles (ρ/100)`). `Placed`: Part029, 032, 035, 036.
  - `Plan.run`/`Plan.degrees` (l. 1729, 1790): **no encontré uso** fuera del archivo (los `.run` de Part031 son otra
    estructura, `Input.run`); Part017 usa la variante con `command`/`ready`. PARCIAL: grep por nombre, no por término elaborado.

## 6. Dónde se pierde cuantitativamente

No hay exponenciales, factoriales ni potencias de logaritmo en este archivo. Las pérdidas son polinomiales:

1. **Cola → banco, cuadrática** (l. 1978 + 1376). `E ≥ K + (N−B)|Z|` y `b ≥ 4|T|E + 1` con `|T| ≥ (N−B)|Z|`
   (la cola se sumerge en `T`, l. 1963). Luego `b ≳ 4((N−B)|Z|)²` y el banco ocupa `12b ≳ 48((N−B)|Z|)²` vértices
   del host **con adyacencias prescritas exactamente** (`hg`, l. 1971), de los que sólo `2m = 4b` entran en `S`.
   *Lectura mía, no leída acá:* el costo de encontrar ese grafo fijo de `12b` vértices inducido en `G` se paga en
   otro archivo (Part029, `TagPools`); si ese costo es exponencial en `b`, este cuadrado está en el exponente.
2. **Tamaño mínimo de la cola** (`slack`, l. 749): `N − B ≥ (K+|Z|)/δ`; y **número de triángulos** (`small`, l. 750):
   `P ≥ |Z|/(2δ − 2/|Z|)`, con `2P ≤ N − B`. Así `N−B ≳ max(|Z|/δ, (K+|Z|)/δ)` y el error de cola es
   `≳ |Z|²/δ`: de ahí `E ≳ |Z|²/δ` y `b ≳ |Z|⁴/δ²` (combinando con 1, con `μ, δ = Θ(|Z|)` como mucho por `upper`).
3. **`Packet.online`** (l. 2189): discrepancia por columna `2|ι|/β + √|ι|`, **lineal en `|ι|`** e independiente de
   `n`. Sale de acotar una coordenada por la norma ℓ² entera (l. 2235–2236) y de `H ≤ |ι|` por paso. Un balance en
   línea típico daría `~√|ι|/β` por coordenada.
4. Factores constantes: `2a`, `2δ`, `4δ`, `3` (§3). No cambian órdenes.

## 7. Cambios baratos posibles (PARCIAL los tres: propuestas sin escribir ni compilar)

1. **`Packet.online`, cota por coordenada.** La prueba controla `energy(err) ≤ budget²` y después usa
   `err_j² ≤ energy`. Si el consumidor (Part017:90) sólo necesita ℓ² o un promedio sobre columnas, exportar la cota
   de energía ahorra un factor `√|ι|` típico.
   **Comprobado después (leído, `Part017.lean:77–97`, `Update.balance`):** el consumidor usa la cota **por
   coordenada** con `ι = Z`: desvío de cada `z` respecto de la media `≤ Packet.budget Z β = 2|Z|/β + √|Z|`. Por la
   forma, eso es el `K` de `Close K` (lectura mía; no seguí la igualdad hasta `Plan.K`). Entonces mejorar `online` a
   `~√|Z|/β` **no cambia el orden** de nada en este archivo: `slack` ya suma `|Z|` a `K` (l. 749) y el error de cola
   `(N−B)|Z|` domina a `K`. Esta propuesta queda **de prioridad baja**: sólo gana el factor `1/β`.
2. **Error de cola `(N−B)|Z|`** (l. 859–861, 1776–1778). Se acota cada conteo `count G (w s u) (w j)` de un vértice de
   cola hacia otro grupo de cola por `|Z|` (cota trivial `count_bounds`). Si la selección garantizara esos conteos a
   `μ ± 4δ` (como ya se hace hacia el bulk), el error sería `K + (N−B)·4δ` en vez de `K + (N−B)|Z|`: baja `E`, y
   con ello `b` cuadráticamente. Costo: extender `Extends` a `j` de la cola; no es gratis en Part017/030.
3. **`bank_exists`, `4|T|E + 1 ≤ b`.** Cada tipo `t ∈ T` recibe `2E` ranuras (`Slot = T×Bool×Fin E`) y dos copias
   (`Bool` de `Block`), aunque `Balanced` sólo usa los `2g` tipos en la imagen de `Z ↪ T`. Si el banco se
   construyera sobre la imagen (o con `E` por tipo adaptado a la demanda real), `b` bajaría de `|T|·E` a `|Z_cola|·E`;
   en Part029:1971 `T = U × Q` y la cola usa una fracción. Ganancia: constante o un factor `|Q|`, según cuánto de
   `U×Q` se use; no lo verifiqué.

## Qué queda probado

- PROBADO (por lectura del enunciado Lean, compilado por terceros según la cabecera de `AGENTS.md`): los enunciados de §2
  tal como están transcritos; que el archivo no contiene `∀ᶠ` ni exponenciales (grep).

## Qué no

- No leí las pruebas completas de ~100 de los 110 lemas. No verifiqué las cuentas de §6.2 más allá de despejar las
  desigualdades de `Plan`. La afirmación «el banco se paga exponencialmente en otro archivo» es conjetura de lectura.
- No leí Part017/029/031 salvo las líneas de llamada.

## Primer paso que falla o falta

Saber con qué valores de `|Z|, δ, K, N−B, E, b` se instancia `Plan`/`Bank` (Part029:1960–1975, Part031:1789,
Part035:1466) para decidir si el cuadrado de §6.1 pesa en la tasa.

## Siguiente paso concreto

Leer `Part029.lean:1900–1980` (`TagPools`, elección de `b` y `E`) y `Part017.lean:80–100` (uso de `Packet.online`) y
anotar los tamaños reales; con eso se decide si las mejoras 1–2 de §7 mueven algún umbral.

## Script

```bash
cd ~/howe82/Conjectures/Erdos/P82/
grep -cE "^(theorem|lemma)" Part016.lean                      # 110
grep -cE "^(def|noncomputable def|abbrev|structure)" Part016.lean   # 80
grep -nE "∀ᶠ|atTop|Filter|Real\.(exp|log)|factorial" Part016.lean   # vacío
grep -nE "Plan\.finish|Packet\.online|bank_exists|\.play " Part01[7-9].lean Part0[23]*.lean
```

ESTADO: PARCIAL — mapa de lectura: enunciados de los 110 lemas y 80 definiciones del archivo cubiertos, pruebas completas leídas sólo en unas 8; sin `∀ᶠ`; la pérdida es polinomial (cola → banco cuadrático) y falta ver los tamaños con que se instancia.
