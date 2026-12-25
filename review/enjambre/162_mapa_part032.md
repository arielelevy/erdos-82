# 162 · Mapa de `Part032.lean`

Autor: Claude Fable 5.2, un agente, **sin gate**. Es un mapa de lectura, no una verificación.
Fuente: `~/howe82/Conjectures/Erdos/P82/Part032.lean` (2195 líneas; existe y no se tocó ni recompiló).

**Qué leí y qué no.** Leí en la fuente **todos los enunciados** (117 `theorem`, 51 `def`/`structure`/`abbrev`,
contados con `grep`) y el cuerpo de las definiciones que cito. De las **pruebas** leí sólo las de
`Window.viable`, `Window.union`, `Ready.charge`, `uniform_priority_cost`, `eventual_window_room`, `Window.of_cost`,
`Window.of_choices` y `owner_mark_bounds`; el resto de los cuerpos no lo leí. Las definiciones de archivos
anteriores que cito (`Tiny`, `Choices`, `Scheduled`, `Ready`, `Controlled`, `testsCost`, `denominator`) las leí
en su archivo. Todo lo que digo sobre «dónde mejorar» es lectura candidata (PARCIAL), no teorema.

## 1. Qué hace el archivo

Es un archivo de **pegamento entre la escala (`DirectScale`, Parts 028–029) y el motor de rondas (`RoundReplay`,
`Update`, Parts 030–031)**, con 23 secciones `Source…`. (a) Fija los grados objetivo `D`, `D−m` y arma el «perfil»
del plan repetible (`Schedule.profile`, `Scheduled.profile`). (b) Define `Bundle`/`Program` y sus predicados
`Risk`/`Sound`, y el reparto cíclico de los `k` originales en `J` bloques con colas (`cyclic`, `tailSet`).
(c) Construye el objeto físico `Control.Physical` (banco, muestreador, pools de tamaño `≥ n^{1−τ/256}`) y los
predicados `Offers`/`Local` que consume Part035. (d) Lado «paridad/módulo»: pasa de fallo de dos residuos populares
a un residuo modal y de ahí a un patrón popular (`Residue.*`), y arma `ModularBound`, `PriorityBound`, `Ready`.
(e) Contabilidad: la **ventana** `Packet.Window` (`n·H·log 2 ≤ τL/4096`), el costo por celda `cellCost` y la unión
sobre `2^{nH}` historias que deja riesgo `≤ n^{−50τ/4096}` (`Window.union`, `Certified.*`, `Bundle.checked_of_data`).

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase (leído en la fuente) |
|---|---|---|---|
| 1 | 28 | `TagBound.targets` | Si `m+1 ≤ p(|I|+NH)` y `p(|I|+NH)+1 ≤ |I|+m`, hay `D` par a distancia `≤ 1` de `p(|I|+NH)` y `full : I → Bool` con `#full + m = D`. |
| 2 | 57 | `target_bound` | `|H·target − pH(k+H(N−1))| ≤ H(1+m)+H²` (el objetivo por ronda es `D` en el grueso y `D−m` en la cola, def. l. 42). |
| 3 | 128 | `Schedule.profile` | Bajo ~25 hipótesis numéricas (`73 ≤ δ|Z|`, `3 ≤ δ`, `3 ≤ N`, `B+2P ≤ N`, `(|Z|²/2)/P+1 ≤ δ|Z|`, …) el plan repetido existe, cumple `Profile`, es causal en el grueso y deja cada fila propia a `≤ 4δ` de `μ`. |
| 4 | 216 | `TagBound.Scheduled.profile` | Lo mismo instanciado con `μ = p|Z|`, `c = −Nμ` y errores `e = u+2+2m`, `f = g = |Z|u`, `d = |Z|(1+m)+|Z|²`. |
| 5 | 272, 291 | `Bundle`, `Program` | Estructuras: un paquete (pool `P ↪ V`, leyes `μ_j` sobre `I_j → P`, `priority/reserve/tag`, `γ`, `order`) y un programa de `N` rondas con bloques, dueños, `D`, `m`, `p`, `θ`, `K`. |
| 6 | 384 | `Program.engine` | El `Engine` de Part030 construido desde un `Program` (con `failed` l. 349, `tested` l. 357, `visit` l. 375). |
| 7 | 426 / 1744 | `rich_split` / `rich5_split` | `IsRich` (resp. `Rich5`) + `|R|^{1−σ} ≤ L` + `|R|^{1/8}` (resp. `|R|^{1/5}`) `≤ δ|X|` ⟹ `Split`. |
| 8 | 531, 556 | `clean_risk`, `controlled_risk` | Si cada coordenada y cada par coinciden con prob. `≤ b` y `|Z|(|Z|+|X|+N|Z|)b ≤ η/2`, la prob. de no ser «limpio» es `≤ η/2`; con `Controlled` vale `b = A/|P|`. |
| 9 | 586, 597 | `Bundle.Risk`, `Bundle.Sound` | `Risk`: `testsCost ≤ b` y, para cada historia de masa `≥ γ^a`, `ν(¬goodBits) ≤ c_j`. `Sound`: existen `β, η, b` con `η ≤ γ^{n·|J|}`, `2/η ≤ C` en el grueso, `budget ≤ K`, `β ≤ p−5θ`, `p+5θ ≤ 1−β`. |
| 10 | 683–788 | `cyclic`, `cyclic_block`, `tailSet*` | Reparto `s ↦ s mod J`; cada fibra tiene tamaño a `≤ 1` de `k/J` (l. 742); `tailSet T R b` tiene `R` elementos, todos `≥ (T−R)J`. |
| 11 | 835 | `TagBound.cyclic_windows` | Con `DirectScale.Ready` y `0 ≤ U ≤ score C k`: las cuatro desigualdades numéricas que pide `Scheduled.profile`, incl. `2U ≤ θ·b`. |
| 12 | 916, 940, 962 | `Choices.owner_mark_bounds`, `charge_block`, `mark_count` | Tamaño de bloque `b` cumple `2U ≤ (ρ/100)b` y `b + TJH ≤ L/denominator(4096/τ, H, w)`; el nº de marcas de una ronda cumple la misma cota. |
| 13 | 995, 1015 | `Control.Physical`, `physical` | Estructura (banco con `(RJ)/2·H` y `f/2`, `Sampler` con pools `≥ n^{1−τ/256}` y error de media `k^{−1/32}`, `D` par) y su existencia desde `Choices` + `Prepared`. |
| 14 | 1122, 1129 | `mean_sender`, `concentration` | `|P_send(adyacente a y) − p| ≤ k^{−1/32}`; y si `TagBound.cost(…) ≤ 1/2` entonces `P(GoodOriginal) ≥ 1/2`. |
| 15 | 1153, 1162 | `Physical.Offers`, `Local` | `Offers`: el paquete es `Sound` con `C = 2·n^{τ/4096}` y tiene `Risk ≤ 1/(n^{τ/4096})^{50}` contra originales y emisores previos. `Local`: existe un `Spec.Single` cuyos paquetes cumplen `Offers`. |
| 16 | 1184, 1219, 1264 | `Residue.modal_of_failure`, `word_of_residue`, `TwoPopular.gap` | Si no hay dos residuos `θ`-populares, uno tiene masa `≥ (1−mθ)|D|`; un residuo de masa `θ|D|` da un patrón `T` de masa `γ|D|` si `2^h γ ≤ θ`; dos residuos populares dan dos conteos populares con salto `g`, `m ∤ g`. |
| 17 | 1387, 1397, 1497 | `ResidueBound`, `ModularBound`, `PriorityBound` | Cotas `≤ U` del nº de `y` excepcionales (sin dos residuos populares / sin salto no divisible por `q` / sin `Approx p r`) sobre toda familia `D` con `|D| ≥ (t/B)|X|^h`. |
| 18 | 1521, 1607 | `one_history`, `Ready.charge` | Para una historia de masa `≥ t`: `ν(¬goodBits) ≤ 2Uω`; con `Ready` y `Window`: `≤ cellCost L τ = 2e^{(1−τ/32)L}e^{−(1−τ/256)L}`. |
| 19 | 1555, 1574 | `Packet.Window`, `Window.union` | `Window`: `nH log 2 ≤ τL/4096`, `nH log(1/γ) ≤ τL/4096`, `2H ≤ e^{61τL/4096}`. `union`: `testsCost ≤ e^{−50τL/4096}`. |
| 20 | 2124 | `Bundle.checked_of_data` | `Window` + `Rich5` + `τ ≤ σ` + tres desigualdades de `d ≤ H` + `Data` (l. 2108) ⟹ `Checked` (l. 2075), que da `Risk ≤ 1/(e^{τL/4096})^{50}` (l. 2083–2102). |

