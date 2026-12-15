# Encargo · ola 4, camino T · B asimétrico con signos libres · Astra 6.3

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36. Objetivo `c540774bdffb7e3a04fd420b`, en modo research. Pedido
de Ariel desde el celular: «dale», «lanzá Astra para revisar caminos nuevos o prometedores», «usá Dory».

## Qué atacar

`ANALISIS_CAMINOS.md` §2, camino T, que quedó primero en el ranking de §3. El enunciado, las dos preguntas, el
mecanismo de paridad y el corte están ahí. El corte quedó sellado en ese archivo y no se cambia.

1. ¿Para toda elección de σ se conservan los márgenes nulos, `h = n²/(2L) + n` y `M = L`?
2. ¿Existe `C` absoluto tal que, para cada `m` grande, alguna elección de σ y de pares libres da además
   `hom(G) ≤ C ln n`?

Contexto del testigo de partida, B₀: `LLUVIA_astra.md`, ataque 2. Del modelo: `FILTRO_2.md` §3.2, que está en
`documentos/objetivo_2026-11-13/B/`.

## Dory

Antes de atacar, buscá en el cerebro Dory **de Teorema** antecedentes sobre:
- emparejamientos firmados;
- hom en construcciones por bloques;
- primer momento con transversales.

Para asegurarte de que es el cerebro correcto, el MCP `dory` llamado desde `D:/Apps/Teorema` tiene que responder
`"cerebro": "teorema"`. Nunca busques con `alcance: "todos"` ni en otro cerebro.

Al cerrar, guardá en Dory **una** nota de aprendizaje en el cerebro de Teorema, con el resultado y su etiqueta. Si
Dory falla, anotá la fricción en tu entrega y seguí sin él.

## Entrega

`review/2026-12-14/caminos/RAMA_T.md`. Hasta tres rondas, cada una cerrada con «seguir / girar / cortar» y un aviso de
tres líneas a la coordinadora.

La paridad se resuelve primero en papel. Si queda una duda que el papel no resuelve, pedile a la coordinadora la
verificación de §4.2.1: hasta 15 minutos en `erdos4`. Vos no ejecutás nada.

## Reglas

- Sólo papel.
- Sin subagentes y sin commit.
- No tocar `AGENTS.md`, `MAPA.md` ni `secretos/`.
- No usar la palabra «honesto».
- Etiquetá todo: Probado / Reducción / Abierto / Condicional / Medido.
