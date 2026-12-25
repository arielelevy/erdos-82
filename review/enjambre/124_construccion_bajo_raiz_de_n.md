# 124 · ¿Una construcción con `F = o(√n)` fuera de aristas independientes?

24/12/2026. Encargo 124 del enjambre en erdos4 (tandas 5 a 8, objetivo `17442acd`). Autor: una sesión de
`claude-fable-5-2`, sola y sin subagentes; se cortó una vez por límite de uso y siguió. **Sin gate.** Todo es en
papel, salvo el control chico de §6, que no prueba nada asintótico. Lean de Howe: no lo usé (la prueba formal no toca
el techo).

Leí: cabecera del 23/12 de `AGENTS.md` y `review/enjambre/13_techo_bajo_raiz_de_n.md` (§0 a §2; el resto no llegué a
leerlo). No leí los informes 18 y 70 (gate de 13 y techo de `HasSample`): lo que digo de 13 es lo que dice 13.

## 0. Resumen

| # | Enunciado | Etiqueta |
|---|---|---|
| C0 | Cayley aleatorio **completo** sobre cualquier grupo: `F(G) = n`, porque `G` es regular. No sirve tal cual | PROBADO (trivial) |
| C1 | Modelo `Cay(Z_2^d, S)[W]` (§1). Si `U ⊂ W` es Sidon, `G[U]` tiene **exactamente** la ley de `G(k,½)`. Si `W` es Sidon, `G` es `G(n,½)` | PROBADO (§2) |
| C2 | En ese modelo, para **todo** `U` con `|U| = k` y todo `t`: `P(G[U] t-regular) ≤ Π_i min(1, √(2/(π f_i)))`, con `f_i` el número de sumas frescas de la fila `i` (§3). En términos del doblamiento `σ = |U +̂ U|/k`: `P(G[U] regular) ≤ k·(4/(πσ))^{σ/4}` si `σ > 4/π` | PROBADO (§3) |
| C3 | Primer momento: `E#{U ⊂ W regulares, |U| = k} ≥ Sid_k(W)·p_k`, con `Sid_k(W)` el número de `k`-subconjuntos Sidon de `W` y `p_k = P(G(k,½) regular)`. La dependencia del modelo **no baja** el primer momento por debajo del de `G(n,½)` restringido a los Sidon | PROBADO (§4), corolario de C1 |
| C4 | Los conjuntos de doblamiento chico tienen probabilidad de regularidad **mayor** que la independiente (ejemplos exactos: clase lateral, probabilidad 1; `H∖T` con `[H:T] = 4`, probabilidad `Θ(1/|H|)`) | PROBADO para los dos ejemplos (§4.2) |
| C5 | «En `Cay(Z_2^d,S)[W]` con `W` aleatorio vale `F = o(√n)`» | **No plausible** por C1 a C4; no lo refuto: falta una cota inferior de `F` en el modelo (ABIERTO, §5) |
| R | Regla que sale de la cuenta: una dependencia que **identifica** aristas (Cayley, sumas, incidencias con simetría) sólo puede subir la probabilidad de regularidad de los conjuntos estructurados y deja intacta la de los genéricos. Para bajar de `√n` la dependencia tiene que **prohibir** el balance de grados, no correlacionar aristas | Heurística, no teorema |

**Respuesta corta.** El modelo con dependencia más natural (Cayley aleatorio, restringido a un subconjunto para que
no sea regular) tiene un primer momento que se calcula bien, y la cuenta sale en contra: sobre los conjuntos Sidon es
idéntico a `G(k,½)`, y sobre los conjuntos con estructura aditiva la probabilidad de ser regular sube. El primer
momento no baja de `n^{2/3}`, que es peor que `√n`. La ruta «Cayley aleatorio» no da una construcción con `F = o(√n)`.

---

## 1. El modelo

`Γ = Z_2^d`, `N = 2^d`. `S ⊂ Γ∖{0}` aleatorio: cada elemento entra con probabilidad `½`, independientemente.
`W ⊂ Γ` con `|W| = n`, **arbitrario** (determinista o aleatorio independiente de `S`). `G = Cay(Γ,S)[W]`: vértices
`W`, y `u ~ v` sii `u + v ∈ S`.