Otros con peso: `graph_exception` (1786), `PriorityBound.of_graph` (1854), `ModularBound.of_residue` (1830),
`ModularBound.untagged` (1847), `Ready.of_selection` (1883), `Certified` (1912) con `cost/charge/owner/bulk`
(1924–1954), `Window.of_cost` (1994), `Window.of_choices` (2013), `Choices.history/window/terminal_size` (2163–2182).

## 3. Constantes y parámetros (con línea)

- **Ventana:** `τ/4096` (1557–1562, 1156, 1925); `61·τ/4096` para `2H` (1562, 1983); salida `−50·τ/4096` (1577)
  y exponente `50` en `1/L^50` (1157–1158, 1925, 2085). Cuenta: `61 + 1 + 4096(1/256 − 1/32) = 62 − 112 = −50`.
- **Celda:** `cellCost = 2·e^{(1−τ/32)L}·e^{−(1−τ/256)L}` (1547): excepcionales `n^{1−τ/32}`, peso por punto `n^{−(1−τ/256)}`.
- **Pools:** `n^{1−τ/256}` (1001, 1108, 1112, 1131); error de media `k^{−1/32}` (1002, 1123, 1132).
- **`Ready` (1598):** `A = e^{L/16}`, `B = e^{bL}`, masa mínima `t = e^{−L/16}`, `U = e^{(1−τ/32)L}`.
- **`Offers` (1153):** `θ = ρ/100`, `K = budget H (ρ/10)`, `C = 2L` con `L = n^{τ/4096}`, riesgo `1/L^50`.
- **`Choices` (903–976):** `Scheduled … (ρ/100) (ρ/10) C`; `denominator (4096·τ⁻¹) H w = 4096 τ⁻¹ H (w+1)` (def. Part029:699).
- **`scaled_*` (1422–1480):** `2(B+1)+8 ≤ r`; `(h+2)log 2 ≤ 3L/8`; `2h log 2 ≤ σL/24`; `γ ≤ (ρ/2)^h/4`;
  `h(−log ρ) ≤ 5σL/6`; exponentes `1−σ/6 → 1−σ/8`; `ζ ≤ 1/16`; pool emisor `n^{1/8}` (1462) y `n^{1/5}` (1733).
