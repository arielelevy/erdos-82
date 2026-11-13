# Ola 1 (filtrar EST): verificación documental del registro

Frente: Claude Code (claude-opus-5-5), 13/11/2026. Retoma la tarea de un frente anterior que no dejó
cambios (`git diff` limpio al empezar). Encargo documental: sin código ni cómputo nuevo, sin git de
escritura. No toqué `AGENTS.md`, `MAPA.md`, `FACTORY.md` ni los informes A–E.

## Lo hecho

- Leí completos `FACTORY.md`, `CIERRE.md` y `A/`, `B/`, `C/`, `D/`, `E/INFORME.md`. Leí las cabeceras y
  veredictos de A2, G1, G2 y E2 sólo para saber qué estado posterior cita `CIERRE.md`.
- **Informe E: entregado** (`E/INFORME.md`, 479 líneas). El registro de Factory lo daba por pendiente.
  Está incorporado a CIERRE con su etiqueta real.
- Correcciones en `documentos/factory_2026-11-11/CIERRE.md`:
  1. Cabecera: decía «13 agentes» y la lista tenía 15 frentes; ahora dice 15. Agregué que A–E están
     entregados y el enlace a la nota de verificación.
  2. §1: el gate del lema `H_r` por A (0 bloqueantes, 0 graves, 6 menores) no figuraba.
  3. §1: el teorema de equivalencia figuraba como «Autor (gate del lema)». Ahora dice «probado por A,
     sin gate propio; el lema que usa sí tiene gate (A2)». La etiqueta no sube.
  4. §1: la barrera en `θ ∈ [½,1)` figuraba sólo como de C2. Agregué su origen en la ola 1 (A §5.4 y
     C7 de E, ambos sin gate).
  5. §1: agregué filas que faltaban: lemas de B (Prop. 1, R, H-het, P, `G□K₂`), sin gate; E3e de E,
     sin gate; (Q-h) ⟺ (Q-cl) de C, con gate A2.
  6. §2, EST: aclaré que no es una refutación de la implicación (C §0) y que EST pasa a EST_σ (EST\*
     en B). El reemplazo dentro de FACTORY.md queda para la ola 2a.
  7. §2, `Q_t`: CIERRE ponía la misma etiqueta a los cruces cíclico y bent. Separé los dos casos.
     - Cíclico (D): retención ½ exacta y `F = t`, por fuerza bruta en `t = 4..12`; sin casi-gemelos.
     - Bent (E): sólo sin gemelos (los casi-gemelos no se midieron); ½ exacto a `t = 8`; `→ ½`
       condicional a un lema sin gate.
  8. §3: agregué la serie de retención mínima de D (3/4 … 6/10), los dos extremales `Q_4` de `n = 8` y
     que `n = 11` no se corrió.
  9. §6: agregué a los gates pendientes la equivalencia, los lemas de B y el censo de D. A los
     pendientes agregué E3b con `s ≥ 2` y E3d (que FACTORY §4bis listaba y CIERRE no).
- Nota hermana nueva: `documentos/factory_2026-11-11/VERIFICACION_ola1_2026-11-13.md`. Contiene:
  - el estado de cada informe;
  - la tabla cruzada informe → afirmación → estado en CIERRE, con 30 afirmaciones (coincide o corregido);
  - las rutas comprobadas;
  - lo que sigue sin gate, con su etiqueta real, y las dudas abiertas.

## Pruebas

Coteé a mano cada número que CIERRE cita de la ola 1 contra su informe de origen:
- `12.293.427` coincide con la suma de los conteos de D para `n = 4..10`;
- el rango `n ≤ 10` y `θ = ½` coinciden;
- se mantienen `2N+2n−2`, `½+1/(2r)−1/(2rn)` y `2rF(G)`;
- `21.780` pares aparece en A2;
- `32 ≤ h ≤ 43` para `Q_32` es compatible con la cota de E, `0,6875·64 = 44`.

Comprobé que existen las rutas citadas por CIERRE y por A–E, con un chequeo `-s` de 31 archivos. El
comando de abajo confirma que las fuentes y los códigos clave están versionados.

PRUEBA: git ls-files --error-unmatch documentos/factory_2026-11-11/FACTORY.md documentos/factory_2026-11-11/CIERRE.md documentos/factory_2026-11-11/PROPUESTA_modo_research_lienzo.md documentos/factory_2026-11-11/A/INFORME.md documentos/factory_2026-11-11/B/INFORME.md documentos/factory_2026-11-11/C/INFORME.md documentos/factory_2026-11-11/D/INFORME.md documentos/factory_2026-11-11/E/INFORME.md codigo/factory_2026-11-11/A/hr_gate.jl codigo/factory_2026-11-11/A/cuantificadores.jl codigo/factory_2026-11-11/B/B_hetero_Hr.jl codigo/factory_2026-11-11/B/B_censo_perfiles.jl codigo/factory_2026-11-11/C/C_presupuesto.jl codigo/factory_2026-11-11/C/C_familias.jl codigo/factory_2026-11-11/D/censo.jl codigo/factory_2026-11-11/D/datos/analisis_n4_10.md codigo/factory_2026-11-11/E/E_Qt_bent.py codigo/factory_2026-11-11/E/E_colapso.py

Resultado local: código de salida 0, los 18 archivos están versionados. La nota nueva todavía no está
versionada, así que no la incluí en la prueba.

DOCUMENTO: documentos/factory_2026-11-11/CIERRE.md
DOCUMENTO: documentos/factory_2026-11-11/VERIFICACION_ola1_2026-11-13.md

## Pendiente (fuera de alcance; no bloquea lo entregado)

- Gate multiagente de la equivalencia (M1), de la reducción `EST_σ ∧ Q ⟹ #82` (M2, Teoremas A y U) y
  del Teorema B/B⁺: es la ola 3. Hoy tienen como máximo el gate de un agente (A2, G2); la equivalencia
  no tiene gate propio.
- Gate de los lemas de B, de las herramientas de E y del censo de D: no tienen ninguno.
- Reemplazar EST por EST_σ dentro de `FACTORY.md`: es la ola 2a.
- Una discrepancia que dejé anotada y sin corregir, porque está en FACTORY §4bis y no en CIERRE. El
  paso no-halving de `H_r` figura con `θ < 1/(2r−1)` según A y con `θ < 1/(2r)` según C. Las dos son
  ciertas.
- Las dudas abiertas están listadas en §4 de la nota. Entre ellas: si EST_σ sola implica #82, el
  testigo T2 de B (sin decidir con `n ≤ 10`) y el conteo de primos a `n = 10` sin contraste externo.

RESUMEN: Coteé el cierre de la ola 1 contra sus cinco informes. Corregí nueve puntos: un conteo,
etiquetas, atribuciones y resultados que faltaban, como el de `Q_t` bent. Dejé una nota con la tabla
de verificación y la lista de lo que sigue sin gate. El informe E estaba entregado y quedó incorporado.

ESTADO: registro de la ola 1 listo para integrar