Por qué este: en `Z_2^d` suma y diferencia coinciden, así que no hay orientación; y la única dependencia es que dos
pares `{u,v}`, `{u',v'}` comparten arista sii `u+v = u'+v'`. Pares con sumas distintas son independientes.

Notación: `U +̂ U = {u+v : u ≠ v ∈ U}` (sumas no nulas), `m(U) = |U +̂ U|`, `σ(U) = m(U)/k`. Vale
`k−1 ≤ m(U) ≤ C(k,2)`. `U` es **Sidon** si `m(U) = C(k,2)`.

**C0 (PROBADO).** Con `W = Γ`, `G` es `|S|`-regular y `F(G) = N`. Lo mismo en cualquier grafo de Cayley. Por eso hay
que restringir a `W`. Antecedente en el repo: `F(R − v)` en Cayley abelianos de orden compuesto `≥ √m` (cabecera de
`AGENTS.md`, ola 2 del 13/11, candidata; y frente 07 del enjambre, PARCIAL sin gate): quitar **un** vértice tampoco
baja de `√m`.

## 2. Lema C1 — PROBADO

**Enunciado.** Si `U ⊂ W` es Sidon, las `C(k,2)` indicadoras `1[u+v ∈ S]`, `{u,v} ⊂ U`, son iid Bernoulli(½). Luego
`G[U]` tiene la ley de `G(k,½)`. En particular, si `W` es Sidon, `G` tiene la ley de `G(n,½)`.

**Prueba.** Los `C(k,2)` pares dan sumas no nulas y distintas dos a dos; las indicadoras de elementos distintos de
`Γ∖{0}` son independientes por definición de `S`. ∎

Consecuencia: para `N ≥ n⁴` (existen Sidon de tamaño `≥ c√N` en `Z_2^d`, y un `W` aleatorio de tamaño `n ≪ N^{1/4}`
es Sidon a.a.s. por la cuenta de cuádruplas `n⁴/N`) el modelo **es** `G(n,½)`. La dependencia sólo existe si
`N ≲ n⁴`.

## 3. Lema C2 — PROBADO

**Enunciado.** Sea `U = {u_1,…,u_k} ⊂ W` en cualquier orden. Sea `R_i = {u_i + u_j : j ≠ i}` (son `k−1` elementos
distintos) y `f_i = |R_i ∖ (R_1 ∪ … ∪ R_{i−1})|`. Entonces `Σ_i f_i = m(U)`, `f_i ≤ k − i`, y para todo `t`

    P(G[U] es t-regular) ≤ Π_{i : f_i ≥ 1} √(2/(π f_i)).

Además, si `σ = m(U)/k > 4/π`,

    P(G[U] es regular) ≤ k · (4/(πσ))^{σ/4}.

**Prueba.**
1. `u_i + u_j = u_i + u_{j'}` fuerza `j = j'`, así que `R_i` tiene `k−1` elementos y cada uno aparece una vez en la
   fila `i`. Para `j < i`, `u_i + u_j ∈ R_j`; luego los frescos de `R_i` vienen de `j > i` y `f_i ≤ k−i`. La unión de
   los `R_i` es `U +̂ U`, de donde `Σ f_i = m(U)`.
2. Sea `𝓕_i` la σ-álgebra de `S ∩ (R_1 ∪ … ∪ R_i)`. `deg_U(u_i) = |S ∩ R_i|` es `𝓕_i`-medible, y dado `𝓕_{i−1}`
   vale una constante más una `Bin(f_i, ½)` independiente de `𝓕_{i−1}`.
3. `max_s P(Bin(f,½) = s) = C(f,⌊f/2⌋)2^{−f} ≤ √(2/(πf))` para `f ≥ 1` (cota clásica del coeficiente central; en
   `f = 1` es `½ ≤ 0,80`). Entonces `P(deg(u_i) = t | 𝓕_{i−1}) ≤ min(1, √(2/(πf_i)))`, y la propiedad de torre
   multiplica.
