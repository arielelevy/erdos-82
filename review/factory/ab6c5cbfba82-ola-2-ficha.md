# Ola 2: Ola 4: TC-2 y endgame Q, prueba contra gadget

Objetivo: Erdős #82: halving en hosts casi-extremales (EST_σ) y teorema de equivalencia

Ficha escrita por Factory desde el registro de progreso de la ola (propuesta sin Markdown).

## Alcance

Ronda nueva pedida por Ariel («con todo a #82», blanco TC-2/endgame). Ficha estable y obligatoria: docs/factory/olas/erdos82-ab6c5cbfba82/ola-04-tc2-endgame-prueba-contra-gadget.md (leerla completa antes de empezar; prevalece sobre el alcance viejo del objetivo, incluida la frase sobre la VM sin definir). Tres frentes enfrentados: P prueba, G gadget, S buscador con poder. Cómputo sólo en la VM erdos3 (nunca en la PC local), tope de 24 hilos por frente. Cada frente escribe sólo en documentos/factory_2026-11-13/<frente>/ y codigo/factory_2026-11-13/<frente>/. Sin escrituras de git, sin tocar AGENTS.md ni MAPA.md. Nada sube de etiqueta sin gate; #82 sigue abierto.

## Por qué

Ronda nueva pedida por Ariel («con todo a #82», blanco TC-2/endgame). Ficha estable y obligatoria: docs/factory/olas/erdos82-ab6c5cbfba82/ola-04-tc2-endgame-prueba-contra-gadget.md (leerla completa antes de empezar; prevalece sobre el alcance viejo del objetivo, incluida la frase sobre la VM sin definir). Tres frentes enfrentados: P prueba, G gadget, S buscador con poder. Cómputo sólo en la VM erdos3 (nunca en la PC local), tope de 24 hilos por frente. Cada frente escribe sólo en documentos/factory_2026-11-13/<frente>/ y codigo/factory_2026-11-13/<frente>/. Sin escrituras de git, sin tocar AGENTS.md ni MAPA.md. Nada sube de etiqueta sin gate; #82 sigue abierto.

## Logros

- P - Prueba: cota inferior de F en spread acotado desde la técnica de AKS
- G - Gadget: familia infinita de spread chico con F sublineal, no sustitución
- S - Buscador con poder: movimientos que preservan grados y siembra estructurada

## Feature: P - Prueba: cota inferior de F en spread acotado desde la técnica de AKS

- Leer la sección «P — Prueba» de la ficha de la ola 4 y cumplirla.
- Leer del PDF de AKS Prop 1.5, Prop 2.2, Thm 1.2, Thm 1.3 y §4 con enunciados exactos y página.
- Atacar una cota inferior de F en hosts de spread ≤ 1 o ≤ 2 (formas a, b, c de la ficha); secundario: h1 ≥ m/2 en spread 2 sin hipótesis sobre δ.
- Entregar nota en documentos/factory_2026-11-13/P/INFORME.md con enunciados numerados, prueba o hueco nombrado, etiquetas y procedencia.

## Feature: G - Gadget: familia infinita de spread chico con F sublineal, no sustitución

- Leer la sección «G — Gadget» de la ficha de la ola 4 y cumplirla.
- Primer hito: familia infinita de spread ≤ 2 (mejor ≤ 1) con F ≤ m^(1−c), con F certificado por CP-SAT en modo decisión a varios órdenes y ley de escalado.
- Candidatas: regular más 2-factor en la mitad, bicirculantes (T_bicirc.jl sin correr), Cayley/Paley perturbado, regular aleatorio con matching borrado. No puede ser sustitución (N1).
- Todo el cómputo en la VM erdos3; entregar documentos/factory_2026-11-13/G/INFORME.md y código/datos en codigo/factory_2026-11-13/G/.

## Feature: S - Buscador con poder: movimientos que preservan grados y siembra estructurada

- Leer la sección «S — Buscador con poder» de la ficha de la ola 4 y cumplirla.
- Construir el buscador (2-swaps, siembra desde familias, presupuesto normalizado) y pasar el control de poder fijado antes de medir: reencontrar Q_t a n = 16, 20 y los mínimos exhaustivos de T a n = 10, 11.
- Con poder: min h1 y min F en spread 2, y min F en spread ≤ 1, a n = 24, 28, 32; testigos certificados por CP-SAT en modo decisión.
- Todo el cómputo en la VM erdos3; entregar documentos/factory_2026-11-13/S/INFORME.md y código/datos en codigo/factory_2026-11-13/S/.
