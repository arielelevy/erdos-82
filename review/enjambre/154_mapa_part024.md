# 154 · Mapa de `Part024.lean`

Encargo 154, enjambre del 24/12, objetivo `17442acd`. Un agente (Fable 5.2), sin gate. Mapa de lectura.

**Fuente leída entera:** `~/howe82/Conjectures/Erdos/P82/Part024.lean` (910 líneas; 17 lemas/teoremas, 0 definiciones).
**Leído sólo por `grep` y fragmentos:** los encabezados de `Part018`–`Part023` donde están las dependencias, y los
puntos de uso en `Part025`, `Part026`, `Part027` y `Part034`. No recompilé nada (el proyecto es de sólo lectura).

## 1. Qué hace el archivo

1. Es teoría de la información pura: entropía de Shannon `H[·]` y distancia de Ruzsa entrópica `rdist` (`d[X;Y]`) de
   variables aleatorias de rango finito en un grupo abeliano `G`. No hay grafos, ni `n`, ni asintótica.
2. Es el comienzo de `section SourceMartonPureMulti / MartonFile39` (l. 3–4), que sigue en `Part025` y `Part026`:
   la cadena que termina en `Marton.ggmt : GGMT m (64·m³)` (`Part026:1887`), un teorema tipo Marton/PFR en grupos de
   `m`-torsión.
3. Primer bloque (l. 17–268): `d[X;−Y] ≤ 3·d[X;Y]`.
4. Segundo bloque (l. 271–686): desigualdades de Kaimanovich–Vershik–Madiman para sumas de variables independientes
   y la comparación `H[Σ_t X] ≤ H[Σ_s X] + Σ_t (H[X_i − X_{f(i)}] − H[X_{f(i)}])`.
5. Tercer bloque (l. 690–908): control de dilataciones enteras, `H[X − a·Y] − H[X] ≤ 4|a|·d[X;Y]`.

## 2. Lemas (los 17 del archivo; no hay definiciones)

Todos piden `G` grupo abeliano numerable con σ-álgebra discreta y variables medibles de rango finito; los que dicen
«`G` finito» piden además `[Finite G]`. `H` = `ProbabilityTheory.entropy`, `d` = `rdist`.

| # | Línea | Nombre | Enunciado |
|---|---|---|---|
| 1 | 17 | `rdist_of_neg_le` | `G` finito, `μ, μ'` de probabilidad: `d[X;−Y] ≤ 3·d[X;Y]`. |
| 2 | 271 | `kvm_ineq_I` | `Y` independientes, `i₀ ∉ s`: `H[Y_{i₀}+Σ_s Y_i] − H[Y_{i₀}] ≤ Σ_{i∈s}(H[Y_{i₀}+Y_i] − H[Y_{i₀}])`. |
| 3 | 314 | `kvm_ineq_II` | Ídem con `s ≠ ∅`: `d[Y_{i₀}; Σ_s Y_i] ≤ 2·Σ_{i∈s} d[Y_{i₀};Y_i]`. |
| 4 | 406 | `kvm_ineq_III_aux` | `X,Y,Z` conjuntamente independientes: `d[X;Y+Z] ≤ d[X;Y] + ½(H[Y+Z] − H[Y])`. |
| 5 | 424 | `kvm_ineq_III_aux'` | Lo mismo pidiendo sólo `Y ⊥ Z` (pasa a copias independientes). |
| 6 | 452 | `kvm_ineq_III` | `i₀,i₁ ∉ s`, `i₀≠i₁`: `d[Y_{i₀}; Y_{i₁}+Σ_s Y_i] ≤ d[Y_{i₀};Y_{i₁}] + ½(H[Y_{i₁}+Σ_s Y_i] − H[Y_{i₁}])`. |
| 7 | 482 | `entropy_kvm_step` | `s,t` disjuntos, `f(t) ⊆ s`, `i∈t`: `H[−Σ_{s∖f(i)}X − X_{f(i)} + X_i] − H[−Σ_{s∖f(i)}X − X_{f(i)}] ≤ H[−X_{f(i)}+X_i] − H[−X_{f(i)}]`. |
| 8 | 536 | `entropy_sum_le_entropy_neg_add` | `s,t` disjuntos: `H[Σ_t X] ≤ H[−Σ_s X + Σ_t X]`. |
| 9 | 552 | `kvm_decomposition_indep_helper` | La familia `{−Σ_s X} ∪ {X_i : i∈t}` (indexada por `Option t`) es independiente. |
| 10 | 596 | `entropy_kvm_decomposition` | Con `W = Σ_s X`: `H[−W+Σ_t X] ≤ H[−W] + Σ_{i∈t}(H[−W+X_i] − H[−W])`. |
| 11 | 639 | `ent_of_sum_le_ent_of_sum` | `s,t` disjuntos, `f(t)⊆s`: `H[Σ_t X] ≤ H[Σ_s X] + Σ_{i∈t}(H[X_i − X_{f(i)}] − H[X_{f(i)}])`. |
| 12 | 690 | `ent_sub_zsmul_le` | `X,Y,X'` independientes, `X ~ X'`, `a∈ℤ`: `H[X−(a+1)Y] ≤ H[X−aY] + H[X−Y−X'] − H[X]`. |
| 13 | 722 | `ent_sub_nsmul_le` | La versión `a∈ℕ` de 12 (por `mod_cast`). |
| 14 | 729 | `ent_of_sub_smul'` | Como 12 con `a−1` en lugar de `a+1`. |
| 15 | 777 | `ent_sub_zsmul_sub_ent_le` | `G` finito, `X ⊥ Y`, `a∈ℤ`: `H[X−aY] − H[X] ≤ 4|a|·d[X;Y]`. |
| 16 | 893 | `ent_sub_nsmul_sub_ent_le` | 15 con `a∈ℕ`. |
| 17 | 902 | `ent_add_nsmul_sub_ent_le` | `H[X+aY] − H[X] ≤ 4a·d[X;Y]`, `a∈ℕ` (15 con `−a`). |

