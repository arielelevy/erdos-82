# 152 · Mapa de `Part022.lean`

Fuente: `~/howe82/Conjectures/Erdos/P82/Part022.lean` (683 líneas, 41 009 bytes), **leído entero**, enunciados y cuerpos.
No se compiló nada ni se editó el proyecto. Lo de otros archivos (`Part018`–`Part021`, `Part023`–`Part026`) sale de `grep`
por nombre, no de lectura: va marcado como tal.

**Resultado en una frase:** el archivo no contiene nada de grafos, ni `n`, ni `log`, ni un solo `∀ᶠ`, ni constantes
elegidas. Es infraestructura de teoría de la información (distancia de Ruzsa entrópica entre kernels) portada de la
formalización de PFR/Marton. **No hay nada que recortar acá para la tasa.**

## 1. Qué hace el archivo

1. Importa sólo `Part021` (l. 1) y tiene tres secciones: `MartonFile30` (l. 3–432), `MartonFile31` (433–597) y
   `MartonFile32` (598–683).
2. `MartonFile30`: define la distancia de Ruzsa entrópica entre medidas (`rdistm`) y entre kernels (`rdist`), y prueba
   sus propiedades básicas: fórmulas, simetría, no negatividad y **desigualdad triangular**.
3. `MartonFile31`: versiones «de rango finito» de la existencia de copias independientes (2, 3, 4 y una familia finita
   de variables), reparando en un conjunto nulo las copias que da `Part018`.
4. `MartonFile32`: en un espacio finito y discreto, la convergencia débil de medidas de probabilidad equivale a la
   convergencia punto a punto de las masas de los átomos.
5. Todo es exacto: igualdades y desigualdades de entropía sin pérdida de constantes. Sirve de base a la distancia de
   Ruzsa de variables aleatorias de `Part023` y a la cadena Marton/PFR de `Part023`–`Part026`.

## 2. Definiciones y lemas principales (20 de 32)

En `MartonFile30` rigen `G` grupo abeliano con σ-álgebra, y `T, T', T''` espacios medibles; desde l. 31, `T, T'`
numerables con singletons medibles; desde l. 49, también `G`.

| # | Línea | Nombre | Enunciado |
|---|---|---|---|
| 1 | 12 | `def rdistm` | Para medidas `μ, ν` en `G`: `H[(μ×ν) ∘ (x−y)⁻¹] − H[μ]/2 − H[ν]/2`. |
| 2 | 16 | `def rdist` | Para kernels `κ : T→G`, `η : T'→G` y medidas `μ, ν`: la integral de `rdistm (κ t) (η t')` contra `μ×ν`. |
| 3 | 20, 26 | `rdist_zero_right`, `rdist_zero_left` | `rdist` vale 0 si una de las dos medidas base es 0. |
| 4 | 34 | `rdist_eq` | Con `μ, ν` de probabilidad y soporte finito: `rdist = ∫ H[κ t − η t'] − H[κ\|μ]/2 − H[η\|ν]/2`. |
| 5 | 52 | `rdist_eq'` | Lo mismo con el primer término escrito como entropía del kernel `map (κ ×ₖ η) (x−y)` sobre `μ×ν`; pide kernels finitos. |
| 6 | 69 | `rdist_symm` | `rdist κ η μ ν = rdist η κ ν μ`. |
| 7 | 84, 103 | `rdist_zero_kernel_right/left` | Con el kernel nulo de un lado, `rdist = −H[κ\|μ]/2`. |
| 8 | 113, 142 | `rdist_dirac_zero_right/left` | Contra el kernel constante `δ₀`, `rdist = H[κ\|μ]/2`. |
| 9 | 152 | `ruzsa_triangle_aux` | Identidad de kernels de Markov: `map (κ ×ₖ η) (p.2 − p.1.2) = map (η ×ₖ snd κ) (x−y)`. |
| 10 | 165 | `abs_sub_entropy_le_rdist` | `\|H[κ\|μ] − H[η\|ν]\| ≤ 2·rdist κ η μ ν`, para kernels de Markov con soporte finito c.s. |
| 11 | 185 | `rdist_nonneg` | `0 ≤ rdist κ η μ ν`, mismas hipótesis; sale del anterior. |
| 12 | 201 | `ent_of_diff_le` | Para `κ : T→G×G`, `η : T→G` de Markov con soporte finito: `H[X−Y] ≤ H[X−Z] + H[Z−Y] − H[Z]`, con `(X,Y) ~ κ` y `Z ~ η` independiente. |
| 13 | 308, 343 | `rdist_triangle_aux1`, `_aux2` | Agregar una coordenada muda (`T''` o `T`) al espacio base no cambia la entropía del kernel diferencia. |
| 14 | 387 | `rdist_triangle` | `rdist κ ξ μ μ'' ≤ rdist κ η μ μ' + rdist η ξ μ' μ''`, kernels de Markov con soporte finito, medidas de probabilidad con soporte finito. |
| 15 | 444 | `identDistrib_of_finiteRange` | Si `X` tiene la ley de una `X₀` de rango finito, hay `X'` medible de rango finito con `X' = X` c.s. |
| 16 | 471 | `independent_copies_finiteRange` | Dadas `X, Y` de rango finito en espacios distintos, hay copias independientes de rango finito en `α×β`. |
| 17 | 495, 531 | `independent_copies3_nondep_finiteRange`, `…4…` | Lo mismo para tres y cuatro variables, en un espacio común `A`. |
| 18 | 572 | `independent_copies'_finiteRange` | Lo mismo para una familia indexada por `I` finito. |
| 19 | 623, 633, 638 | `continuous_probabilityMeasure_apply_of_isClopen`, `continuous_pmf_apply'`, `continuous_pmf_apply` | `μ ↦ μ(s)` es continua en la topología débil si `s` es abierto y cerrado; en particular `μ ↦ μ{i}` en un espacio discreto. |
| 20 | 657, 675 | `ProbabilityMeasure.tendsto_iff_forall_apply_tendsto` y `…_ennreal` | Con `X` finito y discreto: `μs → μ` débilmente ⟺ `μs{a} → μ{a}` para todo `a`. |

