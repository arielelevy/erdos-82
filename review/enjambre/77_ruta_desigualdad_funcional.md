# 77 · Ruta hacia `n^c`: una desigualdad funcional para `f(n)`

Autor: un agente (Claude Fable 5.2), sin subagentes. **Sin gate.** Tanda 5–8 del enjambre, 24/12/2026.
La sesión se cortó una vez por límite de uso; el informe se escribió en la segunda mitad, con unos 20 minutos.
`~/howe82` existe (se ven `Conjectures`, `Ctl.lean`, `Gate.lean`); no se abrió ningún archivo Lean para este encargo.

## Resumen

- El **mecanismo** que propone el encargo (regular inducido → clases de traza → iterar dentro de una clase grande)
  **no da la desigualdad funcional**: su primer lema es **falso en `G(n,½)` para todo `n` grande**, usando que
  `f(m)/log m → ∞` (la prueba formal ajena de la cabecera). La cuenta es un primer momento, escrita abajo.
- Truncando el mecanismo para que sobreviva a `G(n,½)`, la ganancia aditiva por paso queda topeada en `log₂ n` y la
  iteración da `O(log n)`: es la recursión de Ramsey. No sube de `log`.
- Hay además una segunda falla independiente: **el empalme de grados**. `F` no recuerda el grado, y dos regulares
  homogéneos entre sí sólo se suman si los grados (o cogrados) coinciden. Testigo: `K_t ⊔ K̄_t`, `F = t+1`, no `2t`.
- La **desigualdad funcional en sí** (como enunciado sobre la función `f`) queda **ABIERTA**: ningún testigo la refuta,
  porque los testigos acotan `F(G)` de un grafo, no `f`. Lo que se refuta es la ruta para probarla.

## 0. Búsqueda previa en el repo

Busqué `autorreducci|superaditiv|desigualdad funcional|f(n^|clases de traza` en `MAPA.md`, `review/enjambre/` y
`historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`: **sin apariciones** (la salida del `grep` se perdió al cortarse la
sesión; no lo repetí con otros patrones, así que «no se intentó» es PARCIAL). No leí los informes 06, 07 y 13 por
falta de tiempo. Lo que sí está en la cabecera de `AGENTS.md` y toca esta ruta:

- «`F_H ≥ F/c` ∀K ⟺ #82» y «todo enunciado puntual sensible a gadgets bajo F chico se rompe o equivale a #82»
  (filtro del injerto, 07/10). La versión por grafo de la desigualdad funcional es un enunciado puntual de ese tipo.
- «Hueco exacto: en el cruce de dos copias de `G` con márgenes prescritos, controlar los rectángulos que cancelan
  grados» (Camino B, ola 2 del 13/11). Es exactamente lo que queda de esta ruta al sacarle la homogeneidad (§5).
- «`P_L` de pareja fija equivale a #82» (Factory 11/11): partir en dos y combinar con pareja fija no es más fácil.

## 1. Qué exponente daría (álgebra; PROBADO)

Sea `g(x) = log f(e^x)`.

- **Forma aditiva** `f(n) ≥ f(n^a) + f(n^b)`, `0 < a, b < 1` fijos, para todo `n ≥ n₀`. Sea `s` la raíz de
  `a^s + b^s = 1`; `s > 1` sii `a + b > 1`. Por inducción en escalas, `f(n) ≥ c₀ (log n)^s` con `c₀ > 0` que depende
  de `f` en `[n₀, n₀^{1/min(a,b)}]`. **Da `(log n)^{s}`, no `n^c`.** Es compatible con el techo `C√n`.
- **Forma producto** `f(n) ≥ f(n^a) f(n^b)^γ`: `g(x) ≥ g(ax) + γ g(bx)`. Con `s` raíz de `a^s + γ b^s = 1`, da
  `f(n) ≥ exp(c₀ (log n)^s)` si en la ventana base `f > 1`. Como `f(n) ≤ C√n`, **es necesario `a + γb ≤ 1`**
  (si no, `s > 1` y `f` supera a `n`). `n^c` sale sólo en el borde `a + γb = 1`, con `c` fijado por la ventana base,
  no por la desigualdad. Con `a + γb < 1` da `exp(log^s n)`, `s < 1`: superpolilogarítmico, debajo de toda potencia.