Los tres principales, por uso posterior: `kvm_ineq_I` (2), `ent_of_sum_le_ent_of_sum` (11) y
`ent_sub_zsmul_sub_ent_le` (15).

## 3. Constantes y parámetros

El archivo no elige ningún parámetro: todo vale para todo `G`, toda familia finita y todo `a`. Constantes fijas:

- **3** en `d[X;−Y] ≤ 3d[X;Y]` (l. 19). Sale de `5/2 + 1/2 = 3` contra `3 + 2d` (l. 246–268).
- **2** en `kvm_ineq_II` (l. 317). En la prueba aparece el factor más fino `1 + (|s|−1)/|s|` (l. 391) y se redondea
  a 2 (l. 397–400).
- **½** en `kvm_ineq_III*` (l. 409, 427, 457): no es pérdida, viene de la definición de `d`.
- **4 = 1 + 3** en `H[X−Y−X'] − H[X] ≤ 4d[X;Y]` (`h3`, l. 813–819); usa el 3 de arriba.
- **4|a|** en el lema 15 (l. 779): inducción sobre `|a|` (l. 847–890) que paga `4d` por cada paso `a → a±1`.
- Técnicas, no matemáticas: `maxHeartbeats 4000000`, `maxRecDepth 8000` en cada lema.

## 4. `∀ᶠ`

**Ninguno.** `grep -c "∀ᶠ" Part024.lean` da 0; tampoco hay `atTop`, `Real.exp`, `Real.log` ni factoriales. Los
`filter_upwards` de l. 133, 136, 145, 205, 217, 221 son igualdades casi seguras (`=ᵐ`), no umbrales en `n`.
Este archivo no aporta nada a la pregunta abierta de si algún `∀ᶠ` supera `exp₄`.

## 5. Dependencias y uso

**Importa** sólo `Part023` (l. 1). Lo que usa, con el lugar donde está declarado (por `grep`):

- `Part018`: `independent_copies` (711), `independent_copies3_nondep` (757), `Proof82Pair` (1034), `condIndep_copies` (1152).
- `Part019`: `pfr_prob0_prod` (1279).
- `Part020`/`Part021`: `entropy_triple_add_entropy_le` (1581/1180), `ent_of_cond_indep` (021:1114),
  `max_entropy_le_entropy_sub` (021:1712), `max_entropy_le_entropy_sum` (021:1719).
- `Part022`/`Part023`: `rdist` (022:16, 023:45), `ent_of_diff_le` (022:201, 023:291), `diff_ent_le_rdist` (023:224),
  `independent_copies3_nondep_finiteRange` (022:495), `kaimanovich_vershik` (023:828), `kaimanovich_vershik'` (023:882).
- No encontré con mi patrón la declaración de `indepFun_of_identDistrib_pair` ni de `IdentDistrib.prodMkPfr`
  (pueden estar declaradas con otro prefijo); queda sin ubicar.

**Quién lo usa después** (`grep -w` en `Part0*.lean`):

| Lema | Usos fuera de `Part024` |
|---|---|
| `kvm_ineq_I` | `Part025:422` (`multidist_ruzsa_III'`), `Part026:1384` (`entropy_of_W_le`), `Part026:1441` (`entropy_of_Z_two_le`) |
| `kvm_ineq_III_aux` | `Part026:955` (`mutual_information_le`) |
| `kvm_ineq_III` | `Part026:1565` (`sum_of_conditional_distance_le`) |
| `ent_of_sum_le_ent_of_sum` | `Part026:1033` (`mutual_information_le`) |
| `ent_sub_zsmul_sub_ent_le` | `Part026:1456` (`entropy_of_Z_two_le`) |
| `rdist_of_neg_le`, 7–10, 12, 14 | sólo internos de `Part024` |
| `kvm_ineq_II`, `ent_sub_nsmul_le`, `ent_sub_nsmul_sub_ent_le`, `ent_add_nsmul_sub_ent_le` | **ninguno**: no se usan en el proyecto |