- **`Schedule.profile` (139–148):** `73 ≤ δ|Z|`, `3 ≤ δ`, `3 ≤ N`, `2δ ≤ μ`, `μ+2δ ≤ |Z|`, `2a+4 ≤ 4δ`, salida `4δ`.
- **`cyclic_windows` (840–846):** `e = U+2+2m`, `g = HU`, `d = H(1+m)+H²`, `l·e ≤ T·(l·(θH/8)/6)`.
- **`Physical` (997–1000):** banco `(R·J)/2·H` y `f/2`; `TagIndex = colas(TJ,(T−R)J) × Fin Q` (992).
- **`ModularBound.of_residue` (1832–1833):** `t = n^{−1/16}`, `B = n^{b}`, `U = n^{1−τ/32}`.
- **`Sound` (597–611):** `β ≤ p − 5θ`, `p + 5θ ≤ 1 − β`, `η ≤ γ^{n·|J|}`, `2/η ≤ C`.

## 4. Cada `∀ᶠ` (el `grep` de `∀ᶠ` da cinco líneas; son dos lemas)

| Línea | Lema | Condición |
|---|---|---|
| 1707 (hip.) | `uniform_priority_cost` | hipótesis `∀ᶠ L, 0 < σ L`. |
| 1708 (tesis) | `uniform_priority_cost` | `∀ᶠ L, ∀ h ≤ D L`: `(h+2)log 2 ≤ 3L/8`, `2h log 2 ≤ σ(L)L/24`, `h(−log ρ) ≤ 5σ(L)L/6`. Sale de `Tiny D`, `Tiny (1/σ)` aplicados **con exponente `a = 1`** a `(D+2)·8log 2`, `D·48log 2/σ`, `D·6(−log ρ)/σ` (1714–1719), más `L ≥ 0`. |
| 1982 (hip.) | `eventual_window_room` | hipótesis `∀ᶠ L, 0 < τ L`. |
| 1983 (tesis) | `eventual_window_room` | `∀ᶠ L, 2·H(L) ≤ e^{61(τ(L)/4096)L}`. Sale de `tiny_cost` (Part028:2129) sobre `2H` y `4096/τ` y de `1+x ≤ e^x` (1989–1992). |
| 1985 (interno) | idem | `∀ᶠ L, 0 < 4096/τ(L)`. |

