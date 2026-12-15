# Encargo · ola 4, camino P · patrones de B₂ dentro del primo · Astra 6.3

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36. Objetivo `c540774bdffb7e3a04fd420b`, en modo research. Pedido
de Ariel desde el celular: «dale», «lanzá Astra para revisar caminos nuevos o prometedores», «usá Dory».

## Qué atacar

`ANALISIS_CAMINOS.md` §2, camino P, que quedó segundo en el ranking de §3. El primer lema, el régimen útil, la
herramienta, la refutación más barata y el corte están ahí. El corte quedó sellado en ese archivo y no se cambia.

La pregunta: bajo `α(H[U]) ≥ b` para todo `U` con `|U| ≥ N/8`, ¿hay una unión regular de al menos
`c·ln b/(ρ·ln(e/ρ))` pares completos? El régimen que importa es `ln b ≫ ρ·ln(e/ρ)·ln N`.

Para reutilizar la técnica, leé:
- `RAMA_B2_refutacion.md` §3 (B₂ débil, con gate en `GATE_B2_E1.md`);
- `RAMA_F.md` §1 (el patrón vacío y la variante con borrado).

## Dory

Antes de atacar, buscá en el cerebro Dory **de Teorema** antecedentes sobre:
- emparejamientos inducidos;
- pares de vértices y cuadros de 2×2;
- independencia en grafos de conflictos.

Para asegurarte de que es el cerebro correcto, el MCP `dory` llamado desde `D:/Apps/Teorema` tiene que responder
`"cerebro": "teorema"`. Nunca busques con `alcance: "todos"` ni en otro cerebro.

Al cerrar, guardá en Dory **una** nota de aprendizaje en el cerebro de Teorema, con el resultado y su etiqueta. Si
Dory falla, anotá la fricción en tu entrega y seguí sin él.

## Entrega

`review/2026-12-14/caminos/RAMA_P.md`. Hasta tres rondas, cada una cerrada con «seguir / girar / cortar» y un aviso de
tres líneas a la coordinadora.

## Reglas

- Sólo papel.
- Sin subagentes y sin commit.
- No tocar `AGENTS.md`, `MAPA.md` ni `secretos/`.
- No usar la palabra «honesto».
- Etiquetá todo: Probado / Reducción / Abierto / Condicional / Medido.
