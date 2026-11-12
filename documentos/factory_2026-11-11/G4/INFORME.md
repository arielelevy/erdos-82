# Frente G4 — Gate del Lema G1-B y de la prueba reparada de T3 / COR

**Frente G4 · claude (claude-fable-5-2) · 2026-11-11 · gate de UN agente, independiente del autor (G1).**
Objeto gateado: `../G1/INFORME.md` §3.3 (Lema G1-B, rama (ii) reparada de T3) y §4 (COR), con
`../C2/INFORME.md` §4 y `documentos/equipo_2026-10-07/C3_superlog_reduccion.md` §3 (definición de `P_L`).
Método: la prueba se reescribió antes de compararla; instrumento propio en
`codigo/factory_2026-11-11/G4/` (Julia sin paquetes; no importa ni ejecuta nada de `G1/`, `C2/`, `A/`).
Todo el cómputo corrió en la VM `erdos3`, ≤ 4 hilos en total, desacoplado y con salida incremental; nada
en la PC local; ningún proceso quedó vivo.
**No es gate multiagente. Nada de esto sube etiqueta en `MAPA.md`. #82 sigue abierto.**

## 0. Veredicto

| Objeto | Veredicto |
|---|---|
| Lema G1-B (enunciado y prueba de G1) | **Se sostiene.** 0 bloqueantes, 0 graves, 3 menores |
| Rama (ii) reparada de T3 | **Se sostiene.** 0 bloqueantes, 0 graves, 2 menores |
| T3: `P_L(ρ,θ)` literal, `θ < ½`, `λ* < ∞` ⟹ `L·a ≤ λ*` | **Se sostiene**, misma constante |
| COR | **Se sostiene** (colgado de T2, que no es objeto de este gate) |
| «T3 vale restringido a clases hereditarias» | **Se sostiene**, con una precisión de enunciado (m5) |

**Bloqueantes: 0. Graves: 0. Menores: 5.** No hay contraejemplo.

Resultado adicional del gate (nuevo, de una sesión, **sin gate propio**; verificado exhaustivo hasta
`M = 10` y a `M = 11` sólo para grado mínimo `≤ 3`, ver §4): las dos constantes de G1-B **no son ajustadas**, y la forma ajustada es
mucho más simple.

> **Lema G4-S (forma ajustada; Probado en §2, sin gate).** Sea `T` de orden `M` con `spr(T) ≤ 1`.
> Entonces vale exactamente una de:
> (a) `T` es regular;
> (b) `Δ(T) ≤ 1` o `Δ(T̄) ≤ 1` (matching más aislados, o su complemento), y `F(T) ≥ ⌈2M/3⌉`;
> (c) `T = P_4` (`F = 2`, y ningún inducido tiene spread 2);
> (d) hay un vértice `v` con `spr(T − v) = 2` **exactamente**: un inducido de spread 2 de orden `M − 1`.
>
> En particular: `F(T) ≥ M/2`, o `T` tiene un inducido de spread exactamente 2 de orden `M − 1`.

Las dos cotas son óptimas: `M − 1` es el máximo posible (`T` mismo tiene spread ≤ 1) y `2M/3` se alcanza
(`b K_2 ⊔ b K_1`). Para T3 no cambia nada (cualquier constante sirve), pero la rama (ii) se puede escribir
en dos líneas con (d) en vez del borrado de `N(u)`, y el hecho de §5.3 de C2 mejora de «la mitad del
orden» a «todo el orden menos un vértice».

## 1. Lema G1-B: la prueba, paso por paso

Enunciado de G1: `spr(T) ≤ 1`, `|T| = M` ⟹ inducido regular de orden `≥ M/4`, o inducido de spread
exactamente 2 de orden `≥ M/2 + 1`.

Reescritura completa (la mía; coincide con la de G1 salvo las constantes del final).

