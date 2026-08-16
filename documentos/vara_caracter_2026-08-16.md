# La vara es una **suma de carácter sobre un ensemble con ventana de grados** — y falta la medición que la decide

**2026-08-16 (noche).** Identificación correcta del objeto, después de que mi ruta de
conteo se cayera. Etiqueta: **identificación (lectura del código exacto)** + el
experimento que falta. Script: `codigo/vara_caracter.py`. Estado global:
`estado_2026-08-09.md`.

---

## 1. Por qué mi Parseval no servía: **moví la suma equivocada**

`Λ_w` tiene dos sumas: una sobre el carácter `τ` y otra sobre los cores `F`. Apliqué
Parseval **sobre `τ`** — y `τ` toma **cuatro valores**. Parseval sobre un espacio de dos
bits no dice nada. **La cancelación vive en la suma sobre `F`**, que quedó intacta. Eso
explica por qué el modelo `Λ ≈ 1/N` falló por cuatro órdenes de magnitud: no había
convertido nada.

## 2. Lo que el objeto **es**, leído del código exacto

De `p1_puro.jl` (enumeración exacta, la que valida todo lo demás):

```
sg    = (−1)^{α − a₁ + d₁}                        ← una PARIDAD de la configuración
ratio = |Σ_{adm} g_τ(cfg)·sg| / Σ_{adm} |g_τ(cfg)|
```

con `α = |am|`, `a₁` el primer bit de `am`, `d₁` el grado del vértice 1 en el core, y el
**ensemble admisible** definido por `deg_i + a_i + b_i ∈ {q, q+1}` para todo `i` — **una
ventana de grados**.

⟹ **`ϱ^{k−w}` es la correlación entre una paridad y el peso, sobre un ensemble
condicionado por grados.** La vara **no** es "cancelación de signos" genérica: es una
**suma de carácter**, o equivalentemente una afirmación de **anti-concentración de la
paridad `α − a₁ + d₁` bajo el condicionamiento de la ventana**.

Eso importa porque cambia con qué herramientas se ataca, y porque explica el
comportamiento observado: condicionar por grados **correlaciona** con esa paridad a nivel
`1/poly`, que es exactamente el `k^{−0,9}` medido — un fenómeno de CLT local, no de
cancelación aleatoria (que daría `2^{−ck}`).

## 3. Lo que se sabe y lo que no, por zona de `w`

```
  w   k−w    Λ_w      ϱ_eff    vs ε=0,90995        zona
  0     7   0,2600   0,9083        CUMPLE      REGALABLE
  1     6   0,0100   0,6813        CUMPLE      hay que probar
  2     5   ~0       0,4676        CUMPLE      hay que probar
  3     4   ~0       0,3867        CUMPLE      hay que probar
  4     3   0,0200   0,5210        CUMPLE      hay que probar
  5     2   0,2100   0,6769        CUMPLE      hay que probar
  6     1   0,6700   0,8185        CUMPLE      hay que probar
  7     0   1,0000   1,0000        excede      REGALABLE (forzado)
```

**`w = 1`** — medido por DFT **hasta `k = 80`**: `ϱ_eff` **crece** de `0,862` a `0,945`,
decaimiento polinomial `~k^{−0,9}`, o sea `ϱ_eff → 1`. Excede la vara de T1 (`0,90995`)
alrededor de `k ≈ 40`. **No importa**: `w = 1` está en la zona regalable.

**`w` medios** — los que sostienen la vara: `ϱ_eff` medido `0,39–0,68` a `k = 7`. Cómodo.
⚠ **Pero no hay ninguna medición a `k` grande.** La DFT de `p1_rho` está construida para
`w = 1` (*"nivel k, w=1"*) y **nunca se extendió**.

## 4. ★ La pregunta decisiva — ✔ **CONTESTADA el mismo día**, en el rango disponible

> ✔ `vara_tendencia_wmedios_2026-08-16.md`: los perfiles `Λ_w` **ya estaban en los logs**
> para cada `k`, así que la pregunta se contesta sin cómputo nuevo. **El signo de la
> tendencia se da vuelta entre los extremos y el medio**: `w=0` y `w=1` crecen (`+0,027`,
> `+0,062`) mientras que `w = k/2` y `w = k/2+1` **decrecen** (`−0,055`/`−0,051` y
> `−0,028`/`−0,026`, idénticos en los dos hosts). ⟹ **el crecimiento hacia 1 es un
> fenómeno de la zona REGALABLE**, y en los `w` que sostienen la vara la tasa se mueve en
> la dirección favorable. ⚠ Con un aviso: **`w=0` cruza la vara ya a `k ≈ 7`** (`0,9083`
> contra `0,90995`) — hay que regalarlo **explícitamente**, no dejarlo bajo una cota
> uniforme que ahí es falsa. Sigue faltando la DFT a `w ≥ 2` para `k` grande.

## 4bis. La pregunta, como estaba planteada

> **En los `w` medios, ¿`ϱ_eff(w)` también crece hacia 1 —y entonces la vara falla
> asintóticamente— o se queda acotado debajo de `0,91`?**

Las dos respuestas son consistentes con todo lo medido hasta hoy:

- si **crece** (como en `w=1`), la vara falla para `k` grande y (TD) se cae con ella;
- si **se estabiliza**, la vara vale y la cadena cierra.

Y **no se puede decidir con lo que hay**, porque en los `w` que sostienen la vara todo lo
medido es `k ≤ 7` — y la lección del propio proyecto es que **a `k ≤ 8` una ley `1/k` se
disfraza de geométrica**: eso ya produjo un "margen 28 %" que hubo que retirar cuando la
DFT llegó a `k = 80`.

## 5. El experimento que lo decide

**Extender la DFT de la transferencia a `w ≥ 2`.** Es la **misma maquinaria** que ya llegó a
`k = 80` en `w = 1`; lo que cambia es el conjunto `J₀` sobre el que se restringe la suma.
Costo esperado: comparable (la DFT de `w=1` tardó 62 s a `k=80`).

**Es el cómputo de mayor valor que queda en el proyecto**, porque:

1. decide si la vara es demostrable o falsa — no la mejora, la **decide**;
2. ataca la única zona de `w` que la prueba necesita, que es justo la que nunca se midió;
3. reutiliza código validado (control `m1 = dft` a 6 dígitos).

⚠ Y hay que decir lo que implica el resultado negativo: **si `ϱ_eff` crece en los `w`
medios, no hay reparación por presupuesto** — sería una propiedad del objeto, no de la
medición, y (TD) tendría que reformularse como se reformuló P1 (de vara geométrica a barra
constante sobre un promedio).
