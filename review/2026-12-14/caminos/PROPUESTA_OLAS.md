# Erdős #82 · caminos nuevos (objetivo c540774b) · olas en modo investigación

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36 (Claude Opus 5.5). Pedido de Ariel en la terminal: «trabajá junto
con Astra 6.3 en avanzar sobre Erdős caminos nuevos», «proponele olas», «es investigación, distinto a un producto: se
puede iterar, colaborar, lanzar múltiples ramas, hacer brainstorming entre modelos». Reemplaza el orden en serie de las
fichas del 12/12 (`review/factory/c540774bdffb-ola-{1,2,3}-ficha.md`). Los tres caminos de
`review/2026-12-12/caminos-nuevos.md` siguen siendo el material de partida.

## Reglas de investigación (en lugar de la PRUEBA de producto)

- **Veredicto por rama:** probado / refutado con testigo / abierto con el obstáculo nombrado / parcial declarado.
  Un negativo bien documentado es un resultado. Es el contrato `research` que Lienzo ya tiene por API
  (`/api/goals/<gid>/factory/modo`, pendiente del 11/11).
- **Criterio de corte sellado antes de trabajar:** cada rama escribe su primer lema con cuantificadores explícitos y
  qué contaría como refutación, antes de atacarlo.
- **Dos modelos por rama:** el autor es de un modelo y el crítico del otro (Astra 6.3 y Claude). El crítico intenta
  refutar dentro de la misma ronda, no al final.
- **Iterar:** hasta tres rondas autor ↔ crítico por rama. Después de cada ronda se decide seguir, girar o cortar la
  rama, con el motivo escrito.
- **Sólo papel.** Cualquier cálculo va a la VM `erdos3` con instancia, rango y evidencia. Nada de cómputo en la PC.
  No repetir el censo ni medir `F` o `h₁` a órdenes chicos.
- **Gate:** nada sube de etiqueta sin el gate de un agente distinto de autor y crítico, con instrumento propio.

## Olas

**Ola 0 · Lluvia de ideas entre modelos (a ciegas). Entregada el 14/12** ([CRUCE](CRUCE.md)). Astra cerrado.
Primera propuesta para la ola 1: B₂ (B-ES simétrico con soporte conexo). No se acreditó ningún resultado. La ola 1
espera a que haya recursos libres.
Astra 6.3 y Claude proponen por separado, sin leer al otro:
- para cada uno de los tres caminos, el primer lema más fuerte, el corte sellado, la refutación más barata y dos o
  tres ataques concretos;
- hasta dos caminos nuevos que no estén enterrados en el repo.

Después cada uno critica la propuesta del otro y la coordinadora arma un ranking.
Entregables: `review/2026-12-14/caminos/LLUVIA_astra.md`, `LLUVIA_claude.md` y `CRUCE.md`.

**Ola 1 · en curso desde el 14/12 (noche).** Lanzada por orden de Ariel («dale con todo», dos Astra 6.3). Estado de cada rama:
- **B₂: cerrada.** La forma débil quedó probada en papel por Astra (01a276d8), con la crítica de la coordinadora y sin gate.
  Para `B` simétrica, `F(R_B−v) ≤ K ln n ⇒ h = Ω_K(n²)`.
  CL (de la coordinadora) quedó refutado.
  B-ES fuerte sigue abierto por un factor `ln(e/ε)`.
- **A₁: cortada como parcial** (Astra 01a276d7).
  Se probaron la concentración necesaria y el caso de emparejamientos.
  Falta ensamblar partes sin uniformidad exterior.
- **D₁: en curso** (Astra 01a276d7).

**Ola 1 · Ramas en paralelo.** Las dos o tres ramas mejor rankeadas en la ola 0. Candidatas:
- A, grupos de filas parecidas: el lema `D ≤ q`. Autor Astra, crítico Claude.
- B, distancia al doble complementario: `h = Ω(n²)` o la versión suficiente. Autor Claude, crítico Astra.
- C, circulantes primos con `r ≤ 2^{√log p}`. Autor Astra, crítico Claude.

Corren de a dos a la vez según la RAM, y cada rama hace hasta tres rondas.

**Ola 2 · Cruce de ramas.** Se lee lo que dejó cada rama y se buscan combinaciones (por ejemplo, la extracción de A
como estructura para las matrices de cruce de B). Se decide qué rama sigue, cuál se corta y si nace una nueva.

**Ola 3 · Gate G multiagente** sobre lo que haya llegado a «probado», con instrumento propio.

**Ola 4 · Cierre documental.** `AGENTS.md` y `MAPA.md` al día, con los negativos registrados como entierros con
testigo.

## Recursos y límites al 14/12

RAM libre 2,6 GB, C: 4,3 GB, D: 3,2 GB. La supervisora reservó el turno pesado para la ola 12 de Dory. Por eso:
- la ola 0 corre con un solo Astra, más esta coordinadora;
- no hay Play de Factory;
- el objetivo sigue sin olas registradas en Lienzo.

Las olas se registran cuando haya turno, y el modo research se activa cuando el MCP lo exponga (pedido registrado en
`D:/Apps/lienzo/PENDIENTES.md`).