1. Si `T` es regular, el inducido regular es `T`. Si no, los grados son `d` y `d+1`, los dos presentes.
2. *Paso al complemento.* `T̄` tiene grados `M−1−d` y `M−2−d`; su mínimo es `M−2−d`.
   `min(d, M−2−d) ≤ (M−2)/2`. Para todo `S ⊆ V`, `deg_{T̄[S]}(v) = |S| − 1 − deg_{T[S]}(v)`, luego
   `spr(T̄[S]) = spr(T[S])`: los testigos (regular; spread exactamente 2) se devuelven al grafo original
   **con el mismo conjunto de vértices**. Sea `B ∈ {T, T̄}` con grado mínimo `δ ≤ (M−2)/2`.
3. `u` de grado `δ` en `B`, `N_B(u) = {w_1..w_δ}`, `B_k = B − {w_1..w_k}`. Al borrar un vértice cada grado
   restante baja 0 o 1: el máximo nuevo es `≤` el viejo y el mínimo nuevo es `≥` el viejo menos 1, así que
   `spr(B_k) ≤ spr(B_{k−1}) + 1`. (También puede **bajar**, a lo sumo en 1; no importa: sólo se usa que el
   spread es entero, arranca en `≤ 1` y sube de a 1, de modo que el **primer** `k` con `spr(B_k) ≥ 2`
   tiene `spr(B_k) = 2` exactamente. Si baja y nunca vuelve a subir se cae en el caso 5.)
4. Si existe ese `k`: `|B_k| = M − k ≥ M − δ ≥ M/2 + 1` (y `≥ (M+3)/2` si `M` es impar). `u` nunca se
   borra, así que `B_k` no es vacío.
5. Si no existe: `spr(B_δ) ≤ 1` y `u ∈ B_δ` tiene grado 0, luego `Δ(B_δ) ≤ 1`: `a` aislados y `b`
   aristas, `a + 2b = M − δ`. Regulares inducidos de `B_δ`: el independiente (aislados más un extremo por
   arista), de orden `a + b`, y el matching inducido, de orden `2b`. `max(a+b, 2b) ≥ ⅔(a+2b)`, así que hay
   un regular de orden `≥ ⅔(M − δ) ≥ (M+2)/3`. (G1 usa sólo `a + b ≥ (M−δ)/2 ≥ (M+2)/4`; alcanza.)
   En el original es un independiente o una clique (si `B = T̄`), o un matching inducido o su complemento. ∎

Casos de borde revisados: `M = 1, 2` (todo regular); `δ = 0` (no se borra nada, `T` o `T̄` ya tiene
`Δ ≤ 1`, caso 5); `δ = (M−2)/2` exacto (sirven `T` y `T̄`; el instrumento corre los dos); `M` impar;
`T` regular. Ninguno rompe nada.

**Menores.**
- **m1.** La constante `¼` es floja en la propia prueba: sale `(M+2)/3` sin trabajo adicional (paso 5).
- **m2.** La prueba dice «pasando al complemento si hace falta»; conviene escribir la identidad
  `spr(T̄[S]) = spr(T[S])` del paso 2, que es lo que hace que el host de spread 2 sea un inducido **de `T`**
  (y por eso de `G`). Sin esa línea el lector puede creer que el host vive en `T̄`, que no es inducido de `G`.
- **m3.** Las dos constantes no son ajustadas y el lema tiene una forma exacta más simple (G4-S, §2). El
  procedimiento de borrar `N(u)` es innecesario: salvo las clases (b), (c), **un solo borrado** alcanza.

## 2. Prueba del Lema G4-S

`T` no regular, `spr(T) = 1`; `A` = vértices de grado `d`, `B` = vértices de grado `d+1`, los dos no vacíos.

*Criterio de un borrado.* `T − v` tiene grados en `{d−1, d, d+1}`. Tiene spread 2 sii queda un vértice de
grado `d+1` (un `w ∈ B∖{v}` no adyacente a `v`) **y** uno de grado `d−1` (un `w ∈ A` adyacente a `v`).
Luego (d) falla para `v` sii `v ∈ P := {v : N(v) ∩ A = ∅}` o `v ∈ Q := {v : B∖{v} ⊆ N(v)}`.

