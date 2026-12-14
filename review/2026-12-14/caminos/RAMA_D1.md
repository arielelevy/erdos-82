# D₁ · Cubrir por trasladados · 14/12/2026
**Corte previo.** Sean p primo impar, a de orden impar ℓ ≥ 3 en 𝔽_p^×, H = ⟨a⟩,
Q = 𝔽_p^×/(±H), N = (p−1)/(2ℓ), T = { [a^j−1] : 1 ≤ j < ℓ } y k = |T|.
Sea τ el mínimo número de trasladados de T⁻¹ que cubren Q.
**Prueba** si existe C absoluto tal que τk/N ≤ C para todos los pares p,a.
**Refutación** si hay una sucesión con τk/N → ∞. **Parcial** si se quita ln k
sólo bajo hipótesis extra o si la mejora del factor sigue sin cota absoluta.
Inversión preserva τ, así que se puede trabajar con T. El volumen da τ ≥ N/k.
[Encargo](encargo-ola1-astra-A.md) · [D₀](LLUVIA_astra.md). Veredictos del autor en papel.
Astra A · sesión 01a276d7-e564-7b53-ade7-7f7ca4e51551 · gpt-6.3-astra.

## Ronda 1 · Probado, cobertura local sin pérdida logarítmica

Usar notación aditiva en Q. Se permite trasladar T y trabajar con un subconjunto
S = {0,s₁,…,s_d} de ese trasladado. Sea π : ℤ^d → Q la aplicación que envía eᵢ a sᵢ.
Sea A un grupo abeliano de orden d+1. Asignar sus d elementos no nulos, una vez cada uno,
como imágenes de los eᵢ por un homomorfismo χ : ℤ^d → A.

**Probado.** Si para un entero R > d ≥ 1 se cumple

    π(v) = 0 y ‖v‖₁ ≤ 2R+2   ⇒   χ(v) = 0,                         (C)

entonces

    τ ≤ N/(d+1) · (R+1)R/((R−d+1)(R−d)).

En particular R = 3d da τ ≤ (9/4)N/(d+1). No hace falta que π sea inyectiva
en la bola ni que χ se defina globalmente en Q.

**Demostración.** Escribir U_j = π({v : ‖v‖₁ ≤ j}). En U_{R+1} hay un color
γ(πv) = χ(v) bien definido usando preimágenes de norma ≤ R+1, por (C).
Ordenar los N centros c ∈ Q al azar uniformemente. A cada x asignarle el primer centro
c(x) con x ∈ c(x)+U_R. Dar a cada centro c un color α_c uniforme en A, independiente
del orden. Para x, los d+1 candidatos y = x−s, s ∈ S, tienen colores γ(y−c(x))
todos distintos, pues a una preimagen de x−c(x) se le resta 0 o un eᵢ.
Elegir el único y del color α_{c(x)}. Los trasladados y+S cubren Q.

Para un y fijo, sólo pueden pedirlo los x ∈ y+S. Todos sus centros admisibles están
en y+U_{R+1}, y todos admiten los centros de y+U_{R−1}, por simetría y subaditividad.
Para que c sea usado por alguno de esos x, debe preceder a todo centro distinto de c
de la intersección indicada. La probabilidad es ≤ 1/|U_{R−1}|. Condicionado al orden,
cada centro usado pide y con probabilidad a lo sumo 1/(d+1), porque sólo importa
el color γ(y−c). Por unión y suma sobre y, el costo esperado es a lo sumo

    N |U_{R+1}| / ((d+1)|U_{R−1}|).

**Probado, crecimiento con colisiones.** Para cada elemento de π(ℤ^d) elegir el vector
de norma mínima, desempatando por orden lexicográfico. Si v fue elegido, también lo fue
cada u obtenido acercando sus coordenadas a cero sin cambiar signos. Si hubiera un u′
mejor, v−u+u′ mejoraría a v por la igualdad ‖v−u‖₁ = ‖v‖₁−‖u‖₁ y la invariancia
del desempate por traslación. Separar los elegidos por soporte y signos.
Dentro de un soporte fijo de tamaño h > 0 y signos fijos, restar 1 a los valores absolutos.
Queda una familia de vectores no negativos cerrada hacia abajo. Si b_j cuenta sus capas,
bajar una unidad en cada coordenada i posible con peso igual a su valor da
peso saliente j+1 en la capa j+1 y entrante ≤ j+h en la capa j. Luego (j+1)b_{j+1} ≤ (j+h)b_j. Por tanto b_j/binom(j+h−1,h−1)
es no creciente. Al sumar capas, la cantidad hasta radio original t dividida por
binom(t,h) es no creciente para t ≥ h, pues es un promedio de esas razones iniciales.