Quedan fuera de la tabla: `pfrProbCanLift` y `pfrFiniteCanLift` (l. 603, 608: instancias `CanLift`),
`continuous_finiteMeasure_apply_of_isClopen` (l. 614) y `tendsto_lintegral_of_forall_of_finite` (l. 646).

**Conteo:** 4 `def` y 28 `lemma`, 32 declaraciones; ningún `theorem`, `sorry` ni `axiom` en el archivo. (La versión
preliminar de este informe decía 31 lemas: era un error de conteo.)

## 3. Constantes numéricas y parámetros

- `1/2` y `1/2` en la definición de `rdistm` (l. 12): es la definición estándar, no una elección.
- Factor `2` en `abs_sub_entropy_le_rdist` (l. 170).
- Constante `1` en la desigualdad triangular (l. 393) y en `ent_of_diff_le` (l. 204–207).
- **No fija ningún parámetro**: no hay exponentes, umbrales, ni elecciones en función de `n`.
- `maxRecDepth 8000` y `maxHeartbeats 4000000` antes de cada declaración son opciones del compilador, no matemática.

## 4. Cada `∀ᶠ`

**No hay ninguno.** `grep` de `∀ᶠ`, `atTop` y `eventually` da una sola línea, la 460, y es
`Filter.eventuallyEq_of_mem`, usado para una igualdad casi segura. Lo que podría confundirse:

- `∀ᵐ` (casi seguro respecto de una medida, no «para `n` grande»): l. 320, 324, 356 y 360, todos «el punto cae en el
  producto de los soportes finitos».
- `=ᵐ[μ]` en l. 448.
- `Tendsto` sobre un filtro `L` **arbitrario** (l. 647–648, 659, 677): son enunciados de continuidad, sin umbral.

Este archivo no aporta ningún umbral a la lectura `exp₄`.

## 5. Dependencias

**Hacia atrás** (por `grep` de las definiciones; no leí esos archivos):

| Insumo | Dónde está definido |
|---|---|
| `independent_copies`, `independent_copies'`, `…3_nondep`, `…4_nondep`, `class FiniteRange` | `Part018` (l. 711, 738, 757, 800, 853) |
| `FiniteKernelSupport`, `pfr_prob0_prod` | `Part019` (l. 602, 1279) |
| `class FiniteSupport`, `entropy_map_le`, `entropy_of_map_eq_of_map`, `mutualInfo_nonneg'`, `entropy_triple_add_entropy_le'` | `Part020` (l. 21, 1177, 1196, 1317, 1530) |
| `max_entropy_le_entropy_sub_prod` | `Part021` (l. 1432) |

En l. 220 y 254 el archivo invoca `entropy_triple_add_entropy_le` y `mutualInfo_nonneg` sobre kernels; por `grep` hay
versiones con y sin apóstrofo en `Part020` y `Part021`, y no verifiqué cuál resuelve el espacio de nombres.

**Hacia adelante** (`grep` por nombre en `Part023`–`Part036`; lo importa directamente `Part023`):

