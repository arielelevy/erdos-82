# Encargo 70 · El techo real de la interfaz `HasSample`

24/12/2026. Frente 70 (Fable 5.2), una sesión cortada dos veces y retomada, sin subagentes. **Sin gate. Nada de
acá está compilado en Lean**: las cuentas son en papel, contra las definiciones leídas en `~/howe82` (sólo lectura).

Notación: `k = |X|`, `t = |Y|`, `s = |S|`, `b = q·m`, `L = log n`. Citas `PartNNN:línea`.

## 0. Veredicto

El exponente `4/3` **no quedó decidido**. Del lado superior no encontré ninguna restricción de la interfaz que lo
baje (revisé las que hay entre `R`, `t` y `s`; aparece una nueva, `4t ≤ s+1`, que no corta). Del lado inferior hay
un esquema que lo alcanzaría salvo un factor `(log s)^{8/3}`, con el banco `Bank.universal` del propio Lean, pero
tiene dos pasos sin verificar. Traducción a `n`: la interfaz, en la instancia del Lean, no certifica más que
`k < ((ξ/4)·log₂ n + 1)^{4/3} ≤ 0,26·L^{4/3}·(1+o(1))`.

## 1. Qué queda probado

**Leído en la fuente** (definiciones, no pruebas): `Design`, `delta`, `Rounded`, `Centered`, `Balanced`, `Correct`
(Part000:384–431); `Installed`, `Ready`, `CanCorrect`, `finish` (Part000:572–655); `Moment.cost` (Part000:1817);
`Sample`, `to_ready` (Part001:384–470); `HasSample` (Part001:1350); enunciado de `Bank.universal` (Part004:1303) y
`slotBound` (Part004:616).

**Dado por bueno, sin recompilar:** gate 17, `product_bound` (`k·t < (s+1)²`) y `radius_le` (`R² < 8(s+1)²`).

**(P1) PROBADO en papel, sin Lean: `4t ≤ s+1`.** Hipótesis: `Ready G D x y a o w d m U R` y `CanCorrect D m t`,
con `t = |Y| ≥ 1` (las da `to_ready` a partir de `Sample`). *Prueba.* `Centered z R` (Part000:418) pide `|μ| ≤ 4t` y
`Σ(z_y − μ)² ≤ (R/2)²`. El vector constante `z ≡ c` tiene varianza 0, así que es `Centered` para todo `|c| ≤ 4t`,
cualquiera sea `R`. Si `4t ≥ s+2`, uno de `c ∈ {s+1, s+2}` da `t·c` par. Las demás hipótesis de `CanCorrect`
(`equi`, `center`, `round`, `bal`, `small`, `radius`) son los campos de `Ready`. Entonces existe `f` con
`Correct D f o w z d`, y su primera cláusula (Part000:429) da `Σ_p hit = s + c` sobre `2s` sumandos binarios, o sea
`c ≤ s`: contradicción. ∎ Es la misma mecánica que `radius_le` del gate 17, con otro `z`.

**(P2) PROBADO en papel, sin Lean: `⌊R⌋ ≤ q·m`** bajo `Rounded w m R` con `t ≥ 1`. `z = (⌊R⌋, 0, …, 0)` cumple
`Σz² ≤ R²`, y `Rounded` (Part000:413) lo escribe como `Σ_j delta(w y) j · c_j` con `|delta| ≤ 1`, `|c_j| ≤ m`.

**(P3) Lista de restricciones de la interfaz entre `k, t, s, R, b`** (todo lo que encontré; constantes absolutas):

| restricción | origen |
|---|---|
| `k·(1+δ) ≤ t²`, `δ ≥ 0`, `t ≥ 2` | `rowbound`, `xclose`, `window` |
| `8·t·k < R²` | `cost < 1` (gate 17) |
| `R² < 8(s+1)²` | `CanCorrect`, `z = (r, −r, 0, …)` (gate 17) |
| `4t ≤ R²` | `radius` |
| `4t ≤ s+1` | (P1) |
| `R < q·m + 1` | (P2) |
| `#{z Centered, suma par} ≤ 108^s` | `z` determina... al revés: `f` determina `z` (gate 17, T1(ii)) |

Con `t = c₁ s^{2/3}`, `k = t²/2`, `R = 2s`: las seis primeras se cumplen para `c₁` chico, y la de conteo también,
porque `log #{z} = O(t·log s) = o(s)`. **Ninguna cota de esta lista baja el `4/3`.** Esto no es una prueba de
optimalidad: es que la lista no alcanza.

## 2. Qué no

**(A1) ABIERTO: que exista un testigo con `k ≍ s^{4/3}`.** Esquema (PARCIAL, dos huecos):

1. *Banco.* `Bank.universal` (Part004:1303) da, para `h ≥ 2`, `q·m = b = 2^h`, `t` par, `0 < t ≤ b`, un `D` con
   `CanCorrect D m t` y `s ≤ slotBound K h b t = 37b + 6K·b·(h+1)² + (log₂(6t)+1)(10t+8)` (Part004:616), `K`
   absoluta sin calcular. O sea `s = O(K·b·log² b)` cuando `t ≤ b`.