*Si `d = 0`:* `Δ(T) ≤ 1`, caso (b), y `F ≥ max(a+b, 2b) ≥ ⌈2M/3⌉`. *Si `d = M − 2`:* `Δ(T̄) ≤ 1`, igual.
(En (b) ningún inducido tiene spread 2: con `Δ ≤ 1` el spread de todo inducido es `≤ 1`, y el spread es
invariante por complemento.)

*Sea `1 ≤ d ≤ M − 3` y supongamos `P ∪ Q = V`.*
(i) Algún `a ∈ A` está en `P`. Si no, todo `a ∈ A` está en `Q∖P`: es adyacente a todo `B`. Entonces todo
`b ∈ B` tiene vecinos en `A`, no está en `P`, está en `Q`: es adyacente a `B∖{b}` y a todo `A`, grado
`M − 1 = d + 1`, contra `d ≤ M − 3`.
(ii) Sea `a ∈ A ∩ P`. Como `d ≥ 1`, `a` tiene un vecino, que está en `B`: sea `b`. `b` tiene un vecino en
`A`, luego `b ∉ P`, `b ∈ Q`: `d + 1 = deg(b) ≥ (|B| − 1) + 1`, o sea `|B| ≤ d + 1`.
(iii) Ningún `b' ∈ B` está en `P` (daría `d + 1 ≤ |B| − 1`). Luego `B ⊆ Q`: `B` es clique y cada `b` tiene
exactamente `d + 2 − |B| ≥ 1` vecinos en `A`.
(iv) Todo `a' ∈ A` está en `P` (`N(a') ⊆ B`, `d ≤ |B|`) o en `Q` (`N(a') ⊇ B`, `d ≥ |B|`). Con (ii),
`d ∈ {|B| − 1, |B|}`.
- `d = |B| − 1`: nadie de `A` está en `Q`; `A` es independiente, cada `a'` tiene `|B| − 1` vecinos en `B`
  y cada `b` uno en `A`. Contando aristas `A`–`B`: `|A|(|B| − 1) = |B|`, luego `|B| = 2 = |A|`, `d = 1`:
  `T = P_4`. Caso (c).
- `d = |B|`: todo `a' ∈ A` tiene `N(a') = B`; cada `b` tiene `2` vecinos en `A` y son todos: `|A| = 2`,
  `M = d + 2`, contra `d ≤ M − 3`.

Luego, fuera de (a), (b), (c), algún `v` cumple (d). `P_4`: sus inducidos de 3 vértices son `P_3` y
`K_2 ⊔ K_1`, spread 1; no tiene inducido de spread 2. Los cuatro casos son excluyentes. ∎

Lo que el cómputo dice de G4-S (§4): en **todos** los grafos enumerados con `5 ≤ M ≤ 10`, no regulares,
de spread 1, con `Δ ≥ 2` y `Δ(T̄) ≥ 2`, el `h_2` exacto (por todos los subconjuntos) es `M − 1`; en las
clases (b) es 0; en `M = 4` la única excepción son las 12 copias etiquetadas de `P_4`.

## 3. Uso en T3 y COR

### 3.1 Reescritura de T3 (con cuantificadores)

Hipótesis: `λ* = liminf f(n)/ln n < ∞`; `L > 0`, `ρ, θ ∈ (0,1)` con `θ < ρ` (o sea `a > 0`), `θ < ½`,
y `m₀` tales que todo `H` con `|H| ≥ m₀`, `F(H) ≤ L ln|H|`, `spr(H) > 1` tiene `H'` inducido con
`|H'| ≥ ρ|H|`, `spr(H') ≤ θ·spr(H)` (C3 §3, literal). Tesis: `L·a ≤ λ*`.

