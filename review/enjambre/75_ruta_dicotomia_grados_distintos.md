# Encargo 75 · Ruta hacia `n^c`: dicotomía «muchos grados distintos o un regular grande»

Autor: un agente (Claude Fable 5.2), sin subagentes, **sin gate**. La sesión se cortó tres veces por límite de
uso; el trabajo efectivo fue de unos 40 minutos. `~/howe82` existe; no se usó (la ruta no pasa por el Lean).
**No leí ninguna fuente externa acá.** Los enunciados de la literatura van de dos orígenes, marcados cada vez:
**[10]** = como los transcribe el informe `review/enjambre/10_antecedentes.md` (su autor dice que los leyó, y
también que ninguno fue cotejado con el PDF); **[mem]** = de memoria mía. Lo que cuelga de ellos es PARCIAL.

Notación: `D(H)` = número de grados distintos de `H`; `hom(G)` = mayor conjunto homogéneo. Un conjunto homogéneo
es un inducido regular, así que `F(G) ≥ hom(G)`.

## Resumen

1. La primera mitad del núcleo (o `hom` grande, o un inducido con muchos grados distintos) **es un teorema
   publicado** (Long–Ploscaru [10]), con exponente `(2−c)/3`, nunca `1−ε`: en `G(n,½)` ningún inducido de orden `m`
   tiene más de `C(m² log n)^{1/3}` grados distintos (Prop. B, probada acá).
2. La segunda mitad («la rama de grados distintos también lleva a un regular», L2) no tiene mecanismo y es
   **equivalente al objetivo salvo el exponente** (Prop. A): la hipótesis sólo se usa a través del orden del grafo.
3. Además L2 tiene techo `c' ≤ ½` si vale la lectura del modelo de Dyson–McKay de §3 (PARCIAL): el mejor techo
   conocido de `F` vive justamente en grafos con muchos grados distintos. Con `c' = ½` la ruta daría a lo sumo
   `F(n) ≥ n^{2/7−o(1)}`.
4. La parte «grados distintos ⟹ regular» ya estaba señalada dos veces en el repo como paso que no existe
   (`GATE3_cerrado_2026-08-22.md` [g-5]; `escaleras_alternativas_2026-08-22.md` §3–§4). No son pruebas de
   imposibilidad, así que no lo doy por CORTADO, pero la ruta no trae nada que las esquive.

## 1. Enunciado preciso del primer lema, y el exponente

**L1 (dicotomía; PARCIAL: cita [10], sin cotejar con el PDF).** Long–Ploscaru II (arXiv:2409.14134), Teor. 1.2:
si `hom(G) ≤ √n`, hay un inducido con al menos `(n²/hom(G))^{1/3}·e^{−C(log n)^{2/3}}` grados distintos.
Long–Ploscaru I (arXiv:2204.05932), Teor. 1.1: si `hom(G) ≤ m` con `m ≥ √n`, hay `Ω((n/m)/log^{7/2}(n/m))`.
En forma de dicotomía, para todo `c ∈ (0,1)` y todo `G` de `n ≥ n₀(c)` vértices:

> `F(G) ≥ hom(G) ≥ n^c`, o `G` tiene un inducido `H` con `D(H) ≥ n^{e(c)−o(1)}`, donde `e(c) = (2−c)/3` si
> `c ≤ ½` y `e(c) = 1−c` si `c ≥ ½`.

No dice nada del orden de `H`. ([mem]: Jenssen–Keevash–Long–Yepremyan dan la versión exacta `N > (k−1)(n−1)`,
`n ≥ Ω(k⁹)`, que sólo sirve para `c ≥ 9/10`; y `Ω_C(N^{2/3})` para `C`-Ramsey, óptimo.)

**L2 (el lema que la ruta necesita y no tiene; ABIERTO).** Existen `c' ∈ (0,1]` y `k₀` tales que todo grafo `H`,
de cualquier orden, con `D(H) ≥ k ≥ k₀` cumple `F(H) ≥ k^{c'}`.

