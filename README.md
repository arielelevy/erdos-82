# Erdős Problem #82 — Búsqueda computacional y el ataque del cruce modular

> ## ⚠ ERRATUM — 2026-07-30, **revisado el 2026-07-31**
>
> **La identidad es real; la refutación estaba sobregirada.** El mayor subgrafo inducido regular
> tiene los grados *iguales*, luego es q-modular para **todo** q, luego `M_q(G) ≥ F(G)` siempre;
> de ahí `q* ≥ F` y `M_{q*} = F` exactamente. Eso queda **verificado** (34.584 grafos, 0 fallas).
> Lo que se retracta es la conclusión de que el marco no sirve.
>
> La minimalidad de `k*` regala información: `M_{2^{k*−1}} > 2^{k*−1}`. Hay **dos** cotas:
>
> ```
> (B1)  F = M_{2^{k*}} ≥ n/s(2^{k*})                  cumulativa, decrece con k*
> (B2)  F = M_{2^{k*}} ≥ M_{2^{k*−1}}/C > 2^{k*−1}/C   un RATIO en el cruce, crece con k*
> ```
>
> La cota garantizada es `min_k max(B1,B2)`. Antes se evaluaba sólo (B1) en `q=n`, de ahí el
> "no se sigue nada". **(B2) pide una hipótesis de cociente `M_{2q} ≥ M_q/C`, no una densidad
> absoluta** — y ésa es toda la diferencia: la misma desigualdad en forma absoluta da `O(1)`, en
> forma de cociente da `f ≥ √n/4`. El cruce afilado `F ≥ min(q,M_q)` sigue siendo falso, pero el
> contraejemplo más filoso (14 vértices, `M₂=M₄=M₈=14=n`, `F=7`) falla por **exactamente un nivel
> de pérdida** y **satisface** (B2).
>
> **El presupuesto, corregido** (verificado contra `F` por fuerza bruta en 63 grafos, 0 violaciones):
>
> ```
> log₂ f ≥ (N − x − x²)/(1+x),    C = 2^x,   N = log₂ n
> ```
>
> El diccionario `f ≥ n^{1/(1+log₂C)}` **no estaba refutado**: es el caso atado de
> `f ≥ Θ(n^{1/(1+β)}·C*^{−β/(1+β)})`. Dos afirmaciones del erratum anterior eran falsas, ambas por
> usar la fórmula sólo-cumulativa: pérdida **polylog por nivel sí alcanza** (da
> `f ≥ 2^{Θ(log n/loglog n)}`), y el umbral exacto es `C ≤ 2^{√(log₂n)}` — no "cualquier
> sub-exponencial", cuya clase correcta es cuasi-polinomial en `q`. Las constantes iban al revés:
> `O(n^{2/3})` fuerza `C ≥ √2`, `O(√n)` fuerza `C ≥ 2`. Con `f ≤ 4.26√n` de Dyson–McKay, **`C = 2`
> queda forzado y la ruta no tiene holgura**.
>
> **El objetivo vigente** ya no es `W_q` con cap (más fuerte de lo necesario: el cap sólo mantenía
> la pérdida en 1). Es el **gap del cruce**
>
> ```
> C*(n) = max_G max{ M_q(G)/F(G) : q diádico, q ≥ F(G)/2 },    f(n) ≥ Θ(√(n/C*))  bajo MD
> ```
>
> con reformulación elemental equivalente: **un grafo de orden `m` cuyo conjunto de grados tiene
> tamaño `k` cumple `F ≥ m/g(k)`** (el criterio terminal es el caso `k=1`). Cotas inferiores de
> `C*` medidas y certificadas: 2.86 (n=20), 2.36 (26), 2.46 (32), 3.33 (40), 3.00 (48), sin
> crecimiento polinomial. Un teorema mod 4, en cambio, **no restringe `F`**: 98 grafos en n=14 y
> 98 en n=16 con todos los grados `≡ 0 mod 4` tienen `M₂ = M₄ = n` exacto y `F` entre 6 y 8,
> indistinguible de `max(ω,α)`.
>
> Registro: **`documentos/refutacion_marco_cruce_2026-07-30.md`** (con su bloque de retractación),
> `documentos/extraccion_lema_2_5_FK.md` (auditoría de §5.1, §5.2, §5.7), y `CLAUDE.md` §2/§4.
> Código: `verify_crossover_identity.py`, `cstar_search.py`, `wq_first_moment.py`, `min_m4_exact.py`.
>
> Sigue en pie: criterio terminal, invariancia por complemento, Gallai y Ferber–Krivelevich
> como teoremas, los valores chicos vía Dyson–McKay, y todo el aparato computacional.

Trabajo sobre el **Problema #82 de Erdős** (Erdős–Fajtlowicz–Staton, ~1980), abierto desde
hace ~70 años.

**El problema.** Sea `F(G) = max{|U| : G[U] es regular}` (mayor subgrafo *inducido* regular)
y `f(n) = min{F(G) : |V(G)| = n}`. La conjetura pide probar que

```
f(n) / log n  →  ∞
```

**Estado del arte.** La cota inferior sigue siendo la trivial de Ramsey, `f(n) ≥ ½·log₂ n`,
sin mejora asintótica general. Dyson–McKay (2026) probaron
`f(n) ≤ √(163n/9)` para `n` suficientemente grande, eliminando el factor logarítmico de la
cota anterior de Alon–Krivelevich–Sudakov. Toda la dificultad está en la **cota inferior**.

Autor: **Ariel Levy**. Experimento computacional y análisis realizados con asistencia de IA
(estilo Alexeev–Mixon 2025).

---

## Resultados de este repositorio

