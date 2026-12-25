# 78 · Ruta hacia `n^c`: uniformidad local o estructura

Autor: Opus 5.6, frente 78 del enjambre (objetivo `17442acd`), 24/12. **Sin gate.** Hubo tres sesiones, cortadas por el
límite de uso. `~/howe82` existe, pero no hizo falta: la ruta no toca el Lean.

## Lo que leí en el repo y doy por bueno (no es mío)

- `review/enjambre/42_potencia_ruta_nueva.md` §3 (ruta S). **Lema 3.1** (Jordan): un grupo transitivo de grado `≥ 2`
  tiene un elemento sin puntos fijos. **Lema 3.3**: una permutación sin puntos fijos de `O`, `|O| = m`, tiene
  `≤ C(m,2)/2 + m/4` órbitas sobre los pares no ordenados. **Teorema 3.4**: en `G(n,½)`, a.a.s. ningún inducido de
  orden `≥ 4 log₂ n + 6` tiene un automorfismo sin puntos fijos. **`G ⊔ Ḡ`**: a.a.s. todo inducido vértice-transitivo
  (VT) tiene `< 8 log₂ n + 12` vértices. Todo esto figura como PROBADO en 42, sin gate. Releí la prueba de 3.3 y 3.4 y
  cierra.
- `documentos/COLAe_sintesis_2026-09-02.md` §1 (A1). El host «código-ventana» toma `W` con `|W| = m/2`. Las filas
  `u ∉ W`, restringidas a `W`, son palabras de un coset de un código lineal aleatorio, con `g` filas por palabra.
  `G[W]` y `G[V∖W]` son gnp. El host cumple (H1), (H2), (RB) y las condiciones de clase. Sin embargo
  `Var/E² ≈ m^{0,264}` en el régimen `k = 0,52 log₂ m`. Conclusión del repo: «`Var ≤ C·E²`» y (COLA-e) son **falsos
  en la clase**, y ninguna cota espectral da el término de orden 4 `D_j`. Otro control propuesto, (H4), es una
  hipótesis: no sale de ninguna dicotomía Ramsey.
- Filtro del injerto (AGENTS, 07/10, C1, gate C2): los enunciados puntuales sensibles a gadgets bajo `F` chico se
  rompen o equivalen a #82. Sólo sirven los agregados.

## 1. Enunciado preciso del primer lema

