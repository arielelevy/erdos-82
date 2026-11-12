# Frente G1 — Gate adversarial de REG, T2, T3 y COR de C2

**Frente G1 · claude (claude-fable-5-2) · 2026-11-11 · gate de UN agente, independiente del autor.**
Objeto gateado: `../C2/INFORME.md` (REG, T2, T3, COR; y T1 como insumo de T2).
Método: cada prueba reescrita antes de compararla con la de C2; cuentas verificadas con instrumento
propio (`codigo/factory_2026-11-11/G1/`, Julia sin paquetes + Python puro), sin importar ni ejecutar
código de `C2/` ni de `A/`. Todo el cómputo corrió en la VM `erdos3` (≤ 4 hilos, nohup, salida
incremental); nada en la PC local; ningún proceso quedó vivo.
**No es gate multiagente. Nada de esto sube etiqueta en `MAPA.md`. #82 sigue abierto.**

## 0. Veredicto

| Enunciado | Veredicto | Nota |
|---|---|---|
| T1 (curva de `H_r(G)`, cota (1) y exacta (2)) | **Se sostiene** | prueba rehecha; 8.944 pares `(G,D)` literales y 910 `(n,r,D)` por perfiles, 0 violaciones |
| REG (regularización) | **Se sostiene.** 0 bloqueantes, 0 graves, 2 menores | la iteración queda en clase por tamaño, no por herencia de la constante |
| T2 (barrera en todo `[½,1)`) | **Se sostiene.** 0 bloqueantes, 0 graves, 1 menor | cuantificadores correctos; constantes verificadas |
| T3 (literal, `θ < ½`: `L·a ≤ λ*`) | **El ENUNCIADO se sostiene; la PRUEBA de C2 tiene un paso falso (1 grave)** | `F(T⁺) ≤ F(T*) + 1` es falso (contraejemplo exacto: `P_4`). Reparado acá con otro host (borrado en vez de agregado); misma constante |
| COR (`P_L` literal con `sup L·a_L = ∞` ⟺ #82, toda pareja) | **Se sostiene**, colgado de T3 reparado | la etiqueta «Probado» de T3/COR pasa a depender de la reparación de G1, que es de una sesión y sin gate propio |

**Bloqueantes: 0. Graves: 1 (prueba de T3, paso (ii)). Menores: 6.**

Lo que cambia para quien lea C2: en §4.1 reemplazar el host `T⁺ = T* + x` por el Lema G1-B de abajo;
en §5.3 la frase «hay … hosts de spread exactamente 2 (`T* + x`)» F-chicos no está probada con `T* + x`
(sí con el inducido del Lema G1-B). Ningún número de la tabla §0 de C2 cambia.

## 1. REG

**Reescritura.** `λ* < K < min(C, L₁)`, `x ∈ (max(K/C, K/L₁), 1)`, `τ = (1−x)/ln(1/ρ₁)`,
`t = ⌊τ ln n_j⌋`. Tras `i ≤ t` pasos, `|H_i| ≥ ρ₁^t n_j ≥ n_j^x`. Los `H_i` son inducidos de `G_j`:
`F(H_i) ≤ F(G_j) ≤ K ln n_j ≤ (K/x) ln|H_i|`, y `K/x < min(C, L₁)`.

Respuesta a los tres puntos del encargo:
1. **¿Se mantiene en clase?** Sí, y no por herencia de la constante (que es falsa, C3 §4): la constante
   heredada garantizada es `K ln n_j/ln|H_i| ≤ K/x`, y `x` se eligió para que `K/x < L₁`. El margen
   `L₁ > λ*` es exactamente lo que se gasta.
2. **¿Tamaño polinomial y `C` controlado?** `|G'_j| ≥ n_j^x` con `x < 1` tan cerca de 1 como se quiera;
   `F(G'_j) ≤ (K/x) ln n'_j < C ln n'_j`. `C` es cualquier número `> λ*`; el precio de acercarlo a `λ*`
   es `τ → 0`, que sólo empeora la tasa de `spr/n' → 0`, no el límite.
3. **Umbrales.** `m₀(L₁, ρ₁, θ₁)` es un número fijo y `|H_i| ≥ n_j^x → ∞`. No se usa uniformidad en
   `L₁` ni en la pareja.

El cierre: si no paró por spread, los `t` pasos tuvieron `spr(H_i) > 1` y bajo `P⁺`
`spr(H_{i+1}) ≤ max(1, θ₁ spr(H_i))`, luego `spr(G'_j) ≤ max(1, θ₁^t n_j)` y
`spr(G'_j)/n'_j ≤ max(1/n'_j, (θ₁/ρ₁)^t) → 0` porque `θ₁ < ρ₁` y `t → ∞`. Correcto.

**Menores.**
- **m1.** «`≤ (n'_j)^{−c}`» vale con una constante delante: `(θ₁/ρ₁)^t ≤ (ρ₁/θ₁)·n_j^{−τ ln(ρ₁/θ₁)}` (por el
  piso de `t`), y `c = min(1, τ ln(ρ₁/θ₁))`. No afecta a T2, que sólo usa `→ 0`.
- **m2.** REG está enunciado con `P⁺` y T2 lo invoca con `P_L` literal. Es correcto (literal ⟹ `P⁺`,
  y coinciden si `θ ≥ ½`) pero conviene decirlo en la línea donde se invoca.

Verificado (`g1_arit.py`, bloque D): 20.000 juegos de parámetros con cadena pesimista (orden
`ρ m`, spread `max(1, θ s)`), 0 violaciones de «en clase en cada paso», `|G'| ≥ n^x`,
`F ≤ C ln n'` y de la cota del cociente. Es aritmética de la receta, no evidencia sobre grafos.

## 2. T1 y T2

**T1.** Rehice (DB) de A para `D'` arbitrario: con `a, b > 0`, un vértice de grado interno mínimo de una
traza de `A` tiene grado `≤ dg(G) + b`, y uno de co-grado mínimo de una traza de `B` tiene grado
`≥ a + b + c − 1 − dg(Ḡ)`; Nordhaus–Gaddum de la degeneración da `a + c ≤ D' + n`. Los patrones de
tres partes con un centro vacío necesitan la comparación con la punta aislada (está en A). La tabla de 15
patrones da (1). La construcción de (2) para `I_n` (copias enteras en los centros, `x` vértices en cada
punta) la rehice: grados `kn` y `2kn − n + x`, tamaño `2D + 2n`, y `x ≤ N − 1` usa `D ≤ s − 1`. Correcta.
Paso a coordenadas (3): correcto; el tercer término es el promedio de `½` y el segundo, así que nunca
domina solo.

**T2, cuantificadores.** `λ*`; luego `L > 4λ*`, la pareja y `m₀`; `r = r_L` (`2rλ* < L`, `r ≥ 2`,
`L ≤ 2(r+1)λ*`: verificado); `C ∈ (λ*, L/(2r))`; REG con `L₁ = L` (pide sólo `L > λ*` y `θ < ρ`) da
`G'_j`; `H_j = H_r(G'_j)` con `r` fijo: `F(H_j) = 2rF(G'_j) ≤ 2rC ln n'_j < L ln|H_j|` (Lema F(c) de A,
que rehice: con tres o cuatro partes activas `|U| ≤ max((r+2)F − 1, 4F − 2) ≤ 2rF` si `r ≥ 2`);
`spr(H_j) ≥ rn'_j > 1`; `P_L` se aplica a `H_j` (el enunciado es universal sobre grafos, no sobre
inducidos del testigo); (1) con `D = ⌊θ spr(H_j)⌋` da `ρ ≤ θ + [(1−θ) + θκ_j]/(2r)`; `j → ∞`.
No hay circularidad: REG usa `P_L` sólo sobre inducidos de `G_j`, T2 lo usa después sobre `H_j`.
Constantes: `a ≤ ln(1 + (1/θ − 1)/(2r))/ln(1/θ) ≤ log₂(1 + 1/(2r))` en `[½, 1)` (recta bajo cóncava),
`g(r) = 2(r+1)log₂(1 + 1/(2r))` decreciente con `g(2) = 6 log₂(5/4) = 1,93157 < 1,94` y `g → 1/ln 2`.
T2′ (`ε ≤ 1/(2r_L)`) sale de `ρ = (1+ε)/2 ≤ ½ + 1/(4r)`. Todo correcto.

**Menor m3.** T2 (como A/Teorema B) usa hosts `H_r(G')` que no son inducidos del testigo: no dice nada de
`P_L` restringido a una clase hereditaria (inducidos de primos). C2 lo declara en §7; se repite porque T3
reparado **sí** sobrevive a esa restricción (§3.3).

Verificado:
- `g1_hr.jl` (literal, todos los subconjuntos): `(n,r) = (1,1..6), (2,1..3), (3,1..2), (4,1), (5,1)`
  etiquetados y `(6,1)` sobre 156 clases; **1.272 instancias, 8.944 pares `(G,D)`, 0 violaciones** de:
  `spr(H) = 2N − n + s_G`; (1); (1) con `ν`; (2) en `G` vacío/completo (126 pares); `F(H) = 2rF(G)`
  (`r ≥ 2`) y `2F ≤ F(H) ≤ max(2F, 4F−2)` (`r = 1`); `h_D ≥ 2N` si `D ≥ s_G`; `h_D(H) ≥ 2r h_D(G)`;
  `h_D = 4N` si `D ≥ s`. Los mismos totales que declara C2, con programa distinto.
  Controles: (1) es ajustada en 1.102 pares a `(5,1)`, 166 a `(6,1)`, 60 a `(3,2)` (coincide con C2:
  «UB − 1» falla ahí); (2) aplicada a `G` no regular falla en 5.970/7.050 a `(5,1)`, 1.110/1.252 a
  `(6,1)`, 18/60 a `(3,2)`. ⚠ Diferencia con C2: C2 dice que (2) sobre `G` no regular «falla en todos»
  (6/6, 56/56, 1010/1010, 148/148 **grafos**); mi conteo es por **pares `(G,D)`** y ahí no falla en todos.
  No es contradicción (unidades distintas), pero la frase de C2 es por grafo.
- Palanca §3.3: `(n,r) = (3,2)`, `G = K_2 ⊔ K_1`: `spr(H) = 10`, `h_7 = 20`, `a = 0,48883`. Confirmado.
- `g1_vacio.jl` (perfiles, validado contra el literal en 10 casos): (2) exacta en **910/910** `(n,r,D)`,
  `n ≤ 6`, `r ≤ 8`, `N ≤ 30`; 0 coincidencias con (2) ± 1; `max a` en `θ ≥ ½` `≤ log₂(1+1/(2r))` en 41/41.
  (Alcance menor que el de C2, que declara `N ≤ 40` y 3.971.)
- `g1_arit.py`: (1)⟹(3) en racionales exactos, 200.000 casos, 0 violaciones, y para `θ ≥ ½` el máximo es
  el segundo término 200.000/200.000; `r_L` y `L·log₂(1+1/(2r_L)) < 1,94λ*` en 400.000 casos (máx.
  `1,931564`); (5) y monotonía de `a_r` en 398.601 puntos; `g(r)` decreciente hasta `r = 2·10⁵`
  (con `log1p`; con `log2(1 + ·)` la monotonía falla por redondeo, artefacto del instrumento corregido).

## 3. T3

### 3.1 Lo que está bien

- **La definición literal aplica a spread 2.** C3 §3: «`F(H) ≤ L log|H|` y `spr(H) > 1` ⇒ hay `H'`
  inducido, `|H'| ≥ ρ_L|H|`, `spr(H') ≤ θ_L spr(H)`». No hay excepción para spread chico.
- **`spr(H') ≤ 2θ < 1` fuerza `spr(H') = 0`**: el spread es un entero `≥ 0` y `H'` no es vacío.
- **La cadena**: `≤ ⌈ln n/ln(1/θ)⌉` pasos, todo host `≥ ρ n^a`, `F ≤ K ln n < L ln|H_i|` para `n` grande
  porque `K < La`: nunca sale de clase. Verificado en 304.688 hosts simulados (peor caso entero), 0
  violaciones; umbral finito en `n` para las desigualdades finales en 20.000/20.000 casos.
- **No se usa Q.** La existencia del terminal la da el propio `P_L` (más ¬#82 para arrancar).
- El caso (i) (paso por un host con `1 < spr < 1/θ`) y el caso «`T*` regular» están bien.

### 3.2 GRAVE G1: el paso `F(T⁺) ≤ F(T*) + 1` es falso

C2, prueba de T3 (ii): «`F(T⁺) ≤ F(T*) + 1 ≤ K ln n + 1`». La justificación implícita es «quitar `x` de
un regular de `T⁺`»; pero quitar `x` de un inducido regular `U ∋ x` deja `U − x` con grados `c − 1` (los
vecinos de `x`) y `c`: **spread 1, no regular**. Lo que vale es
`F(T + x) ≤ max(F(T), 1 + F^{≤1}(T))`, y para un terminal `F^{≤1}(T*) = |T*|`: no acota nada.

**Contraejemplo exacto.** `T = P_4` (`a–b–c–d`; grados 1,2,2,1; `d = 1`; `F(P_4) = 2`). `x` adyacente a
`{a, c}`: `|X| = d + 1 = 2`, contiene a `c` (grado `d+1`), omite a `d` (grado `d`): **cumple la receta de
C2**. `T⁺` tiene grados `(2,2,3,1,2)`, spread 2, y `{a, b, c, x}` induce `C_4`: `F(T⁺) = 4 > F(T) + 1 = 3`.

**Medido** (`g1_tplus.jl`, `g1_tminus.jl`; todos los terminales etiquetados de spread exactamente 1 y
todos los `X` admisibles):

| `M` | terminales | pares `(T, X)` | `spr(T⁺) ≠ 2` | `F(T⁺) > F(T)+1` | terminales con algún `X` malo | máx `F(T⁺) − F(T)` |
|---|---|---|---|---|---|---|
| 3 | 6 | 12 | 0 | 0 | 0 | 0 |
| 4 | 24 | 84 | 0 | 48 | 12 | 2 |
| 5 | 250 | 1.660 | 0 | 0 | 0 | 0 |
| 6 | 3.210 | 44.220 | 0 | 3.480 | 1.740 | 2 |
| 7 | 82.726 | 2.250.934 | 0 | 126.420 | 21.630 | 3 (`F: 4 → 7`, de 8 vértices) |

La parte «spread exactamente 2» de la receta es correcta (0 fallas; los dos controles —`X` sin vértice de
grado `d+1`, o `X` que no omite ninguno de grado `d`— fallan en el 100 % de los casos, como deben).
La parte de `F` falla, con brecha creciente. En `M ≤ 7` todo terminal tiene **algún** `X` admisible con
`F(T⁺) ≤ F(T) + 1` (0 terminales con todos los `X` malos), así que la construcción de C2 quizá se salve
eligiendo `X`; no tengo prueba de eso y no hace falta (§3.3). ⚠ Trampa del `m` chico: esa columna no
dice nada asintótico.

Por qué es grave y no menor: es el paso que pone a `T⁺` en la clase `F ≤ L ln`, y `T⁺` no es inducido
de `G`, así que no hay otra fuente de control de `F`. Sin él la rama (ii) no cierra. Por qué no es
bloqueante: el enunciado se recupera con otro host.

### 3.3 Reparación: host de spread 2 por BORRADO (G1, una sesión, sin gate propio)

**Lema G1-B.** Sea `T` de orden `M` con `spr(T) ≤ 1`. Entonces `T` tiene un inducido regular de orden
`≥ M/4`, o un inducido de spread **exactamente 2** de orden `≥ M/2 + 1`.

*Prueba.* Si `T` es regular, listo. Si no, grados `d, d+1`. El complemento tiene grados `M−2−d, M−1−d`;
como `d + (M−2−d) = M − 2`, pasando al complemento si hace falta (el spread y la regularidad de un
inducido no cambian) `d ≤ (M−2)/2`. Sea `u` de grado `d`, `N(u) = {w_1, …, w_d}`, `T_k = T − {w_1..w_k}`.
Borrar un vértice baja cada grado restante en 0 o 1: `spr(T_k) ≤ spr(T_{k−1}) + 1`. Si algún `T_k` tiene
spread `≥ 2`, el primero lo tiene exactamente 2, y `|T_k| ≥ M − d ≥ M/2 + 1`. Si no, `spr(T_d) ≤ 1` y `u`
tiene grado 0 en `T_d`: grado máximo `≤ 1`, o sea matching más aislados, que tiene un independiente de
orden `≥ (M − d)/2 ≥ M/4`. ∎

**T3, rama (ii) reparada.** `T*` terminal, `M ≥ ρ n^a`. Por G1-B, `T*` (luego `G`) tiene un inducido
regular de orden `≥ M/4 > K ln n` — contradicción — o un inducido `H₂` con `spr(H₂) = 2`,
`|H₂| ≥ M/2`. `H₂` es inducido de `G`: `F(H₂) ≤ K ln n < L ln|H₂|` para `n` grande (porque
`L ln|H₂| ≥ La ln n + L ln(ρ/2)` y `K < La`), y `|H₂| ≥ m₀`. `P_L` literal da `H' ⊆ H₂` con
`spr(H') ≤ 2θ < 1`: regular, de orden `≥ ρ²n^a/2 > K ln n ≥ F(G)`. Contradicción. ∎

**T3 queda: `P_L(ρ, θ)` literal con `θ < ½` y `λ* < ∞` ⟹ `L·a(ρ,θ) ≤ λ*`. Mismo enunciado, misma
constante.** Dos ganancias de la reparación:
- todos los hosts son **inducidos del testigo**. Entonces T3 vale también para `P_L` literal restringido
  a cualquier clase hereditaria `𝓗` (con `λ*_𝓗 = liminf` de `F/ln` sobre `𝓗`): la forma literal con
  `θ < ½` muere también sobre inducidos de cocientes primos. (T2 no: `H_r` sale de la clase.)
- da el hecho que §5.3 de C2 quería: bajo ¬#82 ∧ ¬Q en clase, los terminales F-chicos contienen hosts
  F-chicos de spread exactamente 2 de la mitad del orden.

Verificado (`g1_tminus.jl`): todos los grafos etiquetados con `spr ≤ 1`, `M ≤ 7` (83.658 a `M = 7`);
el procedimiento con todo `u` de grado mínimo y dos órdenes de borrado: 547.544 corridas, 0 saltos de
spread mayores que 1, 0 hosts de spread 2 de orden `< M/2 + 1`, 0 fallas de la rama regular; el
enunciado universal (calculado aparte, por la curva exacta de `T`) 0 fallas. A estos órdenes la rama
«regular `≥ M/4`» es casi vacía de contenido (`F ≥ 2` siempre); lo que el cómputo controla es el
mecanismo (salto `≤ 1`, orden del host, grado máximo `≤ 1` al final), no la tesis asintótica.

### 3.4 Menores de T3

- **m4.** El contenido real de T3 es de definición y conviene enunciarlo así: `P_L` literal con `θ < ½`
  dice que **ningún host grande de la clase tiene `1 < spr < 1/θ`** (porque exigiría un regular de orden
  `ρ|H| > L ln|H|`). T3 es «bajo ¬#82 la cadena produce uno». C2 lo dice en prosa después de la prueba.
- **m5.** El `ρ² n^a` de (i) está bien pero sobra un `ρ`: `H_{i+1}` es un host de la cadena, `≥ ρ n^a`.

## 4. COR

(a)⟹(b): bajo #82 cada clase `L` es finita y `P_L(ρ, θ)` vale por vacuidad para cualquier pareja con el
umbral `m₀(L)`; p. ej. `(¾, ½)`, `a = 0,585`. (b)⟹(a): si `λ* < ∞`, para `L ∈ Λ`: `L ≤ 4λ*` da
`L·a_L < 4λ*`; `L > 4λ*`, `θ_L ≥ ½` da `< 1,94λ*` (T2); `θ_L < ½` da `≤ λ*` (T3 reparado). `sup ≤ 4λ*`.
Correcto (verificado en 200.000 ternas, 0 violaciones; es aritmética).

- **m6.** Igual que en A/M4: la vacuidad necesita que `m₀` dependa de `L` y `ρ_L < 1`. Y el corolario es
  sobre la forma **literal**; para `P⁺` con `θ < ½` y para la pareja variable no dice nada (C2 §9 lo
  declara). Es un resultado de filtro.

## 5. Alcance exacto de lo verificado

| Script (VM, `~/factory/codigo/factory_2026-11-11/G1/`) | Qué | Resultado |
|---|---|---|
| `g1_common.jl` | constructor literal de `H_r(G)`, curva exacta por subconjuntos, degeneración por definición, clases de isomorfismo | — |
| `g1_hr.jl` → `resultados/hr.log` | T1 e insumos de A, literal, `|H| ≤ 24` | 1.272 instancias, 8.944 pares, 0 violaciones |
| `g1_vacio.jl` → `vacio.log` | (2) por perfiles, `N ≤ 30` | 910/910 |
| `g1_tplus.jl` → `tplus.log` | receta `T* + x` de C2, `M ≤ 7` | spread 2: 0 fallas; `F`: 129.948 fallas |
| `g1_tminus.jl` → `tminus.log` | brecha de `F(T+x)`; Lema G1-B, `M ≤ 7` | brecha máx. 3; G1-B 0 fallas |
| `g1_arit.py` → `arit.log`, `arit_mono.log` | aritmética de REG, T2, T3, COR | 0 violaciones |

Corridas de segundos a ~1 min; lanzadas con `nohup` (`run.sh`), `FIN` escrito, sin procesos vivos.

## 6. Lo que NO pude verificar

- REG, T2 y COR son argumentos asintóticos bajo ¬#82: no hay objeto finito que los ponga a prueba. Lo
  verificado es cada cuenta y cada lema finito del que dependen, en los rangos de §5; por encima de
  `|H| = 24` (literal) y `N = 30` (perfiles) valen sólo las pruebas escritas.
- `F(H_r(G)) = 2rF(G)` con `r ≥ 2` sólo lo cubrí literal en `(1, 2..6), (2,2), (2,3), (3,2)`; el resto
  descansa en la prueba (rehecha) y en el gate de A.
- El Lema G1-B y la rama (ii) reparada son de **una sesión, del propio gate**: necesitan su gate antes
  de que T3/COR lleven «Probado» sin asterisco.
- No decidí si la construcción original `T* + x` se puede salvar eligiendo `X` (en `M ≤ 7` siempre
  hay un `X` bueno; sin prueba ni contraejemplo asintótico).
- No revisé N1, EX, §5.4, §6 ni la transferencia de TC-Q de C2 (fuera del encargo), salvo la mención de
  §5.3 afectada por G1.
- No busqué en la literatura el Lema G1-B ni REG.

## 7. Enunciados como quedan

- **REG — Probado (C2), gate de un agente: sin objeciones de fondo.**
- **T2 — Probado (C2), gate de un agente: sin objeciones de fondo.** Depende de (DB) y Lema F(c) de A.
- **T3 — enunciado sin cambios; prueba: caso (i) de C2 + rama (ii) con Lema G1-B.** Etiqueta propuesta:
  Probado, con la reparación sin gate independiente.
- **COR — sin cambios**, con la misma dependencia.
- **Retirar** de C2: «`F(T⁺) ≤ F(T*) + 1`» (§4.1) y el uso de `T* + x` como host F-chico de spread 2
  (§5.3).
