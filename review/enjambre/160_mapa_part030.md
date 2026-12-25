# 160 · Mapa de `Part030.lean`

Fuente: `~/howe82/Conjectures/Erdos/P82/Part030.lean` (2189 líneas, sólo lectura; `~/howe82` existe). Autor: Fable 5.2,
un agente, sin gate. Mapa de lectura: nada de acá es teorema nuestro.
**Leído en la fuente:** l. 1–824 enteras (mitad cuantitativa) y las definiciones citadas de Part017/028/029/035.
**Sólo por enunciado (grep de cabeceras, sin leer las pruebas):** l. 825–2189 (mitad combinatoria). Ver §8.

## 1. Qué hace (cinco líneas)

1. Es el archivo de **contabilidad de parámetros** de la etapa «DirectScale / Path82»: junta las elecciones
   `k = ⌈A·L⌉`, `H`, `J`, `Q`, `R`, `T`, `E`, `f`, `τ` de Part028–029 en un solo paquete `Pretrial` (l. 334).
2. Prueba que el paquete existe **eventualmente en `n`** (`pretrial_eventually`, l. 622) para todo host `Rich5`,
   con `J` y `Q` explícitos (`blockCount`, `tagNumber`, l. 379–385).
3. Fija los presupuestos de probabilidad: fallo `η = exp(−k^{1/3})`, pérdida por historia `Z^{-50}` con
   `Z = exp(τL/4096)`, y el tope de densidad `densityCap` (l. 693).
4. La segunda mitad (l. 825–2189) es plomería sin asintótica: leyes con parada (`Law.seed`), celdas con densidad
   acotada (`Cell`), el motor de repetición por rondas (`RoundReplay.Engine`), paquetes (`Packet`) y `MatrixPass`.
5. No contiene ningún umbral numérico propio en `n`: todos sus `∀ᶠ` son herencia de `Tiny`/`Small` (Part028).

