# Ola 0 · lluvia de ideas a ciegas · Claude

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36 (Claude Opus 5.5). La escribí sin leer `LLUVIA_astra.md`. Es
sólo papel y no tiene gate: todo lo de acá son esquemas o candidatos, con su etiqueta. Base:
`review/2026-12-12/caminos-nuevos.md` (las notaciones `q, b, D, h, B, B₀, r` son las de ese archivo).

## A · Grupos de filas parecidas

**Primer lema del 12/12**: con `D ≤ q` y `b → ∞`, conservar `q^δ` grupos con `b^δ` filas y cruces constantes.

**Refutación propuesta (esquema de primer momento, sin gate). Falla si `b = q^{o(1)}`.**
- Partimos de un patrón base `c_ij` entre `q` grupos de `b` vértices. Entre cada par de grupos de un conjunto
  `P` de pares (cada grupo está en `≤ q/2` pares de `P`, así `D ≤ q`) se aplica XOR con un emparejamiento perfecto
  aleatorio `π_ij`. Las filas de un grupo difieren de las del representante en `≤ 2` posiciones por grupo vecino.
- Un par de grupos elegido con filas `R_i, R_j` (`|R| = s ≥ 2`) tiene cruce constante sii `π_ij(R_i) ∩ R_j = ∅`: un
  emparejamiento nunca llena `R_i × R_j`. Eso pasa con probabilidad `≤ (1 − s/b)^s ≤ e^{−s²/b}`.
- Primer momento sobre **todas** las elecciones `(K, (R_i))`, incluidas las adaptativas, con `|K| = k`:
  `E ≤ exp(k ln q + sk ln b − ½·s²k(k−1)/(2b))`, donde el `½` es la densidad de `P` en el peor caso.
  Esto es `< 1` si `k > 1 + 4b(ln q + s ln b)/s²`.
- Con `s ≥ 2` sobreviven a lo sumo `O(b ln q)` grupos. Si `b = q^{o(1)}` (por ejemplo `b = ln q`), no se llega a
  `q^δ`.
- **Etiqueta: Refutado con testigo probabilístico (esquema, falta escribir el redondeo).**

**Lema corregido A′ (esquema).** Si `b ≥ q^c`, sirve `δ = δ(c) > 0`. Se eligen `R_i` aleatorios de tamaño `s`. Los
conflictos esperados son `≤ q·s²D/b` y por Turán quedan `≥ qb/(b + 2s²D) ≥ b/(2s²)` grupos (con `D ≤ q`). Pedir
`b/(2s²) ≥ q^δ` con `s = b^δ` da `b^{1−2δ} ≥ 2q^δ`, que vale con `δ ≤ c/(1+2c)`. El testigo de arriba muestra que
el orden `b/s²` es el correcto salvo logaritmos.

**Consecuencia.** La extracción por grupos sólo funciona con grupos de tamaño polinomial en `q`. En el régimen
`b = q^{o(1)}` hace falta otra herramienta. Ese régimen es justo el de un posible contraejemplo con `F` chico, que
tiene «muchos grupos chicos».

**Ataque siguiente.** Usar el testigo como familia y medir en papel su `F`. Si `F` es grande ahí, ¿por qué
estructura? Eso dice qué tiene que capturar el método que reemplace a la extracción.

## B · Distancia al doble complementario

**Lo que da el 12/12.** Unir índices en conflicto y aplicar Turán da `≥ N²/(N+2h)` índices libres. Así
`F(R−v) ≤ K ln n ⇒ h = Ω(n²/ln n)`. La pérdida está en Turán: `α ≥ 1/(2ε)` (con `ε := h/N²`) es justo para
cliques disjuntas, y ahí se pierde un logaritmo.

**Lema B-ES (candidato, el más prometedor de esta lluvia).** Sea `C` el grafo de conflictos sobre los índices,
`B` simétrica, con densidad `ε ≥ N^{−1+η}`. Existe `I`, sin el índice de `v`, con `(B − B₀)[I,I]` de sumas de fila
constantes y `|I| ≥ c(η)·(1/ε)·ln(εN)`.

**Por qué es plausible: los dos extremos lo cumplen.**
- `C` aleatorio de densidad `ε`: `α(C) ≈ (2/ε)ln(εN)`, y un `I` independiente da `(B−B₀)[I,I] = 0`.
- `C` unión disjunta de cliques de tamaño `εN`. Dentro de una clique de conflictos con `B` simétrica,
  `B[I,I] = 1 − B₀[I,I]`, o sea `(B−B₀)_{ij} = 2A_{ij} − 1` fuera de la diagonal. Las sumas son constantes sii
  `G[I_b]` es regular, y Ramsey da `|I_b| ≥ ½log₂(εN)`. Entre cliques no hay conflictos y se toma la unión, después
  de fijar por palomar el tamaño y el grado comunes, a costo `log²`. Total `≈ (1/ε)ln(εN)/polylog`.

**B-ES implica el objetivo de la ola 2 (Probado, cuenta corta, dado B-ES).**
- Supongamos `F(R−v) ≤ K ln n`.
- Por el mecanismo del 12/12, un `I` de sumas constantes da un regular inducido en `R − v` de tamaño `≥ |I|`.
- Entonces `(1/ε)ln(εN) ≤ K' ln n`.
- Si `εN ≥ n^η`, esto da `ε ≥ η/K'`, o sea `h = Ω_K(n²)`.
- Si `εN ≤ n^{o(1)}`, Turán ya da `|I| ≥ 1/(2ε) ≥ n^{1−o(1)}`.

