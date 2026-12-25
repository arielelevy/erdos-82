# Encargo 73 · Ruta hacia `n^c`: regular = casi regular + grados congruentes

Autor: un agente (Claude Fable 5.2), sin subagentes, **sin gate**. 24/12/2026, objetivo `17442acd`. La sesión se cortó
una vez por límite de uso y se retomó; plazo total efectivo: unos 30 minutos. `~/howe82` no se consultó (no hace
falta para este encargo).

**Resumen en tres líneas.** El núcleo (congruentes módulo `q` y spread `< q` ⇒ regular) es cierto y trivial. El
«primer lema» de la ruta, enunciado con las dos propiedades a la vez, **es equivalente a `F(n) ≥ n^c`**: no reduce
nada. La única forma que reduciría algo, la **secuencial** (primero casi regular, después congruente adentro), es
**falsa**, con contraejemplo explícito de `2q+2` vértices; y en `G(n,½)` la cuenta de primer momento muestra que la
única reparación barata (controlar el spread borrando pocos vértices) es vacía. Además (§0 bis) el insumo
«inducido de grados congruentes módulo `q`» con `q ≥ 3` **ya estaba enterrado en el repo el 22/08**: estado CORTADO.

## 0. Búsqueda previa en el repo

- `grep` de `congruen|Gallai|Caro|mod q` en `MAPA.md`, `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` y
  `review/enjambre/06_…`, `07_…`, `13_…`: **sin apariciones de esta ruta** en esos cinco archivos. No encontré un
  entierro literal de «casi regular + congruencia módulo `q`». Hay archivos en `documentos/` que el grep marca
  (`escalera_modular_LITERATURA_2026-08-22.md`, `escaleras_alternativas_2026-08-22.md`,
  `ronda4/A_primos/INFORME.md`, `review/enjambre/10_antecedentes.md`). Los dos primeros los cotejé después, en parte:
  ver §0 bis, que **cambia la conclusión a entierro repetido**. Los otros dos no los leí.
- Lo que sí está en `AGENTS.md` y toca la ruta: Gallai aparece en Gate 3 («lo real es Gallai, y por álgebra lineal
  sobre `F₂`, que no sobrevive a `Z/q` con `q ≥ 3`»). Esa frase es compatible con lo de abajo: para `q = 2` hay
  herramienta lineal; para `q` creciente no.

### 0 bis. Cotejo hecho después (actualiza el punto anterior): la ruta repite un entierro del 22/08

Leí la cabecera y los §§1–3 (hasta el argumento de `K_n`) de `documentos/escalera_modular_LITERATURA_2026-08-22.md`,
y sólo las líneas que devuelve un `grep` en `documentos/escaleras_alternativas_2026-08-22.md` (no la nota entera).
Lo que dicen, citado:

- El objeto `M_q` (mayor inducido con grados congruentes módulo `q`) **ya está definido y medido en el repo**, y su
  cota inferior para `q ≥ 3` es un abierto de la literatura: tabla de la nota, «`q ≥ 3`: ABIERTO, ni la partición ni
  la versión de un solo bloque» (pregunta de Caro–Krasikov–Roditty; la nota cita un survey: «This deterministic
  problem is very much open»). Sólo `q = 2` está probado (`M_2 ≥ n/2`, Gallai). **Eso lo leí en la nota del repo,
  no en las fuentes.**
- «La escalera hereda el abierto de CKR» (§2: elegir el residuo compra un factor `1,00–1,11` en los hosts que
  importan; medido, `n ≤ 20`).
- «La ruta por PARTICIONES está muerta, por `K_n`» (§3, etiquetado ahí Probado, tres líneas).
- `escaleras_alternativas`, l. 61 y 71: la coordenada «modular `deg mod q`» figura como «MALA: los residuos saltan»
  bajo borrado de vértices y «PROBADO, sólo a `q = 2`»; l. 134: «la respuesta … a "¿hay otra escalera?" es no».
  Es el mismo fenómeno que mi refutación del Lema 1-sec (no herencia), dicho para el residuo en vez del spread.

