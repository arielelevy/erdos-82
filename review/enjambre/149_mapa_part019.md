# 149 · Mapa de `Part019.lean`

Encargo 149, objetivo `17442acd`, 24/12/2026. Fuente: `~/howe82/Conjectures/Erdos/P82/Part019.lean` (1439 líneas), leída
entera. La sesión anterior no había dejado informe; éste se hizo de cero. Las afirmaciones de dependencia salen de un
control en Lean 4.36.0 sobre los `.olean` ya compilados (script al final), no de `grep`.

**Conclusión para elegir dónde atacar la tasa: acá no hay nada que ganar.** El archivo no tiene ninguna cota,
constante ni umbral, y llega al teorema final sólo a través de `Marton.entropic_bounded` (Part026:1865).

## 1. Qué hace

1. Es biblioteca auxiliar de teoría de la medida: `section SourceMartonPureKernel`, bloques `MartonFile9` a `MartonFile21`.
2. Da fórmulas explícitas en espacios numerables para `condKernel` y `condDistrib` (núcleo y distribución condicionales).
3. Define «soporte finito» de un núcleo y prueba que se conserva por imagen, producto, composición y condicionamiento.
4. Agrega manejo de triples (`deleteMiddle`, `deleteRight`, `reverse`) y hechos sobre productos, masas puntuales y `uniformOn`.
5. Sirve para la entropía de núcleos (Part020, Part021) y, desde ahí, para el teorema de Marton (Part026). No menciona grafos,
   `F`, `n` ni logaritmos.

## 2. Definiciones y lemas principales

La columna «Final» dice si la declaración está en la clausura de dependencias de `Bounty.target`.

| Línea | Nombre | Enunciado en una frase | Final |
|---|---|---|---|
| 34 | `lintegral_eq_tsum` | En un espacio numerable, `∫⁻ f dμ = ∑' x, μ{x}·f x`. | sí |
| 73 | `condKernel_apply'` | Si la fibra `{x.2}` tiene masa no nula, `condKernel κ x s` es masa conjunta sobre masa de la fibra. | sí |
| 107 | `disintegration` | Un núcleo finito sobre `S × U` es `fst κ ⊗ₖ condKernel κ`. | sí |
| 140 | `condKernel_compProd_ae_eq` | Condicionar `κ ⊗ₖ η` devuelve `η`, c.t.p. | no |
| 183 | `condKernel_map_prodMk_left` | Condicionar tras aplicar `(s,u) ↦ (s, f(s,u))` es empujar el núcleo condicional por `f`, c.t.p. | no |
| 240 | `condDistrib_apply'` | Si `μ(Y=x) ≠ 0`, `condDistrib X Y μ x s = μ(Y=x, X∈s)/μ(Y=x)`. | sí |
| 282 / 304 | `condDistrib_fst_ae_eq`, `condDistrib_snd_ae_eq` | Las marginales de la ley de `(X,Y)` dado `Z` son las leyes de `X` y de `Y` dado `Z`, c.t.p. | sí |
| 314 | `condKernel_condDistrib_ae_eq` | Condicionar por `X` la ley de `(X,Y)` dado `Z` da la ley de `Y` dado `(Z,X)`, c.t.p. | sí |
| 425 | `map_compProd_condDistrib` | Ley de `Z` compuesta con la de `X` dado `Z` = ley de `(Z,X)`. | sí |
| 460 | `condDistrib_eq_prod_of_indepFun` | Si `(X,Z)` y `(Y,W)` son independientes, la ley de `(X,Y)` dado `(Z,W)` es el producto, c.t.p. | sí |
| 589 | `compProd_congr_ae` | `⊗ₖ` respeta la igualdad c.t.p. en los dos factores. | sí |
| 602 | `FiniteKernelSupport` (def) | Para todo `t` hay `A` finito con `κ t Aᶜ = 0`. | sí |
| 606 | `AEFiniteKernelSupport` (def) | Lo mismo para `μ`-casi todo `t`. | sí |
| 627 | `AEFiniteKernelSupport.mk` (def) | Versión de `κ` con soporte finito en todo `t`: pone una delta donde falla. | sí |
| 724 | `local_support_of_finiteKernelSupport` | Para `A` finito de parámetros hay un `B` finito que soporta todos los `κ t`, `t ∈ A`. | sí |
| 777 | `AEFiniteKernelSupport.map` | El soporte finito c.t.p. pasa a la imagen por cualquier `f`. | sí |
| 847 | `aefiniteKernelSupport_of_cond` | El soporte finito c.t.p. pasa al núcleo condicional. | sí |
| 1268 | `prod_of_full_measure_finset` | Si `A` y `B` tienen medida total, `A ×ˢ B` también en el producto. | sí |
| 1279 | `pfr_prob0_prod` | Producto de medidas «cero o probabilidad» es «cero o probabilidad». | sí |
| 1403 / 1415 | `uniformOn_apply`, `uniformOn_real_singleton` | `uniformOn s t = #(s∩t)/#s`; en un punto vale `1/#s` o `0`. | sí |

