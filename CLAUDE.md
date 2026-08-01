# CLAUDE.md — Contexto del proyecto Erdős #82

> Este archivo lo lee Claude Code al inicio de cada sesión. Mantenerlo actualizado.
> Detalle técnico completo: `documentos/writeup_crossover_attack_EN.md` (el entregable) y
> `documentos/idea_crossover_modular.md` (desarrollo en español).
> Repo: **https://github.com/arielelevy/erdos-82** (privado).

---

## Quién soy

Ariel Levy, Senior AI Developer y Enterprise Architect, en Posadas, Argentina (UTC-3). Trabajo
remoto. 20+ años en BI y enterprise architecture, certificaciones Microsoft Data Analyst y
Fabric Analytics Engineer. En paralelo: SmartBI, nuevos clientes, y un libro sobre IA
generativa en español.

Comunico en español para contexto personal, español/inglés para lo técnico.

## Qué es este proyecto

**Erdős Problem #82** (Erdős–Fajtlowicz–Staton, ~1980): probar que `f(n)/log n → ∞`, donde
`f(n)` es el mayor entero tal que todo grafo de n vértices contiene un subgrafo regular
inducido en al menos `f(n)` vértices. Abierto desde hace ~70 años; la cota inferior sigue
siendo la trivial de Ramsey.

**Esto va por el logro.** No es un pasatiempo: es un ataque serio y sostenido, con el objetivo
de contribuir matemática real y, si se puede, resolverlo. Claude es mi socio matemático en esto.

**Numeración**: es **#82**. (En una sesión inicial usé "#81" por error; #81 es otro problema.)

---

## Estado actual — lo logrado

### 1. Valores pequeños, corregidos con Dyson–McKay 2026
Dyson–McKay prueban `N_{≥5}=17`, `N_{≥6}≥21`, `N_{≥7}≥30`. Como
`f(n)=max{k:n≥N_{≥k}}`, se sigue `f(16)=4`, `f(17)=...=f(20)=5` y `5≤f(n)≤6` para
`21≤n≤29`. Los grafos locales con `F(G)=6` en `n=21,22,23` sólo son testigos de cota
superior. Nunca inferir un valor exacto de `f(n)` únicamente desde un valor de `F(G)`.

**Referencia exacta (verificada 2026-07-31 en el PDF, no en resúmenes automáticos)**:
Dyson & McKay, *Ramsey numbers for regular induced subgraphs*, arXiv:2604.08215v2, 9 may 2026.
`R_{≥k}(n)` = grafos de orden n sin inducido regular de orden ≥ k; `N_{≥k} = min{n : R_{≥k}(n)=∅}`;
`f(n) = max{k : n ≥ N_{≥k}} = min_G F(G)`. Sus preguntas son Q1 `f(n)/log n → ∞?` y
Q2 `f(n) − t(n) → ∞?`, ambas abiertas.
- **Teorema 1.1: `N_{≥k} ≥ (9/163)k²`** para k grande. Le saca el log a Alon–Krivelevich–Sudakov
  (`Ω(k²/log^{3/2}k)`), que mejoraba `k^{2−o(1)}` de Bollobás. **⟹ `f(n) ≤ √(163n/9) = 4.26√n`**,
  cota superior limpia con constante explícita; supera el `f(n) < n^{1/2+ε}` no publicado de
  Bollobás. Metida en el presupuesto de §4 **fuerza `C ≥ 2`**, y `C=2` da exactamente `Θ(√n)`:
  la ruta del cruce, si funciona, no tiene holgura. Nadie puede probar `C ≤ 1.9` uniforme.
- **Teorema 1.2**: `N₅ = 21`, `N_{≥5} = 17`, `N₆ ≥ 28`, `N_{≥6} ≥ 21`, `N₇ ≥ 71`, `N_{≥7} ≥ 30`.
- Las construcciones extremales son **no constructivas, vía grafo aleatorio heterogéneo**; DM
  dicen que no conocen cotas casi cuadráticas constructivas.
  ⚠ **NO usar el argumento "heterogéneo = grados desparramados, luego las extremales no viven en
  el régimen de C*"**: es circular. La cota `k ≤ 1 + 2(n−1)/F` sobre el número de clases de grado
  sale de `(k−1)q ≤ n−1` con `q ≥ F/2`, y sólo acota `k` si `F` ya es lineal — que es la
  conclusión buscada. Si `F = O(√n)`, `q` puede ser chico y `k` llega a `~n/F`.
  Lo que **sí** vale (Erdős–Gallai, con k = tamaño de la clase alta b, a = n−b):
  `b(d+q) ≤ b(b−1) + a·min(d,b)`. O sea que clases de grado muy separadas fuerzan que **la clase
  alta sea chica**; constriñe los tamaños de clase, no el número de clases. Por eso las secuencias
  tipo `{1,11,21,31}` en n=32 no son gráficas: ocho universales fuerzan grado ≥ 8 en todos.
