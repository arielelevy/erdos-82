# Propuesta para Lienzo: modo «research» en Factory

Procedencia: coordinadora de Teorema (Claude Code), 2026-11-11, por pedido de Ariel
(«Factory debía tener un modo research con mayor adaptación a este tipo de trabajos»).
Es una propuesta de producto, no un diseño: describe fricciones medidas en una sesión real y
lo que haría falta. No se tocó ningún archivo de Lienzo.

## Contexto de uso

Objetivo `ab6c5cbfba82a725448b33f3` (proyecto `teorema`, `D:\Apps\Teorema`): investigación
matemática sobre Erdős #82. Dos olas de cinco frentes Claude cada una, con cómputo en Julia y
CP-SAT. El objetivo y las olas se registraron por `POST /api/goals` y
`POST /api/goals/<gid>/progress/replan` (cambio `add`), pero las olas se corrieron fuera de
Factory, desde la sesión coordinadora, porque el flujo actual no calza con este trabajo.

## Fricciones observadas y qué pediría el modo

| # | Qué pasó | Qué haría el modo research |
|---|---|---|
| 1 | La ola 2 no existía hasta que la ola 1 tiró abajo la conjetura de partida. Tres olas planificadas de antemano quedaron viejas en una hora. | Sólo la ola siguiente es firme; las demás son «intención» editable sin replanificación formal. Al cerrar una ola, Factory pide a la coordinadora la síntesis y la propuesta de la siguiente. |
| 2 | Un frente refutó con contraejemplo certificado el enunciado que debía probar. Es una entrega completa, pero no hay `PRUEBA:` que «pase». | Cierre de tarea con veredicto: **probado / refutado con testigo / abierto con obstáculo nombrado / medido**. Un resultado negativo acredita la tarea. |
| 3 | «Aceptar la ola» no significa nada: lo que importa es el estado de cada enunciado. | Registro de **enunciados** por objetivo, cada uno con etiqueta de evidencia: sin gate, gate de un agente, gate multiagente. Nada sube de etiqueta sin el gate correspondiente; las retractaciones quedan en el historial. |
| 4 | Las mediciones se leen mal si el criterio se fija después. | Campo obligatorio «criterio de corte» por tarea de cómputo, sellado (hash y hora) antes de lanzar. |
| 5 | Hubo frentes cuyo encargo era matar lo que proponía otro, y frentes de gate con instrumento propio. No son «implementar y verificar». | Roles de frente: **propone, adversario, gate, cómputo, reducción**. El gate no puede importar el código del autor (se declara en el encargo y se chequea en el informe). |
| 6 | Los frentes lanzaron Julia y CP-SAT en la PC del usuario y la saturaron; hubo que parar todo y repetir a mano «todo en la VM» en cada encargo. | Valor del objetivo «dónde corre el cómputo» (host, usuario, clave, tope de hilos por frente) que se inyecta solo en cada encargo, con prohibición explícita de cómputo local. |
| 7 | El recurso escaso no eran sólo tokens: la VM de 80 cores consume crédito de Azure y la suscripción aloja producción ajena. | Presupuesto de cómputo por objetivo (horas de VM, costo estimado), aviso al acercarse al tope y recordatorio de desalocar al cerrar la ola. |
| 8 | El corte de cuota mató a cuatro frentes a mitad de corrida; el cómputo en la VM siguió vivo y hubo que reanudarlos a mano. | Al volver la cuota, reanudar el mismo frente con su contexto y con la lista de procesos remotos que dejó vivos (PID, log, script). |
| 9 | Redimensionar la VM reinició las corridas de dos frentes. | Registro de procesos remotos por frente, para avisar a quién afecta una acción sobre la máquina compartida. |
| 10 | Quedaron testigos y casos sin correr que no se deben perder. | Lista de «pendientes que no se descartan» por objetivo, que se arrastra sola a la ola siguiente. |
| 11 | En research no se commitea ni se publica por ola. | Cierre de ola = actualizar el mapa del proyecto y las retractaciones; commit y push opcionales y sin release. |
| 12 | Cada informe de frente es largo; la coordinadora necesita la síntesis cruzada. | Vista de ola con el veredicto de cada frente en una línea y los cruces: qué frente confirma, corrige o contradice a cuál. |

## Lo mínimo que ya ayudaría

1. Veredictos de cierre que admitan resultado negativo (fila 2).
2. Valor «dónde corre el cómputo» inyectado en los encargos (fila 6).
3. Olas futuras como intención, con la siguiente propuesta al cerrar la actual (fila 1).

## Material de referencia

- Ficha del objetivo y de las olas: `D:\Apps\Teorema\documentos\factory_2026-11-11\FACTORY.md`.
- Informes de frente (formato real de entrega): `A/`, `B/`, `C/`, `D/`, `E/`, `A2/`, `C2/`, `E2/`
  en esa carpeta.
