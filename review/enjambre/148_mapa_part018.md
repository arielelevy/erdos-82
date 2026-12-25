# 148 · Mapa de `Part018.lean`

Autor: Claude Fable 5.2, un agente, **sin gate**. Fuente leída: `~/howe82/Conjectures/Erdos/P82/Part018.lean`,
1313 líneas, **leído entero** (sólo lectura; no se recompiló nada). Los usos posteriores salen de `grep` sobre
`Part000`–`Part036`, no de leer esos archivos.

**Resultado en una línea:** `Part018` es infraestructura de teoría de la medida (independencia, copias
independientes, igualdad en distribución) vendorizada del proyecto PFR/«Marton». **No tiene grafos, ni parámetros,
ni constantes, ni umbrales `∀ᶠ … atTop`. No hay nada que atacar acá para la tasa.**

---

## 1. Qué hace el archivo

1. Abre el bloque «Marton» de la prueba (`section SourceMartonPurePrelim`, subsecciones `MartonFile0`…`MartonFile8`):
   lemas previos de probabilidad copiados del desarrollo de PFR, renombrados donde chocaban con Mathlib
   (`Proof82MapSum`, `Proof82Pair`, `prodMkPfr`, `PFRCondIndepFun`, `pfr_pi_probability`).
2. Independencia de familias: agrupar una familia `iIndepFun` por bloques disjuntos de índices sigue siendo
   independiente (`iIndepFun.finsets`, `.finsets_comp`, `.finsetSum`, `.pi`, `.prod`).
3. `IdentDistrib`: estabilidad por condicionar, por componer con una inmersión medible, por pares y tuplas
   independientes, por mezclas finitas de medidas.
4. Existencia de **copias independientes** (2, 3, 4 y familia finita) y de **copias condicionalmente independientes**
   dado `Y` de rango finito (`condIndep_copies`), que es el lema de fondo del archivo.
5. La clase `FiniteRange` (variable aleatoria de rango finito) con su aritmética, y la desintegración finita
   `μ = Σ_x μ(X=x)·μ[|X=x]`.

Todo es exacto (igualdades de medidas, existencia de espacios); no hay ninguna desigualdad cuantitativa.

## 2. Definiciones y lemas principales (20 de 90 declaraciones)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 5 | `Proof82MapSum` (abbrev) | Alias de `map_sum`, para reescribir `map` de una suma finita de medidas. |
| 26 | `Measure.pfr_pi_probability` | El producto finito `Measure.pi μ` de probabilidades es probabilidad. |
| 30 | `Measure.pi_pi_set` | `pi μ (pi t s) = ∏_{i∈t} μ_i(s_i)` para un subconjunto `t` de coordenadas. |
| 45 | `Measure.map_eval_pi` | La marginal `i` de `pi μ` es `μ_i`. |
| 61 | `Kernel.iIndepFun.finsets` | Si `f` es `iIndepFun` (versión kernel) y los `S_j` son disjuntos dos a dos, las tuplas `(f_i)_{i∈S_j}` son independientes en `j`. |
| 216 / 223 | `iIndepFun.finsets`, `.finsets_comp` | Lo mismo para medidas, y compuesto con funciones medibles `φ_j` de cada bloque. |
| 232 / 248 | `iIndepFun.finsetSum`, `IndepFun.finsetSum` | Sumas sobre bloques disjuntos de una familia independiente son independientes (familia / par). |
| 270 | `iIndepFun.finsets_comp'` | Versión de dos bloques `S`, `S'` disjuntos: `φ(f|_S)` y `φ'(f|_{S'})` independientes. |
| 323 | `IndepFun.comp_right` | La independencia se conserva al restringir por una inmersión medible `i` de rango de medida total (`μ.comap i`). |
| 381 / 437 | `iIndepFun.pi`, `.pi'` | Una familia doble `f_{ij}` independiente sobre `Σ i, κ i` da filas `(f_{ij})_j` independientes en `i`. |
| 446 | `iIndepFun.prod` | Igual, con bloques `ST k` disjuntos dos a dos de un índice simple. |
| 463 | `iIndepFun.ae_eq` | La independencia pasa a una familia igual c.s. coordenada a coordenada. |
| 541 | `IdentDistrib.cond` | Si `(f,f')` y `(g,g')` tienen la misma ley, `f` y `g` la tienen condicionadas a `f'∈s`, `g'∈s`. |
| 606 / 624 | `IdentDistrib.prodMkPfr`, `.iprodMk` | Pares (resp. tuplas finitas) independientes con marginales de igual ley tienen igual ley conjunta. |
| 674 | `identDistrib_of_sum` | Igualdad de ley bajo cada `μ_y`, `μ'_y` con peso no nulo ⇒ igualdad bajo las mezclas `Σ w_y μ_y`, `Σ w_y μ'_y`. |
| 711 / 721 | `independent_copies`, `independent_copies_two` | Para `X`, `Y` en espacios distintos existen copias `X'`, `Y'` independientes en un mismo espacio. |
| 738 | `independent_copies'` | Lo mismo para una familia finita `(X_i)_{i∈I}`, sobre `Π i, Ω i` con `Measure.pi`. |
| 757 / 800 | `independent_copies3_nondep`, `…4_nondep` | Tres (cuatro) variables en espacios de universos distintos tienen copias conjuntamente independientes (vía `ULift`). |
| 853 / 861 | `FiniteRange` (class), `FiniteRange.toFinset` | `X` tiene rango finito; su rango como `Finset`. Cerrada por composición, par, `+`, `−`, `−·`, `n•`, sumas finitas (865–975). |
| 1016 | `sum_meas_smul_cond_fiber'` | `Σ_{x} μ(X⁻¹{x}) • μ[|X=x] = μ` para `X` de rango finito y `μ` finita. |
| 1049 | `IndepFun.identDistrib_cond` | Si `A ⊥ B` y `μ(B∈s) ≠ 0`, la ley de `A` no cambia al condicionar a `B∈s`. |
| 1061 / 1081 / 1087 | `IndepFun.cond_left`, `.cond_right`, `.cond` | `A ⊥ B` se conserva al condicionar a `A∈s`, a `B∈t` o a ambos. |
| 1127 | `PFRCondIndepFun f g h μ` (def) | `f ⊥ g` dado `h`: para `μ.map h`-casi todo `z`, `IndepFun f g (μ[|h=z])`. |
| 1152 | `condIndep_copies` | Para `X`, `Y` medibles, `Y` de rango finito y contable el codominio: existen `X₁, X₂, Y'` en un mismo espacio con `X₁ ⊥ X₂ | Y'` y `(X₁,Y') ~ (X₂,Y') ~ (X,Y)`. |
| 1287 | `condIndep_copies'` | Igual, y además si `p(X,Y)` vale c.s. entonces `p(X₁,Y')` y `p(X₂,Y')` valen **en todo punto** (se pasa al subtipo). |
| 1034 | `Proof82Pair X Y` (abbrev) | `ω ↦ (X ω, Y ω)`. |

