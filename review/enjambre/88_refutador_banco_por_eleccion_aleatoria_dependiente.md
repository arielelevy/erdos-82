# 88 · Refutador de la ruta «un banco por elección aleatoria dependiente»

Autor: un agente (Claude Fable 5.2), sin gate. Sesión cortada dos veces por límite de uso; lo que sigue se escribió
en la tercera, en unos 15 minutos. No leí el informe 74 (no estaba en mi carpeta). §1–§4 se escribieron sin abrir
`~/howe82`; en la sesión siguiente leí `Installed` (Part000:573–583) y `HasSample` (Part001:1350–1361), sin
recompilar, y de ahí salen (B′), §5, §8 y §9, que cambiaron el estado de PARCIAL a REFUTADO.

## 1. El núcleo con cuantificadores

El núcleo son dos afirmaciones encadenadas.

- **(N1) Existencia del banco.** Existen `c, c', c'' > 0` y una función `s = s(n)` («chico») tales que, para `n`
  grande, todo grafo `G` de `n` vértices con `hom(G) < n^c` tiene `S ⊆ V`, `|S| ≥ n^{c'}`, tal que todo `T ⊆ S`
  con `|T| ≤ s` tiene al menos `n^{c''}` vecinos comunes en `V ∖ S`.
- **(N2) Suficiencia.** Existe `c''' > 0` tal que en todo `G` con un `S` como en (N1) hay un inducido regular de
  orden `n^{c'''}`, obtenido corrigiendo los grados de un casi regular con vértices del banco.

La hipótesis `hom < n^c` no cuesta nada: `F(G) ≥ hom(G)`. El enunciado no fija `s`, y todo depende de eso.

## 2. Qué queda probado

**(A) PROBADO: (N1) vale con `s` constante, `s < (1−c')(1−c'')/c`.** Es el lema estándar de elección aleatoria
dependiente; lo escribo, no lo cito. `α(G) < n^c` da grado medio `d ≥ n^{1−c} − 1` (Turán: `α ≥ n/(d+1)`).
Se eligen `t` vértices con reposición y se toma `A` = vecindario común. `E|A| ≥ n(d/n)^t ≥ n^{1−ct}(1−o(1))`.
El número esperado de `s`-subconjuntos de `A` con menos de `m` vecinos comunes es `≤ C(n,s)(m/n)^t`. Con
`m = 2n^{c''}` y `t` entero con `s/(1−c'') < t < (1−c')/c`, lo segundo es `o(1)` y lo primero `≥ 2n^{c'}`; se
borra un vértice por subconjunto malo. «Fuera de `S`»: se recorta `S` a `n^{min(c',c'')}/2` vértices y se pierde
a lo sumo `|S|` vecinos comunes. Hace falta que el intervalo de `t` contenga un entero: alcanza `c` chico frente
a `1/s`. Constantes: todas dependen sólo de `c, c', c'', s`.
En el régimen `hom ≤ K log n` la densidad es constante (`≥ c_K`) y la misma cuenta da `s = Θ_K(log n)`.

**(B) PROBADO: (N1) es FALSA con `s ≥ 3,5·ln n`, y el testigo es `G(n,½)`.** O sea: «chico» no puede pasar de
`O(log n)` ni siquiera en el grafo con `hom ≤ 2log₂ n`.
Prueba. Si todo `s`-subconjunto de `S` tiene `≥ m` vecinos comunes, contando pares (`T`, vecino común):
`Σ_v C(d_S(v), s) ≥ m·C(|S|, s)`, luego `Σ_v (d_S(v)/|S|)^s ≥ m`.
En `G(n,½)`, con probabilidad `1−o(1)`, para todo `S` con `|S| ≥ 32 ln n` hay menos de `j = 32 ln n` vértices `v`
con `d_S(v) ≥ ¾|S|`: para `S` y `j` vértices fijos la probabilidad es `≤ e^{−|S|j/8}` (Hoeffding, aristas
independientes), y `n^{|S|+j}·e^{−|S|j/8} ≤ n^{−|S|}` porque `|S|j/8 = 4|S| ln n ≥ 2(|S|+j) ln n` cuando `|S| ≥ j`.
Entonces `m ≤ 32 ln n + n(¾)^s`. Con `m = n^{c''} ≥ 64 ln n` queda `s ≤ (1−c'')·ln n / ln(4/3) < 3,48·ln n`.
(Los vértices de `S` mismos entran en la suma sin cambiar la cota, con `|S|−1` en lugar de `|S|`.)

