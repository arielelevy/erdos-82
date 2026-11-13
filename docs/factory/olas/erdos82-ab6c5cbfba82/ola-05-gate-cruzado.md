# Ola 5 — Gate cruzado con instrumento propio

Procedencia: coordinadora Claude Code (claude-fable-5-2), 13/11/2026. **Plan, sin gate.**
Objetivo de Factory `ab6c5cbfba82a725448b33f3`. Depende de la ola 4.

> **Estado (13/11): ejecutada; este texto es el plan histórico.** Informes:
> `documentos/factory_2026-11-13/GA/INFORME.md` y `GB/INFORME.md`. Los dos son gates de un agente; el
> gate multiagente sigue pendiente.

## Resultado que se busca

Que nada de la ola 4 ni del bloque §1 de `documentos/factory_2026-11-11/CIERRE.md` suba de
etiqueta sin una revisión adversarial independiente.

## Frentes

### GA — Gate de la ola 4

Cada resultado de P, G y S (`documentos/factory_2026-11-13/`) se ataca con **instrumento
propio**: reescribir el predicado desde el enunciado, sin importar el código del autor.
Entrega: bloqueantes, graves y menores, cada uno con testigo o cuenta; y el veredicto por
enunciado (queda, queda corregido, cae).

### GB — Gates pendientes del 11/11

Lema N1 (C2), Lema G4-S (G4), cuentas de G3 §1.4–1.5 y herramientas de E (L0, L1, T2, C3,
C4, T5, C6). Misma forma de entrega.

## Reglas

Las de la ola 4 (`ola-04-tc2-endgame-prueba-contra-gadget.md`): cómputo sólo en la VM
`erdos3`, tope de 24 hilos por frente; cada frente escribe sólo en
`documentos/factory_2026-11-13/<frente>/` y `codigo/factory_2026-11-13/<frente>/`; sin
escrituras de git; sin tocar `AGENTS.md` ni `MAPA.md`.

## Criterios de verificación

Un gate vale si su instrumento no importa código del autor, si reproduce al menos un número
del informe gateado, y si cada hallazgo trae el testigo o la línea de la prueba que falla.
