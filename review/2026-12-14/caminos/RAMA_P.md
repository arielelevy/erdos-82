# Camino P · Patrones de B₂ dentro del primo

14/12/2026 · Ola 4 · Astra 01a27729-fbef · [Encargo](encargo-ola4-astra-P.md).
Sólo papel. Pruebas de autor, sin revisión independiente. Este camino P es distinto
de la reducción modular (P) de la ola 2.

**Abierto al empezar · [blanco y corte fijados en §2](ANALISIS_CAMINOS.md).**
En un primo Q de orden m, sean N ≥ m^γ pares disjuntos, con 0 < γ < 1 fijo.
Los N pares tienen el mismo bit interno a. En los índices, D une dos pares si
su cuadro de adyacencia de 2×2 no es un emparejamiento perfecto. H los une
si sus cuatro sumas de fila y columna no son todas iguales. Sean

    ρ = max{1/N, 2|E(D)|/N²},    2 ≤ b ≤ N/8 entero,
    (I)    α(H[U]) ≥ b para todo U ⊆ [N] con |U| ≥ N/8.

Sea M el máximo número de estos pares completos cuya unión induce un regular.
Se pide M ≥ c ln b / (ρ ln(e/ρ)) con c > 0 y umbral absolutos. Importa cuando
ln b / (ρ ln(e/ρ) ln N) → ∞. Todos los logaritmos son naturales salvo indicación.

**Reducción · antecedentes.** Antes del ataque consulté Dory, cerebro `teorema`,
sobre emparejamientos inducidos, pares y cuadros de 2×2 e independencia en grafos
de conflictos. [C2, lema 2](../../../documentos/equipo_2026-10-07/C2_banda_pesos.md)
ensambla pares si cada punta recibe un vecino de cada otro par. Acá eso equivale
a evitar D. La unión puede tener aristas entre los pares, aun cuando a = 1.
Evitar sólo H deja tres grados comunes posibles, 0, 1 y 2, que corresponden a
cuadro vacío, emparejamiento perfecto y cuadro lleno. Transponer el cuadro
conserva el grado común y la pertenencia a D y a H.

## Ronda 1 · Dos intentos de refutación

**Probado · D concentrado en cliques, H vacío.** Incluso con D arbitrario, si
H es vacío, asignar a cada cruce de grado común g el valor g−1 y poner diagonal
cero. Esta matriz simétrica tiene 2|E(D)| entradas no nulas. Sobre k índices
cada punta tiene grado a+k−1 más la suma de su fila. Por [B₂ §3](RAMA_B2_refutacion.md)
se obtiene M ≥ ln N / (16384 ρ ln(e/ρ)) para N grande. Esto cubre cliques de
tamaños desiguales y cualquier mezcla de cuadros llenos y vacíos dentro de ellas.

**Probado · triángulo de [B₀, ataque 2](LLUVIA_astra.md).** Escribir p en lugar
de m en ese testigo, L = ⌈log₂ p⌉, N = 2pL−1. Tomar las dos copias de cada
índice salvo el prohibido. Son pares con a = 1 por la diagonal de Δ. Sin cambio
el cuadro es un emparejamiento perfecto. Cada cruce alterado cambia una sola
entrada del cuadro, pues nunca se alteran ambas orientaciones. Tiene una o tres
aristas, luego D = H. Hay L cliques de tamaños 2p o 2p−1 y a lo sumo pL aristas
externas. Así ρ ∼ 1/L. Un +2 por bloque es independiente, luego α(H) = L.
En particular (I) fuerza b ≤ L. También permite b = ⌊L/16⌋ para L grande.
Todo U de tamaño ≥ N/8 toca al menos ⌈L/8⌉ bloques, pues cada uno mide ≤ 2p.
Elegir uno por bloque tocado deja sólo un emparejamiento de posibles conflictos
externos, así que se puede conservar al menos la mitad.
Para k pares, los grados son k−1 más las sumas
de fila y columna de Δ restringida. La exclusión de B₀ da M = L. El blanco
con b ≤ L cuesta O(L), mientras que reemplazar ln b por ln N pediría
Ω(L²/ln L). Este último refuerzo falla incluso para primos.

**Probado · paso a un primo para este control.** Al grafo sobre las 2N puntas
agregar un vértice universal y después una hoja privada a cada vértice de
la base conexa resultante. El orden es 4N+2, suficiente para N ≥ (4N+2)^γ
eventualmente. Los cuadros y M quedan intactos. Para ver la primalidad, un
módulo con dos vértices de la base debe incluir sus hojas, que los distinguen.
Uno con dos hojas debe incluir sus dos padres. Si contiene una hoja y un
vértice de la base distinto de su padre, debe incluir la hoja de ese vértice. En todos
los casos, incluido el de un padre y su hoja, termina conteniendo un padre
con su hoja. Cada vecino del padre en la base los distingue y debe entrar.
Por conexión y por la primera observación entra todo el grafo. Esto controla
M para los pares prescritos. Las hojas mismas dan F grande.

**Seguir.** Ninguno refuta el blanco. Uso (I) en el residuo lineal antes de
separar por patrones, con borrado simultáneo al final.

## Ronda 2 · Probado en papel el primer lema

**Probado.** Bajo (I), para todo N ≥ 16,

    M ≥ ln b / (2048 ρ ln(e/ρ)).

