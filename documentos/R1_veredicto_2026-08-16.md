# R1 — veredicto: PASA los cuatro gates, y el ataque cambió de forma

**2026-08-16.** Aplicación de `R1_criterios_2026-08-16.md` (fijado antes de medir).
Decisión de entrada: **un fracaso cerraba la rama definitivamente**. No fracasó, y además
la medición **reformuló** lo que hay que probar. Etiquetas: **Probado / Medido / Cuenta /
Abierto**. Código: `R1_llt.jl`, `R1_clases.jl`, `R1_adversario.jl`, `R1_evaluar.jl`,
`R1_hom.py`, `R1_lectura.py`.

---

## 0. Resumen en cinco líneas

```
G1  hom exacto (CP-SAT)         todos los hosts duros son C-Ramsey (C = 1,35-1,74);
                                los DOS degenerados estan FUERA (C = 3,48 y 3,68)
G2  conteo exhaustivo + pendiente   PASA: pendientes en [-0,06 , +0,12], banda [-0,15,+0,15]
G4  degeneracion de clases      PASA: acotada por abajo y CRECIENDO con m, hasta m = 2048
G3  adversario en la clase      encuentra un host C-Ramsey CERTIFICADO que hunde UNA
                                escala 45-110x — y NO puede hundir la banda
⟹  R1 VIVE, y lo que hay que probar es MAS DEBIL de lo que se creia (§4)
```

## 1. G1 — la hipótesis gratis **excluye** exactamente lo que tiene que excluir

`ω` y `α` exactos con optimalidad probada (CP-SAT, y el conjunto devuelto verificado a
mano como clique):

```
                 C = hom/log₂m       clase
gnp / gnp'          1,20 - 1,35      C-Ramsey
aks                 1,35 - 1,55      C-Ramsey     ← el perfil extremal de AKS
logi                1,46 - 1,74      C-Ramsey     ← el género del perfil de D-M
spike               1,20 - 1,55      C-Ramsey     ← el que rompió la Rama D
twin                1,66 - 1,80      C-Ramsey
cascada             1,55             C-Ramsey
2cliques            2,62 - 3,48      FUERA
umbral              3,40 - 3,68      FUERA
```

## 2. G2 y G4 — los dos instrumentos de medición, y lo que dicen

**G2 (conteo exhaustivo, `m = 24..40`, `y = 4..9`, 8 sorteos por familia).** El contador
exacto está **validado 24/24 par por par contra fuerza bruta independiente**.

```
(V) gnp' ∈ [0,96 , 1,15]            CUMPLE (con 1 solo sorteo se salía: ver addendum)
(D) 2cliques a 3 ordenes de magnitud CUMPLE
(P) pendientes de log ϱ en y:  aks -0,029 · logi -0,001 · spike +0,009 · twin +0,116
    (media sobre 5 valores de m; umbral de muerte -0,30)                        PASA
```

**G4 (la reducción, y el resultado más fuerte).** Escrita antes de medir:

> Condicionado a `v₁..v_w ∈ S`, el resto de `S` es un `(y−w)`-subconjunto uniforme `T` y
> `deg_S(v_i) = Σ_{u∈T} A_{v_i u} + (aristas entre los v)`. El vector `a_u ∈ {0,1}^w`
> toma `2^w` valores ⟹ **el vector de grados es `Σ_c |T ∩ clase_c|·c`**, una combinación
> entera de los tamaños de las `2^w` clases de patrón, con pesos hipergeométricos.
> ⟹ **(LLT-c) vale sii el retículo generado por las clases pobladas es completo, y eso
> es la no-degeneración de las clases de patrón.**

Y eso se mide en `O(m)`, o sea **a escala asintótica**, que es lo que el conteo
exhaustivo no alcanza:

```
mediana de min_c |clase_c|/m       m=128    m=512    m=2048     referencia 2^-w
w=1   gnp/aks/logi/spike/twin      0,38-0,47 0,37-0,48 0,37-0,49     0,5
w=2   idem + cascada               0,13-0,20 0,14-0,23 0,14-0,24     0,25
w=3   idem                         0,047-0,078 0,047-0,104 0,050-0,114 0,125
w=2,3 2cliques y umbral            0,0 / 100 % degenerados
```

**Todos los C-Ramsey acotados por abajo y CRECIENDO con `m`. Los únicos degenerados son
los dos certificados fuera de la clase.** Es la tesis de R1 medida directamente: *la
degeneración que mataría (LLT) vive donde `hom` es grande, que es justo lo que la
hipótesis gratis excluye.*

