# 81 · Ruta hacia `n^c`: un potencial nuevo para el pelado de grados

Autor: un agente (Claude Fable 5.2), sin gate. Sesión cortada dos veces por límite de uso; esto es lo que quedó.
`~/howe82` existe y no se usó (la ruta no pasa por el Lean de Howe).

**Leído en la fuente:** cabecera del 23/12 de `AGENTS.md`; la línea de `AGENTS.md` sobre HG4 y los títulos de
`documentos/huecos_medidos_2026-08-16.md` §3 y `documentos/pelicula_completa_RAM_2026-09-02.md` (l. 54, 200).
En la tercera sesión: HG4 (`huecos_medidos` §3, tabla), `review/enjambre/07_…` §1–2 y la definición del host
código-ventana (`documentos/COLAe_sintesis_2026-09-02.md`, l. 26–32).
**No leído:** los informes 06 y 13 del enjambre (sólo un grep de «potencial/pelado»: no tratan esta ruta) y el
resto de 07. Lo que digo de ellos sale de la cabecera de `AGENTS.md`.

## Qué queda probado

Notación: `m = |V(G)|`, `Φ_var(G) = Σ_u (d_u − d̄)²`.

### 1. El primer lema, y que es EQUIVALENTE al objetivo (PROBADO, elemental, escrito acá)

**Lema L(a, A)** (enunciado preciso de la ruta). Existe `Φ` de los grafos finitos a `[0, ∞)` tal que para todo
grafo `G` de orden `m ≥ 2`:
1. si `G` no es regular, `Φ(G) ≥ 1`;
2. `Φ(G) ≤ m^A`;
3. si `G` no es regular, existe `v` con `Φ(G − v) ≤ (1 − 1/m)^a · Φ(G)`.

(La forma `1 − a/m` del encargo es más fuerte para `a ≥ 1`: `1 − a/m ≤ (1 − 1/m)^a` por Bernoulli.)

**Proposición 1 (PROBADO).** Para `a > A ≥ 0` reales: `L(a, A)` vale **si y sólo si** `F(n) ≥ n^{1 − A/a}` para todo
`n ≥ 1` (a menos de `−1` aditivo en la ida). Exponente que daría: `c = 1 − A/a`.

*Ida.* Pelar con 3 mientras no sea regular: `G = G_n, G_{n−1}, …`. Si `G_n, …, G_{m+1}` no son regulares,
`Φ(G_m) ≤ n^A · Π_{j=m+1}^{n} (1 − 1/j)^a = n^A (m/n)^a`. Si además `G_m` no es regular, por 1 es `≥ 1`, o sea
`m ≥ n^{1 − A/a}`. Luego algún `G_j` con `j ≥ ⌈n^{1−A/a}⌉ − 1` es regular: `F(G) ≥ ⌈n^{1−A/a}⌉ − 1`.

*Vuelta.* Si `F(m) ≥ m^c` para todo `m`, sea `Φ(G) = (m/F(G))^a` si `G` no es regular y `0` si lo es, con `A = (1−c)a`.
1: `F(G) < m`. 2: `Φ ≤ m^{(1−c)a}`. 3: sea `U` inducido regular máximo, `v ∉ U` (existe: `G` no es regular);
`F(G − v) ≥ F(G)`, así que `Φ(G − v) ≤ ((m−1)/F(G))^a = (1 − 1/m)^a Φ(G)` (o `0` si `G − v` es regular). ∎

**Consecuencia (PROBADO):** sin restringir la clase de `Φ`, «existe un potencial» no es una reducción: es el
enunciado `F(n) ≥ n^c` escrito de otro modo. Todo el contenido está en exhibir un `Φ` **calculable sin conocer `F`**
(local, de orden acotado, espectral…) y probar 3 para él. Además, por el techo `F(n) = O(√n)` (cabecera de
`AGENTS.md`: Dyson–McKay, citado, no releído acá), todo `Φ` que cumpla 1–3 tiene `a ≤ 2A + o(1)`: ningún potencial
puede dar `c > ½`.

### 2. Identidad exacta del promedio para la varianza (PROBADO, cuenta; control abajo)

Para todo grafo `G` de orden `m ≥ 2`, con `d̄` el grado medio:

`(1/m) Σ_v Φ_var(G − v) = Φ_var(G)·(1 − 3/m − 4/(m(m−1))) + d̄·(1 − d̄/(m−1))`.

*Prueba.* Con `x_u = d_u − d̄`: los grados de `G − v` son `d_u − a_uv`, así que
`Φ_var(G − v) = Σ_{u≠v}(x_u − a_uv)² − (Σ_{u≠v}(x_u − a_uv))²/(m−1)`,
con `Σ_{u≠v}(x_u − a_uv)² = Φ − x_v² − 2Σ_{u∼v} x_u + d_v` y `Σ_{u≠v}(x_u − a_uv) = −(2x_v + d̄)`.
Promediando en `v`: `Σ_v Σ_{u∼v} x_u = Σ_u d_u x_u = Φ`, `Σ_v (2x_v + d̄)² = 4Φ + m d̄²`. ∎

