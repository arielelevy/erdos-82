# B₂ · Intento de refutación · Astra · 14/12/2026

- **B₂ débil · Probado en papel por la autora, con [crítica de la coordinadora](RAMA_B2_prueba.md), sin gate.**
- Para Δ = B−(J−Id−A_G) simétrica con B binaria, sean h = |supp Δ|, N la mayor cantidad de índices de igual diagonal fuera de v, ε = h/N² y ρ = min{1, max{ε, 1/N}}.
- **(1)** Para N suficientemente grande, el máximo M de |I| con v ∉ I y Δ[I,I] de suma de fila constante, incluida la diagonal, satisface **M ≥ ln N / [16384 ρ ln(e/ρ)]**.
- Si h = o(n²), entonces M = ω(ln n). En dos copias, F(R_B−v) ≤ K ln n implica h = Ω_K(n²) para B simétrica.
- Quedan fuera B asimétrica, TR, #82 y B-ES fuerte.

**Corte sellado antes del ataque.** Para n → ∞, G simple y v arbitrario, con B₀ = J−Id−A_G, márgenes de Δ nulos, soporte conexo sobre n−O(ln n) índices y εN ≥ √n, sin exigir F chico.
**B-ES** pide M ≥ c₀ ln(εN)/ε con c₀ > 0 absoluto para n grande. Refuta una sucesión con εM/ln(εN) → 0. **B₂ débil** se refuta con h = o(n²) y M ≤ K ln n para K fijo.

[Encargo](encargo-ola1-astra-B.md) · [Hipótesis](CRUCE.md) · [Triángulo](LLUVIA_astra.md).

## Ronda 1 · Dos simetrizaciones y los corrimientos

**Refutado con testigo el uso de Δ+Δᵀ.** Sea D la matriz triangular de la [ola 0](LLUVIA_astra.md).
D+Dᵀ conserva los márgenes pero tiene diagonal 2. B₀ tiene diagonal 0 y la binariedad falla.
Restar Id deja márgenes −1. Aun antes de exigir márgenes, en cada bloque los m positivos
tienen entradas mutuas +1. Elegir todos los positivos salvo el de rango 1 en cada bloque evita v.
No hay cruces entre ellos. Da L(m−1) filas iguales en suma, tanto con diagonal 2 como con diagonal 1.

**Refutado con testigo el duplicado.** En la matriz con bloques diagonales cero y cruces D y Dᵀ,
los márgenes son nulos. Basta poner aristas de G en los +1 y dejar libres los −1 para realizar B binaria.
La mitad opuesta a v entera da c = 0, aun si el soporte es conexo.

**Probado, obstáculo para corrimientos simétricos.** En un bloque de b índices con
Δᵢⱼ = zᵢzⱼ para i ≠ j y zᵢ = ±1, una clase común de signo y diagonal fuera de v
tiene al menos (b−1)/4 elementos. En ella cualquier k da c = k−1+d con d la diagonal.
Nada que se cambie sólo entre bloques puede impedirlo. Si se alteran también pares internos,
con a lo sumo D alteraciones incidentes por índice, en esa clase elegir un índice y borrar
sus vecinos alterados repetidamente conserva al menos (b−1)/(4(D+1)) elementos.
Así, para b de orden n/ln n, un máximo O(ln n) exige D = Ω(n/ln² n).

**Decisión · girar.** El orden triangular se pierde por simetría. Paso a buscar bloques
homogéneos pequeños que se puedan juntar sin cruces, aun sin una partición dada.

## Ronda 2 · Refutado con testigo el lema CL, incluso con márgenes nulos

Leí [el intento de prueba, §§2–4](RAMA_B2_prueba.md) después de cerrar la ronda 1.
CL pide en el grafo de conflictos H una unión inducida de cliques sin aristas entre ellas,
de peso W = Σ w(s), donde w(1) = 1 y w(s) = ⌊½ log₂ s⌋ para s ≥ 2.
El corte es W máximo O(ln N) con densidad tendiendo a cero pero al menos del orden de 1/ln N.
Vale el mismo testigo contra CL homogéneo. La falla ocurre antes de uniformizar las escalas.

### 2.1 Probado · construcción por existencia

Para m grande poner k = ⌈ln ln m⌉, u = km y t = ⌈4k ln u⌉.
En u vértices armar k cliques disjuntas de tamaño m y sortear independientemente cada
arista entre partes con probabilidad 1/k. Existe una realización H₀ con ambas propiedades.

1. Entre dos partes distintas no hay dos t-subconjuntos sin aristas entre sí.
   Por unión, la probabilidad de falla es a lo sumo
   k² u^{2t}(1−1/k)^{t²} ≤ k² exp(2t ln u−t²/k) ≤ k² u^{−2t} = o(1).
