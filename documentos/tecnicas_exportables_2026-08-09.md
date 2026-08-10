# Lo que (RAM) deja como herramienta — y la única frontera que resultó ser un parámetro libre

**2026-08-09.** Pedido de Ariel: *«lo que me interesa son las técnicas que salen de este
(RAM), que se puedan usar para ir más allá»*. Este documento no defiende la ventana `δ`:
inventaria las **herramientas con vida propia**, y responde la pregunta de escala —
cuáles sobreviven al pasar de `y = Θ(log m)` a `y = ω(log m)`, que es literalmente #82.

Base: tres auditorías adversariales del memo de compresión (dinámica / Halász / KSSS),
hechas contra los textos, no contra el README. Etiquetas: **Probado / Medido / Cuenta /
Programa / Abierto**.

---

## Parte I — Las siete herramientas exportables

### T1. Cocientes en vez de absolutos: pro-concentración por switching — **la más valiosa**

**El problema genérico**: probar que existe una estructura *exactamente* balanceada
equivale a acotar **por abajo** una probabilidad puntual `P(vector = 0)`. La literatura
casi no tiene herramientas en esa dirección: Littlewood–Offord, Halász, RLCD,
Rudelson–Vershynin, KSSS acotan `sup_x P(X = x)` **por arriba** (registrado en
`nota_structural` §5.1: *«Bound type: sup vs inf; dispersion vs concentration»*, y en
`candidato1` §3: *«pro-concentración vectorial multivariada: prácticamente ausente»*).

**La salida de (RAM)**: no estimar el absoluto. Estimar el **cociente** de dos conteos
ligados por una modificación local, donde el switching da una **identidad exacta** y lo
único que queda por acotar es una desviación — o sea, una cota **superior**, donde sí
hay herramientas. Textual (`M2_ventana1_a_0` §2): *«cocientes ≪ absolutos: un cociente
bajo modificación local es exactamente lo que la técnica de switching controla; T1 pide
el absoluto, esto no»*. Y la ejecución (R1, `R1_switching_TD` §1): el switching de
gemelos-sobre-core **factoriza sin residuo** porque las dos identidades corren sobre el
mismo conjunto de pares `(F,π)`.

Bonus estructural (`ensamblaje` §2): en el cociente, numerador y denominador comparten
las modulaciones coherentes (paridad, "malas") ⟹ entran como `(1±2Σσ)^{±1}` y cancelan.
**El cociente es más robusto que cualquiera de los dos conteos.** Eso es una tesis
metodológica exportable, no un truco local.

> **Dónde más se usa**: cualquier existencia de objeto exactamente balanceado —
> subhipergrafos regulares, particiones de suma cero, factores/diseños, variantes de
> Erdős–Ginzburg–Ziv. Ancestro: switching de McKay (enumeración con grados prescriptos,
> Liebenau–Wormald). **Lo nuevo**: la factorización sin residuo + la cancelación en el
> cociente como sustituto de la pro-concentración vectorial que no existe.

### T2. El umbral de granularidad — **teorema propio, y ver Parte II**

`#1-swaps ≈ y²·m^{1−c}` con umbral en `c = 1` (**Probado + medido**, error ≤7 %).
Su valor como herramienta no es la fórmula: es que **explica cuatro negativos del
proyecto con una sola cuenta** (greedy/absorción en (EQ); testigos genéricos; A2 inútil
en hosts densos; "el testigo borra media vecindad") y convierte "no hay estructura que
seguir" en un número. Es un **criterio general de disponibilidad de métodos
constructivos**: dada una escala, decí si el local search puede existir.

### T3. Fourier en el slice: Lema W1 + identidad En-K

- **W1** (`R2_w1_slice`): sumas de caracteres bajo muestreo **hipergeométrico**
  (Krawtchouk + Cauchy, dos regímenes, constantes explícitas, 0/560), más las versiones
  `q > 2` con el parámetro `ĝ_k` (Fourier del histograma).