Las otras: utilidades de integral (10–44), casos puntuales de los lemas anteriores (64–99, 250–304), variantes del soporte
finito (610–993), triples (`deleteMiddle` 1027, `deleteRight` 1092, `reverse` 1143 y sus lemas hasta 1207), y medida real,
`ncard` y `uniformOn` (1218–1436).

## 3. Constantes y parámetros

**Ninguno matemático.** No hay exponentes, factores ni elecciones de tamaño. Los únicos números fijados son opciones del
compilador, repetidas antes de cada una de las 128 declaraciones: `maxRecDepth 8000` y `maxHeartbeats 4000000`. No
entran en ningún enunciado. Las hipótesis son estructurales: numerabilidad, medibilidad de puntos, medida finita o σ-finita.

## 4. Cada `∀ᶠ`

**Ninguno** (0 apariciones; tampoco `atTop` ni `Eventually` con un parámetro que crezca). Lo que hay es «casi todo punto»:
`∀ᵐ` y `=ᵐ[μ]`, por ejemplo en 143, 262, 285, 317, 465, 564, 579, 592 y 607. El `Filter.EventuallyEq` de 68, 144, 190,
263, 286, 308, 319, 374, 393, 467, 968 y 989 es ese mismo filtro de casi todo punto. No esconde ningún umbral en `n`.
Las entradas de `Part019` en `review/2026-12-23/m_listado.txt` (desde la línea 554) son de este tipo: a los
fines de los umbrales son falsos positivos.

## 5. Dependencias

**Hacia atrás: sólo Mathlib.** Importa `Part018` (línea 1), pero ninguna declaración de `Part019` usa una constante de
`Part000`–`Part018`. Control independiente: una copia con `import Mathlib` en lugar de esa línea compila con 0 errores.

**Hacia adelante.** Usos directos de los tres lemas principales, restringidos a lo que llega al teorema final:

- `condDistrib_apply'` (240): `condEntropy_eq_kernel_entropy` (Part021:358), `condRuzsaDist_of_copy` y
  `condRuzsaDist'_of_copy` (Part023).
- `disintegration` (107): `Kernel.chain_rule` (Part020:1110), la regla de la cadena de la entropía de núcleos.
- `aefiniteKernelSupport_of_cond` (847): también `Kernel.chain_rule`.

Otros usos: `condDistrib_eq_prod_of_indepFun` en `condRuzsaDist_of_indep` (Part023:664); `uniformOn_real_singleton` en
`Marton.real_uniform` (Part023); `pfr_prob0_prod`, el más repartido, en Part021 a Part025. Fuera del archivo sólo lo usan
directamente Part020 a Part025.

**Cuánto se usa.** De las 128 declaraciones, 52 están en la clausura del teorema final y 76 no. De esas 76, 32 tienen
algún uso directo en Part020–Part022 que no llega al final, y 44 no se usan fuera del archivo. Un `grep` de `map`, `fst`,
`prod` o `mk` engaña: casi todas sus coincidencias son de Mathlib.

**El cuello.** Si en el grafo de dependencias se corta `Marton.entropic_bounded` (Part026:1865), no queda **ninguna**
constante de `Part019` en la clausura de `Bounty.target`. Toda su influencia pasa por el enunciado
`Entropic m (64·m³)`.

## 6. Dónde se pierde cuantitativamente

**En ningún lado.** Los enunciados son igualdades (exactas o c.t.p.), implicaciones de medida nula, existencia de soporte
finito e instancias. No hay exponenciales, factoriales, logaritmos ni desigualdades con pérdida. Los `Finset` de soporte
son existenciales y sin cota de tamaño, pero eso no se paga: la única vía de salida es `entropic_bounded`, que no los menciona.

La pérdida de esta parte de la prueba está más adelante, en Part026: `η := 1/(32·m³)` (línea 1822), que da el factor
`2/η = 64·m³` de `dist_of_X_U_H_le` (1804), `entropic_bounded` (1865) y `ggmt` (1886). Lo consumen
Part034 (238, 256, 306, 335) y, con `m = 2` vía `exists_ggmt`, Part027:8.

## 7. Cambios baratos que mejorarían una cota

**Ninguno en este archivo**, por el punto 5: cambiar pruebas o enunciados de acá no puede tocar una cota mientras
`entropic_bounded` diga lo mismo. Dos observaciones que no son mejoras de cota:

- Limpieza: `prod_real_apply_singleton` (1262) y `Measure.prod_real_singleton` (1309) enuncian lo mismo, y hay 76 declaraciones
  prescindibles para el teorema final.
