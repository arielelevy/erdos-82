# N4: evicción, y la auto-cota de pobreza que disuelve el factor 3

**2026-08-08 (noche).** Idea N4 del plan (`plan_ideas_2026-08-08.md`): "la deficiencia viaja
con el cupo, no con el vértice". Al formalizarla cayó algo mejor: un lema de dos líneas
(consecuencia directa del Lema P de hoy) que hace **innecesario** el cómputo de clausura
que fallaba por factor ≈3, y **supersede el Caso B** de `RAM_clausura_dicotomia_2026-08-08.md`
en su papel de obstáculo de conteo. Etiquetas: **Probado / Esquema / Abierto**.

Notación como en la nota de la dicotomía: `x* > 2/3` (⟺ `c < 1/log₂3 ≈ 0.631`, cubre (RAM)),
`γ(a) = #{c : D(a,c) < x*m}/m`.

## 1. ★ Lema E (auto-cota de pobreza) — **Probado, dos líneas**

> **Lema E.** Si `x* > 2/3`, entonces para todo `ζ ≤ 1/2`:
> `#{u : γ(u) < ζ} ≤ ζm + 1`.
>
> *Prueba.* Si nadie tiene `γ < ζ`, listo. Si `a` tiene `γ(a) < ζ`, sea `W` su conjunto
> lejano: `|W| ≥ m − ζm − 1` y (Lema P + triángulo, `2(1−x*) < x*`) todo par dentro de `W`
> es cercano ⟹ todo `u ∈ W` tiene `γ(u) ≥ (|W|−1)/m ≥ 1 − ζ − 2/m ≥ ζ`. Luego los `ζ`-pobres
> viven en `close(a) ∪ {a}`, que tiene `≤ ζm + 1` elementos. ∎

Más aún: la prueba da **bimodalidad** — si existe un `ζ`-pobre, todos salvo `≤ ζm+1`
vértices son `(1−ζ−2/m)`-**ricos**. El perfil de riqueza tiene un hueco `(ζ, 1−ζ)`.

> **Corolario E1 (la clausura cierra por conteo).** Para todo `a` con `γ(a) ≥ γ₀` y todo
> `ζ < γ₀`: `|close(a) ∩ {γ ≥ ζ}| ≥ (γ₀ − ζ)m − 1`.
>
> *Prueba.* `|close(a)| ≥ γ₀m` y los no-`ζ`-ricos son `≤ ζm + 1`. ∎

**Qué muere acá**: el cómputo `γ₀ + ρ(γ₀) ≤ 0.37 < 1` de TRAZA_v2 §3 usaba Markov sobre el
Lema D (`E[γ] ≥ 1/3`), que es ajustado y no daba más. El Lema E sale del **Lema P**, no del
Lema D, y da `ρ(ζ) ≥ 1 − ζ − 1/m`: la intersección testigos-cercanos ∩ ricos tiene margen
`(γ₀−ζ)m` — positivo para cualquier `ζ < γ₀`. **El factor 3 no se recupera: se vuelve
irrelevante.** Y la tensión de dos niveles del Caso A/B (que pedía `γ₀ > 1−η` y
`γ₀ < 1/3` a la vez) desaparece con él.

## 2. La evicción: qué compra encima del Lema E — **Probado en esperanza**

Reformulación: cada movimiento suma `±(e_{cupo(u)} + e_w)` donde `u` es **cualquier**
vértice de `S` (el que se va; su cupo hereda `deg_S(u)±1`) y `w` el que queda tocado. Para
arreglar la deficiencia de `v` hay **dos rutas**:

- **(i) `v` se queda** (`v = w`): testigo `c ∈ Dir(v) ∩ close(u)` para **algún** `u ∈ S` —
  la unión sobre `u`, no un par prescripto;
- **(ii) `v` se va** (`v = u`): testigo `c ∈ close(v)` con el desacuerdo en algún `w` del
  mismo signo — la deficiencia se muda a un cupo fresco.

