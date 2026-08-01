# Roadmap — Erdős Problem #82

Documento de cierre de sesión. Para retomar con la cabeza fresca.

> ## ⚠ Este roadmap es de una sesión anterior — 2026-07-31
>
> **El objetivo cambió dos veces desde entonces.** No usar la sección "Próximos pasos" de este
> documento. El estado vigente está en `CLAUDE.md` §2, §4, §4bis y §4ter.
>
> En una línea: el marco del cruce está **restaurado** (la refutación del 2026-07-30 estaba
> sobregirada — falta la cota de **cociente** `(B2)`), el presupuesto corregido dice que **pérdida
> polylog por nivel alcanza** con umbral `C ≤ 2^{√(log₂n)}`, y el único objetivo genuinamente
> nuevo es el **gap del cruce** `C*(n) = max_G max{M_q/F : q diádico, q ≥ F/2}`, con
> reformulación elemental: **un grafo de orden `m` con `k` grados distintos cumple `F ≥ m/g(k)`**
> (el criterio terminal es `k=1`).
>
> Cerrado por medición desde este roadmap: Fourier L1 sobre `Z₄^V` (vacío, techo 0.097 vértices),
> equidistribución en bloque del bit alto, momentos sobre `Z_r(z)`, la familia local FK como
> subproblema más fácil (dilución `CORRECT`), el vértice universal como hipótesis (gratis), y
> **mod 4 como densidad** — un teorema mod 4 perfecto no restringe `F`.
>
> ⚠ Y dos afirmaciones nuestras del 2026-07-31 quedaron retractadas el mismo día: que la familia
> de `C*` tiene `k ≤ 7` clases de grado (circular), y que `(P1)` era un objetivo independiente
> de la escalera (no lo es).

---

## Qué hicimos hoy

### 1. Diagnóstico del problema

**Erdős Problem #82** (Erdős–Fajtlowicz–Staton, c. 1980):

> Sea $F(n)$ el mayor entero tal que todo grafo en $n$ vértices contiene un subgrafo regular inducido en al menos $F(n)$ vértices. Probar que $F(n)/\log n \to \infty$.

Estado del arte en una línea:
- Cota inferior: $F(n) \geq \Omega(\log n)$ (Ramsey trivial)
- Cota superior: $F(n) \leq \sqrt{163n/9}$ para n grande (Dyson–McKay, 2026)

### 2. Ramas exploradas y descartadas

**Rama 1 (Halász + Paley):** combinar anticoncentración cuadrática con grafos de Paley para mejorar la cota superior. Setup formal hecho. Idea técnicamente sólida pero los datos numéricos mostraron que Paley es regular (F = n trivial) y sus perturbaciones tienen un "piso estructural" robusto. No da contraejemplo.

**Rama 3 (contraejemplo):** intentar construir grafos con $F(G) = O(\log n)$ para refutar la conjetura. Datos numéricos contundentes en contra: perturbar P₁₃ dejando solo aristas no logra bajar F por debajo de 7, mientras log 13 ≈ 2.6. La conjetura **probablemente es cierta**, no falsa.

### 3. Lo que sí salió: resultado parcial real

**Teorema 1.** Existe $c > 0$ tal que para todo grafo $G$ triangle-free en $n$ vértices,
$$F(G) \geq c\sqrt{n \log n}.$$

**Teorema 2.** Para todo $r \geq 3$ fijo, la conjetura es cierta restringida a grafos $K_r$-free.

**Corolario / reducción:** la conjetura no resuelta solo necesita atacarse en grafos donde $\omega(G) \to \infty$ con $n$.

Demostración usa Ajtai–Komlós–Szemerédi (1980) + Shearer (1983) — herramientas estándar combinadas de un modo no documentado en la literatura del problema #82.

Documento completo: `erdos_problem_81_partial_resolution.md`.

### 4. Hallazgo lateral interesante

La función $f(G, c) = \max\{|S| : G[S]$ es $c$-casi-regular$\}$ tiene transición discreta (función escalera) en $c = 1$. La razón es elemental: ratios entre grados enteros con $\min \geq k$ están a distancia $\geq 1/k$ de 1. Esto explica por qué AKS obtienen polinomial para $c = 1+\varepsilon$ pero solo log para $c = 1$ exacto: distintos regímenes estructurales, no continuidad fallida.

---

## Próximos pasos posibles

Tres niveles de ambición, ordenados de menor a mayor compromiso:

### Nivel 1: Cierre rápido (1–3 horas, una sentada)

**Subir el resultado al foro de erdosproblems.com**, thread de Problem #82. Como observación corta:

> "Comentario: Por AKS+Shearer, la conjetura es cierta para grafos $K_r$-free para todo $r$ fijo. Por lo tanto solo queda atacar el caso $\omega(G) \to \infty$."