**(B′) PROBADO: en la clase del núcleo, `hom < n^c`, «chico» es una constante: `s ≤ 4/c`.** Testigo
`G(n,p)` con `p = n^{−c/2}`. Está en la clase a.a.s.: `ω = O(1/c)` y `α ≤ (2/p)·ln n + 1 < n^c` para `n` grande
(primer momento: `C(n,a)(1−p)^{C(a,2)} ≤ exp(a·ln n − p·a(a−1)/2) → 0` si `a − 1 > (2/p) ln n`). El número
esperado de pares (`T`, `M`) con `|T| = s`, `|M| = m ≥ s`, disjuntos y completos entre sí es
`≤ n^{s+m}p^{sm} = n^{s+m−csm/2} ≤ n^{m(2−cs/2)} → 0` si `s > 4/c`. Luego a.a.s. ningún `s`-conjunto con
`s > 4/c` tiene `s` vecinos comunes, y menos `n^{c''}`. Con (A) (`s < 1/c` alcanzable) el orden `Θ(1/c)` es el
correcto. El mismo testigo está en el informe 05 del enjambre (ítem «Grafos sin homogéneos de tamaño `n^ε`»),
con otra finalidad.

**(C) Consecuencia, PROBADO:** el banco de (N1) controla, por vértice del banco, a lo sumo `O(log n)` coordenadas
de su traza sobre `S`, y sólo del lado «adyacente». Un banco de trazas exactas sobre un conjunto de orden
`N = n^{c'''}` pide `N` coordenadas. La lectura «todo subconjunto de tamaño `n^ε` de `S`» está REFUTADA por (B).

## 3. Qué no

**(N2) con `s = O(log n)`: ABIERTO, sin argumento, y no lo puedo refutar con un grafo.** Un contraejemplo a (N2)
sería un grafo con `F < n^{c'''}` para todo `c''' > 0`, es decir una refutación de `F(n) ≥ n^c`, que el repo
tiene abierta (el techo conocido es `O(√n)`). Ningún host de la lista (`G(n,½)`, `G ⊔ Ḡ`, `Q_t[G]`, Paley,
circulantes primos) tiene `F` subpolinomial conocido, así que ninguno mata (N2) como implicación.
Lo que sí digo es que (N2) no es una consecuencia de (N1): es el problema entero, porque (N1) con `s = O(1)` vale
en **todo** grafo con `hom < n^c` (A), o sea que como hipótesis no agrega nada a `hom < n^c`.

## 4. Primer paso que falla

La corrección de grados. Sea `U ⊆ S` casi regular, `|U| = N`, y `T ⊆ U` el conjunto de vértices con déficit,
`|T| ≤ s`. Un vecino común `w` de `T` sube en 1 el grado de `T`, pero su adyacencia con `U ∖ T` no está
controlada por (N1): cambia el grado de un subconjunto arbitrario de los otros `N − s` vértices. En `G(n,½)` ese
subconjunto tiene tamaño `≈ (N−s)/2` para `w` típico (heurística, no probado para todo `U`). Para que agregar `w`
conserve la casi regularidad haría falta `N(w) ∩ U = T` exacto (o un patrón prescrito), y eso es una traza exacta
sobre `N` coordenadas: justo lo que el banco de Howe da y el de (N1) no. Además `w` tiene que quedar con grado
`d` dentro de `U ∪ W`, lo que pide controlar `|N(w) ∩ U|`, tampoco dado. Con `N ≤ s = O(log n)` el argumento
cerraría, pero da `F ≥ O(log n)`: Ramsey, sin ganancia.
Por (B), ningún refinamiento de la elección de `S` arregla esto: el tope `s = O(log n)` es del grafo, no del lema.

## 5. Entierro: la interfaz `HasSample` de Howe (informes 05 y 17 del enjambre)

**Actualización de la sesión siguiente: dentro de la interfaz de Howe la ruta está muerta.**
Leído por mí: `~/howe82/Conjectures/Erdos/P82/Part000.lean:573–583` (`Installed`) y `Part001.lean:1350–1361`
(`HasSample`, `HasSample.extract`); `review/enjambre/05_potencia_barrera_del_metodo.md` (tabla T1–T4, §3.2) y
`review/enjambre/17_gate_barrera_cuadratica.md` (§0, enunciado (B), T2′). Doy por bueno, sin recompilar ni
rehacer la cuenta, el enunciado (B) del gate 17 (un agente).

