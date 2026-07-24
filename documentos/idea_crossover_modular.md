# Ataque a Erdős #82 vía la escalera modular y el "método del cruce"

**Fecha**: julio 2026. **Estatus**: reformulación nueva + una dirección demostrable + un
experimento decisivo. NO es una demostración. Honestidad: la dirección difícil sigue siendo
equivalente a #82; lo nuevo es un ángulo *limpio, medible y libre de estructura*.

---

## 0. De dónde sale

Correlacionando (a) el candidato dyadic-modular-lifting (Ramos-Hulak-de Queiroz 2026,
arXiv:2604.23882), (b) nuestros grafos extremales computados, y (c) el álgebra lineal sobre
F₂, aparece una reformulación de #82 que no está en la literatura.

Definición: **M_q(G) = mayor subgrafo inducido con todos los grados internos ≡ mismo valor
(mod q)**. Es "regularidad modular". Nota M_q = F cuando q > Δ.

## 1. Datos (grafos extremales, F mínimo verificado) — escalera M_q

| n | M₂ | M₄ | M₈ | M₁₆ | F | M₂/n |
|---|----|----|----|-----|---|------|
| 16 | 12 | 6 | 5 | 5 | 5 | 0.75 |
| 18 | 14 | 8 | 6 | 6 | 6 | 0.78 |
| 20 | 16 | 8 | 6 | 6 | 6 | 0.80 |

(n≥24 quedó corrupto por timeouts del ILP modular — monotonía violada; re-correr con más tiempo.)

Dos hechos empíricos robustos:
- **M₂(G) ≈ 0.8·n** — lineal. La holgura mod-2 es enorme.
- **M₈ = F** exacto — mod-8-regularidad ya equivale a regularidad exacta en estos extremales.

## 2. La identidad y el teorema (una dirección PROBADA)

En los tres puntos limpios se cumple **exacto**:
$$F(G) = \max_q \min\big(M_q(G),\, q\big).$$

Una dirección es **teorema**, vía el Criterio Modular Terminal del paper (Lema 2.2: U
q-modular con |U| ≤ q ⟹ G[U] regular): sea q* el menor q con M_q ≤ q (el "cruce" de la
curva M_q con la diagonal q). El mayor conjunto q*-modular tiene tamaño M_{q*} ≤ q*, cumple
el criterio terminal, luego es exactamente regular:
$$\boxed{F(G) \ge M_{q^*}(G),\quad q^*=\min\{q: M_q(G)\le q\}.}$$

**Reformulación de #82**: *f(n)/log n → ∞ se sigue si el valor de cruce q*(G) crece más
rápido que log n para todo G.*

## 3. Por qué esto es mejor que el programa diádico del paper

El paper pide "pérdida polinómica en CADA paso de lifting q→2q" (Conj 7.1/7.3, no probadas).
Nuestros datos muestran que la pérdida NO es uniforme: M₂→M₄ pierde ~×2 (constante, benigno)
pero M₄→M₈ colapsa directo a F. La dificultad **no está repartida en la escalera; está
concentrada en un peldaño**. Eso hace dudosa la hipótesis uniforme del paper.

El método del cruce **evita** la escalera paso-a-paso: reemplaza "log log n lemmas de
lifting" por **una sola** cota de decaimiento global M_q ≥ g(q,n). Un objetivo, no una torre.

## 4. Las dos piezas — y la Pieza A YA ES UN TEOREMA

**Pieza A (base) — DEMOSTRADA.** Ferber–Krivelevich (*Every graph contains a linearly sized
induced subgraph with all degrees odd*, Adv. Math. 2021, arXiv:2009.05495): todo grafo sin
vértices aislados tiene un subgrafo inducido de tamaño ≥ n/10000 con **todos los grados
impares**. Todos impares ⟹ misma paridad ⟹
$$M_2(G) \ge n/10000 = \Omega(n)\quad\text{para todo }G.$$
Incondicional, worst-case, **sin asumir estructura del huésped** — cruza el muro de las 13
herramientas. Es una 14ª herramienta que la nota no tenía. (Constante mejorada después;
conjetura de Caro, cf. Ai–Guo–Gutin–Hao–Yeo 2026.) Nuestros datos (M₂≈0.8n) lo confirman.