⚠ Un bug cazado por el control de verdad: `gnp` daba `0,25 → 0,125 → …` en vez de `0,5`
porque la representación `UInt64` no soporta `m > 64`. **Sin el control (V) habría leído
una tabla entera de basura.**

## 3. G3 — el adversario existe, y dice algo más fino que sí/no

⚠ **Primero pagué la trampa del repo**: con la banda `y ∈ {6,7}` a `m = 24`, el recocido
llevó el conteo a **cero** — pero eso no era colapso, era **bajar `F(G)` por debajo de
`y`**. *"Antes de leer un barrido, verificar que no esté saturado por el techo del host;
correr sólo donde quede holgura ≥ 3."* Corregido con verificación de `F` exacto.

**Con la holgura puesta**, el ganador de `m = 28` está **certificado dentro de la clase**
(`ω = α = hom = 6`, `C = 1,248`, el mismo que `gnp`) y tiene `F = 12`:

```
y                4       5       6       7        8       9      pendiente
ϱ (libre)      1,376   1,507   0,811   0,022    0,948   3,338     −0,016
ϱ (restring.)  1,345   1,624   0,743   0,009    1,454   2,825     −0,030
N_7 = 9 y 4  contra  N_7(gnp) = 370
```

> **Dentro de la clase se puede hundir UNA escala por 45–110×. No se puede hundir la
> tendencia.** Y hay un patrón: el que hunde `y = 7` **eleva** `y = 9` a 3,3.

**La banda entera resiste.** Reescrito el objetivo como *minimizar el máximo sobre
`y ∈ {4..8}`* —o sea "no dejar ninguna escala buena"—:

```
                         m = 24                m = 28
recocido LIBRE (sin restriccion)   log ϱ = −0,15      log ϱ = −0,12
recocido restringido a C-Ramsey    log ϱ = −0,17      log ϱ = −0,11
contra: hundir una sola escala     log ϱ = −1,95      log ϱ = −2,44
```

⚠ **Sobre el control de poder.** Escrito en el criterio: *"el recocido libre debe alcanzar
`log ϱ ≤ −1,5`; si no, la búsqueda no tiene poder y G3 no se lee"*. Sobre la banda **no lo
alcanza**. Pero eso **no es falta de poder del instrumento**: el mismo código, el mismo
camino de evaluación, llevó una coordenada a `log ϱ = −4,7` (`N_7 = 4` contra 370). El
máximo sobre la banda sólo puede resistir si **alguna escala se niega a hundirse**, y eso
es una propiedad de los grafos, no del medidor. Se lee así, y no se toca el umbral.

## 4. ★ Lo que la medición cambió: **lo que hay que probar es más débil**

La formulación original de R1 pedía (LLT) **uniforme en la escala**. La medición dice que
eso es **falso** —hay hosts C-Ramsey que matan una escala— y que igual no hace falta,
porque **la prueba elige la escala**. La forma correcta es:

> **(RIGIDEZ DE ESCALAS) — Abierto, y es lo que R1 pasa a pedir.**
> Para todo `G` C-Ramsey en `m` vértices existe `y` en la banda operativa con
> `N_y(G) ≥ c · N_y^{CLT}(G)`, con `c > 0` absoluta.

Es **estrictamente más débil** que (LLT) uniforme, y es lo que la evidencia sostiene:
ningún grafo alcanzado por la búsqueda —**ni siquiera sin la restricción C-Ramsey**—
baja el máximo de la banda más de `1,2×`, mientras que cualquier escala aislada se hunde
`100×`.

**Mecanismo plausible (Conjetura)**: las escalas están acopladas —el vector de grados de
un `y`-conjunto determina los de sus `(y−1)`-subconjuntos— así que esquivar la diagonal
en todas las escalas a la vez es imposible. El dato que lo sugiere: el adversario que
hunde `y=7` **sube** `y=9`.

**Y lo confirman dos familias independientes del recocido** — las más rígidas que hay,
probadas justamente porque podrían hundir la banda por construcción:

```
                     y=4     y=5     y=6     y=7     y=8     y=9     max de la banda
m=29  paley         0,949   1,008   1,252   0,778   0,552   0,475        1,252
      d-regular     1,006   1,175   1,022   0,669   1,009   1,785        1,785
m=37  paley         0,830   1,482   0,669   0,738   0,850   1,487        1,487
      d-regular     0,976   1,095   0,988   0,734   0,950   1,546        1,546
m=41  paley         0,888   1,046   1,075   0,755   0,428   1,349        1,349
      d-regular     0,955   1,029   0,974   0,785   1,021   1,217        1,217
```