**Conteo:** 90 declaraciones (coincide con los 90 `set_option maxHeartbeats`): 84 `lemma`/`theorem` y 6
definiciones/abreviaturas/clase (`Proof82MapSum`, `Proof82Pair`, `FiniteRange`, `FiniteRange.fintype`,
`FiniteRange.toFinset`, `PFRCondIndepFun`). Leí las 90; la tabla detalla las principales. Sin `sorry` ni `axiom`
propios (sólo `Classical.axiomOfChoice`, l. 82, 401, 481).

## 3. Constantes numéricas y parámetros

**Ninguno.** No hay exponentes, factores ni elecciones de parámetros. Lo único numérico:
- `set_option maxRecDepth 8000` / `maxHeartbeats 4000000` delante de cada declaración: presupuesto de compilación,
  sin contenido matemático.
- `Fin 2`, `Fin 3`, `Fin 4` como tipos de índices (l. 277, 772, 820) y `Bool` (l. 251).

## 4. Cada `∀ᶠ`

**No hay ningún `∀ᶠ` ni ningún `atTop` en el archivo** (PROBADO por `grep` de `∀ᶠ`, `atTop`, `Eventually`).
Aparece sólo «casi seguramente» (`∀ᵐ`, filtro `ae`), que no es un umbral en `n`:

| Línea | Forma | Condición |
|---|---|---|
| 85, 108, 118 | `∀ᵐ a ∂μ` | identidades de producto del kernel `κ a` dentro de `Kernel.iIndepFun.finsets`. |
| 161–162 | `Filter.eventually_all`, `Eventually.mono` | juntar finitas condiciones c.s. en la misma prueba. |
| 323, 565, 572, 577, 582, 1135 | hipótesis `∀ᵐ a ∂μ, a ∈ range i` | el rango de la inmersión `i` tiene medida total. |
| 620 | `filter_upwards` | `AEMeasurable.piMk`: contables igualdades c.s. |
| 1007 | `∀ᵐ x ∂(μ.map X), x ∈ toFinset X` | la ley de `X` vive en su rango finito. |
| 1128, 1131 | `∀ᵐ z ∂(μ.map h)` | definición de `PFRCondIndepFun`. |
| 1289, 1299 | `∀ᵐ ω ∂μ, p (X ω) (Y ω)` | hipótesis de `condIndep_copies'` y su traslado a `ν`. |

Para la pregunta abierta de la cabecera («que ningún `∀ᶠ` supere `exp₄`»): **`Part018` no aporta ningún umbral.**

## 5. Dependencias

**Hacia atrás.** Importa sólo `Part017` (l. 1), por la cadena lineal. Dentro del archivo no se usa ningún
identificador del desarrollo combinatorio: `grep` de `Bounty`/`Regular82` da 0. Depende, en los hechos, sólo de
Mathlib (PARCIAL: comprobado por `grep` de esos dos prefijos, no por un análisis de dependencias del compilador).

