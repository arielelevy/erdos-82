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

### 2. ⚠ El marco del cruce modular está REFUTADO (2026-07-30)
`M_q(G)` = mayor subgrafo inducido con todos los grados ≡ mismo valor mod q.
- **Criterio terminal** (demostrado, SOBREVIVE): U q-modular con |U| ≤ q ⟹ G[U] regular.
  Extendido a mano hasta |U| ≤ q+3.
- **El corolario `F ≥ M_{q*}` es una IDENTIDAD, no una cota.** Prueba de una línea: el mayor
  regular tiene grados iguales, luego es q-modular para TODO q, luego `M_q ≥ F` siempre;
  entonces `q* ≥ F` y `M_{q*} = F` exactamente. Acotar `M_q` por abajo no dice nada de F.
- **El cruce afilado `F ≥ min(q,M_q)` es FALSO.** Tres contraejemplos verificados. El que hay
  que citar: n=14, grados 4¹²12², con `M₂=M₄=M₈=14=n` (pérdida cero, tres niveles diádicos)
  y **F=7**.
- `M_q` es monótona **sólo** cuando q|q'. No en general: ese mismo grafo tiene M₇=7, M₈=14.
- Registro completo: `documentos/refutacion_marco_cruce_2026-07-30.md`.
  Verificación independiente: `codigo/verify_crossover_identity.py` (34.584 grafos, 0 fallas).

### 3. La base ES un teorema
**Gallai** da una partición en dos partes que inducen grados pares, luego `M₂(G)≥n/2`.
Ferber–Krivelevich 2021 prueba el enunciado impar y aporta la arquitectura de dicotomía.
Siguen siendo teoremas; lo que cayó es su utilidad *vía el cruce*.

### 4. ⚠ Conjetura de Densidad Modular (MD) — ya no implica nada
`M_q(G) ≥ c·n/q` para todo G y todo q. Su caso q=2 es Gallai con c=1.
- **REFUTADO**: "implica f(n)=Θ(√n)" y "cualquier decaimiento sub-exponencial alcanza".
  Su consecuencia rigurosa, aplicada en q=n, es `F ≥ cn/n = c`, o sea `f(n) ≥ O(1)`.
- En G(n,1/2) el perfil real es `M_q ~ max(e·n/q, n^{2/3})` y el q* verdadero es Θ(n^{2/3}),
  no √n: metiendo el q* real en MD sale O(n^{1/3}) contra una verdad de n^{2/3}.
- El presupuesto se invierte: pérdida polylog por nivel es inservible (da n^{1−A log₂log n}→0);
  lo necesario es constante C < 2 − Θ(log log n/log n) hasta q~n. La cota O(√n) fuerza C ≥ √2,
  **no** C ≥ 2.
- Piso libre corregido: `max(ω,α) ≥ ½log₂ n`, no log₂ n.

### 4bis. ★ El objetivo nuevo: W_q, testigo chico
El criterio terminal consume sólo conjuntos de tamaño ≤ q+3 (rompe cerca de 1.75q), así que
**maximizar |U| es contraproducente**. El funcional correcto es acotado:

    W_q(G) = max{|U| : U q-modular, |U| ≤ q+3},     F(G) ≥ min(W_q, q+1)

**#82 ⟺ `W_q = ω(log n)` para un solo q = ω(log n).** Es equivalente, no más débil — pero es
mejor terreno: el primer momento es abundante (`(n/q²)^q ≫ 1` para m~q~polylog, contra el
umbral apretado `e·n/q` de los de tamaño lineal), y **la barrera de dilución de las 21 copias
no transfiere** (escala el funcional de tamaño lineal M₄ por 21; sobre W_q no dice nada).
Problema de testigo chico, no de densidad.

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

## Próximos pasos (en orden de valor)

**Decisión tomada: lo intentamos nosotros primero.** No contactar a Ferber, Krivelevich ni a
nadie externo por ahora — el writeup queda listo pero en el cajón hasta que yo lo diga.

1. **Teorema mod 4 conectado**: la extracción de FK da núcleos con centro universal y cap
   `10/171`, pero una reducción exacta con 21 copias muestra que esa familia contiene el problema
   `M₄` general salvo constantes. La baja degeneración ya está cerrada; en el core restante hay que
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

1. **★ Atacar `W_q`, no `M_q`.** Objetivo: para un solo `q = ω(log n)`, exhibir un conjunto
   q-modular de tamaño en la ventana `[ω(log n), q+3]`. Primera medición: ¿el primer momento es
   fiel a esa escala, o el conteo vuelve a estar dominado por cliques y conjuntos independientes
   (como mod 4, donde Z₀ = #independientes)? Si está dominado por degenerados entonces
   `W_q ≈ max(ω,α)` y no le ganamos a Ramsey; si no, el terreno es bueno.
2. **NO seguir maximizando `M_q`.** Todo lo que era "mejorar la densidad modular" quedó sin
   destino. Tampoco volver a la rama FK ni al certificado de núcleo fijo (dilución, ya medido).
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