4. Las filas con `f_i < σ/2` suman menos de `kσ/2 = m/2`. Las demás suman `≥ m/2` y cada una vale `≤ k`, así que son
   al menos `m/(2k) = σ/2`. Cada una aporta un factor `≤ √(4/(πσ)) < 1`. Con al menos `σ/2` factores,
   `P(t-regular) ≤ (4/(πσ))^{σ/4}`. Unión sobre los `≤ k` valores de `t`. ∎

Es el Lema U de 13 (§1.2) con «pares frescos» en lugar de «pares»: la exposición sólo gana un factor de
anticoncentración por las sumas que todavía no aparecieron. **No reclamo novedad.** Para `U` Sidon, `σ = (k−1)/2` y
la segunda cota da `k^{−(1−o(1))k/8}`: pierde una constante en el exponente contra el `k^{−k/2}` verdadero. La primera
(producto exacto sobre `f_i = k−i`) no la pierde.

**Límite de C2.** La cota es buena sólo si `σ → ∞`. Para doblamiento acotado no dice nada, y no puede: ver §4.2.

## 4. Primer momento

### 4.1 C3 — PROBADO

Sea `X_k` el número de `U ⊂ W`, `|U| = k`, con `G[U]` regular. Por C1 y C2,

    Sid_k(W) · p_k  ≤  E[X_k | W]  ≤  Σ_{U ⊂ W, |U|=k} k · Π_i min(1, √(2/(π f_i(U)))).

La cota inferior es la del primer momento de `G(n,½)` restringido a los Sidon. Si `k⁴ = o(N)` y `W` es uniforme,
el número esperado de cuádruplas aditivas no triviales en un `k`-subconjunto uniforme de `Γ` es `≤ k⁴/N → 0`, así
que una fracción `1 − o(1)` de los `k`-subconjuntos son Sidon **en media sobre `W`** (PROBADO por Markov; no lo
afirmo para cada `W`). En ese régimen `E X_k ≥ (1−o(1))·C(n,k)·p_k`.

`p_k`: la asintótica de `P(G(k,½) regular)` es `k^{−k/2 + O(k/log k)}` (KSW y McKay–Wormald; **no releída acá**; la
cota superior es el Lema U de 13). Con eso `C(n,k)p_k → ∞` para `k ≤ n^{2/3−ε}`. **Lectura:** en este modelo el primer
momento no muerde por debajo de `n^{2/3}`. Es PARCIAL por la cita de `p_k` y porque el primer momento no acota `F`
por abajo.

### 4.2 C4 — los estructurados suben. PROBADO (dos ejemplos)

- **Clase lateral.** Si `U = H + x` con `H ≤ Γ`, `G[U]` es `|S ∩ H|`-regular: probabilidad `1`, con `σ < 1`.
- **Clase lateral menos un subgrupo.** `U = H ∖ T` con `T ≤ H` de índice 4. Para `u ∈ U`,
  `deg_U(u) = |S ∩ H| − |S ∩ (u+T)|`, y `u + T` recorre las tres clases no triviales de `T`. `G[U]` es regular sii
  las tres `|S ∩ (T+a)|`, que son `Bin(|T|,½)` independientes, coinciden: probabilidad `Θ(1/|T|) = Θ(1/k)`, contra
  `k^{−k/2}` de un conjunto genérico.

O sea: la dependencia de Cayley **regala** regularidad a los conjuntos con estructura aditiva. Lo que los frena es
caber en `W` (costo `(n/N)^k` si `W` es uniforme), no la probabilidad de ser regulares.

### 4.3 Régimen intermedio — ABIERTO