## 2. Definiciones y lemas principales

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 35 | `Prepared` | Existe coloración `c` de `Y×Fin Q` (`Y` = cola de `R·J` emisores), balanceada para todo etiquetado, y un `Bank` con `TagPools` de tamaño `n^{1−τ/256}` y error `k^{−1/32}`. |
| 2 | 46 | `Choices.prepare` | `Choices` + `Rich5 G W ρ σ` + `max(128, 2/ρ, 1/σ) ≤ k^{1/128}` + `k^{80/128} ≤ log n` + `τ⁻¹ ≤ k^{1/128}`, `τ ≤ σ ≤ 1` ⟹ `Prepared`. |
| 3 | 61 | `prepared_eventually` | Lo anterior, eventualmente en `n`, con `J…f` existenciales. |
| 4 | 101 | `Controller.cost_bound` | Si `N, |M|, |H|, D ≤ Z`, `C ≤ 2Z`, `b ≤ Z^{-50}`, entonces `cost ≤ 2/Z^{44}`. |
| 5 | 118 | `Controller.margin` | Con `Z ≥ 16`, `|Q| ≤ Z²`, `r ≤ Z^{-50}`, `g,u ≥ ½`: `cost ≤ u` y `|Q|·r < g(u − cost)`. |
| 6 | 167 | `ReplayBudget k Z D` | Estructura: `16 ≤ Z`, `k ≤ Z`, `D ≤ Z`. |
| 7 | 174 | `polynomial_le` | Si `r` es `Tiny` y positiva, eventualmente `c·L^n ≤ exp(L/r(L))`. |
| 8 | 198 | `mark_budget_eventually` | Eventualmente `ReplayBudget (⌈AL⌉) (exp(τL/4096)) (D L)`, si `τ⁻¹` y `log D` son `Tiny`. |
| 9 | 271 | `ReplayBudget.choices` | Con `Z = exp(τL/4096)`, `b = Z^{-50}`, `C = 2Z`: vale el margen del controlador para mensajes `Fin(TJ) → Fin J → Fin(Hk+1)`. |
| 10 | 334 | `Pretrial` | Paquete: `|W| = n > 1`, `0<ρ<¼`, `0<τ≤1`, `C ≥ 3`, `D ≥ 0`, `Choices`, `Prepared`, `ReplayBudget`, y dos costos `≤ ½` (con `η = exp(−k^{1/3})`, `−13/1000`). |
| 11 | 357 | `Pretrial.margin` | Del paquete sale la desigualdad estricta `|I|·b < (1 − TagBound.cost)(s − c)` para todo `I` con `|I| ≤ TJk`. |
| 12 | 379, 383 | `blockCount`, `tagNumber` | `J = ⌈4(A+1)·4096 τ⁻¹ H (w+1)⌉`; `Q = H + ⌈8(H+H³)·tagFactor(H,ε)·ε⁻¹⌉` con `ε = ρ/(10⁵ J)`. |
| 13 | 401 | `explicit_choices` | Eventualmente en `L`, existen `R T E f` con `Choices` para esos `J`, `Q` explícitos. |
| 14 | 475 | `budget_tail` | Con `t = k^{−1/32}`, `u = Ck^{31/32} − k^{31/32}`, `C ≥ 3` y `2k^{1/3} ≤ k^{15/16}`: `TagBound.tail k t u ≤ 2η²`. |
| 15 | 542 | `budget_small` | Si `log 32 + 2 log k + log D ≤ k^{1/3}` entonces `k²η ≤ 1/32` y `kDη ≤ 1/32`. |
| 16 | 569 | `budget_pool` | Si `k ≤ (A+1)L` y `2(A+1)k^{1/3} ≤ k`, entonces `n^{−(1−τ/256)} ≤ exp(−k^{1/3})`. |
| 17 | 581 | `probability_budget` | Eventualmente en `L`, para todo `n, τ ≤ 1, C ≥ 3, J, N, NH ≤ k`: los dos costos de `Pretrial` son `≤ ½`. |
| 18 | 622 | **`pretrial_eventually`** | Eventualmente en `n`: existen `R T E f` con `Choices`, y todo `G, W` con `|W| = n`, `Rich5` cumple `Pretrial`. |
| 19 | 665 | `Pretrial.room` | `2H ≤ exp(61·τ/4096·log n)` (de hecho prueba `2H ≤ Z²`). |
| 20 | 693, 714 | `densityCap`, `densityCap_bound` | `densityCap H ε = exp((H+1)(2+100/ε) + (H+1)²)`; domina `2^N/(κ^N/2)/t·N^N` con `κ = ε/100`, `t = κ/(N+1)`, `N ≤ H`. |
| 21 | 770, 805 | `Spec.sender_error`, `Spec.margin` | `k^{−1/32} ≤ tolerance θ J / 3`; y el `Margin` de selección con cota de densidad `densityCap H ε`. |

Segunda mitad, por enunciado (no leí las pruebas): `Law.seed`/`seed_density` (l. 932, 975), `Cell.kernel`/`density`/
`success`/`of_mass` (l. 1023–1066), `RoundReplay.Engine` y `Engine.bounds` (l. 1099, 1202), `Engine.provides`/
`equipped` (l. 1334, 1349), `Packet.combine`/`realizes` (l. 1387, 1424), `Packet.Pass`/`online_packets` (l. 1532, 1558),
`resampled_failure`/`failure_at`/`cost_bound` (l. 1637–1671), `Supply`/`enough_of_types` (l. 1691, 1698),
`Sized`/`Sized.pass` (l. 1769, 1782), `pass_of_tests` (l. 1865), `Packet.terminal` (l. 1978),
`MatrixPass.passed`/`sample`/`admissible` (l. 2086, 2113, 2167).

## 3. Constantes y parámetros (con línea)

- `k = original A L = ⌈A·L⌉` (Part028:1579; usado en todo el archivo). Es la escala del objeto final: lineal en `log n`.
- Pool: tamaño `n^{1−τ/256}`, error `k^{−1/32}` (l. 43). Escala: `k^{1/128}` contra `128, 2/ρ, 1/σ, τ⁻¹`, y
  `(k^{1/128})^{80} ≤ log n` (l. 49–51).
- Presupuesto de repetición: `Z = exp(τL/4096)` (l. 201, 271); pérdida por historia `b = Z^{−50} = exp(−50τL/4096)`
  (l. 264, 276); `C = 2Z` (l. 277); `cost ≤ 2/Z^{44}` (l. 106); `Z ≥ 16` (l. 168); `|Q| ≤ Z²` (l. 120).