**Consecuencia.** El segundo insumo de la ruta del encargo («un inducido de grados congruentes módulo `q ≈ spread`»,
de orden polinomial, con `q` creciente) es exactamente `M_q` con `q ≥ 3`: el entierro del 22/08. La ruta del encargo
difiere de la escalera en que usa un solo módulo `q ≈ spread` en vez de `2 → 4 → 8 …`, pero necesita **más** que la
escalera (`q` polinomial en `n`, no fijo). **Variante mínima que lo esquiva:** no la encontré; la candidata del §1
(Lema 1-bor) esquiva la no-herencia pero no el abierto de `M_q`, y §3 la muestra vacía en `G(n,½)`.
Lo nuevo de este informe respecto del 22/08: la Proposición 1 (la forma simultánea es el problema), el testigo
`K_{1,q+1} ⊂ K_{q+1,q+1}` y el Lema 2 / Corolario 2 (`M_q(G(n,½)) ≲ n/q` para `q` creciente; la nota vieja mide `q`
chico). No verifiqué si el Corolario 2 ya está en otra nota del repo.

## 1. Enunciados

**Lema 0 (núcleo).** Sea `H` un grafo finito y `q ≥ 1` entero. Si todos los grados de `H` son congruentes módulo `q`
y `Δ(H) − δ(H) < q`, entonces `H` es regular.
**PROBADO.** Dos grados `d, d'` cumplen `q | d − d'` y `|d − d'| < q`, luego `d = d'`. Sin constantes.

**Lema 1 (el «primer lema» de la ruta, forma simultánea).** Existe `c > 0` tal que para todo `n ≥ n₀` y todo grafo
`G` de `n` vértices existen un entero `q ≥ 1` y `W ⊆ V(G)` con `|W| ≥ n^c`, los grados de `G[W]` congruentes módulo
`q` y spread de `G[W]` menor que `q`. Daría `F(n) ≥ n^c` con el mismo `c`.

**Proposición 1 (el Lema 1 es el problema).** Para todo grafo `G` y todo `k`: existe `(q, W)` como en el Lema 1 con
`|W| ≥ k` **si y sólo si** `F(G) ≥ k`.
**PROBADO.** (⇒) Lema 0. (⇐) Si `G[W]` es regular, tomar cualquier `q ≥ 1`: los grados son iguales y el spread es
`0 < q`. En particular el Lema 1 ⟺ `F(n) ≥ n^c`: la descomposición no baja la dificultad mientras las dos
propiedades se pidan **del mismo** `G[W]`. Etiqueta del Lema 1: **ABIERTO** (es `F(n) ≥ n^c`, abierto según la
cabecera de `AGENTS.md`).

**Lema 1-sec (la forma que sí reduciría: secuencial).** «Si `G[U]` tiene spread `s` y `W ⊆ U` tiene los grados de
`G[W]` congruentes módulo `q` con `q > s`, entonces `G[W]` es regular.» Es lo que haría falta para **componer** un
teorema de inducido casi regular con un teorema de inducido congruente.
**REFUTADO**, para todo `q ≥ 2`. Testigo: `U = K_{q+1,q+1}` (regular, spread `s = 0 < q`), `W` = un vértice de un
lado y los `q+1` del otro. `G[W] = K_{1,q+1}`: grados `q+1` y `1`, congruentes módulo `q`, spread `q ≥ q`, no
regular. Causa: ni el spread ni la congruencia son hereditarios; el spread de `G[W]` no lo controla el de `G[U]`.
El control de §4 lo muestra además en hosts regulares genuinos (Paley 13: 260 inducidos de grados pares no
regulares; circulante `p = 19`: 4769).

**Lema 1-bor (variante mínima que esquiva la refutación).** Si `G[U]` tiene spread `s`, `D ⊆ U`, `|D| ≤ d`, y los
grados de `G[U∖D]` son congruentes módulo `q` con `q > s + d`, entonces `G[U∖D]` es regular de orden `≥ |U| − d`.
**PROBADO** (borrar `d` vértices mueve cada grado en a lo sumo `d`, luego spread `≤ s + d < q`; Lema 0). Es la única
forma en que el spread del host se transmite. Su **disponibilidad** es lo que habría que probar, y §3 muestra que en
`G(n,½)` es vacía salvo que `|U| = O(q log n)`.

## 2. Sobre el insumo «AKS, Teor. 1.2, orden lineal»

