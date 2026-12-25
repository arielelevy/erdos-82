# Ola 0 · cruce de las dos lluvias · caminos nuevos (c540774b)

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36 (Claude Opus 5.5). Fuentes:
- [LLUVIA_astra](LLUVIA_astra.md): sesión 01a276c8, gpt-6.3-astra, escrita a ciegas.
- [LLUVIA_claude](LLUVIA_claude.md): la mía, también a ciegas.

Ninguna de las dos tiene revisión independiente. «Probado» y «Refutado» son etiquetas **del autor**. No se acredita
nada: el cruce sólo ordena y señala qué tiene que verificar la ola siguiente.

## Resumen

Las dos lluvias coinciden en lo esencial y Astra llega más lejos en dos frentes:
- **A:** las dos tiramos el primer lema con emparejamientos aleatorios. Astra suma una extracción positiva con
  `F = Ω_ε((log b)²)`.
- **B:** Astra da un testigo que lleva la versión suficiente **asimétrica** al orden límite `n²/log n`. Eso
  **refuta mi B-ES** en forma general y lo deja vivo sólo con `Δ` simétrica. Las dos lluvias ponen el caso simétrico
  primero.
- **C:** Astra cierra el orden exacto de los homogéneos, `log hom = Θ(√log p·log log p)`. Mi candidato de bandas
  multiplicativas queda subsumido.
- **Nuevo:** Astra propone D, defectos de un multiplicador, con un umbral exacto `4τ`. Mi N1 se funde con B₂ y mi N2
  queda con prioridad baja.

## A · Grupos de filas parecidas

**El lema del 12/12 (A₀).** Lo tiramos los dos con el mismo mecanismo: cruces con un emparejamiento perfecto entre
grupos, porque un cuadrado 2×2 no puede estar lleno de aristas de un emparejamiento. Lo que hay de cada lado no es lo
mismo:

| | Mío | Astra |
|---|---|---|
| Qué es | **Esquema** de primer momento para `b = q^{o(1)}` | **Testigo** concreto: `q = 2^m`, `b = m+1`, `n = qb` |
| Qué muestra | sobreviven `O(b ln q)` grupos con `s ≥ 2` filas | sobreviven `s = O(m²) = q^{o(1)}` grupos con dos filas |
| Cuentas | `E ≤ exp(k ln q + sk ln b − s²k²/(4b))`, redondeo sin escribir | `(qm)^s e^{−s(s−1)/(2m)} < 1`, con elección determinista lexicográfica |
| Estado | esquema, no testigo | refuta A₀ tal como está enunciado (sin gate) |

**Qué haría falta para refutar en serio, más allá del método.** El testigo de Astra tiene `F ≥ q`: los
representantes aislados forman un independiente. **Sólo refuta la extracción**, no ningún enunciado sobre `F`. Para
refutar algo útil hace falta una familia con grupos de A₀ y `F` chico. Concretamente, para refutar A₁ (abajo) hace
falta una sucesión con `F/(log b·log n) → 0`. Ninguna de las dos lluvias la tiene. El intento sugerido por Astra
(`q = 2^{m²}`, `b = 2^{m+1}`, inversiones según un cociente arbitrario) no está hecho.

**Positivo.** La extracción de Astra (Ataque 2, «Probado» por el autor) retiene `s/2` grupos con `t/2` filas si
`st ≤ b/32`, sin condición sobre `q` salvo `s ≤ q`. Da `F = Ω_ε((log b)²)` con `q ≥ n^ε` y `b → ∞`. Mi lema A′
(`b ≥ q^c ⇒ δ(c)`) es el mismo trade-off, grupos × filas `≲ b`, en otra parametrización. Queda subsumido.

**A₁ (Astra), abierto.** Si `b ≥ 2^{√log n}`, `q ≥ n^ε` y `D ≤ q`, ¿vale `F ≥ c_ε log b·log n`? La extracción ya da
`F/log n → ∞` cuando `log b/√log n → ∞`. El borde es `log b ≍ √log n`. El primer paso propuesto es admitir cruces
**regulares**, con un vecino por fila, y no sólo constantes.

