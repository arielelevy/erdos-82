# Gate de las ramas R y V · 23/12/2026

Revisor: teorema-A (`claude-opus-5-6`). Autor revisado: teorema-A-2 (Claude Sonnet 5.6). No intervine en R ni en V.
Es un gate de **un** agente, por lectura y rehaciendo las cuentas. No es ciego: leí las pruebas antes de rehacerlas.
Comparé los enunciados con los criterios sellados el 19/12 (`rama-R`, `rama-V`): coinciden.

## Dictamen

| Rama | Dictamen | Primer paso que falla | ¿Tiene contenido con #82 probado? | ¿Nuevo? |
|---|---|---|---|---|
| R | **Pasa: PROBADO** | Ninguno | Sí, para `hom ≤ C ln m`. Vacuo si se lo usa bajo `F ≤ K ln m` | No figura en BS, NST ni CPST según lo revisado. No busqué fuera |
| V | **Pasa: PROBADO** | Ninguno | Sólo cuando `ln b · min{…}` supera a `ln m`. Vacuo bajo `F ≤ K ln m` | No figura en esas fuentes. Es E₁ más un empaquetado |

Ninguna de las dos acerca una tasa para `F(n)`.

## R · Residuos módulo p con tamaño fijo

**Enunciado revisado.** `∀C > 0 ∃c, A > 0, m₀ ∀X` de orden `m ≥ m₀` con `hom(X) ≤ C ln m`, `∃Y ⊆ X` inducido de orden
`l ≥ cm` tal que, `∀p` primo con `3 ≤ p ≤ √ln l`, con `k = ⌊c ln l/ln p⌋` y `t = ⌈Ap²k ln p⌉`: al menos una fracción
`1 − l^{−1/4}` de las k-tuplas ordenadas S de puntos distintos cumple
`∀z ∈ F_p^k ∃T ⊆ Y∖S, |T| = t, |N_Y(x_i) ∩ T| ≡ z_i (mod p) ∀i`. Un mismo Y sirve para todos los p.

| Paso | Dictamen | Cuenta rehecha |
|---|---|---|
| Cita de diversidad | Pasa | Leí las dos fuentes. BS, Lema 2.2: exponente `1/5`, distancia dentro del inducido, `c = 1/K` y tamaño `8^{−K}n`, con `K` función de `C`. NST, Teor. 2.2: exponente fijo arbitrario |
| 1. Una fila cerca de una combinación | Pasa | Si j es el último índice con `λ_j ≠ 0`, g depende de `x₁..x_{j−1}` y de `(λ/λ_j, a/λ_j)`: `p^{j−1}·p = p^j` casos |
| 1. Pocos vértices por g | Pasa | Dos filas a menos de `εl/2` de g distan menos de `εl`. Quedan `l^{1/5}+1` |
| 1. Suma | Pasa | `k·l^c·2(l^{1/5}+1)/l ≤ 4k·l^{−0,675}` con `c ≤ 1/8`; es `≤ l^{−1/4}` para l grande |
| 2. Contracción | Pasa | `1 − cos(2πd/p) ≥ 8/p²` para `d ≠ 0`, y `1 − Σμ_a² ≥ 1 − max μ_a ≥ ε/4` |
| 2. Fourier | Pasa | `εt/p² ≥ 8k ln p`. El error es `≤ p^k·p^{−2k} ≤ 1/3`. Queda `≥ (2/3)p^{−k}` para todo z |
| 3. Sin repetir columnas | Pasa | `t = O(ln² l)`, así que `t²/(2N) = O(ln⁴ l/l)`, menor que `p^{−k}/3` porque `p^{−k} ≥ l^{−1/8}` |
| Uniformidad | Pasa | `p² ≤ ln l` acota t y k para todos los p a la vez; m₀ depende sólo de C |

**Contenido.** Bajo `hom(X) ≤ C ln m` no es vacuo: los grafos aleatorios lo cumplen para `C > 2/ln 2`. En cambio, bajo
`F(X) ≤ K ln m` con K fijo, que era el uso previsto en el primo diverso, es vacuo para m grande. Sin ese uso queda como un
hecho sobre grafos Ramsey.

**Novedad.** El insumo fuerte es de Bukh–Sudakov. El resto es contar combinaciones e invertir Fourier, que es estándar.
En el texto de BS y NST no aparecen residuos ni sumas módulo p. CPST, por lo que registra el repo, acota χ bajo
sustitución: otro tema. Eso no prueba prioridad.

**Dos extensiones que la misma prueba da, sin costo.** No cambian el dictamen.
- `p = 2` también sale: ahí la contracción vale con igualdad y el error es `≤ 1/2`.
- Vale para todo t entre `Ap²k ln p` y `c″l^{7/16}`, no sólo para el t del enunciado.

