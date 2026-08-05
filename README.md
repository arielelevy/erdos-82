# Erdős Problem #82 — cotas, reducciones y medición certificada

**El problema.** Sea `F(G) = max{|U| : G[U] es regular}` (mayor subgrafo *inducido* regular) y
`f(n) = min{F(G) : |V(G)| = n}`. Erdős, Fajtlowicz y Staton (~1980) conjeturaron
`f(n)/log n → ∞`. Abierto ~70 años. La cota inferior sigue siendo la trivial de Ramsey,
`f(n) ≥ ½log₂n`; la superior es `f(n) ≤ 4.257√n` (Dyson–McKay 2026). **Toda la dificultad está
en la cota inferior.**

Mapa de decisión vigente: **[`MAPA.md`](MAPA.md)**. Plan detallado: §15 de este archivo.

---

## Resultados concretos de este repositorio

**Hechos nuevos, medidos con `F` exacto y certificado**

| resultado | detalle |
|---|---|
| **★ la regularidad es UNA ecuación** | `G[S]` regular ⟺ `Q(S) := \|S\|·Σdeg_S² − (Σdeg_S)² = \|S\|²·Var(deg_S) = 0`, o sea **Cauchy–Schwarz apretado**. Luego `F(G)` = mayor submatriz principal de `A` con el vector de unos como autovector. **Verificado: 53.580 subconjuntos, 0 fallas, y `max{\|S\|:Q=0} = F` en 180/180 grafos.** `MAPA.md` §4sexies |
| **spread 1: `F = ⌊m/2⌋` exacto hasta `m=28`, y REFUTADO en 32 y 36** | mínimo certificado `= ⌊m/2⌋` en `m = 20, 24, 28` (75 instancias); refutado con infactibilidad certificada en `m=32` (`F ≤ 15 < 16`) y `m=36` (`F ≤ 17 < 18`). §15.5 |
| **el mecanismo del testigo** | todos tienen `\|S\| = m/2` y grado `d' = d/2` exacto: cada superviviente conserva **la mitad** de su vecindad. Reformula el objetivo como un problema de **grados prescriptos**, no de regularidad |
| **`F ≥ ⌊m/2⌋` es falso con 2 clases de grado** | `9¹³19¹³` en `m=26` da `F = 8 < 13`. El parámetro es el **tamaño del hueco**, no el número de clases |
| **las extremales conocidas SON casi regulares** | AKS `Δ/δ = 3.0`, Dyson–McKay `Δ/δ = 1.894`. Su heterogeneidad está en el perfil de probabilidades, no en los grados |
| **el funcional de Dyson–McKay, en forma cerrada** | `f(n) ≤ √(e·X(α))·√n` con `X(α) = 2(1−α)/((1−2α)√(α(1−α)))`; reproduce `9/163` y `4.2557` a cuatro cifras. Da el costo de angostar la ventana de grados |

**Reducciones probadas**

- **`F = M_{q*}` es una identidad**, no una cota (34.584 grafos, 0 fallas): el mayor regular tiene
  los grados iguales, luego es `q`-modular para todo `q`.
- **El techo de la ruta del cruce es `ρ(n) = F_mod(n)/f(n)`** y nada más. Medido `ρ(20) ≤ 1.40`,
  `ρ(26) ≤ 1.60`, contra `log₂n` de 4.3 y 4.7 — con `ρ = O(1)` la ruta es un retroceso neto. §15.2
- **Normalización libre**: por Alon–Krivelevich–Sudakov Teor 1.2 más `F(G) = F(Ḡ)`, **WLOG el
  grafo es casi regular y denso**, y la reducción es de tamaño **lineal**, así que **una ganancia
  constante se compone** hasta `f(n) ≥ n^δ`. §15.4
- **`N_{≥7} ≥ 31` se reduce a SAT sobre 29 variables** — sin ILP por candidato. `MAPA.md` §4quinquies

**Nueve ramas evaluadas (2026-08-05): 6 abiertas, 9 cerradas** — inventario con calidad en
[`MAPA.md`](MAPA.md) §5, detalle de cada una en §4sexies. ⚠ "Abierta" no es "prometedora": de las
seis sólo dos valen inversión real.