- Las dos formas son **estrictamente más fuertes** que lo que hay: la lectura candidata de la cabecera es
  `log n · (log₇ n)^{1/5}/(log₈ n)^{6/5}` y bajaría a iterados de orden 4; cualquiera de las dos da al menos
  `(log n)^{1+c}`. No se pueden deducir de la prueba de Howe.

## 2. El primer lema, enunciado preciso

**Lema T(a,b) (traza).** Para todo `n ≥ n₀` y todo grafo `G` de `n` vértices existen `R₁ ⊆ V(G)` con `G[R₁]` regular,
`|R₁| ≥ f(⌈n^a⌉)`, y una clase de traza `C ⊆ V∖R₁` (todos los vértices de `C` con la misma vecindad en `R₁`) con
`|C| ≥ n^b`, tales que para algún `R₂ ⊆ C` con `G[R₂]` regular y `|R₂| ≥ f(|C|)`, `G[R₁ ∪ R₂]` es regular.

Daría `f(n) ≥ f(n^a) + f(n^b)` y, con `a + b > 1`, `f(n) ≥ c₀(log n)^s`, `s > 1`.

**Lema trivial de empalme (PROBADO, tres líneas).** Sea `R₂` con traza común `T ⊆ R₁`, `G[R₁]` `d₁`-regular,
`G[R₂]` `d₂`-regular, ambos no vacíos. En `G[R₁∪R₂]` los grados son: `d₂ + |T|` en `R₂`, `d₁ + |R₂|` en `T`, `d₁` en
`R₁∖T`. Es regular sii (`T = ∅` y `d₁ = d₂`) o (`T = R₁` y `d₁ + |R₂| = d₂ + |R₁|`). No hay otro caso: si
`∅ ≠ T ≠ R₁`, hay grados `d₁` y `d₁ + |R₂|` distintos. ∎

O sea, **T(a,b) pide un par homogéneo `(R₁, R₂)` con grado o cogrado igual.**

## 3. Refutación de T(a,b) en `G(n,½)` (REFUTADO, módulo la prueba formal de la cabecera)

**Hecho 1 (primer momento; PROBADO acá).** Sea `0 < b < 1` fijo. Con probabilidad `→ 1`, `G(n,½)` no tiene un
conjunto `S` de `s` vértices y un conjunto `C` disjunto de `m = ⌈n^b⌉` vértices con la misma traza en `S`, para
ningún `s ≥ 1,01·log₂ n`.

*Prueba.* El número esperado de tales `(S, C, traza)` es `≤ n^s · n^m · 2^s · 2^{−sm}`. Su `log₂` es
`≤ (s + m)log₂ n + s − sm = m log₂ n − s(m − log₂ n − 1)`. Con `s ≥ 1,01 log₂ n` y `m = n^b ≥ 202(log₂ n + 1)`
(`n` grande), `s(m − log₂ n − 1) ≥ 1,005·m log₂ n`, así que la esperanza es `≤ 2^{−0,005 m log₂ n}`. Basta con
`s = ⌈1,01 log₂ n⌉` (una traza común en `S` lo es en todo subconjunto). ∎

**Hecho 2 (leído en la cabecera de `AGENTS.md`, no verificado por mí).** `f(m)/log m → ∞`.

**Conclusión.** Fijos `a, b ∈ (0,1)`. Por el Hecho 2, `f(⌈n^a⌉) > 1,01 log₂ n` para `n ≥ n₁(a)`. Entonces todo `R₁`
admisible en T(a,b) tiene `|R₁| > 1,01 log₂ n`, y por el Hecho 1 existe (para `n` grande) un grafo donde ninguna
clase de traza de ningún tal `R₁` llega a `n^b`. **T(a,b) es falso para todo `n` grande, para todo par `a, b > 0`
fijo**, sin importar si `a + b > 1`. El umbral `n₁` depende de la tasa de Howe, que no es explícita.

Sin el Hecho 2 queda una dicotomía incondicional: para cada `n` grande, o T(a,b) falla en `n`, o
`f(n^a) ≤ 1,01 log₂ n`. La ruta sólo puede funcionar mientras `f` es logarítmica: se autodestruye.

**Lectura.** En `G(n,½)` el regular grande (orden cercano a `√n`, AKS) no se arma con pares homogéneos: sus
cruces son birregulares no triviales. El mecanismo de trazas no lo ve.

