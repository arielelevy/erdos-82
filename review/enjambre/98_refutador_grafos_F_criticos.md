# Encargo 98 · Refutador de la ruta «grafos `F`-críticos»

Procedencia: un agente (Claude Fable 5.2), sin gate, sesión retomada tras un corte (de la primera sesión no
quedó nada guardado; todo lo de abajo es de esta). No leí el informe 84 (no estaba en la carpeta).
`~/howe82` no se consultó: el encargo no lo necesita.

## 1. El núcleo con cuantificadores

Fijo `c ∈ (0,1)`. Hipótesis `H(c)`: `F(n) < n^c` para infinitos `n`. Sea `n` el menor con `F(n) < n^c` y `G` de
`n` vértices con `F(G) = F(n)`. Sea `𝓜(G)` la familia de los `U ⊆ V` con `G[U]` regular y `|U| = F(G)`.
El núcleo afirma:

- (a) `⋂𝓜(G) = ∅` (todo vértice queda fuera de algún regular máximo);
- (b) `𝓜(G)` es intersecante (dos miembros cualesquiera se cortan) «de estructura rígida»;
- (c) esa rigidez contradice `F(G) < n^c`.

## 2. Qué queda probado

**Lema 1 (criticalidad reforzada). PROBADO** (cuenta de esta sesión, tres líneas, sin gate).
Sean `c ∈ (0,1)`, `n ≥ 2`, `k ≥ 1` entero con `n^c − (n−k)^c ≤ 1`, `G` de `n` vértices con `F(G) < n^c`, y
supongamos `F(m) ≥ m^c` para todo `m ∈ [n−k, n−1]` (vale si `n` es el menor con `F(n) < n^c`).
Entonces para todo `S ⊆ V` con `|S| ≤ k` hay un `U ∈ 𝓜(G)` disjunto de `S`.

*Prueba.* `F(G−S) ≥ F(n−|S|) ≥ (n−|S|)^c ≥ (n−k)^c ≥ n^c − 1 > F(G) − 1`, y `F(G−S) ≤ F(G)` porque un inducido
de `G−S` es un inducido de `G`. Los dos son enteros: `F(G−S) = F(G)`. ∎

Con `k = 1` (siempre admisible: `n^c − (n−1)^c < 1`) sale (a). **(a) queda PROBADO**, para todo `c ∈ (0,1)`.
Por concavidad, `n^c − (n−k)^c ≤ c·k·(n−k)^{c−1}`, así que sirve `k = ⌊(n/2)^{1−c}/c⌋` (si `k ≤ n/2`).

**Corolario 2 (el paso (b) es falso bajo las propias hipótesis del núcleo). PROBADO**, misma salvedad.
Sea `c < ½` y `n ≥ n₀(c)`, con `n₀(c)` el primer `n` desde el cual `n^c ≤ ⌊(n/2)^{1−c}/c⌋ ≤ n/2` (existe porque
`1−c > c`; depende sólo de `c`). Si `n` es el menor con `F(n) < n^c` y `G` es extremal, entonces:

- para cada `U ∈ 𝓜(G)` hay `U' ∈ 𝓜(G)` con `U ∩ U' = ∅` (Lema 1 con `S = U`, `|U| = F(G) < n^c ≤ k`);
- más: `𝓜(G)` contiene al menos `⌊k/F(G)⌋ + 1 ≥ (n/2)^{1−c}/(c·n^c) ≈ n^{1−2c}/(2^{1−c}c)` miembros disjuntos dos
  a dos (voraz: mientras la unión de los ya elegidos tenga `≤ k` vértices, el Lema 1 da otro disjunto);
- el número de transversal cumple `τ(𝓜(G)) > k`, contra `τ ≤ F(G) < n^c` de cualquier familia intersecante.

O sea: en el régimen `c < ½`, que es el único donde el núcleo podría dar algo, **`𝓜(G)` no es intersecante: es lo
contrario**, tiene un emparejamiento de tamaño polinomial. **(b): REFUTADO** para `c < ½`, `n ≥ n₀(c)`.

**Observación 3 (el núcleo no puede ser independiente de `c`). PROBADO dado el techo citado en `AGENTS.md`**
(`F(n) ≤ C√n`, Dyson–McKay, arXiv:2604.08215; lo doy por bueno, no leí la fuente acá). Para `c > ½`, `H(c)` es
verdadera, el menor `n` existe, `G` existe y (a) vale; luego no hay contradicción posible. Todo lo que el núcleo
deduce de la minimalidad es el Lema 1, que usa `c` sólo a través de `k ≈ n^{1−c}`. Un argumento que cierre tiene
que usar `c < ½` cuantitativamente; el núcleo, tal como está, no dice dónde.

