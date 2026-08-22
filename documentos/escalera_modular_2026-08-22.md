# ★★★ La escalera modular: #82 se reduce a UN número, y la cota superior conocida lo encierra en `[√2, 2)`

> **Qué es esto.** El frente de `(I)` que el plan del 22/08 dejó señalado: atacar #82 por la
> coordenada **modular** en vez de por el spread. La razón para preferirla es que **su caso
> base es un teorema**, cosa que la coordenada spread no tiene.
>
> Resultado: la ruta entera se reduce a **un solo escalar `C`**, y —esto es lo bueno— la cota
> superior conocida `f(n) = O(√n)` **fuerza `C ≥ √2`**, mientras que la ruta da polinomial
> **si y sólo si `C < 2`**. O sea el problema queda encerrado en una ventana explícita, y con
> un extremo que ya conocemos.
>
> Etiquetas: **la aritmética de la escalera: Derivada (dos líneas) / el piso `C ≥ √2`:
> Derivado de `f = O(√n)`, que es teorema / los cocientes medidos: Medidos, exactos por
> CP-SAT, `n ≤ 22` / ⚠ y a estos `n` la escalera se colapsa por artefacto: ver §4.**

---

## 1. El objeto, y por qué esta coordenada

```
M_q(G)  =  mayor |U| tal que TODOS los grados de G[U] son congruentes entre si mod q

q = 2        M_2 >= n/2        ★ TEOREMA (Gallai): V se parte en dos, y cada parte induce
                                 un subgrafo de grados todos pares
q > Delta    M_q = F           congruentes mod q > Delta  <=>  IGUALES
siempre      M_q >= F
```

⟹ #82 es **subir la escalera `2 → 4 → 8 → … → q* > Δ` reteniendo**. Y a diferencia de la
coordenada spread —donde el endgame `(Q)` está abierto— acá **el peldaño de abajo ya está
puesto**: `M_2 ≥ n/2`, incondicional, elemental, de 1963.

## 2. ★ La aritmética, que es lo que la vuelve decisiva

Supongamos la **hipótesis de cociente**: `M_{2q} ≥ M_q / C` para todo `q` diádico. La
escalera tiene `log₂ n` peldaños, así que

```
F  =  M_{q*}  >=  M_2 / C^{log2 n}  >=  (n/2) · n^{-log2 C}  =  n^{1 - log2 C} / 2
```

y de ahí las dos cotas, las dos en una línea:

> **`f(n) ≥ n^{1−log₂C}/2`. Es POLINOMIAL ⟺ `log₂C < 1` ⟺ `C < 2`.**

★★ **Y el otro extremo lo pone un teorema.** Como `f(n) = O(√n)` (Bollobás/AKS, refinado por
Dyson–McKay), la conclusión de arriba no puede exceder `√n`:

```
n^{1 - log2 C}  =  O(n^{1/2})   ⟹   log2 C >= 1/2   ⟹   C >= sqrt(2) = 1,41421...
```

⟹ **la ventana entera del problema, en esta coordenada, es**

```
        sqrt(2)  <=  C  <  2
        └─ forzado por f = O(sqrt n), que es teorema
                          └─ lo que la ruta necesita
```

★ Y el borde izquierdo es **exactamente óptimo**: si `C = √2`, la escalera entrega
`f(n) ≥ √n/2`, que **iguala la cota superior conocida**. O sea la conjetura «`C = √2`» es
equivalente a que la escalera modular sea óptima para #82.

⚠ Nótese lo modesto que es lo que hace falta: `C = 2` es *exactamente* el palomar trivial
(«de las dos clases de congruencia nuevas, quedarse con la más popular»). **El enunciado que
la ruta pide es "hacerlo mejor que el palomar, aunque sea por poco".**

## 3. Medido — exacto por CP-SAT, criterios (L-1)…(L-5) prefijados