**Exponente.** L1 + L2 dan `F(n) ≥ n^{min(c, c'·e(c)) − o(1)}`; el óptimo es `c = c'(2−c)/3`, o sea
`c = 2c'/(3+c')` (cae en `c ≤ ½` para todo `c' ≤ 1`). Con `c' = 1`: `n^{1/2}`. Con `c' = ½`: `n^{2/7}`.

## 2. Prueba, o primer paso que no cierra

**Proposición A (PROBADO, trivial; sin gate).** Sea `c' ∈ (0,1]`.
(i) Si `F(n) ≥ n^{c'}` para todo `n ≥ k₀`, entonces vale L2 con ese `c'`.
(ii) Si vale L2 con `c'` y vale L1 como está citado, entonces `F(n) ≥ n^{2c'/(3+c') − o(1)}`.
*Prueba.* (i) `D(H) ≥ k` obliga `|V(H)| ≥ k`; un inducido de `H` con exactamente `k` vértices tiene un regular
inducido de orden `≥ k^{c'}`, que también es inducido de `H`. (ii) es la cuenta de §1, usando que `F` de un
inducido es `≤ F(G)`. ∎

Lectura: L2 equivale al objetivo salvo el exponente, y en (i) la hipótesis «grados distintos» no se usa. Para
que la ruta aporte haría falta una prueba de L2 que use los grados distintos, y no hay candidata: los grados se
recalculan al borrar vértices, y una clase de grado no es regular al restringirse a ella (es exactamente lo que
dice `escaleras_alternativas` §3). **Primer paso que no cierra: L2 entero.**

No pude decidir si la hipótesis es gratis en sentido fuerte (todo `G` se sumerge en un `H` con
`D(H) ≥ |H|^{1−ε}` y `F(H) ≤ C·F(G)`): agregar vértices con grados distintos exige que la parte nueva tenga `F`
chico, que es circular. ABIERTO; no hace falta para lo anterior.

**Proposición B (PROBADO acá, por cota de unión; sin gate).** A.a.s. en `G = G(n,½)`, para todo `m ≤ n` y todo
conjunto `M` de `m` vértices: `D(G[M]) ≤ max(36, 10·(m² ln n)^{1/3})`.
*Prueba.* Sea `k = D(G[M]) ≥ 36`; elijo un vértice por grado. Sean `K₁` los `⌊k/4⌋` de grado más alto y `K₂` los
`⌊k/4⌋` de grado más bajo: son disjuntos, y entre el menor grado de `K₁` y el mayor de `K₂` hay diferencia
`≥ k − 2⌊k/4⌋ ≥ k/2`. Luego `S := Σ_{K₁} deg_M − Σ_{K₂} deg_M ≥ ⌊k/4⌋·k/2 ≥ k²/9`. Para `(M, K₁, K₂)` fijos, `S` es
una combinación de indicadores de arista independientes con coeficientes en `{±1, ±2}` (los `±2` son pares dentro
de `K₁` o de `K₂`; los pares entre `K₁` y `K₂` se cancelan), sobre a lo sumo `km/2` pares, y `E S = 0` porque
`|K₁| = |K₂|` y cada vértice tiene `m−1` pares en `M`. Hoeffding: `P(S ≥ k²/9) ≤ exp(−2(k²/9)²/(4·km/2)) =
exp(−k³/(81m))`. Hay a lo sumo `n^m·m^{k/2} ≤ n^{2m}` ternas y `n` valores de `m`; la unión es `≤ n^{1−m}` si
`k³/(81m) ≥ 3m ln n`, que vale para `k ≥ 10(m² ln n)^{1/3}`, y `Σ_{m≥2} n^{1−m}·` (número de `k`) `→ 0`. ∎
(Los `m` con `10(m² ln n)^{1/3} ≥ m`, o sea `m ≤ 1000 ln n`, no dicen nada: ahí la cota es trivial.)

