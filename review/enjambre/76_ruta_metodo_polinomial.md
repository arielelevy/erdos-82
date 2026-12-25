# 76 · Ruta hacia `n^c`: método polinomial sobre un cuerpo finito

Autor: frente 76 (Claude Opus), tandas 5–8 del enjambre, 24/12/2026, objetivo `17442acd`. **Sin gate.**
`~/howe82` existe; no se usó (la ruta no toca el Lean).

## Resumen

El núcleo tiene **dos fallas independientes**, y la segunda es un **entierro del repo con certificado**:

1. **REFUTADO (el «como `p > s`, `G[U]` es regular»).** El spread `s` es del *host*; la congruencia es de los grados
   *en `G[U]`*, que van de `0` a `|U|−1` y no los acota `s`. Contraejemplo: `K_{3,3}` (spread 0, `p = 2 > 0`),
   `U = {a₁, b₁, b₂, b₃}`: `G[U] = K_{1,3}`, grados `3,1,1,1`, todos `≡ 1 (mod 2)`, no regular.
2. **CORTADO (la existencia de `U` por Chevalley–Warning).** Para el problema inducido la condición es
   `Σ_u A_{vu} x_u x_v ≡ d·x_v`: `m` ecuaciones de grado 2 en `m` variables. CW (con `1 − g^{p−1}`) pide
   `(p−1)·#restricciones·deg < #variables`; con grado 2 ni siquiera `p = 2` cierra. Entierro:
   `documentos/R1_p2_rutas_nuevas_2026-08-17.md` §1 («una variable por restricción… **No reabrir**»),
   `historia/mapa_secciones_4bis_4septies.md` Rama 2 («falla por un factor 2 exacto»),
   `historia/claude_archivo_2026-08-21.md` l. 787, y la tabla de `documentos/equipo_2026-10-07/C2_renovacion.md` (fila 14:
   «q-modular no implica igualdad si q ≤ |U|−1»). El análogo no inducido sí es teorema (Alon–Friedland–Kalai, `d̄ > 4p−2`
   da subgrafo `p`-regular, citado en el repo, no releído acá) porque ahí la condición es lineal en aristas.

## 1. Enunciado preciso del primer lema (el que la ruta necesita)

**(PM)** Existen `C, c > 0` tales que para todo grafo `G` de `m` vértices con spread de grados `≤ s` y todo primo
`p` con `p > s` hay `U ≠ ∅`, `|U| ≥ m/p^C`, con todos los grados de `G[U]` congruentes módulo `p`.

Exponente que daría: aun siendo cierto, sólo da «grados de `G[U]` congruentes mod `p`». Para regularidad hace falta
`p > Δ(G[U]) − δ(G[U])`, y lo único garantizado es `p ≥ |U|` (grados en `[0, |U|−1]`). Con `|U| ≥ m/p^C` y
`|U| ≤ p` queda `p ≥ m^{1/(C+1)}` y `|U| ≥ m^{1/(C+1)}`: **ése sería el `n^c` con `c = 1/(C+1)`**, pero entonces
la hipótesis «`p > s`» no juega ningún papel y el lema necesario es

**(PM′)** para algún primo `p` hay `U` con `|U| ≥ m/p^C` y todos los grados de `G[U]` iguales mod `p` *y* `|U| ≤ p`
— equivalente a `F(G) ≥ m^{1/(C+1)}`, o sea #82 en forma polinomial (`F(n) ≥ n^c`). Es la pregunta abierta, no un
paso intermedio.

## 2. Prueba / primer paso que falla

- **REFUTADO:** «congruentes mod `p`, `p > s` ⇒ regular». Contraejemplo arriba (control en §4), y en general
  cualquier host regular con un `K_{1,3}` inducido. La implicación correcta exige `p > spread(G[U])`, no `p > s`.
- **CORTADO:** la existencia de `U` en (PM) por CW/Nullstellensatz. Primer paso que falla: el conteo de grados.
  Variables `x_v ∈ {0,1}` (una por vértice); condición por vértice `x_v·(Σ_u A_{vu}x_u − d) ≡ 0`, grado 2; CW pide
  `Σ_i (p−1)·deg_i < m`, o sea `2(p−1)m < m`: falso para todo primo. Con el Nullstellensatz combinatorio el monomio
  líder tiene grado `≥ 2(p−1)m > m`, que excede lo admisible en `{0,1}^m`. El repo ya lo enterró (citas arriba).
  Variante «sacar el factor `x_v`» (condición sobre `v ∉ U`, como en OBJETIVO 13/11 l. 165): sólo controla grados
  hacia `U` desde afuera, no `G[U]`; no es el lema.
- **Lo que sí vale mod 2 y no alcanza (PROBADO, clásico):** Gallai: partición en dos partes con grados pares ⇒ `U`
  con `|U| ≥ m/2` y todos los grados de `G[U]` pares (cita de memoria del repo, README [Gallai]; no releída). Pares ≠
  regular: en `C₉(±{1,2})`, regular, `U = {0,1,2,5}` da grados `2,2,2,0` (control §4).

## 3. Testigos