Como R > d, incluso para h = d se tiene R−1 ≥ h. El soporte vacío aporta 1.
Sumando por soportes y signos, la razón entre los volúmenes es a lo sumo

    max_{0≤h≤d} binom(R+1,h)/binom(R−1,h) = (R+1)R/((R−d+1)(R−d)).

El máximo está en h = d por cancelación de factoriales. Uso aquí la simplificación
de la coordinadora, que mejora e a 9/4 para R = 3d.

**Seguir.** Uso esta última cota con R ≥ 3d para verificar (C) en D₀.

## Ronda 2 · Probado para ℓ primo y p grande

**Probado.** Supongamos ℓ primo ≥ 5, d = (ℓ−3)/2, R > d entero. Si

    log₂ p > (ℓ−1)(2R+3),

entonces k = d+1 y τk/N ≤ (R+1)R/((R−d+1)(R−d)). Con R = 3d se obtiene τk/N ≤ 9/4
si log₂ p > (ℓ−1)(3ℓ−6). Si log₂ p/ℓ² → ∞, tomar
R = ⌊log₂ p/(4(ℓ−1))⌋ para obtener τk/N → 1. Para ℓ = 3, k = 1 y τ = N.

**Demostración.** Volver a notación multiplicativa. Tras dividir T por [a−1],
sus elementos están representados por

    P_j(a) = 1+a+⋯+a^(j−1),      1 ≤ j ≤ (ℓ−1)/2,

porque los exponentes j y ℓ−j dan la misma clase. P₁ = 1. Colorear el índice j
por su clase en A = 𝔽_ℓ^×/{±1}. Son todos los colores una vez. Definir π y χ
en las d coordenadas j ≥ 2 por estas clases de P_j(a) y j, respectivamente.

Si π(v) es trivial, existen σ ∈ {±1} y 0 ≤ t < ℓ con f(a) = 0 módulo p, donde

    f(X) = ∏ P_j(X)^(v_j⁺) − σ X^t ∏ P_j(X)^(v_j⁻),

y v_j⁺, v_j⁻ son las partes positiva y negativa, no negativas. Sea ζ una raíz compleja
primitiva de orden ℓ. El producto M = ∏_{i=1}^{ℓ−1} f(ζ^i) es un entero divisible por p.
En efecto, es el determinante de multiplicar por f en ℤ[X]/(1+X+⋯+X^(ℓ−1)),
por evaluación en las raíces sobre ℂ. Módulo p, evaluar en a anula la imagen y no anula 1.

Si ‖v‖₁ ≤ 2R+2, entonces

    |f(ζ^i)| ≤ 2 (2/|1−ζ^i|)^(2R+2),
    |M| ≤ 2^((ℓ−1)(2R+3)) / ℓ^(2R+2),

pues el producto de los |1−ζ^i| es ℓ. La hipótesis da |M| < p, luego M = 0.
Por irreducibilidad de 1+X+⋯+X^(ℓ−1) (Eisenstein en ℓ tras X ↦ X+1),
ese polinomio divide a f en ℤ[X]. Evaluar en 1 da ℓ | f(1), es decir

    ∏ j^(v_j⁺) ≡ σ ∏ j^(v_j⁻)    (mod ℓ).

Es exactamente (C). Esto también excluye coincidencias de los P_j(a) en Q,
pues una coincidencia daría una relación de longitud ≤ 2 entre colores distintos.
La ronda 1 prueba el resultado.

**Probado, excepciones finitas explícitas.** Fijados ℓ primo ≥ 5 y R > d,
hay a lo sumo

    2ℓ · 2^d · binom(2R+2+d,d) · (ℓ−1)(2R+3)

primos p que pueden fallar (C) para algún a. En efecto, para cada v con color
no trivial, cada σ y cada t, el argumento en 1 excluye M = 0. Un entero no nulo
de ese tamaño tiene a lo sumo (ℓ−1)(2R+3) factores primos distintos.
Contar signos y valores absolutos de v por barras y estrellas da el resto.
Esta cuenta permite p menores que el umbral fuera de un conjunto excepcional.

**Girar.** El régimen anterior no cubre ℓ/log p → ∞, donde D₀ daría una mejora
superlogarítmica para Q₀. Busco una cota en el extremo de orden grande, sin primalidad de ℓ.

## Ronda 3 · Probado en el extremo denso. Alcance de (C)