1. **El banco de Howe es bilateral y el de (N1) no. LEÍDO.** `Installed` pide
   `xedge : edge G (x i) (a r) = side (o i) r.2.2`, `yedge : edge G (y j) (a r) = D.hit (w j) r` y
   `aedge : edge G (a r) (a s) = D.edge r s`: cada vértice de banco `a(r)` tiene prescrita su adyacencia **y su no
   adyacencia** con todos los `x_i`, con todos los `y_j` y con el resto del banco. Un vecindario común de (N1) sólo
   da «adyacente», y sólo contra un `T` de `≤ s` vértices. No instancia `Installed` salvo que `X`, `Y` y el banco
   quepan en ese control, o sea orden `O(s)`.
2. **Aunque se lo instancie, `HasSample` no pasa de `(s+1)^{4/3}`.** Gate 17 (B): `HasSample G b` implica `b < k`,
   `k·t < (s+1)²` y `k < (s+1)^{4/3}`, con `k = |X|`, `t = |Y|`, `s = |S|` y constantes absolutas. Además, por
   `xedge`, para cada lado `u` los `108s` vértices `a(r)` con `r.2.2 = u` son adyacentes a todos los `x_i` con
   `o_i = u` (gate 17, prueba de T2′): la interfaz **exige** un par completo de lados `(108s, ≥ k/2)`. Para
   `k = n^{c'''}` haría falta `s > n^{3c'''/4} − 1` vértices con `n^{c'''}/2` vecinos comunes. En `G(n,½)` eso
   es imposible por el primer momento de 17-T2′, que es sobre un solo par: a.a.s. no hay pares completos con los
   dos lados `≥ 2log₂ n + 1` (`n^{2a}2^{−a²} → 0`), luego `108s ≤ 2log₂ n` en cuanto `k/2 > 2log₂ n`. ((B) de este
   informe habla de todos los subconjuntos de un `S` y no es lo que se usa acá.) En `G(n, n^{−c/2})` es imposible
   por (B′), que sí es sobre un solo par: `108s ≤ 4/c` en cuanto `k/2 ≥ 108s`.
   **REFUTADO, condicionado a (B) del gate 17:** con el banco de (N1) dentro de `HasSample`, en `G(n,½)` se
   certifica `k = O(L^{4/3})` y en `G(n, n^{−c/2})` `k = O_c(1)`. Es lo que ya decían 05-T2 y 17-T2′ («el banco
   es un objeto de tipo Ramsey»): la elección aleatoria dependiente no cambia el objeto, sólo cómo se lo encuentra.
3. **Lo que el entierro NO cubre.** Gate 17 §0: fuera de `Sample`, «banco de trazas exactas + demanda exacta +
   corrección» admite `k` arbitrario con `s` constante (ejemplo `K_{d,d}` menos una arista), así que no hay barrera
   para toda arquitectura. Un esquema nuevo de corrección con vecindarios unilaterales queda sin refutar y sin
   argumento (§3, §4).
4. **Antecedentes en el repo** (grep de `dependent random` y `aleatoria dependiente`):
   `documentos/nota_structural_intractability_draft_v0.md` §3.1 lo descarta por densidad («cannot be used for very
   sparse graphs», cita del survey de Fox–Sudakov **sin cotejar por mí**); acá no aplica tal cual, porque bajo
   `hom < n^c` la densidad `n^{−c}` alcanza para `s = O(1/c)` (A). `documentos/equipo_2026-10-07/PIZARRA.md:185` lo
   nombra como pregunta de antecedentes, sin resultado. En `MAPA.md` y en
   `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` el grep no da nada: no hay entierro previo con ese nombre.
5. Filtro del injerto (07/10, `documentos/equipo_2026-10-07/SINTESIS_2026-10-07.md`, citado por la cabecera de
   `AGENTS.md`, sin releer): bajo `F` chico sólo sirven enunciados agregados. Es coherente con §3 y no lo usé.

## 6. Forma más débil que todavía daría `n^c`

