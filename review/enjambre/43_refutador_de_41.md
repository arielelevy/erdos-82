# Encargo 43 · Refutador del informe 41 (`n^c` dentro de la arquitectura)

24/12/2026. Frente 43 (Opus 5.6), sin subagentes, sesión cortada una vez y retomada. Gate de **un** agente. Lo que
aparece acá como «mío» no tiene gate. `~/howe82` existe y se leyó en sólo lectura.

Notación: `k = |X|`, `t = |Y|`, `s = |S|`, `L = log n`. Citas `PartNNN:línea`.

## 0. Veredicto

| Pieza del informe 41 | Resultado | Etiqueta |
|---|---|---|
| **L41(c)**, el lema propuesto | No es falso, pero **equivale al objetivo** `F(n) ≥ L^{1+c}` para `n ≥ n₀` (§1). Como reducción no aporta nada. | equivalencia PROBADA; L41 sigue ABIERTO |
| L41(c) ⇒ `F(n) ≥ L^{1+c}` | correcta | PROBADO |
| C0 | correcta, rehecha | PROBADO |
| C1 | sobrevive; T1(ii) y el `108s` por lado, rehechos por mí desde el Lean | PROBADO en papel |
| C2 | verdadera, pero ya sale de `K_n` en dos líneas (§3) | PROBADO |
| «En `G(n,½)` elegir `X` sin mirar da `k = O(L²/log L)`», usado contra L41 (§3, tercera viñeta) | no restringe a L41: sólo a pruebas que no usen «`F` chico» (§4) | inferencia REFUTADA |
| §4(ii): «en `G(n,p)` es falso (C1), así que la rama directa tendría que dar `n^c`» | no se sigue, por lo mismo | inferencia REFUTADA |
| S1 «es el mismo objeto que el endgame (Q)» | no: se parece al descenso (P), no a (Q) (§5) | comparación mal hecha |
| P1 | la tabla se reproduce; sigue siendo heurística | PARCIAL, como dice su autor |

## 1. El enunciado y sus cuantificadores

Copiado: «Sea `c ∈ (0,1)`. Existe `n₀(c)` tal que para todo `n ≥ n₀` y todo grafo `G` de `n` vértices con
`F(G) < L^{1+c}` existen tipos finitos `S, X, Y`, `q, m ∈ ℕ`, `D : Design q S` con `CanCorrect D m |Y|`, y
`x, y, a, o, w, d, U, R` con `Ready G D x y a o w d m U R` y `|X| ≥ L^{1+c}`.»

Está bien cuantificado. El problema es otro:

> **Equivalencia (PROBADO).** Para cada `c ∈ (0,1)`: L41(c) ⟺ existe `n₀` con `F(n) ≥ (log n)^{1+c}` para todo `n ≥ n₀`.
>
> *Prueba.* (⇒) `Assembly.finish` (Part000:647) da un regular inducido de `k + t + 2s ≥ L^{1+c}` vértices, contra
> `F(G) < L^{1+c}`. (⇐) Si `F(n) ≥ L^{1+c}` para `n ≥ n₀`, ningún `G` cumple la hipótesis y L41(c) vale por vacuidad. ∎

- La conclusión de L41 contradice su hipótesis. Es la forma normal de un paso por el absurdo, no un error. Pero L41
  no aísla una parte más chica del problema: es el objetivo entero reescrito.
- El informe sólo da la dirección (⇒) y no avisa de la otra.
- **No hay contraejemplo buscable.** Uno sería una sucesión de grafos con `F(G) < L^{1+c}`, o sea la refutación del
  objetivo. `G(n,½)`, `G ⊔ Ḡ`, `Q_t[G]`, Paley y los circulantes primos sólo sirven contra la versión **sin** la
  hipótesis, y ésa ya la refuta `K_n` (§3).
- **S1(c)** hereda la mitad: el objetivo implica S1(c) por vacuidad. La recíproca no está: S1 no trae banco y el
  informe no prueba «S1 + S2 ⇒ L41».
- Desajuste interno: la tabla de §0 dice que L41 pide `t ≤ L/8` emisores; el enunciado de §3 no lo pide. Tampoco
  `Ready` obliga a `2 ≤ t ≤ L/8` ni a `R = L/50`. S1 es una manera de atacar L41, no una consecuencia de `Ready`.

## 2. C0 y C1, paso por paso: pasan