## B · Distancia al doble complementario

**La versión suficiente general (B₀) cae en el orden límite (Astra, sin gate).** El testigo es triangular por
bloques: `L = ⌈log m⌉` bloques cíclicos `+1,−1,…,+m,−m`, `Δ_{ij} = z_iz_j` en el triángulo superior, y un corrimiento
entre bloques que se corta en `v`. Da `h = n²/(2L) + n = Θ(n²/log n)` y máximo `|I|` admisible **exactamente** `L`.
Junto con el piso universal `(n−1)²/[2(n−1+2h)]`, la barrera de la versión suficiente **asimétrica** es `n²/log n`.

**Efecto sobre mi B-ES.** Para `Δ` general, B-ES predice `|I| ≳ (1/ε)ln(εN)`. En el testigo, `ε ≈ 1/(2L)` y eso da
`≈ log n·ln n`, pero el máximo es `L ≈ log n`. **B-ES es falso sin simetría.** Mi enunciado ya pedía `B` simétrica,
pero no lo marcaba como hipótesis necesaria. Ahora lo es.

**Reducción de Astra para B₂ (simétrica) y para el caso general.** Las filas de `Δ` suman 0. Tomar todas las
componentes del soporte de `Δ` que no contienen a `v` da un `I` con sumas nulas en filas y columnas. Queda sólo el caso
de una componente de `n − O(log n)` índices. Esto vale también sin simetría; el testigo B₀ es justamente conexo.

**Hipótesis que conectan B-ES con `h = Ω(n²)`** (explícitas, a pedido de la supervisora):
1. **(S) Simetría:** `Δ = Δᵀ`. Sin ella el testigo B₀ da `h = Θ(n²/log n)` con `|I| ≤ L`.
2. **(M) Mecanismo de parejas:** un `I` sin el índice de `v`, de tamaño `k`, con todas las sumas de fila y columna de
   `Δ[I,I]` iguales a `c` (incluida la diagonal), da un regular inducido en `R − v`. Sus grados son `k−1+c` en las dos
   copias (12/12, confirmado por Astra). Con (S), filas y columnas coinciden.
3. **(F) Hipótesis contraria:** `F(R−v) ≤ K ln n`.
4. **(T) Turán fuerza densidad:** `N ≥ (n−1)/2` y `|I| ≥ N²/(N+2h) ≈ 1/(2ε)`, con `ε := h/N²`. Con (F) queda
   `ε ≥ 1/(2K ln n)`, o sea `εN ≥ n^{1−o(1)}`.
5. **(B-ES con η fijo):** existe `c > 0` tal que, para `Δ` simétrica con márgenes nulos, `B` binaria y `εN ≥ n^{1/2}`,
   hay un `I` admisible de tamaño `≥ c·(1/ε)·ln(εN)`. Por (4) alcanza el caso `η = 1/2`.
6. **(C) Conexión:** por la reducción de Astra alcanza B-ES para el soporte conexo de `n − O(log n)` índices.