**Corolario C (la forma literal del núcleo).** Enunciado: «todo `G` de `n` vértices tiene un regular inducido de
orden `n^c` o un inducido de orden `m ≥ m₀(n)` con `m^{1−ε}` grados distintos».
- **REFUTADO para `c > 2/3` y `ε < 1/3`**, con `m₀(n) ≥ (1000 ln n)^{1/(1−3ε)}`: testigo `G(n,½)`, por la Prop. B
  y por `F(G(n,½)) = Θ(n^{2/3})` a.a.s. (Krivelevich–Sudakov–Wormald, citado así en el informe 13 §6; **no leído
  acá ni allá**). Depende de esa cita.
- Para `c ≤ 2/3` no lo refuto. Para `c ≤ ½` no se puede refutar con lo conocido (no hay construcción con
  `F = o(√n)`: informe 13, gate 18).
- Sin cota inferior sobre `m` el enunciado es vacuo (`m = 2`), y con `m = O(log n)` lo cumple `G(n,½)` porque
  contiene todos los grafos chicos.
- **Corrección a mi primera versión de este informe:** había usado `F(G(n,½)) = O(√n·polilog)`. Es falso según el
  propio repo: el techo `√n` es del modelo heterogéneo (AKS 1.4, Dyson–McKay), no de `G(n,½)`.

## 3. Testigos, uno por uno

| Testigo | L1 (dicotomía) | L2 y la ruta |
|---|---|---|
| `G(n,½)` | Sobrevive: `hom ≈ 2log₂n`, y la rama de grados da `n^{2/3−o(1)}` ([10]; óptimo por Prop. B con `m = n`) | `F = Θ(n^{2/3})` (cita KSW) y `D` máximo `≍ n^{2/3}`: los dos al mismo exponente, como ya anotó GATE3 [g-5] (ii). No restringe `c'` (`c' ≤ 1` es trivial) y no ayuda |
| Modelo heterogéneo de Dyson–McKay (no estaba en la lista; es el testigo que importa) | Sobrevive | **Techo de L2, PARCIAL.** Tiene `F ≤ (√(2e)+o(1))√n` (cita del informe 13, sin releer). Si sus grados esperados recorren un intervalo de largo `Θ(n)`, entonces `D(G) = Θ(n)` y L2 obliga `c' ≤ ½ + o(1)`. **No verifiqué** el rango de las aptitudes (el gate 18 §2 también lo deja sin leer) ni escribí la cuenta de `D` |
| `G ⊔ Ḡ` | Sobrevive (L1 vale para todo grafo) | `D` de inducidos no baja; `F(G⊔Ḡ) ≤ 2F(G)`. No distingue nada |
| `Q_t[G]` | Sobrevive; con `t ≥ n^c` cae en la rama `hom` | Los gemelos comparten grado, pero en un inducido se toman tamaños distintos por módulo. `F` crece `≤ 2t` (AGENTS, B §11). **Sin cuenta de `D` escrita: ABIERTO menor** |
| Paley, circulantes primos | Trivial: regulares, `F = n` | Trivial. El caso con contenido es `R − v` (Q₀, informe 07): `D(R−v) = 2`, la hipótesis de L2 no se dispara y hay que pasar a un inducido propio; nada transfiere |
| «código-ventana» | Sobrevive: está en clase con `hom` chico (`COLAe_sintesis_2026-09-02`, según AGENTS), cae en la rama de grados | No lo calculé. **ABIERTO** |

Ningún testigo mata L1, que es un teorema para todos los grafos. Ninguno ayuda a L2, y el heterogéneo lo acota.

## 4. Antecedentes en el repo (leídos en esta sesión, por extractos)