Supongamos `L·a > λ*`; fijar `K` con `λ* < K < L·a`. Hay infinitos `n` y `G` de orden `n` con
`F(G) ≤ K ln n`. Cadena `H_0 = G`, `H_{i+1} = (H_i)'` mientras `spr(H_i) > 1`.
- *Longitud y tamaño.* `spr(H_i) ≤ θ^i n`; si `spr(H_i) > 1` entonces `i < ln n/ln(1/θ)`. Todo host
  alcanzado (incluido el siguiente a uno de spread `> 1`) tiene índice `< ln n/ln(1/θ) + 1` y orden
  `> ρ·ρ^{ln n/ln(1/θ)} n = ρ n^a`.
- *Clase.* Todo host es inducido de `G`: `F(H_i) ≤ K ln n`, y `L ln|H_i| ≥ L a ln n + L ln ρ > K ln n`
  para `n ≥ n₁(K, L, ρ, θ)`. La constante `K` **no** se hereda (`F(H_i) ≤ K ln n`, no `K ln|H_i|`): se
  paga con el margen `K < La`. Y `|H_i| ≥ ρ n^a ≥ m₀` para `n` grande. Los umbrales dependen sólo de
  `(K, L, ρ, θ, m₀)`, fijados antes de `n → ∞`.
- *Terminal.* La cadena para en `T*` con `spr(T*) ≤ 1`, `M = |T*| > ρ n^a` (si `spr(G) ≤ 1`, `T* = G`).
- *Cierre.* Por G1-B (o G4-S): `T*` tiene un regular de orden `≥ M/4 > ρ n^a/4 > K ln n ≥ F(G)` para `n`
  grande: contradicción. O tiene un inducido `H₂`, `spr(H₂) = 2`, `|H₂| ≥ M/2 + 1`. `H₂` es inducido de
  `G`: `F(H₂) ≤ K ln n < L a ln n + L ln(ρ/2) ≤ L ln|H₂|` para `n` grande; `|H₂| ≥ m₀`; `spr(H₂) = 2 > 1`.
  `P_L` da `H' ⊆ H₂` con `|H'| ≥ ρ|H₂| > 0` y `spr(H') ≤ 2θ < 1`: entero no negativo, luego 0. `H'` es
  un inducido regular de `G` de orden `≥ ρ(ρ n^a/2 + 1) > K ln n ≥ F(G)`. Contradicción. ∎

Observaciones sobre el encargo:
- **El caso (i) de C2 sobra.** Si la cadena pasa por un host con `1 < spr < 1/θ`, el siguiente es regular
  y es el terminal; el cierre anterior lo cubre (rama «regular»). No hace falta separarlo.
- **Constante final.** Sale `L·a ≤ λ*` exactamente: lo único que se usa de `K` es `λ* < K < La`, y los
  factores `¼`, `½`, `ρ²` se absorben en el `ln`. No depende de las constantes de G1-B: con G4-S queda
  `|H₂| = M − 1` y el mismo resultado.
- **No se usa Q, ni `H_r`, ni complementos de hosts** (el paso al complemento de G1-B es interno a la
  prueba del lema; el host `H₂` es `T*[S]`).
- La forma literal con `θ < ½` es una hipótesis muy fuerte por definición (pide un regular de fracción
  `ρ` en todo host grande F-chico con `1 < spr < 1/θ`); T3 dice que bajo ¬#82 esos hosts existen. G1 m4
  ya lo dice; lo repito porque es todo el contenido.

**Menores.**
- **m4.** En G1 §3.3 falta decir que el orden `≥ M/4` del regular es `> K ln n` «para `n` grande» y que
  `|H₂| ≥ m₀`; están implícitos (los dice para `H₂`), no cambia nada.