## V · Cola de bolas grandes

**Enunciado revisado.** Existe `c > 0` absoluto tal que, para toda sucesión de grafos X de orden m con b entero,
`b → ∞`, `0 < θ < α ≤ 1`, `αm/b → ∞` y `θ/α → 0`: si al menos `αm` centros x tienen
`|{y : |N(x) △ N(y)| ≤ θm}| ≥ b`, entonces eventualmente `F(X) ≥ c · ln b · min{ln(αm/b), ln(α/θ)}`.

| Paso | Dictamen | Cuenta rehecha |
|---|---|---|
| Bolas disjuntas y asignación | Pasa | Centros a más de `2θm` dan bolas disjuntas. Por maximalidad, todo z de Z queda a `≤ 2θm` de un centro |
| Partes en `[b, 2b)` | Pasa | Cada `V_x` contiene su bola, así que `\|V_x\| ≥ b`. Dos partes con el mismo centro no molestan |
| Cruce casi constante | Pasa | `Pr[f≠g] − Pr[f≠1] = (1−σ)(2π−1) ≥ 0` si `π ≥ 1/2`. Luego `#{A≠β} ≤ 2r_ij + r_ji` |
| Suma | Pasa | Para u fijo, las filas de u y de su centro difieren en `≤ 2θm`. Da `Σr ≤ 2θmN` y `h_W ≤ 4θmN` |
| Hipótesis de E₁ | Pasa | G′ se define en W: interiores de X y cruces constantes. `b → ∞`, `2b = o(N)`, `ρ ≤ 8θ/α → 0` |
| E₁ | Pasa | Releí su §2.1. El borrado total es `8ρr²t ≤ 8t = o(rt)`. Ya tenía gate de un agente |
| Tasa | Pasa | `ln r ≥ ½min{…} − O(1)`, y el mínimo tiende a infinito |

El ejemplo del autor también cierra: `ln b = u^{2/3}` y `min = √u`, o sea `u^{7/6}` con `u = ln m`.

**Contenido.**
- **Vacuo:** «bajo `F ≤ K ln m`, menos de `αm` centros tienen b vecinos cercanos». Con #82, esa hipótesis no se cumple
  para m grande. El autor lo dice.
- **Superado:** si `ln b · min{…} = O(ln m)`, la conclusión ya sale de Ramsey, salvo la constante.
- **Queda:** cuando `ln b · min{…}/ln m → ∞`, V da una tasa explícita bajo su hipótesis. La prueba de Howe no da tasa.
- **Techo:** el producto nunca pasa de `ln² m`. Leído al revés, sólo informa sobre grafos con `F ≤ c ln² m`, y el repo no
  tiene ninguno: su mejor techo es `O(√n)`.

**Novedad.** BS y NST trabajan con radio lineal y pasan a un inducido; V usa radio decreciente sobre todo X. La prueba del
Lema 2.2 de BS ya extrae conjuntos de casi gemelos uno tras otro, así que la idea es cercana. No es una mejora de esos
resultados al mismo radio. El corte sellado no se aplica, porque los parámetros son móviles.

## Controles propios

`python review/2026-12-23/ramas_RV/gate_rv_controles.py`: rc 0, fallas 0, unos 2 s, biblioteca estándar.
- **V, cruce:** exhaustivo en toda matriz de hasta 3×3, 2×4 y 4×2, con toda f y toda g. La cota `2r_ij + r_ji` se alcanza.
- **V, agrupamiento completo:** cuatro ampliaciones ruidosas de orden 180 a 200. Bolas, tamaños y `h_W ≤ 4θmN` cumplen, con
  mucha holgura.
- **R, paso 1:** `k = 2`, `p = 3` y `5`, en grafos con casi gemelos. Hay tuplas malas y nunca superan la cota por historia.
  Mi primera versión usaba Paley y no ejercitaba nada, porque no había tuplas malas; la cambié.
- **R, paso 2:** distribución exacta con `k = 2`. Todo residuo tiene probabilidad `≥ (2/3)p^{−k}`.

Son casos chicos: controlan identidades y constantes, no la asintótica.

## Límites
- Falta un segundo revisor. Este gate no alcanza para sacar R o V del repo.
- No rehíce la prueba del Lema 2.2 de BS: cotejé su enunciado y la observación sobre el exponente.
- CPST lo tomé de las notas del repo, sin releer el artículo. No hubo búsqueda bibliográfica nueva.
- No edité RAMA_R, RAMA_V ni los mapas. Sin commit ni entrega a Factory.