| rama | veredicto |
|---|---|
| 1. Cauchy–Schwarz: regularidad = una ecuación | **verificada**; convierte existencia combinatoria en optimización `min Var(deg_S) = 0` |
| 9. Motzkin–Straus / programa cuadrático estándar | ★ **la única que evade el Teorema 5.1**: la condición KKT sobre el soporte **es** la regularidad inducida, y la existencia sale de que el máximo se alcanza, no de un conteo. Límite: da conjuntos regulares **fraccionarios**, así que toda la dificultad queda en la integralidad |
| 5. Método del círculo / punto de silla | **CERRADA con razón**: el producto limpio cuenta los `S` donde **todo** `v ∈ V` tiene `r` vecinos en `S`; la autorreferencia rompe el producto, y el salvataje acota por el mayor código perfecto, que es vacío |
| 2. Método polinomial (Alon–Friedland–Kalai) | falla por **factor 2 exacto** en Chevalley–Warning: la autorreferencia vuelve las ecuaciones de grado 2 |
| ★ **el patrón** | las tres maquinarias — círculo, Chevalley–Warning, Fourier mod 4 — se detienen **en el mismo lugar**: el factor `x_v`. Por eso el análogo **no inducido** sí es teorema (la condición es lineal en las aristas) |
| 3. Weisfeiler–Leman / particiones equitativas | **MUERTA por medición**: refinamiento totalmente discreto (`k = m`) en los 6 minimizadores certificados |
| 6. Entrelazado espectral | débil: `λ₁ ∈ [10.1, 15.7]` contra `F ∈ [9,14]`, no restringe. Star complements sin probar |
| 7. Minar certificados duales de infactibilidad | sin hacer; ruta empírica a la cota **superior** |
| 8. Dualidad de los `n^{2/3}` (Bukh–Sudakov vs KSW) | sin cerrar; mismo exponente por el mismo conteo de fluctuaciones |
| — cuerdas, física, TDA, graphons, ergódica | descartadas: pasan al continuo, donde se pierde la integralidad de los grados |

**Negativos medidos, que cierran ramas**

- Las cotas de `C*` de julio (2.24–3.64) están **saturadas en el piso de Ramsey**: `F = max(ω,α)`
  exactamente en **21 de 22** testigos. No informan sobre crecimiento.
- **Mod 4 sola no restringe `F`**: 196 grafos con `M₂ = M₄ = n` exacto y `F` indistinguible de
  `max(ω,α)`.
- **Fourier L1 sobre `Z₄^V`**: criterio cierto y **vacío** (techo `0.097n` vértices).
- **Lift de Gallai `Z/2→Z/4`**: libertad `O(1)` contra déficit `≈ n/4`, plano hasta `n=1024`.
- **Dilución con 20 copias**: la familia de núcleos FK equivale al problema general.
- **Cambiar la distribución de Dyson–McKay no mejora su constante**: la uniforme minimiza `sup ρ`,
  que es lo único que entra. `MAPA.md` §4quater
- **13 herramientas clásicas** catalogadas con su razón de falla.

Ramas cerradas con su motivo: §15.6. Estado anterior completo: `historia/`.

<details>
<summary>Registro de la corrección de julio 2026 (trazabilidad)</summary>

La refutación del marco del cruce del 2026-07-30 estaba **sobregirada**. La identidad `F = M_{q*}`
es real, y la minimalidad de `k*` regala información: hay **dos** cotas,

```
(B1)  F = M_{2^{k*}} ≥ n/s(2^{k*})                  cumulativa, decrece con k*
(B2)  F = M_{2^{k*}} ≥ M_{2^{k*−1}}/C > 2^{k*−1}/C   un RATIO en el cruce, crece con k*
```

y la garantizada es `min_k max(B1,B2)`. Antes se evaluaba sólo (B1) en `q=n`. **(B2) pide una
hipótesis de cociente `M_{2q} ≥ M_q/C`, no una densidad absoluta**: la misma desigualdad en forma
absoluta da `O(1)` y en forma de cociente da `f ≥ √n/4`. El cruce afilado `F ≥ min(q,M_q)` sigue
siendo falso, pero el contraejemplo más filoso (14 vértices, `M₂=M₄=M₈=14=n`, `F=7`) falla por
exactamente un nivel de pérdida y **satisface** (B2).

Presupuesto corregido (verificado contra `F` por fuerza bruta, 63 grafos, 0 violaciones):
`log₂f ≥ (N − x − x²)/(1+x)` con `C = 2^x`, `N = log₂n`. El diccionario
`f ≥ n^{1/(1+log₂C)}` **no estaba refutado**. Dos afirmaciones del erratum eran falsas por usar la
fórmula sólo-cumulativa: pérdida polylog por nivel **sí** alcanza, y el umbral exacto es
`C ≤ 2^{√log₂n}`, cuya clase es cuasi-polinomial y no "cualquier sub-exponencial".

