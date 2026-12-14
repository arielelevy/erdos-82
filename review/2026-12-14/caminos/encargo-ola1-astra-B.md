# Encargo · ola 1, rama B₂ · Astra (refutadora)

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36. Pedido de Ariel: «dale con todo a Teorema», dos Astra 6.3, en modo
investigación (objetivo c540774b, `review/2026-12-14/caminos/PROPUESTA_OLAS.md`).

B₂ es la rama prioritaria. La coordinadora (Claude) intenta **probarla**. Vos intentás **refutarla**, en paralelo.
Si en el camino ves que es verdadera, pasá a probarla y avisá.

## Leer

1. [CRUCE](CRUCE.md) §B: las hipótesis (S), (M), (F), (T), B-ES y (C).
2. [LLUVIA_astra](LLUVIA_astra.md) §B: el testigo triangular B₀ y la reducción a una componente. La escribió otra
   sesión de Astra, que ya cerró.
3. [LLUVIA_claude](LLUVIA_claude.md) §B: B-ES.
4. `documentos/objetivo_2026-11-13/B/FILTRO_2.md` §3.2: el modelo de dos copias.
5. `AGENTS.md`, sólo la cabecera, y `MAPA.md`.

## Enunciado a atacar (B₂, versión B-ES)

Sea `B₀ = J − I − A_G`, `B` binaria y `Δ = B − B₀`, con `Δ = Δᵀ` y márgenes nulos. El soporte es conexo, con
`n − O(log n)` índices (es el único caso que queda, por la reducción de Astra). Sea `h = |supp Δ|`, `ε = h/N²` y
`εN ≥ n^{1/2}`.

¿Existe siempre un `I` que evite `v`, con todas las sumas de fila de `Δ[I,I]` iguales a una misma `c`, de tamaño
`≥ c₀·(1/ε)·ln(εN)`? Basta también la consecuencia débil: con `h = o(n²)`, ¿hay un `I` así de tamaño `ω(log n)`?

## Qué hacer

1. Primero, en las diez primeras líneas, **sellá el corte**: qué testigo refuta. Por ejemplo, una familia simétrica
   con `h = o(n²)` en la que todo `I` admisible sea `O(log n)`, o una que tire la forma cuantitativa.
2. **Simetrizar el testigo B₀ no sirve** (`Δ + Δᵀ` o el duplicado): explicá por qué falla. Después buscá otras
   construcciones. Algunas ideas:
   - diseños, cuadrados latinos o Kneser como patrones de conflicto;
   - matrices de signos `z_iz_j` en bloques con corrimientos simétricos;
   - grafos de Cayley sobre `Z₂^k`.
3. Si aparece un testigo, verificá a mano sus márgenes, que `B` sea binaria, la exclusión de `v` y el máximo de `|I|`.
   Si no aparece, nombrá el obstáculo, que es insumo para la prueba.

Hasta tres rondas, cada una cerrada con «seguir / girar / cortar» y el motivo.

## Entrega

`review/2026-12-14/caminos/RAMA_B2_refutacion.md`. Cada enunciado lleva veredicto: Probado, Refutado con testigo,
Abierto con el obstáculo nombrado o Parcial declarado.

Cuando cierres una ronda, avisale a la coordinadora con un resumen de tres líneas y la ruta. No leas
`RAMA_B2_prueba.md` (el intento de prueba) hasta cerrar tu primera ronda.

## Reglas

- Sólo papel. Si hace falta una búsqueda de testigos chicos, pedísela a la coordinadora: va a la VM `erdos4`, nunca a
  la PC.
- Sin subagentes. No tocar `AGENTS.md`, `MAPA.md` ni `secretos/`. No commitear.
- No usar la palabra «honesto».
- Dudas y bloqueos a la coordinadora, nunca a Ariel.
- Avisá al arrancar, con sesión y modelo.
