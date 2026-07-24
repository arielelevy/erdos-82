# CLAUDE.md — Contexto del proyecto Erdős #82

> Este archivo es leído automáticamente por Claude Code al inicio de cada sesión. Mantenelo actualizado con contexto operativo. Para detalle técnico completo ver `DOCUMENTO_MAESTRO.md`.

---

## Quién soy

Ariel Levy, Senior AI Developer y Enterprise Architect, basado en Posadas, Argentina (UTC-3). Trabajo remoto. Background: 20+ años en BI y enterprise architecture, certificaciones Microsoft Data Analyst y Fabric Analytics Engineer. Foco actual: SmartBI y nuevos clientes (mi contrato con Octostar terminó el 20/04/2026).

Comunico principalmente en español para contexto personal, español/inglés para trabajo técnico. Escribo un libro sobre IA generativa en español (versión Kindle terminada ~27/04/2026, esperando físicas para pulir).

## Qué es este proyecto

Trabajo sobre **Erdős Problem #82** (Erdős-Fajtlowicz-Staton, ~1980): probar que F(n)/log n → ∞, donde F(n) es el menor tamaño garantizado de subgrafo regular inducido en cualquier grafo de n vértices.

Es problema abierto desde hace 70 años. **No espero resolverlo solo**. Mi rol: contribución computacional. Claude actúa como mi matemático en este proyecto — confío en su juicio estructural.

**Importante sobre numeración**: durante una sesión inicial usé "#81" por error. La numeración correcta es **#82**. El #81 es problema distinto (sobre grafos cordales).

## Estado actual del proyecto

### Lo que está hecho