- En G(n,½) el tamaño típico del mayor inducido regular es `Θ(n^{2/3})`.

⚠ La página de UCSD (`erdos/newproblems/RegularInducedSubgraphs.html`) es el registro **pre-2026**
y contradice a DM en dos valores: da `f(16)=5` y `f(17)=6` (comunicación personal vieja de McKay),
contra `f(16)=4` y `f(17)=5`. Coincide en n=5,7, así que la convención es la misma y la
discrepancia es real. **Prevalece DM 2026**, que es el cómputo exhaustivo de McKay mismo.

**Bukh–Sudakov NO obstruye la ruta** (chequeado 2026-07-31): Bukh–Sudakov dan que todo grafo
C-Ramsey tiene un inducido con `Ω(N^{1/2})` grados **distintos**, mejorado a `Ω(N^{2/3})` y
ajustado por Jenssen–Keevash–Long–Yepremyan (arXiv:1910.01361), más "`N > (k−1)(n−1)` ⟹ homogéneo
de orden n **o** inducido con k grados distintos". Todos hablan de **muchos** grados distintos; que
un inducido tenga muchos no dice nada sobre que otro tenga uno solo. Conviven.

### 2. El marco del cruce modular: la refutación estaba SOBREGIRADA (revisado 2026-07-31)
`M_q(G)` = mayor subgrafo inducido con todos los grados ≡ mismo valor mod q.
- **Criterio terminal** (demostrado, SOBREVIVE): U q-modular con |U| ≤ q ⟹ G[U] regular.
  Extendido a mano hasta |U| ≤ q+3.
- **`F = M_{q*}` es una IDENTIDAD**, sí: el mayor regular tiene grados iguales, luego es
  q-modular para TODO q, luego `M_q ≥ F` siempre; entonces `q* ≥ F` y `M_{q*} = F` exacto.
  Verificado en 34.584 grafos, 0 fallas (`verify_crossover_identity.py`).
- ⚠ **Pero la identidad NO es vacía, y decir "acotar M_q no dice nada de F" es falso.** La
  minimalidad de `k*` regala información: `M_{2^{k*−1}} > 2^{k*−1}`. Hay **dos** cotas:

      (B1)  F = M_{2^{k*}} ≥ n/s(2^{k*})                    cumulativa, decrece con k*
      (B2)  F = M_{2^{k*}} ≥ M_{2^{k*−1}}/C > 2^{k*−1}/C    un RATIO en el cruce, crece con k*

  La cota garantizada es `min_k max(B1,B2)`, alcanzada en el cruce. Antes se evaluaba sólo (B1)
  en q=n y de ahí salía "no se sigue nada". **(B2) es la mitad que faltaba.**
- **La distinción que lo decide todo**: (B2) pide una hipótesis de **cociente**
  `M_{2q}(G) ≥ M_q(G)/C`, no una densidad absoluta. MD absoluta, aplicada al inducido sobre el
  testigo de `M_q`, da el cociente sólo con pérdida `q/c`, o sea (B2) = O(1). Con C=2:
  `M_{2^k} ≥ n/2^k` fuerza `2^{k*} ≥ √n`, y (B2) da `F > √n/4`. **La misma desigualdad en forma
  absoluta da O(1) y en forma de cociente da √n.**
- **El cruce afilado `F ≥ min(q,M_q)` sigue siendo FALSO**, pero falla por *exactamente* un
  nivel de pérdida: el contraejemplo n=14, grados 4¹²12², `M₂=M₄=M₈=14=n`, `F=7` falla la forma
  sin pérdida por el factor C=2 en el nivel 8→16, y **satisface** la forma con pérdida (B2).
- `M_q` es monótona **sólo** cuando q|q'. No en general: ese mismo grafo tiene M₇=7, M₈=14.
  En la escalera diádica sí es monótona: `M_{2^k}` es no creciente en k (0 fallas, exhaustivo
  n ≤ 6 = 33.792 grafos). Y `M_q = F` para todo `q ≥ n`: el tope de la escalera *es* el teorema.
- Registro previo (ahora parcialmente corregido):
  `documentos/refutacion_marco_cruce_2026-07-30.md`.

### 3. La base ES un teorema
**Gallai** da una partición en dos partes que inducen grados pares, luego `M₂(G)≥n/2`.
Ferber–Krivelevich 2021 prueba el enunciado impar y aporta la arquitectura de dicotomía.
Siguen siendo teoremas; lo que cayó es su utilidad *vía el cruce*.

