# ¿Cómo subimos de `0,5224`? — la constante está capeada, y **toda la familia Ramsey también**

**2026-08-16.** Respuesta a *"¿qué hace falta para subir? ¿otra técnica? ¿reanimar los
swaps?"*. Estado global: `estado_2026-08-09.md`.

---

## 1. Dentro de esta arquitectura: el techo es `0,5356` y es **externo**

```
T2 = 0,5224   ← hoy
T1 = 0,5356   ← el máximo de la arquitectura, con (H1)
```

Y `δ* = 0,0356` **no se mueve optimizando**: es una **envolvente de Ramsey off-diagonal**
sobre toda la banda `λ ∈ [2,3]`, con mínimo **plano**, confirmada por cinco vías. Subirla
requiere el **pedido externo `R(k, 2,56k) ≤ 7,106^k`** — un problema abierto de Ramsey, no
nuestro. Mejorar sólo `λ = 2,56` no compra nada porque `λ = 2,5` está a `0,01 %`: haría
falta mejorar `h(λ)` un `2,6 %` **en toda la banda**.

⟹ **el margen disponible dentro de la arquitectura es `0,5224 → 0,5356`, y está tapado por
un problema ajeno.**

## 2. ★ Y lo que importa de verdad: **la familia entera está capeada en `2·log₂n`**

`kswaps_plan` §3 lo dice, y es la frase más importante para decidir dónde invertir:

> *"A escala `y = ω(log m)` la dicotomía **no puede** cerrarse por books: GNNW concluye por
> `hom = max(ω,α)` y **ninguna ruta Ramsey pasa de `2·log₂n`** (Erdős 1947)."*

**Ninguna.** El techo de *toda* la familia Ramsey —no de nuestra variante, de la familia—
es `2·log₂n`, una **constante** por `log n`. Estamos en `0,52`; aunque se llegara a `2`, el
cociente `f(n)/log n` seguiría **acotado**.

⟹ **subir la constante no es un camino hacia #82.** Es mejorar un resultado dentro de una
familia que está probado que no puede resolver el problema. Vale como resultado —es lo que
el manuscrito ofrece— pero **no como estrategia**.

## 3. La única línea viva que NO está capeada: `k`-swaps / A1-A2 a escala `ω(log m)`

La misma sección dice qué hay del otro lado:

> *"Hay que re-armarla sobre **A1/A2** (clases de gemelos ⟹ `F ≥ τ`, con `τ`
> **potencialmente polinomial**)."*

**`τ` potencialmente polinomial** — o sea `n^c`, no `log n`. Ésa es la diferencia
cualitativa: la línea `k`-swaps no vive en el régimen de las constantes, vive en
`ω(log m)`, que es **exactamente donde el problema se juega**.

Por eso "reanimar los swaps" no es lo mismo que "subir de `0,5224`": **son preguntas
distintas**, y la segunda es la que corresponde a #82.

⚠ **Y su estado real, sin adornos**: prioridad baja, con un **hueco de `log m`** — la rama
estructural da `O(1)` donde el boost necesita `Θ(log m)` (`kswaps_B2_A1A2`). No es una
línea lista para cobrar; es una línea con un hueco identificado.

## 4. Lo concreto: **dos criterios prefijados que nunca se corrieron**

> ⚠⚠ **DESACTUALIZADO (17/08).** Los dos se corrieron: **`C4` pasó** (16/08) y **`C3` ya estaba
> corrido desde el 11/08, y FALLÓ** (`kswaps_B2` §2: `τ = O(1)`). Esta sección queda como
> registro de los criterios, no como lista de tareas. `documentos/R1_C3_ya_estaba_decidido_2026-08-17.md`.

Y acá está lo accionable. `kswaps_plan` dejó los criterios escritos **antes** de medir, y
ninguno se ejecutó:

> **C3 (el decisivo).** El bloque cierra si la negación del perfil a escala `y = ω(log m)`
> produce un `τ` **creciente en `y`** (no constante). **Si `τ` queda `O(1)`, la rama
> estructural no paga y hay que rediseñar la dicotomía, no ajustar constantes.**

> **C4 (barato).** Greedy sobre `k`-swaps de granularidad 1 **enumerados** (no muestreados
> — eso mide *buscabilidad*, no *disponibilidad*). Con enumeración completa, la fracción de
> conjuntos desde los que existe una bajada debe **crecer con `k`** a `c` fija en la escala
> dura (`y = 12`). Control: `k=1` debe reproducir el `0–4 %` de `medir_steering`; **si no lo
> reproduce, el script no es comparable y no se lee nada más**. `contar_kswaps` ya los
> enumera (109 para `k=2`, 1435 para `k=3` a `m=40, y=10`).

**C4 es barato y tiene su control de validez incorporado.** C3 es el que decide si la línea
vive.

## 5. Recomendación

```
NO perseguir      0,5224 → 0,5356. Es squeeze marginal, tapado por un problema
                  ajeno (Ramsey off-diagonal), y aunque saliera sigue capeado
                  en 2·log₂n por Erdős 1947.

SÍ correr         C4 primero (barato, con control propio) y después C3.
                  C3 es binario: si τ crece con y, la línea vive y apunta a
                  τ POLINOMIAL; si τ queda O(1), se rediseña la dicotomía —
                  y eso también es información, porque cierra una ruta.

Y mientras        terminar lo que está: la vara → (H_w-cond), y el manuscrito.
                  El 0,5224 es un resultado que vale por el APARATO, no por
                  el número, y eso ya está escrito así.
```

⚠ **La honestidad del encuadre importa acá**: el manuscrito no debe sugerir que `0,5224`
es un paso hacia `f(n)/log n → ∞`. **No lo es, y está probado que ninguna ruta de esa
familia lo es.** Lo que ofrece es el aparato —que no usa Ramsey para generar la ganancia—
y los límites con certificado. Eso ya está en §4, y conviene que siga así.
