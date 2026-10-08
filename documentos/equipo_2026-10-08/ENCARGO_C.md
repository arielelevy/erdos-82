# C — adversario del halving óptimo

Modelo pedido: Codex gpt-6.1-sol. Leer RONDA.md y MAPA.md.
Propiedad: documentos/equipo_2026-10-08/C y codigo/equipo_2026-10-08/C.
Insumos: F5_computo.md, F4_selector_primo.md, datos e instrumentos F5 de la tanda anterior.

1. Continuar los hosts n=32, F=8 y n=40, F=9, contrastando primero sus certificados. No asumir un valor F por nombre de archivo.
2. Minimizar B_H(floor(spread(H)/2))/|H| bajo F≤F0; la banda simple es control secundario.
3. Antes del código fijar presupuesto, semillas apareadas, criterio, estados SAT/UNSAT/UNKNOWN y el intervalo del óptimo.
4. Comparar contra controles libre/azar sin equiparar muestras distintas ni ocultar baja aceptación. Buscar certificados del óptimo y contraejemplos estructurales.
5. Pruebas pequeñas primero. Una pesada por PC, sólo con turno; un worker, snapshot y log incremental. INFORME.md con evidencia verificable y limitaciones.
6. Aplicar pruebas-agenticas secuencial y code-review; no aceptar baselines ni hacer git.
