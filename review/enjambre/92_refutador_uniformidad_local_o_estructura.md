# 92 · Refutador de «uniformidad local o estructura, con cotas polinomiales»

Autor: Claude Fable 5.2, un agente, sin gate. Sesión retomada tras un corte; la primera no dejó archivo.
`~/howe82` no se consultó (no hace falta para este encargo). El informe 78 no estaba en la carpeta al escribir.

## 1. El núcleo con cuantificadores

**Núcleo N(c, c', δ).** Existen `c, c' ∈ (0,1)` y `δ > 0` tales que, para todo `m ≥ m₀` y todo grafo `G` de `m`
vértices, con `k = ⌈m^c⌉`, vale una de dos:

- **(U)** para todo patrón `P` (grafo etiquetado sobre `[k]`), la cantidad de inmersiones inducidas de `P` en `G`
  es `(1+o(1))` veces la del modelo producto de densidad `p = e(G)/C(m,2)`; y de ahí, por segundo momento,
  `G` tiene un inducido regular de orden `k`;
- **(S)** existe `H ≤ G` inducido, `|H| ≥ m^{c'}`, y una órbita de `Aut(H)` de tamaño `≥ δ|H|` (o `≥ m^{c''}`).

Observación (PROBADO, una línea): una órbita `O` de `Aut(H)` induce un grafo vértice-transitivo, luego regular.
Así que (S) equivale a «`G` tiene un inducido vértice-transitivo de orden `≥ δ m^{c'}`».

## 2. Qué queda probado

**R1. (U) literal es vacía. PROBADO.** Hay `2^{C(k,2)}` patrones etiquetados y a lo sumo `m^k = 2^{k log₂ m}`
inmersiones. Si `k > 2 log₂ m + 1`, la mayoría de los patrones aparece cero veces, mientras el modelo producto con
`p ∈ (0,1)` fijo les asigna esperanza positiva: ningún grafo cumple (U) a `1+o(1)` patrón por patrón. Con `k = m^c`
esto vale para todo `m` grande. Entonces el núcleo literal dice «todo grafo cumple (S)».

**R2. (S) falla en `G(m,½)`, en toda forma polinomial. PROBADO módulo la cuenta de abajo (sin gate).**
Afirmación: a.a.s. `G(m,½)` no tiene inducido vértice-transitivo de orden `k ≥ (2+ε) log₂ m`.

*Lema de conteo.* La cantidad `N_k` de grafos etiquetados vértice-transitivos sobre `[k]` es `≤ 2^{C₁ k log² k}`.
Prueba. Sea `Γ ≤ S_k` transitivo y `H ≤ Γ` con `N ≥ 2` órbitas. Para `g` uniforme en `Γ` y `x` fijo, `g(x)` es
uniforme en `[k]`. Una órbita `O` de `H` con `|O| ≤ k/2` cumple `P(g(x) ∉ O) ≥ ½` para `x ∈ O`, y en ese caso `O`
se funde con otra órbita en `⟨H, g⟩`. Hay a lo sumo una órbita de tamaño `> k/2`. Si `M` de las `N` órbitas se
funden, quedan `≤ N − M/2` órbitas; `E[M] ≥ (N−1)/2`, luego existe `g` con `≤ N − (N−1)/4` órbitas. Iterando desde
`H = 1` (`N = k`), en `t ≤ C log k` pasos se llega a un subgrupo transitivo generado por `t` elementos. Todo grafo
vértice-transitivo es invariante por un tal subgrupo; hay `≤ (k!)^t ≤ 2^{C k log² k}` de ellos, y cada uno deja
invariantes `≤ 2^{k−1}` grafos (las órbitas sobre pares no ordenados de un grupo transitivo son `≤ k−1`: cada una
contiene un par que pasa por el vértice 1). ∎

*Primer momento.* `E[#k-conjuntos que inducen vértice-transitivo] ≤ C(m,k)·N_k·2^{−C(k,2)}
≤ 2^{k log₂ m + C₁ k log² k − k(k−1)/2} → 0` si `k ≥ (2+ε) log₂ m`. ∎

Consecuencia: en `G(m,½)` toda órbita de `Aut(H)`, para todo `H` inducido, mide `< (2+ε) log₂ m`. (S) falla con
cualquier `c'' > 0`, y con `δ|H|` en cuanto `|H| ≥ C log m / δ`. Constantes: `C₁` absoluta, sin calcular.
**Luego el núcleo literal (R1 + R2) es FALSO, con testigo `G(m,½)`.**

**R3. Lectura caritativa de (U) (clases de patrones, p. ej. sucesiones de grados o conteos sobre `S_x`): el núcleo
sigue FALSO para `c > ½` y por un grafo `W`-aleatorio para todo `c`.**
- `c > ½`: `G(m,½)` cumple (U) en cualquier lectura (es el modelo producto), no cumple (S) por R2, y
  `F(G(m,½)) = O(m^{1/2} log^{3/4} m)` (AKS Thm 1.4, citado en `AGENTS.md`; no releído acá). El «y el segundo
  momento da un regular de orden `k`» es falso con `k = m^c`, `c > ½`. PROBADO dado AKS.
- todo `c`: sea `G` el grafo `W`-aleatorio con `W(x,y) = ¼ + ½·1[x+y > 1]` (tipos `x_v` uniformes i.i.d.).
  (i) No es (U): los grados van de `≈ m/4` a `≈ 3m/4`, así que ya los conteos de orden 2 (cerezas) difieren del
  producto de densidad `½` en un factor constante `≠ 1`. (ii) No es (S): R2 se repite con
  `max(p,1−p)^{C(k,2)} = (¾)^{C(k,2)}` en lugar de `2^{−C(k,2)}`, condicionando a los tipos; órbitas
  `≤ C log m` a.a.s. PROBADO módulo la misma cuenta. **El núcleo no es una dicotomía: hay grafos fuera de las dos
  ramas.** (Que ese `G` tenga o no un regular grande es otra pregunta; el núcleo no la contesta.)

**R4. Si (U) se relaja a «producto con las marginales del propio host» para salvar a R3, la rama (U) deja de ser
hipótesis verificable de orden bajo.** Es exactamente (H∞)/(HEAVY)/(IND-D): `AGENTS.md`, entrada 03/09
(`documentos/prueba_4a_nu_2026-09-03.md` §8: «(HEAVY) es de ORDEN ALTO, no probable desde hipótesis de orden 2») y
`lema_agregado_Hinf_2026-09-03.md` (vale bajo `k`-wise small bias a orden `k+3`, con `k = Θ(log m)`, no `m^c`).
CORTADO por ese registro: no lo rederivo.

## 3. Entierros del repo que tocan el núcleo (citados desde `AGENTS.md`; ver §7 por lo cotejado)

- **Pared `k`-local**: `documentos/objetivo_2026-11-13/OBJETIVO.md` (diagnóstico), y (LOC) «hace falta en todo
  `k ∈ [m^β, m]`».
- **(COLA-e) FALSO en clase** con el host código-ventana (`documentos/COLAe_sintesis_2026-09-02.md`):
  `Var/E² ≈ m^{0,26}`; es un host con sesgos raros de orden 4 y sin simetría: tercer testigo de «ni (U) ni (S)».
- **«Toda obstrucción es sustitución» ENTERRADO** (`documentos/factory_2026-11-11/CIERRE.md`): la versión
  estructural más cercana a (S).
- **Filtro del injerto** (07/10, `documentos/equipo_2026-10-07/SINTESIS_2026-10-07.md`): `G ⊔ Ḡ`, `Q_t[G]` conservan
  `F` chico; sólo sirven agregados. Una rama (S) puntual se rompe con esos gadgets.
- **Candidatas de Q₀** (`documentos/objetivo_2026-11-13/B/`): los transitivos dan `√m`, no más: aun cuando (S)
  vale, la órbita es el regular; no hay ganancia sobre pedir el regular directamente.

## 4. Qué no queda probado

- R2/R3 no tienen gate. El lema de conteo es de esta sesión; no busqué la cita (se conoce una cota mejor para
  generadores de grupos transitivos, que no leí y no uso).
- No decidí si el grafo `W`-aleatorio de R3 tiene `F ≥ m^c`. No refuta #82 ni `F(n) ≥ n^c`.
- No corrí controles sobre Paley, circulantes ni incidencia: son vértice-transitivos o casi, caen en (S) y no
  sirven de contraejemplo.

## 5. Primer paso que falla

La implicación «no uniforme ⇒ simetría». La negación de uniformidad es un **sesgo** (densidad, grados, carácter),
no un automorfismo: `W`-aleatorio y código-ventana tienen sesgo y grupo trivial en todo inducido polinomial.

## 6. Forma más débil que todavía daría `n^c`, y siguiente paso

(S') = «hay `H` inducido de orden `m^{c'}` más cerca de uniforme, o con `F(H) ≥ |H|^{γ}`». Con eso la dicotomía es
un incremento iterado, y la pérdida polinomial por paso con `Θ(log)` pasos es la reducción bifase de
`paper/retencion` (paso `(ρ,θ)` + endgame `γ`): **ABIERTO**, equivale a (P)+(Q) de `AGENTS.md`, no es más débil que
`F(n) ≥ n^c`. Siguiente paso concreto: si el frente 78 insiste, que enuncie (U) con marginales del host y `c < ½`,
y la rama alternativa como sesgo de orden `≤ k`; ahí el hueco es (IND-D) a escala `k = m^c`, ya nombrado.

## 7. Agregado de la segunda pasada (cotejos, concordancia y control)

**Concordancia con el frente 42 (leído en `review/enjambre/42_potencia_ruta_nueva.md`, fila L-S y §3).** Ese informe
ya da REFUTADO el lema «todo grafo tiene un inducido vértice-transitivo de orden `n^c`», por otra cuenta: en
`G(n,½)`, a.a.s. todo inducido con un automorfismo sin puntos fijos tiene `< 4 log₂ n + 6` vértices. Mi R2 llega a lo
mismo por conteo de grupos transitivos, con constante `2+ε` en vez de `4`. Son dos cuentas de un agente cada una,
de modelos que no sé si son distintos: **no es un gate**. La rama (S) del núcleo es ese lema L-S: el entierro
propio del enjambre es 42 §3.

**Citas cotejadas con el texto en esta pasada** (el resto de §3 sale sólo de `AGENTS.md`):
- `documentos/objetivo_2026-11-13/OBJETIVO.md` §1, l. 27–38: «convertirlo en prueba pide equidistribución `k`-local
  del host a `k ≫ log n`, y eso no se deduce de ninguna hipótesis de orden acotado. La clase `C`-Ramsey no la da:
  el host código-ventana está en clase y viola (COLA-e)». Es la rama (U) del núcleo, a `k = m^c`.
- `documentos/COLAe_sintesis_2026-09-02.md` l. 26–31: host código-ventana, `Var/E² ≈ m^{0,264}` a `k = 0,52 log₂ m`.
- `documentos/prueba_4a_nu_2026-09-03.md` §8a, l. 166 y 198: (HEAVY) es de orden alto.
- `documentos/factory_2026-11-11/CIERRE.md` l. 41–45: ⛔ «todas las obstrucciones conocidas son sustituciones»
  (`Q_t` con cruce cíclico o bent es primo y sin gemelos).
- `MAPA.md` e `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`: busqué `automorf|transitiv`; no hay entierro
  previo de una rama «automorfismos»; sólo la mención de los transitivos en `review/enjambre/13` (l. 160–161).

**Cuenta de R3(i), explícita.** Con `W(x,y) = ¼ + ½·1[x+y>1]`: densidad `∫∫W = ½`, grado normalizado
`d(x) = ¼ + x/2`, y `∫d² = 1/16 + 1/8 + 1/12 = 13/48`. El modelo producto de densidad `½` da `¼`. La razón de
cerezas es `13/12 ≠ 1`: (U) falla ya con patrones de 3 vértices. En R3(ii) el umbral es
`k log₂ m < C(k,2)·log₂(4/3)`, o sea `k ≥ 4,9 log₂ m` (más el término `C₁ log² k`).

**Revisión de mi propia cuenta (lema de conteo).** Puntos donde busqué el error: (a) `g` uniforme en `Γ` transitivo
manda `x` a un punto uniforme: sí, las fibras son clases laterales del estabilizador. (b) `M` órbitas fundidas
quedan en `≤ M/2`: sí, cada grupo fundido tiene `≥ 2`. (c) de `N = 2` se baja a `1`: `N − (N−1)/4 = 1,75`. (d) las
órbitas de pares no ordenados son `≤ k−1`: toda órbita contiene un par `{1,y}`. No encontré falla. Lo que **no**
está es el valor de `C₁` ni una lectura de la literatura sobre generadores de grupos transitivos.

**Control chico (no prueba nada asintótico).** Grafos etiquetados vértice-transitivos por fuerza bruta, `k ≤ 6`,
contra `2^{C(k,2)}`. Salida: `k=2: 2/2`, `k=3: 2/8`, `k=4: 8/64`, `k=5: 14/1024`, `k=6: 172/32768`. Coincide con la
cuenta a mano (`k=6`: vacío, `K₆`, `3K₂` y complemento 15+15, `2K₃` y `K_{3,3}` 10+10, `C₆` y prisma 60+60).
Menos de un minuto, un núcleo.

```python
import itertools
def vt(k):
    pairs=list(itertools.combinations(range(k),2)); perms=list(itertools.permutations(range(k))); n=0
    for mask in range(1<<len(pairs)):
        E={p for i,p in enumerate(pairs) if mask>>i&1}
        deg=[sum(1 for p in E if v in p) for v in range(k)]
        if len(set(deg))>1: continue
        reach={0}
        for s in perms:
            if len(reach)==k: break
            if all((tuple(sorted((s[a],s[b]))) in E) for a,b in E): reach.add(s[0])
        n+= len(reach)==k
    return n
for k in range(2,7): print(k, vt(k), 2**(k*(k-1)//2))
```

**Lista del encargo, candidato por candidato.** `G(n,½)`: testigo de R1+R2 y de R3 con `c > ½`. `G ⊔ Ḡ` y
`Q_t[G]`: no son contraejemplo. Las copias dan órbitas de tamaño 2 o `≥ t`; con `t` polinomial cumplen (S), pero
ahí `F` ya es `≥ t` por las copias, así que (S) no aporta nada. (El script pegado difiere del que corrí sólo en la
condición del `break`, equivalente.) Paley y circulantes primos: vértice-transitivos, cumplen (S)
trivialmente con `H = G`; no son contraejemplo y muestran que (S) sólo ve lo que ya era regular. Incidencia:
no lo trabajé. Código-ventana: testigo del repo de «ni (U) ni simetría» en `k = Θ(log m)`.

**Informe 78:** no estaba en la carpeta al cerrar; no lo leí.

ESTADO: REFUTADO — el núcleo literal es falso (`G(m,½)`: (U) vacía por conteo y sin inducido vértice-transitivo de orden `> (2+ε)log₂ m`), y en lectura caritativa no es dicotomía (grafo `W`-aleatorio con sesgo de grados y sin simetría); cuentas de un agente, sin gate; la rama (S) ya estaba refutada por otra cuenta en el informe 42 §3.