Lectura: la varianza tiene `a = 3` en promedio, pero con un **término aditivo `Θ(m)` que no depende de `Φ`** (a
densidad ½ vale `≈ m/4`): es el ruido de cuantización de bajarle 1 al grado de `≈ m/2` vecinos. El borrado promedio
sólo baja `Φ_var` mientras `Φ_var > (m/3)·d̄(1 − d̄/(m−1)) ≈ m²/12`. Ése es el mecanismo exacto de «el pelado
ingenuo no alcanza» para la varianza. **HG4 es otra cosa** (leído: `documentos/huecos_medidos_2026-08-16.md` §3):
mide el peel de DIC-B5(b), que borra **de una vez e iterando** los vértices fuera de una ventana de grados en hosts
de perfil ancho `η`, y encuentra que excede 3–47 veces un presupuesto de bits de T2 (`m = 1024, 2048`). No mide
borrados de a uno con un potencial ni llega a spread 0. La ruta de este encargo **no repite ese entierro**; lo que
la frena es §1 y §3.

### 3. La varianza falla el paso 3 en Paley menos un vértice (REFUTADO el lema para `Φ_var`; cuenta + control)

Sea `P` el grafo de Paley de orden primo `p ≡ 1 (mod 4)`, `d = (p−1)/2`, codegrado `(p−5)/4` (adyacentes) o
`(p−1)/4` (no adyacentes). Entonces `Φ_var(P − v) = (p−1)/4` y, **para todo** `u ≠ v`,

`Φ_var(P − v − u) = (p−3)/2 − 1/(p−2)`,

el mismo valor sea `u ∼ v` o no. La razón tiende a `2`: **todo** segundo borrado duplica la varianza. Luego `Φ_var`
(con cualquier normalización) viola 3 en `G = P − v` para todo `p ≥ 13`.

*Cuenta.* En `W = V∖{u,v}` el déficit de `w` es `a_wv + a_wu`: vale 2 en `λ` vértices y 1 en `2(d − a_uv − λ)`.
`Φ = 2d + 2λ − 2a_uv − (2d − 2a_uv)²/(p−2)`; sustituyendo los dos casos sale el mismo número.

Más fuerte (PROBADO, cuenta sobre todo `V`; control abajo): para `S ⊆ V(P)`, `|S| = s`, y `c_u = |N(u) ∩ S|`,
`Σ_{u∈V} (c_u − c̄)² = s(p−1)(p+s)/(4p) − 2e(S)`. Como `e(S) ≤ s²/2`, para `s = o(p)` es `(1+o(1))·sp/4` **para toda
elección de `S`**: en Paley la estadística de segundo orden de los grados es ciega a qué se borra. Cualquier
potencial que sea función de los dos primeros momentos del vector de grados crece linealmente en `s` durante los
primeros `o(√p)` pasos (ahí la restricción a `V∖S` cambia `O(s³)`), elija lo que elija.

### 4. Los testigos, uno por uno (lo que el lema L exige en cada uno)