**C0.** Leídos `ordinary` y `center` (Part000:623 y ss.), `edge` y `total`. De `2e(X) ∈ [k(d−t), kd]` y
`k+t−2 ≤ 2d ≤ k+t+2` sale `−k(t+1) ≤ 4e(X) − k(k−1) ≤ k(t+3)`. Correcto.

**C1.** Pasos controlados:
1. *`108s` por lado.* `Vertex S = S × State × Bool` y `State = (Fin 3 × Bool) × Step × Step × Bool`, con
   `6·3·3·2 = 108`. `xedge` dice `edge = side (o i) r.2.2`: `x_i` es adyacente a `a(r)` sii `o_i = r.2.2`. `ai` y `xa` dan
   `108s` vértices distintos y fuera de `X`. Correcto.
2. *Suceso (a).* `a₀ log(1/p) ≥ 2L + log(1/p)`, así que la esperanza es `≤ p^{a₀} → 0`. Correcto, también para `p > ½`.
3. *T1(ii), rehecho.* `Ready` da todas las hipótesis de `CanCorrect` ajenas a `z`. Los `z ∈ {−1,0,1}^Y` balanceados
   tienen suma 0 y `Σz² ≤ t ≤ (R/2)²` por `radius`. La primera cláusula de `Correct` recupera `z` a partir de `f`. Luego
   `C(t,⌊t/2⌋) ≤ 108^s`. Correcto.
4. *`t ≤ max(16, a₀/10)`.* `6,76·(3/2) = 10,14 < 10,2` y `10,2/108 < 1/10`. Correcto (control para `s < 400`: 0 fallas).
5. *Suceso (b).* Hoeffding da `2·exp(−(9/16)δ²k(k−1))`, y `(9/16)(32/9) = 2` da `2n^{−k}` por término. Correcto.
6. *Cierre.* `(t+3)/(2(k−1)) ≤ δ/4`, y entonces `|e(X) − pC(k,2)| ≥ (3δ/4)C(k,2)`. Correcto.

No encontré ningún paso que falle. La constante `≈ 57` en `p = ¼` también sale.

**Límite de lectura (mío, PROBADO a partir de `no_bound` del gate 17).** C1 habla de `G(n,p)`, no de «grafos de densidad
`≠ ½`». El grafo de `no_bound` unido a la misma cantidad de vértices aislados tiene densidad global `→ 1/8` y un `Ready` con
`k = n/2 − O(1)`, porque `Ready` sólo mira las aristas entre sus vértices. El informe no afirma lo contrario.

## 3. C2 no necesita C1

**(Mío, PROBADO.)** En `K_n`, todo `Ready ∧ CanCorrect` tiene `k ≤ 5`. Si `s ≥ 1` y `k ≥ 1`, `x_i` es adyacente a todos
los `a(r)`, y `xedge` exige `o_i = r.2.2` para los dos valores de `r.2.2`: absurdo. Si `s = 0`, T1(ii) da `t ≤ 1`, y C0 con
`e(X) = k(k−1)/2` da `k − 1 ≤ t + 3 ≤ 4`. ∎

Lo que C1 agrega es que el techo aparece también **sin homogéneos grandes**, y eso sí es útil:

> **(Mío, PROBADO, sin gate.)** Para todo `c > 0` hay una constante `C` y, para todo `n` grande, un grafo `G` de `n`
> vértices cuyos homogéneos tienen todos `≤ C·L` vértices y en el que **ningún** `X, Y, d` cumple `k ≥ L^{1+c}`, `t ≤ L/8`,
> `|2d−(k+t)| ≤ 2` y `deg_{X∪Y}(x) = d` para todo `x ∈ X`.
>
> *Prueba.* `G(n,¼)`: los homogéneos son `O(L)` por primer momento. C0 sólo usa `ordinary` y `center`, y da densidad
> `½ + O(t/k) = ½ + o(1)` en `X`, contra el suceso (b) de C1. ∎

Consecuencia: S1 no se puede derivar usando «`F` chico» sólo a través de cliques e independientes. Hay que usar
regulares no homogéneos. Según el informe 05 (R1, no revisado por mí), el paso 1 del Lean usa sólo homogéneos.

## 4. Dónde falla el razonamiento de §3 y §4

El informe usa `G(n,½)` y `G(n,p)` como restricciones sobre L41. Si el objetivo es verdadero, esos grafos **no cumplen
la hipótesis** de L41 para `n` grande, y L41 no afirma nada sobre ellos. Entonces:

- Tercera viñeta de §3 («no se puede probar eligiendo `X` sin mirar…»): vale para una prueba de selección que no use
  `F(G) < L^{1+c}`. No vale para toda prueba de L41.