Registro: `documentos/refutacion_marco_cruce_2026-07-30.md`,
`documentos/extraccion_lema_2_5_FK.md`.

</details>

Autor: **Ariel Levy**. Experimento computacional y análisis realizados con asistencia de IA
(estilo Alexeev–Mixon 2025). La cota superior `f(n) ≤ √(163n/9)` de Dyson–McKay elimina el factor
logarítmico de la de Alon–Krivelevich–Sudakov. El plan de julio quedó en
[`documentos/estado_y_plan_2026-07-25.md`](documentos/estado_y_plan_2026-07-25.md), superado por §15.

---

## Desarrollo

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

Es decir: **#82 se reduce a acotar por abajo `M_q` hasta `q` grande** — pero ⚠ sólo en **forma de
cociente** (`M_{2q} ≥ M_q/C`); acotar `M_q` como densidad absoluta no alcanza (§4). Y además
`F = M_{q*}` es una **identidad**, no una cota: el mayor regular tiene los grados iguales, luego
es q-modular para todo `q`, luego `M_q ≥ F` siempre.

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
- ⚠ **En forma ABSOLUTA no implica nada sobre `f`** *(corregido 2026-07-31)*. La versión anterior
  de esta sección decía "implica `f(n) = Θ(√n)`" identificando `q*` con el cruce de la curva de
  cotas inferiores supuesta; son objetos distintos. `M_q ≥ c·n/q` aplicada al inducido sobre el
  testigo de `M_q` entrega el cociente sólo con pérdida `q/c`, o sea `O(1)`. Lo que sí implica
  `f ≥ √n/4` es la **forma de cociente** `M_{2q}(G) ≥ M_q(G)/C`, que es un enunciado **distinto**
  y sin ataque diseñado. La misma desigualdad en forma absoluta da `O(1)` y en forma de cociente
  da `√n`: toda la ruta depende de esa diferencia.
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

**El umbral NO es "sub-exponencial en q"** *(corregido 2026-07-31; la versión anterior de esta
sección usaba la fórmula sólo-cumulativa y clasificaba mal)*. La clase correcta es
**cuasi-polinomial**: `M_q ≥ n/q^β` con `β = o(√log n)`. En términos de pérdida por nivel
diádico el umbral exacto es

```
C ≤ 2^{√(log₂ n)}
```

Fallan `2^{(log n)^{0.9}}`, `n^{1/loglog n}` y `n^{0.1}`. Del lado bueno, **pérdida polylog por
nivel alcanza con margen enorme**: da `f ≥ n^{Θ(1/loglog n)} = 2^{Θ(log n/loglog n)}`. Y las
constantes van al revés de como se decía: `f = O(n^{2/3})` fuerza `C ≥ √2`, y `f = O(√n)` —que es
lo que da Dyson–McKay— **fuerza `C ≥ 2`**, así que la ruta no tiene holgura.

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
| cota `M₄(G)≥n/polylog(n)` | **Abierta**, y **ya no es el hueco activo**: mod 4 sola no restringe `F` (§15) |
| uniformidad `q→2q` en forma **absoluta** | **Abierta** e **insuficiente**: da `O(1)`, no `√n` |
| uniformidad `q→2q` en forma de **cociente** (`M_{2q} ≥ M_q/C`) | **Abierta**; es una de las dos piezas que faltan |
| gap del cruce `C*` acotado, vía `ρ(n)` | **Abierta**; es la otra pieza, y la medición está en curso (§15) |
| L1 de Fourier sobre `Z₄^V` | **Cerrada 2026-07-30**: el criterio es cierto y **vacío** |
| lift de Gallai `Z/2 → Z/4` dentro del coset | **Cerrada 2026-07-30**: libertad `O(1)` contra déficit `Θ(n)` |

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

### 11. El blanco exacto: soporte conjunto y borrado total — **RAMA CERRADA 2026-07-30**