Estado operativo y plan actual: [`documentos/estado_y_plan_2026-07-25.md`](documentos/estado_y_plan_2026-07-25.md).

### 1. Valores pequeños y frontera computacional

Dyson–McKay (arXiv:2604.08215v2) determinan `N_{≥5}=17` y prueban `N_{≥6}≥21` y
`N_{≥7}≥30`, donde `N_{≥k}` es el menor `n` tal que todo grafo de orden `n` contiene un
regular inducido de orden al menos `k`. Como `f(n)=max{k:n≥N_{≥k}}`, se obtiene:

```
f(16)=4,       f(17)=f(18)=f(19)=f(20)=5,
5 ≤ f(n) ≤ 6  para 21 ≤ n ≤ 29.
```

Los grafos de este repositorio con `F(G)=6` en órdenes 21, 22 y 23 son testigos independientes
de la cota `f(n)≤6`, no valores exactos nuevos. Una versión anterior confundía `F(G)` con el
mínimo `f(n)` y partía de valores incorrectos para `f(16),f(17)`; esa conclusión queda retirada.

### 2. La reformulación del cruce modular

Se define `M_q(G)` = mayor subgrafo inducido cuyos grados internos son **todos congruentes
mod q**. Entonces:

- **Criterio terminal** *(demostrado)*: si `U` es q-modular y `|U| ≤ q`, entonces `G[U]` es
  regular *(grados congruentes mod q dentro de un rango de longitud < q ⟹ iguales)*.
- **Corolario** *(demostrado)*: si `q* = min{q : M_q(G) ≤ q}` (el **cruce** de la curva
  decreciente `M_q` con la diagonal `q`), entonces `F(G) ≥ M_{q*}(G)`.

Es decir: **#82 se reduce a acotar por abajo `M_q` hasta `q` grande**.

### 3. La base ya es un teorema (y sale de Gallai, no de FK)

Dos resultados clásicos dan la base de la escalera, **incondicionalmente y sin asumir estructura**:

- **Gallai** (ver Lovász, *Combinatorial Problems and Exercises*, Problema 5.17): todo grafo
  admite una partición `V = V₁ ∪ V₂` con `G[V₁]` y `G[V₂]` de grados **todos pares**. Tomando la
  parte mayor:

```
M₂(G) ≥ n/2      para todo grafo — es MD en q=2 con la constante EXACTA c=1
```

- **Ferber–Krivelevich** (2021, Adv. Math., arXiv:2009.05495): todo grafo sin vértices aislados
  tiene un subgrafo inducido de tamaño `≥ n/10000` con todos los grados **impares**. Es el
  enunciado *impar*, más difícil; da una constante peor pero es el que se necesita cuando el
  residuo importa (p.ej. en la Prop B).

Esto es clave: las 13 herramientas estándar evaluadas antes (DRC, containers, regularidad,
espectrales, etc.) fallan porque asumen estructura que los candidatos difíciles no tienen.
Gallai y FK cruzan ese muro.

### 4. ★ Conjetura de Densidad Modular (resultado central)

```
Conjetura MD:   M_q(G) ≥ c · n/q     para todo grafo G y todo q
```

- **Su caso `q=2` es TEOREMA con la constante exacta `c=1`**, y ni siquiera necesita FK: el
  Teorema de Gallai da una partición en dos partes de grados pares, así que la parte mayor es un
  conjunto 2-modular de orden ≥ n/2, o sea `M₂(G) ≥ n/2`. (FK es el enunciado *impar*, más duro;
  MD admite cualquier clase de residuo.) ⟹ MD *generaliza un teorema clásico y elemental*.
- **Implica `f(n) = Θ(√n)`**: el cruce cae en `q* = √(cn)`, dando
  `f(n) ≥ √(cn)`, y Dyson–McKay dan la cota superior del mismo orden.
- **La tasa `n/q` es la natural** (primer momento): el número esperado de conjuntos
  q-modulares de tamaño `m` es `≈ C(n,m)·q^{-m} ≈ (en/mq)^m ≥ 1 ⟺ m ≲ n/q`.
- **Medida en una muestra finita:** peor `c = 1.45` en 24 puntos de candidatos de bajo `F`
  (n=16..24, q=2..16, ILP verificado) y `c = 1.8` en la familia de cliques disjuntas hasta
  **n = 53.248** (M_q exacto por fórmula).
- Detalle notable: `c` es **mínimo en q=2** (1.45–1.60) y crece con q (2.3–5.3) ⟹ **la
  instancia más ajustada de MD es justamente la que ya es teorema**.

### 5. El umbral: MD puede ser mucho más débil

| tasa supuesta `M_q ≥` | `f(n) ≥` | ¿resuelve #82? |
|---|---|---|
| `c·n/q` | `n^{1/2}` | sí — iguala el orden de Dyson–McKay |
| `n/q^{10}` | `n^{1/11}` | **sí** (polinómica) |
| `n/2^{√q}` | `(log n)²` | **sí** (≫ log n) |
| `n/2^{q}` | `log n` | no (cota trivial) |

**El umbral es decaimiento sub-exponencial en q.** El decaimiento medido es polinómico con
margen enorme (en la familia estructurada `q` crece ×64 y `M_q` cae solo ×2). Esa robustez
—se puede debilitar el objetivo exponencialmente y aún alcanza— es el mejor argumento a favor
del programa.

### 6. Estructura del ascenso: Hensel 2-ádico y el acarreo cuadrático

Subir de mod `2^k` a mod `2^{k+1}` **no** es álgebra lineal bit a bit: hay **acarreos**
(`Z/2^k` no es cuerpo), así que es un **lift de Hensel**. El acarreo se escribe exacto:
para `s = |N(v) ∩ R|`,