Haría falta un banco **bilateral** sobre conjuntos grandes: `S` de orden `n^{c'}` y, para cada `T ⊆ S` chico,
muchos `w` con `N(w) ∩ S' = T` para algún `S' ⊆ S` de orden `n^{c'''}` fijado de antemano. En `G(n,½)` eso es
falso por entropía (`2^{-|S'|}·n < 1` si `|S'| > log₂ n`): REFUTADO por conteo de primer momento, misma cuenta
que (B). La forma unilateral con `s = O(log n)` sobrevive como enunciado (A) y no alcanza (§4).

## 7. Control chico

MEDIDO (segundos, un núcleo, `python3`; no prueba nada asintótico). Mínimo, sobre 20.000 `s`-subconjuntos al
azar de `V`, del número de vecinos comunes, contra `n/2^s`:

| `s` | `G(512,½)`, semilla 0 | Paley `p = 509` | `n/2^s` |
|---|---|---|---|
| 1 | 221 | 254 | 256 |
| 2 | 80 | 126 | 128 |
| 3 | 35 | 58 | 64 |
| 4 | 10 | 20 | 32 |
| 5 | 4 | 5 | 16 |
| 6 a 12 | 0 | 0 | ≤ 8 |

El vecindario común cae como `n·2^{−s}` y se vacía en `s = 6 < log₂ n = 9`. Alcance: es un mínimo sobre una
muestra con `S = V`, o sea cota **superior** del mínimo real; no mide el mejor `S` de (N1). Es coherente con (B)
y no lo reemplaza.

```python
import random
def gnp(n,seed):
    r=random.Random(seed); a=[0]*n
    for i in range(n):
        for j in range(i):
            if r.random()<.5: a[i]|=1<<j; a[j]|=1<<i
    return a
def paley(p):
    q={x*x%p for x in range(1,p)}; a=[0]*p
    for i in range(p):
        for j in range(p):
            if i!=j and (i-j)%p in q: a[i]|=1<<j
    return a
def run(name,a):
    n=len(a); r=random.Random(1); out=[]
    for s in range(1,13):
        mn=n
        for _ in range(20000):
            T=r.sample(range(n),s); c=(1<<n)-1
            for t in T: c&=a[t]
            mn=min(mn,bin(c).count('1'))
        out.append((s,mn,round(n/2**s,1)))
    print(name,n,out)
run('gnp',gnp(512,0)); run('paley',paley(509))
```

## 8. Siguiente paso concreto

Ninguno dentro de `HasSample`: lo cierra §5.2. Si alguien insiste con esta ruta, lo primero que tiene que escribir
es un lema de corrección que use sólo adyacencia unilateral contra conjuntos de tamaño `≤ 4/c` y que controle la
traza de cada vértice agregado sobre el resto del casi regular; sin eso (N2) es `F(n) ≥ n^c` con otro nombre.
Conviene además un gate de (B) y (B′) por otro agente: son cuentas de primer momento cortas, escritas a
contrarreloj, y de ellas cuelga el veredicto.

## 9. Resumen de etiquetas

| Afirmación | Etiqueta |
|---|---|
| (N1) con `s < (1−c')(1−c'')/c`, constante | PROBADO (A) |
| (N1) con `s > 4/c`, en la clase `hom < n^c` | REFUTADO (B′), testigo `G(n, n^{−c/2})` |
| (N1) con `s ≥ 3,5 ln n`, aun con `hom ≤ 2log₂ n` | REFUTADO (B), testigo `G(n,½)` |
| El banco de (N1) instancia `Installed` de Howe | REFUTADO por lectura: es unilateral (§5.1) |
| Con el banco de (N1), `HasSample` da `n^{c'''}` | REFUTADO, condicionado a (B) del gate 17 (§5.2) |
| (N2) con un esquema de corrección nuevo, fuera de `HasSample` | ABIERTO, sin argumento; primer paso que falla en §4 |

Sin gate: todo lo de este informe es de un agente. La lectura que refuto es «reemplazar el banco **en la prueba de
Howe**», que es lo que dice el núcleo; la última fila de la tabla no está refutada.

ESTADO: REFUTADO — como reemplazo del banco dentro de la prueba de Howe: el banco por elección aleatoria dependiente es unilateral, sólo alcanza subconjuntos de tamaño `≤ 4/c` (o `O(log n)` en `G(n,½)`), y con él `HasSample` certifica a lo sumo `O(log^{4/3} n)` (condicionado a (B) del gate 17, de un agente); un esquema de corrección nuevo fuera de esa interfaz queda ABIERTO, sin argumento, y no es refutable con un grafo sin refutar `F(n) ≥ n^c`.
