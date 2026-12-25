# 90 · Refutador de la ruta «método polinomial sobre un cuerpo finito»

Procedencia: un agente (Claude Fable 5.2), sin gate. Sesión retomada tras un corte; se escribió en 15 minutos.
No leí `76_ruta_metodo_polinomial.md`: no estaba en mi carpeta (revisado dos veces, la última a las 21:47 UTC). `~/howe82` no hizo falta.

## 1. El núcleo, con cuantificadores

> (N) Existe `C` absoluta tal que, para todo grafo `G` de `m` vértices con `Δ(G) − δ(G) ≤ s` y todo primo `p > s`,
> hay `U ≠ ∅` con `|U| ≥ m/p^C` y (a) todos los grados de `G[U]` congruentes módulo `p`; (b) `G[U]` regular.

El núcleo tiene dos pasos: (N1) Chevalley–Warning o el Nullstellensatz dan (a) con ese tamaño; (N2) «(a) y `p > s`
implican (b)».

## Qué queda probado

**R1. (N2) es falso como implicación. PROBADO (contraejemplo a mano, todo primo `p`).**
Host: dos copias disjuntas de `K_{p+1}`. Es `p`-regular, spread `s = 0 < p`. `U` = una copia entera más un vértice de
la otra. Grados en `G[U]`: `p` (`p+1` veces) y `0` (una vez). Todos son `≡ 0 (mod p)` y `G[U]` no es regular.
Causa: el spread es del host y no se hereda; en `G[U]` los grados viven en `[0, |U|−1]`, así que «congruentes mod `p`»
sólo fuerza «iguales» si el spread **de `G[U]`** es `< p`, lo que nadie controla (gratis sólo si `|U| ≤ p`, y entonces
`|U| ≥ m/p^C` no dice nada útil). Para un host típico el spread de `G[U]` es del orden `√|U|`, sin relación con `s`.

**R1 bis. Lo mismo con host conexo. PROBADO (a mano, todo primo `p`).** Host `K_{2p,2p}` con lados `A`, `B`: es
`2p`-regular, conexo, `s = 0 < p`. `U` = `p` vértices de `A` y todo `B` (`|U| = 3p` de `m = 4p`). En `G[U]` los de
`A` tienen grado `2p` y los de `B` grado `p`: todos `≡ 0 (mod p)`, y `G[U]` no es regular.

**R2. El control chico confirma que no es un accidente de hosts disconexos. MEDIDO (no es prueba de nada asintótico).**
Hosts de spread exactamente 1, `m = 12, 14, 15`, búsqueda exhaustiva de subconjuntos (script abajo, `python3`, segundos).
Con `p = 2 > s = 1`: en `m = 14` (semilla 1) el mayor `U` con grados congruentes mod 2 tiene 10 vértices y grados
`{3,3,5,…,5}`, mientras `F = 8`; en `m = 15` (semilla 1), `U` de 11 con grados `{4,4,4,4,6,…,6}` y `F = 9`. O sea: el
máximo modular supera a `F` y su testigo no es regular. Con `p = 3` en estos tamaños coincidieron (los `U` tienen
`≤ 11` vértices: poco lugar para diferencias de 3).

**R3. (N1) no sale de Chevalley–Warning: ya está enterrado en el repo, con la cuenta. CORTADO (cito, no rederivo).**
- `documentos/R1_p2_rutas_nuevas_2026-08-17.md`, líneas 12–31: la condición de C–W con el truco `1 − g^{p−1}` es
  `(p−1)·#restricciones < #variables`; en el problema inducido hay una restricción por vértice de `U` y las
  variables son los vértices, así que «nunca se cumple. **No reabrir.**»
- `documentos/nota_bootstrap_y_barreras_EN.md`, líneas 329–335 y 365–367: en el caso no inducido (Alon–Friedland–Kalai,
  variables = aristas) la condición es lineal; en el inducido la restricción `x_v·(Σ_u a_{uv}x_u − c) = 0` es
  autorreferente, de grado 2: `n` ecuaciones de grado 2 contra `Σ deg < n`; falla por un factor exactamente 2.
- `documentos/rutas_nuevas_2026-08-16.md`, línea 190: círculo, C–W y Fourier mod 4 mueren en el mismo factor.
- `documentos/objetivo_2026-11-13/OBJETIVO.md`, línea 165: la variante con `T` fijo y `U` fuera (tipo Olson) controla
  los grados de `T` hacia `U`, no los de `U`: es lo que evita el término cuadrático y por eso no da inducido.
- `AGENTS.md`, Gate 3: el caso `p = 2` (Gallai) es álgebra lineal sobre `F₂` «que no sobrevive a `Z/q` con `q ≥ 3`».

No leí la enunciación original de C–W, Olson ni Alon–Friedland–Kalai en la fuente; doy por buena la cuenta de
grados de las notas citadas (es `m` restricciones de grado `≥ 2(p−1)` en `m` variables: `Σ deg ≥ 2(p−1)m > m`).

**R4. La conclusión (b) con `s` constante es falsa, módulo un resultado del repo con gate de un agente. PARCIAL.**
(N) con `s = 2`, `p = 3` daría `F(G) ≥ m/3^C` para todo host de spread `≤ 2`. `documentos/objetivo_2026-11-13/A/INFORME.md`
(Teorema A, cabecera de `AGENTS.md`): el uniforme con grados de spread `≤ 2`, no constante y densidad constante tiene
`F < m^{2/3+δ}` w.h.p. Eso contradice (b) lineal. Depende de ese teorema («probado módulo gate de un agente»): por eso
PARCIAL y no PROBADO. No depende de él R1, que ya mata la deducción.

