# Teorema 3 (versión final): Refinamiento incondicional

**Versión 2 — incondicional, vía Erdős–Szekeres elemental.**

## Setup

El Teorema 2 da, para r ≥ 3 fijo:
$$F(G) \geq c_r \cdot n^{1/(r-1)} \cdot (\log n)^{(r-2)/(r-1)}$$
para todo G K_r-free n vértices. La prueba usa AKS80 (que tiene factor log).

Pregunta: ¿extender a ω(G) creciente con n, sin asumir nada sobre las constantes ocultas en AKS80?

## Solución: bajar a Erdős–Szekeres

La cota original Erdős–Szekeres (1935) es **completamente elemental y explícita**:
$$R(s, t) \leq \binom{s+t-2}{s-1}.$$

Pierde el factor log de AKS80, pero la constante depende de s de manera **explícita y benigna** (factorial).

## Lema 4 (cota Erdős–Szekeres explícita)

> **Lema 4.** *Para todo s ≥ 2 y todo grafo G K_s-free con n vértices,*
> $$\alpha(G) \geq \frac{s-1}{e} \cdot n^{1/(s-1)} - O(s).$$

*Demostración.* G K_s-free n vértices con α(G) < t implica n < R(s, t) ≤ C(s+t−2, s−1). Por tanto:
$$n < \binom{s+t-2}{s-1} \leq \frac{(s+t-2)^{s-1}}{(s-1)!}.$$

Despejando t para t ≫ s:
$$t > ((s-1)! \cdot n)^{1/(s-1)} - (s-2) = ((s-1)!)^{1/(s-1)} \cdot n^{1/(s-1)} - (s-2).$$

Por Stirling, ((s-1)!)^{1/(s-1)} = ((s-1)/e)(1+o_s(1)) cuando s → ∞. Para s ≥ 3 fijo basta una constante numérica. Tomando contrapositivo: si α(G) < ((s-1)/e) · n^{1/(s-1)} - O(s), llegamos a contradicción. □

## Teorema 3 (refinamiento, versión final)

> **Teorema 3.** *Sea ω: ℕ → ℕ una función con ω(n) → ∞ y ω(n) = o(log n / log log n). Entonces para toda secuencia de grafos {G_n} con |V(G_n)| = n y G_n K_{ω(n)+1}-free,*
> $$\frac{F(G_n)}{\log n} \to \infty.$$

*Demostración.* Sea ω = ω(n). Aplicando el Lema 4 con s = ω+1:
$$F(G_n) \geq \alpha(G_n) \geq \frac{\omega}{e} \cdot n^{1/\omega} - O(\omega).$$

Para n suficientemente grande, el término principal domina:
$$F(G_n) \geq \frac{\omega}{2e} \cdot n^{1/\omega} = \frac{\omega}{2e} \cdot \exp\!\left(\frac{\log n}{\omega}\right).$$

Tomando logaritmos:
$$\log F(G_n) \geq \frac{\log n}{\omega} + \log \omega - O(1).$$

Para mostrar F(G_n)/log n → ∞ basta:
$$\log F(G_n) - \log\log n \to \infty,$$
equivalentemente:
$$\frac{\log n}{\omega} + \log \omega - \log\log n \to \infty.$$

Como ω(n) → ∞, log ω(n) → ∞. Como ω(n) = o(log n / log log n):
$$\frac{\log n}{\omega(n)} \cdot \frac{\log\log n}{\log n} = \frac{\log\log n}{\omega(n)} \to \infty,$$
por tanto log n / ω(n) → ∞ más rápido que log log n. Sumando ambas contribuciones positivas:
$$\frac{\log n}{\omega} + \log \omega - \log\log n \to \infty. \quad \square$$

## Tabla de cotas concretas (incondicional)

| ω(n) | F(G) ≥ aproximadamente | Crecimiento |
|:---:|:---:|:---|
| constante r | (r/e) · n^{1/(r-1)} | polinomial |
| (log n)^{1/2} | (log n)^{1/2} · exp(2(log n)^{1/2}) | super-polilog |
| log log n | (log log n / e) · exp(log n / log log n) | super-polilog |
| log n / (log log n)^2 | exp((log log n)^2) (más factor ω) | super-polilog |
| log n / log log n | log n · log log n / e | trivial — frontera |
| log n | constante × log n | trivial |

## Frontera del método (sin AKS80)

El argumento via Erdős–Szekeres alcanza ω(n) = o(log n / log log n).

**Comparación con AKS80**: si tuviéramos H verificada, el factor log adicional de AKS80 nos llevaría a la misma frontera ω(n) = o(log n / log log n) (las constantes escondidas en AKS80 no cambiarían el rango). Es decir, **la frontera teórica del método Ramsey está en log n / log log n, independientemente de qué versión de Ramsey usemos**.

Por tanto, mejorar la frontera requiere una herramienta **distinta** de Ramsey clásico.

## Implicaciones para el problema #82

1. **Refinamiento estricto del Teorema 2**: si el Teorema 2 cubre ω constante, el Teorema 3 cubre ω(n) hasta o(log n / log log n). Es **extensión real**.

2. **Localización de la dificultad**: el problema #82 completo se reduce a grafos con ω(G) ≥ Ω(log n / log log n). Este rango incluye:
   - Grafos aleatorios G(n, 1/2) con ω ∼ 2 log_2 n
   - Construcción de Bollobás (que da el upper bound F ≤ O(n^{1/2} log^{3/4} n))
   - Cualquier clase con ω creciendo logarítmicamente

3. **Las herramientas modernas no aplican aquí**: como verificamos en sesión previa (DRC, containers asimétricos, sparse pseudorandom), las técnicas estándar de las últimas dos décadas asumen estructura previa. El caso ω ≥ Ω(log n / log log n) no la tiene.

## Limitaciones honestas

1. **Probable folklore**: este resultado es elemental (sólo usa Erdős–Szekeres y Stirling). Es muy probable que sea conocido por expertos en off-diagonal Ramsey / Erdős–Rogers, aunque la conexión explícita con #82 no aparece en las referencias revisadas.

2. **No mejora la cota cualitativa**: el Teorema 3 mantiene la misma estructura que el Teorema 2, sólo extiende el rango admisible de ω. La cota inferior sobre F(G) en sí no es mejor.

3. **No toca el caso difícil**: extender más allá de ω = log n / log log n requiere una herramienta esencialmente distinta de Ramsey. Eso queda como trabajo abierto (escalón C).

## Estado del proyecto al cerrar B y A

**Verificado incondicionalmente:**
- Teorema 1: F(G) ≥ c√(n log n) para G triangle-free
- Teorema 2: F(G) ≥ c_r · n^{1/(r-1)} (log n)^{(r-2)/(r-1)} para G K_r-free, r fijo
- Teorema 3: F(G_n)/log n → ∞ para G_n K_{ω(n)+1}-free con ω(n) = o(log n / log log n)
- Reducción del problema #82 a la clase con ω ≥ Ω(log n / log log n)

**Verificado por análisis estructural:**
- DRC, containers asimétricos, y sparse pseudorandom NO aplican al caso difícil (sesión previa)

**Pendiente para validación de novedad:**
- Mail a Bloom o Hunter para confirmar si la conexión K_r-free → #82 es folklore documentado o no

**Trabajo futuro real (escalón C):**
- Atacar el caso ω(G) ≥ Ω(log n / log log n) con herramientas nuevas — es el problema abierto desde hace 70 años