- Mensajes: `(1 + Hk)^{T·J·J} ≤ Z` (campo `messages` de `Choices`, Part029:830; usado en l. 288).
- Fallo: `η = exp(−k^{1/3})` (l. 348, 359, 544, 585); `t = k^{−1/32}`, `u = score C k − k·k^{−1/32}` con
  `score = C k^{31/32}` (l. 349, 477–478); exponentes auxiliares `15/16`, `31/32` (l. 476, 484–489); `C ≥ 3` (l. 342).
- Umbrales `1/32` (l. 508, 545), `13/1000` (l. 352), `½` (l. 351–352), `1/8`, `1/16`, `3/8` (l. 127–141).
- `Pretrial`: `ρ < ¼`, `τ ≤ 1` (l. 339, 341); en `pretrial_eventually` además `σ < ¼` (l. 623).
- `blockCount A τ H w = blocks A (4096 τ⁻¹ · H · (w+1))`, con `blocks A r = ⌈4(A+1) r⌉` (l. 379; Part029:699–702).
- `tagNumber`: `ε = tolerance(ρ/100, J) = ρ/(10⁵ J)`; `tagFactor H ε = 2H²(H+1)(100/ε)²`;
  `tagCount H b u = H + ⌈8(H+H³) b u⌉` (l. 383–385; Part028:1758, Part029:752, 789).
- `densityCap H ε = exp((H+1)(2 + 100 ε⁻¹) + (H+1)²)` (l. 694); se usa a la potencia `H`: `D = 2·densityCap^H`
  (l. 703 y Part035:1688).
- `Pretrial.room`: exponente `61` (l. 668), holgado (prueba `Z²`).
- `sender_error`: `3000`, `30`, `10`, `8`, `H ≥ 100` (l. 775–791). `hm`: `100 ≤ ρ/100 · H` (l. 65 y repetidas).

## 4. Cada `∀ᶠ` (28 apariciones; 9 son conclusiones de teorema, el resto hipótesis o pasos internos)

Hipótesis que se repiten: **(h-τ)** `∀ᶠ L, 0 < τ L` (a veces `∧ τ L ≤ σ`); **(h-H)** `∀ᶠ L, 100 ≤ ρ/100 · H L`.

| Línea | Rol | Condición |
|---|---|---|
| 64, 65 | hipótesis de `prepared_eventually` | (h-τ) con `≤ σ`; (h-H) |
| 66 | conclusión, en `n` | existen `J…f` con `Choices` y `Prepared` para todo host `Rich5`. Filtros (l. 78–79): `choices` (Part029:833), `τ⁻¹ ≤ k^{1/128}`, `control_power` (Part028:1653), `n > 0` |
| 174 | hipótesis de `polynomial_le` | `0 < r L` |
| 176 | conclusión, en `L` | `c L^n ≤ exp(L/r(L))`; filtro `tiny_cost` (Part028:2129) |
| 186 | hipótesis de `budget_eventually` | `0 < r L` |
| 188 | conclusión, en `L` | `ReplayBudget ⌈AL⌉ exp(L/r) D`; filtros: `16 ≤ exp(L/r)`, `(A+1)L ≤ exp(L/r)`, `original_bounds`, `log D ≤ L/r` |
| 199 | hipótesis de `mark_budget_eventually` | `0 < τ L` |
| 201 | conclusión, en `L` | `ReplayBudget ⌈AL⌉ exp(τL/4096) D` |
| 203 | paso interno | `0 < 4096 τ⁻¹` |
| 310, 311 | hipótesis de `choices_eventually` | (h-τ); (h-H) |
| 313 | conclusión, en `n` | `ReplayBudget` ∧ existen `J…f` con `Choices` |
| 402, 403 | hipótesis de `explicit_choices` | (h-τ); (h-H) |
| 404 | conclusión, en `L` | existen `R T E f` con `Choices` para `J = blockCount`, `Q = tagNumber` |
| 414, 418, 423, 426 | pasos internos | `0 < Z`, `0 < H`, `0 < denominator`, `0 < J` |
| 443, 444 | hipótesis de `explicit_prepared` | (h-τ) con `≤ σ`; (h-H) |
| 445 | conclusión, en `n` | como l. 66 pero con `J`, `Q` explícitos |
| 582 | conclusión de `probability_budget`, en `L` | los dos costos `≤ ½`, uniforme en `n, τ, C, H, J, N`. Filtros (l. 596–597): `original_bounds`; `0 ≤ log D ≤ L`; **`log 32 + 2 log k + log D ≤ k^{1/3}`**; `2k^{1/3} ≤ k^{15/16}`; `2(A+1)k^{1/3} ≤ k` |
| 624, 625, 626 | hipótesis de `pretrial_eventually` | (h-τ) con `≤ σ`; (h-H); `0 ≤ D L` |
| 627 | conclusión, en `n` | `Choices` y `Pretrial` para todo host `Rich5`; filtros: l. 445, l. 201, l. 582, `n > 1` |