- `documentos/GATE3_cerrado_2026-08-22.md` [g-5]: «BS/JKLY dan UN inducido con muchos grados distintos, F pide
  UN inducido regular, no tienen por qué ser el mismo» y «`G(n,½)` tiene ambos al mismo exponente `n^{2/3}`, así
  que la diversidad no puede obstruir F». Es el mismo hueco que L2, visto desde el otro lado.
- `documentos/escaleras_alternativas_2026-08-22.md` §2–§4: la coordenada «número de grados distintos» tiene mala
  dinámica de borrado («borrar funde y parte clases») y «llegar a `k = 2` clases no da un regular». Entierra la
  escalera hacia **pocos** grados; la ruta del encargo va hacia **muchos** y choca con lo mismo.
- `review/enjambre/06` §1.3 y `42` ítem 7: la **diversidad** `(c,δ)` de Bukh–Sudakov pide `hom ≤ C log n` y no
  tiene análogo polinomial. Eso no toca L1: el **número** de grados distintos sí tiene versión polinomial
  (Long–Ploscaru, [10]). Lo que no hay es paso de ahí a `F`.
- `review/enjambre/10`: de JKLY y Long–Ploscaru, «concluye grados distintos, y en lo leído no hay inducidos regulares».
- `MAPA.md` l. 60 y `caminos_nuevos_2026-12-14.md`: E₁ y (P) usan la diversidad de NST 2.2; rama R
  (`review/2026-12-23/ramas_RV/RAMA_R.md`): diversidad + Fourier, vacua bajo `F ≤ K log n`.
- No encontré en `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` ni en `MAPA.md` un entierro con este nombre
  (búsqueda por palabras, no lectura completa).

## 5. Control chico

Hecho (un núcleo, menos de 4 minutos, biblioteca estándar). Exhaustivo sobre todos los subconjuntos de vértices
de nueve muestras de `G(n,½)`, `n = 12, 14, 16`: `F` exacto y `D_m = max_{|M|=m} D(G[M])`.

```
n  seed  F  maxD  D_m para m = 1..n
12 1     6  6     [1,1,2,3,4,5,6,6,6,5,6,5]
12 2     6  7     [1,1,2,3,4,5,6,6,6,6,7,5]
12 3     7  6     [1,1,2,3,4,5,5,6,6,6,5,5]
14 1     7  8     [1,1,2,3,4,5,6,7,7,7,8,8,7,6]
14 2     7  7     [1,1,2,3,4,5,6,6,7,7,7,7,7,6]
14 3     8  7     [1,1,2,3,4,5,6,6,7,7,7,6,7,6]
16 1     8  8     [1,1,2,3,4,5,6,7,7,7,8,8,8,8,8,7]
16 2     8  8     [1,1,2,3,4,5,6,6,7,7,8,8,8,8,8,6]
16 3     7  8     [1,1,2,3,4,5,6,6,7,7,7,8,8,8,7,7]
```

Lectura (MEDIDO; no prueba nada asintótico): hasta `m ≈ 7` aparece el inducido con `D = m−1`, que es el régimen
`m = O(log n)` donde `m^{1−ε}` es vacuo; después `D_m` se aplana cerca de `n/2`, y `F ≈ n/2` también. A estos
tamaños `D` y `F` no se separan y el control no distingue `2/3` de `1`: sólo muestra que la saturación de la
Prop. B existe. No es evidencia de L2 ni del Corolario C.

```python
import random
def run(n, seed):
    rng = random.Random(seed)
    adj = [0]*n
    for i in range(n):
        for j in range(i+1, n):
            if rng.random() < 0.5:
                adj[i] |= 1<<j; adj[j] |= 1<<i
    bestD = {}; F = 0
    for S in range(1, 1<<n):
        m = bin(S).count("1")
        degs = set(); T = S
        while T:
            v = (T & -T).bit_length()-1; T &= T-1
            degs.add(bin(adj[v] & S).count("1"))
        d = len(degs)
        if d > bestD.get(m, 0): bestD[m] = d
        if d == 1 and m > F: F = m
    return F, bestD
for n in (12, 14, 16):
    for seed in (1, 2, 3):
        F, bd = run(n, seed)
        print(n, seed, "F=", F, "maxD=", max(bd.values()), "D por m:", [bd[m] for m in sorted(bd)], flush=True)
```

