# Objetivo `17442acd`, ola 2, encargo A · cotejo 40/65, gate de 65, 68 y 69, y fe de erratas

25/12/2026. Frente A (Claude Sonnet 5.6), sin subagentes. No soy autor de 06, 39, 40, 65, 68 ni 69. **Los gates no
fueron ciegos.** Seguí el alcance nuevo de la coordinadora (sólo lectura y papel). **No prendí `erdos4`, no lancé
enjambre, no compilé y no escribí git.**

## Resultado

- **40 contra 65** (`review/enjambre/171_cotejo_40_65.md`): `1/ξ` queda **polinomial en `D/σ`**. La cota
  `exp(c·H·D)` de 65 vale sólo para la cadena con `cap_decay`; leída como barrera de la arquitectura es falsa.
  Polinomial en `C` sigue siendo lectura.
- **Gate de 65, 68 y 69** (`review/enjambre/172_gate_65_68_69.md`): 68 pasa; 65 pasa con su premisa; en 69 quedan sin
  decidir la lista de filtros de §3, la cota `exp₂` de la rama directa como cota de `N(C)` y `ε ≤ 1,9·10^{−10}`.
- **Fe de erratas** puesta al principio de 06 (cinco correcciones del gate 35) y de 39 (dos frases del gate 168).
- **La tasa con `log₄` sigue siendo lectura candidata, no teorema.** Nada subió de etiqueta por cómputo nuevo.

## Los tres cuellos y las ideas (de lo que ya está en el repo; no es trabajo nuevo, salvo la fila de `1/ξ`)

| Qué | Cuánto se sabe que mejora | Etiqueta |
|---|---|---|
| `pattern_uniform` | Con `tol` fijo, `senders` y el 27 no sacan el cuello (39, gate 168). Abierto: achicar `tol` | esa vía REFUTADA, un gate |
| `prior_density` | El orden del momento pasa a polinomial y compila (40, gate 169); `1/ξ` polinomial en `D/σ` (171). Que el umbral baje a `exp₃` o `exp₂` | Lean PROBADO, un gate; alturas PARCIAL |
| `tilt_window` | Para `η` dada el umbral no baja de altura (61); baja sólo si baja la altura de `1/η` | PARCIAL: 60 y 61 sin gate |
| Ideas hacia `n^c` | 16 rutas; ocho caídas con dos agentes; ninguna avanzó (`TANDAS_3_A_8.md`, línea 4) | PARCIAL: sin gate aparte |

## Texto que propongo (archivos de la coordinadora; no los toqué)

`MAPA.md`, en la cabecera de #82:

> 25/12, ola 2 (171 y 172, un agente, no ciego, sin compilar): 40 y 65 cotejados, `1/ξ` polinomial en `D/σ`; la cota
> exponencial de 65 es sólo de la cadena con `cap_decay`. 68 pasa; 65 y 69 con las salvedades de 172. Abiertos de los
> cuellos: `tol`, las alturas en Lean (`N(C)`), la rama `SplitLemma` y el gate de 60 y 61.

`AGENTS.md`: reemplazar «**Sin gate, PARCIAL:** … y la inversión en papel (68).» agregando: «65, 68 y 69 con gate de un
agente (172); 40 contra 65 cerrado (171)». Los umbrales explícitos en Lean (49–57, 106–115) siguen sin gate.

Para `TANDAS_3_A_8.md`, los textos están al final de 171 y 172.

## Qué no hice o no verifiqué

- El plan vigente tiene tres logros: el cotejo 40/65 (1), el gate de 65, 68 y 69 (2) y las fe de erratas (3). La ficha en disco es la vieja.
- No compilé. Lo que dice «Lean» descansa en los gates 169 y 168.
- El control de abajo es aritmética y presencia de textos: no prueba nada asintótico.
- No corrí los cinco roles de pruebas ni `code-audit` sobre el script de control; lo releí yo. No hay otro código.
- Siguen sin gate: umbrales explícitos en Lean (49–57, 106–115), 60, 61 y 67. Lo que pide Lean está en 172, «Pendientes».
- Hay cambios ajenos en el árbol (`README.md`, `docs/`, `paper/`, `historia/`): no son míos y no van en esta entrega.

## Ideas

- Riesgo: la ficha de la ola salió del plan del 24/12; conviene contrastarla con `TANDAS_3_A_8.md` antes de despachar.
- El siguiente paso que más rinde con Lean es exponer `N(C)`: sin eso ninguna tasa es teorema.

PRUEBA: python review/factory/17442acd12fd-ola-2-a-cuenta.py
OK: cuentas de 171 y 172, enunciados de 40 y fe de erratas de 06 y 39; salida 0
FALLA: review/factory/17442acd12fd-ola-2-a-cuenta.py | una cuenta de 171 o 172 mal copiada, un enunciado de Todo40 que cambia, o una fe de erratas o un ESTADO que se pierde
LOGRO: 1 | python review/factory/17442acd12fd-ola-2-a-cuenta.py
LOGRO: 2 | python review/factory/17442acd12fd-ola-2-a-cuenta.py
LOGRO: 3 | python review/factory/17442acd12fd-ola-2-a-cuenta.py
ARCHIVO: review/enjambre/171_cotejo_40_65.md
ARCHIVO: review/enjambre/172_gate_65_68_69.md
ARCHIVO: review/enjambre/06_potencia_estructura_bajo_F_chico.md
ARCHIVO: review/enjambre/39_recorte_pattern_uniform.md
ARCHIVO: review/factory/17442acd12fd-ola-2-a.md
ARCHIVO: review/factory/17442acd12fd-ola-2-a-cuenta.py
RESUMEN: 40/65 cotejados (1/ξ polinomial en D/σ; la barrera de 65 es sólo de cap_decay), gate de 65, 68 y 69 en 172, y fe de erratas en 06 y 39; la tasa con log₄ sigue siendo lectura.

ESTADO: cotejo 40/65, gate 172 y fe de erratas listo para integrar