```
    host    n   D |    M_2    M_4    M_8   M_16   M_32    F | cocientes M_q/M_2q      peor
     gnp   14   9 |     10      8      8      8      8    8 | 1,25 1,00 1,00 1,00     1,25
     aks   14   5 |     10      9      9      9      9    9 | 1,11 1,00 1,00 1,00     1,11
  umbral   14  13 |     10      8      8      8      8    8 | 1,25 1,00 1,00 1,00     1,25
     gnp   18  11 |     14      8      8      8      8    8 | 1,75 1,00 1,00 1,00     1,75
     aks   18   8 |     15     10     10     10     10   10 | 1,50 1,00 1,00 1,00     1,50
  umbral   18  17 |     12     11     10     10     10   10 | 1,09 1,10 1,00 1,00     1,10
     gnp   22  13 |     18     12     11     11     11   11 | 1,50 1,09 1,00 1,00     1,50
     aks   22  10 |     17     10     10     10     10   10 | 1,70 1,00 1,00 1,00     1,70
  umbral   22  21 |     15     13     12     12     12   12 | 1,15 1,08 1,00 1,00     1,15
```

**(L-1) verdad ✓** `M_2 ≥ ⌈n/2⌉` en 9/9 (el script aborta si falla; Gallai).
**(L-2) consistencia ✓** `M_q ≥ F` siempre, no-creciente, y `M_q = F` para `q > Δ`.
**(L-3)+(L-4) el discriminante, estratificado por `n`**: peor cociente `1,25 / 1,75 / 1,70`,
**global `1,75 < 2`**.

## 4. ⚠⚠ Pero la lectura ingenua de esa tabla es FALSA, y hay que decirlo

**Las columnas `M_8, M_16, M_32` son artefacto de tamaño.** Una vez que `q` supera el rango
de grados del subgrafo sobreviviente, «congruente mod `q`» **es** «igual», así que valen `F`
por trivialidad, no porque el peldaño retenga. A `n = 22` el subgrafo tras el primer peldaño
tiene 12 vértices, o sea grados en `[0,11]`: `q = 16` y `q = 32` no pueden hacer nada.

⟹ **de los `log₂ n ≈ 4,5` peldaños, sólo los dos primeros son informativos a estos `n`.**
Es la trampa del `m` chico, novena aparición, y acá tiene una forma nueva: la escalera **no
tiene largo suficiente** hasta que `n` es grande.

**Y el propio dato lo confirma por otra vía.** La pérdida TOTAL `M_2/F` tiene que crecer:
`M_2 ≥ n/2` y `F = O(√n)` ⟹ `M_2/F = Ω(√n)`. Medido: `1,64` a `n=22`, contra `√n/2 ≈ 2,3`.
Y el `C` por peldaño implícito es `(M_2/F)^{1/#peldaños} = 1,64^{1/4} = 1,13` — **por debajo
de `√2 = 1,414`**, que es el piso asintótico probado.

⟹ **la medición es consistente con la ruta pero NO la decide**: el `C` que se ve es el de un
régimen donde la escalera todavía no perdió lo que tiene que perder. Para separar `C < 2` de
`C ≥ 2` hace falta `n` donde `M_2/F` se acerque a `√n/2`.

## 5. Lo que esto le deja al frente `(I)`

★ **Es la primera vez que #82 queda reducido a un escalar con ventana probada por los dos
lados.** Compárese con lo que teníamos: la coordenada spread pide **dos** enunciados abiertos
`(P)` y `(Q)`, ninguno cerca, y su caso base no existe. Acá:

```
caso base            PROBADO (Gallai, M_2 >= n/2)
motor de composicion YA ESCRITO (es el Teorema 2.2 del paper, en otra coordenada)
lo que falta         UN enunciado: M_{2q} >= M_q/C con C < 2
donde vive C         en [sqrt 2, 2), y el borde izquierdo da la cota optima
capeado por Ramsey?  NO -- produce regulares genuinos, no pasa por hom
```

⚠ **Y lo que hay que respetar**: `M_{2q} ≥ M_q/C` es **worst-case sobre `q` y sobre `G`**, y
el corpus ya tiene marcado que el crux está en `q ≥ 3` (el mod 2 es especial: Gallai usa
álgebra lineal sobre `F₂`, que a `q ≥ 3` no está). O sea el peldaño `2 → 4` es exactamente el
que no se sabe hacer, y es el único que la medición ve.

## 6. Lo que sigue, en orden