| Testigo | Qué impone a `Φ` | Estado |
|---|---|---|
| `G(n,½)` | `F = Θ(√n)` a.a.s. (cabecera: nota N abajo, Dyson–McKay arriba) ⟹ `a ≤ 2A`. `Φ_var` promedio se frena en `≈ m²/12` (§2); con elección codiciosa, heurística: la ganancia extra es `≈ √(2Φ log m)` y el freno pasa a `Φ ≈ m²/(32 log m)`. | cota `a ≤ 2A`: PROBADO dado el techo citado. Freno codicioso: ABIERTO (heurística; ver control). |
| `G ⊔ Ḡ` | `F(G ⊔ Ḡ) ≤ 2F(G)` (cabecera 05/09). Un `Φ` aditivo en componentes con «`Φ = 0` sii regular» es imposible: la unión de dos regulares de grado distinto no es regular. `Φ` tiene que ver la diferencia de grados medios entre componentes. | restricción PROBADA (trivial); no refuta L. |
| `Q_t[G]` | `F(Q_t[G]) ≤ 2t·F(G)`-tipo (cabecera B §11). L daría `F(Q_t[G]) ≥ (tn)^c`: compatible. `Φ` no puede ser invariante por sustitución de módulos a escala. | sin contradicción; ABIERTO qué más impone. |
| Paley, circulantes primos | §3: mata `Φ_var` y todo potencial de dos momentos. Además `P − v` es «regular menos un vértice»: L aplicado ahí **es** Q₀ en forma de potencia, el objeto del frente 07 (cabecera: `√m` en transitivos de orden potencia de primo, PARCIAL sin gate). En `P − S` con `s ≤ 2` el multiconjunto de grados no depende de `S`: un `Φ` función sólo de la sucesión de grados no puede «elegir bien» ahí. **Ojo:** el `F` verdadero no sufre en Paley: `F(P − v) ≥ (p−1)/2` porque `N(v)` es `λ`-regular (07 §1, fila SRG/B4). Pero llegar a `N(v)` exige borrar `(p−1)/2` vértices y por §3 la varianza **sube** (a `≈ sp/4`) antes de bajar a 0: a lo largo del camino óptimo `Φ_var` no es monótona. Todo `Φ` que cumpla 3 en Paley tiene que **bajar mientras la varianza de grados sube**. En circulantes primos la cabecera registra `p = 19`, `±{2,4,5}`: `F(R − v) = 8 < 9`. | REFUTADO para `Φ_var` y dos momentos; para `Φ` general, reduce a 07. |
| «código-ventana» | Leído (`COLAe_sintesis` l. 26–32): `W` de tamaño `m/2`, filas de `V∖W` sobre `W` en un coset de un código lineal aleatorio, `G[W]` y `G[V∖W]` gnp, **grados y `B_spec` de gnp**. Para `Φ`: toda estadística de grados o espectral lo ve como `G(m,½)`, así que un `Φ` de ese tipo hereda ahí el freno de §2 y no usa la estructura. No sé cuánto vale `F` en ese host ni derivé contradicción. | ABIERTO; no refuta L. |

## Qué no

- No hay ningún `Φ` no tautológico con el paso 3 probado. No propuse uno: las dos clases naturales (función de la
  varianza de grados; función de los dos primeros momentos) quedan refutadas en Paley menos un vértice (§3).
- No refuté la existencia de `Φ` en general, ni podría sin refutar `F(n) ≥ n^c` (Proposición 1).
- No decidí la clase «`Φ` función de la sucesión de grados»: ABIERTO.

## Primer paso que falla o falta

El paso 3 del Lema L, ya en `G = R − v` con `R` regular casi-aleatorio (Paley): hace falta un `Φ` calculable con
`Φ(R − v) ≤ m^A` y un `u` que lo baje. Con estadísticas de grados de orden ≤ 2 es imposible (§3). El sublema que
falta es exactamente **Q₀ con potencia**: `F(R − v) ≥ m^c` para todo `R` regular de orden `m + 1`, con un testigo
construido por borrados sucesivos. La ruta del potencial no lo abarata: lo reescribe (Proposición 1).

## Siguiente paso concreto

Variante mínima que esquiva la obstrucción de §3: un potencial que no mida los grados de `G` sino la distancia a un
**blanco**: `Φ_T(G) = min_{U ⊇ T} …` con `T` un inducido regular ya asegurado, es decir invertir el sentido (crecer
`T` en vez de pelar `G`). En Paley eso es buscar subconjuntos con `|N(u) ∩ U|` constante en `U`, que es el problema
de 07. Recomendación: no abrir un frente de «potencial» separado; cualquier avance pasa por 07 (gate pendiente).

## Control chico (hecho; no prueba órdenes ni asintótica)

Python 3 puro (la VM no tiene numpy), un núcleo, menos de un minuto. Salida, con decimales recortados:

```
identidad del promedio (racionales exactos): fallas 0 de 9
Paley 13  Phi(P-v)=(p-1)/4: True | Phi(P-v-u)=(p-3)/2-1/(p-2) para todo u: True | razon 1.636 | formula S: True
Paley 17  True | True | razon 1.733 | formula S: True
Paley 29  True | True | razon 1.852 | formula S: True
Paley 61  True | True | razon 1.932 | formula S: True
Paley 101 True | True | razon 1.960 | formula S: True
codicioso n= 60 : (orden al llegar a regular, {m: Phi/m^2})
   [(5, {30: 0.0172, 15: 0.0107, 7: 0.0175}), (5, {30: 0.0154, 15: 0.0196, 7: 0.0175}), (6, {30: 0.0199, 15: 0.016, 7: 0.035})]
codicioso n= 120 : [(4, {60: 0.0152, 30: 0.0154, 15: 0.0148}), (9, {60: 0.0166, 30: 0.015, 15: 0.0196}), (4, {60: 0.0166, 30: 0.0132, 15: 0.0196})]
codicioso n= 240 : [(5, {120: 0.0171, 60: 0.0116, 30: 0.0105}), (5, {120: 0.0189, 60: 0.0149, 30: 0.0172}), (5, {120: 0.014, 60: 0.0127, 30: 0.0127})]
```