```
s mod 4 = 2·Q_v(1_R) + L_v(1_R)  (mod 4),    Q_v(y) = Σ_{u<u' ∈ N(v)} y_u y_u'  (mod 2)
```

O sea: **el acarreo es una forma cuadrática sobre F₂** (la 2ª simétrica elemental).

### 7. Cómo funciona realmente Ferber–Krivelevich, y las tres fallas mod 4

Leyendo la prueba, sus dos motores son el **Teorema de Gallai** (partición en dos partes de
grados pares — álgebra lineal sobre F₂) y el **truco de paridad aleatoria**
(`Pr[grado impar en D' aleatorio] = ½` exacto). La arquitectura es una dicotomía sobre
`L(G;β) = {v : ∃u∼v con |N(u)∖N(v)| ≥ β|N(u)∪N(v)|}`.

Y la prueba de Gallai usa **tres** hechos de cuerpo, y `Z/4` rompe **los tres**:
1. Los términos cruzados `2·Σ_{i<j}` se anulan (`2=0` en F₂). En `Z/4` sobreviven como `2Q(z)`
   — exactamente el acarreo.
2. `δ ⊥ ker(M) ⟹ δ ∈ Im(M)` es dualidad de **espacios vectoriales**; falla sobre el anillo `Z/4`.
3. `x ∈ {0,1}` es gratis sobre F₂ (`{0,1} = F₂`), pero es restricción real sobre `Z/4`.

Por eso parchear una sola no alcanza.

### 8. Los dos lemas de absorción y el testigo conjunto

- **Lema 7.1** *(demostrado)*: si cada vértice "malo" tiene ≥3 vecinos **privados** en el
  absorbedor, cualquier objetivo mod 4 es alcanzable (incluir 0–3 privados; al ser privados las
  correcciones son independientes).
- **Lema 7.2** *(demostrado, vía sumas de Gauss sobre F₂)*: si las formas lineales son
  independientes y toda combinación `Q_T` tiene rango ≥ 4k+2, el sistema tiene solución. Más
  débil que 7.1: pide solo ~4k vecinos en el absorbedor, sin privacidad.
- **Testigo conjunto** *(derivado vía Ramsey clásico)*: `R(4,t)=O(t³)` ⟹ un host con
  `α ≤ d^{o(1)}` no puede ser K₄-libre ⟹ `#K₄ ≥ d^{4−o(1)}` ⟹ por la identidad de promediado
  (`Σ_{triángulos} |vecinos comunes| = 4·K₄`, exacta) **algún triángulo tiene ≥ d^{1−o(1)}
  vecinos comunes**.

### 9. La torre 2-ádica: la cuenta, y el umbral

Dos pérdidas por nivel: selección de residuo (factor 2, **independiente de k**) y escape
(`c·d/log¹²n` en host Ramsey, **polilogarítmica**). Con factor `L` por nivel,
`M_q ≥ n/L^{log₂q}` y el cruce da

```
log q* = log n / (1 + log₂ L)
```

| pérdida por nivel | log q* | veredicto |
|---|---|---|
| `log^a n` (polylog) | Θ(log n / log log n) | ✅ **gana**: `q* = n^{Θ(1/log log n)} = ω(log n)` |
| `2^{(log n)^b}`, b<1 | Θ((log n)^{1−b}) | ✅ gana |
| `n^ε` (ε fijo) | Θ(1/ε) = O(1) | ❌ **destruye el argumento** |

O sea: **si la cadena se completara, daría `f(n) ≥ n^{Θ(1/log log n)}`** — muy por encima de
`log n`. *(Caveat: asintótico con umbral enorme; `q*/log n` recién pasa 1 cerca de `n ≈ 10³²⁰`.)*

### 10. Estado actual: qué está probado y dónde está el hueco

| pieza | estado |
|---|---|
| valores pequeños y cotas `21≤n≤29` | **Probado externamente** (Dyson–McKay) |
| criterio terminal, cruce e invariancia por complemento | **Probado** |
| `M₂(G)≥n/2` | **Probado** (Gallai) |
| reducción por multiplicidad para blow-ups | **Probado** |
| lemas de absorción privada y de rango | **Probado**, sólo para núcleos fijados |
| rama de expansión mod 4 | mecanismo y contabilidad **cerrados** con pérdida polylog |
| extracción exacta del Lema 2.5 de FK | **Probado**; ver `documentos/extraccion_lema_2_5_FK.md` |
| rama de baja degeneración del complemento | **Probado** por coloreo |
| reducción de dilución con 21 copias | **Probado**; elimina la supuesta ventaja de los núcleos FK |
| formulación conjunta de borrado total | **Exacta**, pero abierta |
| identidad de Fourier conjunta | **Probada y validada** hasta orden 7 |
| cota `M₄(G)≥n/polylog(n)` | **Abierta**; es el hueco activo |
| uniformidad `q→2q` | **Abierta**, sólo después de cerrar `2→4` |

#### La extracción FK y la barrera de dilución

La fuente primaria da bloques `U_i` disjuntos y anticompletos que cubren al menos `n/14`. Cada
uno contiene un núcleo `R_i=({v_i}∪N(v_i))∖L`, con centro universal,
`|U_i|≤39|R_i|/20`; los núcleos suman al menos `10n/273` y satisfacen

```
Δ(complemento(G[R_i])) < (10/171)(|R_i|-1).
```

Esto parecía reducir el problema a una familia densa especial. No lo hace. Para cualquier grafo
`J` de orden `n`, sea

```
D* = 21 copias disjuntas de J + un vértice aislado,
H  = complemento(D*).
```

Entonces `H` es un único núcleo FK válido: tiene centro universal, `L(H;1/20)=∅` y el cap
`10/171`, pero