**Variante 4 (umbral `εn^c`: saca la salvedad `n ≥ n₀`). PROBADO**, misma cuenta, sin gate.
El Lema 1 vale igual con cualquier umbral `g` en lugar de `n^c`, pidiendo `g(n) − g(n−k) ≤ 1`, `F(G) < g(n)` y
`F(m) ≥ g(m)` en `[n−k, n−1]`: la prueba no usa otra cosa. Con `g(n) = εn^c`, `0 < ε ≤ 1`, sirve
`k = min(⌊n/2⌋, ⌊(n/2)^{1−c}/(εc)⌋)` (el mínimo cubre el caso en que el segundo término pasa de `n/2`). Como `F ≥ 1`, el menor `n` con `F(n) < εn^c` cumple `n > ε^{−1/c}`: tiende a
infinito cuando `ε → 0`. Entonces, para `c < ½` y `ε ≤ ε₀(c)`: si existe algún `n` con `F(n) < εn^c`, el menor tal
`n` y cualquier extremal `G` tienen `≥ ⌊k/F(G)⌋ + 1 > k/(εn^c)` regulares máximos disjuntos dos a dos, que para
`n` grande es al menos `min(n^{1−2c}/(2ε²c), n^{1−c}/(3ε))` (constantes holgadas, no optimizadas).
Ésta es la forma en que una prueba por contraejemplo mínimo de `F(n) = Ω(n^c)` tendría que plantearse, y en ella
(b) es falso sin excepción.

**Observación 5 (dónde puede vivir el núcleo).** Con `c_* = liminf ln F(n)/ln n ≤ c* = limsup ≤ ½` (notación del
informe 06, l. 13–14): si `c > c*`, `F(n) < n^c` para todo `n` grande, la hipótesis es verdadera y (c) es imposible;
si `c < c_*`, la hipótesis es falsa y eso es exactamente `F(n) ≥ n^c` eventual, abierto (cabecera de `AGENTS.md`).
El núcleo no aporta ningún mecanismo que distinga los dos lados: lo único que extrae es el Lema 1. **PROBADO**
como observación lógica, dado el techo `O(√n)`.

**Control finito de (b) para `c > ½`.** Para `c ∈ (0,5; 0,63]` el menor `n` con `F(n) < n^c` es `4`
(`F(2) = F(3) = F(4) = 2`), el extremal es `P₄` y `𝓜(P₄)` son los seis pares: `{1,2}` y `{3,4}` son disjuntos.
(b) falla también ahí. Es un caso de cuatro vértices: no dice nada asintótico. Ver §5.

## 3. Qué no

- **(c): ABIERTO**, y es todo el contenido. Reemplazando (b) por lo que sí vale (Corolario 2), habría que
  contradecir la existencia de `≈ n^{1−2c}` regulares máximos disjuntos de tamaño `< n^c` dentro de un conjunto de
  `≈ n^{1−c}` vértices. No veo contradicción: `G(n,½)` tiene `F = n^{Θ(1)}` y muchísimos regulares casi máximos
  disjuntos sin ninguna rigidez (esto último es heurística mía, no lo medí ni lo cité).
- Fusionar regulares máximos disjuntos del mismo grado en uno mayor pide cruces balanceados: es el problema de
  ensamblaje ya enterrado como ruta (§4).
- El caso `c = ½` exacto no lo decide nada de lo anterior.
- Si el menor `n` cae por debajo de `n₀(c)`, el Corolario 2 no aplica; pero entonces el núcleo trabaja sobre un
  grafo de tamaño acotado y no puede dar asintótica. La Variante 4 (umbral `εn^c`) evita el caso. La variante
  «menor `n ≥ N`» con umbral `n^c` no la analicé: ahí puede fallar `F(m) ≥ m^c` en `[n−k, n−1]`.
- No construí un contraejemplo asintótico con las familias del encargo (`G(n,½)`, `G ⊔ Ḡ`, `Q_t[G]`, Paley,
  circulantes, incidencia, código-ventana): ninguna es extremal en el menor `n`, así que no pueden refutar (b)
  directamente. La refutación de (b) es por la cuenta del Lema 1, no por testigo.

## 4. Entierros en el repo

Citas tomadas de `AGENTS.md` (leído); no llegué a abrir las notas de fondo en esta sesión.

- `AGENTS.md`, estado del 07/10, punto (1), «filtro del injerto» (C1, gate C2): todo enunciado puntual sensible
  a gadgets bajo `F` chico se rompe o equivale a #82; sólo sirven agregados. La rigidez de `𝓜(G)` es un enunciado
  puntual sobre un `G`.
- `AGENTS.md`, 06/09, `documentos/ensamblaje_biseccion_2026-09-06.md`: la cobertura por bisecciones falla
  (`C₃ ⊔ C_{2^h−3}`); unir regulares pide interfaces de costo `Θ(s log s)` bits. Es el obstáculo de fusionar los
  miembros disjuntos del Corolario 2.
- `AGENTS.md`, 05/09, `F_dens_dilucion_2026-09-05.md`: `H = G ⊔ Ḡ` da `F(H) ≤ 2F(G)`; las operaciones que
  conservan `F` chico multiplican los regulares máximos sin rigidez.