`Tiny f` (Part028:1507) es `∀ a > 0, ∀ᶠ x, 0 ≤ f x ≤ x^a`: los dos umbrales son **no efectivos** en este archivo
(heredan los de `Tiny D`, `Tiny (1/σ)`, `Small H`, `Tiny (1/τ)`). Ninguno fija por sí una torre: el tamaño del
umbral lo decide quien instancia `D`, `σ`, `H`, `τ` (Part034:779, Part035:1895 usan `σ` constante).

## 5. Dependencias y uso

**Importa** `Part031` (l. 1). Usa, con archivo donde está la definición (leído): Part000 (`IsRich` 515, `Rich5` 531),
Part016 (`Control.Bank` 1306), Part017 (`Profile` 239), Part027 (`Approx` 1504, `Split` 1621, `Controlled` 1723,
`OnePacket` 1952), Part028 (`Single` 974, `Sampler` 1302, `Tiny` 1507, `Small` 1616, `rate`/`tolerance`/`budget`
1755–1764, `Ready` 1962, `tiny_cost` 2129), Part029 (`Scheduled` 625, `denominator` 699, `Choices` 821),
Part030 (`Prepared` 35, `Engine` 1099, `goodBits` 1585, `testsCost` 1633, `cost_bound` 1671, `Sized` 1769),
Part031 (`TagBound.Scheduled` 2105). `GoodOriginal` no lo ubiqué con mi `grep`.

**Uso posterior** (`grep` en Part033–036):
- `Scheduled.profile`: Part035:1492. `cyclic_windows`: Part035:1388 y 1494.
- `Offers`: Part034:1063 (se prueba), Part035:666–667 y 1601. `concentration`: Part035:1617. `mean_sender`: Part036:246.
- `Bundle.Checked`: Part034:823–861; `risk_of_support`: Part034:870 y 877; `Choices.window`: Part034:918 y 1069.
- `uniform_priority_cost`: Part034:779 y Part035:1895. `modal_of_failure`: Part033:1263. `ResidueBound`: 5 veces en Part034.
- `Program`: 14 apariciones en Part035; `owner_marks`/`bulk_marks`: 2 en Part035; `replayRow`: 2 en Part035.
- **Sin apariciones por nombre en 033–036** (`grep` literal; puede haber uso vía otro lema de 032):
  `checked_of_data`, `Window.of_choices`, `terminal_size`, `eventual_window_room`, `risk_of_uniform`,
  `controlled_risk`, `rich_split`, `scaled_sender_pool` (versión `1/8`), `Certified`, `of_selection`.
  En particular `rich_split`/`scaled_sender_pool` con `1/8` parecen la versión vieja de `rich5_split`/`…pool5`.

## 6. Dónde se pierde cuantitativamente

1. **Unión sobre historias, `2^{n·H}` (1578–1581; def. `testsCost` Part030:1633).** Obliga a
   `n·H·log 2 ≤ τL/4096` (1560): el nº de marcas por ronda por el ancho `H` queda **lineal en `L = log n`** con
   constante `τ/(4096 log 2)`. Es la restricción que ata el tamaño de bloque a `log n` en este archivo.
2. **`γ^{n·H}` con `γ = e^{−w}` (1561, 1471, 2188–2189).** `nH·w ≤ τL/4096`: junto con (1) da
   `n ≤ L/(4096 τ⁻¹ H (w+1))` (`mark_count` 962, `Window.of_cost` 1996). El factor es `τ/(4096·H·(w+1))`.
3. **`charge_block` (940) y `Choices.charge` (Part029:823):** `k/J + T·J·H ≤ L/denominator` y
   `4k ≤ J·L/denominator`. Con `k = ⌈A·L⌉` (Part028:1579) y `J = ⌈4(A+1)·denominator⌉` (Part029:702) el cociente
   `k/L` lo paga `J`, o sea el nº de bloques crece como `A·τ⁻¹·H·w`.
4. **`2^h` en el paso residuo → patrón (1222, 1266, 1389):** `2^h γ ≤ θ`, y `γ ≤ (ρ/2)^h/4` (1445):
   `γ` es exponencial en la longitud `h ≤ H` del paquete; entra en (2) como `w ≈ h·log(2/ρ)`.