```
21 M₄(J) ≤ M₄(H) ≤ 21 M₄(J)+1.
```

Por tanto, demostrar `M₄≥n/polylog(n)` para los núcleos FK equivale, salvo constantes, al
teorema general. Tampoco ayuda exigir conectividad: si `G` es desconectado, `Ḡ` es conexo y
`M₄(G)=M₄(Ḡ)`; además, el grafo diluido `H` ya es conexo.

#### Lo que sí elimina la baja degeneración

Sea `D=Ḡ[R_i]` y `K=polylog(n)`. Si el `(K+1)`-core de `D` tiene menos de `|R_i|/2` vértices,
el resto es `K`-degenerado y contiene un conjunto independiente de tamaño
`≥|R_i|/(2(K+1))`. En `G[R_i]` es un clique, luego es 4-modular. El único caso difícil tiene un
core lineal de defectos con grado mínimo polilogarítmico, pero la dilución muestra que ese caso
sigue siendo equivalente al problema general.

#### Barrido computacional de la familia FK correcta

`fk_core_m4.py` impone centro universal y el cap estricto
`Δ(complemento)<10(s-1)/171`. El barrido desacoplado terminó con:

| `s` | cotas verificadas para `M₄/s` |
|---:|---|
| 40 | 0.800, 0.750, 0.700 |
| 60 | 0.600, 0.600, 0.667 |
| 80 | 0.525, 0.600, 0.575 |

Todos los estados son `optimal=False`: son incumbentes 4-modulares verificados bajo timeout, no
óptimos certificados. El experimento es una calibración del generador y del solver; por la
reducción de 21 copias, no demuestra que la familia FK sea asintóticamente más fácil.

### 11. El blanco exacto: soporte conjunto y borrado total

Gallai reduce el problema general, perdiendo sólo un factor 2, a un host `A` de orden `m` con
todos los grados pares. Escriba

```
b_A(v) = d_A(v)/2 mod 2.
```

Hay que elegir **simultáneamente** el soporte final `P` y borrar toda la cola `T=A∖P`. Para
`p∈P`, defina `ρ_T(p)=|N(p)∩T|`. Como `d_P(p)=d_A(p)-ρ_T(p)`, la condición exacta es

```
[2 b_A|_P - ρ_T] = 0  en  (Z/4Z)^P / <1_P>.
```

Equivale a encontrar `ε∈{0,1}` tal que

```
ρ_T = ε·1_P mod 2,
[b_A|_P] = [(ρ_T-ε·1_P)/2]  en  F₂^P/<1_P>.
```

Este **lema conjunto de borrado total** evita las dos fallas del absorbedor de núcleo fijo:

- `P` no se fija de antemano;
- ningún vértice de la cola sobrevive, por lo que no existe una self-layer que corregir.

La absorción por pares de trazas de [RHdQ] da un certificado exacto para un núcleo fijo, pero no
resuelve este enunciado conjunto. Si falla, su corte dual puede dejar, tras sólo dos excepciones,
una cola que induce cualquier grafo arbitrario; no produce un separador ni una recursión.

#### Restricciones auxiliares descartadas exhaustivamente

Se enumeraron todos los grafos todo-par etiquetados hasta orden 7, es decir,
`2^{C(n-1,2)}` grafos por orden.

| `n` | mínimo `M₄` | mejor soporte con cola emparejada por trazas | mejor soporte que además es corte Gallai | mínimo número total de soportes 4-modulares |
|---:|---:|---:|---:|---:|
| 4 | 3 | 2 | 3 | 11 |
| 5 | 3 | 3 | 0 | 16 |
| 6 | 3 | 2 | 1 | 26 |
| 7 | 4 | 1 | 0 | 38 |

Consecuencias:

- imponer otro corte Gallai puede eliminar todos los soportes no vacíos;
- exigir multiplicidades pares para todas las trazas puede reducir la mejor salida a un vértice;
- el número total mínimo de soluciones parece apenas polinómico, no exponencial, así que
  “muchas soluciones + entropía” no es por sí solo el motor.

#### Identidad de Fourier conjunta

Para un residuo `r`, defina

```
Z_r(z) = Σ_{S: grados de G[S] todos ≡ r (mod 4)} z^|S|.
```

La expansión de caracteres sobre `Z₄` puede reagruparse por `T=supp(t)`:

```
Z_r(z) = Σ_t (z/4)^|T|
         i^{-r Σ_{v∈T}t_v + Σ_{u,v∈T}t_v A_vu}
         ∏_{w∉T}(1 + (z/4)i^{Σ_{v∈T}t_v A_vw}).
```

El término principal `t=0` es `(1+z/4)^n`; todas las variables fuera de `T` se factorizan. La
identidad coincide exactamente con enumeración directa para todos los residuos en las pruebas
hasta orden 7 (`joint_fourier.py`).

**Criterio probado.** Si la suma de valores absolutos de los términos `t≠0`, normalizada por
`(1+z/4)^n`, es menor que `1/2`, entonces

```
Z_r(z) ≥ ½(1+z/4)^n.
```

Para `z=1`, la entropía binaria convierte esto en una salida lineal: fuerza un soporte de orden
`>ρn` para todo `ρ<0.058616`. Lo que falta es una dicotomía:

> **error Fourier pequeño**, que ya da una salida lineal, **o carácter grande**, cuya estructura
> debe convertirse en un testigo 4-modular grande.

La auditoría independiente da la magnitud exacta. Para `T=supp(t)`, sea `k_j(t)` el número de
vértices `w∉T` cuya traza ponderada `Σ_{v∈T}t_vA_vw` vale `j mod 4`. Entonces

