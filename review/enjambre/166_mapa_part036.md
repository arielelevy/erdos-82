# 166 · Mapa de `Part036.lean`

Autor: un agente (Fable 5.2), sin gate. Enjambre del 24/12, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/Part036.lean` (264 líneas), **leído entero**. De los archivos anteriores
leí sólo los enunciados que cito, con su línea; no sus pruebas. No se recompiló nada.

## 1. Qué hace el archivo

`Part036` es el archivo de cierre: no fija ningún parámetro ni prueba ninguna estimación asintótica propia.
Tiene cuatro secciones. (i) l. 3–106: sobre la estructura `Physical` (Part032:995) define la **etiqueta** `senderTag`
de un vértice del pool emisor de un paso `s` de la cola (los últimos `R·J` de `T·J` pasos) y prueba que es uniforme:
cada valor `q : Fin Q` tiene probabilidad exacta `1/Q`. (ii) l. 107–211: cotas de unión para colisiones y átomos
(`H²·n^{−(1−τ/256)}`, `H²/Q`). (iii) l. 212–255: `single_lists : SingleLists 2`, que arma para cada paso y cada
tupla `x` el dato `Physical.Local` pegando `select_eligible`, `Spec.has_bundle` (Part035) y `packet_offers` (Part034);
de ahí `direct_trials : Trials`. (iv) l. 257–264: `Bounty.target`, el teorema `F(n)/log n → ∞`, en una línea:
`Regular82.from_direct direct_trials` (Part027:7).

## 2. Declaraciones (las 24 del archivo; 22 `theorem`, 2 `def`)

Contexto de las secciones 1–2: `a : Physical G W n k H J Q R T E f ρ τ P`; `s : Fin (T*J)` es un paso;
«cola» = `(T−R)·J ≤ s`, «bulk» = `s < (T−R)·J`.

| l. | nombre | enunciado en una frase |
|---|---|---|
| 13 | `sender_bulk` | En el bulk, el pool emisor es el pool único `pools (.inr false)`. |
| 18 | `sender_tail` | En la cola, `y ∈ senderPool s` ⟺ `y` está en alguno de los `Q` pools etiquetados `(s,q)`. |
| 24 | `sender_nonempty` | `senderPool s` no es vacío. |
| 29 | `send_map` | La uniforme sobre `senderPool s`, empujada a `V`, es la ley `a.send s`. |
| 34 | `orig_map` | Lo mismo para `originalPool i` y `a.orig i`. **No se usa** (ver §5). |
| 39 | `senderTag` (def) | Etiqueta de `y` en el paso `s`: el `q` con `y ∈ pools (s,q)` (por `choose`), y `0` si no hay o si `s` está en el bulk. |
| 45 | `senderTag_mem` | En la cola, `y ∈ senderPool s` ⟹ `y` está en el pool de su etiqueta. |
| 53 | `senderTag_iff` | En la cola, `senderTag s y = q ⟺ y ∈ pools (s,q)` (usa que los pools del sampler son disjuntos). |
| 65 | `senderTag_prob` | En la cola, `P_{a.send s}(senderTag = q) = 1/Q` **exacto**, para todo `q : Fin Q`. |
| 83 | `tag` (def) | `senderTag` restringida al subtipo `senderPool s`. |
| 86 | `tag_prob` | Lo mismo que l. 65 con la uniforme sobre `senderPool s`. |
| 94 | `inPool` | Si `t : Z → senderPool s` tiene etiquetas inyectivas cuando `s` está en la cola, entonces `InPool a.pools s t` (Part031:92). |
| 116 | `clean_reference` | Para leyes `μ_i` con átomos `≤ m`: `P(¬clean S t) ≤ |I|·(|I|+|S|)·m` (colisión entre coordenadas o caer en `S`; cota de unión). |
| 144 | `original_atom` | Todo átomo de `a.orig i` pesa `≤ n^{−(1−τ/256)}`. |
| 149 | `sender_atom` | Lo mismo para `a.send s`. |
| 154 | `original_inside` | `originalPool i ⊆ W`. **No se usa.** |
| 159 | `sender_inside` | `senderPool s ⊆ W`. |
| 165 | `original_collision` | `P(x no inyectiva) ≤ k²·n^{−(1−τ/256)}` para `x ~ ∏ orig i`. **No se usa.** |
| 174 | `sender_collision` | `P(¬clean S t) ≤ H·(H+|S|)·n^{−(1−τ/256)}` para `H` sorteos de `a.send s`. **No se usa.** |
| 181 | `tag_collision` | En la cola, `P(etiquetas de H sorteos no inyectivas) ≤ H²/Q`. **No se usa.** |
| 191 | `safe_tail` | En la cola, un bloque con etiquetas inyectivas sobre un prefijo `PoolPrefix` es `Safe`. **No se usa.** |
| 201 | `placed` | `x` inyectiva de peso positivo y `w` con `PoolPrefix` completo ⟹ `Placed …` y todas las etiquetas finales en `W`. **No se usa.** |
| 219 | `single_lists` | `SingleLists 2` (Part035:1999): bajo `Eligible`, `SelectionWindow`, `Rich5`, `¬RefSplit` y `Pretrial`, todo `Physical a` cumple `a.Local … F i x` con `F = 2·densityCap(H,ε)^H`, para todo paso `i` y toda `x`. |
| 253 | `direct_trials` | `Trials` (Part017:512), por `trials_of_single single_lists` (Part035:2019). |
| 261 | `Bounty.target` | `Tendsto (fun n => F n / log n) atTop atTop`. |

## 3. Constantes y parámetros

**PROBADO por lectura: `Part036` no elige ningún parámetro.** Todos (`J Q R T E f`, `H`, `k`, `ε`, `τ`, `s`) llegan
cuantificados universalmente desde `SingleLists`/`Physical`. Constantes literales que aparecen:

| l. | constante | de dónde viene |
|---|---|---|
| 145, 150, 167, 176, 233, 235 | exponente `1 − τ/256` (tamaño mínimo de cada pool: `n^{1−τ/256}`) | campo `sampler` de `Physical`, Part032:1001 |
| 66, 88, 184 | `1/Q` (probabilidad de cada etiqueta) | `Sampler.sender_tag` (Part028:1340); `Spec.tagRate`, Part030:802 |
| 119, 167, 176, 184 | cotas de unión cuadráticas `|I|²·m`, `k²`, `H(H+|S|)`, `H²/Q` | `Law.tag_collision`, Part027:812 |
| 219 | `d₀ = 2` en `SingleLists 2` | cota inferior de escala en `ScaleOK.lower` (Part034) |
| 225 | `b = tagRate Q (cola)` = `1/Q` en la cola y `1` en el bulk | Part030:802 |
| 245 | `Spec.margin h.choices h.score _` | sin ubicar ni leer |
| 250 | `le_rfl` en `packet_offers` | Part034:1051 |

Constantes que no están en el archivo pero quedan fijadas por los enunciados que cierra (leídas en su definición):
`F = 2·densityCap(H,ε)^H` (Part035:2009), `densityCap(H,ε) = exp((H+1)(2+100/ε) + (H+1)²)` (Part030:693),
`ε = tolerance(ρ/100, J) = (ρ/100)/(1000·J)` (Part028:1758, namespace `DirectScale`, que `Part036` abre en l. 214;
hay otro `tolerance` en Part033:1999, de `Residue`, que no es éste), `k = ⌈A·log n⌉` (Part028:1579),
`tagFactor(H,ε) = 2H²(H+1)(100/ε)²` (Part029:789), `C = 4` en `Pretrial` (Part035:2014; `direct_strong` con `3 ≤ 4`).

## 4. `∀ᶠ`

**PROBADO por lectura (`grep` de `∀ᶠ`, `Eventually`, `atTop` sobre el archivo): no hay ningún `∀ᶠ` en `Part036`.**
`atTop` aparece sólo en el enunciado final (l. 261), como filtro de `Tendsto`. Los umbrales se consumen arriba:
- `Trials` (Part017:512–520): `∃ C > 0, ∀ᶠ n, …` — es el que `direct_trials` entrega.
- `trials_of_single` (Part035:2019–2028): hace `filter_upwards [hs]` con el `∀ᶠ n` de `direct_strong` (Part035:1930).
  **Ése es el único umbral que entra en la cadena `single_lists → direct_trials`.** `single_lists` es puntual en `n`:
  toma `Eligible`, `SelectionWindow` y `Pretrial` como hipótesis.
- `from_direct` (Part027:7): no leí su prueba; ahí están los umbrales de `Trials ⟹ target`.

## 5. Dependencias y usos

**Hacia atrás** (identificadores usados, con el archivo donde están definidos):
Part016 (`tails`, l. 700) · Part017 (`Trials`, l. 512) · Part027 (`from_direct` l. 7, `Law.tag_collision` l. 812,
`Law.tag_hit` l. 833) · Part028 (`TagBound.draw_bound` l. 1128, `Sampler` l. 1302, `original`, `tolerance`) ·
Part030 (`Spec.tagRate` l. 802, `densityCap` l. 693) · Part031 (`Packet.clean` l. 39, `InPool` l. 92, `Safe` l. 142,
`PoolPrefix` l. 147) · Part032 (`Physical` l. 995, `senderPool` l. 1087, `originalPool` l. 1059, `tags_bulk`/`tags_tail`
l. 1069/1075, `sender_large` l. 1112, `mean_sender` l. 1122) · Part029 (`Choices` l. 821, `tagFactor` l. 789) · Part030 también por `Choices.tolerance_bounds` (l. 654; **no** es el
`tolerance_bounds` de Part033:2002, que es de otro `tolerance`) ·
Part034 (`packet_offers` l. 1051, `TypeChoice.Eligible` l. 724) · Part035 (`select_eligible` l. 484, `Spec.has_bundle`
l. 546, `PoolPrefix.safe_tail` l. 1303, `SingleLists` l. 1999, `trials_of_single` l. 2019). Importa sólo `Part035`.

**Hacia adelante** (`grep -rn` en todo `~/howe82`, fuera de `.lake`):
- `Bounty.target`: `Conjectures/Erdos/P82.lean:56` (`P82_of_limit Bounty.target`), `Gate.lean:12,28`,
  `GateIn.lean:12,28`, `Tope.lean:56`.
- `single_lists`, `direct_trials`: sólo dentro de `Part036` (l. 253 y 262).
- **PROBADO por `grep`: siete declaraciones no tienen ningún uso en el proyecto** — `orig_map`, `original_inside`,
  `original_collision`, `sender_collision`, `Physical.tag_collision`, `Physical.safe_tail`, `Physical.placed`.
  `clean_reference`, `original_atom` y `sender_atom` sólo alimentan a esas. Es decir, **toda la sección
  `SourceControlPhysicalRisk` salvo `sender_inside` (l. 159) es código muerto respecto del teorema final**
  (las cotas de colisión que la prueba usa de verdad son las de Part027:910, Part028:681 y Part034:1375).
  Lo que `single_lists` usa de `Part036`: `sender_nonempty`, `tag`, `tag_prob`, `send_map`, `sender_inside`, `inPool`.

## 6. Dónde se pierde cuantitativamente

**En `Part036` mismo no se pierde nada asintótico**: `senderTag_prob` es una igualdad; el resto son cotas de unión.
Lo que el archivo deja a la vista, por los enunciados que instancia:

1. **l. 219 con Part035:2009 y Part030:693 — exponencial doble en `H`.** `F = 2·densityCap(H,ε)^H =
   2·exp(H(H+1)(2+100/ε) + H(H+1)²)`. Con `ε = ρ/(10⁵·J)` es `exp(Θ(H³ + H²·J/ρ))`. Es el parámetro de
   `Local`/`Pretrial` que tiene que caber en el presupuesto `n^{…}`; obliga a `H³ + H²J ≪ log n`. PARCIAL: la
   fórmula está leída; cómo acota a `H` y a `J` está en Part033–035, sin leer.
2. **l. 181–184 y 225 — cumpleaños `H²/Q`.** La inyectividad de etiquetas exige `Q ≫ H²`, y en la cola el factor
   útil es `tagFactor·tagRate = 2H²(H+1)(100/ε)²/Q` (Part035:549), o sea `Q ≫ H³·J²/ρ²` para que el margen cierre.
   Polinomial; no es cuello.
3. **l. 145–176 — exponente `1−τ/256`.** Los pools tienen `n^{1−τ/256}` vértices; con `τ = (log log n)^{−b}`
   (segunda rama de `Trials`, Part017:514) la pérdida es `n^{−τ/256} = exp(−log n/(256·(log log n)^b))`. Las
   colisiones `k²·n^{−(1−τ/256)}` son despreciables: `k = ⌈A log n⌉`.
4. No hay factoriales ni potencias altas de logaritmo en el archivo. La pérdida `exp(−(log log n)^M)` de `RefSplit`
   (Part035:2012) pasa por `single_lists` como hipótesis `hno` hacia `packet_offers`, sin tocarse.

## 7. Cambios baratos

Ninguno de los tres mejora la tasa por sí solo; `Part036` no es cuello. Etiqueta de los tres: ABIERTO (propuestas sin compilar).

1. **Parametrizar `F` en `SingleLists` (Part035:2009) en lugar de fijar `2·densityCap H ε ^ H`.** `single_lists`
   sólo pasa `F` a través de `has_bundle` (`Single … (2 * densityCap H ε ^ H) …`, Part035:560). Si un recorte baja
   `densityCap` (por ejemplo quitando el término `(H+1)²` del exponente), la prueba de l. 219–250 no cambia: es
   el lugar más barato para propagar una mejora de `H`. Por qué importa: `H` es la longitud del paquete y entra al
   cubo en el exponente.
2. **`d₀ = 2` (l. 219) es libre.** `trials_of_single` vale para cualquier `d₀` y `direct_strong` lo toma como
   argumento (Part035:1934). Subir `d₀` no cuesta nada en `Part036` y da margen en `ScaleOK` (Part034) si algún
   recorte necesita escalas mínimas mayores. No mejora la cota: evita un caso chico.
3. **Borrar la sección muerta (l. 116–207 salvo 154–162).** No cambia ninguna cota; achica la superficie a
   auditar en los gates de umbrales: siete lemas con `n^{1−τ/256}` que no participan del teorema final y que una
   lectura de exponentes podría contar como apariciones.

## Qué queda probado

- (PROBADO, por lectura completa) `Part036` no contiene `∀ᶠ` ni elige parámetros; su único contenido probabilístico
  es `P(etiqueta = q) = 1/Q` exacto en la cola.
- (PROBADO, por `grep` en `~/howe82`) siete declaraciones del archivo no se usan en ningún lado.
- (PROBADO, por lectura) la cadena final es `single_lists → trials_of_single → direct_trials → from_direct → target`.

## Qué no

- No leí las pruebas de `select_eligible`, `has_bundle`, `packet_offers`, `direct_strong` ni `from_direct`: lo que
  digo de ellas sale de sus enunciados.
- El punto 1 de §6 (que `F` acote a `H` como `H³ ≪ log n`) es lectura de una fórmula, no una cota verificada (PARCIAL).
- Los cambios de §7 no se compilaron.

## Primer paso que falla o falta

Falta leer `direct_strong` (Part035:1930) y su `∀ᶠ`: es donde se eligen `s`, `J Q R T E f` y por lo tanto `H(L)`.
Nada de la tasa se decide en `Part036`.

## Siguiente paso concreto

En el mapa de `Part035`, seguir el `∀ᶠ n` de `direct_strong` hasta `Small s.H` y `SelectionWindow`, y tabular
cómo crece `s.H (log n)`; con eso el punto 1 de §6 pasa de fórmula a cota.

ESTADO: PARCIAL — cubiertas las 24 declaraciones de 24 (22 teoremas y 2 definiciones); archivo de cierre sin `∀ᶠ` ni parámetros propios, con siete lemas sin uso.
