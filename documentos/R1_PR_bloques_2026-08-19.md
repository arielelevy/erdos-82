# La grieta de P–R: EL ENSAMBLE POR BLOQUES — un ataque que ningún entierro cubre

> ⚠⚠ **«REEMPLAZA EL INGREDIENTE (A)» ES FALSO (21/08, `documentos/GATE_paperB_2026-08-21.md`, hallazgo A1).** El consumidor
> (el switching) pide un **CONTEO** (`|L_0| ≥ |L_j|·frac/max_b`) y la arquitectura entrega una
> **EXISTENCIA**. Ya está listado como enterrado en `MAPA.md` §5.
> **Lo que sobrevive**: la primitiva medida (sumas vs bits, 100/100 contra 0/10 del control),
> la auditoría contra los cinco certificados de entierro, y el steering como mecanismo.

> **Qué es esto.** La grieta de Prömel–Rödl («la libertad `2^{C(y,2)}y^{−y/2}` es real, el cap de
> P–R es información, no obstrucción») era *«única ruta sin capear ni amurallar; **sin
> instrumento**»*. Esta nota le pone el primer instrumento: una **arquitectura nueva** que no
> coincide con ninguno de los certificados de entierro, auditada uno por uno contra ellos, con su
> primitiva de carga **medida hoy: 100/100 en cinco hosts** (los tres adversariales en clase
> incluidos) y el control negativo confirmando el pinch exactamente donde el certificado lo pone.
>
> Etiquetas: **Arquitectura (Esquema) / primitiva Medida con dientes / auditoría de entierros
> Derivada / los núcleos (N2)(N3) ABIERTOS — género clásico, no género LLT.**
>
> ⚠ No cierra nada: mueve la dificultad de una pared sin escalera conocida (anti-concentración
> conjunta / LLT en host fijo) a paredes **con** escaleras conocidas (P–R a su escala natural +
> discrepancia tipo Spencer). Eso es lo que un instrumento es.

---

## 1. La idea en tres líneas

El pinch que entierra a toda la familia secuencial es que el último vértice tiene su patrón
prescrito **en bits** (`y−1` bits ⟹ `2^{−y}`). El ensamble por bloques no prescribe jamás un bit:

```
S = B₁ ∪ … ∪ B_L      con  b = |B_i| = c·log₂n  (la escala natural de P–R),  L = y/b = ω
por vértice se prescribe UNA SUMA:  deg_{B_i}(u) = r − c(u),  c(u) = cross-degree acumulado
```

- El costo de información por bloque es `(b/2)log b` (un perfil de grados) contra un presupuesto
  `b·log(n/b)` — **en la escala `b = c log n` sobra**, que es exactamente donde la maquinaria de
  P–R (bi-densidad hereditaria + embedding con clases) es teorema.
- Los cross-degrees entre bloques **no se prescriben**: se miden (pasado), se concentran
  (`±O(√(y·polylog))` ≪ `b` en la banda `y = ω·log n` — la holgura CRECE al bajar `ω`) y se
  **dirigen** (futuro, vía elección entre bloques candidatos: N2).

## 2. La auditoría contra los entierros — uno por uno

```
certificado                            ¿aplica?  por qué no
─────────────────────────────────────  ────────  ─────────────────────────────────────────
pinch secuencial (R1_PR_secuencial §1)   NO      prescribe SUMAS, nunca bits; ningún vértice
                                                 tiene patrón prescrito — verificado (W-3):
                                                 el patrón en bits da 0/10, la suma 10/10
holgura t = Θ(y^{3/2}) (§2–3)            NO      la holgura acá es elección entre bloques
                                                 candidatos, no borrado de vértices
no-hay-local (R1_no_hay_local)           NO      los movimientos son bloques de log n, no
                                                 gadgets unitarios con patrón (2^{−ky})
P–R caja negra (GATE3: c₂ ≤ c₁)          NO      usa la MAQUINARIA con clases, no el
                                                 enunciado universal (no incluye K_N)
pared de Fourier (R1_p2_es_LLT)          NO      no toma valor absoluto de nada: es
                                                 constructivo-existencial
```

**Ninguno de los cinco toca la arquitectura.** Es, junto al switching, el segundo método global
que ve la grieta — y a diferencia del switching, gasta la libertad `2^{C(y,2)}` **explícitamente**
(en elegir qué grafo interno lleva cada bloque).

## 3. Los tres núcleos, con su género

**(N1) El problema del bloque** — dado el pasado `P` y `c(u) = |N(u)∩P|`, existe `B` de tamaño
`b` con `deg_B(u) = r − c(u)` para todo `u ∈ B`. *Género: P–R con clases + conteo a escala
`c log n`.* En asintótico: las clases de `c`-valor tienen tamaño `n/polylog` y la maquinaria de
bi-densidad relativiza a candidatos de ese tamaño. **Medido hoy (§4): 100/100.**