**Hacia adelante.** `Part019` lo importa. El bloque «Marton» ocupa `Part018`–`Part027` y reaparece en `Part034`
(`grep -l "Marton\|PFR\|pfr"`; `Part017` también matchea, no miré por qué). Usos por `grep` (número de líneas que
mencionan el nombre):

| Lema | Usado en |
|---|---|
| `condIndep_copies` / `condIndep_copies'` | `Part023:917` (con `p := c = a + b`), `Part024:32` (dado `X' − Y'`). |
| `independent_copies*` | `Part022` (8), `Part023` (5), `Part024` (4), `Part025` (4), `Part026` (2); `…4_nondep` en `Part022:551`, `…_two` en `Part023:1143`. |
| `iIndepFun.finsets` / `finsets_comp` | `Part021`, `Part024`, `Part025`, `Part026` (20 menciones de `finsets_comp` en éste). |
| `FiniteRange` | `Part020` (9), `Part021` (263), `Part022` (35), `Part023` (166), `Part024` (89), `Part025` (89), `Part026` (28). |
| `Proof82Pair` | `Part021` (56), `Part023` (49), `Part024` (52), `Part025` (28), `Part026` (5). |
| `PFRCondIndepFun` | `Part021` (2). |
| `pfr_pi_probability` | `Part025` (25), `Part026` (22). |
| `IdentDistrib.iprodMk` / `prodMkPfr` | `Part025`, `Part026` / `Part024`. |

Sin uso fuera de `Part018` según `grep`: `iIndepFun.pi`, `iIndepFun.prod`, `iIndepFun_iff'`, `map_eval_pi`
(sólo interno), `Finset.Ici_one`, `IndepFun.cond_left`.

## 6. Dónde se pierde cuantitativamente

**En ningún lado.** No hay exponenciales, factoriales ni potencias de logaritmo: todos los enunciados son
igualdades de medidas, independencias o existencias. La única «multiplicación» es de tamaño de espacio, no de cota:
`condIndep_copies` construye `Ω' = (α × α) × β` (l. 1198) y `independent_copies'` usa `Π i, Ω i` (l. 746); ninguno
entra en una desigualdad. Si el bloque Marton pierde algo (la constante de PFR, que es un exponente fijo), eso está
en los archivos que **usan** estos lemas (`Part021`–`Part027`), no acá.

## 7. Lugares donde un cambio barato mejoraría una cota

**Ninguno: el archivo no contiene cotas.** Lo que sí sirve para elegir dónde atacar:

1. **Descartar `Part018` (y, por construcción, toda la capa `SourceMartonPurePrelim`) de la búsqueda de umbrales y
   de pérdidas.** Es una copia de lemas de medida; tocarla no cambia ninguna tasa.
2. **El punto de entrada cuantitativo del bloque Marton está aguas abajo**: donde `condIndep_copies` se aplica
   (`Part023:917`, `Part024:32`) empieza el argumento entrópico. Quien mapee `Part023`–`Part027` debería registrar
   qué constante de PFR/Marton sale de ahí y dónde la consume la parte combinatoria (`Part034` es el candidato por
   `grep`; **ABIERTO**, no lo leí).
3. Higiene, sin efecto en cotas: seis lemas sin uso externo (lista del §5) podrían borrarse en un recorte de la
   prueba; abarata la compilación, nada más.

---

## Qué queda probado

- PROBADO (lectura completa + `grep`): `Part018.lean` no contiene ningún `∀ᶠ`/`atTop`, ninguna constante numérica
  con contenido matemático, ni ningún identificador combinatorio del proyecto.
- PROBADO (lectura): los enunciados de la tabla del §2 son los del archivo, parafraseados.

## Qué no

- PARCIAL: «depende sólo de Mathlib» se apoya en `grep`, no en el grafo de dependencias de Lean.
- PARCIAL: la tabla de usos es por nombre (`grep`); un nombre corto como `finsetSum` también matchea lemas de
  Mathlib en `Part002`–`Part010`, por eso no los listé como usuarios.
- ABIERTO: qué constante de Marton/PFR usa la prueba y en qué archivo entra a la combinatoria.

## Primer paso que falla o falta

No falla nada: el archivo no tiene contenido cuantitativo. Falta leer los consumidores (`Part021`–`Part027`,
`Part034`) para ubicar la constante de Marton.

## Siguiente paso concreto

En el mapa de `Part023`/`Part024`: anotar el enunciado que resulta de `condIndep_copies'` en `Part023:917` y
seguirlo hasta el teorema de tipo PFR; en `Part034`, anotar la línea donde ese teorema se invoca y con qué exponente.

ESTADO: PARCIAL — mapa de lectura completo: leídas las 90 declaraciones del archivo (84 lemas/teoremas y 6 definiciones), 20 entradas detalladas; `Part018` es infraestructura de medida sin constantes, sin `∀ᶠ` y sin pérdidas cuantitativas.
