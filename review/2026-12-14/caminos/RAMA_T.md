# Camino T · B asimétrico con signos libres

14/12/2026 · Ola 4 · Objetivo `c540774bdffb7e3a04fd420b` · Astra, sesión `01a27729-b170`.
Sólo papel. Prueba de la autora, sin revisión independiente.
[Corte y preguntas](ANALISIS_CAMINOS.md#2-cuatro-primeros-lemas-y-cortes-previos) ·
[Triángulo original](LLUVIA_astra.md) · [Modelo, §3.2](../../../documentos/objetivo_2026-11-13/B/FILTRO_2.md).

## Ronda 1 · Probado · Pregunta 1

Para todo entero `m ≥ 5`, sean `L = ⌈log₂ m⌉`, `n = 2mL`. **Para cualquier elección
de signos σ y cualquier asignación de pares libres**, Δ tiene márgenes nulos,
`h = n²/(2L) + n` y `M = L`. De hecho, basta pedir una paridad común en las sumas
restringidas para obtener la misma cota superior.

### Probado · Admisibilidad

Cada bloque j se ordena `+1,−1,…,+m,−m`. En Δ, cada rango r lleva el cuadro
`[[1,−1],[0,1]]`. De r a s con r < s va `σ(j,r,s) [[1,−1],[−1,1]]` y en sentido
inverso va cero. Sólo se agrega un −1 de cada −r al +r del bloque siguiente,
con el cambio a +(r+1) módulo m en el paso de L a 1. Se prohíbe `v = +1` del primer bloque.

Los cuadros entre rangos tienen márgenes nulos. El cuadro de un rango deja filas
`(0,1)` y columnas `(1,0)`. El enlace exterior cancela cada unidad exactamente una
vez porque el corrimiento es biyectivo. El soporte tiene tamaño

    h = L [3m + 4 binom(m,2) + m] = 2Lm(m+1) = n²/(2L) + n.

Fuera de la diagonal hay a lo sumo una dirección con signo por par. En G se pone
arista para +1 y ausencia para −1. Así `B = J−Id−A_G+Δ` es binaria, también en la
diagonal, y conserva los márgenes de `J−Id−A_G`.

### Probado · Exclusión por paridad

Sea I no vacío que evita v. Supongamos que todas las filas y columnas de
`Δ[I,I]` suman lo mismo módulo 2, con residuo p. En cada bloque ocupado numeramos
los k elegidos por su **posición entre los elegidos**, de 1 a k. Para el de
posición i, sea eᵢ el indicador de que también se eligió su pareja exterior.
Dentro del bloque la fila tiene `k−i+1` entradas no nulas y la columna i entradas.
El enlace exterior aparece en una sola de las dos sumas si eᵢ vale 1. Por tanto

    0 ≡ fila + columna ≡ k+1+eᵢ                    (mod 2),
    p ≡ columna ≡ i + eᵢ · 1{el elegido es positivo} (mod 2).

**k impar.** Todas las eᵢ valen cero. La primera columna da p = 1 y la segunda
daría p = 0. Luego k = 1.

**k par.** Todas las eᵢ valen uno. Si p = 0 se alternan +,− empezando en +.
Si p = 1 se alternan −,+ empezando en −. El mismo orden rige en todos los bloques
pares ocupados. Cada uno tiene tantos positivos como negativos. Como cada negativo
arrastra a su positivo del bloque siguiente, éste tiene un enlace seleccionado
y también es par. Recorriendo el ciclo se ocupan todos los bloques. La biyección
exterior restringida sigue siendo biyectiva porque cada positivo seleccionado
también exige su predecesor. Hay así un mismo número a ≥ 1 de cada signo por bloque.

Sean Pⱼ y Nⱼ las sumas de los rangos absolutos elegidos de signo + y − en j.
El negativo de rango m del último bloque no puede elegirse porque exigiría v.
Entonces `Pⱼ₊₁ = Nⱼ` para j < L y `P₁ = N_L + a`. En consecuencia

    Σⱼ (Pⱼ − Nⱼ) = a.

- En el orden +,− cada positivo tiene rango a lo sumo el del negativo siguiente.
  La suma es ≤ 0.
- En el orden −,+ cada negativo tiene rango **estrictamente menor** que el del
  positivo siguiente, pues a igual rango el positivo va primero. La suma es
  ≥ La > a, ya que L ≥ 3.

Ambos órdenes son imposibles. Sólo quedan bloques vacíos o unitarios, de modo que
`|I| ≤ L`. Elegir +2 en cada bloque da la identidad en la restricción, con suma
entera común 1. Esto prueba `M = L` y descarta incluso un testigo mayor módulo 2.

**Cierre de ronda 1 · seguir.** La paridad queda decidida. Se omite §4.2.1.
Queda la pregunta 2 sobre conjuntos homogéneos.

## Ronda 2 · Probado · Pregunta 2

Para cada `m ≥ 5` hay una elección de σ y de los pares libres con
`hom(G) = max{α(G), ω(G)} ≤ 8 ln n`. Los resultados de la ronda 1 valen
simultáneamente para esa elección.

### Probado · Primer momento en transversales

Elegimos independientemente y con probabilidades iguales cada signo σ y cada
bit de arista libre. Llamamos transversal a un conjunto que toma a lo sumo un
vértice de cada par `{+r,−r}` de cada bloque j. El identificador del par es
`(j,r)`. Se puede repetir r en bloques distintos.

Fijemos un transversal de t vértices. De sus `binom(t,2)` pares,

- los internos a un bloque leen signos independientes. Cada uno usa un
  `σ(j,r,s)` distinto, multiplicado por dos signos de vértices ya fijados.
- Los enlaces exteriores prescriben ausencias. Forman un emparejamiento
  porque cada negativo tiene un único destino positivo y cada positivo un
  único origen negativo. Hay a lo sumo `⌊t/2⌋` de estos pares.
- Los demás leen bits libres distintos, independientes entre sí y de los σ.

Dados cualquiera de los dos colores y el transversal, un enlace incompatible
hace imposible la monocromía. En otro caso se exige un valor concreto por cada
bit aleatorio. Así, si X cuenta transversales homogéneos de tamaño t,

    E X ≤ 2 nᵗ 2^(−binom(t,2) + ⌊t/2⌋)
        ≤ 2^[1 + t(log₂ n + 1 − t/2)].

Con `t = ⌈2 log₂ n + 3⌉` esto es a lo sumo `2^(1−t/2) < 1`. Hay por tanto una
realización con X = 0. Todo conjunto homogéneo de tamaño H contiene un transversal
homogéneo de tamaño ≥ ⌈H/2⌉, tomando un representante por par ocupado. Resulta

    hom(G) ≤ 2(t−1) < 4 log₂ n + 6 ≤ 8 ln n,

donde la última desigualdad usa `n ≥ 30`.

### Probado · Alcance y corte

Con `h = Θ(n²/ln n)`, incluso bajo `hom(G) ≤ 8 ln n` el mayor regular que evita
v formado por parejas correspondientes completas tiene orden `2L`. En efecto,
en las dos copias sobre I los grados son `|I|−1` más las sumas de fila y de
columna de `Δ[I,I]`, respectivamente.

En cambio, dentro de G cada par de rangos de un bloque induce entre ellos
un emparejamiento perfecto. Los dos vértices del mismo rango no son adyacentes.
El bloque entero es (m−1)-regular de orden 2m y sobrevive en la copia intacta.
Así `F(R_B−v) ≥ F(G) ≥ 2m`, para toda elección de signos y pares libres.

**Abierto.** B₁, Q₀, TR y Erdős #82. La barrera atañe a las parejas completas
con índices iguales. La prueba no acota los regulares que usan lados distintos.

**Medido · Consulta documental.** Antes del ataque Dory confirmó el cerebro
`teorema`. Las consultas «emparejamientos firmados», «hom construcciones por
bloques» y «primer momento transversales» fueron léxicas, sin vectores.
Entre los resultados consultados no identifiqué esta prueba. La sincronización
se frenó con `Hay cambios sin commitear; no se sincroniza para no tocarlos`.
Se usó el índice local y la guía de notas de Teorema. Sin cómputo matemático.

**Cierre de ronda 2 · cortar.** Ambas preguntas resueltas afirmativamente.
Se cumple el corte sellado. Sin tercera ronda.