### 4. Conjetura de Densidad Modular (MD) y el presupuesto, CORREGIDO (2026-07-31)
`M_q(G) ≥ c·n/q` para todo G y todo q. Su caso q=2 es Gallai con c=1. En forma **absoluta** no
implica nada de F (§2); en forma de **cociente** implica `f ≥ √n/4`.

**Presupuesto en forma cerrada** (pérdida uniforme por nivel `C = 2^x`, `N = log₂ n`):

    log₂ f ≥ (N − x − x²)/(1+x)          no vacío ⟺ x < √N − ½

Verificado contra F por fuerza bruta en 63 grafos (n=12,14,16) usando la peor pérdida por nivel
de cada instancia: 0 violaciones, `max(pred/F) = 0.704`. Casos: x=0 → f≥n; x=½ (C=√2) → n^{2/3};
x=1 (C=2) → √n/2. **Ésta es la fórmula del "diccionario" `f ≥ n^{1/(1+log₂C)}`, que NO estaba
refutada** — es el caso atado de `f ≥ Θ(n^{1/(1+β)}·C*^{−β/(1+β)})`.

⚠ Dos afirmaciones previas eran **falsas**, ambas por usar la fórmula sólo-cumulativa `n^{1−log₂C}`:
- ~~"pérdida polylog por nivel es inservible"~~ → **polylog ALCANZA**, con margen enorme:
  da `f ≥ n^{1/(1+A log₂log₂ n)} = 2^{Θ(log n/loglog n)}`, muy por encima de log n.
- ~~"cualquier decaimiento sub-exponencial en q alcanza"~~ → **falso**. Clase correcta:
  cuasi-polinomial, `M_q ≥ n/q^β` con `β = o(√log n)`. Umbral exacto por nivel: `C ≤ 2^{√(log₂n)}`.
  Fallan `2^{(log n)^{0.9}}`, `n^{1/loglog n}`, `n^{0.1}`.
- Constantes **invertidas**: `O(n^{2/3})` fuerza `C ≥ √2`; `O(√n)` forzaría `C ≥ 2`.
- Piso libre: `max(ω,α) ≥ ½log₂ n`, no log₂ n. Y es frecuentemente **ajustado**:
  `F = max(ω,α)` en 42.0% de los grafos de orden 6 (exhaustivo), 73.5% (n=7), 67.3% (n=8).

**Mod 4 sola no vale nada — medido.** 98 grafos en n=14 y 98 en n=16 con todos los grados ≡ 0
mod 4, luego `M₂ = M₄ = n` exacto (teorema mod 4 perfecto, pérdida 1 en dos niveles): `F` mínimo
6, mediana 7–8, contra `max(ω,α) = 5,6`. En el minimizador de n=16 el perfil es `M₄=16, M₈=6=F`:
**toda la pérdida se paga en el nivel del cruce, que mod 4 nunca toca.** Y la pérdida mod-4 que
la escalera realmente necesita es `M₄(H) ≥ |H|/2^{(1−ε)√(log₂n)}`, cuasi-polinomialmente más
débil que `|H|/polylog`. Bajar de `2^{√log n}` a polylog es esfuerzo desperdiciado.

**★ El invariante nuevo: el gap del cruce.**

    C*(n) = max_G max{ M_q(G)/F(G) : q diádico, q ≥ F(G)/2 }
    f(n) ≥ Θ( n^{1/(1+β)} · C*^{−β/(1+β)} ),   y para β=1:  f(n) ≥ Θ( √(n/C*) )

Es la extensión con pérdida del criterio terminal más allá de su ruptura en 1.75q — enunciado
**local** sobre un conjunto modular, no un teorema de densidad. Con β=1, `C* = o(n/log²n)` ya
resuelve #82; `C* = polylog` da `f ≥ √n/polylog`. Ahí se concentra toda la dificultad.

### ★ Reformulación elemental de C*, y los datos que la sostienen

Si `U` es `q`-modular con `|U| = m > q`, los grados de `G[U]` viven en `[0, m−1]` y son todos
`≡ r mod q`, luego hay a lo sumo `⌈m/q⌉` grados distintos. Acotar `C*` es exactamente:

> **(★)** Un grafo `H` de orden `m` cuyo **conjunto de grados tiene tamaño `k`** cumple
> `F(H) ≥ m/g(k)`.

El criterio terminal es el caso `k=1`, con `g(1)=1`. Es autocontenido y no necesita nada del
andamiaje modular. **⚠ No re-derivar la cota `k ≤ 1+2/c` sobre el número de clases: es circular
(ver §1).** Dos regímenes, medidos por separado, ambos con `F` exacto y certificado:

**Hueco chico** (`spread = Δ−δ ≤ t`, o sea `≤ t+1` clases pegadas) — `bounded_spread_F.py`:

```
min F/n     t=1     t=2     t=3     t=4        piso libre en el rango: 3–5
n=10       0.500   0.400   0.400   0.400
n=12       0.500   0.417   0.417   0.333
n=14       0.429   0.429   0.429   0.429
n=16       0.500   0.500   0.438   0.375
n=18       0.500   0.444   0.444   0.444
```

`F/n ∈ [0.333, 0.500]`, **plano en n**, y muy por encima del piso de Ramsey (F de 4–9 contra
piso 3–5, o sea la señal NO está saturada — a diferencia de la minimización de `M₄`, §4ter).
Para `t=1` da casi exactamente `0.5`.

**Hueco grande** (`q ≥ F/2`, el régimen que `C*` necesita) — `cstar_search.py`, cotas inferiores
de `C* = n/F` certificadas, con `q ≥ F/2` verificado en cada una:

```
n=20 → 2.86    n=26 → 2.36    n=32 → 2.46    n=40 → 3.33    n=48 → 3.00
```

Sin crecimiento polinomial: de n=20 a n=48 la cota va de 2.86 a 3.00 mientras `log₂n` va de 4.3
a 5.6 y `n^{0.2}` habría crecido un factor 1.19. **Los dos regímenes dan el mismo orden
(`F/n ≈ 0.3–0.5`)**, lo cual sostiene `g(k)` acotada.

⚠ Límites de esta evidencia: son **cotas inferiores** de recocidos flojos, y a `n ≤ 48` con
`F/n ≈ 0.4` no se distingue `c_k` constante de `c_k → 0` lento. Subir `n` es lo que falta, y es
posible con el ILP certificado (`--spread t` y `--q q` en `cstar_search.py`, `IlpF` exige
optimalidad en todos los grados y **descarta** el candidato si algún grado corta por tiempo).

### 4bis. ★ El objetivo nuevo: W_q, testigo chico
El criterio terminal consume sólo conjuntos de tamaño ≤ q+3 (rompe cerca de 1.75q), así que
**maximizar |U| es contraproducente**. El funcional correcto es acotado:

    W_q(G) = max{|U| : U q-modular, |U| ≤ q+3},     F(G) ≥ min(W_q, q+1)

**#82 ⟺ `W_q = ω(log n)` para un solo q = ω(log n).** Es equivalente, no más débil — pero es
mejor terreno: el primer momento es abundante (`(n/q²)^q ≫ 1` para m~q~polylog, contra el
umbral apretado `e·n/q` de los de tamaño lineal), y **la barrera de dilución de las 21 copias
no transfiere** (escala el funcional de tamaño lineal M₄ por 21; sobre W_q no dice nada).
Problema de testigo chico, no de densidad.

### 4ter. ✔ Primera medición de W_q hecha (2026-07-31): el terreno es bueno

En la ventana terminal `|U| ≤ q` los grados inducidos viven en `[0, m−1] ⊆ [0, q−1]`, así que
"todos ≡ igual mod q" fuerza grados **iguales**: ahí `W_q` cuenta subgrafos inducidos
**regulares** de tamaño `≤ q`. Medido `P(G(m,½) regular)` partido por grado, exacto hasta m=7
por enumeración de los `2^C(m,2)` y Monte Carlo arriba (`wq_first_moment.py`):

- Los degenerados (d=0 independiente, d=m−1 clique) dominan **sólo hasta m ≤ 5**. Cociente
  no-degenerado/degenerado: 0 (m=3), 6 (m=5), 85 (m=6), **465** (m=7), ~2.3e4 (m=8). Crece como
  `2^{C(m,2)}·m^{-m/2}`; en el borde de Ramsey `m = 2log₂n` vale **10^199** a n=10⁶.
- Luego `Z₀ = #independientes` (§ Fourier) y `min M₄ = max(ω,α)+O(1)` eran **artefactos de m ≤ 5**,
  no evidencia de dominación degenerada. A m ≤ 5 un independiente es casi la única forma de ser
  regular. La pregunta del paso 1 queda contestada: **no**.
- El primer momento es **fiel**: `√m·(2/πm)^{m/2}` calibra contra los exactos dentro de 0.56–1.48
  y su umbral `E=1` cae en `m* ~ n^{2/3}`, reproduciendo la verdad de KSSS para aleatorios.
  `log₁₀E` = 27 (n=10³), 157 (10⁶), 400 (10⁹) en la ventana polylog.

**Consecuencia**: no hay obstrucción de conteo al testigo chico. Todo clique y todo independiente
ya es regular, así que **el enemigo tiene que ser un grafo de Ramsey** (`ω, α = O(log n)`), y #82
se reduce a: ¿todo grafo C-Ramsey tiene un inducido regular de tamaño `ω(log n)`? Chequear antes
de invertir: la literatura tipo **Bukh–Sudakov** fuerza inducidos con *muchos grados distintos* en
grafos de Ramsey, que corta en contra; hay que ver si obstruye o sólo convive.

