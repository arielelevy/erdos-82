# (P-2) por SWITCHINGS: el endgame no era la obstrucción — el encuadre lo era

> **Qué es esto.** El ítem 3: el endgame `φ = 2` de la ruta de cota inferior, que quedó marcado
> como «la única pieza que pide una idea». La idea: **la obstrucción no existe, era del
> encuadre.** Medíamos «el descenso termina SIEMPRE», y para una cota inferior hace falta
> **una**. Y el método clásico para eso no es dinámico: es un doble conteo —**switchings**, el
> método de McKay— y en él **las trampas dejan de importar**.
>
> Etiquetas: **Derivado / Medido / Abierto (lo que falta medir, especificado)**.

---

## 1. El cambio de encuadre

```
lo que se midió       "el greedy con k-swaps llega a phi=0 desde CUALQUIER conjunto"
                      ✗ FALSO: se traba en phi=2 y subir k desbloquea solo el 33 %
lo que hace falta     "existe UN conjunto y-regular"
                      ✓ y el descenso llega con probabilidad 25-100 % por arranque
```

⟹ **un `Ω(1)` de éxito por arranque, con `C(m,y)` arranques, no es un hueco.** El «hueco» que
registré era la diferencia entre *terminación garantizada* y *existencia*, y R1 sólo pide la
segunda.

## 2. La herramienta: switchings, y por qué las trampas se vuelven irrelevantes

Sea `L_j = {y-conjuntos con φ = j}` y `H` el bipartito de `k`-swaps entre `L_j` y `L_{j'}`
(`j' < j`). Contando las aristas de `H` de los dos lados:

```
Σ_{S ∈ L_j} a(S)  =  Σ_{S' ∈ L_{j'}} b(S')       ⟹   |L_{j'}|  ≥  ( Σ_{L_j} a ) / max_{L_{j'}} b
```

> **Lo que entra es la SUMA de bajadas, no el mínimo.** Una configuración atascada tiene
> `a(S) = 0` y **no rompe nada**: sólo no contribuye. Por eso el método es inmune al problema
> que la medición del endgame había encontrado.

Y es exactamente la técnica de la literatura de enumeración de grafos regulares —la misma
familia cuyo **LLT no transportaba** (`R1_LLT_no_transporta`)—. La diferencia: **un switching es
combinatorio, no probabilístico**, así que no le importa que el grafo esté fijo y sea
adversarial. **Eso es lo que sí transporta.**

## 3. Medido: la escalera completa, exhaustiva — `m = 16`, `y = 6`

```
 φ     |L_φ|   prom baja   max sube   prom sube
 0        18      0,000         60      59,00
 2      1109      0,328         56      42,13     ← el cuello
 4      2233     11,050         52      28,66
 6      2141     23,737         43      18,86
 8      1571     32,923         26       9,41
10       666     43,544         18       4,49
12       266     49,692          2       0,41
14         4     59,500          0       0,00
```

- **(S-1) la identidad cierra exacta**: `Σ baja = Σ sube = 170037` ✓ (son las aristas del mismo
  grafo; el control es que el enumerador no invente ni pierda).
- **(S-2) control de verdad**: `N_y = |L_0| = 18`, `N_y/C(m,y) = 2,25·10⁻³` contra el CLT local
  `p_eq = 3,78·10⁻³` — razón `0,59`, o sea el CLT acierta a un factor `1,7` ✓.
- **★ El dato que importa**: desde `φ = 2` el promedio de bajadas es **`0,328`** — o sea que **la
  mayoría de los `φ=2` NO tiene ninguna bajada** (es la medición de las trampas, ahora vista
  desde el conteo). Y sin embargo `0,328 > 0` es **todo lo que un switching necesita**: la suma
  sobre `L_2` da `364` aristas hacia abajo, y de ahí sale una cota para `|L_0|`.

## 4. ⚠ Y una corrección a mi propia lectura, a mitad de camino

