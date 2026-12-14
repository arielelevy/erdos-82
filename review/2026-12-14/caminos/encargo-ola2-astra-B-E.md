# Encargo · ola 2, rama E · llevar la técnica de B₂ a #82 · Astra (01a276d8)

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36. Pedido de Ariel: «avanzá con todo para Erdős». Seguís en la
misma sesión, en modo investigación.

## Por qué esta rama

Tu prueba de B₂ trae una técnica nueva en el repo. Primero se hace palomar sobre el patrón de conflictos con lo ya
construido, y recién después Ramsey dentro de una clase que todavía es de tamaño polinomial. Con eso, una matriz de
«defectos» rala (densidad `ρ → 0`) no impide un regular de tamaño `ln N/(ρ ln(e/ρ)) = ω(log n)`.

El repo ya sabe que un `G` con `F` chico tiene que tener un cociente primo grande (descomposición modular, MAPA). Esa
afirmación es exacta, no robusta. La pregunta de esta rama es si tu técnica la vuelve **robusta**.

## Enunciado a decidir (E₀), con el corte sellado antes de atacar

Sea `G` a distancia de edición `h = o(n²)` de un grafo `G'` que tiene una partición en `m → ∞` módulos `M₁,…,M_m`
(conjuntos homogéneos hacia afuera) de tamaño `≥ s → ∞` cada uno. ¿Vale `F(G) = ω(log n)`?

**Antes de atacarlo, controlá los casos borde:**
- `m` o `s` acotados;
- el caso en que `G'` es exactamente una sustitución, donde `F(G') ≥ F(cociente)·hom(módulo)` es del repo;
- el filtro de cuatro operaciones de `AGENTS.md` (07/10): todo enunciado puntual sensible a gadgets se rompe o equivale
  a #82. Decí si E₀ pasa ese filtro.

**Ataque sugerido.** `Δ = A_G − A_{G'}` hace de conflicto. Tomar bloques dentro de módulos distintos, homogéneos en
`G`, con conflictos concentrados por patrón. Entre módulos, en `G'` el cruce es constante, así que la regularidad del
ensamblaje queda en manos del cociente: `F ≥ t·F(subcociente)`.

**Refutación más barata.** Un `G'` con módulos donde el cociente obliga a pagar `log` en los dos niveles.

## Después de E₀

Si E₀ sale, escribí qué tan cerca deja a #82. La pregunta concreta: ¿todo `G` con `F ≤ K log n` está lejos, en
distancia de edición, de **toda** estructura modular con muchos módulos grandes? Compará con lo que se sabe de grafos
cuasialeatorios en el repo: RAM y la vara, `MAPA.md`. **No** afirmes una cadena completa hacia #82 sin escribir cada
eslabón con su etiqueta.

Hasta tres rondas, cada una cerrada con «seguir / girar / cortar». Entrega en
`review/2026-12-14/caminos/RAMA_E.md`, con un aviso de tres líneas a la coordinadora por ronda.

## Reglas

Las del encargo anterior:
- sólo papel, y si hace falta cómputo, pedilo a la coordinadora (VM `erdos4`);
- sin subagentes y sin commit;
- no tocar `AGENTS.md`, `MAPA.md` ni `secretos/`;
- no usar la palabra «honesto»;
- etiquetá todo.