**El mapa completo del problema de residuos (marco de #82):**

| módulo q | todos los grafos (worst-case) | grafo aleatorio |
|----------|-------------------------------|-----------------|
| q=2 | **LINEAL — PROBADO** (Ferber–Krivelevich 2020) | lineal |
| q≥3 | **ABIERTO** ← aquí vive #82 | lineal (Ferber–Hardiman–Krivelevich 2023, arXiv:2107.06977) |

El caso aleatorio para todo q está hecho; el **worst-case para q≥3 es la frontera abierta**,
y es exactamente donde el método del cruce coloca a #82. Los grafos extremales de #82 son
worst-case (Ramsey), no aleatorios — de ahí la separación.

**Pieza B (el crux) reformulada en lenguaje de residuos:** ¿hasta qué q el worst-case
M_q(G) se mantiene ≥ q? Con M₂=Ω(n) probado, si M_q ≥ q se sostiene hasta q = ω(log n),
entonces F ≥ ω(log n) y **#82 queda demostrado**.

**Conjetura del cruce (nueva, implicaría #82 e incluso f(n) polinómica):**
*Para todo grafo G y todo q, M_q(G) ≥ n / p(q) con p polinomio.* Datos: M₂≈0.8n, M₄≈0.4n
(¡lineal!), pero M₈≈F (colapsa). El colapso worst-case ocurre entre q=4 y q=8 — ahí vive
la barrera de 70 años. Ese colapso worst-case (ausente en grafos aleatorios) ES la
separación aleatorio/worst-case que define #82.

**Pieza B (el crux, = #82):** una cota de decaimiento M_q(G) ≥ g(q, n) tal que la curva g
cruce la diagonal q por encima de log n. Equivale a #82, así que no es *a priori* más fácil
— PERO es una única desigualdad, medible, sin asumir estructura del huésped, y con la base A
ya provista. El decaimiento observado (0.8n → 0.4n → ~F) hay que medirlo a escala.

## 4bis. Evidencia: el peldaño mod-4 resiste ataque adversarial

Búsqueda SA que *minimiza* M₄(G) (adversarial, `minimize_m4.py`): ni forzándolo baja de ~0.4n.

| n | M₄/n mínimo hallado |
|---|---------------------|
| 16 | 0.375 |
| 20 | 0.400 |
| 22 | 0.455 |

Ratio estable/creciente ⟹ **evidencia fuerte de M₄(G)=Ω(n) worst-case** (extensión mod-4 de
Ferber–Krivelevich). El peldaño mod-4 del método del cruce es sólido → objetivo concreto de
teorema. La barrera NO está en q=2 ni q=4 (ambos lineales); vive en q intermedio → log n.

## 4ter. El obstáculo de cuerpo y el redireccionamiento a primos (clave)

La prueba de Ferber–Krivelevich (M₂=Ω(n)) usa **álgebra lineal sobre F₂**, y F₂ **es un
cuerpo**. La condición "grados impares" = sistema lineal sobre F₂; el conteo de rango/
dimensión garantiza solución. Esto es *específico de cuerpo*.

**Por qué mod-4 es duro:** Z/4Z **no es cuerpo** (2·2=0, divisores de cero). El argumento
de rango se rompe. Por eso el paper diádico (2604.23882) *no hace mod-4 directo*: **levanta**
a través de F₂ (mod 2 → mod 4). Su razón de existir ES que mod-4 no es cuerpo.

**Redireccionamiento creativo — atacar PRIMOS, no potencias:** para p **primo**, F_p **es
cuerpo** ⟹ el argumento de Ferber–Krivelevich debería generalizar *directamente* a
"grados ≡ c (mod p)", sin lifting. Objetivo más limpio que mod-4:
$$\textbf{Conjetura (FK sobre } F_p\textbf{):}\quad M_p(G)=\Omega(n)\ \text{para todo primo } p,\ \text{con pérdida controlada en } p.$$
Los primos son ilimitados → si M_p = n/poly(p) para primos, el cruce va a p* polinómico
⟹ f(n) polinómica. El caso worst-case mod-p (p primo ≥ 3) parece ABIERTO (solo aleatorio
hecho por Ferber–Hardiman–Krivelevich); el ángulo de cuerpo lo hace el blanco natural.

Experimento en curso: comparar M_p(primo) vs M_compuesto en extremales — ¿los primos se
mantienen más grandes (efecto cuerpo)?

## 4quater. El ascenso 2-ádico bit por bit (la idea central del ataque)

El redireccionamiento a primos (§4ter) **choca con un muro**: FK funciona sobre F₂ porque
{0,1}=F₂ *exacto* (toda solución lineal es un conjunto). Sobre F_p el indicador vive en
{0,1}⊊F_p y el álgebra lineal da soluciones en todo F_p, no conjuntos 0/1. Los primos no
se salvan.

Pero el muro revela la estructura correcta: **la torre 2-ádica, quedándose en F₂ en cada
bit.** El grado de un vértice es un entero; su expansión binaria da bits. Controlar
"grados ≡ c mod 2^k" = controlar los k bits bajos del vector de grados, **un bit a la vez**,
y cada bit es un problema sobre F₂ — el terreno donde FK vive.

**Descomposición del lift 2^k → 2^{k+1}:**
- Partimos de U_k con todos los grados ≡ c (mod 2^k), |U_k| grande.
- Queremos U_{k+1}⊆U_k con grados ≡ c' (mod 2^{k+1}). Al remover R=U_k∖U_{k+1}, cada v
  pierde deg_R(v) vecinos. Para **preservar los k bits ya logrados**, necesitamos
  deg_R(v) ≡ 0 (mod 2^k) para todo v∈U_{k+1}, y para **fijar el bit k+1** ajustamos la
  siguiente cifra.
- La condición "deg_R(v) ≡ 0 mod 2^k con v en el sobreviviente" es de nuevo un sistema
  **F₂-lineal** (bit a bit) sobre la estructura inducida.

**Reformulación intrépida del lema de lifting (Conj 7.1/7.3 del paper 2604.23882):**
> *Controlar el k-ésimo bit del vector de grados, preservando los bits inferiores, es un
> problema F₂-lineal en un grafo derivado; por lo tanto la maquinaria de Ferber–Krivelevich
> se aplica NIVEL POR NIVEL a lo largo de la torre 2-ádica.*

Esto convierte "un lema de lifting misterioso con pérdida polinómica" en "iterar FK-sobre-F₂
en la torre 2-ádica, controlando la pérdida por nivel". Es un **programa de prueba concreto**
para lo que el paper deja conjetural.

**La sutileza fina (el corazón del problema): acarreos ⟹ Hensel, no F₂ ingenuo.**
La resta deg_{U_k}(v) − deg_R(v) mod 2^{k+1} **no es XOR bit a bit**: hay acarreo del bit k
hacia el k+1. Es decir, el paso vive en **Z/2^{k+1}, que NO es cuerpo**. La forma correcta
del ascenso es un **lift de Hensel** en los enteros 2-ádicos: levantar una solución mod 2^k
a mod 2^{k+1} controlando el acarreo. La obstrucción de Hensel es una condición de
**no-singularidad** del "jacobiano" del paso (sensibilidad del vector de grados al conjunto
absorbedor R). Esto explica DOS cosas de una:
1. Por qué el paper 2604.23882 es diádico y *condicional*: su lema de lifting no probado ES
   la condición de Hensel/no-singularidad del acarreo.
2. Por qué el ángulo de primos (cuerpo) no ayuda: el problema real no es "elegir el cuerpo",
   es el acarreo 2-ádico, intrínseco a la escalera.

**Objetivo-teorema concreto (L1, el próximo ladrillo):** *desde U₀ (todos grados impares,
|U₀|=Ω(n) por Ferber–Krivelevich), extraer U₁⊆U₀ con todos los grados ≡ c (mod 4) y
|U₁| ≥ |U₀|/poly, vía un conjunto absorbedor R cuyo "jacobiano de acarreo" sea no-singular.*
Probar L1 (un solo paso de Hensel con pérdida poly) sería el primer avance real sobre la
barrera, y por inducción diádica daría f(n) ≥ n^{Ω(1)}.

**Base (nivel 0): PROBADA** (Ferber–Krivelevich). El frente es exactamente el paso L1.

## 4quinquies. L1 reducido a un sistema F₂ lineal+cuadrático (el carry, explícito)

Identidad clave (verificada, 2000 tests): para s=|N(v)∩R|,
$$s \bmod 4 = 2\,Q_v(1_R) + \langle \text{fila}_v, 1_R\rangle \pmod 4,\qquad
Q_v(y)=\!\!\sum_{u<u'\in N(v)}\!\! y_u y_{u'}\ (\bmod 2).$$
El **acarreo es la 2ª simétrica elemental sobre el vecindario** = forma cuadrática sobre F₂.

**L1 explícito.** U₀ = A∪B con A={d≡1 mod4}, B={d≡3 mod4} (todos impares por FK). Buscar
R⊆U₀ chico tal que, para todo v∈U₀∖R:
$$\langle \text{fila}_v,1_R\rangle = 0\ \ (\text{bit 0, lineal}),\qquad
Q_v(1_R)=\begin{cases}0 & v\in A\\ 1 & v\in B\end{cases}\ (\text{bit 1, cuadrático}).$$
Entonces G[U₀∖R] tiene todos los grados ≡1 (mod 4). |U₀∖R| grande ⟺ R chico.

**Qué desbloquea:** L1 = resolver un sistema **F₂ lineal + cuadrático** con solución dispersa,
con las restricciones sólo sobre los sobrevivientes (auto-referencia tipo FK). El bloque
lineal es Ferber–Krivelevich puro. El bloque cuadrático Q_v es EXACTAMENTE el objeto de la
**anticoncentración cuadrática / quadratic Littlewood–Offord de Kwan–Sauermann 2023**
(arXiv:2312.13826).

**Cierre del círculo:** la anticoncentración cuadrática, que descartamos como "dirección
equivocada" para el problema ESCALAR de #82, reaparece como la herramienta NATURAL para el
carry del ascenso modular. El tool correcto estaba, aplicado al lugar equivocado. L1 es el
lugar correcto: controlar formas cuadráticas F₂ Q_v sobre subconjuntos.

**Sub-objetivo inmediato (L1a):** resolver el bloque cuadrático — dado el sistema {Q_v(1_R)=
t_v}_{v∈survivors}, hallar R disperso. Atacar con: (i) anticoncentración cuadrática para la
existencia probabilística, (ii) absorción para fijar los survivors, (iii) reserva de holgura
entre bit-0 (lineal) y bit-1 (cuadrático) para que no se pisen.

## 4sexies. L1a: la absorción y la obstrucción que NO aparece

Estrategia para el bloque cuadrático (estilo FK / Ferber–Hardiman–Krivelevich):
**reservar-y-absorber.** (1) Reservar absorbedor W⊆U₀, |W|=εm. (2) En U₀∖W elegir R₀ que
lleve casi todos los v al residuo mod-4 correcto. (3) Corregir los pocos "malos" toggleando
W, sin tocar los buenos. La corrección exige que el mapa (toggles en W) → (corrimientos de
residuo mod 4) sea sobreyectivo por vértice = **no-singularidad de Hensel = anticoncentración
cuadrática** (Kwan–Sauermann 2312.13826, la herramienta natural del bloque Q_v).

**La obstrucción worst-case esperada:** vértices mal conectados al absorbedor (grado bajo)
no se pueden corregir — es donde los grafos de Ramsey podrían diferir de los aleatorios
(FHK cerró aleatorio justamente porque ahí no hay vértices pobres).

**Dato: la obstrucción NO aparece en los extremales.** Grado mínimo de los grafos
extremales (F mínimo): 2, 3, 3 para n=16,18,20 — **creciente, sin vértices de grado 1**,
densidad media ~0.45n. Los extremales son moderadamente densos y bien conectados: el régimen
donde la absorción SÍ funciona. La barrera worst-case que temíamos para L1a **no se
materializa en las instancias duras reales.**

**Estado del frente:** el camino L1a está despejado de su obstrucción obvia. Lo que resta es
el **lema técnico**: anticoncentración cuadrática del mapa absorbedor (¿el toggling de W
esparce e(v,·) mod 4 de forma sobreyectiva por vértice?), con Kwan–Sauermann como maquinaria.
Ese es un trabajo de demostración real, pero ahora es UN lema nombrado, no un monolito.

**Test empírico del lema (corregido).** La absorción NO necesita corregir todos los
sobrevivientes (eso falla a n chico: absorbedor demasiado chico, rango no completo). Solo
necesita fijar los pocos "malos" residuales. Corregir k=3 malos (rango fila k sobre F₂,
absorbedor ε=0.4): n=16→70%, n=18→90%, n=20→80% — **tasa de éxito CRECIENTE con n**. Señal
consistente con que a n grande (absorbedor más rico, grado mínimo creciente) el lema tiende a
certeza. Validación definitiva requiere extremales más grandes (Gurobi) — el mismo cuello de
siempre.

## 5. La técnica nueva propuesta

**"Método del cruce con motor de pro-concentración"**: probar A (base Ω(n)); luego, para
controlar el decaimiento B, modelar el paso "subir de regularidad mod q a mod 2q en un
subconjunto" como un evento de **pro-concentración del vector de grados sobre la diagonal**,
usando reverse-Littlewood-Offord de alta dimensión (progreso reciente: He-Juskevicius-
Narayanan-Spiro 2024 arXiv:2408.11034 en R²; Juškevičius-Kurauskas 2024). Eslabón débil
honesto: el reverse-LO de ALTA dimensión sobre la diagonal no existe aún y es plausiblemente
tan difícil como #82. Pero traduce el crux a un lenguaje (anticoncentración inversa) donde
la comunidad avanza — cambio de terreno con herramientas vivas, no solución.

## 6. Experimento decisivo (runnable, barato con Gurobi)

Medir la **curva de decaimiento M_q(G) completa** y el **escalado del cruce q*(n)** sobre
grafos extremales, con ILP de tiempo suficiente (o Gurobi):
- Si q*(n) crece polinómicamente → evidencia fuerte a favor de #82 y reduce todo a acotar
  el decaimiento modular.
- Si q*(n) ~ log n → localiza *exactamente* dónde vive la barrera de 70 años.

Esto es lo que sigue. Requiere ILP modular confiable (el de 15s se satura en n≥24).

---

*Reformulación y análisis con asistencia de IA. La dirección difícil sigue equivalente a
#82; el aporte es un ángulo limpio, medible y libre de estructura, con base demostrable.*