**No leí la fuente acá** (sin PDF en la carpeta; no usé servicios externos). De memoria del resumen de
Alon–Krivelevich–Sudakov, *Large nearly regular induced subgraphs* (2008), sin cotejar: definen `f(n,c)` = mayor
orden garantizado de un inducido con `Δ ≤ c·δ`, y enuncian `n^{1−O(1/c)} ≤ f(n,c) ≤ O(cn/log n)` para `c > 2,1` fijo
y `f(n,1+η) ≥ n^{Ω(η²/ln(1/η))}`. **Si eso es así**, (a) la casi-regularidad de AKS es de **razón** `Δ/δ ≤ c`, no
de spread aditivo, y (b) con razón acotada **no hay orden lineal** (techo `O(cn/log n)`). Con razón `c` y grados
`Θ(m)` el spread es `Θ(m)`, de modo que `q > spread` obliga a `q = Θ(|U|)`, y congruencia módulo `q ≥ ` grado máximo
es regularidad a secas. Etiqueta: **PARCIAL / sin cotejar**; hay que leer el Teor. 1.2 antes de usar la frase «casi
regular de orden lineal» en ningún documento. La conclusión de este informe no depende de esto: §1 y §3 valen con
cualquier insumo de casi-regularidad.

## 3. `G(n,½)`: cota de primer momento para inducidos congruentes

**Lema 2.** Sea `G = G(n,½)`, `2 ≤ q`, `R` un conjunto fijo de `r` vértices. Entonces
`P(los grados de G[R] son todos congruentes mód q) ≤ q · Π_{t=1}^{r−1} (1/q + 1/√t)`.
**PROBADO** (prueba completa, corta). Fijar el residuo `a` (factor `q`). Ordenar `R = {v₁,…,v_r}` y exponer, para
`i = 1,…,r−1`, las aristas de `v_i` hacia `v_{i+1},…,v_r`: su número `X_i ~ Bin(r−i,½)` es independiente de lo ya
expuesto, y `deg(v_i) = B_i + X_i` con `B_i` ya determinado. Luego la probabilidad es
`≤ Π_i sup_b P(Bin(r−i,½) ≡ b mód q)`. Como la binomial es unimodal, la suma de sus pesos sobre una progresión de
razón `q` es `≤ máx + (1/q)·(masa total)`, y `máx_x P(Bin(t,½) = x) ≤ 1/√t` para `t ≥ 1` (central
`≤ √(2/(πt))`; `t = 1`: `½`). ∎

**Corolario 2.** Sea `M_q(G)` el mayor orden de un inducido con grados congruentes módulo `q`. Si
`q³ log q ≤ n` y `q ≥ 4`, entonces `M_q(G(n,½)) ≤ 2e²·n/q` con probabilidad `1 − o(1)`.
**PROBADO módulo la aritmética siguiente (hecha a mano, sin gate).** Para `t ≥ q²` cada factor es `≤ 2/q`; los
demás `≤ 1`·(se acotan por `1` salvo que son `≤ 3/2`; usar `≤ 2`·… — ver salvedad). Con `r ≥ 2e²n/q`:
`E[#] ≤ q·(en/r)^r·(2/q)^{r−q²}·C^{q²} ≤ exp(log q + q² log(Cq/2) − r)`, porque `(en/r)(2/q) ≤ 1/e`. Con
`q³ log q ≤ n` es `r ≥ 2e² q² log q`, que domina `q² log(Cq/2) + log q + 2 log n` si además `q ≥ log n`; sumando
sobre `r' ≥ r` da `o(1)`. **Salvedad:** los factores con `t < q²` son `1/q + 1/√t`, que para `t = 1` vale `> 1`
(`1/q + 1`); por eso el `C^{q²}` con `C ≤ 2`, y por eso pido `q ≥ log n` para absorber `2 log n`. Para `q` fijo el
enunciado da sólo `M_q ≤ C'n` (trivial). Constantes: absolutas; no optimizadas.

**Lectura para la ruta (PARCIAL, heurística desde el Corolario 2).**
- Paso «congruente módulo `q`» en `G(n,½)`: orden `≲ n/q`. Un `r`-conjunto típico tiene spread `≈ √r`; pedir
  `q > √r` con `r ≲ n/q` da `r ≲ n^{2/3}`: es la cota de primer momento conocida para regulares inducidos, y la
  verdad es `Θ(√n)` (cabecera de `AGENTS.md`: Dyson–McKay). La ruta no gana nada sobre el conteo directo.