Consecuencia: la abundancia direccional que hace falta es sobre la **unión de pares del
mismo signo**, no por par. Para matarla, el adversario necesita
`close(u) ∩ (∪_{v∈S⁺} Dir(v)) = ∅` para todo `u ∈ S⁺` — y la unión de `~y/4` conjuntos de
dirección de tamaño `ηm` sobre vértices de un `S` aleatorio cubre `(1 − e^{−Ω(ηy)})m`
salvo que las vecindades se solapen masivamente, que es estructura de casi-gemelos a
escala del host: **el caso 1 del Teorema T v2 (Lema A1, `F ≥ ηm`)**. La dicotomía existente
absorbe la excepción.

**Abierto (adversarial de signos)**: falta descartar que el adversario correlacione la
disponibilidad de signos con los signos de las deficiencias a lo largo del camino; en
esperanza sobre `S` la cuenta cierra con margen `m^ν`.

## 3. La cascada de niveles: el presupuesto de riqueza cierra — **Esquema**

Con el Corolario E1, cada testigo que entra puede elegirse `(ζ/2)`-rico cuando su plantilla
era `ζ`-rica (pool `≥ (ζ/2)m − 1`). El nivel se degrada a lo sumo a la mitad **por
generación**, no por paso: con `y` originales de nivel `Θ(1)`, una trayectoria de
`T = O(y^{3/2})` pasos tiene profundidad de generaciones `O(T/y) = O(√log m)` ⟹ nivel final
`≥ γ₀·2^{−O(√log m)} = m^{−o(1)}`, y la abundancia sólo pide nivel `≥ m^{−ν}` (peso
`m^{−c/c*}` con pool `ζm`). **El presupuesto cierra con exponente de sobra.**

## 4. Estado de (RAM) después de N4

```
Lema P (pobreza ⟹ bola)                  PROBADO   (nota de la dicotomía, hoy)
Lema E (auto-cota: #{γ<ζ} ≤ ζm+1)        PROBADO   dos líneas; bimodalidad incluida
Corolario E1 (clausura por conteo)        PROBADO   margen (γ₀−ζ)m; factor 3 irrelevante
Dirección por unión (evicción)            PROBADO en esperanza; excepción = A1 (T v2 caso 1)
Cascada de niveles (presupuesto)          ESQUEMA   profundidad O(√log m), cierra con m^{−o(1)}
Adversarial de signos                     ABIERTO   correlación signo-disponibilidad en el camino
Condicionamiento de la trayectoria        ABIERTO   el "último enunciado" de TRAZA_v2 §4: hacer
                                                    los pasos con unión sobre trayectorias
                                                    (martingala / re-muestreo), ahora sin hueco
                                                    de conteo debajo
```

**Lectura**: después de N1 y N4, (RAM) ya no tiene ningún hueco de **conteo**. Quedan dos
enunciados de naturaleza probabilística-dinámica (signos y condicionamiento), que es
exactamente el tipo de cosa que se cierra con re-muestreo/martingala estándar — trabajo
técnico, no idea faltante. El Caso B de la nota de la mañana queda **superseded** como
obstáculo (sus dos ramas siguen siendo interesantes como estructura, pero ya no bloquean).

**Empíricamente** ya estaba todo verde (clausura vacía, steering 99–100 %, umbral dinámico);
ahora la teoría alcanzó a la medición en el frente de conteo.

**Siguiente**: redactar el argumento de trayectoria (re-muestreo: en cada paso se
re-sortea el testigo entre `≥ m^{1−o(1)}` candidatos, la exposición de aristas es
`O(y^{3/2}·y) = polylog` de las `Θ(m²)` disponibles — la holgura es enorme; unión sobre
las `≤ (m^{o(1)})^{T}` trayectorias contra pesos `m^{−νT}`…) — y si cierra, escribir
**Teorema (RAM)** completo con `c = ½ + δ`, `δ < 0.13`.