```
|Φ_r(t;1)| / (5/4)^n
  = 5^{-|T|} (√17/5)^{k₁+k₃} (3/5)^{k₂}.
```

La magnitud no depende del residuo `r`; éste sólo cambia la fase. Los grados pares producen
algunas simetrías (`t↔-t` y ciertos shifts por `2·1`), pero no una cancelación general.

> **Lema inverso de carácter grande (Abierto).** Si en un host todo-par existe `t≠0` cuya
> magnitud normalizada es al menos `1/[2(4^n-1)]`, entonces existe un soporte 4-modular de orden
> `n/polylog(n)`.

Este lema es suficiente por palomar: si el error total no es menor que `1/2`, algún carácter
alcanza ese umbral. El valor `4^{-n}` hace que el enunciado sea deliberadamente débil en su
hipótesis; el trabajo real es demostrar que la concentración de trazas codificada por un término
grande produce estructura utilizable.

### 12. Auditoria: el marco del cruce no pierde nada

Nunca habiamos chequeado si el corolario `F(G) >= M_{q*}` es **ajustado** o si pierde. Auditado
(`audit_combinatorial.py`), con `F` exacto por ILP y la escalera recalculada con HiGHS:

| grafo | n | `M2` | `M4` | `M8` | `M16` | `q*` | `F` | `F - M_{q*}` |
|---|---|---|---|---|---|---|---|---|
| circulante | 16 | 16 | 16 | 16 | 16 | 16 | 16 | **0** |
| candidato bajo `F` | 16 | 12 | 8 | 6 | 6 | 8 | 6 | **0** |
| candidato bajo `F` | 18 | 15 | 10 | 7 | 7 | 8 | 7 | **0** |
| candidato bajo `F` | 20 | 14 | 10 | 8 | 8 | 8 | 8 | **0** |
| candidato bajo `F` | 22 | 18 | 11 | 8 | 8 | 8 | 8 | **0** |
| candidato bajo `F` | 24 | 18 | 10 | 9 | 9 | 16 | 9 | **0** |

**`F = M_{q*}` exactamente, 6 de 6.** No es una cota inferior floja: da el valor exacto. O sea
que **el marco del cruce no pierde información en estas instancias**: si se prueba el teorema del
ascenso, se cobra el resultado completo, sin una perdida escondida entre `M_{q*}` y `F` que se
coma la ganancia. Es la validacion mas fuerte que tiene el enfoque.

**Correccion de atribucion (hallada en la misma auditoria).** Se venia diciendo que *el caso q=2
de MD es exactamente Ferber-Krivelevich*. **Es incorrecto.** MD en `q=2` pide grados `= mismo
valor mod 2`, y **todo-par ya lo satisface**: eso es **Gallai**, `M2 >= n/2`, elemental, algebra
lineal sobre `F2`. FK prueba todo-**impar**, que es mas difícil y da `n/10000`. Para MD, Gallai es
5000x mejor *y* mas elemental. Corta en dos direcciones:

- **(+)** la base de MD es mas solida y elemental de lo que decia el writeup;
- **(-)** se debilita el argumento "MD generaliza un teorema difícil ya probado": en `q=2` el
  teorema que generaliza es elemental. El salto real sigue estando en `q >= 3`.

El valor de FK para este ataque es **metodologico** (la arquitectura de dicotomia que estamos
levantando), no el enunciado.

### 13. El camino a la resolucion

Todo el problema se reduce a **un solo enunciado**. Con `C` = perdida por nivel diadico:

```
f(n) >= n^{1/(1+log2 C)}
```

- `C = polylog(n)` implica `f(n) >= n^{Theta(1/log log n)}` implica **#82 resuelto** (aplasta `log n`)
- `C = n^eps` implica `f(n) >= O(1)` implica nada

> **TEOREMA DEL ASCENSO (el objetivo):** para todo `q`, `M_{2q}(G) >= M_q(G) / polylog(n)`.

| # | hito | estado |
|---|---|---|
| 1 | `M₄(G)≥n/polylog(n)` | **abierto**, formulado como borrado total sobre host todo-par |
| 2 | rama Fourier: error normalizado `<1/2` | **probado** que produce una salida lineal |
| 3 | rama estructural: carácter Fourier grande | **hueco activo** |
| 4 | uniformidad `q→2q` | pendiente, sólo después de cerrar `2→4` |
| 5 | ensamblaje de la torre y #82 | mecánico si 1 y 4 se cierran |

La teoría de suma cero y pair-trace sigue siendo válida para núcleos fijados, pero ya no es el
frente principal: la dilución y la cola arbitraria muestran que no eliminan la autorreferencia
global. El soporte debe elegirse conjuntamente.

**Resultados computacionales históricos de autorreferencia.** El modelo corregido coincide
288/288 con fuerza bruta. En hosts `G(n,1/2)`:

- `|P|=8`: 8/8 factibles en razón 9 y 8/8 en razón 12; corrida terminada.
- `|P|=10`: corrida terminada; 8/8 factibles en razón 9 y 8/8 en razón 12
  (`selfreference_scale_exact_p10.log`).
- `|P|=12`: detenido durante el primer trial para liberar CPU; sin conclusión.

Esto es evidencia finita, no un lema uniforme. La auditoría CBC de un candidato sintético con cap
`0.15s` fue terminada manualmente después de casi dos días: queda fuera del régimen FK y el
enunciado “todo `P` se extiende” ya no es objetivo.

### 14. Próximos pasos

La prioridad no es aumentar muestras ni avanzar a `q=8`: es cerrar rigurosamente el primer
ascenso `2→4`. El objetivo suficiente es

```
M₄(G) ≥ n/polylog(n).
```