1. **Medir con la escalera LARGA**: `n` donde `M_2/F` se acerque a `√n/2`, o sea `n ≳ 100`.
   ⚠ Pero `M_q` exacto a `n = 100` es CP-SAT sobre un modelo con congruencias — hay que ver
   si entra. Si no entra, medir el peldaño `2 → 4` **solo**, que es el crux y es más barato.
2. **El peldaño `2 → 4` a mano.** Gallai da `M_2` por álgebra lineal sobre `F₂`. La pregunta
   es si hay un análogo sobre `Z/4` — y ahí `Z/4` no es cuerpo, que es exactamente por qué el
   argumento no transfiere. Vale mirar `F₄` (que sí es cuerpo) y ver qué enunciado da.
3. **Buscar en literatura antes de trabajar** (regla del repo): «induced subgraph with all
   degrees congruent mod q» tiene dueño — Scott, Alon–Caro–Krasikov y la línea de Caro sobre
   subgrafos de grados pares/impares. Hay que leer el enunciado exacto de lo mejor conocido
   para `q ≥ 3` **antes** de intentar nada.

## 7. Código

```
codigo/escalera_modular.py   M_q exacto por CP-SAT con verificacion a mano del conjunto,
                             criterios (L-1)..(L-5) prefijados, estratificado por n.
```

---

# ⚠⚠⚠ REFUTADA EL MISMO DÍA (22/08, gate 3) — la ventana `[√2, 2)` es VACÍA

**La aritmética de esta nota usa la iteración DÉBIL** (los `log₂ n` peldaños completos), y por
eso da `f ≥ n^{1−log₂C}/2`. Pero el criterio terminal que la propia nota enuncia —`M_q = F` en
cuanto `q > Δ`— permite **parar mucho antes**: el ascenso se detiene cuando el módulo supera
el orden del subgrafo actual, o sea en `2^k ≈ (n/2)C^{−k}`, y eso da

```
k ≈ log2(n/2)/(1+x)        y        f(n) = Omega(n^{1/(1+x)}),   x = log2 C
```

que es **estrictamente mejor** que `n^{1−x}` para todo `x > 0`. Y calibrando contra
`f = O(√n)`: `1/(1+x) ≤ ½` ⟹ `x ≥ 1` ⟹ **`C ≥ 2`**.

⟹ **la hipótesis `C < 2` contradice la cota superior conocida: es FALSA, y la ventana
`[√2, 2)` de esta nota es vacía.** El «`C = √2` da `f = Θ(√n)`» es directamente incompatible:
`C = √2` daría `Ω(n^{2/3})`, por encima del techo.

★ Y el control que no crucé: **mi propio argumento de `K_n`** (en la nota LITERATURA) ya daba
`c(q) ≥ q`, o sea `C ≥ 2`. **Dos derivaciones independientes del mismo número, y no las
comparé.**

## ⚠⚠ Y dos entierros que reabrí sin mirar

- **`MAPA.md` §5 «Enterrado con certificado — NO REABRIR»** lista textualmente **«cruce
  modular (techo ρ ~ 1)»** y **«lift de Gallai»**. Las dos cosas que abrí hoy.
- **La escalera es el marco condicional PUBLICADO de `arXiv:2604.23882`** (Ramos–Hulak–de
  Queiroz), que el paper ya citaba para otra cosa, y que `MEMORY.md` tenía marcado como
  solapamiento desde antes.

⟹ **regla nueva, y es la que faltaba**: *antes de abrir un frente, grepear `MAPA.md` §5 y el
corpus propio — no sólo la literatura externa.* Hoy leí Caro–Krasikov–Roditty y Scott, y no
leí mi propia lista de entierros.

## Lo que SÍ sobrevive, y quedó en el paper

Como **resultado negativo** en el §9 (el mapa negativo), no como problema abierto: la
hipótesis de cociente uniforme es **insatisfacible** para `C < 2`, con las dos derivaciones,
y con la atribución a `\cite[Thm.~4.1]{PT}` del marco condicional. Lo que queda vivo es la
forma **no uniforme** (el gap del cruce `C*(n)`), cuyo techo medido en el corpus viejo es
`ρ ≲ 1,6`.