- Si se quiere tocar la constante de Marton, el lugar es la elección de `η` en Part026:1822 y su uso en `k_eq_zero` (1715).
  No analicé si admite un valor mayor ni si eso movería la tasa: queda **ABIERTO** acá.

## Qué queda probado

- **PROBADO (control en Lean):** `Part019` no depende de `Part000`–`Part018`, y en el grafo de constantes de `Bounty.target`
  sólo interviene a través de `Marton.entropic_bounded`. El mismo control da para `Bounty.target` los tres axiomas habituales.
- **Leído en la fuente:** ausencia de `∀ᶠ`, de constantes y de parámetros (puntos 3, 4 y 6).

## Qué no

- No revisé los enunciados de Part020–Part026 más allá de ubicar los usos y las líneas citadas.
- No evalué si la constante `64·m³` se puede bajar.
- «No está en la clausura» vale para esta compilación. Quitar esas declaraciones pediría además arreglar los lemas de
  Part020–Part022 que las usan.

## Primer paso que falla o falta

Nada falla. Para la tasa, lo que falta no está en este archivo.

## Siguiente paso concreto

Descartar `Part019` como blanco y tratar Part018–Part026 como una caja con salida `GGMT m (64·m³)`. Conviene confirmar con
este mismo script, cambiando el módulo, que Part018 y Part020–Part025 tampoco llegan al final por otra vía.

## Script del control

Se corrió con `LEAN_PATH` apuntando a los `.olean` de `~/howe82` y de sus paquetes, sin escribir ahí; tarda segundos. Salida:
`ggmt en target: true; 19 en target 106; de esas en ggmt 106` y `19 en target sin pasar por entropic_bounded: []`. Los 106
incluyen constantes auxiliares que genera Lean; las 52 del punto 5 son las escritas en el archivo.

```lean
import Conjectures.Erdos.P82.Part036
open Lean
run_cmd do
  let env ← getEnv
  let used (n : Name) : Array Name := match env.find? n with
    | some ci => ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with | some v => v.getUsedConstants | none => #[])
    | none => #[]
  let isP (n : Name) : Bool := match env.getModuleIdxFor? n with | some i => (`Conjectures.Erdos.P82).isPrefixOf env.header.moduleNames[i.toNat]! | none => false
  let clo (r : Name) : NameSet := Id.run do
    let mut seen : NameSet := {}
    let mut st := #[r]
    while !st.isEmpty do
      let n := st.back!
      st := st.pop
      if seen.contains n then continue
      seen := seen.insert n
      for u in used n do if isP u && !seen.contains u then st := st.push u
    return seen
  let c := clo `Bounty.target
  let g := clo `Bounty.Regular82.Marton.ggmt
  let in19 (n : Name) : Bool := (env.getModuleIdxFor? n).map (env.header.moduleNames[·.toNat]!) == some `Conjectures.Erdos.P82.Part019
  IO.println s!"ggmt en target: {c.contains `Bounty.Regular82.Marton.ggmt}; 19 en target {(c.toList.filter in19).length}; de esas en ggmt {(c.toList.filter fun n => in19 n && g.contains n).length}"
  -- cortar en ggmt/entropic_bounded: queda algo de 19?
  let cut := Id.run do
    let mut seen : NameSet := {}
    let mut st := #[`Bounty.target]
    while !st.isEmpty do
      let n := st.back!
      st := st.pop
      if seen.contains n then continue
      seen := seen.insert n
      if n == `Bounty.Regular82.Marton.entropic_bounded then continue
      for u in used n do if isP u && !seen.contains u then st := st.push u
    return seen
  IO.println s!"19 en target sin pasar por entropic_bounded: {(cut.toList.filter in19)}"
  for w in [`ProbabilityTheory.condDistrib_apply', `ProbabilityTheory.Kernel.disintegration, `ProbabilityTheory.Kernel.aefiniteKernelSupport_of_cond, `ProbabilityTheory.condDistrib_eq_prod_of_indepFun, `pfr_prob0_prod, `ProbabilityTheory.condKernel_condDistrib_ae_eq, `ProbabilityTheory.uniformOn_real_singleton] do
    let us := env.constants.map₁.toList.filterMap fun (n,_) => if isP n && !in19 n && c.contains n && (used n).contains w then some n else none
    IO.println s!"{w} <- {us}"
```

Cobertura: 128 de 128 declaraciones leídas (122 lemas o teoremas y 6 definiciones), más 4 `alias` (1336, 1337, 1346, 1347). La tabla destaca veinte filas.

ESTADO: PARCIAL — mapa de lectura completo: leídas las 128 declaraciones del archivo; no aporta ninguna cota ni umbral a la tasa.
