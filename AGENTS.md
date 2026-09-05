# AGENTS.md — Erdős #82

**Las instrucciones operativas de este repo viven en `CLAUDE.md`. Leelo entero antes de tocar
nada; este archivo no las duplica.**

```
CLAUDE.md          ← LAS INSTRUCCIONES (estado, reglas de trabajo, trampas de infraestructura)
```

Se hace así a propósito: hasta el 04/09/2026 este archivo era una **copia** de `CLAUDE.md`, y se
desincronizó (seguía diciendo que (RAM) estaba cerrada cuando ya llevaba un mes reabierta). Una
sola fuente, sin copias.

## Lo mínimo, para no arrancar en falso

- **El problema.** Erdős #82 (Erdős–Fajtlowicz–Staton, ~1980): `F(G) = max{|U| : G[U] regular}`
  inducido, `f(n) = min{F(G) : |V| = n}`; probar `f(n)/log n → ∞`. Abierto desde ~1980.
  Es **#82**, no #81.
- **Idioma**: español rioplatense, términos técnicos en inglés cuando corresponda.
- **Orden de lectura**: `CLAUDE.md` → `PLAN_2026-08-22.md` → `MAPA.md` → `PARA_EL_QUE_SIGA.md`
  (los entierros con certificado, lo que ahorra meses).
- **Las tres reglas que más cuestan si se saltean**, y que están desarrolladas en `CLAUDE.md`:
  1. **Etiquetar todo** (Probado / Reducción / Abierto / Condicional / Medido / Cuenta) y **nunca
     sacar del repo algo con etiqueta superior a su estado interno**.
  2. **Toda idea se testea con código antes de creerla**, y el criterio de corte se fija **antes**
     de medir. «Es escritura» / «es elemental» / «ya está en la literatura» son afirmaciones que
     se testean escribiendo o leyendo el enunciado exacto.
  3. **Una decisión a la vez.** Si el pedido trae tres frentes en paralelo, parar y proponer uno.

## ⚑ Dos agentes, por turnos (desde el 05/09)

Este repo lo trabajan **Claude Code y Codex, en turnos**: **el que entra CONTINÚA y MEJORA lo que
dejó el que salió.** La regla completa está en `CLAUDE.md` (sección «Cómo trabajamos DOS
agentes»). Lo esencial:

- **Un turno, un agente**: no se escribe el mismo frente a la vez.
- **Se arranca leyendo lo del otro y se sigue desde ahí**: se toma lo probado, se ataca el
  abierto que quedó nombrado, se mejora la cota o el instrumento. No se re-deriva lo ya hecho.
- Si algo del turno anterior no cierra, **se corrige y se sigue**, con su retractación escrita.
- El **gate adversarial** se mantiene como regla del repo (antes de subir una etiqueta o de sacar
  algo afuera), con **instrumento propio**; no es un peaje de cada turno.
- Cada nota declara **quién la escribió y si está gateada**. Sin gate se dice «sin gate».
- El **mensaje de commit** describe qué se hizo: es parte del registro técnico.
- Los documentos de lectura primaria los actualiza **el que cierra el turno**, retractaciones
  incluidas.