## 4. Variante truncada: da Ramsey y nada más (CORTADO)

Para sobrevivir al Hecho 1 hay que tomar `|R₁| ≤ (1 − b)log₂ n` (palomar: una clase tiene `≥ (n − r)/2^r`).
La desigualdad pasa a `f(n) ≥ min{f(n^a), (1−b)log₂ n} + f(n^b)` **si** el empalme de grados fuera gratis.
Iterada: `f(n) ≤`-ganancia total `Σ_i (1−b) b^i log₂ n = log₂ n`. El método entrega `O(log n)`: es la cota de
Ramsey, con `d = 0` o cogrado 1 como único caso en que el empalme está garantizado. Etiqueta CORTADO como ruta a
`(log n)^{1+c}`; no es un teorema de imposibilidad para otros mecanismos.

## 5. Segunda falla, independiente: el empalme de grados

Aun con clases grandes, T necesita `d₁ = d₂` (o cogrados iguales) y `f` no da control del grado.

- **`K_t ⊔ K̄_t`** (par homogéneo vacío, `F` de cada lado `= t`): un inducido regular de grado 0 toma a lo sumo un
  vértice de `K_t`; uno de grado `d ≥ 1` vive en `K_t`. `F = t + 1`, no `2t`. PROBADO a mano.
- Para arreglarlo haría falta una función con grado: `Σ(G) = {(k,d)}` y un mínimo sobre grafos de una cantidad que
  empalme. No encontré ninguna que sea superaditiva; no lo doy por imposible. ABIERTO.

**Variante mínima que esquiva §3 y §4:** reemplazar «traza común» por **cruce birregular** entre `R₁` y `R₂`
(`d₁ + deg_{R₂}(v) = d₂ + deg_{R₁}(w)` constante). Eso ya no es un entierro por primer momento, pero es el «hueco
exacto» del Camino B (cruce con márgenes prescritos), abierto, y bajo pareja fija equivale a #82 (`P_L`, 11/11).
No aporté nada ahí.

## 6. Testigos, uno por uno

| Testigo | Lema T(a,b) | Forma funcional sobre `f` |
|---|---|---|
| `G(n,½)` | **Falla** para `n` grande (§3). Truncado: sobrevive, da `log`. | No la toca: `F ≈ √n`, no es minimizante. |
| `G ⊔ Ḡ` | Par homogéneo vacío de tamaño lineal, pero `F(G⊔Ḡ) ≤ 2F(G)` y el empalme pide `d₁ = d₂` con `G[R₂]`, `R₂ ⊆ Ḡ`: los grados son complementarios, no iguales. No verificado más allá de esto. PARCIAL. | Compatible (`f(2n) ≤ 2f(n)` no contradice aditividad). |
| `Q_t[G]` | Los módulos dan clases de traza enormes (sobrevive al Hecho 1 dentro del módulo), pero el empalme entre módulos pide espectros `(t_i, e_i)` compatibles (SUST-w de la cabecera). No hice la cuenta. ABIERTO. | Sin leer el informe 07. |
| Paley, circulantes primos | No lo evalué. Como son cuasialeatorios, espero la misma falla del Hecho 1 con `1,01` reemplazado por otra constante; **no está probado**. ABIERTO. | — |
| «Código-ventana» | No lo evalué. ABIERTO. | — |

## 7. Control chico (hecho; segundos, un núcleo)

La primera versión del script no terminó (el voraz reusaba vértices y no achicaba la clase: error mío de
instrumento). La versión corregida es la de abajo. Salida:

```
K_t+coK_t t=2 F=3 (2t=4)
K_t+coK_t t=3 F=4 (2t=6)
K_t+coK_t t=4 F=5 (2t=8)
K_t+coK_t t=5 F=6 (2t=10)
K_t+coK_t t=6 F=7 (2t=12)
n=256 log2n=8 sqrt(n)=16; |clase| tras cada paso voraz: [149, 89, 57, 38, 29, 21, 16, 13] s=8
n=1024 log2n=10 sqrt(n)=32; |clase| tras cada paso voraz: [568, 325, 194, 121, 76, 51, 36, 27] s=8
```

