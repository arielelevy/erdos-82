---
type: "decision"
status: "current"
summary: "Objetivo c540774b (caminos nuevos para #82): olas hechas y QA final en verde el 23/12/2026. Ariel aceptó la ola 2 con un desvío. Los tres lemas iniciales quedaron refutados; nada acerca una tasa. El cierre del objetivo es de Ariel."
tags: ["Lienzo", "Factory", "Erdős #82"]
sources: ["documentos/caminos_nuevos_2026-12-14.md", "review/factory/c540774bdffb-ola-3-qa.md", "review/2026-12-14/caminos/GATE_A0_B0_C0_T_P.md", "review/2026-12-23/ramas_RV/GATE_RV.md"]
id: "objetivo-c540774b"
fecha: "2026-12-23"
tema: "Caminos nuevos para Erdős #82"
procedencia: "inferido"
decidido_por: "Ariel"
decidido_en: "2026-12-23"
valido_desde: "2026-12-23"
revisar_el: "2027-01-23"
---

# Caminos nuevos para Erdős #82

El plan del 12/12/2026 proponía tres encargos en papel: filas parecidas (A₀), distancia al doble complementario (B₀) y circulantes primos con pocos cambios de color (C₀), cada uno con revisión independiente.

**La decisión que registra esta nota** es la de Ariel del 23/12/2026: aceptó la ola 2 de Factory con un desvío (un solo frente hizo R y V, sin el reparto de modelos pedido ni adversario cruzado). Está escrita en `documentos/caminos_nuevos_2026-12-14.md` y en `AGENTS.md`. No consta en el repo quién aprobó el plan del 12/12 ni cuándo.

**Estado al 23/12/2026**, según `review/factory/c540774bdffb-ola-3-qa.md` (QA final, commit `8fa9969`):

- **Refutados** los tres lemas iniciales: A₀, B₀ (con `B` asimétrica) y C₀. Gate de un agente, no ciego: `review/2026-12-14/caminos/GATE_A0_B0_C0_T_P.md`.
- **Probados**, con gate de un agente: B₂ débil en el caso simétrico (`h = Ω(n²)`), E₁, (P) y los primeros lemas de las ramas R y V.
- **Cortados** con sus lemas probados: los caminos T y P, con el mismo gate.
- **Parciales, sin gate:** A₁, F₀ y D₁.

**Límites.** Todos los gates son de un agente. Nada de esto acerca una tasa para `F(n)` ni sale del repo sin gate multiagente. El QA final dio 3 de 3 casos en verde y la compuerta quedó en ESCALAR, no PASS: faltan aprobaciones de una persona.

El cierre explícito del objetivo en Lienzo lo decide Ariel. La nota de referencia es `documentos/caminos_nuevos_2026-12-14.md`.