- Lema 1-bor en `G(m,½)`: hay `C(m,d)` elecciones de `D` y cada una deja congruentes `r = m − d` vértices con
  probabilidad `≤ q(2/q)^{r−q²}`-ish; con `d < q` hace falta `(em/d)^d ≳ (q/2)^{r − q²}`, es decir
  `r ≲ q² + d·log(em/d)/log(q/2)`. O sea `|U| = r + d = O(q² )` y, fuera de la ventana `t < q²` donde el Lema 2 no
  aprieta, `O(q log m)`: el host casi regular útil tiene orden polinomial en `q`, y entonces «spread `< q`» sobre un
  host de orden `≤ q²` **no es casi-regularidad lineal: es spread `≳ √|U|`, lo típico**. El insumo AKS no aporta.

## 4. Testigos, uno por uno

Por la Proposición 1, **ningún testigo puede refutar el Lema 1 sin refutar `F(n) ≥ n^c`**; lo que cada testigo decide
es si alguna forma **secuencial** sobrevive. Ninguna sobrevive.

| Testigo | Qué pasa | Etiqueta |
|---|---|---|
| `G(n,½)` | Corolario 2: `M_q ≲ n/q`; el spread de un congruente típico es `≈ √r`, no `< q`. A `n = 16` (control): `M_2 = 11` con spread `4`, `M_3 = 9` con spread `3`, y recién a `q ≥ 4` coincide con `F = 8` | PROBADO (Lema 2) + control |
| `G ⊔ Ḡ` | Control con `G = G(8,½)`: `F = 10`, `M_2 = 11` con spread `2 ≥ q`; 1374 inducidos pares no regulares. No leí `documentos/F_dens_dilucion_2026-09-05.md` | Medido, `n = 16` |
| `Q_t[G]` | **No hecho**: no llegué a leer la definición exacta en el repo (`AGENTS.md`, B §11). Sin afirmación | ABIERTO |
| Paley | `P₁₃`, `P₁₇`: host regular (spread `0`) y aun así 260 / 2210 inducidos de grados pares no regulares, 26 mód 3 en `P₁₃`, 34 mód 4 en `P₁₇`. Refuta 1-sec dentro de la familia | Medido + Lema 1-sec |
| Circulante primo | `p = 19`, `±{2,4,5}` (el del censo de B): 4769 pares no regulares, 133 mód 3 | Medido |
| «código-ventana» | **No hecho** (no construido; plazo) | ABIERTO |

Control (exhaustivo sobre todos los subconjuntos; unos 30 s en un núcleo). Salida literal:

```
Paley13 n=13 F=13 M_2..M_7=13(spread 0) | congruentes no regulares: {2: 260, 3: 26, 4: 0, 5: 0, 6: 0, 7: 0}
Paley17 n=17 F=17 M_2..M_7=17(spread 0) | congruentes no regulares: {2: 2210, 3: 0, 4: 34, 5: 0, 6: 0, 7: 0}
G(16,1/2) seed1 n=16 F=8 M_2=11(spread 4) M_3=9(spread 3) M_4..M_7=8(spread 0) | {2: 1343, 3: 66, 4: 3, 5: 0, 6: 0, 7: 0}
G(16,1/2) seed2 n=16 F=8 M_2=11(spread 4) M_3=9(spread 3) M_4..M_7=8(spread 0) | {2: 1348, 3: 51, 4: 1, 5: 0, 6: 0, 7: 0}
G u comp(G), G=G(8,1/2) n=16 F=10 M_2=11(spread 2) M_3..M_7=10(spread 0) | {2: 1374, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0}
Circ19 n=19 F=19 M_2..M_7=19(spread 0) | {2: 4769, 3: 133, 4: 0, 5: 0, 6: 0, 7: 0}
```

(`M_q` = mayor orden con grados congruentes mód `q`; «spread» es el del testigo de `M_q` encontrado, no el mínimo
entre los de ese orden. Abrevié `M_2..M_7` donde eran iguales.) No prueba órdenes ni asintótica.