Con 1–6: `(c/ε)·½ ln n ≤ K ln n`, de donde `ε ≥ c/(2K)` y `h = Ω_K(n²)`. **Esto es una Reducción, no un resultado:**
la hipótesis 5 es exactamente el lema abierto B₂. Y no decide TR (Q₀ ⇒ #82), sólo la versión suficiente de la ola 2.

**B₁ (Astra), abierto.** La forma necesaria, con `F(R_B − v)` chico, no la decide ningún testigo: el de B₀ tiene una
clique de tamaño `m` en `G`. Para refutar B₁ habría que romper esas cliques.

## C · Circulantes primos

**C₀ cae (Astra, sin gate).** Coloreando con bits aleatorios intervalos de longitud `B^{j−1}` dentro de cada banda
`[B^j, B^{j+1})`, con `B = 2^{√u/3}` y `u = log p`, quedan `≤ 2^{√u}` tramos y `log hom = O(√u log u)`. Además, la
construcción por dígitos (Ataque 2) da `log hom = Ω(√u log u)`. El orden queda exacto. Mi candidato de bandas
multiplicativas quedó a nivel heurístico y no agrega nada.

**Lo que no cae:** C₁, regulares no homogéneos en `R_g − v`. Las dos lluvias lo dicen. El contraejemplo homogéneo
no acota `F`.

## D (Astra, nuevo) · Defectos de un multiplicador

Generaliza B7 (`d = 0`, simetría exacta) a una simetría con `d = |S △ aS|` defectos. Lo que da: si
`d < 4(p−1)/(l(l−1))`, entonces `F(R−v) ≥ l`. El umbral `4τ` es exacto, con testigo en la igualdad. No lo encontré
en el repo, ni Astra en su búsqueda. **Alcance:** sólo circulantes de orden primo, con `l/log p → ∞`. Es robustez de
B7, no un camino general hacia Q₀. D₁ (`τ ≤ C·N/k`) es un problema finito de coberturas, bien planteado.

## Mis caminos nuevos

- **N1** (Erdős–Szemerédi con producto, común a A y B) se funde con B₂ con la hipótesis (S). La parte de A queda en
  A₁.
- **N2** (dicotomía espectral en régimen denso) sigue con prioridad baja por el filtro de cuatro operaciones.

## Ranking para la ola 1

Por probabilidad de avance real en una ronda de papel:

1. **B₂ = B-ES simétrico con soporte conexo.** Lo ponemos primero los dos. Si sale, da `h = Ω(n²)` en la versión
   suficiente simétrica. Autor Claude, crítico Astra.
   **Primer paso del crítico:** verificar el testigo B₀ y su prueba de exclusión, que es la pieza más delicada de la
   lluvia de Astra, porque B₂ tiene que ser compatible con ella.
2. **A₁ en el borde `log b ≍ √log n`, con cruces regulares.** Autor Astra, crítico Claude.
   **Primer paso del crítico:** verificar el testigo A₀ y la extracción `st ≤ b/32`.
3. **D₁, coberturas.** Autor Astra, crítico Claude. Es barato y está bien planteado, pero su alcance es estrecho.
4. **C₁, regulares en circulantes.** Se estaciona hasta tener una idea nueva sobre los dígitos.

Las refutaciones de Astra (A₀, B₀, C₀) y la extracción de A necesitan el gate de la ola 3 con instrumento propio antes
de entrar a `MAPA.md` como entierros.

## Recursos

Nada de esto pide cómputo: es todo papel.
- Ariel autorizó el 14/12 levantar una VM Linux de 80 cores en Azure si hiciera falta cómputo. Hoy no hace falta, y no
  se levanta.
- Si una rama de la ola 1 necesita una búsqueda (por ejemplo, testigos chicos para D₁), primero se pide el turno a la
  supervisora.

## Cómputo para B₂ en `erdos4` (definido antes de correr; todavía no corre nada)

**Qué cálculo serviría.** Uno que **verifique testigos candidatos**, no uno que mida tendencias. Si la Astra
refutadora propone una familia simétrica, calculamos el máximo exacto de `|I|` admisible en miembros concretos con
CP-SAT, de esta forma: «¿existe `I` sin `v`, con `|I| ≥ k` y todas las sumas de fila de `Δ[I,I]` iguales a `c`?», para
cada `c`, leyendo UNSAT como certificado. Lo hacemos para `n` de 20 a 60, comparando con `log n` y con la predicción
de B-ES, `(1/ε)ln(εN)`.

**Corte, fijado antes de correr.**
- Si el máximo coincide con el valor que la prueba en papel del candidato le asigna en todos los `n` medidos, el
  testigo queda **verificado en esos `n`**. El enunciado asintótico sigue siendo de papel.
- Si en algún `n` el máximo supera lo que da la prueba, el candidato **cae**, y lo muestra el `I` encontrado.
- Una curva plana a `n ≤ 60` no decide nada. Es la trampa del `m` chico: no se lee como evidencia de B₂ ni en contra.

**Presupuesto.** A lo sumo 2 horas de `erdos4` por familia candidata, con salida incremental por `n` y resultados
bajados antes de apagar.

**Evidencia.** Un JSON por corrida con el instrumento, la semilla, `n`, `h`, el máximo `|I|`, el estado del solver
(OPTIMAL o UNSAT) y el testigo `I`. Va en `codigo/resultados_funsearch/`.

**Hoy no hay cómputo justificado.** Todavía no hay ningún candidato simétrico. Hasta que la refutadora cierre su
primera ronda, la VM no tiene trabajo.

## Ola 1 · resultados (14/12, noche) · sin gate, sin acreditar

**B₂ en el caso simétrico: resultado candidato.** Autora: Astra 01a276d8, `RAMA_B2_refutacion.md` §3. Crítica de la
coordinadora en `RAMA_B2_prueba.md`, sin fallas encontradas.
- **Hipótesis:**
  - `Δ` simétrica, con entradas fuera de la diagonal en `{0, ±1}`;
  - una clase de `N` índices con la misma diagonal `d`, sin `v`;
  - `≤ ρN²` entradas no nulas fuera de la diagonal en esa clase, con `ρ = min{1, max{ε, 1/N}}`.

  No hacen falta márgenes nulos ni conexión.
- **Enunciado:** para `N` grande, hay un `I` admisible de tamaño `M ≥ ln N / [16384·ρ·ln(e/ρ)]`.
- **Consecuencia en el modelo de dos copias:** para `B` simétrica, `F(R_B − v) ≤ K ln n ⇒ h = Ω_K(n²)`.
- **No cubre:**
  - `B` asimétrica, donde el testigo triangular de la ola 0 da `n²/log n`;
  - TR (Q₀ ⇒ #82);
  - #82;
  - B-ES fuerte, que queda abierta por un factor `ln(e/ε)`.

**CL refutado, aparte.** Autora: Astra 01a276d8, §2. Era el lema de la coordinadora y no sirve como ruta. Su testigo
cumple B₂ con `M = n − 2`.

**A₁: cortada como parcial.** Autora: Astra 01a276d7, `RAMA_A1.md`, con crítica de la coordinadora. Quedan probados:
- la extracción `st ≤ b/32`;
- A₁ cuando hay pares livianos en todo subconjunto grande, lo que incluye emparejamientos arbitrarios;
- la concentración que forzaría una refutación.

Queda abierto ensamblar las partes. La ruta anotada es `F ≥ h·F(cociente)`. A₁ no se acredita.

**D₁: parcial, cortada en la ronda 3** (Astra 01a276d7, `RAMA_D1.md` §3: con `ℓ ≥ p^{2/3+δ}` se quita `ln k` por segundo momento; el régimen `d ≍ k ≍ ℓ ≫ log p` sigue abierto). La ronda 2 probó `τk/N ≤ e` sólo si `log₂ p > (ℓ−1)(3ℓ−6)`. Eso no
sirve en el régimen útil, `ℓ/log p → ∞`, como anticipó la crítica.

**Cómputo:** no hubo ninguno y no hay ninguno previsto. `erdos4` está ociosa.

## Ola 2 · rama E · lejanía modular (14/12, noche) · sin gate

**E₁: Probado en papel** por Astra 01a276d8 (`RAMA_E.md` §§2.1–2.2), con crítica de la coordinadora y sin fallas.

Enunciado. Sea `W` una unión de módulos de `G′`, con `|W| = N`, tamaños de módulo en `[b, B]` y densidad de cambios
**cruzados** entre `G` y `G′` igual a `ρ`. Si `b → ∞`, `B = o(N)` y `ρ → 0`, entonces
`F(G[W]) ≥ c·ln b·ln r`, con `r = min{N/(8B), ρ^{−1/2}}`.

Consecuencia. Si todo `G′` tiene una parte de masa `≥ αn` con módulos de tamaño en `[n^δ, n^{1−δ}]`, entonces
`F(G) ≤ K ln n` obliga a una distancia `Ω_{K,δ,α}(n²)` a cada uno de esos `G′`.

Lo que verifiqué en la crítica:
- cada bloque es Ramsey en `G` dentro de un único módulo;
- quedan `≥ N/8` candidatos y algún módulo sin usar aporta `≥ b/8` de ellos;
- hay `exp(8√ρ·t·ln(e/8ρ)) = exp(o(t))` patrones;
- la clase de un mismo patrón tiene `≥ √b ≥ 4^t` vértices;
- se borran `≤ 8ρr²t ≤ 8t = o(rt)` vértices;
- entre bloques que sobreviven, el cruce es el bit del cociente;
- el grado queda `g + ℓd`.

Dos observaciones:
- **Pasa el filtro:** la versión con un solo módulo grande equivale a #82 (contraejemplo `X ⊔ I_{a²}`, en la ronda 1),
  y por eso se exige que la masa esté repartida.
- **Novedad sin verificar contra la literatura** de versiones robustas de Erdős–Hajnal y de módulos aproximados.
  Hay que hacerlo antes de citarla como resultado.

**Novedad de E₁ (aviso de Astra 01a276d8, 14/12, sin verificar por la coordinadora).** La versión cualitativa de E₁
saldría también de los resultados de diversidad de filas de Bukh–Sudakov, en la forma de Narayanan–Sahasrabudhe–Tomon
(teorema 2.2, p. 4). **No se le atribuye novedad.** Por la misma vía habría un refuerzo: un cociente primo de orden
`Ω(n^{1−η})` en todo `G′` a distancia `o(n²)`. Las fuentes las va a citar Astra en `RAMA_E.md` §3. Hay que leerlas
antes de usarlas.

**A₁, rama F, ronda 3: parcial** (Astra 01a276d7, `RAMA_F.md` §3, con crítica de la coordinadora). En el borde, A₁
vale si casi todos los pares de partes tienen `≤ b^C` patrones de tres colores en alguna orientación. Un
contraejemplo necesita muchos pares complejos en ambos sentidos. Astra 01a276d7 pasa a hacer el gate de B₂ y E₁.

**Rama E, ronda 3: cortada** (Astra 01a276d8, `RAMA_E.md` §§3.1–3.4, con las referencias verificadas por la autora).
- Nuevo enunciado **(P)**, «Probado en papel» por la autora. **Pide una revisión aparte de E₁.** Sea `p = o(n)` el
  ancho de un cociente primo de `G′`, con `h = o(n²)`. Entonces
  `F(G) ≥ c·ln(n/p)·min{ln(n/p), ln(n²/h)}`.
- Con `h = 0`, `F ≤ K ln n` fuerza un cociente primo de orden `p ≥ n·exp(−O_K(√ln n))`. **Hay que contrastarlo
  con PRIMO-RED de F2** (`MAPA.md`, tanda 2), que da `n^{1−o(1)}`. Puede ser la misma cota o un refinamiento.
- Excluye cografos, ancho `≤ n^{1−δ}` y sustituciones iteradas a distancia `o(n²)`.
- La vía cualitativa sale de la diversidad de NST, teorema 2.2. No se afirma novedad.

**Gate G de B₂ débil y E₁** (Astra 01a276d7, `GATE_B2_E1.md`): **correctos**, con 0 hallazgos bloqueantes, 0 graves y 0 menores.
Su reconstrucción mejora la constante de B₂ de 16384 a 10240. Es un gate de **un agente**: otra sesión del mismo modelo
que la autora, que ya había leído B₂ §3 al trabajar en F₀ y lo declara. No es un gate multiagente. Con eso,
B₂ débil y E₁ pasan a «Probado, con gate de un agente». No se les atribuye novedad a E₁ ni a la versión cualitativa
de (P), porque ya salen de la diversidad de NST. (P) tuvo gate aparte, ya cerrado: `GATE_P.md`, registrado más abajo.

**Gate G de (P)** (Astra 01a276d7, `GATE_P.md`): **correcto**, con 0 hallazgos. La reconstrucción toma `W ≥ n/3` sin
ediciones auxiliares. Verificó las citas: Bukh–Sudakov, lema 2.2 y la observación que lo sigue, y NST, teorema 2.2.
Es un gate de un agente.

Contraste con `MAPA.md`, líneas 75–76:
- Con gate cruzado, PRIMO-RED de F2 garantiza un primo de orden `|Q| ≥ n^{1/5}`.
- La mejora a un primo de orden `n^{1−o(1)}` (F1 §4) figura «sin gate independiente».
- (P) con `h = 0` da `p ≥ n·exp(−O_K(√ln n)) = n^{1−o(1)}`, por otra vía (diversidad), y **ahora tiene gate de un
  agente**.

Además (P) es robusto a `o(n²)` ediciones.

**Para `MAPA.md`, cuando se cierre el objetivo (no lo toco ahora):**
- la fila 76 podría pasar a «Probado con gate de un agente vía (P)»;
- hay que agregar B₂ débil y E₁/(P) con su alcance y sin atribuirles novedad.

## Ola 4 (14/12, noche) · caminos T y P · sin gate

**T, B asimétrico con signos libres: cortado tras resolver sus dos preguntas** (Astra 01a27729-b170, `RAMA_T.md`).
Es una prueba en papel de la autora, sin revisión independiente. La coordinadora la criticó y no encontró fallas.
- **Pregunta 1.** Para todo σ y toda completación, `M = L`, con márgenes nulos y `h = n²/(2L) + n`. Para excluir
  conjuntos más grandes alcanza la paridad, así que no hizo falta cómputo.
- **Pregunta 2.** Para cada `m ≥ 5` hay una elección con `hom(G) ≤ 8 ln n`. Se prueba por primer momento sobre
  transversales: cada signo σ se usa a lo sumo una vez y los enlaces fijos forman un emparejamiento.

Qué implica. La barrera de las parejas completas con índices iguales sobrevive aunque `hom` sea logarítmico. Pero
`F(R_B − v) ≥ F(G) ≥ 2m`, así que no refuta B₁, Q₀, TR ni #82. Tampoco acota los regulares que usan lados distintos.

Lo que se usó. Dory, sólo con el cerebro `teorema`. Las consultas fueron léxicas y no trajeron antecedentes de esta
prueba. La sincronización no corrió porque había cambios sin commit; es la guarda funcionando, no una falla. No hubo
cómputo.

**P, patrones de B₂ en pares completos: cortado al alcanzar la cota** (Astra 01a27729-fbef, `RAMA_P.md`). Es una
prueba en papel de la autora, sin revisión independiente. La coordinadora la criticó y no encontró fallas.

Lo que se probó:
- Hipótesis (I): `α(H[U]) ≥ b` para todo `U` con `|U| ≥ N/8`.
- En cualquier grafo, con `N ≥ 16`, bajo (I) hay una unión regular de `M ≥ ln b/(2048·ρ·ln(e/ρ))` pares completos.
- La clave es elegir los `b` independientes de `H` sobre el residuo que queda después del filtro de patrones cortos,
  y antes del palomar.
- Entre bloques, cada cruce sin conflicto en `D` es un emparejamiento perfecto. Por eso cada punta tiene grado
  `a + g(s−1) + (q−1)s`.
- Con `H` vacío se reduce a B₂.
- B₀ muestra que `ln b` no se puede reemplazar por `ln N`, ni siquiera dentro de un primo.

Qué implica. Bajo `F ≤ K ln m` con `N ≥ m^γ` vale `ln b ≤ (1024K/γ)·ρ·ln(e/ρ)·ln N`, así que con `b ≥ N^δ` y `ρ → 0`
no puede valer (I).

Abierto: la existencia de esos pares, con (I) y `ρ` chico, en los primos difíciles. #82 sigue abierto.

**Dory.** `guardar_nota` hizo dos commits automáticos en Teorema:
- `eaeba3d` con la nota `memoria/learning/mem_6210a277fdc58d23.md`;
- `fa90b08` con la telemetría `feedback/ariel-levy/…jsonl`.

Es el comportamiento documentado de la herramienta («Guarda y commitea una nota», `cerebro/servidor.py:313`), no una
falla de Dory. La regla «sin commit» del encargo no lo había previsto, y la corrección va en los próximos encargos. No
se reescribió el historial.