**Cotejo de las citas (segunda pasada, leídas en el archivo).** R3 está leído textual: `R1_p2_rutas_nuevas` §1 se
titula «El MÉTODO POLINOMIAL no está disponible, y es estructural — Probado» y hace la cuenta `(p−1)·m < m ⟺ p < 2`;
`rutas_nuevas_2026-08-16.md` lo lista en «R6 — enterradas, y no se reabren». Dos salvedades:
- Las dos notas dan umbrales distintos para Alon–Friedland–Kalai (`d̄ > 2(p−1)` en una, `> 4p − 2` en la otra). No leí
  el artículo y no decido cuál es; el entierro no depende de eso, sólo de «una variable por restricción».
- El Teorema A figura en el cuerpo de `A/INFORME.md` (líneas 26 y 275) como «prueba candidata sin gate», y en la
  cabecera de `AGENTS.md` como «probado módulo gate de un agente» (gate G del 10/12). R4 queda PARCIAL con cualquiera
  de las dos lecturas.

## Qué no

- No refuté (a) sola. Para `p = 2` es cierta con `|U| ≥ m/2` (Gallai, citado en el repo; fuente sin leer acá). Para
  `p ≥ 3` no sé si vale con `m/p^{O(1)}`: ABIERTO para mí; no hace falta para matar el núcleo, porque (a) no da (b).
- Con `s` creciente (`s ≈ √m`, host tipo `G(m,½)`) la conclusión `F ≥ m/p^C` con `C ≥ 1` es compatible con el techo
  `O(√n)`: ahí no hay contraejemplo a la **conclusión**, sólo a la **deducción** (R1, R3).
- No probé con Paley, circulantes, incidencia ni código-ventana: R1 es un contraejemplo exacto y más barato.

## Primer paso que falla o falta

El primero es (N1): C–W no aplica al problema inducido (R3). Aun regalando (N1), falla (N2): `p > s` compara `p` con
el spread del host, y la regularidad pide compararlo con el spread de `G[U]` (R1).

## Forma más débil que todavía daría `n^c`

Lo que haría falta es: «todo host de spread `≤ s` tiene `U` con `|U| ≥ m^γ/s^{O(1)}` y `G[U]` regular» más un paso
de reducción de spread. Con `s ≤ 1` eso es exactamente el endgame (Q) de la reducción bifase (`AGENTS.md`, estado del
21/08: «(Q) el endgame en spread ≤ 1 (= #82 localizado)»): ABIERTO, y el método polinomial no le aporta nada, porque
no controla el spread dentro de `U`. Con `γ = 1` es falso módulo el Teorema A (R4).

## Siguiente paso concreto

Ninguno por esta ruta. Si alguien quiere rescatar algo: decidir (a) para `p ≥ 3` leyendo la literatura de subgrafos
inducidos con grados `≡ 0 (mod q)`, sabiendo que no acerca `F`.

## Script del control (R2)

```python
import random
def run(m,d,seed,p):
    random.seed(seed)
    while True:
        adj=[0]*m; deg=[0]*m
        pairs=[(i,j) for i in range(m) for j in range(i+1,m)]
        random.shuffle(pairs)
        for i,j in pairs:
            if deg[i]<d+1 and deg[j]<d+1 and (deg[i]<d or deg[j]<d):
                adj[i]|=1<<j; adj[j]|=1<<i; deg[i]+=1; deg[j]+=1
        if max(deg)-min(deg)<=1 and max(deg)!=min(deg): break
    F=0; C=0; wit=None
    for U in range(1,1<<m):
        k=bin(U).count('1')
        if k<=F and k<=C: continue
        ds=[bin(adj[v]&U).count('1') for v in range(m) if U>>v&1]
        if k>F and min(ds)==max(ds): F=k
        if k>C and len({x%p for x in ds})==1: C=k; wit=sorted(ds)
    return max(deg)-min(deg),sorted(set(deg)),F,C,wit
for m,d in [(12,5),(14,6),(15,7)]:
    for p in (2,3):
        for seed in (1,2): print(m,d,p,seed,run(m,d,seed,p))
```

Salida (m, d, p, semilla, (spread, grados del host, F, máx. modular, grados del testigo modular)):

```
12 5 2 1 (1, [5, 6], 9, 9, [4]*9)        12 5 3 1 (1, [5, 6], 9, 9, [4]*9)
14 6 2 1 (1, [6, 7], 8, 10, [3,3,5,5,5,5,5,5,5,5])
14 6 2 2 (1, [6, 7], 10, 10, [3,3,5,5,5,5,5,5,5,7])
14 6 3 1 (1, [6, 7], 8, 8, [4]*8)        14 6 3 2 (1, [6, 7], 10, 10, [4]*10)
15 7 2 1 (1, [7, 8], 9, 11, [4,4,4,4,6,6,6,6,6,6,6])
15 7 2 2 (1, [7, 8], 10, 10, [5,5,5,5,5,5,5,7,7,7])
15 7 3 1 (1, [7, 8], 9, 9, [4]*9)        15 7 3 2 (1, [7, 8], 10, 10, [5]*10)
```

(Las semillas 2 de `m = 12` dieron lo mismo que la 1. El testigo modular impreso es el primero de tamaño máximo; en
`14 6 2 2` y `15 7 2 2` hay empate de tamaño con `F` y el testigo impreso tampoco es regular.)

ESTADO: REFUTADO — la deducción «grados congruentes mod `p` y `p > s` ⟹ regular» es falsa (dos `K_{p+1}` disjuntos, `U` = una copia más un vértice), y el paso de Chevalley–Warning ya estaba enterrado en `R1_p2_rutas_nuevas_2026-08-17.md` («No reabrir»).