`Tiny f` (Part028:1507) es «para todo `a > 0`, eventualmente `0 ≤ f(x) ≤ x^a`»: es sub-polinomial **en `L`**, sin tasa.
De ahí que ningún `∀ᶠ` del archivo tenga umbral explícito: el umbral depende de con qué `H`, `τ`, `W` se instancie.

## 5. Dependencias y uso posterior

**Depende de** (definiciones leídas): Part017:437 (`Controller.cost`, `Pairs`); Part028:661 (`TagBound.cost`, `tail`),
:1507 (`Tiny`), :1579 (`original`), :1616 (`Small`), :1653 (`control_power`), :1673 (`score`), :1758 (`tolerance`),
:1962 (`Ready`), :2129 (`tiny_cost`); Part029:625 (`Scheduled`), :648 (`scheduled_eventually`), :699–702
(`denominator`, `blocks`), :752 (`tagCount`), :789 (`tagFactor`), :821 (`Choices`), :833 (`choices`).
Además (ubicados por grep, sin leer): `Pool.Rich5` Part000:531, `Bank` Part016:1306, `Margin` Part028:256, `TagPools` Part028:1277, `prepare_set` Part029:1989.

**Lo usan** (grep en Part031–036):
- `pretrial_eventually`: **Part035:1700**, dentro de `direct_for_types` (Part035:1666), con
  `D = 2·densityCap(H, ε)^H` y `τ` constante o `τ(n) = (log log n)^{−b}` (Part035:1669–1670).
- `Pretrial`: Part034 y Part035; `Pretrial.room`: Part034:1070 (`hpre.room`) y Part032:1584 (`hw.room`, no verifiqué
  que sea el mismo `room`).
- `densityCap_bound`, `tagFactor_cost`: Part035:368–369. `densityCap_tiny`: Part035:1693.
- `Spec.margin`: Part036:245. `blockCount`, `tagNumber`, `ReplayBudget`: Part035.
- `Packet.Sized`: Part032:603, Part034:983 y 1061, Part035:566. `MatrixPass.base/baseOn/visitOn`: Part032, Part034.
  `Engine.bounds`: Part035:956 (`(d x).bounds`). `pass_of_tests`, `equipped`: Part035.
- Sin uso fuera de Part030 según grep por nombre: `prepared_eventually`, `choices_eventually`, `explicit_prepared`
  (lo usa `pretrial_eventually` adentro), `probability_budget` (ídem), `online_packets`, `resampled_failure`,
  `seed_density`, `provides`. PARCIAL: el grep fue por nombre corto; un uso vía notación de punto se me puede escapar.

## 6. Dónde se pierde cuantitativamente

- **l. 694 y 703 — `densityCap^H`, doble exponencial en los parámetros chicos.** `log D = H·[(H+1)(2 + 100/ε) + (H+1)²]`
  con `1/ε = 10⁵ J/ρ` y `J ≈ 4(A+1)·4096·H(w+1)/τ`. O sea `log D ≈ 1,6·10¹¹·(A+1)·H³(w+1)/(ρτ)`. Y l. 596 pide
  `log D ≤ k^{1/3} ≈ (AL)^{1/3}`. **Esto fuerza `H³(w+1)/τ ≲ 10^{−11} ρ L^{1/3}`**: es la restricción más dura del
  archivo sobre `H` (cuenta mía sobre las definiciones leídas; no compilada).