**Techo computacional (transfiere a cualquier funcional)**: en todo el rango accesible
`min M₄ = max(ω,α) + O(1)` — exactamente +0 en los exhaustivos (n=6: 32.768 grafos, min 3;
n=7: 2.097.152, min 4) y +1 en recocido (n=14→6, 16→6, 18→7, 20→8, `M₄` exacto sin ILP).
A `n ≤ 22` estas búsquedas miden Ramsey, no modularidad: **ninguna separa Θ(n) de Θ(log n)**.
No repetir búsquedas de minimización a esa escala. Código: `min_m4_exact.py`.
Ojo: `min_m4_n28.json` (viejo, vía ILP con límite) reporta `min_M4 = 0`, que es imposible —
descartarlo; los de n=16 y n=20 sí coinciden con el cálculo exacto.

### 5. L1 afilado: "generalizar Gallai a mod 4"
Leyendo la prueba real de FK, sus dos motores son **el Teorema de Gallai** (partición en dos
partes ambas de grados pares; hecho de álgebra lineal F₂) y el **truco de paridad aleatoria**
(`Pr[grado impar en D' aleatorio] = ½`). El truco aleatorio **sí generaliza** a mod 4
(Bin(d,½) mod 4 → uniforme exponencialmente). Entonces el crux es:

> **Gallai mod 4**: ¿todo grafo tiene un subgrafo inducido en Ω(n) vértices con todos los
> grados ≡ 0 mod 4?

Ese es el único eslabón faltante, y es un enunciado clásico, elemental y autocontenido.

### 6. Otros ladrillos demostrados
- **Prop A**: `M_q(G) = M_q(Ḡ)` ⟹ WLOG densidad ≤ ½.
- **Prop B**: MD vale COMPLETA (todo q=2^k) para blow-ups, vía FK. Diagnóstico: la
  multiplicidad (twins) vuelve fácil mod-2^k ⟹ los casos duros son los **twin-free**.
- **Lema 7.1**: absorción por vecinos privados (≥3 privados por malo ⟹ cualquier objetivo mod 4).
- **Lema 7.2**: criterio de rango vía sumas de Gauss F₂ (más débil que 7.1: solo pide ~4k
  vecinos en el absorbedor).
- ~~**Diccionario**: `f(n) ≥ n^{1/(1+log₂C)}`~~ **REFUTADO** — identificaba q* con el cruce de
  la curva de cotas inferiores asumida, y son cosas distintas. Ver §2 y la refutación.

### 7. Método computacional
Los modelos ILP coinciden con fuerza bruta en el rango validado, pero un límite de tiempo sólo
produce una cota/testigo, nunca optimalidad. El pipeline halló `F=5` en `n=16` y `F=6` en
`n=17`; los mínimos reales son 4 y 5, así que quedó una unidad por encima. Los modelos
modulares/autorreferenciales corregidos coinciden 288/288 con fuerza bruta.

---

## Rutas descartadas (con razón medida — no repetirlas)

**13 herramientas clásicas** (DRC, containers, sparse pseudorandom, Janzer–Sudakov,
comb. aditiva, espectrales, Malliaris–Shelah, Lorentzian, entropía, KSSS, TDA, graphons,
near-regular AKS): todas asumen estructura que los candidatos difíciles no tienen, o su output no se
traduce a existencia de subgrafo regular. Ver `nota_structural_intractability_draft_v0.md`.

**Fourier L1 sobre Z₄^V: cerrado (2026-07-30).** El criterio ponderado de §5.7 es cierto y
**vacío**: su hipótesis es falsa para todo host todo-par de orden ≥7 y todo z>0 (E ≥ 11.10 en
n=7, E ~ 1.41^n a z=1), y el techo del criterio es ρ·n ≤ 0.097 vértices sin importar cómo se
elija z. El "Lema inverso de carácter grande" tiene hipótesis que cumple todo host, luego es
equivalente al objetivo completo: la dicotomía de §5.7 tiene una sola rama. Z₀ resulta ser
exactamente el número de conjuntos independientes en todo host no completo testeado, así que
ningún momento sobre Z_r(z) ve soportes grandes.

**Lift de Gallai Z/2 → Z/4 dentro del coset: cerrado (2026-07-30).** La condición de Gallai es
exactamente `(A+D)y = d` sobre F₂ y sus soluciones forman el coset `y⁰ + ker(A+D)`. Medido:
`corank(A+D)` mediana **2**, máximo 5, plano hasta n=1024 en tres densidades (el coset tiene
O(1) elementos — la partición de Gallai es esencialmente única), y el déficit de acarreo a
corregir es **≈ n/4**, coincidiendo con bits iid justos incluido el término √n; 336 instancias,
ninguna con déficit cero. Libertad O(1) contra déficit Θ(n). El corank sí es grande en K_n (n−1)
y en el hipercubo (n/2), que son regulares y ya tienen M₄=n: la libertad existe donde no sirve.
Código: `gallai_lift_corank.py`, `gallai_lift_scaling.py`.