2. Hay a lo sumo u²/k aristas entre partes. La esperanza es menor que u²/(2k),
   así que la probabilidad de superar el tope es menor que 1/2.

Fijar cualquier realización con esas propiedades. Como t < m, hay aristas entre cada par
de partes y H₀ es conexo. Es una familia por el método probabilístico, sin muestreos.

### 2.2 Probado · realización en las dos copias y máximo exacto

Duplicar cada x de H₀ en (x,+1),(x,−1). Para n = 2u definir

    Δ[(x,a),(y,b)] = ab · 1{x=y o xy ∈ E(H₀)}.

Es simétrica, con diagonal 1 y márgenes nulos por cancelación entre los dos signos de cada y.
Tomar G simple con aristas exactamente en los +1 fuera de la diagonal. Entonces B₀ es cero
en cada +1, incluida la diagonal, y uno en cada −1. Así B = B₀+Δ es binaria.
El soporte es conexo. Cada parte es una clique de tamaño 2m y cada arista externa aporta
ocho entradas orientadas. Luego n²/k ≤ h ≤ n²/k + 8u²/k = 3n²/k.
Para cualquier v, N = n−1 y ε = Θ(1/k) → 0 con εN ≥ √n para n grande.
Incluso después de quitar v el grafo H de conflictos es conexo y tiene Θ(N²/k) aristas.

Quitar v y su gemelo deja sólo pares completos. Cada fila suma cero. Quitar sólo v
deja sumas −Δ[i,v], entre ellas +1 en su gemelo y −1 en otro índice de su parte
con el mismo signo que v. Por tanto **M = n−2** para cada v. B₂ se cumple en esta familia.

### 2.3 Probado · peso de cualquier unión de cliques inducida en H

Cada parte toca a lo sumo una clique de la unión, porque dos vértices de la misma parte
están unidos. Así hay a lo sumo k cliques. A lo sumo una de ellas ocupa al menos 2t vértices
en alguna parte. En efecto, dos así darían partes distintas, cada una con al menos t
índices originales distintos, sin aristas cruzadas, contra 2.1. Las demás miden menos de 2kt.
Por eso

    W ≤ 1 + ½ log₂ n + k(1 + ½ log₂(2kt)) = O(ln n),

pues k = Θ(ln ln n) y log(2kt) = O(ln ln n). Una parte sin v ya pesa Θ(ln n).
En particular W máximo es Θ(ln N), con ε ≫ 1/ln N. Ni la conexión ni los márgenes reparan CL.

**Decisión · girar.** El peso logarítmico por clique pierde las cancelaciones entre signos.
Busco un argumento que trabaje directamente con los signos o una obstrucción al mismo.

## Ronda 3 · Probado en papel B₂ débil, sin revisión independiente

**Resultado.** Para N suficientemente grande, con ρ = min{1, max{ε, 1/N}},

    M ≥ ln N / [16384 ρ ln(e/ρ)].                                    (1)

Basta una matriz simétrica con entradas fuera de la diagonal en {0,+1,−1} y una clase
de N índices de diagonal constante d fuera de v, con a lo sumo ρN² entradas no nulas
fuera de la diagonal en esa clase. Para el enunciado original d ∈ {0,1}, N ≥ (n−1)/2
y esa cota se cumple por definición de h. No se necesitan márgenes, conexión ni εN ≥ √n.

**Idea.** Elegir primero por el patrón de conflictos con lo ya construido. Recién dentro
de una clase grande del mismo patrón, elegir por Ramsey el bloque de signos homogéneos.
Así se paga un solo conjunto de borrados por bloque nuevo. En CL se cobraba el logaritmo
del tamaño de un bloque *ya extraído*. Acá Ramsey se aplica cuando aún hay una potencia de N
de candidatos.

### 3.1 Probado · parámetros y selección

En la clase de diagonal d formar H con aristas en las entradas no nulas fuera de la diagonal.
La suma de grados es ≤ ρN². Hay un conjunto U de al menos N/2 índices con grado en H ≤ 2ρN.
Poner

    r = max{1, ⌊1/(64ρ)⌋},       t = max{1, ⌊ln N / (8 ln(e/ρ))⌋}.

Usamos que entre 27^t vértices con los pares coloreados en tres colores hay t homogéneos.
En efecto, elegir un pivote y retener la clase mayor de sus vecinos según color, repetidamente.
De 3^a vértices quedan al menos 3^{a−1} si a ≥ 1. Tras 3t pasos, al menos t pivotes
eligieron el mismo color y cada par de ellos tiene el color del primero.