No calculé la suma de la cota superior de §4.1 sobre los `U` con `σ` intermedio (`1 ≪ σ ≪ k`). Hace falta una cota
del número de `k`-subconjuntos de `W` con `m(U) ≤ σk`. Para `σ` acotado la da Freiman–Ruzsa en `Z_2^d` (`U` cabe en
una clase de tamaño `≤ C(σ)k`; **enunciado no releído**), y el conteo quedaría `N^{O(log k)}·e^{O_σ(k)}·(n/N)^k`, que
tiende a 0 si `N ≥ n^{1+a}` y `k ≫ log² n`. **Esto es una cuenta esbozada: PARCIAL.** Para `σ → ∞` no tengo conteo.

## 5. Qué dice esto sobre la pregunta

**C5.** No hay indicio de `F = o(√n)` en este modelo, y sí de lo contrario:

1. La «Regla» de 13 §1.1 pide que la fracción de `k`-conjuntos balanceados, en `k ≈ √n`, sea `≤ k^{−(½+η)k}`. En
   `Cay(Z_2^d,S)[W]` todo vértice tiene grado medio `(k−1)/2` en todo `U`: **todos** los conjuntos están
   balanceados. Falta entero el costo de ventana; por eso el primer momento da `n^{2/3}` y no `√n`.
2. La dependencia agrega eventos de probabilidad alta (C4) y no quita ninguno (C1).

No lo etiqueto REFUTADO: refutar «`F = o(√n)` en el modelo» pide probar `F ≥ c√n` a.a.s., y eso no lo hice. El
segundo momento sobre los Sidon de `W` es la ruta obvia, y no la escribí.

**Los otros modelos del encargo, sin cuenta hecha (todo ABIERTO salvo cita):**

- **Geométrico** (`n` puntos en `S^{D−1}`, arista sii `⟨x,y⟩ ≥ 0`). Con `D` fijo hay cliques lineales (puntos en un
  casquete chico), así que `F ≥ c_D n`. Con `D → ∞` rápido converge a `G(n,½)`. El régimen intermedio no lo calculé.
  En los dos extremos conocidos no baja de `√n`.
- **Producto torcido.** 13, fila P (PROBADO ahí): `F(G₁∗G₂) ≥ F(G₁)F(G₂)` en los cuatro productos estándar. Un
  producto torcido por un cociclo no está cubierto por esa fila; no lo ataqué. **CORTADO** para los productos
  estándar, por 13 §3.2.
- **Incidencia aleatorizada.** No lo ataqué.

**R (heurística).** Las dependencias por identificación de aristas tienen el mismo defecto: en cada `U` el grafo
depende de **menos** bits independientes, y menos bits con las mismas `k−1` restricciones lineales da probabilidad
mayor o igual en los casos que pude calcular. C2 lo cuantifica en una dirección (la cota empeora al bajar `σ`). No
probé monotonía en `σ`: es una observación sobre C1, C2 y C4, no un lema.

## 6. Control chico (no prueba nada asintótico)

`Z_2^4`, 450 conjuntos `U` al azar con `k ∈ {4,5,6}`, enumeración exhaustiva de `S ∩ (U +̂ U)`. Resultado:
**0 violaciones** de `P(regular) ≤ k·Π min(1,√(2/(πf_i)))`; 248 de los 450 eran Sidon y en todos `P(regular)`
coincide con el de `G(k,½)` calculado aparte por enumeración de grafos (tolerancia `1e−12`). Ejemplos:
`{0,1,2,3}` (subgrupo) da `1,0`; `{1,2,3}` da `0,25`; `{1,2,3,5,6,7}` (`m = 7`) da `0,15625`. Corrió en segundos, un
núcleo, sin archivos.