**Cuatro ataques a L1, cada uno muerto por medición:**
1. Trabajar sobre F_p (p primo, cuerpo) → el indicador 0/1 es gratis en F₂ pero no en F_p.
2. Leer el acarreo como grado de hipergrafo → **circular** (`Q_v = C(s,2)` está determinado por
   el grado; no es estadística independiente).
3. Surrogate global `(A+I)x=0` + `Q_v=0 ∀v` → 0 soluciones en enumeración exhaustiva; y
   `ker(A+I)` es trivial en 44% de los grafos, así que no reproduce ni el caso q=2.
4. Borrado iterativo greedy → colapsa a O(1); off by n incluso en mod 2.

**Grafos simétricos son inútiles**: los 256 circulantes de n=16 dan todos F=16 (vértice-
transitivo ⟹ regular).

---

## Reglas de trabajo

### Sobre la matemática
- **Rigor antes que envión.** Toda idea se testea con código antes de creerla. Los cuatro
  ataques fallidos se detectaron así — eso es el activo, no un accidente.
- **Verificar siempre lo que devuelve un ILP con límite de tiempo**: si corta, puede entregar la
  relajación (variables enteras fraccionarias) y dar valores imposibles. Chequear la propiedad
  del conjunto devuelto, y usar pisos válidos (un conjunto independiente da `M_q ≥ α`).
  Una búsqueda que minimiza explotará cualquier fallo del solver.
- Etiquetar todo como **Probado / Reducción / Abierto / Condicional**. No mezclar.
- Si vamos a mandar algo bajo mi nombre (mail, post, paper), Claude me da resumen antes.
- El comentario en erdosproblems.com/forum/thread/82 ya está posteado.

### Sobre cómo trabajamos
- **Una decisión a la vez.** Si pido "atacá A, B y C en paralelo", parar y proponer una bien.
- **Nunca usar la palabra "honesto"/"honestidad"** ni variantes, ni en textos ni en respuestas.
  Ya sé que lo sos; decirlo sobra. **Preferí ser intrépido**: proponer ideas audaces, atacar de
  frente, arriesgar. La precisión se muestra testeando, no anunciándola.
- No mencionar errores ya arreglados como advertencias; arreglar el código y seguir.
- Correr experimentos largos con `nohup` y **guardado incremental**.
- **Nunca correr un solver o experimento largo en una llamada interactiva.** Lanzarlo siempre
  desacoplado en segundo plano, redirigir stdout/stderr a logs, guardar checkpoints incrementales
  y registrar el PID. Las consultas de estado deben ser comandos cortos separados, para mantener
  la conversación disponible mientras el cálculo continúa.
- **No commitear/pushear en cada cambio.** Trabajar local y hacer commit cuando yo lo pida o
  cuando se cierre algo importante (un resultado, un experimento largo, fin de sesión).

### Sobre atribución
Soy autor legítimo del experimento computacional. Al publicar: declaración explícita de uso de
IA en agradecimientos, estilo Alexeev–Mixon 2025.

---

## Estado al cierre — 2026-08-01

**Objetivo vigente**: `(★)` un grafo de orden `m` con `k` grados distintos cumple `F ≥ m/g(k)`,
que es exactamente acotar `C*`. Ver §4. Hacen falta DOS piezas para #82: `(★)`/`C*` **más** MD
en forma de cociente. De la segunda no hay ataque diseñado.

**Cotas inferiores de `C*` certificadas** (máximo sobre `q`, con `q ≥ F/2` verificado):

```
n=20 → 2.86 (q=8)    n=26 → 3.25 (q=8,10)    n=32 → 3.20 (q=12)
n=40 → 3.33 (q=16)   n=48 → 3.00 (q=16)
```

Plano en 2.9–3.3. ⚠ **Barrer `q` es imprescindible**: en n=32 el máximo sobre `q` es 3.20 pero
`q=8,10` dan 2.46. Cualquier `n` medido con un solo `q` está subestimado.

**`(★)` para k=2, lo medido**: `min F/m` = 0.500 (m=6), 0.571 (7), 0.500 (8), 0.556 (9),
0.500 (10), **0.455 (11)**. `F ≥ ⌈m/2⌉` es **falso** (m=11, grados 5⁶6⁵, F=5). Sobrevive
`F ≥ ⌊m/2⌋`, ajustado en m=6,8,10,11. A `n` grande y spread ≤ 1: `F/n = 0.500` exacto en n=32.