> ⚠ Esta sección se conserva por trazabilidad. La rama de Fourier L1 sobre `Z₄^V` está
> **cerrada**: el criterio ponderado es cierto y **vacío** — su hipótesis es falsa para todo host
> todo-par de orden ≥ 7 y todo `z > 0` (`E ≥ 11.10` en n=7, `E ~ 1.41^n` en `z=1`), y el techo del
> criterio es `ρ·n ≤ 0.097` vértices sin importar cómo se elija `z`. El "Lema inverso de carácter
> grande" tiene hipótesis que cumple **todo** host, luego es equivalente al objetivo completo: la
> dicotomía tiene una sola rama. Y `Z₀` resulta ser exactamente el número de conjuntos
> independientes en todo host no completo testeado, así que ningún momento sobre `Z_r(z)` ve
> soportes grandes.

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

### 13. El camino por la ruta modular, y su techo

Con `C` = pérdida por nivel diádico, en **forma de cociente**:

```
f(n) >= n^{1/(1+log2 C)}
```

- `C = polylog(n)` implica `f(n) >= n^{Theta(1/log log n)}` implica **#82 resuelto** (aplasta `log n`)
- `C = n^eps` implica `f(n) >= O(1)` implica nada
- umbral exacto: `C <= 2^{sqrt(log2 n)}` (§5)

> **TEOREMA DEL ASCENSO (el objetivo de esta ruta):** para todo `q`,
> `M_{2q}(G) >= M_q(G) / polylog(n)`. Es un **cociente**, no una densidad.

| # | hito | estado |
|---|---|---|
| 1 | `M₄(G)≥n/polylog(n)` | **abierto**, y **no suficiente**: mod 4 sola no restringe `F` |
| 2 | rama Fourier: error normalizado `<1/2` | **probado** que produce salida lineal, pero la hipótesis **nunca se cumple** (§11) |
| 3 | rama estructural: carácter Fourier grande | **cerrada**: equivalente al objetivo completo |
| 4 | uniformidad `q→2q` en forma de cociente | **abierto**, sin ataque diseñado |
| 5 | gap del cruce `C*` acotado | **abierto**; su techo es `ρ(n)`, medido `≈ 1` (§15) |

⚠ **El techo de esta ruta entera es `ρ(n)`** (§15.2): con `β=1` la salida es `≤ A√(ρ·f)`, así que
`ρ = O(1)` la vuelve un retroceso neto. Por eso la prioridad pasó a la ruta de `MAPA.md` §4.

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

### 14. Próximos pasos — **reescrito 2026-08-04**

El plan de julio (cerrar `2→4` con `M₄ ≥ n/polylog(n)`) **ya no es la prioridad**: mod 4 sola no
restringe `F` en absoluto (medido: 196 grafos con todos los grados `≡ 0 mod 4`, luego
`M₂ = M₄ = n` exacto, y `F` queda indistinguible de `max(ω,α)`), y la pérdida mod-4 que la
escalera realmente necesita es cuasi-polinomialmente más débil que `|H|/polylog`. Bajar de
`2^{√log n}` a polylog es esfuerzo desperdiciado. El plan vigente está en §15.

<details>
<summary>Plan de julio 2026, conservado para trazabilidad (ya no vigente)</summary>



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

</details>

### 15. Plan vigente — 2026-08-04

#### 15.1 Lo que se corrigió hoy

**La medición de `C*` estaba saturada en el piso de Ramsey** (`witness_audit.py`, `ω` y `α`
exactos por ILP sobre los 22 mejores testigos guardados):

```
F == max(ω,α):  21 de 22 testigos      F/piso: min 1.00  mediana 1.00  max 1.38
```

En 21 de 22 el mayor inducido regular **es** una clique o un independiente. Las cotas
`C* ≥ n/F` registradas (2.24 … 3.64) son entonces `n/max(ω,α)` de los grafos hallados: la
"planitud de `C*` en 2.9–3.3" es la planitud del piso de Ramsey y **no dice nada** sobre el
crecimiento de `C*`.

Corolario que ya estaba en los datos sin cruzar: **`F ≥ ⌊m/2⌋` para dos clases de grado es
falso.** `qsweep_n26_q10` tiene grados `9¹³ 19¹³` y `F = 8 < 13`; también `n=32` (`10¹⁶ 22¹⁶`,
F=10) y `n=40` (`14²² 28¹⁸`, F=11). Lo que gobierna `g(2)` es el **tamaño del hueco**, no el
número de clases: con `spread ≤ 1` sí vale `F/n ≈ 0.5`.

#### 15.2 El techo de la ruta: `ρ(n)`

Sea `F_mod(n)` el mínimo de `F` sobre grafos con todos los grados en una clase residual mod `q`
diádico con `q ≥ F/2`. Para ellos `M_q = n` por construcción, luego `C* ≥ n/F_mod`. Como la cota
del cruce es decreciente en `C*`, con `β=1` y `F_mod = ρ·f`:

```
salida del cruce  ≤  A √(n · F_mod / n)  =  A √(ρ · f)
```

- `ρ = O(1)` ⟹ la ruta nunca prueba más que `O(√f)`, y exigiría `f = ω(log² n)`:
  **más fuerte que #82 y sobre una subclase**. Sería un retroceso neto.
- **La ruta es atajo genuino ⟺ `ρ ≫ log n`.**

Rigurosamente, usando `f` exacto de Dyson–McKay: **`ρ(20) ≤ 1.40`** y **`ρ(26) ≤ 1.60`**, contra
`log₂ n` de 4.3 y 4.7. Detalle y estado de rigor por rango de `n`:
[`documentos/reformulacion_rho_2026-08-04.md`](documentos/reformulacion_rho_2026-08-04.md).

#### 15.3 El contenido real de la restricción modular

No es "pocas clases de grado" (acotar el número de clases es circular). Es que el conjunto de
grados viva en una progresión aritmética de diferencia `q ≥ F/2`, o sea:

> **a lo sumo UN grado por debajo de `q ≈ F/2`, y todos los demás espaciados `≥ q`.**

Eso separa: escalas **geométricas** (que es lo que usan las construcciones extremales
heterogéneas) son compatibles mientras la escala más chica sea `≥ q`, pero la restricción
**prohíbe varias clases de grado bajo**. Ahí está todo el contenido, y es un enunciado
elemental y autocontenido:

> **(R)** Todo grafo cuyo conjunto de grados tenga a lo sumo un valor `< q` y el resto espaciado
> por múltiplos de `q ≥ F/2` cumple `F = ω(log² n)`.

**(R) + densidad modular en forma de cociente ⟹ #82.** Nótese que **no hace falta `F = Ω(m)`**
(lo que buscaba `(★)` con `g(k)` acotada): alcanza `ω(log² m)`. Es una relajación enorme.

#### 15.4 ★★★ La ruta con más valor esperado: normalización de AKS + bootstrap

Detalle completo en [`MAPA.md`](MAPA.md) §4. La pieza publicada es el **Teorema 1.2** de
Alon–Krivelevich–Sudakov 2008 (arXiv:0710.2106v2), no su Proposición 1.1:

```
Teor 1.2   densidad >= p  ==>  inducido (1+eps)-casi-regular en  (0.5 eps/6)^{144/(eps² ln(1/p))} · n
```

El tamaño es **LINEAL** en `n`, con `γ = γ(ε,p)` constante. Y la hipótesis de densidad es gratis:
`F(G) = F(Ḡ)` y uno de los dos tiene densidad `≥ ½`, así que se aplica con `p = ½` siempre.
Con `f` monótona (`F(G) ≥ F(G−v)`), si `f_{1+ε}(m) ≥ α·f(m)` entonces

```
f(n) ≥ α·f(γn)   ⟹   f(n) ≥ C · n^{log α / log(1/γ)}
```

> **Basta `α > 1`.** `γ` sólo afecta el exponente final, no su positividad. La ruta modular
> necesitaba `ρ ≫ log n` porque consume la cota de un saque; ésta necesita cualquier ganancia
> constante porque **compone**. Con Prop 1.1 (tamaño `n^{1−b/K}`) había una carrera entre
> constantes; **el Teorema 1.2 la elimina.**

Y como Dyson–McKay dan `f(m) ≤ 4.257√m`, alcanza una forma con constante explícita:

> **(BOOT′)** Todo grafo `(1+ε)`-casi-regular de orden `m` cumple `F(H) ≥ 4.26·√m`.

⚠ **Y no hay margen polilogarítmico** *(corregido 2026-08-05)*: la versión anterior de esta
sección decía que de la clase se espera `m^{2/3}`. **Falso.** Las dos construcciones extremales
conocidas ya son casi regulares — AKS `Δ/δ = 3.0`, Dyson–McKay `Δ/δ = 1.894` — porque su
heterogeneidad está en el perfil de **probabilidades**, no en los **grados**. Luego `(BOOT′)` es
falsa para `ε ≥ 0.9`, y lo que queda vivo es la **ventana estrecha** `c = 1+ε` con `ε` chico.

El funcional de Dyson–McKay reingenierizado (`dm_window_tradeoff.py`, verificado: reproduce
`9/163` y `4.2557` a cuatro cifras) da el costo de angostar la ventana en forma cerrada:

```
 r = Δ/δ    A(r)   costo A(r)/A(1.894)        δ del bootstrap
  1.894    4.255        1.00                        —
  1.200    5.995        1.41                     1.6e-05
  1.100    7.925        1.86                     6.2e-06
  1.010   23.491        5.52                        —
```

`A(r) → ∞` cuando `r → 1`. El costo es la forma exacta de `α`, y el exponente resultante
`δ = log α/log(1/γ)` es minúsculo pero **positivo**. `A(r)` es cota **superior** de `f_r`, así que
esto es evidencia sobre la única familia conocida, no demostración.

**Medición con su control** (`alpha_audit.py`, `c = 2.5`): `α̂` = 1.00 (n=16), 1.00 (20), 1.00 (24),
1.30 (28), 1.23 (32) — pero en `n=20` y `n=32` el minimizador **libre** tiene `Δ/δ` = 2.00 y 1.82,
o sea **vive en la clase**, lo que **prueba `α(n) = 1`** ahí y marca las lecturas > 1 como fallo de
búsqueda del lado restringido. **A `n ≤ 32`, `α ≈ 1`.** Es evidencia débil (es el rango donde las
tres escalas coinciden) y `α̂` no es cota de `α` en ninguna dirección, pero no ayuda a la ruta.

La pregunta equivalente y limpia: **¿existe una construcción casi regular con `F = O(√m)`?** Las
conocidas (Bollobás–AKS, Dyson–McKay) son heterogéneas. Si no existe, `α` crece y la ruta cierra
con holgura; si existe, hay que ganar la carrera de constantes.

Rama descartada en el camino *(2026-08-04)*: la dicotomía "jumbled ⟹ segundo momento tipo
Krivelevich–Sudakov–Wormald ⟹ `F ≈ m^{2/3}`". El argumento de KSW usa **independencia de aristas**
y concentración binomial, no pseudoaleatoriedad; no existe "jumbled ⟹ `F` grande".

#### 15.5 Spread 1: la exactitud de `⌊m/2⌋` hasta `m=28`, y su refutación en 32 y 36

`F` exacto **certificado**, barriendo `d` hasta el tope de la reducción por complemento
(`d+1 ≤ (m−1)/2`, o sea incluyendo el régimen denso):

```
m=20 → min F = 10 = ⌊m/2⌋     m=24 → 12 = ⌊m/2⌋     m=28 → 14 = ⌊m/2⌋
       en m=28:  m^{2/3} = 9.2   y   2log₂m = 9.6   — muy por debajo de 14
```

Y los testigos tienen todos la misma forma: `|S| = m/2` con grado `d' = d/2` **exacto**, o sea que
cada superviviente conserva la mitad de su vecindad. La condición equivalente no habla de
regularidad:

> **(H)** Todo grafo tiene `S` con `|S| ≥ m/2` y `deg_S(v) = ⌊deg(v)/2⌋` para todo `v ∈ S`.

Es un problema de **grados prescriptos** — la familia de Gallai y Ferber–Krivelevich, apuntada a un
objetivo nuevo. ⚠ No puede ser local: el testigo borra la mitad de la vecindad de cada superviviente
(`t/d = 0.50` en los tres casos).

> ### ⚠ Y las dos afirmaciones de arriba están **REFUTADAS** (mismo día, con certificado)
>
> La exactitud de `⌊m/2⌋` en `m = 20, 24, 28` era un fenómeno de orden chico. Se rompe en 32:
>
> - **`F ≥ ⌊m/2⌋` es falso.** En un spread-1 de orden 32 con grados `{14,15}` **no existe** inducido
>   regular de orden `≥ 16` (infactibilidad certificada en todo grado), luego `F ≤ 15`. Igual en
>   orden 36 con grados `{14,15}`: nada de orden `≥ 18`, luego `F ≤ 17`.
> - **(H) es falsa en el sentido fuerte.** En un spread-1 de orden 32 el mayor `S` con
>   `deg_S(v) = 7` es **vacío** (ILP óptimo certificado), mientras tres instancias hermanas del mismo
>   orden admiten `|S| = 16, 16, 18`.
>
> Lo que **sobrevive** es la serie que decide `(BOOT′)`: ver 15.5bis. Ojo que el cociente correcto
> es `F/m^{2/3}` y no `F/√m` — a `m ≤ 113` el objetivo `4.26√m` está **por encima** de `0.4m`, así
> que en el rango computable la comparación con `√m` es estructuralmente imposible.