- `review/enjambre/06_potencia_estructura_bajo_F_chico.md` §1.6 (lema de copias, leído): para `c > c*` la unión
  disjunta de `≈ n^a` extremales cumple `F < n^c` con masa modular repartida. La clase `{F < n^c}` no tiene
  rigidez. `review/enjambre/35_gate_regimen_F_chico.md` §2.1 (injertos, leído; gate de 06, un agente): la clase
  ni siquiera es estable al agregar `n^c` vértices aislados. Los dos son sobre la clase, no sobre el extremal del
  menor `n`; por eso no matan el núcleo solos, pero matan cualquier «rigidez» que salga sólo de `F < n^c`.
- `MAPA.md` l. 118 (leído): «Núcleo duro: halving en hosts casi-extremales de spread chico = endgame». Lo que
  quedaría de (c) después de corregir (b) cae ahí.
- Busqué `crític`, `critical`, `intersecante`, `extremal` y `minimal` en `MAPA.md`, en
  `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` y en `review/enjambre/`: **no hay** un intento previo de la
  ruta por contraejemplo mínimo ni un entierro con ese nombre. `MAPA.md` l. 351 dice que se retiró una
  «minimalidad no demostrada», en otro contexto. El Lema 1 no aparece en lo que leí; no afirmo que sea nuevo.
- El informe 84 no estaba en la carpeta: no lo leí.

## 5. Control chico

MEDIDO, exhaustivo sobre todos los grafos etiquetados de `n ≤ 6` vértices (segundos, un núcleo, Python
estándar). No prueba nada asintótico; sólo muestra que (b) falla en los casos chicos donde `F(n) = F(n−1)`.

| `n` | `F(n)` | extremales etiquetados | con dos máximos disjuntos | con `⋂𝓜 = ∅` |
|---|---|---|---|---|
| 2 | 2 | 2 | 0 | 0 |
| 3 | 2 | 6 | 0 | 6 |
| 4 | 2 | 12 | 12 | 12 |
| 5 | 3 | 500 | 0 | 200 |
| 6 | 3 | 3480 | 3480 | 3480 |

Lectura: en `n = 4` y `n = 6` (donde `F(n) = F(n−1)` y `2F(n) ≤ n`) **todos** los extremales tienen dos regulares
máximos disjuntos y `⋂𝓜 = ∅`. En `n = 5` no puede haber disjuntos (`3 + 3 > 5`) y `F(5) > F(4)`: ahí (a) no está
forzada y de hecho falla en 300 de 500. Es lo que predice el Lema 1 con `k = 1`. `n = 7` no se corrió.

```python
import itertools,sys
def run(n):
    pairs=list(itertools.combinations(range(n),2))
    subs=[[v for v in range(n) if s>>v&1] for s in range(1,1<<n)]
    subs.sort(key=len,reverse=True)
    best=n; ext=0; nonint=0; emptycap=0
    for g in range(1<<len(pairs)):
        adj=[0]*n
        for i,(a,b) in enumerate(pairs):
            if g>>i&1: adj[a]|=1<<b; adj[b]|=1<<a
        F=0; M=[]
        for U in subs:
            if len(U)<F: break
            m=sum(1<<v for v in U)
            d=bin(adj[U[0]]&m).count('1')
            if all(bin(adj[v]&m).count('1')==d for v in U):
                F=len(U); M.append(m)
        if F<best: best=F; ext=0; nonint=0; emptycap=0
        if F==best:
            ext+=1
            if any(a&b==0 for a,b in itertools.combinations(M,2)): nonint+=1
            c=(1<<n)-1
            for m in M: c&=m
            if c==0: emptycap+=1
    print(n,"F(n)=",best,"extremales etiquetados=",ext,"con dos maximos disjuntos=",nonint,
          "con interseccion total vacia=",emptycap,flush=True)
for n in range(2,int(sys.argv[1])+1): run(n)
```

Corrida: `python3 c.py 6`.

## Primer paso que falla o falta

El paso (b). Bajo `H(c)` con `c < ½` y `n ≥ n₀(c)`, la minimalidad de `n` implica que `𝓜(G)` tiene miembros
disjuntos (Corolario 2); «familia intersecante» es falso, no sólo no probado.

## Siguiente paso concreto

Forma más débil que todavía daría `n^c` (**ABIERTO**, no sobrevive como prueba): «si `F(G) < εn^c`, `c < ½`, y
todo `S` con `|S| ≤ (n/2)^{1−c}/(εc)` deja intacto algún regular máximo, entonces `G` tiene un regular inducido de
más de `F(G)` vértices». La hipótesis es robustez de `F` ante borrar `n^{1−c}` vértices; `G(n,½)` la cumple con
holgura (heurística, sin medir), así que el lema tendría que usar además `F < n^c` con `c < ½`, que es el problema
entero. Una vía sería fusionar miembros disjuntos del mismo grado: es ensamblaje, y choca con el entierro del
06/09. Pasos, en orden: (1) gate del Lema 1 y de la Variante 4 por otro modelo (son diez líneas); (2) cotejar con
84 si el probador usó «intersecante» en algún paso; (3) sólo entonces leer `ensamblaje_biseccion_2026-09-06.md` §4.

ESTADO: REFUTADO — el paso «familia intersecante» contradice la propia minimalidad para `c < ½` (Lema 1 y Corolario 2, sin gate), y para `c > ½` la hipótesis es verdadera y no hay contradicción; (c) queda abierto.