Lectura (MEDIDO, `n ≤ 240`, 3 semillas por tamaño):
- §2 y §3 coinciden con la cuenta en aritmética racional exacta (identidad: 9 grafos; Paley: `p = 13…101`, todos
  los `u`; fórmula de `S`: 3 tamaños por `p`).
- El pelado codicioso **exacto** por `Φ_var` en `G(n,½)` (en cada paso, el `v` que minimiza `Φ_var(G − v)`) llega a
  regular recién en orden 4 a 9, **sin crecer con `n`** de 60 a 240, y `Φ_var/m²` se queda en `0,011–0,020` a lo
  largo de la trayectoria: no decae. Es el freno de §2 con la constante mejorada por la elección (el promedio da
  `1/12 ≈ 0,083`). El objeto medido es el del enunciado: paso 3 del Lema L con `Φ = Φ_var` y elección óptima de un
  paso. El rango es chico para separar `m²/log m` de `m²`, y tres tamaños no fijan una ley en `n`.

### Script

El archivo temporal se perdió en un corte; el texto de abajo se extrajo de este informe y se volvió a correr tal
cual: reproduce la salida de arriba, línea por línea.

```python
import random
from fractions import Fraction as Fr
def phi(adj,keep):
    ks=set(keep); d=[sum(1 for w in adj[u] if w in ks) for u in keep]
    s=sum(d); return Fr(sum(x*x for x in d))-Fr(s*s,len(d))
def gnp(m,q,rng):
    adj=[set() for _ in range(m)]
    for i in range(m):
        for j in range(i):
            if rng.random()<q: adj[i].add(j); adj[j].add(i)
    return adj
rng=random.Random(1); bad=0; tot=0
for m in (9,14,23):
    for q in (.3,.5,.8):
        adj=gnp(m,q,rng); V=list(range(m)); P=phi(adj,V); db=Fr(sum(len(a) for a in adj),m)
        avg=sum(phi(adj,[i for i in V if i!=v]) for v in V)/m
        pred=P*(1-Fr(3,m)-Fr(4,m*(m-1)))+db*(1-db/(m-1))
        tot+=1; bad+=(avg!=pred)
print("identidad del promedio (racionales exactos): fallas",bad,"de",tot)
def paley(p):
    qr={(x*x)%p for x in range(1,p)}
    return [set(j for j in range(p) if (i-j)%p in qr) for i in range(p)]
for p in (13,17,29,61,101):
    adj=paley(p); V=list(range(1,p)); P0=phi(adj,V)
    vals={phi(adj,[i for i in V if i!=u]) for u in V}
    ok1=(P0==Fr(p-1,4)); ok2=(vals=={Fr(p-3,2)-Fr(1,p-2)})
    okS=True
    for s in (3,5,8):
        S=rng.sample(range(p),s); c=[len(adj[u]&set(S)) for u in range(p)]
        lhs=Fr(sum(x*x for x in c))-Fr(sum(c)**2,p)
        eS=sum(1 for a in S for b in S if a<b and b in adj[a])
        okS&=(lhs==Fr(s*(p-1)*(p+s),4*p)-2*eS)
    print("Paley",p,"Phi(P-v)=(p-1)/4:",ok1,"| Phi(P-v-u)=(p-3)/2-1/(p-2) para todo u:",ok2,"| razon",float(min(vals)/P0),"| formula S:",okS)
# pelado codicioso exacto por varianza en G(n,1/2)
for n in (60,120,240):
    res=[]
    for seed in range(3):
        r=random.Random(seed); adj=gnp(n,.5,r); alive=set(range(n)); d=[len(a) for a in adj]; tr={}
        while len(alive)>2:
            m=len(alive); L=list(alive); dd=[d[u] for u in L]
            if max(dd)==min(dd): break
            S1=sum(dd); S2=sum(x*x for x in dd)
            if m in (n//2,n//4,n//8): tr[m]=round((S2-S1*S1/m)/m**2,4)
            best=None
            for v in L:
                nb=adj[v]&alive
                s1=S1-d[v]-len(nb); s2=S2-d[v]**2-2*sum(d[w] for w in nb)+len(nb)
                val=s2-s1*s1/(m-1)
                if best is None or val<best[0]: best=(val,v)
            v=best[1]; alive.discard(v)
            for w in adj[v]&alive: d[w]-=1
        res.append((len(alive),tr))
    print("codicioso n=",n,": (orden al llegar a regular, {m: Phi/m^2})",res)
```

ESTADO: PARCIAL — el lema del potencial es equivalente a `F(n) ≥ n^c` (probado), la varianza y todo potencial de dos momentos quedan refutados en Paley menos un vértice, y el sublema que falta es Q₀ en forma de potencia (frente 07).