2. *Muestra degenerada.* `Ω` de un punto, `μ = ν`, `J = ∅`, `F` siempre falsa, `B` = aristas reales,
   `ε = α = β = 0`. Entonces `cost = 8(H + t·k)/R²` y hace falta un grafo donde cada `x` tenga grado exacto `d` en
   `X ∪ Y`, grados internos pares a distancia `≤ δ` de `k/2`, `k(1+δ) ≤ t²` y `8(H + tk) < R²`.
3. *Cuenta.* Con `k ≍ t²`, `R² ≍ t³`, y por (P2) `b ≳ R ≍ t^{3/2}`: `s ≍ K·t^{3/2}·log² t`, de donde
   `k ≍ t² ≍ (s/(K·log² s))^{4/3}`. **Alcanzaría el `4/3` salvo `(log s)^{8/3}`.**

Huecos: **(h1)** no leí `Moment.Comparison` (Part000, antes de 1814) ni `intErr`: no sé si con `μ = ν`, `ε = 0`
se cumple gratis ni cuánto vale `H` para un `Y` concreto (hace falta `H = O(t·k)`); **(h2)** no exhibí palabras
`w : Y → Word q` con `Rounded w m R` para `R ≍ b`, `Balanced w U` y `32(U+1) ≤ b` a la vez. `Rounded` con `R`
cercano a `b` fuerza casi todos los `delta = ±1` en una fila y es dudoso; con `R = b/C` no vi obstrucción.
El `log^{8/3}` viene del `slotBound` de este banco; si otro `Design` logra `s = O(R)` es ABIERTO.

**(A2) ABIERTO: bajar la cota.** No hay candidato. La única vía que veo es una cota inferior de `s` en función de
`R` y `t` mejor que `s ≥ R/√8 − 1`, y el conteo `108^s` no la da para `t ≤ s^{2/3}`.

## 3. Traducción a `n`

**PROBADO condicionado al gate 17 (B-inst), que no releí en Part013/014:** con `s < (ξ/4)·log₂ n` y `ξ ≤ 1`,

`b < k < ((ξ/4)·log₂ n + 1)^{4/3} ≤ (¼·log₂ n + 1)^{4/3} = (0,2567 + o(1))·L^{4/3}`,

(`4^{−4/3}/(ln 2)^{4/3} = 0,1575/0,6134`). El regular que entrega `finish` tiene `k + t + 2s` vértices
(Part000:649), y `t + 2s ≤ (9/4)(s+1)` por (P1), así que el total también es `O(L^{4/3})`. `HasSample.extract`
sólo declara `b < |T|` con `b < k`.

Es un techo de lo que la interfaz **podría** certificar, no una tasa certificada: la instancia del Lean da
`b = (A/2)·L` y `k < L·(log L)^8/(5·10⁷)` (gate 17, §3). Si el banco es el de `universal`, (A1) sugiere que el
techo efectivo es `(L/log² L)^{4/3}`; eso es PARCIAL, depende de los mismos huecos y de `K`.

## 4. Formato pedido

**Qué queda probado.** (P1) `4t ≤ s+1` y (P2) `⌊R⌋ ≤ qm`, en papel; la tabla (P3) y que ninguna de sus cotas baja
el `4/3`; la traducción `k < (0,2567+o(1))·L^{4/3}`, condicionada a (B-inst) del gate 17.

**Qué no.** La optimalidad del `4/3`: ni testigo ni cota mejor. Nada está en Lean. No busqué más restricciones
dentro de `Comparison`, `Balanced` ni `Rounded` que liguen `t` con `b` (por ejemplo, `Rounded` con `R ≥ 1` obliga
a filas `delta(w y)` independientes, `t ≤ q`; no lo usé).

**Primer paso que falla o falta.** (h1): leer `Moment.Comparison` e `intErr` y ver si la muestra degenerada de un
punto es un `Sample`. Si `Comparison` exige algo que un `ν` puntual no cumple, el esquema (A1) cae y hay que usar
un `ν` aleatorio de verdad.

**Siguiente paso concreto.** Escribir en Lean, contra los `.olean`, (P1) (son ~25 líneas calcadas de
`radius_le`) y después intentar el testigo de (A1) en el grafo más simple: `X ∪ Y` bipartito completo balanceado
menos un emparejamiento, como en `no_bound` del gate 17, con `t ≍ √k` en vez de `t = 2`.

**Antecedentes en el repo.** Sólo el gate 17 y el informe 05; no busqué en `MAPA.md` ni en `documentos/` por
falta de tiempo.

ESTADO: PARCIAL — ninguna restricción leída de `HasSample` baja el `4/3` (se agrega `4t ≤ s+1`, en papel), y el testigo con `k ≍ (s/log² s)^{4/3}` queda en esquema con dos huecos; en `n`, el techo es `k < (0,26+o(1))·L^{4/3}`.