Plan de trabajo, en orden:

1. **Atacar el teorema mod 4 conectado.** La extracción de FK reveló una barrera de dilución:
   para cualquier grafo `J`, el complemento de 21 copias de `J` más un aislado es un único núcleo
   FK válido (`L=0`, centro universal y cap `10/171`), mientras su `M₄` es `21M₄(J)+O(1)`. Por
   tanto el lema local FK equivale, salvo constantes y polilogaritmos, a demostrar
   `M₄(J)≥|J|/polylog(|J|)` para todo `J`. Basta probarlo para grafos conexos **sin pérdida**:
   si `J` es desconectado, `Ḡ` es conexo y `M₄(J)=M₄(Ḡ)`. La demostración completa está en
   [`documentos/extraccion_lema_2_5_FK.md`](documentos/extraccion_lema_2_5_FK.md).
2. **Cerrar la auditoría del contraejemplo candidato.** Exigir coincidencia independiente de
   HiGHS, CBC y Z3; si se confirma, guardar matriz, semilla y hash.
3. **Elegir soporte y absorbedor conjuntamente.** Abandonar el lema demasiado
   fuerte “todo `P` fijado se extiende”. Buscar directamente `P,A` con `G[P∪A]` 4-modular y
   `|P∪A|≥|R_i|/polylog(n)`. Una alternativa intermedia es contar pares `(P,A)` o probar que una
   proporción positiva de soportes estructurados admite absorción.
4. **Atacar una dicotomía rango-estructura.** Escribir
   `x_v=1 ⇒ deg_U(v)≡c (mod 4)`. El factor `x_v` es la autorreferencia y no debe omitirse.
   Después escribir el segundo bit como `L_v(x)+2Q_v(x)` y separar:
   rango cuadrático alto, tratado por Fourier/sumas de Gauss con control del tamaño de `U`; o
   una combinación certificada de rango bajo, analizada mediante sus perfiles de incidencia.
   En rango alto, intentar primero obtener exponencialmente muchas soluciones y excluir por
   entropía que todas tengan peso pequeño; usar Fourier en una rebanada sólo si eso no alcanza.
   En rango bajo, buscar una partición en pocas clases donde la mayoría de restricciones sean
   equivalentes, no saltar directamente a gemelos exactos.
5. **Convertir obstrucciones de trazas en testigos.** Un absorbedor requiere que sus perfiles
   vecinales detecten toda combinación par no trivial del soporte. FK no garantiza esa expansión:
   la dilución por copias produce trazas nulas aun con `L=0`. El blanco es usar una obstrucción de
   rango/trazas para descomponer el grafo y extraer directamente una salida modular grande.
6. **Ensamblar las dos ramas de FK.** La rama `|L|` grande debe conservar la pérdida
   polilogarítmica; la rama `|L|` chica debe aportar el lema local nuevo.
7. **Generalizar sólo después.** Una vez probado `2→4`, estudiar uniformidad `q→2q`; no antes.

Normalización local clave: si `R_i` es un núcleo y `H=Ḡ[R_i]` es su grafo de defectos, entonces
para `S⊆R_i` se tiene
`deg_{G[S]}(v)=|S|-1-deg_{H[S]}(v)`. Por tanto `G[S]` es 4-modular si y sólo si `H[S]` es
4-modular. Aquí `H` tiene un vértice aislado y `Δ(H)<(10/171)(|R_i|-1)`, además de provenir de
las desigualdades globales de vecindarios de FK. Un grafo disperso puede tener rango lineal, así
que grado máximo pequeño por sí solo no implica rango bajo.

La condición de alto rango debe revisarse para **toda combinación no vacía** de formas. Su
negación sólo produce una combinación concreta `T` con rango bajo, posiblemente por cancelación;
no implica que toda la familia sea de rango bajo. El objeto inverso relevante tiene forma
`AᵀD_TA` sobre `F₂` (con corrección diagonal) y registra paridades de vecinos comunes respecto
de `T`.

La extracción de FK descarta “pocos tipos vecinales” como conclusión automática: no hay cota al
número de patrones. El objeto exacto es un grafo de defectos de grado máximo `0.0585s`, con un
aislado. La bifurcación útil queda entre rango alto, tratado por anticoncentración y conteo, y
estructura adicional de rango bajo que haya que demostrar.

**Reducción nueva, probada.** Sea `D=Ḡ[R_i]` y tome `K=polylog(n)`. Si el `(K+1)`-core de `D`
tiene menos de `|R_i|/2` vértices, el resto es `K`-degenerado y contiene un independiente de
tamaño `≥|R_i|/(2(K+1))`; en `G[R_i]` ese conjunto es un clique, luego es 4-modular. Por tanto el
único caso difícil tiene un core lineal de defectos con grado mínimo polilogarítmico. Sin embargo,
21 copias permiten diluir cualquier grafo dentro de ese régimen, así que la rama difícil sigue
siendo equivalente al teorema `M₄` general.

**Frente actual.** El soporte final debe elegirse conjuntamente dentro del host todo-par de
Gallai, borrando toda la cola para evitar la self-layer. Un censo exhaustivo hasta orden 7 descartó
dos restricciones tentadoras: cortes Gallai adicionales y colas completamente emparejadas por
trazas. La identidad de Fourier conjunta sí sobrevive: tiene término principal `(5/4)^n` para
`z=1`, y una suma de error menor que la mitad forzaría una salida de tamaño `>0.058n`. Falta una
dicotomía entre error Fourier pequeño y estructura inducida por un carácter grande.

En paralelo, pero como objetivo independiente, `extend_rge7.py` intenta encontrar un grafo en
`R_{≥7}(30)` y mejorar `N_{≥7}≥30` a `N_{≥7}≥31`. Sería un resultado computacional publicable,
pero no sustituye el ataque a la cota inferior asintótica de #82.