- **En-K** (`molienda` §1, exacta 0 fallas): `Σ_{|J|=w} S_J² = Σ_{v,v'} K_w(D(v,v'))` —
  la energía de Fourier de orden `w` **es** un funcional de la distribución de
  distancias entre filas.

**Por qué importa**: el toolkit estándar de anticoncentración/CLT local supone
coordenadas independientes. Acá la aleatoriedad es un **subconjunto uniforme de tamaño
fijo de un host determinístico** — slice, coordenadas dependientes. Que el proyecto haya
tenido que **probar de cero el caso escalar `w=1`** es la prueba de que no era citable.
Queda un kit reusable para *cualquier* conteo de patrones en subconjuntos de tamaño fijo.

### T4. Lema R1: la degeneración de retículo resuelta por álgebra lineal, no importada

`a ↦ M_a = D_aA + AD_a` es **F₂-lineal**, `rank(M_a)` es norma de grupo, **núcleo =
`{0,𝟙}` = la paridad**, y `|sesgo| ≤ 2^{−rank/2}` (Weyl, verificado exacto). Es decir: el
teorema inverso que el problema pedía ("¿qué formas lineales sobre la secuencia de grados
pueden degenerar?") se obtuvo por **álgebra lineal sobre F₂** en lugar de por
combinatoria aditiva. Con él, la jerarquía **(H_w)** (`wt(A·x)` para `x` ralo) es
**teoría de códigos**: sesgo = peso del síndrome, XOR-gemelos = columnas repetidas,
fallas = distancia mínima del código del host.

### T5. Eliminación de hipótesis por dicotomía graduada — **el método más transferible**

El patrón: en vez de probar la hipótesis `H` (cuasialeatoriedad), probar
**"`H` falla ⟹ estructura ⟹ conclusión por otra vía"**, y después **graduar** `H` por
escalas de modo que la falla *en cada escala* active la otra rama con el peso justo.
Ejecutado dos veces: (H̄-final) disuelta por la dicotomía DIC/GNNW, y el layer-cake
reescrito con **perfil graduado** (`Hcola_layercake` §3bis: tres líneas sustituyen la
hipótesis, porque `C_cake(t) + (c/2)log₂(1/t) ≥ c+4γ` **por construcción**).

> Resultado neto: un teorema condicional pasó a incondicional sin probar la hipótesis.
> Aplicable a cualquier resultado que hoy dependa de una hipótesis de cuasialeatoriedad.

### T6. Uso **local** de un lema global de Ramsey

El Lema 11 de GNNW se usa como herramienta local sobre un candidato `(B,Z)` cuya
**densidad está certificada** (`½+t/2` por fila) — un régimen que el teorema global no
puede asumir y por el que paga su constante (`K(0.625) = 0.5448` vs su `0.5192`). Truco
citable en sí mismo: *cuando podés certificar densidad local, el lema de books rinde más
que el teorema que lo contiene*.

### T7. Lema C1-E: cuasialeatoriedad de nivel 2 contra el espectro, en una línea

⚠ **CORREGIDO (2026-08-09)**: la versión que circulaba acá —`16B̂²/m² − 1/m ≤ μ₂ ≤
4B̂_spec/m` con `B̂_spec = ‖A−p𝟙ᵀ‖²/m`— **es falsa** (mezcla el enunciado de C1-E, que
va con `‖A−½J‖²_op/m`, con el parámetro de S1; medido: falla a `q ≤ 0.3`,
`integracion_constantes` §4.1 criterio Q4). El enunciado vigente es el **centrado**:
`(B̂_σ²/m − 1)/(m−1) ≤ μ₂^c ≤ (B̂_σ−1)/(m−1)` con
`B̂_σ = ‖P^{−1/2}(A−p𝟙ᵀ)‖²_op/m ∈ [3.87,4.37]` density-free (**Probado**, verificado
0 fallas hoy), más `tr(SSᵀ) = m²` ⟹ masa `F` a escala `t` fuerza **`≤ 1/(Ft²) = O(1)`
direcciones espectrales**. Es un sustituto barato de regularidad débil: "o el perfil de
orden 2 es cuasialeatorio, o hay `O(1)` direcciones coherentes", con constantes y sin
Szemerédi. Y por En-K (T3) **toda** la demanda de energía en todos los pesos colapsa a
ese único objeto.

---

## Parte II — ★ La frontera dura, y por qué es un parámetro libre

### La cuenta

Las tres auditorías coinciden en una sola pared real: **el umbral `c = 1`** del
movimiento local. Todo lo demás son constantes. Pero el umbral está probado y medido
**sólo para `k = 1`**, y la granularidad es un parámetro libre.

**`k`-swap**: intercambiar `T_out ⊂ S` (`|T_out| = k`) por `T_in` fuera, de modo que el
vector de grados sobre `S∖T_out` quede intacto salvo en `≤1` coordenada. La contribución
de un `k`-set al grado de `w` es `|T ∩ N(w)| ~ Bin(k,½)`, así que

```
p_k = P(Bin(k,½) = Bin'(k,½)) = C(2k,k)/4^k ≈ 1/√(πk)
#k-swaps ≈ C(y,k)·C(m−y,k)·[ p_k^{y−k} + (y−k)·q_k·p_k^{y−k−1} ] ,  q_k = 2C(2k,k−1)/4^k
        ≈ m^{k − c·log₂(1/p_k)}          (y = c·log₂m)
```

> **UMBRAL MÓVIL.** `c_k = k / log₂(1/p_k) ≈ 2k / log₂(πk) → ∞`.
>
> | k | 1 | 2 | 3 | 4 | 5 | 6 | 8 |
> |---|---|---|---|---|---|---|---|
> | `c_k` | **1.000** | 1.413 | 1.788 | 2.138 | 2.472 | 2.793 | 3.407 |
>
> `k=1` reproduce **exacto** el teorema ya probado. La barrera `y = log₂m` **no es del
> problema: es de la granularidad del movimiento.**

### Medido, con criterio prefijado (`codigo/medir_kswaps.py`)

**K1 CUMPLE** — la ley de conteo acierta en **45/45 puntos**, `obs/pred ∈ [0.65, 1.38]`
(criterio: `[0.4, 2.5]`), para `k = 1,2,3`, en minimizadores certificados (`m = 32, 40`)
y en `G(m,½)` (`m = 32, 40, 64`). **K2 CUMPLE** — a `m=40, y=10` (`c = 1.88`, donde los
1-swaps agonizan con 5.8 por conjunto): 2-swaps **109**, 3-swaps **1435**. La
disponibilidad crece con `k` exactamente como predice la ley.

⚠ Falla de diseño registrada (sexta vez que la barra mal puesta produce un falso
negativo): el test dinámico K3 de la primera corrida muestreaba 4000 candidatos por paso
para todo `k` — enumeración completa para `k=1` (300 movimientos), 0.8 % del espacio para
`k=3` (487.000). Medía el muestreo, no el mecanismo. Relanzado con presupuesto justo
(`medir_kswaps_dinamica.py`).

**K3′ (dinámica, presupuesto justo): CUMPLE PARCIALMENTE — y la parte que falla tiene
mecanismo identificado.** En la escala dura (`y = 12`, `c = 2.25–2.40`), `k=2` gana a
`k=1` en los cuatro hosts: **60.0 % vs 0.0 %** (cert `m=40`), 33.3 % vs 26.7 % (`G(40,½)`),
13.3 % vs 0.0 % (`G(32,½)`), 6.7 % vs 6.7 % (cert `m=32`). En `y = 10` (`c = 1.88–2.00`)
`k=2` clava **93–100 %** en los cuatro. Pero `k = 3, 4` **colapsan a 0 %** en `y = 12`,
y el modo de falla lo explica: pasa de `tope` (deambular en plateau, típico de `k=1`) a
**`atascado` 15/15** — el greedy **no encuentra** la bajada, no es que no exista. Cobertura
del presupuesto de 6000 candidatos sobre el espacio `C(y,k)·C(m−y,k)`: **24 % para `k=2`,
0.8 % para `k=3`, 0.06 % para `k=4`**. O sea: el test mide **buscabilidad**, no
disponibilidad — y la disponibilidad es lo que la teoría afirma y lo que K1 ya confirmó
45/45. Para la prueba sólo hace falta que la bajada **exista** (el flujo es un argumento
de conteo, no un algoritmo).

⚠ Corrección de comparabilidad, importante: esta dinámica usa **intercambios `k`-a-`k`
arbitrarios**, no `k`-swaps de granularidad 1. Por eso su `k=1` da 40–93 % donde el
`medir_steering` original (que enumeraba **sólo** granularidad 1) daba 0–4 % a la misma
`c`. Las cifras no son comparables entre scripts — pero la diferencia es, ella misma, una
**segunda confirmación independiente de la tesis**: ampliar la clase de movimiento (sin
tocar `k`) ya corre el umbral. La barrera es de la clase de movimientos, no del problema.
**El test correcto pendiente** (barato, es el objeto teórico): greedy sobre `k`-swaps de
granularidad 1 **enumerados** (`contar_kswaps` ya los enumera: 109 para `k=2` y 1435 para
`k=3` a `m=40, y=10`), en vez de intercambios muestreados.

### Precisión obligatoria (dos correcciones a la versión ingenua)

1. **Los `k` recién llegados no heredan grado.** El `k`-swap preserva los `y−k` grados
   intactos pero **resetea `k` coordenadas**: para que el movimiento sea *útil* (baje `Φ`)
   los `k` nuevos deben caer en el grado objetivo, lo que cuesta `≈ y^{−k/2}` por CLT
   local. Es **polilog** (`y = c log m`), no una potencia de `m`: **el umbral `c_k`
   sobrevive intacto**. (Para `k=1` la restricción no existe: el recién llegado hereda
   `deg(u)±1` — por eso `k=1` es el caso limpio.)
2. **El álgebra no cambia.** Granularidad 1 ⟹ el vector de grados se mueve `±(e_w+e_slot)`
   ⟹ mismo subretículo de suma par, misma paridad, mismo Lema M1-P. Toda la teoría de
   retículo (T4) se hereda sin tocar.

### Qué sobrevive y qué no al pasar a `y = ω(log m)`

| pieza | ¿sobrevive? | por qué |
|---|---|---|
| T1 cocientes / switching | **sí** | la identidad de R1 no usa la escala |
| T3 W1 / En-K / Krawtchouk | **sí** | `w ≪ √m` es la única condición; `y = polylog` la cumple |
| T4 R1 / (H_w) / paridad | **sí** | álgebra F₂, libre de escala |
| T5 dicotomía graduada | **sí** | es un patrón de prueba |
| T7 C1-E | **sí** | espectral, libre de escala |
| Umbral de movimientos | **sí, con `k = ω(1)`** | Parte II — la cuenta de arriba |
| Clausura (Lemas P/E, `c* < 1/log₂3`) | **hay que re-derivar** | el peso por testigo `(1−x)^{y}` muere con `x` constante; el `k`-análogo (testigo = `k`-set, `m^k` opciones) es **la misma cuenta** que el `k`-swap: se conjetura `c*_k ≈ 0.63·c_k` — **Programa** |
| Rama estructural vía **GNNW** | **NO — topa en `2log₂n`** | concluye por `hom = max(ω,α)`; ninguna ruta Ramsey pasa de `2log₂n` (Erdős 1947) |
| Rama estructural vía **A1/A2** | **sí** | clases de gemelos ⟹ `F ≥ τ`; `τ` puede ser polinomial. **A esta escala la dicotomía debe re-armarse sobre A1/A2, no sobre books** |

### La escalera concreta

Con `c*_k ≈ 0.63·c_k` (la conjetura de arriba), el techo alcanzable por granularidad:

```
k:        1      2      3      4      6      8        k → ∞
techo:  0.63   0.89   1.13   1.35   1.76   2.15   →  ∞  (como k/log k)
                                            ↑
                              primer k que supera 2·log₂n = el techo
                              de TODA la ruta Ramsey (Erdős 1947)
```

Dos lecturas, y las dos son el objetivo del proyecto:

- **`k ≈ 8` sería el primer mecanismo capaz de superar `2log₂n`** — el techo de todo
  argumento que pase por `max(ω,α)`. Hoy ningún método conocido puede.
- **`k = ω(1)`, creciendo arbitrariamente lento (p.ej. `k = log log m`), da
  `f(n)/log n → ∞` = #82.** No hace falta `k` grande: hace falta `k` **no acotado**.

Esto reencuadra #82 con una frase: *no es "encontrar un mecanismo nuevo", es "hacer que
la maquinaria de (RAM) tolere granularidad creciente"*. Y el precio está identificado y
es finito: re-derivar la clausura para `k`-testigos, y reemplazar la rama de books por
A1/A2 en el lado estructural.

---

## Parte III — Lo que las auditorías descartaron (para no volver)

- **"Matar la dinámica"**: la trayectoria (steering, b-matching, Gale–Ryser) **ya está
  muerta** desde `RAM_switching_flow` §1 — el README la sigue vendiendo viva, y eso
  produjo la tesis. Pero el **grafo de swaps** no es andamiaje: el conteo de swaps *tiene
  primer momento* (es suma sobre pares) y "¿es `S` regular?" **no lo tiene**. Y el CLT
  local directo **es falso host-free** (unión-de-cliques: `P(Φ ≤ Ky) = m^{−Θ(y)}`).
  ⚠ Además probaría demasiado: con `(*)` daría `f = Ω(n^{2/3−o(1))}` de un saque.
- **Halász para C1**: C1 se cerró hoy por holgura `m^{½}` + En-K + C1-E, sin
  anticoncentración. Los pesos `m^{−w_J}` no son "un Halász disfrazado": son
  `C(m,w)/m^w ≤ 1/w!`, contabilidad. Lo que sí cumple el rol de la función característica
  es **W1/En-K**, hecho a mano y exacto.
- **KSSS/RLCD a escala log**: bloqueado por cuatro razones independientes, dos de ellas
  **empeoran** con la escala log — (i) su Thm 1.5 pide `|U|` **lineal**; (ii) hay `m^c`
  frecuencias y la unión "queda exactamente en el borde". La escala log no abarata: encarece.
  Lo que el crítico llama atajo es **el plano del edificio ya construido**.

**Un pendiente real que dejaron las auditorías** (barato, y no hecho):
medir **casi-núcleos** — `cᵀA` con pocas entradas no nulas mod `q` sin ser 0, o sea
degeneración *aproximada*, que es lo que un RLCD detecta de verdad
(`nota_latice_degeneracion`, "Refinamiento pendiente"). Es la única medición nueva con
valor que salió de las tres pasadas.

---

## Estado

```
T1–T7 inventariadas, con ancestro y alcance          hecho
Umbral móvil c_k = k/log₂(1/p_k)                     CUENTA (k=1 = teorema probado)
Ley de conteo de k-swaps                             MEDIDA  45/45, K1+K2 CUMPLEN
K3' dinámica con presupuesto justo                   PARCIAL k=2 ≫ k=1 en la escala dura
                                                     (60% vs 0%); k≥3 confundido por
                                                     cobertura (0.8%/0.06%) — buscabilidad,
                                                     no disponibilidad
Greedy sobre k-swaps gran-1 ENUMERADOS               PENDIENTE — el test correcto, barato
Clausura para k-testigos (c*_k ≈ 0.63·c_k)           PROGRAMA — la pieza a re-derivar
Rama estructural a escala ω(log) vía A1/A2           PROGRAMA — books no sirve arriba de 2log₂n
```

**La foto**: (RAM) deja siete herramientas con vida propia, y la barrera que el proyecto
leyó durante un año como "los métodos constructivos son imposibles arriba de `log₂m`"
resultó ser una propiedad del **movimiento de granularidad 1**, no del problema. La
cuenta que la levanta es de tres líneas, reproduce el teorema probado en `k=1`, y su ley
de conteo ya está medida sin una sola falla.