- **l. 348, 544 — `η = exp(−k^{1/3})`.** El `1/3` es arbitrario: sólo se usa `1/3 < 15/16` (l. 593) y `1/3 < 1`
  (l. 595). Fija cuánto `log D` se tolera.
- **l. 264, 276 y Part029:830 — `Z = exp(τL/4096)` contra `(1+Hk)^{T·J·J}`.** Pide `T·J²·log(1+Hk) ≤ τL/4096`. Con
  `T ≥ 30 k^{31/32}` (l. 779, de `Ready.errors`) y `T·J ≤ k` da `J ≲ k^{1/32}` y además
  `J² ≲ τ L^{1/32}/(4096·30·A^{31/32}·log L)`. Como `J ≥ 16384(A+1)H/τ`, sale **`H² ≲ τ³ L^{1/32}/log L`** salvo
  constantes: más dura que la de `densityCap` en el exponente de `L` (`1/64` contra `1/9` para `H`). Cuenta mía, sin
  compilar; la cota de `T` la cotejé con `Ready.errors` y `Ready.sender_bound` (Part028:1962–1973).
- **l. 49–50 — `k^{1/128}`.** `max(128, 2/ρ, 1/σ, 1/τ) ≤ k^{1/128}` exige `k ≥ 128^{128} ≈ 10^{270}`, o sea
  `L ≳ 10^{270}/A` y `n ≥ exp(10^{270}/A)`. Con `τ = (log log n)^{−b}` no agrega nada asintóticamente, pero es el umbral
  numérico explícito más grande que se lee en el archivo.
- **l. 43 — error de pool `k^{−1/32}`** y **l. 771 — `k^{−1/32} ≤ ε/3 = ρ/(3·10⁵ J)`**: otra vez `J ≲ k^{1/32}`.
- **l. 106, 114 — `Z^{50}` → `Z^{44}`.** Seis factores de `Z` gastados en `N, |Pairs| ≤ N², |M|, C, D, |H|`. Sin
  pérdida real: 50 es holgura libre (sólo sube el 4096).
- **l. 733–738 — `log x ≤ x − 1` tres veces** para acotar `−log κ ≤ 100/ε`, `log(N+1)`, `log N`. Convierte un
  `log(1/ε)` en `1/ε`: **pérdida exponencial** en `densityCap` (ver §7.1).
- No hay factoriales en el archivo (grep de `factorial` y `!`). Hay `N^N` (l. 717), absorbido en `(H+1)²`.
- **l. 56 (consume Part029:636–637) — `bank_small` y `labels_small`:** `3f ≤ k^{1/128}` y `Q·R·J + 2 ≤ k^{1/128}`,
  con `f ≥ 100(4·E·Q·R·J + …)` (Part029:634). Con `Q ≈ 16H⁶·10⁴/ε³ ≈ 1,6·10^{20} H⁶J³/ρ³` y `J ∝ H/τ`, sólo
  `labels_small` ya da `H^{10}/τ⁴ ≲ L^{1/128}`, es decir **`H ≲ L^{1/1280}`** salvo constantes y `τ`. Es, de lo
  que leí, la restricción más dura sobre `H`, y **entra a Part030 por `Choices.prepare`** (l. 46–58), que es quien
  necesita el banco chico frente a `k^{1/128}`. Cuenta mía, sin compilar; el exponente exacto depende de `R`
  (`R ≥ 2 log(2000k)/rate θ J H + 1`, Part029:627), que no desarrollé.
- **Segunda mitad, tres pérdidas exponenciales leídas en el enunciado:**
  `testsCost = Σ_i 2^{n·|J i|}·e_i` (l. 1633) y `cost_bound: testsCost ≤ |P|·2^{n·D}·b` (l. 1671–1673): unión sobre
  todas las historias de bits, `2^{n·D}` con `n` marcas y `D` el largo máximo de tipo;
  `terminal_mass: γ^{n·|P|} ≤ prob(matchesRows)` (l. 1964–1966) y `terminal` pide `η ≤ γ^{n·|P|}` y devuelve una
  ley con densidad `≤ 2/η` (l. 1978–1983): **el costo de densidad es `γ^{−n|P|}`**, que es de donde sale la forma
  `densityCap^H` aguas abajo (inferencia mía por la forma; no seguí la instanciación en Part032/035).

