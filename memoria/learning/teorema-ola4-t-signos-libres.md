---
type: "learning"
status: "current"
summary: "Probado en papel, con gate de un agente (no ciego) del 23/12/2026. B asimétrico admite M=L y hom(G)≤8 ln n con h=n²/(2L)+n."
tags: ["Erdős #82", "B asimétrico", "emparejamientos firmados", "primer momento", "transversales"]
sources: ["review/2026-12-14/caminos/RAMA_T.md", "review/2026-12-14/caminos/GATE_A0_B0_C0_T_P.md"]
id: "teorema-ola4-t-signos-libres"
fecha: "2026-12-14"
tema: "Camino T de Erdős #82 con signos libres"
procedencia: "inferido"
valido_desde: "2026-12-23"
revisar_el: "2027-01-23"
---

# Camino T de Erdős #82 con signos libres

**Probado en papel, con gate de un agente.** El gate es del 23/12/2026, de otro modelo que la autora y no ciego (`review/2026-12-14/caminos/GATE_A0_B0_C0_T_P.md`): rehízo las cuentas y no encontró fallas. No alcanza para sacar nada del repo.

Para m ≥ 5, L = ⌈log₂ m⌉, n = 2mL y v = +1 del primer bloque, el triángulo con emparejamientos firmados tiene márgenes nulos, h = n²/(2L)+n y M = L para cualquier elección. La paridad común fuerza bloques unitarios o alternancia en todo el ciclo. El corrimiento excluye ambos órdenes alternados.

**Probado, con el mismo gate.** Alguna elección da además hom(G) ≤ 8 ln n. El primer momento en transversales de los pares de cada rango y bloque usa bits distintos salvo un emparejamiento de ausencias fijas. La hipótesis de hom logarítmico no fuerza un regular superlogarítmico de parejas correspondientes completas.

**Qué deja.** El camino T queda cortado: cada bloque induce un regular de orden 2m en G, así que F ≥ 2m y no acerca #82. B₁ sigue abierto. Q₀ y #82 ya no están abiertos en su forma cualitativa: hay una prueba formal ajena recompilada el 23/12/2026 (ver `memoria/resumen/estado-erdos82.md`); TR no se probó.

Fuente del 14/12/2026 en `review/2026-12-14/caminos/RAMA_T.md`, rondas 1 y 2.