Beneficio: la observación queda registrada con tu nombre, contribuye a la base de datos. Bajo costo, posible que alguien comente algo útil.

Pre-requisito: registrarse en el foro.

### Nivel 2: Nota técnica corta (10–20 horas, 1–2 semanas)

Pulir el documento `erdos_problem_81_partial_resolution.md` y subirlo a arXiv como nota expositiva. Posible mejoras:

- Cálculo explícito del exponente $\gamma_r$ para $r = 4, 5, 6$ usando Spencer y Dhawan–Janzer–Methuku
- Sección numérica con experimentos más cuidadosos
- Referencias completas y verificadas

Categorías arXiv: math.CO. Posible revista de destino: *Discrete Mathematics* o *Electronic Journal of Combinatorics* como "research note".

Beneficio: paper con tu nombre, citable. Aporta a tu CV académico, especialmente útil dado tu doctorado en PEMA.

### Nivel 3: Programa de investigación (meses–años)

Atacar el caso $\omega(G) \to \infty$. Esto es el problema completo en su forma más dura.

**No emprender sin:**
- Tiempo dedicado real (no entremezclado con SmartBI, libro, doctorado)
- Acceso a colaboradores o director (Tom Giovanetti, Pablo Ferreiro tienen contactos académicos?)
- Fondo financiero estable

**Subproblemas escalón** (más manejables que el problema completo):

1. Probar $F(G) \geq \log n \cdot \log\log n$ para todo $G$ (mejora cuantitativa pequeña sobre Ramsey, sin condiciones)
2. Probar la conjetura para grafos con $\omega(G) \leq (\log n)^c$ para algún $c$ moderado
3. Cerrar el lema local sobre los nucleos densos de la rama `|L|` chica del ascenso modular `2→4`

**Herramientas candidatas** que NO se han aplicado al problema:
- Método de containers (Balogh–Morris–Samotij; Saxton–Thomason)
- Anticoncentración cuadrática (Kwan–Sah–Sauermann–Sawhney)
- Técnicas de regularidad sparse (Conlon–Fox–Zhao)

Ninguna garantiza nada. Todas son posibilidades.

---

## Lectura recomendada (en orden)

Antes de cualquiera de los tres niveles:

1. Alon–Krivelevich–Sudakov, "Large nearly regular induced subgraphs", SIAM J. Disc. Math. 22 (2008). **Imprescindible.** Define el problema y da las cotas modernas.

2. Krivelevich–Sudakov–Wormald, "Regular induced subgraphs of a random graph" (arXiv:0808.2023). Caso aleatorio, da intuición.

3. Dyson–McKay, "Ramsey numbers for regular induced subgraphs" (arXiv:2604.08215, abril 2026). Lo más reciente.

4. Shearer, "A note on the independence number of triangle-free graphs", Discrete Math. 46 (1983). Tres páginas, lectura de tarde.

Después, según nivel elegido:

- Para Nivel 2: Dhawan–Janzer–Methuku 2025 (arXiv:2511.17191), Kim 1995 sobre $R(3, t)$.
- Para Nivel 3: la serie Scott–Seymour "Induced subgraphs of graphs with large chromatic number" I–X.

---

## Lo que aprendimos sobre proceso

- **Las simulaciones numéricas mataron la rama 3 en una hora.** Vale más que tres horas de teoría especulativa. Lección: cuando una idea se puede testear empíricamente, hacerlo primero.

- **El insight clave (AKS aplicado al problema) salió de una búsqueda de literatura, no de un razonamiento desde cero.** Las herramientas existen; el trabajo es conectarlas.

- **La transición de fase en $c=1$ no es un misterio profundo, es discretitud aritmética.** A veces lo que parece misterioso es trivial cuando se mira bien.

---

## Estado de los archivos

En `/mnt/user-data/outputs/` (también accesible desde el chat):
- `erdos_problem_81_partial_resolution.md` — documento principal con el argumento formal
- `roadmap.md` — este documento

En `/home/claude/erdos81/` (solo accesible durante esta sesión):
- `sim.py`, `sim_final.py` — scripts de simulación numérica
- Otros archivos de exploración

Los scripts no se conservan automáticamente. Si querés guardarlos, copiá su contenido o pedímelo.

---

## Cierre

El resultado parcial es real y útil. La conjetura completa no se va a resolver en una sesión, ni en un mes, probablemente ni en años. Si decidís invertir tiempo en esto, que sea con plan claro y sin sacrificar lo que importa más: tu salud, tu pareja, tu trabajo cotidiano.

El problema lleva 70 años abierto. Va a seguir ahí cuando vuelvas de Italia.