Leí la tabla como una **escalera de paso 2** y multipliqué ratios `prom_baja(L_j)/max_sube(L_{j−2})`
nivel por nivel. **Está mal**: `baja` y `sube` cuentan vecinos con `φ` menor o mayor **en
cualquier cantidad**, y un `1`-swap **salta varios niveles** (reemplazar un vértice cambia
muchos grados a la vez). El síntoma que lo delata está en la propia tabla:
`|L_2|·0,328 = 364` pero `|L_0|·59 = 1062` — **no coinciden**, porque las `1062` subidas desde
`L_0` aterrizan en varios niveles, no sólo en `L_2`.

⟹ **lo que hay que medir es la MATRIZ de transiciones entre niveles**, no dos columnas
agregadas. Con `E(j → j')` = número de aristas de `L_j` a `L_j'`, la cota es

```
|L_0|  ≥  E(j → 0) / max_{S' ∈ L_0} #{subidas de S' a L_j}      para el j que optimice
```

y hay libertad para elegir `j` (no hay que bajar de a dos). **Eso es lo siguiente a medir, y es
barato**: el mismo enumerador, guardando `(φ_origen, φ_destino)` en vez de sólo el signo.

> ✅ **MEDIDO el mismo día — `R1_switch_matriz_2026-08-17.md`.** La escalera óptima es de **UN
> paso** en 13/13 celdas exhaustivas, la pérdida por salto es `0,64–0,86` **plana en `y`**, y la
> trampa resulta ser **exclusivamente el peldaño `φ=2`** (`frac sin bajada` = `0` para `j ≥ 6`),
> que el camino óptimo **saltea** (`φ=6 → 0` directo). El precio del método es
> `ln2/ln(m/y) → 0`. ⟹ **§5 de esta nota queda superada: leerla junto con esa.**

## 5. Lo que ya se puede decir, y lo que no

```
se puede    el endgame no obstruye una cota inferior: las trampas tienen a(S)=0 y el
            switching usa la SUMA. Y el promedio de bajadas desde phi=2 es 0,328 > 0.
se puede    los switchings son combinatorios ⟹ transportan al grafo FIJO y adversarial,
            que es exactamente donde el LLT no transportaba.
NO se puede afirmar que la cadena de switchings CIERRE: mi cuenta por niveles estaba mal
            (los moves saltan niveles) y la buena pide la matriz de transiciones.
NO se puede ignorar el riesgo real: si la pérdida por paso es un factor constante y hay
            Θ(y²) pasos, el producto mata la cota. La libertad de elegir el salto `j → 0`
            en UN paso es lo que puede evitarlo, y es justo lo que hay que medir.
```

⚠ **El riesgo, dicho con precisión**: `φ` va de `0` a `~y²/4`, así que una escalera de paso 2
tiene `Θ(y²)` peldaños; con una pérdida constante por peldaño el producto es
`exp(−Θ(y²))`, y el blanco es `p_eq ≈ y^{−y/2} = exp(−Θ(y log y))`. **`y²` contra `y log y`: la
escalera fina PIERDE.** ⟹ el switching tiene que hacerse en **pocos saltos grandes**, no en
muchos pasos chicos — y por eso la matriz de transiciones (que dice qué saltos están
disponibles) es la medición que decide.

> ⚠⚠ **RESUELTO, y el riesgo NO se materializa** (`R1_switch_matriz_2026-08-17.md`): el salto
> grande **está disponible** y la escalera óptima es de **un solo paso**, así que no hay
> `Θ(y²)` peldaños que multiplicar. El precio real del método es
> **`fracción del exponente consumida ≈ ln2/ln(m/y)`** —el `ln2` es el bit por vértice del
> patrón prescrito del último paso, medido a `4 %` sobre 8 configs— que **tiende a `0`** en la
> banda. **Este párrafo queda como el enunciado del riesgo, no como su veredicto.**

## 6. Código

```
codigo/R1_switchings.py   la escalera exhaustiva, con (S-1)…(S-4). ⚠ agrega la matriz de
                          transiciones (φ_origen, φ_destino) para la medición de §4.
```