Plan detallado y reglas de evidencia:
[`documentos/estado_y_plan_2026-07-25.md`](documentos/estado_y_plan_2026-07-25.md).

## Estructura del repositorio

```
documentos/
  extraccion_lema_2_5_FK.md        ★ estructura exacta FK, dilución y frente Fourier (ES)
  writeup_crossover_attack_EN.md      ← ★ Nota formal (EN) para circular; afirmaciones
                                         etiquetadas Probado / Reducción / Abierto / Condicional
  demostraciones_paso_a_paso.md      ★ cada demostración desarrollada línea por línea (ES)
  idea_crossover_modular.md              Desarrollo completo del ataque (ES)
  nota_structural_intractability_draft_v0.md
                                         Catálogo de 13+ herramientas y por qué fallan
  resultados_funsearch_v1.md             Resultados computacionales y validación
  erdos82_partial_resolution.md          Teoremas 1–3 (triangle-free, K_r-free) y reducción
  roadmap.md, novelty_check.md, ...

codigo/
  erdos82_core.py            Núcleo: F(G) por fuerza bruta, generadores (Paley, Turán, G(n,p))
  solver_ilp.py              F(G) EXACTO por programación entera (+ versión con testigo)
  verify_result.py           Re-verificación rigurosa (60–90 s por grado, sin poda)
  validate_solver.py         Validación del solver: 124/124 vs fuerza bruta
  true_fn.py                 f(n) verdadero por enumeración exhaustiva (n ≤ 7)

  funsearch.py               Búsqueda evolutiva / recocido simulado con fitness EXACTO
  gap_closer.py              Energía (F, #testigos) — da gradiente donde F es plano
  polish.py                  Pulido con tunneling: mata los últimos testigos
  solve_pipeline.py          Pipeline completo (gap_closer → polish)
  frontier_to30.py           Frontera de valores f(n) (resumible)

  modular_ladder.py          Escalera modular M_q (con verificación de la solución del ILP)
  redo_ladder.py             Reproceso de toda la escalera con el solver verificado
  exact_Mq_structured.py     M_q EXACTO por fórmula en cliques disjuntas (salta el ILP)
  minimize_m4.py             Búsqueda adversarial que intenta destruir M₄
  test_all_claims.py         ★ suite de verificación: TODAS las afirmaciones (16/16 pasan)
  gallai_mechanism.py        Gallai derivado y verificado (Mx = diag(M) sobre F₂)
  twin_reduction.py          Prop C: Gallai mod 4 en blow-ups
  expansion_mod4.py          rama expansión mod 4 (3 privados + X independiente)
  expansion_bookkeeping.py   contabilidad de la rama de expansión (degradación polylog)
  nearclique_mod4.py         M_4 en casi-cliques (documenta los 5 sesgos eliminados)
  step1_M4_scale.py          cotas inferiores de M_4 hasta s=400 sin ILP
  longrun_M4_exact.py        M_4 exacto por ILP, corrida larga con guardado incremental
  bench_solvers.py           CBC vs HiGHS en el MIP de M_4
  certify_f24.py             búsqueda de testigo F=6 en n=24
  joint_witness.py           testigo conjunto: escape sobre triples independientes
  averaging_proof.py         identidad de promediado (Σ = 4·K₄)
  ramsey_closes.py           el conteo de K₄ vía R(4,t)=O(t³)
  tower_calculation.py       la cuenta de la torre 2-ádica y su umbral
  route5_pair_reduction.py   ruta 5: mod 4 = dos condiciones mod 2 sobre pares
  fk_core_m4.py              barrido fiel a núcleos FK (centro universal + cap 10/171)
  all_even_joint_attack.py   censo exhaustivo de hosts todo-par y borrado total
  joint_fourier.py           identidad Fourier conjunta + umbral entrópico 0.058616
  resultados_funsearch/      Todos los datos (JSON + logs)
```

## Uso rápido

```bash
pip install numpy pulp

cd codigo
python validate_solver.py          # valida el solver contra fuerza bruta
python solve_pipeline.py 17 6 3    # busca un grafo concreto con F(G)<=6
python verify_result.py resultados_funsearch/polished_n16.json   # verificación rigurosa
python redo_ladder.py              # escalera modular M_q verificada
python exact_Mq_structured.py      # M_q exacto a n grande, sin ILP

python test_all_claims.py          # ★ verifica TODAS las afirmaciones (16/16)
python gallai_mechanism.py         # deriva y verifica el Teorema de Gallai
python twin_reduction.py           # Prop C: Gallai mod 4 en blow-ups
python expansion_mod4.py           # rama expansión mod 4
python averaging_proof.py          # identidad de promediado (Σ = 4·K₄)
python ramsey_closes.py            # el conteo de K₄ vía R(4,t)=O(t³)
python tower_calculation.py        # la cuenta de la torre y su umbral
python all_even_joint_attack.py --max-n 7  # censo exhaustivo todo-par
python joint_fourier.py            # valida la identidad Fourier conjunta
```

---

## Lecciones metodológicas (por si le sirven a alguien)

1. **Para *minimizar* F(G), un fitness barato es el fitness equivocado.** La primera versión
   usaba una cota inferior heurística de F; el buscador aprendió a *engañar al heurístico*
   (reportaba F≈5 en grafos con F real 12) y terminó peor que el baseline aleatorio. Hay que
   usar el valor **exacto**.
