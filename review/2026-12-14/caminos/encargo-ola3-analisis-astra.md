# Encargo · ola 3 · análisis de caminos posibles después de las olas 0–2 · Astra 6.3

14/12/2026. Lo encarga la coordinadora de Teorema (sesión 2ea66f36), a pedido de Ariel desde el celular: «hacé un
análisis con Astra 6.3 de posibles caminos». Objetivo de Lienzo `c540774bdffb7e3a04fd420b`, en modo research.

## Leer primero

1. `documentos/caminos_nuevos_2026-12-14.md`: el estado de las olas 0–2.
2. La cabecera de `MAPA.md` y la tabla de la tanda 2, sobre todo PRIMO-RED y la fila de (P).
3. `review/2026-12-14/caminos/CRUCE.md`, `LLUVIA_astra.md` y `LLUVIA_claude.md`: lo que ya se pensó.
4. De `AGENTS.md`, la cabecera de los objetivos 13/11 (A, B=Q₀, C=ZS) y el filtro de cuatro operaciones del 07/10.

## Qué entregar

Un análisis de caminos, **no pruebas**. Dejalo en `review/2026-12-14/caminos/ANALISIS_CAMINOS.md`, con estas partes.

1. **Dónde quedó el hueco.** Después de (P) y E₁, un contraejemplo de #82 tiene un cociente primo de orden
   `n^{1−o(1)}` y está lejos de toda estructura modular de ancho `n^{1−δ}`. Escribí con cuantificadores exactos qué
   enunciado sobre esos grafos implicaría #82. Pasalo por el filtro de cuatro operaciones: si equivale a #82,
   decilo.

2. **Entre 4 y 6 caminos candidatos.** Para cada uno:
   - el primer lema, con cuantificadores;
   - por qué no es #82 disfrazado;
   - qué herramienta de las olas 0–2 o del repo reutiliza;
   - la refutación más barata;
   - el corte, sellado antes de atacar.

   Incluí al menos estos tres, si sobreviven al filtro:
   - la técnica de patrones de conflicto de B₂ aplicada a grafos primos;
   - B₂ en el caso asimétrico, o la transferencia TR;
   - una ruta de diversidad, con Bukh–Sudakov y NST, que vaya más allá de lo cualitativo.

3. **Ranking.** Ordená los caminos por la probabilidad de un resultado que cambie `MAPA.md` en tres rondas. Justificá
   cada lugar en dos líneas.

4. **Cómputo útil en `erdos4`.** La VM tiene 80 núcleos y está ociosa. Hay dos tipos de cómputo posibles.
   - **Lo pendiente.** Estos ítems están marcados PENDIENTE-VM en `AGENTS.md`:
     - `codigo/objetivo_2026-11-13/G/gate_g.py`;
     - el `reverificar_qa` de la ola 2;
     - el censo de B: `q(13) = q(14) = 5`, circulantes primos `≤ 31`, `p = 19`;
     - el host 12-regular de 26 vértices de C.

     Leé cada script y decí qué valida, cuánto tarda aproximadamente y si alcanza con correrlo tal cual.
   - **Para los caminos nuevos.** Si alguno tiene una prueba discriminante por cómputo, definí antes de correr nada:
     - la instancia y el rango;
     - qué resultado mataría el camino y cuál lo sostendría;
     - el presupuesto.

     Una curva plana a `n` chico no decide nada. No medir `F`/`h₁` a `m ≤ 64`.

   **No corras nada.** Lo decide la coordinadora.

## Reglas

- Sólo papel y lectura.
- No ejecutes código, ni del repo ni de Charroin.
- Sin subagentes y sin commit.
- No tocar `AGENTS.md`, `MAPA.md` ni `secretos/`.
- No usar la palabra «honesto».
- Etiquetá todo: Probado / Reducción / Abierto / Condicional / Medido.

Una sola ronda. Al terminar, avisale a la coordinadora en cinco líneas.