```python
import random
def run(name, n, adj):
    best = {q:(0,None) for q in range(2,8)}; F = 0; viol = {q:0 for q in range(2,8)}
    for S in range(1, 1<<n):
        vs = [v for v in range(n) if S>>v&1]; k = len(vs)
        ds = [bin(adj[v]&S).count('1') for v in vs]; mn, mx = min(ds), max(ds)
        if mn == mx: F = max(F, k)
        for q in range(2,8):
            r = ds[0] % q
            if all(d % q == r for d in ds):
                if k > best[q][0]: best[q] = (k, mx-mn)
                if mx != mn: viol[q] += 1
    print(name, "n=%d"%n, "F=%d"%F, " ".join("M_%d=%d(spread %d)"%(q,best[q][0],best[q][1]) for q in best),
          "| congruentes no regulares:", viol, flush=True)
def paley(p):
    qr = {x*x%p for x in range(1,p)}
    return [sum(1<<j for j in range(p) if j!=i and (i-j)%p in qr) for i in range(p)]
def gnp(n, seed):
    rnd = random.Random(seed); a=[0]*n
    for i in range(n):
        for j in range(i):
            if rnd.random()<0.5: a[i]|=1<<j; a[j]|=1<<i
    return a
def comp(a):
    n=len(a); full=(1<<n)-1
    return [(~a[i])&full&~(1<<i) for i in range(n)]
def dunion(a,b):
    n=len(a); return a+[x<<n for x in b]
run("Paley13",13,paley(13)); run("Paley17",17,paley(17))
for s in (1,2): run("G(16,1/2) seed%d"%s,16,gnp(16,s))
g=gnp(8,3); run("G u comp(G), G=G(8,1/2)",16,dunion(g,comp(g)))
p=19; S={2,4,5,17,15,14}
run("Circ19",19,[sum(1<<j for j in range(p) if (i-j)%p in S) for i in range(p)])
```

## Qué queda probado

- Lema 0 (núcleo). PROBADO.
- Proposición 1: el Lema 1 simultáneo ⟺ `F(n) ≥ n^c`. PROBADO. La ruta, así enunciada, es una reescritura.
- Lema 1-sec (composición secuencial): REFUTADO para todo `q ≥ 2`, testigo `K_{1,q+1} ⊂ K_{q+1,q+1}`.
- Lema 1-bor (borrado de `≤ d` vértices con `q > s + d`): PROBADO como implicación; su disponibilidad no.
- Lema 2 (probabilidad de congruencia en `G(n,½)`): PROBADO. Corolario 2: probado con aritmética a mano, sin gate.

## Qué no

- Ningún avance hacia `F(n) ≥ n^c`. El Lema 1 queda ABIERTO y es el problema.
- El enunciado de AKS Teor. 1.2 no está cotejado; mi recuerdo contradice «orden lineal» con razón acotada.
- Testigos `Q_t[G]` y «código-ventana»: no hechos. Las dos notas de «escalera modular» están leídas sólo en parte
  (§0 bis dice qué partes).
- La lectura de §3 para 1-bor es heurística (ventana `t < q²` sin apretar).

## Primer paso que falla o falta

La **composición**: no existe enunciado intermedio entre «casi regular» y «congruente» que se herede a
subconjuntos. Sublema que haría falta, y que es falso tal cual (Lema 1-sec): que el spread de `G[W]` se controle por
el de `G[U]`. La reparación 1-bor exige `|U∖W| < q`, y en `G(n,½)` eso fuerza `|U| = q^{O(1)}`.

## Siguiente paso concreto

1. Hecho en §0 bis: es un entierro repetido (escalera modular, 22/08). La «escalera de módulos `2 → 4 → 8`» que yo
   iba a proponer acá **es** esa ruta enterrada: no proponerla de nuevo.
2. Leer AKS Teor. 1.2 en la fuente y corregir la frase «casi regular de orden lineal» si corresponde.
3. Leer entera `escaleras_alternativas_2026-08-22.md` (sólo vi líneas sueltas) y el resto de
   `escalera_modular_LITERATURA` (§4 en adelante, «lo que sobrevive: una REDUCCIÓN») para confirmar que no queda una
   rendija que este informe ignore.
4. Si se quiere dejar algo útil de este frente: pasar por gate el Corolario 2 (aritmética a mano) y completar los
   testigos `Q_t[G]` y «código-ventana», que quedaron sin hacer.

ESTADO: CORTADO — la ruta necesita un inducido de grados congruentes módulo `q ≥ 3` (aquí `q` polinomial), que es el objeto `M_q` enterrado el 22/08 en `documentos/escalera_modular_LITERATURA_2026-08-22.md` (abierto de Caro–Krasikov–Roditty; residuos no hereditarios según `escaleras_alternativas_2026-08-22.md`); además, probado acá, la forma simultánea del primer lema equivale a `F(n) ≥ n^c` y la secuencial es falsa (`K_{1,q+1} ⊂ K_{q+1,q+1}`).