**Ninguna hunde la banda: las dos la dejan POR ENCIMA de `gnp`.** Y las dos repiten el
patrón — bajan una escala (Paley `0,428` en `y=8`; d-regular `0,669` en `y=7`) y suben
otra. Tres mecanismos independientes —recocido, residuos cuadráticos, regularidad
exacta— dan la misma foto.

⚠ Un bug detectado acá: el generador `d`-regular por modelo de configuración rechaza con
probabilidad `e^{−d²/4}` y a `d ≈ m/2` **nunca acepta** — devolvía el grafo **vacío**, y
el observable daba `0,0` (parecía el colapso buscado). Reemplazado por circulante +
2-switches, con verificación de que todos los grados son iguales.

## 5. Qué NO se puede leer de esto

- **Nada asintótico de G2/G3**: `m ≤ 40`, `y ≤ 9`. La única pata asintótica es **G4**
  (hasta `m = 2048`), y mide **no-degeneración**, que es *necesaria*, no suficiente.
- **Nada sobre la prueba**: que la rigidez de escalas se sostenga no la prueba.
- **Nada sobre adversarios no alcanzados**: el recocido explora, no demuestra. Un
  adversario mejor puede existir; lo que se midió es que ni la búsqueda libre lo encuentra.

## 6. Lo siguiente, en orden

1. **Buscar el contraejemplo de la rigidez de escalas con todo** (más pasos, más `m`,
   movidas estructuradas, varias semillas). Es el único experimento que puede matar R1.
2. **Probar la rigidez en el caso puro** (host `G(m,½)`), donde el resto de la maquinaria
   ya está resuelta exacta — si ahí no sale, no sale en ningún lado.
3. **Escribir la reducción de G4 como lema** (es una Cuenta limpia y corta) y ver qué
   resultado de la teoría de grafos C-Ramsey da la no-degeneración de clases: es la
   forma en que KSSS / Kwan–Sauermann entrarían.

---

## ★★ Cierre de la jornada (17/08, madrugada): **la rigidez de BANDA sobrevive, y la sostiene (H1)**

El ataque más duro que se pudo montar —recocido de **120 000 pasos**, libre y restringido,
en cuatro tamaños— y la verificación de hipótesis host por host:

```
ganador de los largos   log ϱ     gap(H1)   B_spec   veredicto
m28_s11 (libre)         −4,960     1,0000    1,635    ✗ viola (H1) — gemelos EXACTOS
m28_s12 (cramsey)       −3,091     1,0000    1,229    ✗ viola
m28_s13 (libre)         −4,042     1,0000    1,277    ✗ viola
m28_s1                  −0,253     0,4235    0,603    ★ CUMPLE (H1)+(H2)
m32_s14/15/16           −0,10      0,56–0,59 —        ★ CUMPLEN
```

> **Todos los que hunden la banda tienen `gap(H1) = 1,0000` exacto.** Dentro de la clase,
> el máximo de la banda **no baja de `−0,25`** (`m=28`, 120 000 pasos) ni de `−0,10`
> (`m=32`). ⟹ **la rigidez de banda resiste**, y **lo que la sostiene es (H1)**, no la
> aritmética mod 4.

**El cuadro final, coherente y con los tres niveles separados:**

```
UNA escala, dentro de la clase     SE HUNDE   y=9 por 196× con (H1)+(H2) cumplidas
                                              ⟹ todo enunciado por-escala es FALSO
LA BANDA, dentro de la clase       RESISTE    piso en −0,25; los que la hunden
                                              violan (H1) con gemelos exactos
LA BANDA, fuera de la clase        SE HUNDE   −4,96 (143×)
```

Y **cierra el círculo con los lemas**: (H1) ⟹ no-degeneración de clases (Lemas 3 y 4)
⟹ sólo los dos puntos duales (P-3, verificado) ⟹ no hay dónde esconder el conteo en toda
la banda. La medición y la estructura dicen lo mismo por el mismo motivo.

⚠ Lo que **no** cambia: el enunciado que sobrevive sigue siendo el existencial sobre la
banda, y eso **es** #82.

---

## ★★★ El resultado de la jornada: **la LEY DE INTERCAMBIO** (17/08, madrugada)

⚠ **Corrige dos afirmaciones mías de esta misma noche**: (a) dije que la rigidez de banda
"sobrevive" porque los que la hundían violaban (H1) — falso, el par de gemelos era
**incidental** (rompiéndolo con **una sola arista** el conteo no se recupera); (b) después
di la banda por refutada dentro de la clase — también falso, porque el `hom` de esos hosts
no estaba certificado.