2. **F(G) es entero con mesetas ⟹ hace falta un gradiente.** Minimizar además el *número* de
   subgrafos regulares de tamaño F convierte la meseta en descenso (`gap_closer.py`), y una
   fase de tunneling remata los últimos (`polish.py`). Produjo grafos con `F=5` en `n=16` y
   `F=6` en `n=17`; Dyson–McKay muestran que los mínimos son 4 y 5. El pipeline mejoró la
   búsqueda, pero quedó una unidad por encima del óptimo.
3. **Verificar siempre la solución que devuelve un ILP con límite de tiempo.** En el ILP de
   `M_q` la variable auxiliar `k_v` es entera; si el solver corta por tiempo y entrega la
   relajación, `k_v` pasa a ser continua y `deg = c + q·k_v` se satisface para *cualquier*
   grado. Por eso todo el código comprueba explícitamente la propiedad del conjunto devuelto
   (`is_q_modular`) antes de aceptarlo: así el valor es siempre una cota inferior válida.
4. **Los grafos simétricos son inútiles acá.** Los 256 circulantes de n=16 dan todos `F = 16`:
   un circulante es vértice-transitivo ⟹ regular ⟹ el grafo entero es un subgrafo regular.
5. **Un test puede estar sesgado de cinco maneras distintas antes de medir lo que se cree.** En
   el test de casi-cliques hubo que eliminar: complemento regular (volvía el host casi-regular),
   vértices de grado 0 (formaban un clique escondido), tope fijo que no escalaba con `s`,
   veredicto emitido antes de tiempo, y un heurístico de peeling **más débil que la cota trivial
   del clique** (reportaba `0.048s` donde el clique da `0.20s`). Regla que salió de ahí: toda
   cota inferior se reporta como el **máximo** con la cota trivial, así un fallo del buscador
   nunca se confunde con una señal.

6. **Para escalar, buscar fórmulas antes que más cómputo.** En familias estructuradas `M_q` se
   calcula exacto (`exact_Mq_structured.py`), lo que dio datos a `n = 53.248` — 2000× más
   grande que el alcance del ILP — y validó el diccionario del exponente.

## Limitaciones

- **No se resuelve la conjetura.** Falta controlar la rama de carácter Fourier grande en el
  primer ascenso `2→4`, y después demostrar uniformidad en `q`.
- **La suite computacional verifica identidades y modelos, no teoremas universales por sí sola.**
  Las afirmaciones matemáticas deben apoyarse en una demostración independiente del solver.
- El programa daría `f(n) ≥ n^{Θ(1/log log n)}`, no el `√n` del MD fuerte, y con **umbral
  asintótico enorme** (`q*/log n` recién pasa 1 cerca de `n ≈ 10³²⁰`).
- **Cuello de botella computacional: es el solver, no la CPU.** CBC hace `F(G)` exacto hasta
  `n ≈ 30` y no cierra el MIP de `M_4` más allá de `s ≈ 56`. Es un MIP con big-M: el árbol de
  búsqueda crece exponencialmente, así que **más núcleos no lo arreglan** (paralelizar un
  branch-and-bound da un factor constante, no cambia el régimen). Lo que sí mueve la aguja es
  cambiar de solver — HiGHS (libre, `pip install highspy`) o Gurobi. `bench_solvers.py` mide el
  head-to-head en el MIP concreto.

## Referencias

- **[Gallai]** El teorema de Gallai (partición en dos partes de grados pares); demostración en
  L. Lovász, *Combinatorial Problems and Exercises*, 2ª ed., AMS Chelsea, Problema 5.17.
- **[Caro]** Y. Caro. *On induced subgraphs with odd degrees.* Discrete Math. 132 (1994), 23–28.
- **[Scott]** A. D. Scott. *Large induced subgraphs with all degrees odd.* Combin. Probab. Comput.
  1 (1992), 335–349; y *On induced subgraphs with all degrees odd.* Graphs Combin. 17 (2001).
- **[DM]** P. W. Dyson, B. D. McKay. *Ramsey numbers for regular induced subgraphs.* (2026)
  [arXiv:2604.08215v2](https://arxiv.org/abs/2604.08215v2)
- **[AKS]** Alon, Krivelevich, Sudakov. *Large nearly regular induced subgraphs.* SIAM J.
  Discrete Math. 22 (2008). [arXiv:0710.2106](https://arxiv.org/abs/0710.2106)
- **[FK]** Ferber, Krivelevich. *Every graph contains a linearly sized induced subgraph with
  all degrees odd.* Adv. Math. (2021). [arXiv:2009.05495](https://arxiv.org/abs/2009.05495)
- **[FHK]** Ferber, Hardiman, Krivelevich. *On subgraphs with degrees of prescribed residues in
  the random graph.* RSA (2023). [arXiv:2107.06977](https://arxiv.org/abs/2107.06977)
- **[KSW]** Krivelevich, Sudakov, Wormald. *Regular induced subgraphs of a random graph.*
  [arXiv:0808.2023](https://arxiv.org/abs/0808.2023)
- **[KS]** Kwan, Sauermann. *Quadratic Littlewood–Offord / anticoncentración.*
  [arXiv:2312.13826](https://arxiv.org/abs/2312.13826)
- **[KSSS]** Kwan, Sah, Sauermann, Sawhney. *Anticoncentration in Ramsey graphs and a proof of
  the Erdős–McKay conjecture.* Forum of Math. Pi 11 (2023).
- **[RHdQ]** Ramos, Barros Hulak, de Queiroz. *Pair-Trace Absorption Certificates for Regular
  Induced Subgraphs.* (2026) [arXiv:2604.23882](https://arxiv.org/abs/2604.23882)
- Datos y muestras de `N_k,N_{≥k}`: Dyson–McKay y
  [erdosproblems.com/82](https://www.erdosproblems.com/82)