- **m5.** *Clases hereditarias.* La afirmación es correcta en esta forma: sea `𝓗` hereditaria (cerrada por
  inducidos) e infinita, `f_𝓗(n) = min{F(G) : G ∈ 𝓗, |G| = n}`, `λ*_𝓗 = liminf f_𝓗(n)/ln n`, y `P_L^𝓗`
  el enunciado literal cuantificado sólo sobre `H ∈ 𝓗`. Entonces `λ*_𝓗 < ∞`, `θ < ½` ⟹ `L·a ≤ λ*_𝓗`.
  La prueba es la de arriba palabra por palabra: testigos en `𝓗`, y todos los hosts (`H_i`, `T*`, `H₂`)
  son inducidos de `G`. **No** hace falta que `𝓗` sea cerrada por complemento (m2). Dos precisiones:
  (1) `λ*_𝓗 ≥ λ*`, así que la tesis es más débil que la de T3, con hipótesis más débil: ninguna implica
  la otra. (2) «Inducidos de cocientes primos» a secas **no es una restricción**: todo grafo es inducido
  de un grafo primo, así que esa clase es la de todos los grafos. La lectura con contenido es
  `𝓗 = ` clausura hereditaria de una familia concreta `𝒬` de cocientes primos F-chicos (los de PRIMO-RED);
  ahí el resultado es: `P_L` literal con `θ < ½` y `L·a > λ*_𝓗` no puede valer ni siquiera sobre los
  inducidos de `𝒬`. Para COR restringido haría falta además T2 restringido, que no se tiene (`H_r` sale
  de la clase), como G1 declara.

### 3.2 COR

(b)⟹(a) con `λ* < ∞`: `L ≤ 4λ*` da `L a_L < L ≤ 4λ*` (porque `a < 1`); `L > 4λ*`, `θ_L ≥ ½` da
`< 1,94 λ*` (T2, **no gateado acá**); `θ_L < ½` da `≤ λ*` (T3). `sup ≤ 4λ* < ∞`. Correcto.
(a)⟹(b) por vacuidad, con `m₀` dependiente de `L` (G1 m6). Sin objeciones.

## 4. Cómputo (instrumento propio, VM `erdos3`)

Carpeta: `codigo/factory_2026-11-11/G4/` (`g4_common.jl`, `g4_exh.jl`, `g4_rand.jl`, `run.sh`; logs en
`resultados/`). `run.sh` lanzó `lab 7`, `can 7..10` (2 hilos), `fam` y `sa` (1 hilo cada uno); `M = 4..6`
se corrieron antes en la prueba de humo; `can 11` se lanzó aparte (2 hilos), se abortó, y se relanzó como
`can 11 3` (4 hilos, 246 s) después de agregar el tercer argumento `dtope` a `g4_exh.jl`. Tiempos
registrados en los logs: `can 10` 71 s, `can 11 3` 246 s; `fam` y `sa` no registran tiempo (decenas de
minutos y pocos minutos). Al cerrar: 0 procesos de G4 vivos en la VM (verificado con `pgrep`). Predicados escritos desde el enunciado: `F` y `h_2` (mayor inducido de spread
**exactamente** 2) por fuerza bruta sobre todos los subconjuntos; el procedimiento de la prueba; y la
validación de cada testigo **en el grafo original** (no en el complemento).

### 4.1 Exhaustivo

- `lab`: todos los grafos **etiquetados** de orden `M ≤ 7`.
- `can`: un representante por (secuencia de grados ordenada `(d+1)^j d^{M−j}`, forma canónica de `N(v_1)`),
  que cubre toda clase de isomorfismo (con repeticiones: **no** son conteos de clases). `M ≤ 9`: todo `d`;
  `M ≥ 10`: sólo `d ≤ (M−2)/2` (el resto es su complemento, y el instrumento corre también el complemento
  cuando su grado mínimo es `≤ (M−2)/2`).
- Validación cruzada `lab` contra `can` en `M = 4..7`: los conjuntos de claves `(d, F, h_2, clase)`
  coinciden. Conteo etiquetado de spread ≤ 1: `32, 264, 3.382, 83.658` a `M = 4..7` (el último coincide con
  el de G1, obtenido con otro programa).

Para cada grafo no regular: enunciado universal (`4F ≥ M` o `2h_2 ≥ M + 2`, con `F`, `h_2` exactos), y la
prueba corrida con **todo** `u` de grado mínimo y **todos** los órdenes de `N(u)` (hasta `5!`), sobre `T`
y/o `T̄` según el grado mínimo.