Vale en cualquier grafo. La primalidad y N ≥ m^γ no intervienen en la extracción.
Adapto [B₂ §3](RAMA_B2_refutacion.md), [su revisión §2.1](GATE_B2_E1.md) y
[la variante con borrado de F₀](RAMA_F.md). La diferencia es que al elegir el bloque
hay que evitar H en su interior, mientras que hacia los bloques viejos hay que
eliminar todo D.

### 2.1 Probado · conservar un residuo lineal

Poner

    A = ln(e/ρ),    r = 1 + ⌊1/(64ρ)⌋,    t = 1 + ⌊ln b/(4A)⌋.

Retener los índices V de grado en D a lo sumo 2ρN. Como la suma de grados es
≤ ρN², quedan al menos N/2. Elegir r bloques disjuntos de t índices en V.
En cada paso S contiene todos los bloques anteriores, aun los índices marcados
para borrar. Usando r−1 en vez de r se incluye el caso de un solo bloque.
Como x ln(e/x) crece en (0,1] y ρ ≥ 1/N,

    |S| ≤ (r−1)t ≤ 1/(64ρ) + ln b/(256ρA) ≤ 5N/256 < N/8.

Para x en V fuera de S definir P(x) = N_D(x) ∩ S. Por conteo desde S,

    Σ_x |P(x)| ≤ 2ρN |S| ≤ Nt/32.

A lo sumo N/4 candidatos tienen |P(x)| > t/8. Quedan en U al menos
N/2−N/8−N/4 = N/8. **Ahora** aplicar (I) en U y tomar b índices independientes
en H. La independencia en todo [N] por sí sola no justifica este paso.

### 2.2 Probado · un patrón común y un grado común por bloque

Si t = 1, todo patrón retenido es vacío y basta un índice. Para t ≥ 2,
con z = ρ ∈ (0,1] el número C de patrones posibles entre esos b índices cumple

    C ≤ Σ_{0≤j≤t/8} binom(|S|,j)
      ≤ z^(−t/8) (1+z)^|S|
      ≤ exp((t/8) ln(1/ρ) + t/64) ≤ exp(tA/8).

Vale también con S vacío o t < 8. Basta una clase de tamaño 27^(t−1).
En efecto, t ≤ 2(t−1), (t−1)A ≤ ln b/4 y A ≥ 1 dan

    ln(C · 27^(t−1)) ≤ (1/16 + ln(27)/4) ln b < ln b.

Por palomar existe esa clase. Como ya se evitó H, colorear sus cruces por
el grado común 0, 1 o 2. Desde 3^j índices con j ≥ 1 elegir un pivote y retener
al menos 3^(j−1) vecinos de un color, redondeando (3^j−1)/3 hacia arriba.
Tras 3(t−1) pivotes queda un índice. Algún color apareció al menos t−1 veces.
Esos t−1 pivotes junto con el índice final dan t homogéneos, pues el primero
de cada cruce fijó su color. Para un bloque unitario asignar color 1.

Agregar el bloque y marcar para borrar su único patrón común en S. Así cada
bloque cuesta a lo sumo t/8 índices viejos en total. La cuenta de 2.1 se mantiene
hasta el paso r sin reutilizar índices.

### 2.3 Probado · recorte simultáneo y grados de ambas puntas

Al final borrar la unión de marcas, de tamaño ≤ rt/8. Si sobrevive un índice
de un bloque viejo, no tiene conflicto en D con ningún índice sobreviviente
de un bloque posterior, porque de tenerlo habría quedado marcado en ese paso.
Cada cruce entre bloques aporta entonces exactamente un vecino a cada punta
en ambos sentidos, independientemente de la orientación del emparejamiento.

A lo sumo r/4 bloques pierden más de t/2 índices. Entre los demás elegir
q ≥ r/4 de un mismo color g y recortar cada uno a s = ⌈t/2⌉ índices.
La homogeneidad interna sobrevive a cualquier recorte. Cada punta tiene grado

    a + g(s−1) + (q−1)s.

El último término cuenta pares, no puntas. Por lo tanto

    M ≥ qs ≥ rt/8 ≥ ln b / (2048 ρ A).

Si r = 1 no se usa ningún cruce entre bloques. Si t = 1 no se borra nada.
Si D es vacío, directamente M = N. Complementar cambia a por 1−a y g por
2−g sin alterar D ni H.

### 2.4 Reducción · qué impone F chico

**Condicional.** Si F(Q) ≤ K ln m y N ≥ m^γ, de 2M ≤ F(Q) se sigue bajo (I)

    ln b ≤ (1024 K/γ) ρ ln(e/ρ) ln N.

Por contraposición, si ln b supera ese umbral debe existir U de tamaño ≥ N/8
con α(H[U]) < b. En particular, con b ≥ N^δ para δ > 0 fijo y ρ → 0,
(I) daría F(Q)/ln m → ∞. La misma conclusión vale en todo el régimen útil
del encargo.

**Abierto.** Falta una fuente de tales pares con (I) y ρ suficientemente
chico en los primos relevantes. La prueba no garantiza su existencia ni resuelve #82.

**Cortar.** Se alcanzó la cota pedida en dos rondas, sin simetría global ni
hipótesis de regularidad en un cociente. Queda sin revisión independiente.

**Medido · fricción de entrega.** Al guardar la única nota solicitada en
Dory (`teorema`, `mem_6210a277fdc58d23`), `guardar_nota` creó automáticamente
el commit `eaeba3df139be4ff5642945a9df9d3b113c83def` en Teorema pese a la
consigna sin commit. Verifiqué que sólo incluye la nota. Este informe quedó
fuera del commit. No reescribí el historial compartido.