**Dos negativos que ahorran trabajo**:
- El mecanismo `s = 0` (borrar sin tocar la vecindad de los supervivientes de A) da `F = 0` en los
  minimizadores de m=8..11, y el `s` óptimo vive en `s/d₁ ∈ [0.5, 0.75]`. **El testigo borra la
  mitad de la vecindad de cada superviviente**: ningún argumento local, greedy o de absorción
  puede producirlo. Descarta la familia de pruebas que consumió el trabajo mod 4.
- "El bipartito entre las dos clases de grado es regular de algún lado" vale en 100% de los grafos
  a m ≤ 6 pero cae a 83.5% en m=7, y los minimizadores de m=9,10 lo violan de los dos lados. Los
  dos casos degenerados probados (cruce cero, o un lado regular) **no alcanzan al régimen extremal**.

**Herramientas nuevas y su régimen de validez**:
- `cstar_search.py`: `--q` (hueco grande) y `--spread t` (hueco chico). `F` exacto: fuerza bruta
  vectorizada a `n ≤ 22`, ILP HiGHS con **optimalidad obligatoria** arriba. Un timeout **descarta**
  el candidato. Rechazo por factibilidad (`exists_regular_at_least`): hallar un regular de tamaño
  `≥ cur` es la dirección barata y basta para rechazar; **65× de speedup** medido en n=32
  (720 → 11.1 s/paso), rechaza en 24 de 25 pasos. El invariante verificado: el `F` reportado como
  mínimo siempre coincide con el `F` exacto del grafo devuelto.
- `two_degree_witness.py`: perfil de `F` por grado en grafos con 2 grados distintos.
- `wq_first_moment.py`, `min_m4_exact.py`, `quad_rank_spectrum.py`, `quad_rank_dichotomy.py`.

**Trampas de infraestructura ya pagadas** (no repetir):
- `setsid` **no existe** en Git Bash. Para procesos que sobrevivan a la shell: PowerShell
  `Start-Process ... -PassThru` y **verificar el PID vivo** antes de reportar.
- `nohup` sobrevive a la shell pero **no** a que la máquina suspenda: se perdieron corridas de noche.
- `rng.integers(0, 1 << C(m,2))` **crashea** en m ≥ 12 (`high is out of bounds for int64`). Usar
  moneda por par. Este bug se diagnosticó dos veces como "va lento" antes de verse.
- Grafos casi-regulares son el **peor caso** del ILP de `F`: probar que no existe un regular grande
  es carísimo. De ahí el rechazo por factibilidad.

**Lo próximo, en orden**: (1) cerrar el recocido de `(★)` k=2 hasta m=15 y ver si `⌊m/2⌋` aguanta;
(2) barrer `q` en n=48,56,64 para no subestimar `C*`; (3) intentar **probar** `(★)` para k=2 —
sabiendo que no puede ser local, apunta a conteo o paridad global; (4) los tres barridos de
literatura del workflow que cayeron por límite de sesión.

---

## Próximos pasos (en orden de valor)

**Decisión tomada: lo intentamos nosotros primero.** No contactar a Ferber, Krivelevich ni a
nadie externo por ahora — el writeup queda listo pero en el cajón hasta que yo lo diga.

1. **Teorema mod 4 conectado**: la extracción de FK da núcleos con centro universal y cap
   `10/171`, pero una reducción exacta con 21 copias muestra que esa familia contiene el problema
   `M₄` general salvo constantes. *(Auditada 2026-07-31: `CORRECT`, 116 instancias, 0 fallas. Tres
   arreglos: el umbral real es **20, no 21** — lo que aprieta es `L`, el cap sólo pide 18; `20n+3`
   es falso en n=1, usar `s − max(0,n−2)`; y §5.2 no instancia el Sublema concentrado porque
   `δ(D*) = 0` — se repara con 9 copias sin `z` más la reducción por core primal. Bonus de dos
   líneas: `M₄(J ∨ K₁) − M₄(J) ∈ {0,1}` en los 33.864 grafos de orden 3–6, luego "vértice
   universal" es hipótesis **gratis**, y el análogo mod 4 del Lema 2.1 de FK anclado en `Δ`
   también es equivalente al teorema general — otra salida cerrada.)*
   La baja degeneración ya está cerrada; en el core restante hay que
   elegir conjuntamente el soporte final dentro del host todo-par de Gallai y borrar toda la cola.
   El corte dual de trazas no da una recursión: puede dejar una cola arbitraria. No volver a tratar
   la rama FK ni el certificado de núcleo fijo como subproblemas asintóticamente más fáciles.
2. **Búsqueda `N_{≥7}≥31`**: extender la muestra pública de grafos de orden 29 mediante cortes
   incrementales. Es un objetivo computacional independiente de resolver #82.
