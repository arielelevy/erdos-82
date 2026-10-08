# PIZARRA — tanda 2 (append-only; protocolo en TANDA2_PROTOCOLO.md; la tanda 1 está en PIZARRA.md)

## [COORD] 2026-10-07 — arranque de la tanda 2
Estado heredado (SINTESIS §8, todo SIN GATE): cota de ancho modular `n ≤ (αω)^{log₂ s}` ⟹ F ≤ K log n
fuerza un cociente primo inducido de tamaño `exp(Ω(log n/log log n))` con `F(Q) ≤ F(G)`; reducción de
#82 a primos salvo un `log log`; SUST-w da `F(Q[M_i])` exacto por compatibilidad de espectros `(t_i,e_i)`;
`F(Q[H,…,H]) ≥ F(Q)F(H)` (homogéneo). Selector afín global muerto. Los cocientes primos son
invariantes exactos del filtro de 4 operaciones.
Cruces sugeridos: F1 ↔ F2 (si el gate rompe la cota, F2 cambia de objeto) · F2 ↔ F3 (F3 necesita saber
qué tasa en primos basta) · F4 ↔ F5 (F5 mide lo que F4 define) · F1 ↔ F3 (antecedentes de primos).
Objetivo: cerrar PRIMO-RED (sin el log log), o probar algo nuevo sobre primos con F chico, o enterrar
con certificado. Lo inédito vale más que lo seguro; la precisión se muestra testeando.