**Probado.** Para cualquier ℓ del encargo,

    1−k/N ≤ β := (N−1)(p−ℓ)/(ℓ−1)².
    N β^t < 1, t entero positivo   ⇒   τ ≤ t.

En particular, para cada δ > 0 fijo y ℓ ≥ p^(2/3+δ) se quita ln k.
Para p suficientemente grande basta cualquier entero t ≥ 1 con 3δt > 1/3−δ,
pues N ≤ p^(1/3−δ)/2 y β = O(p^(−3δ)). Para ℓ ≥ p^(3/4) se tiene T = Q
para p grande, pues Nβ ≤ p³/(4ℓ²(ℓ−1)²) ≤ 1/4+o(1).

**Demostración.** Sea m_y el número de h ∈ H distintos de 1 con [h−1] = y.
Para un carácter no trivial ψ de Q, levantarlo a 𝔽_p^× y poner ψ(0) = 0.
La suma W(z) = Σ_{h∈H} ψ(h−z) es constante en H por cambio de variable.
Al expandir el cuadrado,

    ℓ |W(1)|² ≤ Σ_{z∈𝔽_p} |W(z)|² = ℓ(p−1)−ℓ(ℓ−1).

Cada par diagonal aporta p−1. Para h ≠ h′, (h−z)/(h′−z) recorre el cuerpo
salvo 1 cuando z ≠ h′, con suma de caracteres −1. Así |W(1)|² ≤ p−ℓ.
Por ortogonalidad en Q (suma geométrica en este grupo cíclico),

    (N−k)((ℓ−1)/N)² ≤ Σ_y (m_y−(ℓ−1)/N)²
                      = (1/N) Σ_{ψ≠1} |W(1)|² ≤ (N−1)(p−ℓ)/N.

Esto da la primera desigualdad. Con t traslados independientes uniformes quedan
en esperanza N(1−k/N)^t clases sin cubrir. Si es menor que uno, alguna elección cubre.

**Probado, respuesta a la crítica.** (C) sí puede valer con ℓ/log p → ∞ y k → ∞.
Cuando T = Q tomar S = Q, d = k−1 y χ = π con A = Q. Toda relación conserva el color.
Hay una familia infinita incluso con N creciente. Elegir primos r ≡ 3 módulo 4 cada vez
mayores (un divisor primo de 4 por el producto de los anteriores menos 1 tiene ese residuo).
Tomar x ≡ 1 módulo 4 múltiplo de todos los primos impares ≤ (4r)^4.
El entero 1+x+⋯+x^(r−1) es 3 módulo 4, por lo que tiene un divisor primo p ≡ 3 módulo 4.
Se tiene p > (4r)^4. Además x tiene orden r módulo p, pues x ≡ 1 módulo p
implicaría p | r. Así ℓ = (p−1)/(2r) es impar, N = r y ℓ ≥ p^(3/4)
para r grande, pues p^(1/4) > 4r. Elegir a de orden ℓ en el grupo cíclico.
Es el régimen saturado k = N = o(ℓ). No resuelve k comparable con ℓ.

**Probado, restricción en el régimen disperso.** Si (C) vale con R = 3d y
log N = o(d), obliga a τ(d+1)/N ≤ 1+o(1). En efecto, repetir la ronda 1 con
cualquier radio j entre d+1 y 3d. El producto de |U_{j+1}|/|U_{j−1}| sobre esos
2d radios es ≤ N² por cancelación. Algún cociente es ≤ N^(1/d).
Además, si cada elemento del subgrupo generado por S tiene preimagen de norma ≤ R,
(C) fuerza d+1 | N. En tal caso γ está definido en todo el subgrupo y
γ(x+sᵢ) = γ(x)+χ(eᵢ) por las preimágenes de norma ≤ R+1. Iterando en los generadores
se obtiene un homomorfismo sobre A, lo que prueba la divisibilidad.

**Cortar D₁ · Parcial declarado.** Cuando d ≍ k ≍ ℓ y ℓ/log p → ∞ ya los 2^d vectores
binarios fuerzan colisiones. (C) exige que todas las cortas preserven color.
La prueba de la ronda 2 admite relaciones ciclotómicas genuinas, incluidas las de
distribución cuando correspondan, pues sólo usa su evaluación en 1 para ℓ primo.
No controla las coincidencias adicionales módulo p en esta escala. Para ℓ compuesto
tampoco se dispone de la misma coloración por todos los índices.
Queda abierto si existe C absoluto en general, en particular en el rango disperso
anterior. D₀ sólo mide la garantía por órbitas. No se deduce Q₀ ni #82.
