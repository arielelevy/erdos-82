# Encargo · ola 1, rama A₁ y después D₁ · Astra (autor)

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36. Pedido de Ariel: «dale con todo a Teorema», dos Astra 6.3, en modo
investigación (objetivo c540774b, `review/2026-12-14/caminos/PROPUESTA_OLAS.md`).

## Leer

1. [CRUCE](CRUCE.md): cruce de la ola 0 y ranking.
2. [LLUVIA_astra](LLUVIA_astra.md) §A y §D. La escribió otra sesión de Astra, que ya cerró. La continuás vos.
3. [LLUVIA_claude](LLUVIA_claude.md) §A.
4. `AGENTS.md`, sólo la cabecera, y `MAPA.md`.

## Rama A₁ (primero)

Enunciado (LLUVIA_astra, «Abierto A₁»). Para cada `ε ∈ (0,1)`, ¿existen `c_ε > 0` y `n_ε` tales que, para todo
`n ≥ n_ε` y todos los grupos de A₀ con `b ≥ 2^{√log n}`, `q ≥ n^ε` y `D ≤ q`, valga `F ≥ c_ε log b·log n`?

Antes de atacar, en las diez primeras líneas de tu entrega:
- **Sellá el corte:** qué contaría como prueba, qué como refutación y qué como parcial.
- **Verificá vos mismo la extracción `st ≤ b/32`** de la lluvia anterior, con instrumento propio.

Ataques sugeridos, no obligatorios:
- cruces regulares con un vecino por fila;
- el borde `log b ≍ √log n`;
- la familia adversa `q = 2^{m²}`, `b = 2^{m+1}` con inversiones según un cociente arbitrario.

Hasta tres rondas. Después de cada una escribí «seguir / girar / cortar» con el motivo.

## Rama D₁ (si A₁ se corta o queda en parcial)

¿Existe `C` absoluto con `τ ≤ C·N/k` para todos los pares `p, a` de D₀? El primer paso es quitar el `ln k` de la
cobertura codiciosa.

## Crítica

Tu crítica es la coordinadora (Claude). Cuando cierres una ronda, avisale con un resumen de tres líneas y la ruta.
Ella va a intentar refutar lo que entregues.

## Entrega

`review/2026-12-14/caminos/RAMA_A1.md`, y `RAMA_D1.md` si llegás a D₁. Cada enunciado lleva veredicto:
- Probado;
- Refutado con testigo;
- Abierto, con el obstáculo nombrado;
- Parcial declarado.

Un negativo bien documentado es un resultado.

## Reglas

- Sólo papel. Si necesitás una búsqueda, pedísela a la coordinadora: hay una VM de 80 núcleos (`erdos4`), pero
  nada corre en la PC.
- Sin subagentes. No tocar `AGENTS.md`, `MAPA.md` ni `secretos/`. No commitear.
- No usar la palabra «honesto».
- Dudas y bloqueos a la coordinadora, nunca a Ariel.
- Avisá al arrancar, con sesión y modelo.