## 7. Tres cambios baratos

1. **`densityCap` con `log(1/ε)` en vez de `100/ε` (l. 694, 723–725).** Lo que se acota es
   `2^N·2·κ^{−N}·(N+1)κ^{−1}·N^N`, cuyo logaritmo es `(N+1)·log(100/ε) + O(N log N)`. La definición pone
   `(H+1)·100/ε`. Cambiarla a `exp((H+1)(2 + log(100/ε)) + (H+1)²)` baja `log D` de `≈ H²·10⁷J/ρ` a
   `≈ H²·log J + H³`. Costo: rehacer `densityCap_tiny` (l. 701) y `densityCap_bound` (l. 714), y ver que
   Part035:368–369 sólo usa la cota. PARCIAL: no compilé; puede que `densityCap` se use en otro lado con la forma
   actual (grep: sólo Part030 y Part035).
2. **`η = exp(−k^{1/3})` → `exp(−k^{a})` con `a < 15/16` (l. 348, 476, 593).** El `15/16` viene de
   `t·k^{31/32}` con `t = k^{−1/32}`. Subir `a` de `1/3` a, digamos, `9/10` relaja l. 596 a `log D ≤ k^{9/10}`.
   Hay que revisar `budget_pool` (l. 569: necesita `2(A+1)k^a ≤ k`, vale) y quién consume `η` aguas abajo (no lo miré).
3. **El `4096` y el `50` (l. 201, 264).** Sólo se usa `50 ≥ 6 + ε`: con `Z^{-8}` en lugar de `Z^{-50}` y el mismo
   margen, el factor de `τL` en el presupuesto de mensajes mejora en constante (≈ 6×). No cambia exponentes: es el
   menos valioso de los tres.

Ninguno de los tres toca la restricción de mensajes `(1+Hk)^{T·J·J} ≤ exp(τL/4096)` (Part029:830), que por la
cuenta de §6 es más dura que `densityCap`, ni la de `labels_small`/`bank_small` (`≤ k^{1/128}`), que es la más dura
de las tres. Leí `Ready` (Part028:1962) y `Scheduled` (Part029:625): `T ≥ 30k^{31/32}` sale de `errors` como en
l. 779–785, y `T·J·H ≤ k` es `sender_bound`. **Consecuencia para elegir dónde atacar:** mejorar `densityCap` (7.1)
no sube `H` mientras `1/128` y `messages` sigan como están; el `1/128` vive en `prepare_set` (Part029:1989) y
`control_power` (Part028:1653), no acá.

## 8. Cobertura

- El archivo tiene **96 `theorem`** y **58 `def`/`structure`/`abbrev`** (conteo por grep de cabeceras, 24 secciones).
- Leídos enteros, con prueba: los **37 teoremas y 7 definiciones** de l. 1–824.
- De l. 825–2189 (59 teoremas, 51 definiciones): cabeceras de todos, y enunciado completo de `testsCost`,
  `resampled_failure`, `cost_bound`, `terminal_mass`, `terminal`, `Engine.bounds`, `Sized`, `Sized.pass`. Ahí no hay
  `∀ᶠ` (los 28 caen antes de l. 628) ni `exp`/`log`; lo cuantitativo son las potencias `2^{nD}` y `γ^{n|P|}` de §6.

## Qué queda probado / qué no / primer paso que falta / siguiente paso

- **Probado:** nada nuevo. Es lectura.
- **Qué no:** las cuentas de §6 (restricciones sobre `H`) y los cambios de §7 son míos, sin compilar ni gate.
- **Primer paso que falta:** desarrollar `R`, `E`, `f` (Part029:627–635) para tener el exponente exacto de la
  restricción `≤ k^{1/128}` sobre `H`, y seguir en Part032/035 cómo `γ^{−n|P|}` se vuelve `densityCap^H`.
- **Siguiente paso concreto:** antes de tocar 7.1, mirar en `prepare_set` (Part029:1989) de dónde sale el `1/128`;
  si no se puede subir, los cambios de §7 no mueven la tasa.

ESTADO: PARCIAL — mapa de lectura: 37 de 96 teoremas leídos con prueba (l. 1–824, toda la parte con `∀ᶠ` y constantes); los otros 59 sólo por cabecera o enunciado.