Código: `spread1_certified.py`, `spread1_mechanism.py`, `half_witness_scan.py`, `refute_half.py`,
`half_degree_set.py`, `spread1_scaling.py`.

#### 15.5bis Orden de trabajo — **reescrito al cierre del 2026-08-05**

Los tres puntos 1–3 de la versión anterior **ya se ejecutaron** y dieron: `ρ ≈ 1` (ruta del cruce
enterrada), el perfil de grados de Dyson–McKay **es casi regular** (`Δ/δ = 1.894`, así que la
heterogeneidad no está en los grados), y la escala pseudoaleatoria confirmó `F_lb ≈ n^{2/3}`. El
punto 5 (`N_{≥7} ≥ 31`) resultó ser el método propio de DM y necesita ≫10⁸ testigos.

**El único blanco con margen medido** es `(BOOT′)`: `F ≥ 4.26√m` en la ventana estrecha. La serie
que lo decide, con `F` exacto certificado hasta `m=28` y cotas inferiores verificadas arriba:

```
m              20    24    28    32*   36*   48*      (* = cota inferior verificada, no exacto)
min sobre d    10    12    14    14    14    18
F/m           0.50  0.50  0.50  0.44  0.39  0.375     ← baja despacio
F/√m          2.24  2.45  2.65  2.47  2.33  2.60      ← NO informa (ver abajo)
F/m^{2/3}     1.36  1.44  1.53  1.50  1.46  1.36      ← PLANO: la serie que importa
```

⚠ **Dos advertencias de dirección, las dos aprendidas por error propio.** (i) Hay que tomar el
**mínimo sobre `d`**, no un caso favorable: `(BOOT′)` pide la cota en **todo** grafo de la clase, y
una muestra con `d=11` daba 3.03 mientras el régimen denso (`d=16,22`) da 2.60. (ii) `F/√m` no es el
cociente correcto en este rango: a `m ≤ 113` el objetivo `4.26√m` **excede** `0.4m`, así que la
comparación es imposible estructuralmente. **El invariante es `F/m^{2/3}`**, plano en 1.36–1.53, o
sea `F ≈ 1.4·m^{2/3}` — exactamente la escala de Krivelevich–Sudakov–Wormald. Con eso `(BOOT′)` se
cumple recién a partir de `m ≈ 790` (`1.4·m^{1/6} > 4.26`): lejos de lo computable, pero con el signo
correcto.

1. **Cerrar la serie `F/√m`** hasta `m = 128` *(en curso, `spread1_scaling.py`)*. Si sigue
   creciendo, `(BOOT′)` pasa a plausible con margen medido; si se aplana en `~4.26`, la ruta muere.
2. **El paso de redondeo de la Rama 9**: toda la dificultad quedó localizada en redondear un
   autovector local no negativo del programa cuadrático estándar a uno 0/1. `MAPA.md` §4sexies.
3. **Minar los certificados duales** de las refutaciones certificadas — ruta empírica a la cota
   **superior**, que es el lado donde el progreso es posible.
4. **La constante de Dyson–McKay** vía el cubrimiento de su Lema 2.3, el único paso de su prueba
   con holgura (cambiar la distribución está descartado: la uniforme minimiza `sup ρ`).

#### 15.6 Ramas cerradas — no volver a abrirlas

| rama | por qué está cerrada |
|---|---|
| L1 de Fourier sobre `Z₄^V` | criterio cierto y **vacío**: hipótesis falsa para todo host todo-par de orden ≥7, techo `ρn ≤ 0.097` vértices |
| lift de Gallai `Z/2 → Z/4` dentro del coset | `corank(A+D)` mediana 2, plano hasta n=1024; libertad `O(1)` contra déficit `≈ n/4` |
| rama FK / certificado de núcleo fijo | la dilución con 20 copias (auditada `CORRECT`, 116 instancias) la vuelve equivalente al problema general |
| maximizar `M_q` como densidad; bajar la pérdida mod 4 a polylog | mod 4 sola no restringe `F`; el umbral real es `2^{√log n}`, no polylog |
| minimizar `F` a `n ≤ 22` para separar escalas | mide Ramsey, no modularidad: `log₂n`, `n^{2/3}` y `0.3n` coinciden ahí |
| grafos simétricos / circulantes | vértice-transitivo ⟹ regular ⟹ `F = n` |
| `(★)` con `g(k)` acotada como objetivo | más fuerte de lo necesario; el objetivo correcto es `ω(log² m)`, y `F ≥ ⌊m/2⌋` para `k=2` es falso |
| "jumbled ⟹ `F` grande" vía KSW | KSW usa independencia de aristas y concentración binomial, no jumbledness |
| refinamiento entero de AKS (`c = 1+1/δ` para forzar regularidad exacta) | colapsa a `√log n / log m`, peor que Ramsey (§5.2 de la nota). **La normalización de §15.4 no hace esto**: usa `c` constante grande y no toca la regularidad exacta |