- La misma viñeta dice que una cota **superior** `k = O(L²/log L)` «alcanza para `c < 1`». Una cota superior no alcanza
  para nada: a lo sumo *no prohíbe* `c < 1`.
- §4(ii): `Ready` no certifica `n^c` en `G(n,p)`, `p ≠ ½`. De ahí no sale que lo tenga que dar la rama directa: en un
  argumento por el absurdo la contradicción puede venir de cualquier uso de la hipótesis. Es un comentario sobre la prueba
  escrita, no un obstáculo de la vía.
- §4(i) y «eso fuerza `108s < a₀`» valen para grafos sin `K_{a₀,a₀}`. Que un grafo con `F` chico no tenga `K_{a₀,a₀}`
  no está probado ni afirmado.

**Primer paso que no cierra:** la inferencia de la tercera viñeta de §3. No afecta a C0, a C1 ni a la implicación.

## 5. ¿Repite un entierro?

- **Como enunciado exacto, no encontré antecedente** (búsqueda por palabras en `MAPA.md` y el archivo histórico, no
  lectura completa).
- **Como patrón, sí.** `MAPA.md` ya retira o degrada propuestas por equivaler al objetivo: «F-DENS para todo K equivale a
  #82» y «`P_L` con pareja fija equivale a #82 en todas sus formas». L41 cae en esa categoría, de manera más directa: la
  equivalencia es inmediata.
- **Comparación con (Q).** El endgame *parte* de un anfitrión de spread chico y busca un regular grande. S1 *produce*, en
  un grafo cualquiera, un conjunto de spread `≤ t`: es la parte de descenso (P). Quien cumple el papel del endgame es
  el banco (S2). S1 pide además reparación exacta por `Y`, que tampoco está en (P).
- El autor declara no haber leído `MAPA.md` ni el archivo histórico; por eso no figura esta comparación.

## 6. Controles

El script del informe 41 corre en 6,5 s y reproduce la tabla (a) y los valores citados de (b). Script propio, menos de 1 s:

```python
import math
from math import comb, log
bad=0
for s in range(0,400):
    t=0
    while comb(t+1,(t+1)//2)<=108**s: t+=1
    if t>max(16,10.2*s): bad+=1
print("violaciones t<=max(16,10.2s):",bad)
for p in (.25,.4,.75,.9):
  for e in (3,6,12,100):
    L=e*log(10); d=abs(p-.5)
    a0=math.ceil(2*L/log(1/p))+1; k1=2+math.ceil(32/9*L/d**2)
    la=a0*(2*L-a0*log(1/p)); lb=log(2)+k1*(L-9/16*d*d*(k1-1))
    t=max(16,a0/10); K=max(2*a0,2+2*(t+3)/d,k1)
    assert la<=a0*log(p)+1e-6 and lb<=log(2)-k1*L+1e-6
    print(p,"n=1e%d"%e,"a0",a0,"k1",k1,"techo/L %.1f"%(K/L))
print("K_n: k max =",max(k for t in(0,1) for k in range(1,50) if k*(k-1)<=k*(t+3)))
```

Salida: 0 violaciones; ninguna aserción falla; `techo/L` ≈ 57 (`p = ¼, ¾`), 356 (`p = 0,4`) y 38 (`p = 0,9`); `K_n`: 5.
Controlan la aritmética de C1, no su asintótica.

### 6.1 C0 en los testigos del encargo (exhaustivo, `n ≤ 13`, 2,5 s)

Para cada grafo se recorren todos los `Y` con `t ≤ 3` y todos los `X` disjuntos, y se guardan los que cumplen `ordinary` y
`center` (sin banco, sin `scatter` y sin pedir `d` par). C0 no falla en ninguno.

| Grafo | casos | violaciones de C0 | mayor `k` con `t = 0, 1, 2, 3` |
|---|---|---|---|
| Paley 13 | 19.605 | 0 | 13, 12, 11, 10 |
| circulante 13, `±{1,2,5}` | 27.691 | 0 | 13, 12, 11, 10 |
| `G ⊔ Ḡ`, `G = G(6,½)` | 3.884 | 0 | 6, 5, 4, 4 |
| `C₅[K₂]` | 5.913 | 0 | 10, 9, 8, 7 |
| `C₅[2K₁]` | 5.088 | 0 | 10, 9, 8, 7 |
| `G(13,½)` | 13.361 | 0 | 6, 7, 7, 7 |
| `G(13,¼)` | 6.065 | 0 | 4, 5, 5, 5 |
| `K₁₂` | 9.175 | 0 | 4, 3, 2, 1 |