**(D_{c,c'})** Existen `c, c' > 0` y `m₀` tales que, para todo grafo `G` con `m ≥ m₀` vértices y `k = ⌈m^c⌉`, vale
alguna de estas dos condiciones:
- **(U)** hay `d` con `N_d(G,k) ≥ (1 − o(1))·C(m,k)·π_p(d,k) > 0`, donde `N_d(G,k)` cuenta los `k`-conjuntos que
  inducen un grafo `d`-regular y `π_p(d,k)` es la probabilidad de que `G(k,p)` sea `d`-regular, con `p` la densidad
  de `G`;
- **(S)** hay `S ⊆ V` y `K ≤ Aut(G[S])` con una órbita `O` de tamaño `≥ m^{c'}`.

El lema daría `F(G) ≥ min(m^c, m^{c'})`: (U) da un regular de orden `k`, y (S) da `G[O]` regular (principio O de 42).

**Observación 1.1 · PROBADO (trivial).** Si `K ≤ Aut(H)` y `O` es una órbita de `K`, entonces `H[O]` es regular.
`K` restringido a `O` actúa por automorfismos de `H[O]` y transitivamente, así que todos los grados son iguales.

**Observación 1.2 · PROBADO.** Para `G` fijo, (U) no necesita segundo momento: `N_d > 0` ya es `F(G) ≥ k`. El
«segundo momento» del núcleo sólo tiene contenido si el azar recorre `S` dentro de una familia o un ensemble de hosts.
En el repo ese azar recorre los conteos de patrones sobre `S_x`, que es la vara de (RAM). Para `G` fijo, entonces, la
rama (U) **es** la conclusión `F(G) ≥ m^c`, el problema abierto mismo, y no un paso intermedio.

## 2. Prueba o primer paso que falla

**Paso 1 · PROBADO (por 42, Teorema 3.4 y caso `G ⊔ Ḡ`).** La rama (S) no aplica a `G(n,½)` ni a `G ⊔ Ḡ` con
`m^{c'} ≥ 8 log₂ m + 12`, para ningún `c' > 0` y `m` grande. Por la Observación 1.1 y el Lema 3.1, (S) da un inducido
VT `G[O]` con un automorfismo sin puntos fijos, y 3.4 lo acota por un logaritmo. Así que en esos testigos (D)
equivale a (U), o sea a `F ≥ m^c`.

**Paso 2 · CORTADO (entierro A1 de COLA-e).** La forma cuantitativa del núcleo («los conteos de patrones sobre
`k`-conjuntos son los del modelo producto a `1 + o(1)`, y el segundo momento cierra») **es (COLA-e) /
`Var ≤ C·E²`**. El host código-ventana la refuta en la clase con `Var/E² ≈ m^{0,264}`. Ese host tampoco cae en (S) a
escala polinomial: su única simetría visible son las transposiciones de filas gemelas sobre `W`, con órbitas de
tamaño `≤ g`. **Esto último es PARCIAL:** no probé que no tenga inducidos VT de orden `m^{c'}`. Su parte gnp
(`G[W]`, `G[V∖W]`) los tiene a lo sumo logarítmicos por 3.4, pero los inducidos mixtos quedan sin acotar.

**Primer paso que falla.** No hay sublema intermedio. Con (S) vacía a escala polinomial en los testigos genéricos
(paso 1), lo que queda es «(U) para todo `G`», que es la cota `F(n) ≥ n^c` (Observación 1.2). Su versión de segundo
momento ya está refutada en la clase (paso 2). La ruta repite dos entierros: la ruta S (42 §3) y (COLA-e) (A1).

## 3. Testigos, uno por uno

| Testigo | (S) a escala `m^{c'}` | (U) | Veredicto |
|---|---|---|---|
| `G(n,½)` | no: `< 4 log₂ n + 6` (42, 3.4) · PROBADO | sería `F ≥ n^c`; el repo cita KSW, `n^{2/3}` (sin leer por mí) | (D) se reduce a (U) |
| `G ⊔ Ḡ` | no: `< 8 log₂ n + 12` (42) · PROBADO | sólo pasando a la copia `G`: la versión global de (U) con densidad `p ≈ ¼` no es la del producto (pares cruzados siempre 0). Heurística: incluso podría haber **más** regulares que en el producto | (D) global depende de la definición; en forma hereditaria pasa a (U) en `G` |
| `Q_t[G]` | órbitas de `Aut(Q_t)` diagonales, de tamaño `≤ t`; dan `F(Q_t)`, no `F(Q_t)·F(G)` (42; sin cota superior) · ABIERTO | por herencia, en una copia de `G` | no separa nada nuevo |
| Paley y circulantes primos | sí, trivial: VT, `F = p` · PROBADO | no hace falta | pasan |
| `R − v` (Q₀) | techo de 07 §3.1: el multiplicador `M`; `C` genérico da 2 (citado) | abierto | (S) no alcanza `√m` en el caso genérico |
| código-ventana | sin acotar en lo mixto · PARCIAL | la forma de segundo momento **falla** (`Var/E² ≈ m^{0,264}`, A1) | **mata la forma cuantitativa** |

## 4. Control chico (hecho)

Chequeé el Lema 3.3 de 42, del que depende el paso 1: el máximo de órbitas sobre pares, entre todas las
permutaciones sin puntos fijos, para `m = 2…7`. Resultado: `1, 1, 4, 3, 9, 7`, contra la cota
`1; 2,25; 4; 6,25; 9; 12,25`. La cota se cumple siempre, con igualdad en `m = 2, 4, 6` (involuciones sin puntos
fijos). Esto no prueba nada asintótico; sólo confirma que el lema no tiene un error de redondeo.

```python
import itertools, math
for m in range(2,8):
    worst=0
    for p in itertools.permutations(range(m)):
        if any(p[i]==i for i in range(m)): continue
        seen=set(); orb=0
        for a,b in itertools.combinations(range(m),2):
            e=frozenset((a,b))
            if e in seen: continue
            orb+=1; x=e
            while x not in seen:
                seen.add(x); x=frozenset(p[i] for i in x)
        worst=max(worst,orb)
    print(m, worst, math.comb(m,2)/2+m/4, worst<=math.comb(m,2)/2+m/4)
```

## Qué queda probado

- Observaciones 1.1 y 1.2, y el paso 1 (con 42).
- (D) es imposible de usar como escalón: en `G(n,½)` y `G ⊔ Ḡ` equivale a `F ≥ m^c`.

## Qué no

- No probé que el código-ventana carezca de inducidos VT polinomiales en su parte mixta.
- No calculé el conteo global de `G ⊔ Ḡ` frente al producto: queda como heurística.

## Siguiente paso concreto: la variante mínima que esquiva los dos entierros

Cambiar las dos ramas:
- (S): en lugar de un **grupo transitivo**, una estructura modular o de casi-gemelos (cocientes primos, PRIMO-RED,
  módulos de `Q_t[G]`), que sí son genéricos;
- (U): en lugar de uniformidad puntual o de segundo momento, la forma **agregada** `L¹` pesada por `den²`, la
  (4a-ν) de COLAe A3.

Así queda la vara de (RAM), que está **congelada** y abierta (AGENTS, 02–05/09). No es ruta nueva. Lo único nuevo y
barato sería acotar los inducidos VT mixtos del código-ventana con el argumento de 3.4: un elemento sin puntos fijos
que preserve `W` o no, y la cuenta de órbitas en cada caso.

ESTADO: CORTADO — una vez que (S) se mide sobre los testigos genéricos, la dicotomía repite la ruta S (42 §3:
inducidos VT logarítmicos en `G(n,½)` y `G ⊔ Ḡ`) y su forma de segundo momento repite el entierro de (COLA-e) por el
host código-ventana (`COLAe_sintesis_2026-09-02.md` A1). La variante que esquiva los dos es la vara de (RAM),
congelada.