Camino hasta la parte de grafos: `Part026` cierra con `entropic_bounded : Entropic m (64·m³)` (l. 1865) y
`ggmt : GGMT m (64·m³)` (l. 1887), para `m ≥ 2`. `Marton.ggmt` / `exists_ggmt` se invocan en `Part027:8` (con `m = 2`)
y en `Part034:238, 256, 306, 335`. No leí esos archivos: no sé si ahí `m` es fijo o crece con `n`.

## 6. Dónde se pierde cuantitativamente

En este archivo no hay exponenciales, factoriales ni potencias de logaritmo. Las únicas pérdidas son constantes
absolutas y una dependencia lineal en `|a|`:

- l. 19: constante 3 en `d[X;−Y]`.
- l. 397–400: `1 + (|s|−1)/|s|` redondeado a 2 (lema sin uso).
- l. 813–819: `d[X;Y] + d[X;−Y] ≤ 4d[X;Y]`.
- l. 779 y 847–890: `4|a|`, lineal en `|a|`. Aguas abajo (`Part026:1450–1456`) se aplica con `a = j < m` y además se
  acota `|j| ≤ m` y `d ≤ 2·D` uniformemente: da el `8m² − 16m + 1` de `entropy_of_Z_two_le` (`Part026:1420`), que
  alimenta `4(m³ − m²)` (`Part026:1516`) y por ahí el `64·m³` final.

Todo lo de este archivo entra en la tasa de #82 sólo a través de la constante `C = 64m³` de `GGMT m`. Con `m` fijo
eso es una constante; si la reducción de `Part034` usa `m` creciente, pesaría polinomialmente en `m`. ABIERTO acá:
no lo verifiqué.

## 7. Cambios baratos posibles

1. **Sumar `4·j` en vez de acotar por `4·m`** (el lema 15 ya da `4|a|`; el redondeo está en `Part026:1450`).
   `Σ_{j} 4j·2D ≈ 4m²·D` contra `8m²·D`: bajaría a la mitad el coeficiente principal de `entropy_of_Z_two_le`.
   Sólo mejora la constante de `64m³`, no el exponente 3. PARCIAL: cuenta a mano, sin compilar.
2. **Dependencia en `|a|` logarítmica en vez de lineal** en el lema 15 (l. 847–890), por duplicación
   `a → 2a` en lugar de `a → a±1`. Es el análogo entrópico de la cota de sumas de dilatados. ABIERTO: no la
   escribí ni leí un enunciado en fuente; si valiera, `entropy_of_Z_two_le` pasaría de `O(m²)` a `O(m log m)` y el
   exponente de `m` en `GGMT` podría bajar. Sólo importa si `m` crece.
3. **Borrar o usar la forma fina de `kvm_ineq_II`** (l. 391: factor `2 − 1/|s|`). Sin efecto: el lema no se usa.

Ninguno de los tres toca los cuellos `exp₄` de la cabecera (`tilt_window`, `prior_density`, `pattern_uniform`): este
archivo no es un lugar donde atacar la tasa, salvo que `m` dependa de `n` en `Part034`.

## Qué queda probado

Nada nuevo: es un mapa. Leído en la fuente: los 17 enunciados de la tabla, las constantes de §3, la ausencia de `∀ᶠ`
y la tabla de usos de §5 (por `grep -w`, que no ve usos por notación ni por `open` con alias).

## Qué no

- No leí las pruebas de `Part025`/`Part026`/`Part034`; lo dicho sobre `64m³` sale de los enunciados y de las líneas
  `Part026:1420, 1450–1456, 1516, 1865–1887`.
- Los nombres (`MartonFile39`, `pfr_*`) sugieren que es un port del proyecto público de formalización de PFR; no lo
  cotejé con esa fuente.
- Las mejoras de §7 no están compiladas ni probadas.

## Primer paso que falla o falta

Saber si `m` en `Marton.ggmt` es fijo en `Part034:238–335`. De eso depende que este archivo importe para la tasa.

Control hecho al cierre (sólo enunciados, sin leer pruebas): `Part027:8` (`from_direct`) llama con `m = 2`;
`Part034:335` (`eventual_binary_bound`) con `m = 2`; `Part034:306` (`eventual_fixed_bound`, l. 292) con un `m ≥ 3`
que es parámetro del teorema, cuantificado **fuera** de `∀ᶠ d … ∀ᶠ n` (l. 294–297), y la constante entra por
`rankRate (entropyConstant m) B` (l. 296). `Part035:1734` lo invoca con `m = q`. O sea, en esos enunciados `m` es
fijo respecto de `n`. PARCIAL: no leí en `Part035` cómo se elige `q` ni si después se lo hace depender de otro
parámetro que crezca.

## Siguiente paso concreto

Leer `Part035.lean` alrededor de l. 1734 para ver de dónde sale `q` y cómo `entropyConstant q` entra en el umbral
`∀ᶠ d`. Si `q` es una constante absoluta, cerrar `Part024` como irrelevante para la tasa.

ESTADO: PARCIAL — mapa de lectura completo de `Part024.lean`: cubiertos los 17 lemas de 17 (0 definiciones, 0 `∀ᶠ`); las mejoras de §7 y el papel de `m` aguas abajo quedan sin verificar.