## Qué queda probado

- **Prop. A** (PROBADO, trivial): L2 ⟸ `F(n) ≥ n^{c'}` sin usar los grados; L1 (cita) + L2 ⟹ `F(n) ≥ n^{2c'/(3+c')−o(1)}`.
- **Prop. B** (PROBADO acá): a.a.s. en `G(n,½)` todo inducido de orden `m` tiene `≤ 10(m² ln n)^{1/3}` grados
  distintos (para `k ≥ 36`). Constantes sin optimizar. Sin gate.

## Qué no

- **L1**: PARCIAL. Es cita de [10], que no la cotejó con el PDF.
- **L2**: ABIERTO, equivalente al objetivo salvo exponente.
- **Techo `c' ≤ ½`**: PARCIAL. Falta leer el rango de aptitudes de Dyson–McKay y contar `D` en ese modelo.
- **Corolario C**: REFUTADO sólo para `c > 2/3`, `ε < 1/3`, y depende de la cita de KSW.
- Testigos `Q_t[G]` y código-ventana: sin cuenta.

## Primer paso que falla o falta

L2. No hay mecanismo de «grados distintos» a «regular», y cualquier prueba de L2 prueba `F(n) ≥ n^{c'}` en la
clase de grafos con muchos grados distintos, que es la clase a la que L1 ya reduce todo: la ruta no achica el
problema, sólo le cambia el exponente (`c' ↦ 2c'/(3+c')`, peor).

## Siguiente paso concreto

1. Cerrar el techo: leer Dyson–McKay (arXiv:2604.08215) §3 para el rango de aptitudes y escribir `D(G) = Θ(n)`
   en ese modelo. Si sale, L2 queda con `c' ≤ ½` y la ruta con tope `n^{2/7}`, por debajo del `√n` que se busca.
2. Cotejar con los PDF los dos teoremas de Long–Ploscaru que sostienen L1.
3. Variante que miré y **no agrega nada** (cuenta mía sobre los enunciados de [10]; PARCIAL): usar la rama
   contraria con los lemas de JKLY. Si ningún inducido tiene `k` grados distintos, `V(G)` se parte en `≤ 4k`
   clases con `|N(u) △ N(u')| ≤ D := 2¹¹k²` (Lema 8); una clase `V₁` tiene `≥ n/(4k)` vértices y, por el Lema 9
   con `V₁ = V₂`, `G[V₁]` o su complemento tiene grado máximo `≤ 4D`, luego un homogéneo de orden
   `≥ n/(4k(4D+1)) ≈ n/(2¹⁵k³)`. Es decir, el regular que sale de «pocos grados distintos» es un **homogéneo**, y
   se recupera L1 con exponente peor (`k ≈ n^{(1−c)/3}`). La dicotomía es, de los dos lados, `hom` contra grados
   distintos; no hay un tercer regular escondido en esas pruebas.
4. Lo único que quedaría por explorar es una hipótesis más fuerte que «`k` grados distintos» y que L1 también
   entregue (por ejemplo, grados que llenan un intervalo con multiplicidades casi iguales), apuntando a un
   inducido de spread `≤ 1`. Eso desemboca en (Q), el endgame de spread `≤ 1`, que `AGENTS.md` identifica con
   #82 localizado. No lo intenté.

ESTADO: PARCIAL — falta el sublema L2 (un grafo con `k` grados distintos tiene un regular inducido de orden `k^{c'}`), que es equivalente al objetivo salvo el exponente; la dicotomía L1 es una cita sin cotejar y la forma literal con `m^{1−ε}` queda refutada sólo para `c > 2/3`, `ε < 1/3`.