5. **`(2^h)²·e^{(1−σ/6)L} ≤ e^{(1−σ/8)L}` (1439–1440)** pide `2h log 2 ≤ σL/24`, y
   `h(−log ρ) ≤ 5σL/6` (1453): `h = O(σL)`. No es el cuello (el cuello es (1)–(2), con `τ ≤ σ`).
6. **`η ≤ γ^{n|J|}` y `2/η ≤ C` (604–605; `terminal_size` 2188–2189):** `C = 2n^{τ/4096}`, polinomial en `n`,
   absorbido por la ventana. **Riesgo `n^{−50τ/4096}`** (1157): potencia chica de `n`.
7. **`k^{−1/32}` (1002, 1123)** y, heredados de Part029:636–637, `3f ≤ k^{1/128}` y `Q·R·J+2 ≤ k^{1/128}`: con
   `k ≈ A·L` son potencias `1/32` y `1/128` **de `log n`**, no de `n`.
8. **`(1+Hk)^{T·J·J} ≤ e^{τL/4096}` (Part029:830, `messages`; aquí se usa vía `Choices`):** `T·J²·log(Hk) ≤ τL/4096`.

No encontré factoriales ni torres en este archivo. Las únicas potencias altas son el `50` y el `4096`, que son
constantes de contabilidad. **No derivé tasa**: no decidí cuál de (1), (7), (8) manda cuando `A` crece con `L`.

## 7. Tres cambios baratos (candidatos, PARCIAL; ninguno compilado)

1. **Los exponentes `1/128` y `1/32` de (7).** Son los únicos lugares que vi donde `A` (o sea `F/log n`) queda
   acotado por una potencia chica de `k ≈ A·log n`. Cambiar `1/128` es editar una constante en Part029:636–637 y
   en el `Sampler` (1002); hay que ver qué lo consume en Part028–029. Qué gana: holgura polinomial en `log n`
   para `f`, `Q`, `R·J`. **No leí** los lemas que usan esas dos cotas.
2. **El `4096` y el `61/50` de la ventana.** `61·τ/4096` para `2H` y riesgo final `−50·τ/4096` (1562, 1577): `H`
   es `Small` (subpolinomial en `L`), así que `2H ≤ e^{61τL/4096}` sobra por mucho; bajar el `61` a `1` no cambia
   nada de orden, pero muestra que el reparto `τ/32` contra `τ/256` (1547) deja `112τ/4096` de margen: `cells` gasta `1`,
   `room` gasta `61` y quedan `50` de salida. Mover ese margen a `cells`/`cost` (por ejemplo `n·H·log 2 ≤ 30·τL/4096`) multiplica por una
   **constante** el tamaño de bloque admisible. Mejora constante, no de orden.
3. **`uniform_priority_cost` usa `Tiny` con `a = 1` (1718).** Sólo necesita `D(L)/σ(L) = O(L)`; pedir `Tiny`
   (todo `a > 0`) es más de lo usado. Reemplazar la hipótesis por la cota lineal explícita haría **efectivo** ese
   `∀ᶠ` (umbral calculable) sin tocar la prueba más que en el `filter_upwards`. Lo mismo `eventual_window_room`
   (1983): basta `2H(L)·4096/τ(L) ≤ 61·L`. No baja la tasa: quita dos umbrales no efectivos de la lista.

## Qué queda probado
Nada nuevo. PROBADO sólo en el sentido de «compila en el proyecto ajeno» (no recompilé); los enunciados de §2 son lectura fiel de la fuente.

## Qué no
No leí ~109 de los 117 cuerpos de prueba. No derivé ninguna tasa ni verifiqué que los cambios de §7 compilen. El
`grep` de uso es literal: un lema «sin apariciones» puede usarse a través de otro del mismo archivo.

## Primer paso que falla o falta
Decidir, con Part028–029 delante, cuál de las restricciones §6.1, §6.7 y §6.8 limita `A` como función de `L`.

## Siguiente paso concreto
Cruzar este mapa con el de Part029 (`Choices`, `Scheduled`, `choices` l. 833): tabular cada campo contra
`A, H, τ, w, L` y ver qué `A(L)` admite el sistema; después, con Part034:779 y Part035:1895, qué `σ, τ, H` se instancian.

ESTADO: PARCIAL — mapa de lectura: enunciados de los 117 lemas y 51 definiciones leídos, 20 tabulados (más 10 mencionados), 8 pruebas leídas; sin tasa derivada y sin gate.