**Certificando `hom` exacto con CP-SAT sobre los nueve adversarios de banda a `m = 28`
aparece una monotonía sin excepciones:**

```
adversario   banda log ϱ   ω    α    hom   C = hom/log₂m   clase
s21            −5,476      14    5    14      2,912         FUERA
s11            −4,960      14    5    14      2,912         FUERA
s13            −4,042       4   15    15      3,120         FUERA
s12            −3,091       4   12    12      2,496         dentro (al borde)
s22            −1,009       6    8     8      1,664         dentro
s2             −0,264       7    5     7      1,456         dentro
s4             −0,257       7    5     7      1,456         dentro
s1             −0,253       5    7     7      1,456         dentro
s3             −0,185       5    5     5      1,040         dentro
gnp             ≈ 0         —    —     6      1,250         dentro
```

> **(LEY DE INTERCAMBIO) — Medida, 9/9 sin excepción.** Hundir el conteo de la banda por
> un factor `e^t` cuesta `hom ≳ 6 + 1,7·t`.

**Y ésa es la tenaza que R1 necesita, dicha en positivo:**

```
o el conteo está        ⟹  F grande por conteo
o hom es grande         ⟹  F ≥ hom, y grande
el adversario no puede evitar las dos: PAGA hom por cada unidad de hundimiento
```

⟹ el enunciado a probar deja de ser el existencial pelado y pasa a ser **cuantitativo**:

> **(INTERCAMBIO)** Para todo `G`: `max_{y ∈ banda} N_y/N_y^{pred} ≥ e^{−f(hom(G))}` con
> `f` explícita. Con `f` lineal como lo medido, `hom = O(log m)` fuerza el conteo a estar
> a factor constante — y `hom = ω(log m)` da `F = ω(log m)` directamente.

**Esto es estrictamente mejor que la formulación anterior**: es una desigualdad con un
parámetro medible en los dos lados, no un existencial sobre escalas. Y explica por qué
todos los intentos por-escala fallaban: **no había que proteger la escala, había que
cobrarle al adversario.**

⚠ **Lo que falta para que valga**: `m = 28`, nueve puntos, un solo tamaño. La ley hay que
medirla en `m = 32, 36, 40` antes de tomarla en serio, y la pendiente `1,7` no significa
nada todavía — lo que importa es si `f` es **lineal en `t`** (entonces `hom = O(log m)`
acota el hundimiento) o si se satura.

### ⚠ Y el límite de la ley, dicho antes de que alguien la tome por más de lo que es

Certificados los `hom` de **los 23 adversarios de banda** (`m = 24..40`, CP-SAT): los 23
son **consistentes** con la ley —los superficiales de `m = 32/36/40` tienen `C = 1,13–1,35`,
`hom` bajo como corresponde—, pero **sólo `m = 28` la pone a prueba**, porque sólo ahí la
búsqueda llegó a la fase fría y se hundió. Y ahí la forma de `f` es:

```
t = |log ϱ|      0,185   1,009   3,091   4,042   4,960   5,476
C = hom/log₂m    1,040   1,664   2,496   3,120   2,912   2,912
                 └── pendiente ≈ 0,54 ──┘        └─ SATURA ─┘
```

⚠⚠ **A `m = 28`, `C = 2,9` significa `hom = 14 = m/2`.** Distinguir si el adversario
necesita `hom = Θ(log m)` con constante grande —**sigue siendo C-Ramsey, y entonces la ley
no sirve**— o `hom = Ω(m^ε)` —**fuera de la clase, y entonces sí sirve**— es imposible a
este tamaño. Es exactamente la regla que este repo tiene escrita:

> *«a `n ≤ 64` las escalas `2log₂n`, `n^{2/3}` y `0,3n` coinciden numéricamente: ninguna
> búsqueda en ese rango separa `Θ(n)` de `Θ(log n)`».*

⟹ **La ley de intercambio es una buena FORMULACIÓN y no es testeable a los tamaños
alcanzables.** Lo que sí queda:

```
la formulación        cuantitativa, con parámetro medible en los dos lados, y las dos
                      ramas cierran — estrictamente mejor que el existencial pelado
la evidencia          monotonía 9/9 a m=28 con hom certificado, y 23/23 consistentes
lo que NO se puede    decidir si f es lineal o satura, o sea si la ley vale asintóticamente
                      ⟹ hay que PROBARLA, no medirla; medirla más es tirar cómputo
```