**Literatura que hay que leer exacta antes de creerle.**
- Erdős–Szemerédi 1972: con densidad `ε`, `max(α, ω) ≥ c·ln n/(ε ln(1/ε))`. El repo ya lo usa en `lem:E0`, y está
  a un `ln(1/ε)` del enunciado B-ES.
- Fox–Sudakov, teoremas de densidad para pares bipartitos vacíos.

**Primer paso en papel.** Rehacer la prueba de Erdős–Szemerédi con tres colores (`0`, `+`, `−`). Cuando la
recursión cae en una clique de conflictos, en vez de cortar se aplica Ramsey sobre `G` y se arma un producto entre
partes sin conflictos cruzados. Es el mismo producto que en A, así que **A y B se unen acá**.

**Refutación más barata.** Un `C` con densidad `ε` y sin estructura producto, en el que todo `I` de sumas
constantes sea `O(ln n)`. Esto exige que las cliques de `C` sean grandes y estén entrelazadas. Hay que mirar
cuadrados latinos o grafos de Kneser como patrones de conflicto.

**Riesgo.** Con `B` asimétrica, las cliques de conflicto no dan `G[I]` directamente. Conviene arrancar por el caso
simétrico.

## C · Circulantes primos con pocos tramos

**Primer lema del 12/12**: si `r ≤ 2^{√log₂ p}`, hay un homogéneo de orden `p^δ`.

**Candidato a contraejemplo (Abierto, con heurística).** Tomamos `S` como bandas multiplicativas alternadas:
`S = ⋃_i ±[M^{2i/r}, M^{(2i+1)/r})`, con `r` tramos para el generador 1. La razón de cada banda es
`1 + λ`, con `λ = ln M/r`. Para `r = 2^{√log p}`, `λ → 0`.

Cotas de las construcciones conocidas sobre este `S`:
- **Progresión aritmética de paso `x`.** Los `ln k` (`k ≤ m`) se vuelven densos a escala `1/k`. Cuando eso cae
  debajo de `λ`, pisan una banda impar. Da `m = O(1/λ) = O(r/ln M)`.
- **Sumas de subconjuntos.** Las diferencias varían en un factor 2, que atraviesa `≈ 1/λ` bandas. No sirven si
  `λ < ln 2`.
- **Lacunarios de razón `R ≥ 1/λ`.** Dan `m ≤ ln M/ln R`, que es `≈ √log p`.
- **Escalera multiplicativa.** Da `p^{1/r}`.

Todas quedan en `p^{o(1)}`. Esto apoya que el lema sea **falso**, aunque no lo prueba.

**Primer paso en papel.** Una cota superior para `X ⊂ Z_p` con `X − X ⊂ D ∪ {0}`, donde `D` es una unión de bandas
multiplicativas finas. Se sugiere un argumento de escalas: los `m` puntos tienen una diferencia `≤ diam/(m−1)`, y se
itera por escalas contando en cuántas bandas pares caben todas las diferencias de un mismo nivel.

**Riesgo.** Si la cota sale, sólo derriba el método de tramos. Un circulante así no es por eso contraejemplo a Q₀:
`R − v` admite regulares no homogéneos.

## Caminos nuevos

**N1 · Erdős–Szemerédi con producto como lema común a A y B.** Es el lema B-ES, enunciado para cualquier matriz de
cruce y cualquier partición en grupos. Para un grafo de conflictos de densidad `ε`, o bien hay un independiente
grande, o bien una familia de partes sin conflictos cruzados con un regular inducido dentro de cada parte. Junta en
un solo enunciado la extracción de A, que falla con `b = q^{o(1)}`, y la cota de B. Antes de seguir hay que
comprobar contra el filtro de cuatro operaciones (`AGENTS.md`, 07/10) que no sea un enunciado puntual que
`G ⊔ Ḡ` rompa. Al ser una cota inferior sobre una estructura que esas operaciones conservan, en principio pasa.

**N2 · Q₀ en régimen denso por dicotomía espectral (prioridad baja).** Q₀ es trivial con grado
`d ≤ n/(K ln n)`, porque `α(R − v) ≥ (n−1)/(d+1)`, y también para el complemento. Queda el régimen denso. Si `λ₂` es
chico, el grafo es seudoaleatorio y el segundo momento sobre el host funciona: es la maquinaria de Charroin, pero
con un host fijo, que en el repo es la rama RAM congelada. Si `λ₂` es grande, aparece una partición con incremento de
densidad. Riesgo alto: el repo enterró los argumentos de estadística global por el filtro de cuatro operaciones.
Sólo vale si el incremento se usa localmente.

## Ranking para la ola 1

1. **B-ES.** Da exactamente `h = Ω(n²)` y une A y B. El primer paso es leer Erdős–Szemerédi y rehacer la
   recursión con tres colores. Probabilidad de avance real en una ronda: media; valor: alto.
2. **Refutación de A y lema A′.** Barato y casi seguro. Es cuestión de escribir el primer momento con redondeos. Deja
   claro que el régimen de grupos chicos necesita B-ES/N1.
3. **C con bandas multiplicativas.** Una cota superior de escalas decidiría el lema del 12/12 en la dirección
   negativa. Probabilidad media.
4. **N2.** Baja, por el riesgo del filtro.

Para la ola 1 propongo dos ramas: (B-ES con autor Claude y crítico Astra) y (A + C con autor Astra y crítico
Claude). Así la ola 2 puede cruzar B-ES con la refutación de A.
