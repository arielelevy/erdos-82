# Caminos nuevos para #82 · olas 0–2 · 2026-12-14

> **Registro del 14/12 (nota agregada el 23/12).** Lo que sigue dice «#82 abierto»; ya no rige: hay prueba formal
> ajena, cualitativa (cabecera de [`MAPA.md`](../MAPA.md)). Lo posterior a esta nota:
> - T y P se cortaron en la ola 4 con sus lemas probados
>   ([`RAMA_T.md`](../review/2026-12-14/caminos/RAMA_T.md), [`RAMA_P.md`](../review/2026-12-14/caminos/RAMA_P.md)).
>   Gate de un agente el 23/12: `review/2026-12-14/caminos/GATE_A0_B0_C0_T_P.md`.
> - Esta nota omitía los tres primeros lemas del objetivo. Quedaron **refutados** en la ola 0; están abajo, en «Refutado».
> - R y V: primeros lemas probados con gate de un agente
>   ([`GATE_RV.md`](../review/2026-12-23/ramas_RV/GATE_RV.md)). Ariel aceptó esa ola con un desvío
>   ([ficha y límites](../review/factory/c540774bdffb-ola-2-a.md)).

**Procedencia.** Objetivo de Lienzo `c540774bdffb7e3a04fd420b`, en modo investigación. Lo coordinó la sesión
2ea66f36 (Claude Opus 5.5). Las autoras de las ramas fueron dos sesiones de Astra (gpt-6.3-astra):
- 01a276d8, autora de B₂ y E;
- 01a276d7, autora de A₁, D₁ y F₀, y revisora de B₂, E₁ y (P).

Todo se trabajó en papel, sin cómputo. La VM `erdos4` estuvo prendida y no se usó.

**Revisión.** Cada gate es de **un agente**: otra sesión del mismo modelo que la autora. **No hay gate multiagente.**
Las ramas parciales tienen sólo la crítica de la coordinadora.

**Estado.** #82 sigue abierto. Factory no aceptó ninguna ola ni el objetivo.

Evidencia completa en `review/2026-12-14/caminos/`:
- `CRUCE.md` es el registro cronológico.
- Las ramas están en `RAMA_*.md` y los gates en `GATE_*.md`.

## Resultados con gate de un agente

**B₂ débil, caso simétrico.** Probado con gate de un agente. Prueba en `RAMA_B2_refutacion.md` §3, gate en
`GATE_B2_E1.md`.
- Modelo de dos copias de `documentos/objetivo_2026-11-13/B/FILTRO_2.md` §3.2. El cruce `J−I−A` se reemplaza por una `B` binaria **simétrica**.
- `Δ` es la diferencia, `h` su número de entradas no nulas, y se excluye el índice de `v`.
- En la fibra diagonal mayor, de `N ≥ (n−1)/2` índices, con `ρ = min(1, max(1/N, h/N²))`, hay una submatriz
  principal de suma firmada por fila constante.
- Su orden es `M ≥ ln N/(16384·ρ·ln(e/ρ))` según la autora y `≥ ln N/(10240·ρ·ln(e/ρ))` según la reconstrucción del
  gate, desde cierto `N` absoluto.