Si r = 1, alcanza aplicar esto en U, pues 27^t ≤ 27 N^{ln(27)/8} < N/2 para N grande.
Supongamos r ≥ 2. Entonces r ≤ 1/(64ρ) y

    rt ≤ (1 + ln N / (8 ln(e/ρ))) / (64ρ) ≤ 9N/512 < N/8.

La segunda desigualdad usa ρ ≥ 1/N y que x ln(e/x) es creciente en (0,1].

Elegir sucesivamente r bloques disjuntos de t índices en U. Llevar un registro de los
índices a borrar, sin reutilizarlos. Sea S la unión de **todos** los bloques anteriores,
incluidos los marcados para borrar. Para cada x ∈ U ∖ S tomar P(x) = N_H(x) ∩ S.
Por simetría, contando desde S,

    Σ_{x ∈ U ∖ S} |P(x)| ≤ 2ρN |S| ≤ 2ρN rt ≤ Nt/32.

A lo sumo N/4 candidatos tienen |P(x)| > t/8. Quedan al menos N/2−N/8−N/4 = N/8
con |P(x)| ≤ t/8. Para t = 1 su único patrón es el vacío. Para t ≥ 2, con z = 1/(8r),

    #patrones ≤ Σ_{0≤j≤t/8} binom(rt,j)
              ≤ z^{−t/8}(1+z)^{rt} ≤ (8er)^{t/8} ≤ N^{1/64}.

La última cuenta usa 8r ≤ 1/ρ y t ≤ ln N/(8 ln(e/ρ)). Por palomar hay una clase
de al menos N^{63/64}/8 ≥ 27^t candidatos para N suficientemente grande, uniformemente
en ρ. Colorear cada par por su entrada 0, +1 o −1. Extraer t homogéneos y marcar
para borrar **el patrón común** P de ese bloque, de tamaño ≤ t/8, dentro de S.
Termina el paso y la misma cuenta vale hasta el último bloque.

### 3.2 Probado · ensamblaje y controles de borde

Al borrar la unión de los patrones se pierden a lo sumo rt/8 índices. Entre dos bloques
sobrevivientes cada entrada es cero. En efecto, todo vecino anterior del bloque más nuevo
quedó marcado cuando se eligió ese bloque. A lo sumo r/4 bloques pierden más de t/2.
De los restantes, al menos r/4 tienen un mismo color σ ∈ {0,+1,−1}. Si t = 1 asignar σ = 0.
Recortar esos bloques a s = ⌈t/2⌉ índices cada uno. Su unión I evita v y toda fila suma

    c = d + σ(s−1).

Esto da M ≥ rt/8, también para r = 1. Como max{1,⌊a⌋} ≥ a/2 para a ≥ 0,
r ≥ 1/(128ρ) y t ≥ ln N/(16 ln(e/ρ)), lo que da (1).
Para t pequeño la cuenta de borrados sigue siendo válida con cantidades
enteras. Para h = 0 se puede tomar directamente la clase entera.

### 3.3 Probado · consecuencia y alcance

Si h = o(n²), entonces ρ → 0 y ρ ln(e/ρ) → 0. Como ln N ∼ ln n, resulta M = ω(ln n).
En el [modelo de dos copias](../../../documentos/objetivo_2026-11-13/B/FILTRO_2.md)
tomar I en las dos copias da 2|I| vértices de grado |I|−1+c. La igualdad para la segunda
copia usa Δᵀ = Δ. Luego **F(R_B−v) ≤ K ln n implica h = Ω_K(n²) para B simétrica**.
En efecto, si no existiera tal constante positiva para K fijo habría una subsucesión
con h/n² → 0, en contradicción con lo probado. Quedan fuera B asimétrica, TR y #82.

**Parcial declarado para B-ES.** Si εN ≥ √n y ε ≤ 1, (1) alcanza el orden pedido
salvo el factor ln(e/ε). Para ε acotada por debajo basta Ramsey con constante según ese piso.
**Abierto** eliminar la pérdida cuando ε → 0. El paso costoso es concentrar todos los
conflictos del bloque nuevo en ≤ t/8 posiciones viejas. Incluso con t/8 entero, hay
binom(rt,t/8) ≥ (8r)^{t/8} patrones abstractos de ese tamaño. La cuenta por palomar
sin información adicional paga orden t ln r en el exponente. Esto no da una cota
superior para M ni refuta la forma fuerte.

**Decisión · cortar.** Se alcanzó la consecuencia débil pedida en tres rondas.
La prueba es de autor y requiere revisión independiente antes de subir de etiqueta.
