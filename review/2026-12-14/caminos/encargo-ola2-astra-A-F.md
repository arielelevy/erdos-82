# Encargo · ola 2, rama F · ensamblar A₁ con la técnica de B₂ · Astra (01a276d7)

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36. Pedido de Ariel: «avanzá con todo para Erdős». Seguís en la
misma sesión cuando cierres D₁.

## Qué cambió

B₂ se cerró en papel con una técnica nueva (`RAMA_B2_refutacion.md` §3.1):
1. Palomar sobre el patrón de conflictos con lo ya construido.
2. Ramsey dentro de la clase de un mismo patrón, que todavía tiene tamaño polinomial.
3. Borrado del patrón común.

En A₁ dejaste anotada la ruta `F ≥ h·F(J)`, con `J` el cociente de bits entre piezas, que basta con que sea regular.

## Qué hacer (F₀)

Combiná las dos cosas para atacar A₁ en el régimen que quedó abierto: concentración de pares pesados en partes de
`q^{δ/2}` grupos.
- En tu notación, la técnica de B₂ trata los pares pesados como conflictos y elige grupos por patrón de conflictos.
- Dentro de una clase de patrón, Ramsey de tres colores (pesado, liviano-0, liviano-1) da bloques de grupos.
- Entre bloques no queda nada pesado, así que el ensamblaje sólo pide que el cociente de bits sea regular. No hace
  falta que sea constante.

Antes de atacar, sellá el corte. Escribí también qué densidad de pares pesados tolera la técnica. Globalmente es
`O(Lh²/b)`, pero en las partes concentradas es casi 1. Puede que la técnica sirva sólo fuera de esas partes, y que
dentro de ellas haya que recurrir a la escala de las filas.

Hasta tres rondas, cada una cerrada con «seguir / girar / cortar». La entrega va en
`review/2026-12-14/caminos/RAMA_F.md`. Al cerrar cada ronda, avisá a la coordinadora en tres líneas.

## Reglas

Las del encargo anterior:
- sólo papel; si hace falta cómputo, pedilo a la coordinadora (VM `erdos4`);
- sin subagentes y sin commit;
- no tocar `AGENTS.md`, `MAPA.md` ni `secretos/`;
- no usar la palabra «honesto»;
- etiquetar todo.