| Testigo | Spread host | Qué pasa con (PM) |
|---|---|---|
| `G(n,½)` | `Θ(√(n log n))` | `p > s` ⇒ `p ≳ √n`; `m/p^C ≤ n^{1−C/2}`; con `C ≥ 2` vacío. Además `F = Θ(n^{2/3})` (KSW, cita del repo) ⇒ no contradice, pero (PM′) con `c > 2/3` sería falso. |
| `G ⊔ Ḡ` | si `G` es `d`-regular, grados `d` y `n−1−d`: spread `|n−1−2d|` | Con `d` lejos de `(n−1)/2` el spread es lineal, `p > s` fuerza `p = Ω(n)` y (PM) es vacío. La ruta necesitaría antes una reducción a spread chico que conserve `F` chico; el filtro de 4 operaciones del repo (07/10) dice que lo puntual sensible a `G ⊔ Ḡ` se rompe. |
| `Q_t[G]` | spread de `Q` escalado por `t` | `F(Q_t[G]) ≤ 2t·F(G)` (B §11 del repo); cualquier (PM′) debe respetarlo: no lo refuta. |
| Paley / circulantes primos | 0 (regulares) | Host regular, `p = 2`: (PM) no aporta (contraejemplo §2). C₀ del 23/12 (`GATE_A0_B0_C0_T_P.md`) refuta lemas tipo `p^δ` en circulantes con pocos tramos, otro objeto. |
| código-ventana | casi regular | sin datos acá; la falla 1 es estructural y no depende del host. |

## 4. Control chico

Fuerza bruta (segundos, un núcleo, `python3`) sobre tres hosts **regulares** (spread 0, así que todo primo `p > s`):
cuenta los `U` (`|U| ≥ 2`) con todos los grados de `G[U]` congruentes mod `p`, y cuántos de ellos **no** son regulares.

```
K33 spread 0 p 2 U congruentes: 33 no regulares: 6 mayor ejemplo: ((0, 1, 2, 3), [1, 1, 1, 3])
K33 spread 0 p 3 U congruentes: 27 no regulares: 0 mayor ejemplo: None
C9(1,2) spread 0 p 2 U congruentes: 97 no regulares: 18 mayor ejemplo: ((0, 1, 2, 5), [2, 2, 2, 0])
C9(1,2) spread 0 p 3 U congruentes: 79 no regulares: 0 mayor ejemplo: None
Paley13 spread 0 p 2 U congruentes: 534 no regulares: 260 mayor ejemplo: ((0, 1, 2, 3, 5, 11), [2, 4, 4, 2, 2, 2])
Paley13 spread 0 p 3 U congruentes: 300 no regulares: 26 mayor ejemplo: ((0, 1, 2, 3, 6, 8, 10), [3, 3, 3, 3, 3, 0, 3])
```

Lectura: la implicación «`p > s` ⇒ regular» falla en los tres hosts con `p = 2` y en Paley(13) también con `p = 3`
(`|U| = 7`, grados `3,…,3,0`). Que `K₃,₃` y `C₉` no den testigo con `p = 3` es sólo `m` chico: ahí `|U| ≤ p` casi
siempre. No prueba nada asintótico; confirma el contraejemplo del §2.

```python
from itertools import combinations
def hosts():
    A={(i,j) for i in range(3) for j in range(3,6)}
    yield "K33",6,{frozenset(e) for e in A}
    yield "C9(1,2)",9,{frozenset((i,(i+d)%9)) for i in range(9) for d in (1,2)}
    Q={(x*x)%13 for x in range(1,13)}
    yield "Paley13",13,{frozenset((i,j)) for i in range(13) for j in range(13) if i<j and (j-i)%13 in Q}
for name,n,E in hosts():
    deg=[sum(1 for e in E if v in e) for v in range(n)]
    s=max(deg)-min(deg)
    for p in (2,3):
        if p<=s: continue
        bad=0;ex=None;tot=0
        for k in range(2,n+1):
            for U in combinations(range(n),k):
                d=[sum(1 for u in U if frozenset((v,u)) in E) for v in U]
                if len({x%p for x in d})==1:
                    tot+=1
                    if len(set(d))>1:
                        bad+=1
                        if ex is None or len(U)>len(ex[0]): ex=(U,d)
        print(name,"spread",s,"p",p,"U congruentes:",tot,"no regulares:",bad,"mayor ejemplo:",ex)
```

## Qué queda probado
- REFUTADO: «congruencia mod `p` con `p > spread(host)` ⇒ `G[U]` regular» (contraejemplo `K_{3,3}`, `K_{1,3}`).
- (PM′), la forma que sí daría `n^c`, es `F(n) ≥ n^{c}` reformulado: ABIERTO (es el problema).

## Qué no
- No hay lema intermedio nuevo; la existencia de `U` por CW/CN repite un entierro.

## Primer paso que falla
El conteo de grados de Chevalley–Warning para el caso inducido (`2(p−1)m < m` imposible), ya enterrado; y la
implicación congruencia ⇒ regularidad, que pide `p > |U|−1` y no `p > s`.

## Siguiente paso concreto
Variante mínima que esquiva el entierro: no la hay dentro de CW. La pregunta abierta del repo (Rama 2) sigue siendo
«¿una combinación lineal de las `m` ecuaciones, o un anillo, donde el conteo de grados cierre?». Un candidato
para medir: Ferber–Hardiman–Krivelevich (grados con residuos prescritos en `G(n,½)`, Fourier, no CW) combinado
con `|U| < p`; pero en `G(n,½)` el mayor `U` con grados `≡ r (mod q)` es lineal y `|U| < p` obliga `q ≳ n^{2/3}`.

ESTADO: CORTADO — la existencia de `U` por Chevalley–Warning/Nullstellensatz repite el entierro de `R1_p2_rutas_nuevas_2026-08-17.md` §1, y además «`p > s` ⇒ regular» queda refutado por `K_{1,3} ⊂ K_{3,3}`.