**(N2) El steering** — al colocar `B_j`, los `c(u)` de los bloques pasados cambian; sus grados
internos ya están fijos ⟹ quedan errores `e_u`. La elección entre los MUCHOS bloques candidatos
válidos dirige los `e_u` con función potencial. *Género: discrepancia (Spencer / Steinitz) — no
LLT.* Lo que pide: que la nube de vectores de cross-contribución de los candidatos sea rica
(bi-densidad otra vez). **ABIERTO — el núcleo real de la arquitectura.**

**(N3) El endgame** — el steering deja spread residual `E₀` (no exactamente 0); si
`E₀ = O(polylog)`, el cierre es la ruta de switchings existente con `k = polylog`, costo
`e^{−polylog·log m}` contra presupuesto `e^{y·ln(m/y)}` con `y = ω·log m`: **pagable si `E₀`
queda chico, apretado si no.** *Género: la contabilidad de `R1_switch_matriz`.* **ABIERTO.**

⟹ **lo que la arquitectura compra**: reemplaza el ingrediente `(A)` (anti-concentración conjunta
de `y` grados dependientes — el género que `R1_LLT_no_transporta` cerró y que
`R1_A_no_es_elemental` dejó como abierto duro) por (N1)+(N2), que viven a escala `log n` y en el
género de discrepancia. La dificultad no desaparece: **cambia de pared**, a una con escalera.

## 4. La primitiva, medida — criterios (W-1)…(W-3) fijados antes, todos pasan

`codigo/R1_pr_bloques.py`, CP-SAT **local**, `m = 256`, `|P| = 28`, 10 sorteos por celda, testigo
verificado a mano arista por arista en cada acierto:

```
host           b=10     b=12     patrón en bits (W-3, control negativo)
gnp           10/10    10/10        0/10
aks           10/10    10/10        0/10
j3_m256_d11   10/10    10/10        0/10     ← adversarial en clase (hom certificado)
advb_p5000    10/10    10/10        0/10     ← el supresor de (B)
B_adv_m256    10/10    10/10        0/10     ← el adversario propio de (B)
```

- **(W-1) poder ✓** y **(W-2) sin hundimiento ✓**: los tres hosts recocidos contra otros
  objetivos de R1 —los que inflan el tensor `21×` y suprimen `(B)`— **no tocan la primitiva del
  bloque**: 60/60 global.
- **(W-3) el contraste que importa ✓**: sobre los MISMOS `P`, pedir un vértice con patrón
  prescrito en bits da `0/10` en los cinco hosts (`m·2^{−28} ≈ 0`) — el pinch está exactamente
  donde `R1_PR_secuencial` lo puso, y la suma lo esquiva. **Es la diferencia bits/sumas hecha
  experimento.**
- ⚠ Escala: `m = 256` está muy por debajo del régimen asintótico; esto testea la **primitiva**
  (sumas vs bits), no la arquitectura. Y la feasibility 10/10 es existencia, no conteo — el
  steering (N2) necesita **abundancia**, que a esta escala CP-SAT no mide bien.

## 5. Dos ataques más, considerados y devueltos (para que no se re-inventen)

- **El bridge de Doob / crecimiento con spread acotado**: crecer `S` vértice a vértice
  manteniendo el perfil en una envolvente tipo puente. Devuelto: mantener spread `≤ k` en cada
  paso cuesta `2^{−Θ(t)}` por paso (adyacencia prescrita a una clase entera), y con la envolvente
  CLT el costo total re-deriva el LLT distribuido — **cae de vuelta en `(A)`**. No es un camino
  distinto: es `(A)` con otra ropa.
- **Farkas/LP de «no hay regular»**: la infactibilidad entera con LP factible produce un
  certificado dual = estructura. Palanca menor sin explorar; lo más probable es que el redondeo
  re-aterrice en switchings. Anotado, no invertido.

## 6. Lo que sigue (si esta línea se persigue)

1. **(N2) primero, y con un experimento barato**: medir la RIQUEZA de la nube — para `P` fijo,
   contar bloques válidos distintos y el rango/cubrimiento de sus vectores de cross-contribución
   a `P`. Si la nube es degenerada en algún host en clase, la arquitectura muere ahí y rápido.
2. El enunciado limpio de (N1) con clases (`P–R relativizado a clases de tamaño `n/polylog`) —
   escritura sobre maquinaria conocida, no idea nueva.
3. La contabilidad completa `(N1)+(N2)+(N3)` con exponentes, antes de invertir en pruebas.

## 7. Código

```
codigo/R1_pr_bloques.py    la primitiva del bloque + control negativo (W-1..W-3), CP-SAT local
```