Lectura: `F(K_t ⊔ K̄_t) = t + 1` en `t ≤ 6` (coincide con §5). En una muestra de `G(n,½)`, un `S` elegido de
forma voraz para agrandar su mayor clase de traza la baja de `√n` en 8 pasos, con `log₂ n = 8` y `10`; la razón por
paso es `≈ 0,6`, no `0,5`. Es **un** grafo por tamaño y un adversario voraz, que es cota inferior del adversario
real: **no prueba** el Hecho 1 ni lo contradice. No se midió `G ⊔ Ḡ`.

```python
import random, math
random.seed(77)
def F(adj, n):
    best = 0
    for U in range(1, 1 << n):
        k = bin(U).count("1")
        if k <= best: continue
        d = -1; ok = True; m = U
        while m:
            v = (m & -m).bit_length() - 1; m &= m - 1
            dv = bin(adj[v] & U).count("1")
            if d < 0: d = dv
            elif dv != d: ok = False; break
        if ok: best = k
    return best
for t in range(2, 7):
    n = 2 * t; adj = [0] * n
    for i in range(t):
        for j in range(t):
            if i != j: adj[i] |= 1 << j
    print("K_t+coK_t t=%d F=%d (2t=%d)" % (t, F(adj, n), 2 * t), flush=True)
for n in (256, 1024):
    adj = [0] * n
    for i in range(n):
        r = random.getrandbits(i) if i else 0
        adj[i] |= r
        for j in range(i):
            if (r >> j) & 1: adj[j] |= 1 << i
    C = (1 << n) - 1; out = []; used = 0
    thr = math.sqrt(n)
    while bin(C).count("1") >= thr:
        best = (-1, 0, -1)
        for v in range(n):
            if (used >> v) & 1: continue
            for x in (C & adj[v] & ~(1 << v) & ~used, C & ~adj[v] & ~(1 << v) & ~used):
                c = bin(x).count("1")
                if c > best[0]: best = (c, x, v)
        C = best[1]; used |= 1 << best[2]; out.append(best[0])
    print("n=%d log2n=%.0f sqrt(n)=%.0f; |clase| tras cada paso voraz:" % (n, math.log2(n), thr), out, "s=%d" % len(out), flush=True)
```

## Qué queda probado

- §1: qué da cada forma iterada, y que la forma producto exige `a + γb ≤ 1` por el techo `C√n`.
- §2: el lema de empalme (sólo `T = ∅` con `d₁ = d₂`, o `T = R₁` con cogrados iguales).
- §3, Hecho 1: en `G(n,½)`, a.a.s. ningún conjunto de `≥ 1,01 log₂ n` vértices tiene clase de traza de tamaño `n^b`.
- §5: `F(K_t ⊔ K̄_t) = t + 1`.

## Qué no

- La desigualdad funcional sobre `f`: ABIERTA, ni probada ni refutada.
- Que **ningún** mecanismo dé la desigualdad: no se afirma. Sólo cae el de trazas (homogéneo).
- Los testigos Paley, circulantes, `Q_t[G]` y código-ventana: sin evaluar.
- El control de §7 es de un grafo por tamaño: ilustra, no prueba.
- La refutación de T(a,b) depende del Hecho 2, tomado de la cabecera (prueba formal ajena, gate de un agente).

## Primer paso que falla o falta

El lema T(a,b): pide una clase de traza de tamaño `n^b` para un regular de orden `f(n^a)`, y en `G(n,½)` eso es
imposible en cuanto `f(n^a) > 1,01 log₂ n`. Antes aún de eso, el empalme pide igualdad de grados que `f` no controla.

## Siguiente paso concreto

Enunciar la versión birregular: «en todo `G` de `n` vértices hay `R₁, R₂` regulares disjuntos, `|R_i| ≥ f(n^{a_i})`,
con cruce birregular y balance de grados», y probarla o refutarla primero en `G(n,½)` por segundo momento (ahí
debería ser cierta, con holgura, porque `F ≈ √n`), y después en `G ⊔ Ḡ`. Leer antes el Camino B
(`documentos/objetivo_2026-11-13/B/INFORME.md`) y los informes 06 y 07, que este frente no llegó a leer.

ESTADO: REFUTADO — el primer lema de la ruta (clase de traza de tamaño `n^b` para un regular de orden `f(n^a)`) es falso en `G(n,½)` para `n` grande dado `f/log n → ∞`; truncado da sólo Ramsey, y la desigualdad funcional misma queda abierta.