| Lema de acá | Quién lo usa |
|---|---|
| `Kernel.rdist`, `rdistm` | `Part023`: l. 55 (`rdist X Y μ μ' = Kernel.rdistm …` por `rfl`), 369–375 y 498–505 (definición de `condRuzsaDist` y `condRuzsaDist'`), 405, 450, 535, 658, 726, 745, 797, 810 |
| `Kernel.rdist_symm`, `Kernel.rdist_nonneg`, `Kernel.rdist_eq'`, `rdist_zero_right/left` | `Part023`: l. 478, 490, 678, 384, 390, 515 |
| `independent_copies_finiteRange` | `Part023`: l. 231, 277, 1048 |
| `independent_copies3_nondep_finiteRange` | `Part023`: l. 344; `Part024`: l. 434 |
| `independent_copies'_finiteRange` | `Part025`: l. 323, 466, 498 |
| `continuous_probabilityMeasure_apply_of_isClopen` | `Part023`: l. 29 |

Dos precisiones sobre los tres lemas principales:

- `Kernel.rdist_triangle` y `Kernel.ent_of_diff_le` **no aparecen usados por nombre** fuera del archivo. Los
  `rdist_triangle` y `ent_of_diff_le` de `Part023` (l. 335, 291), `Part024` (l. 715, 769), `Part025` (l. 350) y
  `Part026` (l. 529) son **homónimos sobre variables aleatorias**, declarados en `Part023`, y por `grep` se prueban con
  copias independientes, no llamando a la versión de kernels.
- **Sin ningún uso fuera de `Part022`** (búsqueda en todos los `.lean` del proyecto, sin `.lake/packages`):
  `abs_sub_entropy_le_rdist` (sólo interno, l. 198), `rdist_zero_kernel_right/left`, `rdist_dirac_zero_right/left`,
  `independent_copies4_nondep_finiteRange`, `continuous_pmf_apply` y `'`, `tendsto_lintegral_of_forall_of_finite`,
  los dos `tendsto_iff_forall_apply_tendsto`, `pfrProbCanLift` y `pfrFiniteCanLift`. Es código arrastrado por el port.

La cadena sigue, por nombres de sección: `Part023` (`SourceMartonPureRuzsa`, `BalogSzemerediGowers`), `Part024`–`Part025`
(`SourceMartonPureMulti`), `Part026` (`SourceMartonPureTheorem`, `AnalyzeMinimizer`), y en `Part027` empieza otra cosa
(`SourceDirectReduction`, `SourceSelect…`).

## 6. Dónde se pierde cuantitativamente

**En ningún lado.** No hay exponenciales, factoriales ni potencias de logaritmo. Las tres desigualdades del archivo
(l. 170, 204–207, 393) tienen la constante estándar y la l. 12 es una definición. Las hipótesis de soporte finito
(`FiniteSupport`, `FiniteKernelSupport`, `FiniteRange`) son cualitativas: no entra el tamaño del soporte en ninguna cota.

Si la cadena Marton pierde algo, es más adelante (`Part023` con Balog–Szemerédi–Gowers, `Part026` con el teorema):
no lo leí y no afirmo nada sobre esos archivos.

## 7. Lugares donde un cambio barato mejoraría una cota

**Ninguno.** No hay cota con holgura que ajustar. Lo único que se puede decir del archivo, y no toca la tasa:

1. Los 12 nombres sin uso de §5 podrían borrarse sin afectar el teorema final. Es limpieza; **no lo compilé**, así
   que vale como lectura de `grep`.
2. `Kernel.rdist_triangle` (l. 387) queda aparentemente sin consumidor: la versión de variables aleatorias se prueba
   aparte. No cambia ninguna constante.

## Qué queda probado

- PROBADO (por lectura completa del archivo): `Part022.lean` no contiene `∀ᶠ`, ni parámetros dependientes de `n`, ni
  constantes numéricas fuera de `1/2`, `2` y `1`.
- PROBADO (por lectura): los enunciados de la tabla de §2 son los del archivo, con las hipótesis indicadas.

## Qué no

- PARCIAL: las dependencias de §5 son `grep` por nombre. No se resolvió el espacio de nombres ni se compiló; un uso
  por notación o por `open` con otro nombre se escaparía.
- ABIERTO para este encargo: dónde pierde cuantitativamente la cadena Marton de `Part023`–`Part026` y si esa pérdida
  entra en la lectura `exp₄`.

## Primer paso que falla o falta

Confirmar con el compilador (no con `grep`) que `Kernel.rdist_triangle` y `Kernel.ent_of_diff_le` no tienen consumidor,
por ejemplo con `#print axioms`/dependencias del teorema final en una copia del proyecto.

## Siguiente paso concreto

Para la tasa, descartar `Part022` y leer `Part026` (`SourceMartonPureTheorem`, `AnalyzeMinimizer`): ahí debería estar
la constante de Marton que consume la parte combinatoria desde `Part027`.

ESTADO: PARCIAL — mapa de lectura completo: cubiertas las 32 declaraciones del archivo (4 `def` y 28 `lemma`), 20 de ellas en la tabla; el archivo es infraestructura entrópica sin `∀ᶠ` ni pérdidas, y las dependencias hacia otros archivos son sólo por `grep`.