- Consecuencia: `F(R_B − v) ≤ K ln n ⇒ h = Ω_K(n²)`.
- No hacen falta márgenes nulos ni conexión.
- **No cubre:**
  - `B` asimétrica: el testigo triangular de la ola 0 da `h = Θ(n²/log n)`;
  - la transferencia TR (Q₀ ⇒ #82) ni #82;
  - la versión fuerte de B-ES, que pierde un factor `ln(e/ε)`.
- **Exposición del revisor:** ya había leído B₂ §3 y el cruce de la ola anterior al trabajar en F₀, y lo declara.
  La revisión no es ciega.
- **Técnica nueva en el repo:** palomar sobre el patrón de conflictos con lo ya elegido, después Ramsey dentro de la
  clase de un mismo patrón, que sigue siendo de tamaño polinomial, y al final borrado del patrón común.

**E₁, lejanía modular.** Probado con gate de un agente. Prueba en `RAMA_E.md` §§2.1–2.2, gate en `GATE_B2_E1.md`.
- Sea `W` una unión de módulos de `G′`, con `|W| = N`, tamaños de módulo en `[b, B]` y densidad `ρ` de cambios
  **entre** módulos.
- Si `b → ∞`, `B = o(N)` y `ρ → 0`, entonces `F(G[W]) ≥ c·ln b·ln r`, con `r = ⌊min(N/(8B), ρ^{−1/2})⌋`.
- Los cambios dentro de los módulos son libres.
- Para una masa lineal de módulos de tamaño en `[n^δ, n^{1−δ}]`, `F ≤ K ln n` fuerza distancia `Ω(n²)`.
- La versión con un solo módulo grande equivale a #82 (`RAMA_E.md` §1), así que la masa repartida es necesaria.
- **Atribución:** la versión cualitativa sale de la diversidad de Bukh–Sudakov en la forma de Narayanan–Sahasrabudhe–
  Tomon (arXiv:1609.01705, teorema 2.2, p. 4). **No se le atribuye novedad.** La forma cuantitativa no apareció en las
  fuentes revisadas, y eso no prueba prioridad.

**(P), versión robusta de la reducción a primos.** Probado con gate de un agente. Prueba en `RAMA_E.md` §3, gate en
`GATE_P.md`.
- Si `p = o(n)` acota el ancho modular de `G′` y `h = o(n²)`, entonces
  `F(G) ≥ c·ln(n/p)·min{ln(n/p), ln(n²/h)}`.
- Con `G′ = G`, `F ≤ K ln n` fuerza un cociente primo de orden `p ≥ n·exp(−O_K(√ln n)) = n^{1−o(1)}`.
- El gate reconstruyó la prueba con `W ≥ n/3` y verificó las citas: Bukh–Sudakov, lema 2.2 y la observación que lo
  sigue; NST, teorema 2.2; y Habib–Paul, teorema 2, para la descomposición modular.
- Lo que cambia respecto de `MAPA.md`, fila 76: el primo `n^{1−o(1)}` tiene ahora una segunda vía con gate de un
  agente. La vía original de F1 §4 sigue sin revisión independiente. PRIMO-RED de F2 no cambia: le basta
  `|Q| ≥ n^{1/5}`.
- **Atribución:** la parte cualitativa ya sale de la diversidad (NST, teorema 2.2). No se afirma novedad.

## Parciales con crítica de la coordinadora, sin gate

**A₁, grupos de filas casi gemelas** (`RAMA_A1.md`). Probados:
- la extracción;
- A₁ con pares livianos en todo subconjunto grande, incluidos los emparejamientos arbitrarios;
- la concentración que exigiría una refutación.

El método de un solo bit exterior quedó refutado con testigo en la ronda 3. A₁ no se acredita.

**F₀, ensamblar A₁ con la técnica de B₂** (`RAMA_F.md`).
- Probado: el patrón vacío alcanza en la escala global.
- La vía del cociente de grupos sin pares pesados equivale a `F(X) ≥ c(log|X|)²` para todo `X`. Es más fuerte que
  #82, así que queda descartada.
- En el borde, A₁ vale si casi todos los pares de partes tienen `≤ b^C` patrones en alguna orientación. Un
  contraejemplo necesita muchos pares complejos en ambos sentidos.

**D₁, cobertura sin pérdida logarítmica** (`RAMA_D1.md`).
- Probado bajo la condición (C).
- (C) vale con `ℓ` primo si `log₂ p > (ℓ−1)(3ℓ−6)`.
- En el extremo denso, `ℓ ≥ p^{2/3+δ}`, se quita `ln k` por segundo momento.
- El régimen útil, `d ≍ k ≍ ℓ ≫ log p`, sigue abierto.

## Refutado

**Los tres primeros lemas del objetivo** (agregado el 23/12). Pruebas en `LLUVIA_astra.md`, gate de un agente en
`GATE_A0_B0_C0_T_P.md`.
- **A₀, filas parecidas.** Con `D ≤ q` no siempre quedan `q^δ` grupos de `b^δ` filas con cruces constantes. Testigo:
  emparejamientos al azar entre `q = 2^m` grupos de `m+1` filas. Sí vale la extracción con `st ≤ b/32`.
- **B₀, doble complementario.** La versión suficiente falla con `B` asimétrica: testigo triangular, `h = Θ(n²/log n)`.
- **C₀, circulantes primos con `r ≤ 2^√(log₂ p)` tramos.** No hay homogéneo de orden `p^δ` para todos. El mínimo de
  `log hom` es `Θ(√log p · log log p)`, y eso todavía da Q₀ en esa clase. C₁, con regulares no homogéneos, sigue abierto.

D₀, el criterio por defectos de un multiplicador, pasó el mismo gate: si `d < 4(p−1)/(l(l−1))`, entonces
`F(R−v) ≥ l`.

**CL**, el lema de racimos de la coordinadora (`RAMA_B2_refutacion.md` §2). Testigo: `⌈ln ln m⌉` cliques de orden
`m` con cruces Bernoulli de parámetro `1/k`, duplicados con signos opuestos. Ahí `W = O(ln N)`, pero `M = n − 2`.
El error fue aplicar Ramsey dentro de cada racimo, lo que cuesta un logaritmo.

## Qué falta para #82

Un contraejemplo tendría que estar a distancia `Ω(n²)` de toda estructura modular de ancho `n^{1−δ}`, incluidos los
cografos y las sustituciones iteradas. Además, sus cocientes primos tendrían que ser de orden `n^{1−o(1)}`. Falta
probar que un grafo determinístico así tiene `F = ω(log n)`, y ninguna rama de esta tanda lo atacó.