| `M` | modo | grafos | universal | corridas de la prueba | salto `> 1` | primer `≥2` no exacto | host `< M/2+1` | testigo malo en `T` | rama regular: corridas / fallas |
|---|---|---|---|---|---|---|---|---|---|
| 4 | lab | 24 | 0 fallas | 72 | 0 | 0 | 0 | 0 | 72 / 0 |
| 5 | lab | 250 | 0 | 610 | 0 | 0 | 0 | 0 | 210 / 0 |
| 6 | lab | 3.210 | 0 | 23.760 | 0 | 0 | 0 | 0 | 1.020 / 0 |
| 7 | lab | 82.726 | 0 | 487.998 | 0 | 0 | 0 | 0 | 2.310 / 0 |
| 8 | can | 9.189 | 0 | 229.210 | 0 | 0 | 0 | 0 | 148 / 0 |
| 9 | can | 283.144 | 0 | 6.263.158 | 0 | 0 | 0 | 0 | 538 / 0 |
| 10 | can | 9.510.443 | 0 | 1.615.884.508 | 0 | 0 | 0 | 0 | 266 / 0 |
| 11 | can, **sólo `d ≤ 3`** | 113.478.985 | 0 | 2.792.906.927 | 0 | 0 | 0 | 0 | 391 / 0 |

`M = 11` está **incompleto**: falta `d = 4` (y por complemento `d = 5`), que es el grueso de los grafos;
la corrida completa se abortó por costo (estimado: horas con 4 hilos) y su log parcial quedó en
`can11_abortado_d4.log`. En `d ≤ 3` a `M = 11`: `h_2 = 10 = M − 1` en todo grafo con `d ≥ 1`, `h_2 = 0` en
`d = 0` con `F ≥ 8 = ⌈2M/3⌉`; `(⅔, 1, −1)`: 0 violaciones; controles `(¾, ½, 1)`: 18, `(1, ½, 1)`: 125.

«Rama regular: fallas» agrupa: estado final incorrecto (`u` no aislado, `Δ > 1`), independiente `< M/4`,
y `max(a+b, 2b) < (M+2)/3` (la constante mejorada de m1). Todo 0.

⚠ Alcance: a estos órdenes la tesis «regular `≥ M/4`» es trivial (`F ≥ 3` siempre). Lo que el exhaustivo
controla es (1) el mecanismo de la prueba, con todos los `u` y órdenes; (2) el **valor exacto** de `h_2`,
que es lo que sostiene G4-S.

**Estructura de `h_2` (exacto).** Histograma `(d, F, h_2, clase)` completo en los logs (líneas `H`).
En `5 ≤ M ≤ 10`: clase «`Δ ≤ 1` o `Δ(T̄) ≤ 1`» ⟹ `h_2 = 0`, `F ≥ ⌈2M/3⌉` (mínimo alcanzado: `F = 6` a
`M = 9`, `F = 7` a `M = 10`); todo el resto ⟹ `h_2 = M − 1`, sin excepción. `M = 4`: 12 grafos (`P_4`)
con `F = 2`, `h_2 = 0` fuera de la clase.

**¿Son ajustadas `¼` y `½`? No.** Grafos que violan «`F ≥ αM` o `h_2 ≥ βM + c`»:

| `(α, β, c)` | `M=4` | `5` | `6` | `7` | `8` | `9` | `10` |
|---|---|---|---|---|---|---|---|
| `(¼, ½, 1)` — G1-B | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `(½, 1, −1)` — G4-S | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `(⅔, 1, −1)` — G4-S sin `P_4` | **12** | 0 | 0 | 0 | 0 | 0 | 0 |
| `(¾, ½, 1)` — control negativo | **12** | 0 | **90** | **210** | 0 | **18** | **3** |
| `(1, ½, 1)` — control negativo | **24** | **50** | **120** | **462** | **24** | **144** | **20** |

