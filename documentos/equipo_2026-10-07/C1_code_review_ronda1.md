# Code review — C1

Autor: Codex C1, revisión local secuencial, 2026-10-07. Sin gate independiente.
Alcance definido por el encargo: C1_ensamblaje.jl heredado,
C1_cuentas.py nuevo y C1_pruebas.json. Se revisó también C2_certificados.py,
creado durante el error de asignación y entregado a C2 sin modificar sus fuentes.

## Resultado

No se encontraron bloqueantes de código en este alcance. Las ejecuciones usan
Julia/Python locales sin paquetes nuevos, un hilo y un límite de 15 minutos.
No hay shell construido desde entradas, credenciales ni escrituras fuera de los
archivos de evidencia de la rama. Las fallas de predicado abortan con error.

Los controles verifican la jerarquía recursiva, no sólo regularidad; distinguen
F_pow2, F_B, F_Bpow2 y F_H. El resumen verifica órdenes y semillas, e informa
la pérdida más allá del redondeo. El límite UInt64/n<=24 del instrumento
heredado se valida antes de enumerar. Las probabilidades literales y LOSS se
contrastan en enteros/racionales; el float del presupuesto es sólo descriptivo.

## Limitaciones reales

- Los testigos de máximo pueden variar por el orden de iteración de Dict; las
  estadísticas máximas son independientes del desempate. No se declara igualdad
  de máscaras entre corridas como criterio de regresión.
- Assertions de Python requieren ejecución sin -O. Los comandos de la config
  no usan -O; no se presenta como librería validada para otros modos.
- No se midieron mutaciones: el árbol compartido contiene trabajo de otros y
  la propuesta no tiene aceptación humana. No se informa puntaje de mutación.
- Runner emitió salida 1 por ausencia de baseline, con dos casos salida cero.
  No se aprobó referencia ni se obtuvo PASS de compuerta.
- La demostración asintótica depende de una cita primaria y de las cuentas
  escritas en la nota. Los controles finitos no sustituyen el gate matemático.

## Correcciones de entrega

Se corrigió el enlace partido a la fuente primaria en la nota. No se tocó
AGENTS/MAPA/planes, archivos de otros ni git. La confusión C1/C2 quedó registrada
append-only en PIZARRA; C2_certificados.py queda a disposición de la terminal C2.