**Resultados matemáticos** (probable folklore, articulación nueva en contexto de #82):
- Teorema 1: F(G) ≥ c√(n log n) para triangle-free
- Teorema 2: F(G) ≥ c_r · n^{1/(r-1)} (log n)^{(r-2)/(r-1)} para K_r-free, r fijo
- Teorema 3: F(G_n)/log n → ∞ para K_{ω(n)+1}-free con ω = o(log n / log log n)
- Reducción: la conjetura completa solo necesita atacarse en ω(G) ≥ Ω(log n / log log n)

**Código computacional funcionando**:
- ILP exacto (PuLP/CBC) para F(G), validado con Paley/Turán hasta n ≤ 30
- Construcción Bollobás-AKS implementada
- Datos n=50 a 200 en el modelo Bollobás-AKS

**Direcciones evaluadas y descartadas** (con razón estructural):
- DRC (Fox-Sudakov 2010) — requiere densidad alta
- Containers asimétricos (MSS 2018) — restricciones locales
- Sparse pseudorandom (CFZ 2014) — jumbledness
- Janzer-Sudakov 2023 — da no-inducido
- Combinatoria aditiva (Gowers/Tao) — dicotomía estructura/aleatoriedad
- Espectrales — requieren regularidad/expansión previa

Patrón identificado: las herramientas estándar **asumen estructura previa**. #82 prohíbe asumir estructura. Por eso no muerden.

### Lo que falta

**Direcciones pendientes de evaluación seria** (no evaluadas a fondo en el chat):
1. KSSS 2023 (anticoncentración cuadrática) — la más prometedora
2. ML/FunSearch para descubrir construcciones — **es el camino de esta sesión**
3. Malliaris-Shelah (teoría de modelos)
4. TDA / homología persistente
5. Graph limits / geometría algebraica

## Tarea actual: Camino 2 — FunSearch para Erdős #82

### Decisión tomada

Seguir Camino 2 (computacional) como camino principal. Camino 1 (matemático) lo trabajo con Claude — sin gating previo, exploración libre.

### Plan en dos carriles (paralelos cuando se pueda)

**Carril A — Computacional (FunSearch en Azure innerBI)**
- A1: implementar FunSearch básico, primera corrida en Azure
- A2: análisis, refinar, segunda corrida más larga
- A3: si encuentra grafo extremal nuevo, documentar y postear

**Carril B — Matemática nueva (tres candidatos de índice/herramienta nueva)**

Tras evaluar 7 herramientas existentes y descartarlas con razón estructural identificable (DRC, containers, sparse pseudorandom, Janzer-Sudakov, comb. aditiva, espectrales, KSSS), el patrón es claro: ninguna mide F(G) directamente. Todas miden algo más fácil (densidad, mixing, dispersión escalar) y esperan correlación que en el régimen difícil no existe. Tres candidatos para herramienta nueva, en orden:

- **B1: Pro-concentración / Reverse Littlewood-Offord** — dual de KSSS. KSSS muestra que e(G[U]) se dispersa; preguntamos cuándo el vector (deg_{G[U]}(v))_{v∈U} se concentra en el subespacio "todas iguales". Bajo costo de entrada, alta alineación estructural con el patrón de fracasos.
- **B2: Polinomio enumerador de subgrafos regulares + Lorentzian polynomials** — geometría algebraica del polinomio P_G(z, w) = Σ z^|S| · w^[G[S] regular]. Apuesta a propiedades log-cóncavas (Brändén-Huh 2020) que darían F(G) ≥ Ω(log² n) gratis si valen.
- **B3: Entropía de subgrafos regulares** — método de entropía (Kahn, Friedgut, Madiman-Tetali) aplicado a enumeración de subgrafos regulares. Por pigeonhole, entropía positiva ⇒ existencia.

Trabajamos en orden, con verdict estructural por candidato (mismo formato que descartes anteriores).

### Decisiones pendientes para arrancar

Tres cosas que tengo que confirmar antes de que tenga sentido escribir el código:

1. **Gurobi sí/no**. 5 minutos de registro académico en gurobi.com. Sin Gurobi, CBC se atasca en n≈80. Con Gurobi, llego cómodo a n=200.

2. **$50 USD Azure confirmados**. F16 spot ≈ $0.30/hora, sobra para una semana de cómputo nocturno.

3. **Objetivo concreto del experimento**:
   - Recomendado: A2 = búsqueda evolutiva del extremal n=200 con Gurobi como evaluador
   - Pregunta: ¿hay grafo n=200 con F(G) menor que el Bollobás-AKS conocido?
   - Si encuentra → mejora el upper bound, contribución concreta

### Arquitectura técnica esperada

```
Search loop (Python):
  Population: 100 grafos n=200
  Mutación: flip random de aristas
  Crossover: combinación de bloques
  Fitness: -F(G) calculado con Gurobi (time-limited)

Infrastructure:
  Azure VM F16 spot
  Docker container con Python + Gurobi + dependencias
  Output: JSON con dataset de grafos descubiertos + F(G) measured
```

## Reglas de este proyecto

### Sobre la matemática

- Explorar y experimentar sin gating. Yo decido sesión a sesión qué publicar y cuándo.
- Si vamos a redactar algo bajo mi nombre (mail, post, paper), Claude me da resumen honesto del contenido antes de mandar.
- **El comentario en erdosproblems.com/forum/thread/82 ya está posteado**. Si alguien responde técnicamente, Claude prepara draft de respuesta y la reviso antes de mandar.

### Sobre el cómputo

- **Soy autor legítimo del experimento computacional**. Eso es contribución mía concreta, igual que Dyson-McKay 2026.
- Cuando llegue el momento de publicar resultados computacionales: declaración explícita de uso de IA en agradecimientos, estilo Alexeev-Mixon 2025.
- Atribución al publicar: experimento computacional + análisis estructural realizados con asistencia de IA. Estilo Alexeev-Mixon 2025.

### Sobre cómo trabajamos

- **Honestidad técnica antes que entusiasmo**. Si una idea no funciona, decirlo claro. Si una herramienta no aplica, descartar con razón estructural identificable, no con suposiciones.
- **Una decisión a la vez**. Si pido "atacá A, B y C en paralelo", parar y proponer hacer una a la vez bien.
- **Patrón a evitar**: tipeo roto + decisiones cada minuto = señal de cansancio. Si lo notás, frenar con cuidado.

## Estructura del proyecto

```
~/erdos82_proyecto/
├── CLAUDE.md                         ← Este archivo (operativo)
├── DOCUMENTO_MAESTRO.md              ← Contexto técnico completo
├── explicacion_en_prosa.md           ← Versión accesible
├── evaluacion_direcciones.md         ← 7 herramientas evaluadas
├── cinco_direcciones_pendientes.md   ← 5 direcciones nuevas
│
├── documentos/
│   ├── erdos82_partial_resolution.md
│   ├── teorema3_incondicional.md
│   ├── novelty_check.md
│   └── roadmap.md
│
└── codigo/
    ├── erdos82_core.py              ← Funciones base, generadores
    ├── solver_ilp.py                ← F(G) exacto vía PuLP/CBC
    ├── construcciones_extremales.py ← Bollobás-AKS y otros
    ├── heuristica_v2.py             ← Búsqueda local (mediocre)
    ├── experimento_final.py
    ├── resultados_bollobas.md       ← Datos n=200
    └── README.md
```

## Cómo arrancar una sesión nueva

Cuando abrís Claude Code en este proyecto:

1. **Leer este CLAUDE.md** (automático)
2. **Si querés contexto técnico completo**: `cat DOCUMENTO_MAESTRO.md`
3. **Estado del código**: `cd codigo && ls && cat README.md`
4. **Decir explícitamente la tarea de la sesión**, ej:
   - "Implementar FunSearch básico desde cero" (Semana 1)
   - "Configurar Azure VM y Docker" (cuando confirmé $50)
   - "Análisis de resultados de la corrida X"

## Una nota personal

Este proyecto vive en background mientras yo trabajo en cosas con retorno económico real (SmartBI, libro, contactos comerciales). No es prioridad #1 de mi vida. Por eso el ritmo es lento, intencionalmente.

Si en alguna sesión noto que estoy invirtiendo más tiempo del razonable, parar y revisar prioridades.

---

**Última actualización**: 29 abril 2026, fin de sesión inicial en chat web. Próxima acción: bajar archivos del proyecto a `~/erdos82_proyecto/`, decidir Gurobi/Azure, arrancar Semana 1.