(`M ≤ 7`: conteos etiquetados; `M ≥ 8`: representantes.) Los violadores de los controles son exactamente
la clase (b) (`h_2 = 0`) y `P_4`: subir la constante regular por encima de `⅔` falla en matching más
aislados cuando `⌈2M/3⌉ < 3M/4` (a `M = 5, 8` el mínimo de `F` en la clase es `4`, `6`, que ya es `≥ 3M/4`:
ahí el control `¾` no tiene poder y se declara), y `(⅔, 1, −1)` falla exactamente en `P_4`.
⚠ La constante `½` del lado spread 2 no se puede poner a prueba por separado a estos órdenes subiendo
sólo `β`: `F ≥ M/4` vale siempre para `M ≤ 10` y la rama regular absorbe todo. Lo que la controla es el
valor exacto de `h_2` del histograma (0 o `M − 1`, nada intermedio).

**Controles negativos del mecanismo** (deben fallar y fallan):
- *sin pasar al complemento* (correr el procedimiento sobre `T` con `d > (M−2)/2`): la cota de orden o la
  del independiente falla en 9.660 / 157.577 corridas (`M = 7`, lab), 264 / 12.204 (`M = 8`),
  5.840 / 685.380 (`M = 9`). A `M ≤ 6` no falla (0 de 2.610 a `M = 6`): el control no tiene poder ahí.
- *`u` de grado máximo en vez de mínimo*: falla en 34.580 / 157.577 (`M = 7`), 1.609 / 27.600 (`M = 8`),
  4.166 / 668.105 (`M = 9`); a `M = 10` 0 / 53.005.674 (con `M` par y `d ≤ 4` el grado máximo es
  `≤ 5`, y la falla exige llegar a spread 2 justo en el borrado `d+1 = M/2`: no ocurrió; el control no
  tiene poder en ese rango).
- Host más chico que entrega el procedimiento (sobre todos los `u` y órdenes): `M − 2` en `M = 6..11`
  (`M − 1` a `M = 5`). La cota `M/2 + 1` del **procedimiento** sólo se alcanza a `M = 6`.

### 4.2 Muestreo, `M = 12..40` (`g4_rand.jl fam`, semilla 20261111)

Nueve familias, hasta 300 grafos de spread exactamente 1 por (familia, `M`): casi-regulares aleatorios
(Havel–Hakimi + `20·M·(d+1)` 2-switches; `d` uniforme en `0..M−2`), casi-regulares de grado bajo,
bipartitos casi-regulares, uniones disjuntas de dos casi-regulares del mismo `d`, sus joins (complemento
de la unión), `d`-regular ⊔ `(d+1)`-regular, uniones de `K_a`, `K_{a+1}` y sus complementos
multipartitos, circulante menos un vértice, grados `{1, 2}`.
**77.830 grafos, 7.288.118 corridas** del procedimiento (hasta 8 vértices `u`, 14 órdenes por `u`).
El lema se verifica **por testigo** (el procedimiento entrega el inducido; se comprueba en `T`):

| familia | grafos | fallas | corridas rama spread 2 | corridas rama regular | grafos sólo rama regular |
|---|---|---|---|---|---|
| casireg | 8.700 | 0 | 743.890 | 77.364 | 851 |
| casireg_bajo | 8.700 | 0 | 828.604 | 1.862 | 0 |
| bip | 8.230 | 0 | 674.114 | 157.052 | 1.794 |
| union | 8.700 | 0 | 691.236 | 173.376 | 1.800 |
| join | 8.700 | 0 | 682.234 | 180.348 | 1.854 |
| union_reg | 8.700 | 0 | 734.454 | 136.794 | 1.464 |
| cliques | 8.700 | 0 | 635.810 | 241.206 | 2.553 |
| circ_menos1 | 8.700 | 0 | 691.376 | 1.190 | 85 |
| caminos | 8.700 | 0 | 832.664 | 5.544 | 0 |

Salto máximo de spread por borrado: 1 en las 261 celdas. Host más chico entregado por el procedimiento:
`M − 1` o `M − 2` en todas las celdas (contra el umbral `M/2 + 1`).
Cota inferior de `h_2` por borrado de ≤ 3 vértices: **67.429 grafos con `h_2 = M − 1`** y 10.401 sin
testigo; esos 10.401 son exactamente los «sólo rama regular» (suma de la última columna), o sea la clase
(b) de G4-S. Ningún grafo con defecto 2 o 3. Consistente con G4-S en todo el rango; ⚠ no es evidencia
independiente a `M > 11` del valor exacto de `F` (no se calcula ahí).

