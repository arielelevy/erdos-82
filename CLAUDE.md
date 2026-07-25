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

### 1. Valores exactos nuevos, CERTIFICADOS
`f(18) = f(19) = f(20) = f(21) = f(22) = 6`. McKay tenía exactos hasta n=17. Vía lema de
monotonía (f es no decreciente, luego f(n) ≥ f(17) = 6) + testigos con F=6 verificados por ILP
(120 s/grado). **Cinco términos nuevos de la secuencia.** El salto 6→7 está en n ≥ 23.

### 2. El marco del cruce modular
`M_q(G)` = mayor subgrafo inducido con todos los grados ≡ mismo valor mod q.
- **Criterio terminal** (demostrado): U q-modular con |U| ≤ q ⟹ G[U] regular.
- **Corolario** (demostrado): `F(G) ≥ M_{q*}` con `q* = min{q : M_q ≤ q}` (el cruce).
- Reduce #82 a acotar `M_q` por abajo hasta q grande.

### 3. La base ES un teorema
**Ferber–Krivelevich 2021** (arXiv:2009.05495): todo grafo sin aislados tiene un subgrafo
inducido de tamaño ≥ n/10000 con todos los grados impares ⟹ **`M₂(G) = Ω(n)`**, incondicional,
worst-case, sin asumir estructura. Cruza el muro de las 13 herramientas descartadas.

### 4. ★ Conjetura de Densidad Modular (MD)
`M_q(G) ≥ c·n/q` para todo G y todo q.
- Su caso **q=2 es exactamente FK** ⟹ MD generaliza un teorema probado.
- **Implica `f(n) = n^{1/2±o(1)}`** ⟹ iguala la cota de AKS ⟹ resolvería #82 salvo polylog.
- El umbral real es mucho más débil: **cualquier decaimiento sub-exponencial en q alcanza**.
- Verificada: peor c=1.45 en extremales (ILP), c=1.8 en familia estructurada hasta n=53.248.
  (Ojo: c=1 es demasiado agresivo — n/q es el umbral del primer momento.)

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
- **Diccionario**: `f(n) ≥ n^{1/(1+log₂C)}` con C = factor de pérdida por nivel diádico.
  AKS fuerza C≥2; C=√2 reproduce el n^{2/3} de KSW en grafos aleatorios (calibración correcta).

### 7. Método computacional validado
Solver ILP exacto (124/124 vs fuerza bruta). Pipeline `gap_closer` (energía con gradiente:
minimiza (F, #testigos)) + `polish` (tunneling) que **alcanza el óptimo verdadero** —
reprodujo f(16)=5 y f(17)=6 (3/3 trials), donde el recocido ingenuo se estancaba +1 arriba.

---

## Rutas descartadas (con razón medida — no repetirlas)

**13 herramientas clásicas** (DRC, containers, sparse pseudorandom, Janzer–Sudakov,
comb. aditiva, espectrales, Malliaris–Shelah, Lorentzian, entropía, KSSS, TDA, graphons,
near-regular AKS): todas asumen estructura que los extremales no tienen, o su output no se
traduce a existencia de subgrafo regular. Ver `nota_structural_intractability_draft_v0.md`.

**Cuatro ataques a L1, cada uno muerto por medición:**
1. Trabajar sobre F_p (p primo, cuerpo) → el indicador 0/1 es gratis en F₂ pero no en F_p.
2. Leer el acarreo como grado de hipergrafo → **circular** (`Q_v = C(s,2)` está determinado por
   el grado; no es estadística independiente).
3. Surrogate global `(A+I)x=0` + `Q_v=0 ∀v` → 0 soluciones en enumeración exhaustiva; y
   `ker(A+I)` es trivial en 44% de los grafos, así que no reproduce ni el caso q=2.
4. Borrado iterativo greedy → colapsa a O(1); off by n incluso en mod 2.

**Grafos simétricos son inútiles**: los 256 circulantes de n=16 dan todos F=16 (vértice-
transitivo ⟹ regular). Los extremales son irregulares y sin simetría.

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
- **No commitear/pushear en cada cambio.** Trabajar local y hacer commit cuando yo lo pida o
  cuando se cierre algo importante (un resultado, un experimento largo, fin de sesión).

### Sobre atribución
Soy autor legítimo del experimento computacional. Al publicar: declaración explícita de uso de
IA en agradecimientos, estilo Alexeev–Mixon 2025.

---

## Próximos pasos (en orden de valor)

**Decisión tomada: lo intentamos nosotros primero.** No contactar a Ferber, Krivelevich ni a
nadie externo por ahora — el writeup queda listo pero en el cajón hasta que yo lo diga.

1. **Atacar Gallai mod 4** — el único eslabón faltante. Ruta concreta: entender la prueba F₂ de
   Gallai (es álgebra lineal, elemental, ~1 página) y ver dónde exactamente se rompe su
   argumento de rango en Z/4 (que no es cuerpo). Si el punto de ruptura es aislable, ahí está
   la pelea.
2. **Certificar más valores de f(n)**: buscar testigos con F=6 en n=21,22,23 (por monotonía,
   hallar uno certifica el valor). Localizar dónde salta 6→7 y 7→8 extiende la tabla de McKay.
   Es matemática nueva y barata.
3. **Gurobi** (registro académico, gratis): desbloquea n=100–200 y vuelve concluyente la
   medición del factor C.
4. Mantener el writeup actualizado y listo para circular — para cuando yo decida.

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