```python
import itertools, math, random
d=4; N=16
def check(U):
    k=len(U)
    sums=sorted({a^b for a,b in itertools.combinations(U,2)})
    idx={s:i for i,s in enumerate(sums)}; m=len(sums)
    seen=set(); f=[]
    for i,u in enumerate(U):
        row={u^v for v in U if v!=u}
        f.append(len(row-seen)); seen|=row
    cnt=0
    for mask in range(1<<m):
        deg=[sum((mask>>idx[u^v])&1 for v in U if v!=u) for u in U]
        if min(deg)==max(deg): cnt+=1
    p=cnt/2**m
    bound=k*math.prod(min(1,math.sqrt(2/(math.pi*x))) if x>0 else 1 for x in f)
    return m,f,p,bound
def preg(k):  # G(k,1/2)
    E=list(itertools.combinations(range(k),2)); c=0
    for mask in range(1<<len(E)):
        deg=[0]*k
        for i,(a,b) in enumerate(E):
            if (mask>>i)&1: deg[a]+=1; deg[b]+=1
        if min(deg)==max(deg): c+=1
    return c/2**len(E)
random.seed(1); viol=0; tot=0; sid=0
pk={k:preg(k) for k in (4,5,6)}
for k in (4,5,6):
    for _ in range(150):
        U=random.sample(range(N),k)
        m,f,p,b=check(U); tot+=1
        if p>b+1e-12: viol+=1
        if m==k*(k-1)//2:
            sid+=1; assert abs(p-pk[k])<1e-12
print("casos",tot,"violaciones",viol,"Sidon",sid)
```

Segundo control, del ejemplo `H∖T` de §4.2: `H = Z_2^4`, `T = {0,1,2,3}`, `k = 12`, enumeración de los `2^15`
valores de `S`. `P(regular) = 0,08447265625 = 346/4096 = Σ_s C(4,s)³/2^{12}`, que es la fórmula de las tres
binomiales iguales.

```python
T={0,1,2,3}; U=[x for x in range(16) if x not in T]
cnt=0
for mask in range(1<<16):
    if mask&1: continue
    deg=[sum((mask>>(u^v))&1 for v in U if v!=u) for u in U]
    if min(deg)==max(deg): cnt+=1
print(cnt/2**15, 346/4096)
```

Alcance de los controles: `k ≤ 6` en el primero, un solo conjunto de `k = 12` en el segundo, `N = 16`. Verifican que las cuentas de §3 y §4.2 no tienen un error de índices; nada más.

## 7. Las cuatro secciones pedidas

**Qué queda probado.** C0, C1, C2, la cota inferior de C3 y los dos ejemplos de C4. Todo para `Γ = Z_2^d`, `S` de
densidad `½` y `W` arbitrario; las constantes son absolutas (`2/π`, `4/π`).

**Qué no.** (a) Que `F ≥ c√n` en el modelo: no hay cota inferior de `F`. (b) La suma del primer momento sobre
doblamiento intermedio (§4.3). (c) `p_k` y Freiman–Ruzsa van citados **sin releer la fuente**. (d) Los modelos
geométrico, de producto torcido y de incidencia: sin cuenta. (e) Otros grupos: en `Z_p` suma y diferencia difieren y
C2 hay que reescribirlo con `S = −S`; no lo hice.

**Primer paso que falla o falta.** Para una construcción con `F = o(√n)`, el paso que falla es el primero: el modelo
no tiene costo de ventana (§5, punto 1), y sin él el primer momento ni siquiera llega a `√n`. Para cerrar el modelo
en sentido contrario, falta el segundo momento sobre los `k`-subconjuntos Sidon de `W` con `k ≈ c√n`.

**Siguiente paso concreto.** Combinar las dos fuentes de costo: un modelo con **heterogeneidad** (para tener
ventana, como en Dyson–McKay) cuya parte estructurada no sea función suave de etiquetas de baja dimensión. El
candidato que deja 13 es el escape O (ruido sobre un grafo fijo `H`). Enunciado a atacar: hallar `H` tal que la
fracción de `k`-conjuntos con grados de `H[U]` iguales a `O(√k)` sea `≤ k^{−(½+η)k}` en `k ≈ √n`. La cuenta de este
informe dice que `H` **no** debe ser de Cayley ni vértice-transitivo: ahí todos los conjuntos genéricos están
balanceados.

ESTADO: PARCIAL — el primer momento en `Cay(Z_2^d,S)[W]` queda acotado por arriba (C2) y por abajo (C3) con prueba, y sale en contra de `F = o(√n)`; falta el sublema que cerraría el modelo: `F ≥ c√n` a.a.s. por segundo momento sobre los subconjuntos Sidon de `W`.