En un grafo regular de grado `d` con `|2d − n| ≤ 2` (Paley, `n = 4j+1`), `X = V ∖ Y` cumple las dos condiciones para todo `Y`:
ahí la parte «casi-regular centrado» es gratis, porque el propio grafo es un regular grande. No informan sobre L41, cuya
hipótesis no cumplen. A estos tamaños la tabla sólo controla la desigualdad, no el orden de `k`.

```python
import itertools, random
def circ(n,S): return [sum(1<<j for j in range(n) if (i-j)%n in S) for i in range(n)]
def comp(A): n=len(A); return [((1<<n)-1)^A[i]^(1<<i) for i in range(n)]
def union(A,B): n=len(A); return A+[b<<n for b in B]
def sust(Q,G):
    m=len(G); return [ (G[v]<<(q*m)) | sum(((1<<m)-1)<<(r*m) for r in range(len(Q)) if Q[q]>>r&1) for q in range(len(Q)) for v in range(m)]
random.seed(43)
def gnp(n,p):
    A=[0]*n
    for i,j in itertools.combinations(range(n),2):
        if random.random()<p: A[i]|=1<<j; A[j]|=1<<i
    return A
C5=circ(5,{1,4}); g=gnp(6,.5)
T={"Paley13":circ(13,{i*i%13 for i in range(1,13)}),"circ13":circ(13,{1,2,5,12,11,8}),
"G+Gc":union(g,comp(g)),"C5[K2]":sust(C5,circ(2,{1})),"C5[2K1]":sust(C5,[0,0]),
"G(13,1/2)":gnp(13,.5),"G(13,1/4)":gnp(13,.25),"K12":comp([0]*12)}
for name,A in T.items():
    n=len(A); viol=tot=0; best={}
    for t in (0,1,2,3):
        for Y in itertools.combinations(range(n),t):
            y=sum(1<<v for v in Y); rest=[v for v in range(n) if not y>>v&1]
            for r in range(1,1<<len(rest)):
                X=[rest[i] for i in range(len(rest)) if r>>i&1]; k=len(X)
                xy=y|sum(1<<v for v in X); d=(A[X[0]]&xy).bit_count()
                if abs(2*d-k-t)>2 or any((A[v]&xy).bit_count()!=d for v in X): continue
                x=xy^y; e2=sum((A[v]&x).bit_count() for v in X); tot+=1
                if not -k*(t+1)<=2*e2-k*(k-1)<=k*(t+3): viol+=1
                best[t]=max(best.get(t,0),k)
    print(name,n,tot,viol,best)
```

Nota de procedimiento: antes del corte guardé dos scripts en `/tmp/f43`, fuera de mi carpeta, contra las reglas comunes. Esa
carpeta ya no existe; este último control corrió por entrada estándar.

## 7. Formato pedido

**Qué queda probado.** C0, C1, C2 y L41(c) ⇒ `F(n) ≥ L^{1+c}` sobreviven. Nuevo, sin gate: la equivalencia de §1,
el caso `K_n` y la insuficiencia de los homogéneos (§3).

**Qué no.** L41(c) y S1(c), para ningún `c`: ni prueba ni refutación. P1 sigue siendo un primer momento heurístico.
No hay ningún avance hacia una tasa.

**Primer paso que falla o falta.** Falla: la tercera viñeta de §3 del informe 41 (§4 de acá). Falta: cualquier
mecanismo que saque densidad ½ y spread `≤ L/8` de «`F` chico»; no puede usar sólo homogéneos.

**Siguiente paso concreto.** Reemplazar L41 por un enunciado que no sea equivalente al objetivo. Candidato: S1 con una
hipótesis estructural verificable en lugar de `F(G) < L^{1+c}`, que falle en `G(n,¼)` y se pueda probar o refutar en
Paley y en `G(n,½)`.

**Fuentes.** *Leído en el Lean:* Part000:165–235, 300–475 y 495–720; Part001:1340–1420. *Leído en el repo:* informe 41
entero, gate 17 (§0 a §6), informe 05 hasta §3.5, `LEEME.md` en parte y los tramos citados de `MAPA.md`. *Dado por bueno:*
`Assembly.finish` y `no_bound` (compilados según sus autores; no recompilé) y R1 del informe 05.

ESTADO: PARCIAL — C0, C1 y la implicación sobreviven, pero L41(c) equivale al objetivo `F(n) ≥ (log n)^{1+c}`, así que no lo reduce y no se pudo probar ni refutar.