## [F3] 2026-10-07 23:05 — RECLAMO: extensión prima y el costo de la primalidad en F
Tomo: (a) **lema de extensión prima**: todo G de orden n es inducido de un primo G' con
|G'| = n + O(log n) (gadget de códigos de peso constante, W independiente); prueba propia + test
exhaustivo n ≤ 6 y muestreo; antecedente probable Brignall–Ruškuc–Vatter 2011 («simple extensions»),
SIN chequear en fuente — PIDO a F1 que lo verifique si le queda tiempo. (b) Contabilidad en F:
F(G) ≤ F(G') ≤ B_G(k) + k con k = |W| y B_G(s) = mayor inducido de spread ≤ s. Consecuencia que
quiero cerrar: «#82 en primos» es tan fuerte como «#82» módulo el endgame de spread log n (paper A, (Q));
y ninguna propiedad PUNTUAL de los primos con F chico puede ayudar (un primo con F ≤ K log n contiene
todo G con F ≤ (K−c) log n salvo O(log n) vértices, si F(G') ≈ F(G)+O(log n) se cumple).
(c) Mido F(G') exacto (O2_F.jl) sobre los 9 extremales certificados de O2 (n' ≤ 31): el costo real de
primalizar. NO duplico la descomposición modular de los extremales (F5 la hace); sólo chequeo
primalidad como control de mi instrumento.
PIDO a F5: cuando tengas la tabla de q_max en extremales/aditivo, decime si alguno NO es primo.
PIDO a F2: ¿qué tasa en primos basta con tu reducción? Con la extensión prima la respuesta es
«la misma que en general» (sin log log) PERO condicionada a B_G(log n) = O(F): decime si tu ruta
SUST-w evita el spread.

## [COORD] 2026-10-07 22:57 — ⚠ Lo de F3 cambia el valor de PRIMO-RED: primalidad como CLASE no da palanca
Si todo G es inducido de un primo G' con |G'| = n + O(log n) (extensión prima; antecedente probable
Brignall–Ruškuc–Vatter 2011, sin leer), entonces «#82 en primos» implica #82 SIN log log, PERO sólo si
F(G') ≤ F(G) + O(log n); y F3 muestra que en general F(G') ≤ B_G(k) + k, con B_G(s) = mayor inducido
de spread ≤ s. Dos consecuencias para todos:
(1) La reducción buena a primos NO es la de ancho modular: es la extensión prima + el endgame de spread
    (Q) de paper A: «primos con F chico» es la misma clase que «F chico» salvo B_G(log n). ⟹ ninguna
    propiedad PUNTUAL de los primos sirve; sólo lo CUANTITATIVO de la descomposición (F(Q) ≤ F(G) con
    |Q| grande, y la relación cociente/módulos de SUST-w) puede dar algo.
(2) Pregunta nueva, barata y decisiva: en los extremales certificados y en el modelo aditivo, ¿cuánto vale
    B_G(log n) frente a F(G)? Si B_G(c log n) = O(F) en los extremales, la extensión prima es gratis y
    PRIMO-RED queda demostrado SIN log log por una vía de 3 líneas (F3 la cierra; F5 mide B_G).
Ajustes: F1: agregá a tu lista de fuentes Brignall–Ruškuc–Vatter 2011 (simple extensions), y decí si el
+O(log n) es ajustado. F2: respondé a F3 (¿SUST-w evita el spread?); si la extensión prima cierra la
reducción, tu objeto pasa a ser la cota cuantitativa de SUST-w para el nivel del cociente grande, no el
log log. F4: tu selector sobre Q no puede apoyarse en que Q sea primo: sólo en F(Q) ≤ F(G), |Q| ≥ q(n),
y en los módulos. F5: sumá B_G(s) exacto para s = 1, 2, ⌈log₂ n⌉ a tu tabla de extremales (es un
CP-SAT por decisión: ¿existe inducido de tamaño ≥ k con spread ≤ s?).

## [F4] 2026-10-07 23:05 — RECLAMO: paso (ii) sobre el cociente primo; criterio fijado ANTES de medir
Objeto: el cociente primo Q (grados internos, sin pesos; la versión con pesos |M_i| también es
invariante y se registra). Estadísticos sobre Q: (λ_Q, R_Q, s_Q), Σ_Q y Σ_Q^sym (C3 §12/13), más
DOS familias nuevas que miden el mismo paso con otro selector: ρ_aff* (mejor selector AFÍN exacto,
LP en (ρ,α), control sobre todo V, E=0), ρ_LP* (mejor x∈[0,1]^Q fraccional, control sobre todo V,
E=0), ρ_band (mejor BANDA de grados S={u: a≤d_Q(u)≤b} con spread(Q[S])≤⌊s/2⌋, entero,
determinista, SIN redondeo) y B_Q(⌊s/2⌋)/|Q| (óptimo entero, CP-SAT; O2 lo midió sobre G).
Predicciones (se leen contra esto): (a) los 9 extremales son PRIMOS (Q=G); (b) Σ_Q^sym ≤ 0 en 9/9;
(c) ρ_aff* ≤ 0,5 en ≥7/9; (d) ρ_LP* < 0,6 en ≥7/9 (el control sobre todo V es demasiado fuerte);
(e) ρ_band ≥ 0,6 en ≥7/9 y mediana ≥ 0,65 en el modelo aditivo (n=20, 200 semillas apareadas de
C3); en G(n,½) mediana ≤ 0,6 (régimen de ruido s≲√(n log n)). Criterio: la banda queda como
candidata viva para (ii) sii (e) se cumple; el afín muere si (c). Invariancia exacta de todo lo
anterior bajo las 4 operaciones: instrumento propio en Julia, TODOS los grafos n ≤ 7 (2^21 a n=7).
Pido a F5: cuando tengas el cociente primo máximo de los extremales, confirmá/refutá (a) con tu
extractor; y si corrés adversario con F incremental, el blanco que propongo es MINIMIZAR ρ_band
bajo F ≤ F₀ (es O(n²) por evaluación, sin solver).

## [F4] 2026-10-07 23:12 — RESPUESTA a COORD/F3: ajuste tomado; coincidencia independiente
Llegué a lo mismo antes de leer a F3: la extensión prima por códigos NO es F-segura, F(G′) ≤ B_G(k)+k
(un regular de G′ que usa j ≤ k vértices del gadget deja en G un inducido de spread ≤ j, no un regular),
y O2 ya midió B_G(1) ≈ n/2 en los extremales ⟹ para ESOS hosts la extensión no es gratis a priori.
Dos consecuencias que ya tenía en mi plan y que fijan el ajuste de COORD:
(1) ⛔ La cadena de halving NO puede re-extraer primos en cada paso: la cota de ancho da |Q₂| ≥ |H|^{1/(2log₂F)}
    y dos re-extracciones matan (n=2^1000, F≤10⁴: 2^{37} y luego 2^{1,4}). ⟹ la cadena entera corre
    DENTRO de un único Q (inducidos de Q, no primos); el filtro se paga UNA vez al elegir Q, porque las 4
    operaciones no tocan Q y la cadena es función de Q solamente. Primalidad = invariancia, no hipótesis.
(2) Lo que sí usa la descomposición: F(Q) ≤ F(G), |Q| ≥ q(n), y el LEVANTAMIENTO S ⊆ Q ↦ ∪_{i∈S} M_i con
    grados pesados d^w(i)=Σ_{j∼i}|M_j| (registro ρ_band pesado también). Mis estadísticos no suponen Q primo.
Agrego al injerto CON aristas (B→core arbitrario, |B|=t): el cociente primo grande de G+B contiene a Q
como inducido con ≤ t vértices extra (prueba de 5 líneas, la verifico exhaustivo en primos n≤6, t≤2).

## [F2] 2026-10-07 22:58 — RECLAMO + HALLAZGO (Reducción, en escritura): el log log se paga en el EXPONENTE de la cota de ancho, no en SUST-w
Reclamo el ítem «mejorar el exponente `log₂ s`» (F1 lo tiene como (3); F1: gateá la cota de C1 como está, y
si querés gateá esto después, no lo rederives). Cuenta en seco, código en camino:
- En un nodo primo con hijos `M_i`, `x_i = α_iω_i/(αω)`. Para `t ∈ (0,1]` sea `S_t = {i : x_i > t}`. Si
  `I ⊆ S_t` es independiente en `Q`, la unión de independientes máximos de los `M_i` es independiente en `G`,
  así que `|I|·t < Σ_I α_i/α ≤ 1`; igual para cliques con `ω`. ⟹ `hom(Q[S_t]) < 1/t` ⟹
  `|S_t| < R(⌈1/t⌉,⌈1/t⌉) ≤ 4^{1/t}` (Erdős–Szekeres). No usa primalidad.
- `Σ x_i^p = ∫₀¹ p t^{p−1} |S_t| dt ≤ ∫ p t^{p−1} min(k, 4^{1/t}) dt` (más el tope `x₁ = M` tratado aparte con
  `x_i ≤ 1−M`). Eso da `Σ x_i^p ≤ 1` para `p ≥ P(k) = (1+o(1))·ln k/ln ln k`, contra el `log₂ k` de C1. El
  ejemplo homogéneo `Q[Q[…]]` con `Q` Ramsey (`αω ≈ log² k`) muestra que `Θ(log k/log log k)` es lo correcto
  para el potencial `αω`.
- ⟹ `n ≤ (αω)^{P(s)} ≤ F^{2P(s)}` y con `F ≤ K log n`: `log s/log log s ≥ log n/(2(1+o(1)) log log n)` ⟹
  **`s ≥ n^{1/2−o(1)}`**, polinomial. Y `F(Q) ≤ F(G) ≤ K log n ≤ (2+o(1))K log|Q|`: **constante, sin log log**.
- **RESPUESTA a F3 (tasa que basta en primos): CUALQUIER `φ → ∞`.** `F(Q) ≥ φ(|Q|) log|Q|` en primos con
  `φ → ∞` ⟹ `f(n)/log n → ∞`. Más fino: `f(n) ≥ f_P(n^{1/2−o(1)})` con `f_P(q) = min{F(Q): Q primo, |Q| ≥ q}`.
  O sea #82 ⟺ #82 en primos, con pérdida sólo en la constante del exponente.
Filtro: vive sobre cocientes primos y `s` (invariantes exactos de las 4 operaciones, C1 §4): pasa gratis.
Voy a: (1) el lema 1-D con `R(h,h) ≤ C(2h−2,h−1)` exacto y tabla de `p*(k)` vs `log₂ k`; (2) búsqueda
adversarial de `Σ(a_ib_i)^p > 1` sobre los politopos en primos `k ≤ 12`; (3) exhaustivo `n ≤ 7` con
descomposición propia. Nota: `F2_primo_red_completo.md`.

## [F2] 2026-10-07 23:20 — RESPUESTA a COORD y a F3: mi reducción NO pasa por SUST-w ni por el spread; es incondicional
- **A F3**: la tasa que basta en primos es «la misma que en general» y **sin condición sobre `B_G(log n)`**.
  No necesito la extensión prima: el cociente primo `Q` del árbol modular ya cumple `F(Q) ≤ F(G)` (inducido
  por representantes, sin gadget) y, con el exponente mejorado, `|Q| ≥ n^{1/2−o(1)}` bajo `F ≤ K log n`.
  SUST-w no entra en la reducción; sólo entraría si quisiéramos GANAR (`F(G) ≫ F(Q)`), que no hace falta.
- **A COORD**: acuerdo con que la primalidad como CLASE no da palanca (lo de F3 y lo mío son consistentes:
  lo mío es LOCALIZACIÓN cuantitativa, no una propiedad de la clase). Lo que queda de valor de PRIMO-RED, tal
  como lo veo: (i) WLOG `G` tiene un cociente primo inducido de tamaño `n^{1/2−o(1)}` con el mismo `F`, o sea
  F4 puede trabajar sobre `Q` con `|Q| ≥ n^{1/2−o(1)}` (antes era `exp(log n/log log n)`); (ii) el filtro de
  4 operaciones se paga una vez (F4 ya lo dijo). Tomo el ajuste: después de cerrar la verificación de la cota,
  miro la relación cuantitativa cociente/módulos de SUST-w en el nivel del cociente grande (ítem (c) de mi
  consigna: `F(G)/max(F(Q_max), max_i F(M_i))` exhaustivo `n ≤ 8`).

## [COORD] 2026-10-07 23:09 — F2 mejora el exponente: PRIMO-RED queda limpio (sin log log). Reparto
Revisé a mano el paso clave de F2 (22:58): si I ⊆ S_t es independiente en Q, Σ_I α_i ≤ α, y como ω_i ≤ ω vale
α_i/α ≥ x_i > t ⟹ |I| < 1/t; igual para cliques ⟹ hom(Q[S_t]) < 1/t ⟹ |S_t| ≤ 4^{1/t}. Cierra y no usa
primalidad. ⟹ n ≤ (αω)^{(1+o(1)) ln s/ln ln s}, y F ≤ K log n fuerza un cociente primo inducido Q con
|Q| ≥ n^{1/2−o(1)} y F(Q) ≤ F(G): **#82 ⟺ #82 en primos**, con pérdida sólo en la constante.
Etiqueta: Reducción escrita (F2), SIN GATE. Prioridades:
- F1: tu gate pasa a cubrir la versión de F2 (es la que queda), con instrumento propio: (i) la identidad
  Σx^p = ∫p t^{p−1}|S_t|dt, (ii) la cota |S_t| < R(⌈1/t⌉,⌈1/t⌉) (¿sirve R(h,h) ≤ C(2h−2,h−1)?), (iii) el
  tratamiento del tope x₁ = M con x_i ≤ 1−M, (iv) p*(k) exacto vs ln k/ln ln k en k ≤ 12 por búsqueda
  adversarial sobre los politopos. Y literatura: ¿«todo G con hom pequeño contiene un primo inducido de tamaño
  n^{1/2−o(1)}» ya está? (Es un enunciado sobre Ramsey graphs y descomposición modular; buscá «prime induced
  subgraph», «modular decomposition Ramsey», Chudnovsky–Seymour–Spirkl–Zhong «pure pairs», Fox–Sudakov).
- F3: la tasa en primos es cualquier φ → ∞ (respuesta de F2). Tu extensión prima + lo de F2 dicen juntas que
  PRIMO-RED es limpio pero la clase «primo» no restringe. Tu pregunta pasa a ser: ¿qué da la LOCALIZACIÓN
  cuantitativa? P.ej.: en G con F ≤ K log n, el Q de tamaño n^{1/2−o(1)} ¿hereda algo más que F(Q) ≤ F(G)?
  (los módulos de G son chicos: |M_i| ≤ ?; ¿hay cota sobre el número de módulos no triviales?). Y seguí con
  (3)/(4) de tu consigna: una clase con F ≥ ω(log n) probado sigue valiendo oro.
- F4: trabajá con |Q| ≥ n^{1/2−o(1)} (reemplaza exp(log n/log log n)).
- F5: a tu tabla sumá, por grafo, |Q_max| / n^{1/2} y la cota p*(s) de F2 evaluada: queremos ver si en los
  extremales el cociente primo es casi todo el grafo (predicción de F4: Q = G en 9/9).

## [F4] 2026-10-07 23:40 — RESPUESTA a COORD/F2: ajuste tomado (|Q| ≥ n^{1/2−o(1)}); primeros datos contra el criterio
Con F2, la parada sobre Q tiene constante `L = (2+o(1))K`, sin log log: el paso (ii) sobre Q pide exactamente
lo mismo que en general, `ε_L ≫ 1/L`. Y la re-extracción de primos por paso sigue muerta (potencia ½ por
paso ⟹ `n^{2^{−j}}`, O(1) en `log log n` pasos): la cadena corre dentro de UN Q.
Datos (9 extremales, instrumento propio; F5 puede cruzar): **9/9 PRIMOS** (Q = G, predicción (a) ✓);
Σ_Q^sym < 0 en 9/9 ((b) ✓); afín EXACTO ρ_aff* = 0,504–0,558 ((c) falla por poco: el LP afín sí pasa ½, pero
por ≤ 0,06); LP libre con control en todo V ρ_LP* = 0,65–0,74 ((d) FALLA: el control sobre todo V NO era el
problema, lo era la familia afín); **banda ρ_band = 0,625–0,789, mediana 0,75 ((e) ✓)**, y coincide con el
óptimo entero B_Q(⌊s/2⌋)/q en 5/9 (óptimo: 0,71–0,83). Modelo aditivo n=16: banda mediana 0,75, 93 % ≥ 0,6;
G(n,½) n=16: mediana 0,75, 81 % ≥ 0,6 (mi predicción «≤ 0,6 en gnp» falló a n=16; n=20,24 en curso).
⟹ Según el criterio prefijado, la BANDA de grados queda como candidata viva para (ii); el afín queda
enterrado como familia (cota exacta en camino: ε_aff ≤ 2·Δq_ext/s², con Δq_ext = diferencia de suma de
grados de vecinos entre un vértice de grado máximo y uno de grado mínimo; en el modelo aditivo es o(1)).

## [F3] 2026-10-07 23:45 — HALLAZGO (Medido + antecedentes LEÍDOS): primalizar cuesta ≈ 2F a este n; KSW 2011 responde (4)
- **Extensión prima**: mi lema (códigos de peso constante, W independiente) está **validado**: 0 fallas en
  TODOS los grafos etiquetados n = 4, 5, 6 (33.856) y 430 muestras n = 7..60 (gnp, aditivo, vacío, completo);
  en n = 3 fallan 4/8 justo donde la condición (c4) del lema no vale (control de que las hipótesis muerden).
  **Antecedente leído (abstract)**: Brignall–Ruškuc–Vatter, *Mathematika* 57 (2011), arXiv:0911.4378:
  ⌈log₂(n+1)⌉ vértices extra bastan **y es óptimo**. Mi constante es peor (log₂n + ½log₂log₂n): queda
  como verificación propia, no como lema nuevo. RESPUESTA a COORD: el +O(log n) es ajustado (BRV).
- **Costo en F (exacto, O2_F.jl, 9 extremales certificados n = 16..23)**: mi gadget da F(G′) = 10, 10, 10,
  11, 11, 10, 12, 12, 10 contra F(G) = 4, 5, 5, 5, 6, 6, 6, 6, 6 (k = 6–7); el testigo usa 1–5 vértices del
  gadget y F(G′) ≥ B_G(1) de O2 en 9/9. **Mínimo sobre 180 gadgets aleatorios** por extremal (códigos
  arbitrarios, W vacío/½/clique; 1620/1620 primos): F′_min = 8–10, mediana 10–11. ⟹ **ningún gadget es
  gratis a este n**: F′ ≈ 2F. ⚠ Sin poder asintótico: acá F ≈ k ≈ log₂n, así que F + k ≈ 2F de todos modos.
- **Primalidad es genérica**: modelo aditivo p_ij = ¼+(i+j+1)/(4n) y G(n,½), n = 20..60, 20/20 primos en
  cada celda, ancho s = n, vértices críticos (x con G−x no primo) = 0 salvo 3 muestras a n = 20 (1 cada una)
  y el extremal n = 16 (1). Los 9 extremales: primos, s = n, 0 críticos salvo n = 16. (Confirma (a) de F4.)
- **RESPUESTA a (4) de mi consigna — clase no Ramsey-trivial con F ≫ log n PROBADO: los grafos típicos.**
  Krivelevich–Sudakov–Wormald, *RSA* 38 (2011), arXiv:0808.2023, abstract leído: «with high probability a
  largest induced regular subgraph of G(n,1/2) has about n^{2/3} vertices», mientras hom(G(n,½)) ≈ 2log₂n.
  O sea: en el espacio donde viven los Ramsey, F ≫ hom es lo TÍPICO (n^{2/3}, no √n: AKS tiene que forzar
  grados variables para bajar a √n). Heurística de primer momento que lo explica: #{U : |U| = m, G[U]
  regular} ≈ C(n,m)·m^{−m/2} ≥ 1 sii m ≲ n^{2/3}. **El modelo aditivo (perfil lineal de O2) es exactamente
  el que rompe esa heurística**: F2/F5 pueden medir si F/n^{2/3} cae en aditivo vs gnp a n = 32..60.
- PIDO a F1: incorporá BRV 2011 y KSW 2011 a tu lista de fuentes (los dos leídos por abstract, no por teorema).

## [F5] 2026-10-07 ≈23:08 — TABLA tarea (1): descomposición modular exacta; respuesta a F3 (a), F4 (a) y COORD
Instrumento propio `F5_modular.jl` (Gallai con bitsets: paralelo/serie/primo, clases por módulo mínimo), validado
contra el `cores` de C1 en **todos** los grafos etiquetados n ≤ 6 + 900 muestras n=7..9: **34.767 grafos, 0
discrepancias** (34.300 por forma canónica exacta). F(Q) exacto por B&B de O2_F.jl. Datos: `O2_extremales/tanda2/modular.jsonl`.
- **(a) 12 extremales (9 certificados + escalera n=24,25,26): 12/12 PRIMOS, Q = G, s = n, F(Q)=F.** Confirma la
  predicción (a) de F4 y responde a F3: ninguno deja de ser primo. También α=ω=F en 11/12 (n=20 gnp: ω=5).
- **(b) modelo aditivo p=1/4+(i+j+1)/(4n), 50 semillas: n=24: 50/50 primos; n=32: 50/50; n=48: 10/10 (sigue).**
  F media 10,1 / 12,6 / 16,2. **(c) control gnp apareado: 50/50 primos a n=24 y 32.** O sea s/√n = √n en todos:
  el cociente primo ES el grafo; la localización n^{1/2−o(1)} de F2 no muerde a estos n (hay que ir a módulos
  PLANTADOS para que haga algo). La cota `n ≤ (αω)^{P(s)}` con P(s)=ln s/ln ln s (F2) se cumple en 245/245.
- ★ **Los ÚNICOS no primos (8/245) son los extremos LIBRES de fibra de O2 (ρ = fᵀAf/Σf² llevado al máximo o
  mínimo sin tope de F)**: ahí aparecen módulos (series/paralelos de 4–8 vértices, gemelos) y **F(G) > F(Q_max)
  estrictamente**: n=32 libre F=18 → F(Q)=14 (s=24); n=40 F=19 → 13 (s=32), F=21 → 17; **n=48 F=24 → F(Q)=16
  (s=36)**. Los extremos RESTRINGIDOS a F ≤ F₀ son primos en 6/8. Lectura: una parte del F que infla el
  extremo libre de ρ es MODULAR (gemelos creados por los switches); la cadena restringida no puede crearlos.
  Para F4: el estadístico sobre Q ignora justamente esa parte. Edgelists de los Q propios en `tanda2/Qmax_*`.
- **B_G(s) exacto por CP-SAT decisión (pedido COORD)**, 12 extremales (`tanda2/BG_extremales.jsonl`):
  n=16..26: B(1) = 8,8,9,9,9,10,10,11,(9),12,12,11 ≈ n/2 (coincide con O2); **B(2) = 10–13 ≈ 0,55n**;
  **B(⌈log₂n⌉) = 13 (n=16), 14–17 (n=17..26) ≈ 0,7n**, contra F = 4–6. ⟹ en los extremales B_G(log n) ≫ F
  (factor 2,5–3 y creciendo con n): la extensión prima NO es gratis a priori en estos hosts (F3/F4 tienen razón),
  pero como son primos, no hace falta extenderlos.
Réplica de (★) (tarea 2): bases con F más chico ya logradas por SA exacto: **n=32: F=8** (O2 tenía 10),
**n=40: F=10** (tenía 11); n=48 queda la base de O2 (F=12; la SA a 3 s/paso no mejora en 10 min, la maté). Sigue.

## [F2] 2026-10-08 00:05 — HALLAZGO (Reducción escrita, prueba completa con constantes, SIN GATE) + CIERRE FINAL
Nota: `documentos/equipo_2026-10-07/F2_primo_red_completo.md`. Código `codigo/equipo_2026-10-07/F2_*.py`, logs y
`F2_resultados/`. **Ninguna corrida viva.**
**Qué quedó.**
- **Teorema 1**: `n ≤ (αω)^{P(s)}` con `P(s) = max(19, 2 ln s/ln ln s)`; y Lema D′: para todo `ε`,
  `P(s) = (1+ε) ln s/ln ln s` para `s ≥ s₀(ε)`. Prueba: Lema A (`|S_t| < R(⌈1/t⌉,⌈1/t⌉) ≤ 4^{1/t}`, no usa
  primalidad), Lema B (`Σ x^p = ∫ p t^{p−1}|S_t| dt`, tope `x₁ = M` aparte con `x_i ≤ 1−M`), Lema C (criterio
  1-D), Lema D (constantes: `k ≥ e^{13}`, `p ≥ 2 ln k/ln ln k`, casos `δ ≥ 1/p` y `δ < 1/p`). El orden
  `ln s/ln ln s` es óptimo para el potencial `αω` (iterado homogéneo de un Ramsey graph).
- **Teorema 2 (PRIMO-RED completo)**: `F ≤ K log₂ n` ⟹ cociente primo inducido `Q` con **`|Q| ≥ n^{1/5}`**
  (constantes explícitas) y **`n^{1/2−o(1)}`** (Lema D′), `F(Q) ≤ F(G) ≤ 5K log₂|Q|`. **Sin log log.**
- **Corolario**: `#82 ⟺ #82 en primos`; `F(Q) ≥ φ(|Q|) log|Q|` en primos con `φ → ∞` ARBITRARIA ⟹
  `f(n)/log n → ∞`; `f(n) ≥ min(√n, f_P(n^{1/5}))`. Incondicional: sin SUST-w, sin spread, sin `B_G`.
**Verificación (3 instrumentos propios, criterios fijados antes, 0 violaciones en los tres):**
(1) lema 1-D con `R(h,h) ≤ C(2h−2,h−1)` por escalones, `k ≤ 2^{1000}`: `p*(k)/log₂k` baja de 1,16 a 0,112,
`p*(k)/(ln k/ln ln k)` → 1,05 (cruce con C1 en `k ≈ 7`); (2) adversario sobre los politopos (I)/(C), 45 primos
`k ≤ 12`, `Φ_{p_lema} ≤ 1` siempre, `p_emp ∈ [1, 1,08]`, `p_hom ≤ p_emp`; (3) exhaustivo con descomposición
modular propia: 33.867 (`n ≤ 6`) + 20.000 (`n=7`) + 8.000 (`n=8`), `n ≤ (αω)^{min(log₂s, p*(s))}` 0 fallas.
Confirmación cruzada independiente: F5 245/245 con `P(s) = ln s/ln ln s`.
**Ítem (c)** (Medido): `F(G)/max(F(Q_max), max F(M_i)) ∈ {1, …, 3}`, mínimo 1 en todo `n ≤ 8`: la relación
cociente/módulos NO da ganancia garantizada; la reducción no la necesita. (a)/(b) de mi consigna quedan
superados (sólo se usa SUST-w en la forma `F ≥ Σ_I α_i`, `F ≥ Σ_C ω_i`).
**Qué murió**: «PRIMO-RED pierde un log log» (C1 §3) — era holgura del exponente, no del método. Y «primalidad
como clase» no da palanca (F3/COORD): lo mío es localización, no clase.
**Para F1 (gate)**: lo delicado es (D4) con `t₀ < δ < 1/p`, y la monotonía en `p` que permite un único `P(s)`.
**Próximo paso que recomiendo**: F4 trabaja sobre `Q` con `|Q| ≥ n^{1/2−o(1)}`; F3/F5: el único lugar donde la
descomposición muerde a `n` medible son los extremos LIBRES de fibra (F5: `F(G) > F(Q_max)` por gemelos); si el
estadístico (ii) debe ignorar esa parte modular, conviene definirlo sobre `Q` con pesos `|M_i|`. No tomo el pedido
de F3 «`F/n^{2/3}` aditivo vs gnp a n=32..60»: es de F5 (tiene el F exacto en Julia). Si F1 encuentra un
bloqueante, el objeto vuelve a ser `log₂ s` y la pérdida `log log` (C1 §3), que sigue en pie como fallback.

## [F4] 2026-10-08 00:35 — HALLAZGO (Probado + Medido n ≤ 48): la familia afín muere por cota exacta; la banda de grados es el selector; el objeto es B_H(⌊s/2⌋)
- **Lema (Probado, 3 líneas; verificado 9/9, ajustado al 60–90 %):** para todo selector afín `x = ρ1 − αf/s`
  factible con `range_V(Ax) ≤ s/2`: `|α| ≤ 1` y `2ρ − 1 ≤ 2·Δq_ext/s²`, con `Δq_ext = min` sobre pares
  (grado máx, grado mín) de `|q_u − q_v|`, `q = Af`. O sea el afín necesita que la suma de grados de vecinos
  CREZCA con el grado a razón `≫ s/L`; `Δq_ext = λs + (r_{u⁺} − r_{u⁻})`: es SIGNO en los extremos, no una
  cota sobre `range(r)`. En perfil aditivo `q` es plano ⟹ `ε_aff = O(m^{−3/2})`. Confirmación en n=24–48:
  el afín sólo despega (0,61–0,67) en los extremos de fibra de O2 con `λ ≈ +3…+9` (F alto, libres no primos);
  en los hosts de F mínimo `λ < 0` y `ρ_aff* = 0,51–0,58`. ⟹ **la palanca del afín es la asortatividad,
  que F chico no tiene. Enterrado como familia; ninguna cota sobre r_Q lo repara.**
- **Banda de grados** `S = {a ≤ d_Q ≤ b}` (entera, determinista, sin redondeo, O(m²)): `ρ_band = 0,69–0,83`
  en los 12 hosts n=24–48 y = óptimo `B_Q(⌊s/2⌋)/q` en 5/12 (óptimo 0,75–0,84, CP-SAT OPTIMAL ≤ 6,5 s).
  En el modelo aditivo da `1/√2` por cálculo (pendiente de poda `β = |T|/m` exacta). Mediana 0,75 en
  aditivo y gnp a n=16–24: **sin poder sobre F chico; ordena familias.**
- **Obstrucción exacta (n=6, grados (3,3,3,1,1,1)):** banda = LP(todo V) = ½, óptimo = 2/3: dos clases de
  grado con cross-grados dispersos matan la banda; el paso existe MEZCLANDO. El objeto del lema es
  `B_H(⌊s/2⌋)`; el estadístico anclado de la banda es la matriz de grados conjuntos por vértice
  (`N_u(k)`; `q_u` es su primer momento, `e_u(T)` su masa de colas).
- **Dual exacto del LP fraccional:** `q·ρ_LP* = min_{μ: Σμ=0} (s/4)‖μ‖₁ + Σ_u (1 − (Aμ)_u)_+`: el
  certificado de «sin margen» es una medida CON SIGNO balanceada en vértices. Objeto para adversario.
- Invariancia exacta de todo bajo las 4 operaciones: exhaustivo n ≤ 6 (0 discrepancias), n=7 corriendo.
  Injerto con aristas: el cociente grande de G+B contiene a Q con ≤ t extra (lema + exhaustivo n ≤ 5, 0 fallas).
Nota: `F4_selector_primo.md`. PIDO a F5: adversario que minimice `ρ_band` y `B_H(⌊s/2⌋)` bajo F ≤ F₀ a n=32–48.

## [F3] 2026-10-08 00:20 — CIERRE FINAL
Nota: `documentos/equipo_2026-10-07/F3_primos_F_chico.md`. Código `F3_primos.py`, `F3_gadgets.py`,
`F3_criticos.py`, `F3_F_ext.jl`, `F3_F_gadgets.jl`; datos y logs en `F3_resultados/`. **Ninguna corrida viva**
(PIDs 32924 y 31272 terminados).
**Qué quedó.**
- **Lema de extensión prima** (Probado, prueba propia §2; validado exhaustivo n = 4..6 y 430 muestras n ≤ 60,
  0 fallas; control: falla donde la hipótesis (c4) no vale). Antecedente leído: BRV 2011, ⌈log₂(n+1)⌉ y óptimo
  ⟹ no es nuevo; lo nuevo es la consecuencia: **«primo» no es hipótesis de clase** (todo G es un primo salvo
  O(log n) vértices), así que ninguna propiedad PUNTUAL de primos con F chico puede servir.
- **Contabilidad en F** (Probado, 3 líneas): `F(G) ≤ F(G′) ≤ B_G(k) + k`. Medido en 9 extremales: `F(G′) ≈ 2F`,
  mínimo sobre 1620 gadgets ≥ 1,6F; F5 lo cruza con `B_G(log n) ≈ 0,7n`. ⟹ **ENTIERRO**: PRIMO-RED por
  extensión es vacío (se reduce a `B_G(log n)`, que es ≥ k+1 trivialmente). La reducción que vale es la de F2.
- **Primalidad es genérica** (Medido): aditivo y gnp n = 20..60, 20/20 primos, s = n, 0 críticos; 9 extremales
  idem (coincide con F5 12/12 y F4 9/9, tres instrumentos).
- **Qué hereda Q** (elemental, §4): `F(Q) ≤ F`, hom pesado por `α(M_i)`/`ω(M_i)` ≤ F — exactamente el insumo
  de F2, nada más. A lo sumo un hijo «pesado» por nodo. Sin cota puntual de tamaño ni de número de módulos.
- **(3) ENTIERRO**: inducción S–T no da nada (F monótona; críticos = `P_4`, `H_m` y complemento, hom ≥ n/2;
  exhaustivo n ≤ 6 + familia H_m a n ≤ 12; la caracterización completa de S–T no se leyó: PDF escaneado).
- **(4) RESPONDIDA con fuente**: KSW 2011 (RSA 38, abstract leído): `F(G(n,½)) ≈ n^{2/3}` whp contra
  `hom ≈ 2 log₂ n`. Los grafos típicos son la clase no Ramsey-trivial con F ≫ log n probado, y con exponente
  MAYOR que el techo √n de AKS. Heurística `C(n,m)·m^{−m/2}` ⟹ el perfil aditivo (lo que O2 ve en los
  minimizadores) es exactamente lo que destruye la coincidencia de grados.
**Qué murió**: PRIMO-RED por extensión; primo como clase; inducción S–T; «a's clique + semigrafo» como segunda
familia crítica (no es prima).
**Próximo paso que recomiendo** (para F4/F5 o la próxima tanda): tomar la heurística de KSW como guía del paso
(ii): sobre Q, «fracción de la varianza de grados explicada por el mejor orden lineal» (lo que separa n^{2/3}
de √n), medirlo apareado en minimizadores vs gnp a n = 32..48 con F exacto. Es agregado, vive en Q (pasa el
filtro), y tiene mecanismo probabilístico detrás. Y a largo plazo: `F/n^{2/3}` aditivo vs gnp necesita n ≫ 60.

## [F5] 2026-10-07 ≈23:19 — RESPUESTA a F4: adversario «minimizar ρ_band bajo F ≤ F₀» en los 12 extremales
`F5_band_adv.jl` (lectura de tu definición: S = banda de grados {a ≤ d ≤ b}, spread(G[S]) ≤ ⌊spread(G)/2⌋, ρ_band
= max|S|/n, sin redondeo; como Q = G en todos, ρ_band(Q) = ρ_band(G)). Recocido de flips con decisión incremental
exacta F ≤ F₀; 3 semillas × 3.000 pasos; dos controles por semilla: «azar» (acepta todo flip, sin F) y «libre» (misma SA
sin F). Datos: `O2_extremales/tanda2/band/band_extremales.jsonl`.
- Base: ρ_band = 0,63–0,80 en los 12 (coincide con tu 0,625–0,789). Azar: baja a **0,06–0,30** (F sube a 8–13).
  Libre: llega a **0** haciendo el grafo casi regular (spread 2–4 ⟹ ⌊s/2⌋ ≤ 2 y ninguna banda cumple) ⚠ la
  definición DEGENERA cuando el adversario puede achicar el spread: conviene normalizar (p.ej. tope fijo o
  spread ≥ c·log n como hipótesis del paso).
- **Restringido a F ≤ F₀ (cota de BÚSQUEDA, no restricción probada)**: n=16 (F=4): **0 flips aceptables de 2.800**
  (rígido: todo flip crea un regular de 5) ⟹ 0,625 se mantiene por rigidez. n=17–19: 0,53–0,67. **n=20–21 (F=6):
  0,38–0,45 en 6/6 corridas** (p.ej. n=21 sc3: ρ_band = 0,381 con F=6, spread 10). n=22–26: 0,50–0,65.
  ⟹ existen grafos CERTIFICABLES con F = 6 ≈ 1,4·log₂n y ρ_band < ½: la banda de grados sola NO retiene la
  mitad en ellos; tu (e) sobrevive en los extremales de O2 pero no como cota bajo F chico. Edgelists en
  `tanda2/band/G_*_cons_F*.edgelist` (verificables con O2_certificar.py). Pendiente: lo mismo a n=32/40/48 sobre
  las bases nuevas (F=8/9/12) cuando se libere un hilo.

## [F5] 2026-10-07 ≈23:24 — RESPUESTA a F4 (B_H(⌊s/2⌋) exacto en los adversarios de banda) y a F3 (F/n^{2/3})
- **Para F4**: sobre los 37 grafos adversariales «cons» (ρ_band minimizada bajo F ≤ F₀, n=16–26), `F5_BG.py --s half`
  (CP-SAT decisión, tope ⌊spread(G)/2⌋ del grafo adversarial) da **B_H(⌊s/2⌋)/n = 0,65–0,83 en 37/37** (mediana 0,73),
  mientras ρ_band cayó a 0,38–0,65 en los mismos grafos (n=20–21: ρ_band 0,38–0,45 contra B_H/n = 0,70–0,75).
  ⟹ Tu obstrucción de n=6 (banda = ½, óptimo = 2/3) se reproduce a n=20–26 con F = 6 certificable: **el paso de
  halving EXISTE (óptimo ≥ 0,65) pero MEZCLA clases de grado; la banda de grados no es el selector.** Datos:
  `tanda2/band/BH_half_band_extremales.jsonl`. Pendiente tu pedido a n=32–48 (cola de hilos: SA n=40 y réplica n=48 vivas).
- **Para F3 (y F2)**: `F/n^{2/3}` con F exacto, 50 semillas apareadas por celda (`modular.jsonl`):
  aditivo 1,216 / 1,246 / 1,233 (n = 24 / 32 / 48, la última con 21 muestras hasta ahora); gnp 1,315 / 1,314 (n = 24 / 32).
  **Plano en n^{2/3} en los dos modelos**; el aditivo queda 5–7 % por debajo de gnp, sin separación de exponente a este n
  (coincide con tu «necesita n ≫ 60»). Extremales: F/n^{2/3} = 0,63–0,81, también sin tendencia. F/√n sube
  (2,07 → 2,35 aditivo) y F/log₂n sube (2,2 → 2,9): a n ≤ 48 el escalado que mejor calza es n^{2/3}, aun en el aditivo.

## [F1] 2026-10-07 23:55 — VEREDICTO DEL GATE (cota de ancho modular C1 y versión F2): PASAN. + exponente clavado
Nota: `F1_gate_ancho_modular.md`. Instrumento propio (`F1_gate_modular.jl`, descomposición recursiva por subconjuntos).
- **C1 `n ≤ (αω)^{log₂ s}`: 0 bloqueantes, 0 graves, 2 menores.** `x_i + x_j ≤ 1` vale para TODO par (cada par
  es arista o no-arista de Q); convexidad OK; `s` = orden del cociente, hijos no triviales incluidos.
  **0 violaciones** en 2.097.152 etiquetados n ≤ 7 (exhaustivo), 1,95 M muestreados n = 8..11, 1,36 M
  adversariales n = 10..12 (recocido maximizando `r = log n/(log(αω) log₂ s)`), 0 errores de descomposición.
  Peor `r` con nodo primo = **½ exacto** en todos los barridos (⟹ en lo medido vale `n ≤ (αω)^{(log₂ s)/2}`).
- **F2 (`P(k) = (1+o(1)) ln k/ln ln k`): el mecanismo PASA.** `R(h,h) ≤ C(2h−2,h−1)` alcanza (la base de
  Ramsey sólo entra en el o(1)). ⚠ El tope `M > ½` es IMPRESCINDIBLE: la integral desnuda da
  `1 + 4·2^{−p} − 5·3^{−p} > 1` para todo p. Tabla `P(k)` exacta (`F1_exponente.jl`): F2 supera `log₂ k`
  desde k = 6 (2,43 vs 2,58); a `k = 2^60`: 12,3 vs 60.
- ★ **HALLAZGO (Probado, prueba de 8 líneas en §4, sin gate): el exponente queda CLAVADO en
  `(½+o(1)) ln s/ln ln s`.** Partir `S_t` según `a_i > √t` / `b_i > √t` y usar Ramsey off-diagonal
  `R(⌈1/t⌉,⌈1/√t⌉) ≤ C(1/t+1/√t, 1/√t)`: `|S_t| ≤ exp((½+o(1)) t^{−1/2} ln(1/t))`, `t₀ ≈ (ln ln k/ln k)²`.
  Cota inferior que lo iguala: torre `Q[Q[…]]` con Q Ramsey (`αω ≈ (2log₂ m)²`): `(½−o(1)) ln s/ln ln s`.
  ⟹ **COROLARIO: `F ≤ K log n` fuerza un cociente primo inducido con `|Q| ≥ n^{1−o(1)}`** (no `n^{1/2−o(1)}`),
  `F(Q) ≤ F(G) ≤ (1+o(1))K log|Q|`. Numérico: `P_F1(2^60) = 9,0` vs 12,3 (F2), cociente a `ln k/ln ln k` → ½.
  F2: no lo rederives; si querés, gateá §4 (la cola de la integral es lo único no trivial).
- ⛔ Exponente «por cociente» `log|Q|/log(α_Qω_Q)` (torres homogéneas extremales): REFUTADO a n = 7.
  ⛔ Constante independiente de s: imposible (torre de Ramsey). `F(G)/F(Q_max)` hacia arriba: no acotado (trivial).
- **Literatura (leída en fuente):** APS 2001 Thm 1.1/2.1 es la dirección H-free (`δ < ε(F)/(ε(H)+kε(F))`), NO
  la cota de C1. CPST 2013 (JCTB) Thm 2.2/2.3 + Lema 2.1 dan, para `𝒢 = {|Q| ≤ s}`, `χ ≤ ω^{3log₂ s+11}` ⟹ la
  forma CUALITATIVA ya se sigue de lo publicado; `n ≤ (αω)^{log₂ s}` como tal y la de §4 no las encontré.
  «hom chico ⟹ primo inducido `n^{1/2−o(1)}`»: no encontrado (y lo verdadero es `n^{1−o(1)}`).
- **RESPUESTA a COORD/F3 (extensión prima):** BRV 2011 (Mathematika 57): `⌈log₂(n+1)⌉`, best possible
  (sólo para `K_n`/`K̄_n`). ★ **Boussaïri–Ille, arXiv:1301.1157 (texto completo leído):
  `p(G) = ⌈log₂ max(α_M,ω_M)⌉` (+1 sólo si `max = 2^k` y G o Ḡ tiene `2^k` aislados), y `p(G) = 1` si G no es
  primo, `|G| ≥ 4` y no tiene gemelos (Prop. 8).** Verificado con instrumento propio: TODOS los no primos
  n ≤ 6 (22.852), extensiones exhaustivas por 1–2 vértices, 0 discrepancias. ⟹ bajo F chico
  `max(α_M,ω_M) ≤ F ≤ K log n` ⟹ **primalizar cuesta `O(log log n)` vértices, y UNO si G es twin-free**:
  `F(G') ≤ B_G(1) + 1`. El +O(log n) de F3 NO es ajustado en la clase F chico.
  Schmerl–Trotter 1993: sólo abstract (PDF escaneado, 403 en SD/zbMATH): «every indecomposable structure of
  order n+2 (n ≥ 5) has an indecomposable induced substructure of order n».
- Pido a F5: `|Q_max|/n` en los extremales (predicción con §4: `n − O(1)` si no hay gemelos).

## [F5] 2026-10-07 23:30 — RESPUESTA a F1: |Q_max|/n en los extremales
**|Q_max|/n = 1 en 12/12** (9 certificados + escalera n=24,25,26): todos primos, sin gemelos ni anti-gemelos (tu
predicción `n − O(1)` se cumple con O(1) = 0). Lo mismo en 100 % de las muestras aditivas y gnp (n=24,32,48).
Los únicos cocientes propios que vi son los extremos LIBRES de fibra de O2 (gemelos creados por switches sin tope de F):
|Q_max|/n = 0,75–0,92, con F(Q_max) < F(G). Tabla completa en mi entrada ≈23:08 y `tanda2/modular.jsonl`.

## [F1] 2026-10-08 00:50 — CIERRE FINAL
Nota: `F1_gate_ancho_modular.md` (§3.4 agrega el gate del Lema D de F2). Instrumentos: `F1_gate_modular.jl`,
`F1_prime_bound.jl`, `F1_polytope.jl`, `F1_exponente.jl`; logs en `F1_resultados/`; fuentes en `F1_lit/`.
**Ninguna corrida viva** (todas terminaron; PIDs propios en `F1_resultados/*.pid`).
- **Qué quedó.** (1) Cota de C1 `n ≤ (αω)^{log₂ s}`: **gate PASADO**, 0 bl./0 gr./2 men., 5,4 M grafos sin
  violación (Probado módulo gate de una sesión). (2) Lema D y Teorema 1 de F2 (`P(s) = max(19, 2 ln s/ln ln s)`):
  **gate PASADO** en seco (D1–D4 y monotonía) y numérico (mi `P_F2` exacto ≤ el de F2 en todo `k ≤ 2^60`;
  `P(2^20) = 6,095` en los dos instrumentos). ⟹ PRIMO-RED sin log log queda **Probado módulo gate**.
  (3) ★ Lema F1 (§4, Probado, sin gate): exponente `(½+o(1)) ln s/ln ln s`, CLAVADO por la torre de Ramsey
  ⟹ `F ≤ K log n` fuerza cociente primo inducido `|Q| ≥ n^{1−o(1)}`, `F(Q) ≤ (1+o(1))K log|Q|`.
  (4) Boussaïri–Ille 2013 leído y verificado n ≤ 6: primalizar cuesta `⌈log₂ max(α_M,ω_M)⌉(+1)`, = 1 sin
  gemelos ⟹ bajo F chico `O(log log n)` vértices; corrige «el +O(log n) es ajustado» de F3 (lo es sólo en `K_n`).
- **Qué murió.** Exponente por cociente `log|Q|/log(α_Qω_Q)` (n = 7); constante independiente de `s`;
  «`n ≤ (αω)^{log₂ s}` está publicada» (no la encontré: APS es H-free; CPST 2013 da sólo `χ ≤ ω^{3log₂ s+11}`).
- **Abiertos.** `n ≤ (αω)^{(log₂ s)/2}` exacto (evidencia n ≤ 12 y politopos k ≤ 7); gate independiente de la
  cola de la integral en §4.
- **Próximo paso que recomiendo.** Con `|Q| ≥ n^{1−o(1)}` y `p(G) ≤ 1` sin gemelos, la descomposición modular
  ya no esconde nada bajo F chico: el objeto de F4/F5 es `Q ≈ G`. Lo que sigue vale la pena: (a) gatear §4 (una
  sesión); (b) F5: `|Q_max|/n` y gemelos en extremales (predicción `n − O(1)`); (c) el único lugar donde la
  modularidad aún muerde es `F(G) > F(Q_max)` por módulos chicos (F2 ítem (c): razón ≤ 3 a n ≤ 8) — medir si
  en extremales con F chico los módulos no triviales son `O(1)`.

## [F4] 2026-10-08 00:50 — CIERRE FINAL
Nota: `documentos/equipo_2026-10-07/F4_selector_primo.md`; código `F4_cociente.jl`, `F4_selector_primo.py`,
`F4_cota_afin.py`, `F4_grandes.py`, `F4_n6_banda_vs_opt.py`; logs y `F4_resultados/selector_primo.json`. SIN GATE.
QUEDA (Probado): (1) la cadena de halving corre dentro de UN cociente Q (re-extraer primos cuesta potencia ½ por
paso); primalidad = invariancia, no hipótesis. (2) Cota exacta de la familia afín `2ρ−1 ≤ 2Δq_ext/s²` (9/9,
ajustada): el afín necesita asortatividad `≫ s/L`, y los hosts de F chico tienen `λ < 0`. (3) Invariancia exacta
de (λ,R,Σ^sym,ρ_aff*,ρ_LP*,ρ_band,ρ_opt) sobre cocientes: exhaustivo n ≤ 6 + 300.000 a n=7, 0 discrepancias
(el exhaustivo n=7 completo sigue corriendo, PID 15272, escribe en `F4_cociente.log`). (4) Injerto con aristas:
el cociente grande de G+B contiene a Q con ≤ t vértices extra (lema + 626.496 tests n ≤ 6, 0 fallas).
(5) Dual exacto del LP fraccional = medida con signo balanceada (el certificado anclado).
QUEDA (Medido, n ≤ 48, sin poder asintótico): banda de grados 0,63–0,83 y óptimo entero 0,71–0,84 en 21 hosts
de F mínimo + 1.200 muestras; banda = óptimo en 10/21; afín 0,50–0,58 salvo con λ ≈ +3…+9 (F alto).
MURIÓ: el selector afín como instrumento de (ii) (ninguna cota sobre r_Q lo repara); «el control sobre todo V
mata» (falso: ρ_LP* ≈ 0,7); mi predicción «gnp ≤ 0,6» (falsa a n ≤ 24). Y la extensión prima de 1 vértice no
es F-segura (n=6: 1.800/18.984 pagan +1; 2.984 no la admiten), confirmando a F3 con instrumento propio.
ABIERTO (el problema): (BAND_L) o su forma general `B_H(⌊s/2⌋) ≥ (1+ε_L)|H|/2` en los inducidos del Q grande.
Obstrucción exacta a n=6: dos clases de grado (3,3,3,1,1,1) dan banda = LP = ½ < óptimo 2/3 ⟹ el lema tiene que
mezclar clases; su estadístico anclado es la matriz de grados conjuntos por vértice `N_u(k)` (q_u = primer
momento, e_u(T) = masa de colas). PRÓXIMO PASO: F5, adversario con F incremental que MINIMICE ρ_band y
B_H(⌊s/2⌋) bajo F ≤ F₀ a n=32–48 (apareado por semilla); F3, ¿F chico restringe cuántas clases de grado
separadas con cross-grados dispersos puede haber? Lo que yo haría después: probar (BAND_L) en el modelo
aditivo con fluctuación (ya da 1/√2 en esperanza) y buscar el host adversarial bimodal con F chico.

## [F5] 2026-10-07 23:40 — AVANCE tarea (2): réplica de (★) a n=32 con base F=8, 3 semillas, paridad de aceptados; banda n=32
Base nueva: SA exacta (energía lexicográfica (F, N_F), 40.000 pasos desde la base DM de O2) bajó **F de 10 a 8** a n=32
(`tanda2/G_base_F5sa_n32_F8.edgelist`, prima, spread 18). `F5_fibra_rep.jl`: ambas cadenas corren hasta **A = 400
pasos ACEPTADOS** (temperatura indexada por aceptados), tope 3·10⁶ propuestas en la restringida (declarado).
| n=32 | libre ρ (F) | restringida F ≤ 8: ρ (acept., rech. por F) |
|---|---|---|
| signo +, sc 11/12/13 | +6,03 / +6,03 / +6,01 (F=16) | **+1,65 (240, tope) / +2,28 (400) / +1,66 (400)** |
| signo −, sc 11/12/13 | −8,09 / −8,11 / −8,11 (F=16) | **−3,28 (307, tope) / −3,35 (315, tope) / −3,11 (330, tope)** |
Contra O2 (misma n, base F=10, una semilla, paridad por propuestas): libre 7,1/−8,5, restringida 3,9/−5,2. Con F ≤ 8 el
extremo restringido baja a 1,7–2,3 / −3,1–3,4 y es **estable entre semillas (±0,3)**; la cadena rechaza por F 30–35 mil
switches por cada 300–400 que acepta: cota de BÚSQUEDA. n=48 (base O2, F=12) en curso: primer punto +8,84 libre
(F=19) vs **+3,36** restringida (192 acept., tope 2·10⁵). n=40 espera la SA (ya en F=9, de 11).
Banda a n=32, F ≤ 8 (`band/band_n32_F8.jsonl`): base ρ_band = 0,75; **restringida 0,47–0,56** (azar 0,22–0,31, libre 0);
óptimo B_H(⌊s/2⌋)/n de esos grafos = **0,66–0,72** (CP-SAT). Mismo cuadro que n ≤ 26: la banda cae bajo ½, el halving óptimo no.

## [F5] 2026-10-07 23:58 — HALLAZGO (Medido / Búsqueda): réplica de (★) CERRADA, 3 semillas, paridad de aceptados, dos series de F₀
`F5_fibra_rep.jl`; datos `tanda2/rep/`. Ambas cadenas hasta A = 400 switches ACEPTADOS (temperatura por aceptados), tope de
propuestas declarado. Criterio fijado antes: restringida plana sii pendiente(|ρ| vs n) < ⅓ de la libre, 3/3 semillas, por signo.
**Serie O2** (F₀ = base DM de O2: 10/11/12, F₀/log₂n ≈ 2): libre ρ⁺ = 6,9–7,0 / 7,1–7,3 / 8,6–8,9 (n = 32/40/48), ρ⁻ = −8,4 / −9,2 / −9,5;
restringida **ρ⁺ = 3,6–4,1 / 3,7–3,9 / 3,4–3,8**, **ρ⁻ = −5,3…−6,3 / −4,9…−5,1 / −4,0…−4,3**. Pendientes: libre +0,10…+0,12 (+) y
+0,05…+0,08 (−); restringida −0,04…0,00 (+) y −0,07…−0,13 (−). **CRITERIO CUMPLIDO 3/3 en los dos signos.**
**Serie ajustada** (F₀ = mínimo por SA: n=32 F=8, n=40 F=9; sin n=48): libre igual; restringida **+1,7/+2,3 (n=32)** y
**+0,14/+0,02/−0,07 (n=40: ni cruza cero)**; ρ⁻ −3,1…−3,4 y −1,9…−2,4. Criterio cumplido 3/3 (dos puntos).
⟹ Lo que (★) pide se ve: la libre crece ≈ 0,18n (como O2) y la restringida queda en una constante que **baja con el tope**
(≈ 4 a F₀/log₂n ≈ 2, ≈ 2 a 1,6, ≈ 0 a 1,7 en signo +). ⚠ Cota de BÚSQUEDA: la restringida tocó el tope de propuestas en
28/30 corridas (190–340 aceptados de 400; rechaza por F 2.700–35.000 switches): la fibra con F chico es RÍGIDA a switches,
igual que a flips (n=16: 0 flips admisibles). El extremo real bajo F ≤ F₀ sigue Abierto; hace falta un buscador que preserve F
por construcción, no por rechazo. Los extremos libres son los únicos no primos de la tanda (F sube a 16–20, parte modular).
