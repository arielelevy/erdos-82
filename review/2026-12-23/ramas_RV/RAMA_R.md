# Rama R · residuos módulo p con tamaño fijo · 23/12/2026

**Autor:** frente `teorema-A-2` (Claude Sonnet 5.6). Sólo papel.
**Gate G (23/12, teorema-A, Opus 5.6): pasa; es de un agente. Ver `GATE_RV.md`.**
**Criterio sellado:** `rama-R` (19/12). **Estado:** PROBADO, con gate de un agente.

## Enunciado

Para cada C > 0 existen c, A > 0 y m₀ tales que todo X de orden m ≥ m₀ con hom(X) ≤ C ln m contiene un
inducido Y de orden l ≥ cm con lo siguiente. Para cada primo 3 ≤ p ≤ √(ln l), con k = ⌊c ln l / ln p⌋ y
t = ⌈A p² k ln p⌉, al menos una fracción 1 − l^(−1/4) de las k-tuplas ordenadas S = (x₁,…,x_k) de puntos
distintos de Y cumple

    ∀z ∈ F_p^k  ∃T ⊆ Y∖S,  |T| = t,  |N_Y(x_i) ∩ T| ≡ z_i (mod p)  para todo i.

## Insumo citado

Bukh–Sudakov, lema 2.2, en la forma de Narayanan–Sahasrabudhe–Tomon, teorema 2.2 (arXiv:1609.01705, p. 4).
Para C fijo y exponente 1/5 existe c₀ = c₀(C) > 0 tal que X (C′-Ramsey, C′ fijo según C) contiene un inducido Y
de orden l ≥ c₀m en el que, para cada x ∈ Y, a lo sumo l^(1/5) vértices y ∈ Y cumplen
|N_Y(x) △ N_Y(y)| < c₀ l. La distancia se mide dentro de Y.
La cita la verificó [GATE_P §3](../../2026-12-14/caminos/GATE_P.md). **Este frente no releyó la fuente.**

## Prueba

Sea ε = c₀, c = min{c₀, 1/8}, A = 8/ε. Vale l ≥ c₀m ≥ cm. Fijar p y sus k, t. Para l grande, k ≥ 1.
Sea a_x ∈ F_p^Y la fila de adyacencia (0/1) de x en Y. Nótese p^k ≤ l^c.

**1. Casi toda tupla es genérica.** Decir que S es genérica si para todo λ ∈ F_p^k ∖ {0} y todo a ∈ F_p

    #{y ∈ Y : Σ λ_i a_{x_i}(y) ≠ a} ≥ εl/2.

Si S no es genérica, sea j el último índice con λ_j ≠ 0. Dividiendo por λ_j, la fila a_{x_j} difiere en menos
de εl/2 posiciones de g = a − Σ_{i<j} λ_i a_{x_i} (con λ, a reescalados). Hay a lo sumo p^j ≤ p^k vectores g
determinados por x₁,…,x_{j−1}. Para un g fijo, dos vértices con fila a menos de εl/2 de g tienen filas a menos
de εl entre sí. Por diversidad hay a lo sumo l^(1/5) + 1 de ellos. Condicionado a x₁,…,x_{j−1}, el punto x_j es
uniforme entre l − j + 1 ≥ l/2 vértices. Sumando sobre g y sobre j ≤ k,

    Pr[S no genérica] ≤ k · p^k · 2(l^(1/5)+1)/l ≤ 4k · l^(c + 1/5 − 1) ≤ 4k · l^(−0,675) ≤ l^(−1/4)

para l grande, porque k = O(ln l).

**2. Toda tupla genérica alcanza todos los residuos.** Sea Y′ = Y∖S, N = l − k. Para λ ≠ 0 poner
f_λ = Σ λ_i a_{x_i} en Y′. Cada valor a falta en al menos εl/2 − k ≥ εN/4 puntos de Y′.
Sean y, y′ uniformes e independientes en Y′ y ω = e^{2πi/p}. Entonces
Pr[f_λ(y) ≠ f_λ(y′)] = 1 − Σ_a μ_a² ≥ 1 − max_a μ_a ≥ ε/4, donde μ es la distribución de f_λ.
Para d ≠ 0 en F_p vale cos(2πd/p) ≤ cos(2π/p) ≤ 1 − 8/p², por 1 − cos θ ≥ 2θ²/π² en |θ| ≤ π. Luego

    |E ω^{f_λ(y)}|² = E cos(2π(f_λ(y) − f_λ(y′))/p) ≤ 1 − (8/p²)(ε/4) = 1 − 2ε/p²,

así que |E ω^{f_λ}| ≤ exp(−ε/p²).

Sortear t columnas y₁,…,y_t independientes y uniformes en Y′. Por inversión de Fourier en F_p^k,

    Pr[Σ_s a_{x_i}(y_s) ≡ z_i ∀i] = p^(−k) Σ_λ ω^(−λ·z) (E ω^{f_λ})^t ≥ p^(−k) (1 − Σ_{λ≠0} exp(−εt/p²)).

Como t ≥ A p² k ln p y A = 8/ε ≥ 2/ε, exp(−εt/p²) ≤ p^(−2k). La probabilidad es ≥ p^(−k)(1 − p^(−k)) ≥ (2/3)p^(−k).

**3. Sin repetición.** La probabilidad de que dos columnas coincidan es ≤ t²/(2N). Acá p² ≤ ln l y
k ln p ≤ c ln l, así que t = O_C(ln² l) y t²/(2N) = O_C(ln⁴ l / l). Es menor que (1/3)p^(−k), porque
p^(−k) ≥ l^(−c) ≥ l^(−1/8). Por lo tanto hay t columnas **distintas** con los residuos pedidos. Ése es T. ∎

## Alcance

- Usa sólo la diversidad. La hipótesis sobre hom entra únicamente por ella.
- Los dos m₀ y l grandes son uniformes en p ≤ √(ln l).
- **No acerca solo a #82.** Da grados de S **módulo p** contando vecinos en T. Los grados enteros pueden diferir
  en mucho más que p (t es del orden de ln² l y p ≤ √(ln l)). Tampoco controla los grados de T.
- El análisis (§2 R) la estimaba en 2–3 rondas. Salió en una porque la recursión sobre el último índice de λ
  evita el control de rango que allí se daba por blanco intermedio.
- Sin atribución de novedad. No se buscó antecedente.

## Qué mirar en el gate

1. El enunciado citado de diversidad (exponente 1/5, distancia en Y, constante uniforme).
2. El paso 1: que g dependa sólo de x₁,…,x_{j−1} y del par (λ, a) reescalado.
3. La constante de la cota de Fourier y la corrida de cuantificadores (c, A dependen sólo de C).