### 4.3 Adversario con `F` y `h_2` exactos, `M = 12, 14, 16` (`g4_rand.jl sa`, semilla 82)

Recocido por 2-switches (grados fijos), todos los `d ≤ (M−2)/2`, seis valores de `j` por `d`, 4.000 pasos
(`M = 12, 14`) o 1.500 (`M = 16`) por arranque; dos objetivos (minimizar `h_2` y luego `F`; minimizar `F`
y luego `h_2`). Resultado: **`h_2 = M − 1` en todo `d ≥ 1`, sin bajar nunca**; `h_2 = 0` sólo en `d = 0`.
Mínimo de `F` encontrado: `6/12`, `6/14`, `7/16`; en `d = 0`: `9/12`, `10/14`, `12/16` (el óptimo
`⌈2M/3⌉` sería 8, 10, 11: el recocido no lo alcanza a `M = 12, 16`).
⚠ Control de poder: el buscador **no** alcanza el mínimo conocido de `F` en `d = 0` en dos de tres
tamaños, así que sus mínimos de `F` son cotas superiores flojas del mínimo real, no valores. Para `h_2`
el espacio es degenerado (constante `M − 1` por G4-S), de modo que «no bajó» es lo esperado y no mide
poder. No se usa como evidencia de nada más que de ausencia de contraejemplo barato.

## 5. Lo que NO pude verificar

- T3 y COR son argumentos asintóticos bajo ¬#82: no hay objeto finito que los ponga a prueba. Lo
  verificado es el lema finito del que cuelgan y la lectura de cuantificadores (§3.1).
- T2 y REG no son objeto de este gate; COR depende de T2.
- G4-S es de una sesión y sin gate. Su respaldo: prueba de §2 más `h_2` exacto en todos los grafos
  enumerados de `M ≤ 10` (y `M = 11` en el alcance de §4.1). A `M ≥ 12` sólo hay cotas inferiores de `h_2`
  por testigo (que es lo que el lema afirma) y `F` exacto sólo en los 42 mínimos del recocido.
- La enumeración `can` no deduplica por isomorfismo: los conteos de la tabla son de representantes, no
  de clases. La cobertura de toda clase descansa en el argumento de la forma canónica (ordenar por grado
  y reetiquetar `N(v_1)`), cruzado contra el etiquetado completo sólo hasta `M = 7`.
- No busqué G1-B / G4-S en la literatura. `grep` en `documentos/`: el objeto «inducido de spread
  exactamente 2 de un terminal» sólo aparece en `C2/` y `G1/`.
- No decidí si la construcción original `T* + x` de C2 se salva eligiendo `X` (fuera del encargo; con
  G4-S es innecesaria).

## 6. Enunciados como quedan

- **Lema G1-B — Probado (G1), gate de un agente (G4): sin objeciones.** Constantes no ajustadas.
- **Lema G4-S — Probado (G4, una sesión), sin gate.** Verificado exacto `M ≤ 10`.
- **T3 — Probado; prueba: cadena de C2 + G1-B (o G4-S).** Gate de un agente sobre la rama reparada: sin
  objeciones. Sigue sin gate multiagente.
- **COR — sin cambios**, depende de T2 (gateado por G1, no por G4) y T3.
- **Versión hereditaria de T3 — Probado en la forma de m5**; la frase «sobre inducidos de cocientes
  primos» necesita fijar la familia de primos.
- Para C2 §5.3: bajo ¬#82 ∧ ¬Q en clase, todo terminal F-chico grande `T*` tiene un vértice `v` con
  `spr(T* − v) = 2`; el host `T* − v` es F-chico (constante pagada con `ln(M−1)` contra `ln M`).
  Sólo afirmo su existencia; no medí ni probé nada sobre su halving.