## Estructura del repositorio

```
MAPA.md                    ★ mapa de decisión VIGENTE: logrado / vigente / cerrado /
                             retomable / futuro. Leerlo al empezar.
CLAUDE.md                  contexto operativo corto (se lee en cada sesión)
historia/                  estados anteriores completos; no se cargan en contexto

documentos/
  reformulacion_rho_2026-08-04.md  ★ el techo de la ruta del cruce: ρ(n) = F_mod/f
  refutacion_marco_cruce_2026-07-30.md  refutación de julio y su retractación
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

  ── 2026-07-30 en adelante: el invariante del cruce y su medición ──
  verify_crossover_identity.py  F = M_{q*} verificado en 34.584 grafos, 0 fallas
  exact_F_fast.py            ★ F exacto CERTIFICADO por factibilidad con umbral (Σx ≥ k):
                               testigo ⟹ cota inferior, Infeasible ⟹ F_d < k probado
  cstar_search.py            minimiza F en la familia modular (--q) y de spread acotado
                               (--spread t); rechazo por factibilidad, 65× medido
  rho_measure.py             ★ ρ y α: minimiza F con el MISMO recocido en modos
                               libre / modular / casi_regular, para que el piso de Ramsey
                               se cancele en el cociente
  witness_audit.py           ★ ω y α exactos sobre los testigos guardados: detecta
                               saturación en el piso de Ramsey (21/22)
  scale_separation.py        cotas inferiores de F en la familia modular pseudoaleatoria
                               hasta n=224, por la dirección barata del solver
  two_degree_witness.py      perfil de F en grafos con dos clases de grado
  wq_first_moment.py         primer momento de W_q; calibrado contra exactos hasta m=7
  min_m4_exact.py            mínimo de M₄ exacto (n=6,7 exhaustivo)
  gallai_lift_corank.py, gallai_lift_scaling.py   corank(A+D) y déficit de acarreo
  quad_rank_spectrum.py, quad_rank_dichotomy.py   rango de la forma cuadrática de acarreo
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

# el invariante del cruce y su medición (2026-07-30 en adelante)
python verify_crossover_identity.py         # F = M_{q*} en 34.584 grafos
python witness_audit.py                     # ★ ω, α exactos: detecta saturación de Ramsey
python cstar_search.py --n 32 --q 16        # minimiza F en la familia modular
python cstar_search.py --n 32 --spread 2    # minimiza F con Delta-delta <= 2
python rho_measure.py --n 20 --modo libre --pasos 2000
python rho_measure.py --n 20 --modo modular --q 8 --pasos 2000
python rho_measure.py --n 20 --modo casi_regular --c 2.5 --pasos 2000   # ★ mide alpha
python scale_separation.py --ns 40,56,80    # cotas inferiores de F hasta n grande
```

⚠ Las corridas de minimización son largas: lanzarlas **desacopladas** con logs y guardado
incremental, nunca en una llamada interactiva.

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

- **No se resuelve la conjetura.** Por la ruta modular faltan **dos** piezas: acotar el gap del
  cruce `C*` y la densidad modular en **forma de cociente** (de la segunda no hay ataque
  diseñado), y el **techo** de esa ruta es `ρ(n)`, medido `≈ 1` donde hace falta `≫ log n`. Por la
  ruta de `MAPA.md` §4 falta la ganancia constante `α > 1 + O(1/c)`.
- **Las cotas inferiores de `C*` de julio no informan**: están saturadas en el piso de Ramsey
  (`F = max(ω,α)` en 21 de 22 testigos).
- A `n ≤ 64` las escalas `2log₂n`, `n^{2/3}` y `0.3n` coinciden numéricamente: **ninguna búsqueda
  en ese rango separa `Θ(n)` de `Θ(log n)`**. Toda conclusión de crecimiento sacada de ahí es
  inválida.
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