3. **Uniformidad `q→2q`**: sólo después de cerrar el nivel 2→4 en la rama |L| chica.
4. Mantener README/writeup alineados con Dyson–McKay y separar siempre `F(G)` de `f(n)`.

### ⚠ Reescrito el 2026-07-30 — el orden de arriba quedó obsoleto

Los pasos 1 y 3 apuntaban a maximizar `M₄` / `M_q`, que es el funcional equivocado (§2, §4bis).
Un conjunto modular de tamaño lineal **no entra** en el criterio terminal. Orden nuevo:

### ★★ Reescrito otra vez el 2026-07-31 — dos objetivos, ambos más débiles que lo que había

**(P0) Medición decisiva, EN CURSO.** ¿`C*(n)` es acotado, polylog o polinomial? Los datos a
n ≤ 18 no separan las tres: a n=16, `log₂n = 4`, `n^{2/3} = 6.3` y `F` medido `= 6`. Lo que lo
resuelve: **minimizar `F` sobre grafos cuyos grados caen todos en una clase residual mod q con
q ≥ F/2** (grados en progresión aritmética de diferencia q, así `M_q = n` por construcción), para
n = 30..80, maximizando `n/F`. Si el mejor `n/F` crece como potencia de n, la ruta del cruce muere;
si se queda polylog, (P1)+(P2) es una estrategia mucho más barata que el teorema mod 4.
⚠ **Minimizar F invierte la dirección segura del ILP**: un ILP con timeout que halla un conjunto
regular da cota **inferior** de F; para afirmar `F ≤ k` hace falta optimalidad certificada. Un
timeout debe **descartar** el candidato, no aceptarlo. Es el fallo que produjo `min_M4 = 0` en n=28.

**(P1)** Para un solo módulo `Q = polylog(n)`: todo grafo tiene un conjunto `Q`-modular de orden
**estrictamente mayor que `Q`**. Es la pregunta `W_q` de §4bis **sin el cap `|U| ≤ q+3`** —
relajación estricta: el cap existía sólo para mantener la pérdida en 1, y la pérdida puede ser
polylog. Terreno ya validado en §4ter.
⚠ **(P1) NO es independiente de la escalera** (corregido 2026-07-31). Vía escalera,
`M_{2^k} ≥ n/(2C^k) > 2^k` vale mientras `k < log(n/2)/log(2C)`, o sea que el `Q` alcanzable es
exactamente `2^{Θ(log n/loglog n)}` — el mismo número que la cota final. Por escalera (P1) *es* la
escalera, con sus lemas mod-`2^k`. Sólo sería objetivo nuevo si se probara **directo** para un `Q`
grande sin escalar. Y la dicotomía es cerrada: si `M_Q ≤ Q`, el criterio terminal da que el máximo
`Q`-modular ya es regular, luego `F = M_Q`, y sin `M_Q > Q` no sale nada mejor que Ramsey.
**⟹ de los dos objetivos, (P2) es el único genuinamente nuevo.**

**(P2)** Acotar `C*(n)`. Es lo mismo que extender el criterio terminal más allá de 1.75q con
pérdida acotada. Local, elemental, computable.

3. **NO seguir maximizando `M_q` como densidad**, ni bajar la pérdida mod-4 hacia polylog: el
   umbral real es `2^{√log n}` y mod 4 sola no restringe F en absoluto (§4). Tampoco volver a la
   rama FK ni al certificado de núcleo fijo (dilución auditada `CORRECT`).
3. **Sub-pregunta abierta**: ¿puede `q*/F` ser super-constante? Déficits verificados 2, 0, 2.
   Necesita n ≥ 64 para verse; vía ILP sobre hosts de dos clases de grado.
4. **`N_{≥7}≥31`** sigue vivo tal cual: es computacional e independiente de todo esto.
5. El writeup tiene un erratum al frente: **no circularlo** sin borrar §8, §8bis, §9(b), §9(f).

## Estructura

```
README.md                  ← Documentación completa en español
CLAUDE.md                  ← Este archivo (operativo)
documentos/
  writeup_crossover_attack_EN.md   ← ★ el entregable, para circular
  idea_crossover_modular.md        ← desarrollo del ataque (ES)
  nota_structural_intractability_draft_v0.md  ← las 13 herramientas
  resultados_funsearch_v1.md       ← resultados computacionales
codigo/                    ← solver, pipeline, escalera modular, experimentos
codigo/resultados_funsearch/  ← todos los datos (JSON + logs)
```

---

**Nota de sostenibilidad**: esto es una maratón, no un sprint — el problema lleva 70 años y va a
seguir ahí. El ritmo sostenido gana; las sesiones a las 3 AM no. Cuidar salud, pareja y el
trabajo que paga las cuentas es parte de la estrategia para llegar, no una distracción de ella.
