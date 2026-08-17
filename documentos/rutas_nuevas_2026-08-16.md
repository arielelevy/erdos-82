# Rutas nuevas a #82 — brainstorm con todo lo que sabemos, y una recomendación

**2026-08-16, después de cerrar (RAM).** Objetivo del documento: **encontrar un mecanismo
que dé `f(n) = ω(log n)`**, no subir una constante. Filtro que aplica a todo lo de abajo:

> **Toda ruta cuyo certificado final sea `ω` o `α` está capeada en `2·log₂n`** (Erdős 1947).
> Si el último paso de la prueba dice "y entonces hay un clique o un independiente grande",
> la ruta no puede resolver #82 — no importa la constante.

Etiquetas: **Probado / Medido / Cuenta / Conjetura / Abierto**. Estado global:
`estado_2026-08-09.md`. Entrada de la línea cerrada: `PARA_EL_QUE_SIGA.md`.

---

## 1. ★ El reencuadre: **WLOG el grafo es C-Ramsey** — y eso es gratis

```
F(G) ≥ max(ω(G), α(G))                                  PROBADO (trivial: son regulares)
⟹ si hom(G) = ω(log n), YA ESTÁ                          no hay nada que probar
⟹ WLOG hom(G) ≤ C·log n   — o sea: G es C-Ramsey        HIPÓTESIS GRATIS
```

Es la misma dicotomía que usa (RAM), **leída al revés**, y ahí está todo:

```
(RAM) usó Ramsey como PISO     f ≥ g·log₂n + δ·log₂n     ⟹ capeada en 2·log₂n por construcción
lo que NO usamos: HIPÓTESIS    hom ≤ C·log n             ⟹ NO capea nada; es información
```

**La consecuencia es fuerte.** La clase que hay que atacar no es "todos los grafos": es la
clase **C-Ramsey**, sobre la que existe una teoría de estructura moderna que dice, en varias
métricas distintas, que **esos grafos son cuasialeatorios**. Y nosotros ya tenemos construida
la máquina que convierte pseudoaleatoriedad de host en conteo de conjuntos regulares (la
identidad de Parseval para trazas, el χ² por celdas, `B_spec`).

> **La tesis del documento:** el aparato de (RAM) es el correcto y lo que estuvo mal es la
> **hipótesis que le dimos de comer**. Le dimos "el host tiene un perfil" y le sacamos un
> `+δ` sobre el piso de Ramsey. La hipótesis disponible y gratis es **`hom ≤ C log n`**, que
> es mucho más fuerte, y con ella el objetivo natural del mismo aparato no es `+δ` sino
> **`n^{Ω(1)}`**.

⚠ **Lo que hay que verificar antes de apoyarse en esto**: los enunciados exactos de la
teoría de grafos C-Ramsey (Erdős–Szemerédi sobre densidades; Prömel–Rödl; Bukh–Sudakov y
Kwan–Sudakov sobre grados distintos y estadísticas de subgrafos inducidos; KSSS sobre
anticoncentración). Acá se usan como **familia de herramientas disponible**, no como
enunciados citados: cada uno hay que leerlo antes de usarlo. ⚠ Y Prömel–Rödl **ya está
enterrado** para la ruta "universalidad ⟹ cota" (`c₂ ≤ c₁`): eso no se reabre; lo que se
propone es usar la clase C-Ramsey como **fuente de pseudoaleatoriedad**, que es otro uso.

## 2. Lo que se gana con el reencuadre: el objetivo pasa de `log` a polinomial

```
G(n,½): mayor regular inducido = n^{2/3+o(1)}            KSW — el host aleatorio es AMIGO
spread ≤ 1: F = ⌊m/2⌋ exacto hasta m=28                  MEDIDO propio, certificado
BOOT′: la serie F/m^{2/3} no decae (1,25–1,53)           MEDIDO propio
testigos máximos GENÉRICOS (d_reg ≈ d·|S|/m)             MEDIDO propio
cota superior conocida: 2,3316·√n                        Dyson–McKay
```

⟹ **Nadie conoce una construcción con `F` cerca de `log n`.** La mejor cota superior es
`√n`, y la verdad probablemente sea `Θ(√n)`. El "enemigo" del problema es **hipotético**: no
hay que vencer una familia concreta, hay que cubrir todos los grafos. Y el único agarre
estructural gratis que existe sobre "todos los grafos" es exactamente el del §1.

⚠ **Y el enemigo hipotético tiene forma conocida**: perfil de grados heterogéneo (AKS usa
`p_i = 1/4 + i/(2n)` — grados esperados por factor 3; Dyson–McKay usa una logística). Un
grafo C-Ramsey **no puede tener un perfil arbitrario**, y ahí es donde la hipótesis del §1
tiene que pagar.

## 3. El cuello es UNO SOLO, y aparece cuatro veces

Todas las rutas no-Ramsey del repo aterrizan en la misma pieza:

> **(LLT): un CLT *local* para el vector de grados de un `y`-conjunto, en dimensión
> creciente, con constantes explícitas, sobre un host que sólo se supone pseudoaleatorio.**

```
(RAM)                    (P1-EQ) / (TRANS)         = (LLT) condicionada por el rebanado
paper type-based v2      Teorema condicional       = F ≥ n^{1/2−ε} bajo (LLT)+(COR)
T1-RLCD                  no-degeneración de retículo = inverse Littlewood–Offord
KSW en G(n,½)            el mismo LLT, pero GRATIS porque el host es puro
```

**No son cuatro rutas: es una, cuatro veces.** Y en el **host puro está resuelta**:

```
Ψ_q exacto en G(y,½)      r₃ → 1 a 6 decimales desde y=13; r₄ → 2 exacto (handshake)
P1-puro exacto k ≤ 8      T/ΣH no depende de m; tasa → 0,68 (cierra término a término)
```

⟹ **lo único que falta, en toda la familia, es la TRANSFERENCIA puro → pseudoaleatorio.**
Y la tecnología para exactamente eso existe y es de la misma clase de problema:
Kwan–Sauermann (Littlewood–Offord cuadrático), **KSSS (anticoncentración en grafos Ramsey —
literalmente el mismo setting que el §1)**, y McKay–Wormald / Liebenau–Wormald (enumeración
por secuencia de grados, que *es* un LLT para grados). La línea **(LLT)** ya estaba marcada
como "retomable, NO OLVIDAR" en `MAPA.md` §3; el §1 le da un motivo mucho más fuerte.

## 4. Las rutas, ordenadas por (payoff × probabilidad) / costo

### R1 ★★★ (LLT) sobre hosts C-Ramsey — *la recomendada*

| | |
|---|---|
| **entrega** | `n^{Ω(1)}` — no `+δ`. Resuelve #82 con margen enorme |
| **por qué no está capeada** | el certificado final es un conteo de conjuntos regulares, no un `ω`/`α` |
| **crux** | RLCD / inverse Littlewood–Offord para el vector de grados, en dimensión `y` creciente, bajo `hom ≤ C log n` |
| **lo que ya tenemos** | el aparato de trazas + `B_spec`; el LLT resuelto exacto en el host puro; el enunciado condicional ya escrito y enviado (v2) |
| **test decisivo y barato** | medir la **degeneración de retículo** del vector de grados en las familias extremales conocidas (AKS `p_i = ¼ + i/2n`, logística de D–M) contra `gnp`, a `y` en la franja operativa. Si el retículo degenera ahí, **(LLT) es falsa en la clase y muere toda la familia de rutas** — un negativo grande y publicable |
| **riesgo** | el que mató a (RAM): que la transferencia cueste exactamente lo que se gana |

### R2 ★★ Amplificación: ¿es `F` **super-multiplicativa** bajo la normalización?

`AKS Teor 1.2 + F(G) = F(Ḡ)` da una reducción de **tamaño lineal** a casi-regular y denso.
Si además se probara una versión **relativa** —no aditiva—

```
F(G) ≥ α·F(G')   con  |G'| ≥ c|G|,  α > 1     ⟹    f(n) ≥ n^{log α / log(1/c)}
```

o sea **polinomial desde una ganancia constante**. El repo ya dice *"una ganancia constante
se compone hasta `f(n) ≥ n^δ`"* (§ normalización libre) pero **nunca se atacó en forma
relativa**: los increments que enterramos (densidad, pivotes+increment) se enterraron como
**palanca de techo aditiva** (inclusión en GNNW), que es otra pregunta.

- **Test barato**: sobre los 108 minimizadores certificados, calcular la reducción y medir
  `F(G)/F(G')`. Si la razón es `> 1` sistemáticamente, hay señal; si es `≈ 1`, la ruta se
  cierra con un número.
- ⚠ **Sospecha honesta**: si valiera con `α > 1` uniforme daría `n^δ`, mucho más de lo que
  nadie probó ⟹ lo más probable es que exista un contraejemplo. El negativo igual sirve:
  dice **cuánto se pierde por ronda**, que es un número que no tenemos.

### R3 ★★ Motzkin–Straus **regularizado** — variacional, existencia gratis

La Rama 9 es *"la única que evade el Teorema 5.1: la condición KKT sobre el soporte **es** la
regularidad inducida, y la existencia sale de que el máximo se alcanza, no de un conteo"*.
Su límite registrado: da regulares **fraccionarios**. La idea nueva es **regularizar para
forzar uniformidad**:

```
maximizar  x^T A x − c‖x‖²   sobre el símplex
KKT en el soporte:  2(Ax)_v − 2c·x_v = μ
si x es uniforme sobre S:    (Ax)_v = deg_S(v)/|S|  ⟹  deg_S(v) = const  = REGULARIDAD
```

El parámetro `c` es exactamente la perilla que empuja el maximizador de "clique" (c = 0,
Motzkin–Straus clásico) hacia "soporte grande y uniforme". **Crux**: (i) integralidad /
uniformidad del maximizador, (ii) cota inferior del tamaño del soporte.
**Test barato**: resolver el QP regularizado (replicador o proyección de gradiente) sobre
los 108 certificados, barriendo `c`, y medir `|soporte|` y la no-uniformidad
`max x / min x` sobre el soporte contra el `F` exacto conocido. **Los certificados son la
verdad exacta: si el QP no reproduce `F` donde `F` es chico, el criterio está mal**, no el
grafo.

### R4 ★ `k`-swaps a escala `ω(log m)` — la puerta que ya estaba abierta

Es la única línea preexistente **no capeada**. Estado al 2026-08-16, con medición nueva de
hoy (`c4_kswaps_enumerados.py`, enumeración completa validada 108/108 par por par contra
fuerza bruta):

```
m=40, y=12, c=2,255   (predicción: primer k vivo = 5)
CONTROL k=1 greedy enumerado: éxito 0,0 %   ⟹ reproduce el 0–4 % de medir_steering ✓ CUMPLE
k                     1        2        3        4
frac. con bajada    52,2 %   98,9 %   100 %    100 %      ⟹ C4 (disponibilidad) CRECE ✓
swaps medios         1,86    20,3     276      4096
```

⚠ **Disponibilidad no es éxito**: a `k=1` el 52 % de los conjuntos tiene bajada inmediata y
el greedy termina igual en 0 %. La lectura que decide es el **greedy con `k`-swaps
enumerados** (K3: éxito ≥ 50 % en algún `k` enumerable), que está corriendo.
**Y el bloqueo estructural sigue en pie**: la rama por A1/A2 a escala `ω(log m)` paga `O(1)`
donde el boost necesita `Θ(log m)` (`kswaps_B2` §2) — el hueco de `log m`.
⚠ **17/08: ese mismo `kswaps_B2` §2 ES la corrida de C3, y falla** (`τ = O(1)`) — `R1_C3_ya_estaba_decidido_2026-08-17.md`.
**C3 es binario**
y sigue sin correr.

### R5 ★ La transición de heterogeneidad, convertida en enunciado

Ya tenemos la grilla `(m,h)` **certificada 108/108**. Nunca se leyó como **frontera**:
¿cuál es el `h*(m)` donde `F` cae de `Θ(m)` a la escala de Ramsey? Con eso se puede intentar
un enunciado del tipo `F ≥ φ(spread)`, que es la forma que ya tiene el **Lema A2**
(`F ≥ Ω(m/σ)`). Es lectura de datos que ya están, y da el mapa cuantitativo del único
parámetro que sabemos que gobierna el problema.
⚠ **La trampa a evitar**: los grados del host y los grados inducidos **no son el mismo
objeto** — tomar vértices de igual grado en `G` no regulariza `G[L]`.

### R6 — enterradas, y no se reabren

Cruce modular (`ρ ≈ 1`) · lift de Gallai · Fourier `L1` sobre `Z₄` · Weisfeiler–Leman ·
método del círculo, Chevalley–Warning y Fourier mod 4 (los tres mueren en **el factor
`x_v`**) · DRC · cancelación de signos · bancos para subir `δ*` · pivotes+increment como
palanca de techo · Prömel–Rödl como ruta de cota. Detalle y certificados:
`nota_structural_intractability_draft_v0.md`, `paper/RAM_esqueleto_2026-08-16.md` §4,
`PARA_EL_QUE_SIGA.md` §2.

## 5. Recomendación — una sola

> **R1, y su test primero.** Medir la degeneración de retículo (RLCD) del vector de grados
> en las familias extremales conocidas (AKS y la logística de Dyson–McKay) contra `gnp`, en
> la franja `y` operativa, con criterio de corte fijado **antes**.

Por qué ésta y no otra:

1. **es el cuello compartido** por (RAM), por el teorema condicional que ya enviamos, y por
   T1-RLCD — se paga una vez y cobra en tres lados;
2. **el payoff no está capeado**: `n^{Ω(1)}`, no `+δ`;
3. **el test puede refutar**, que es lo que buscamos en un primer movimiento: si el retículo
   degenera en la familia extremal, toda la familia de rutas cae y lo sabemos en un día;
4. **si pasa, la prueba tiene dueño**: KSSS / Kwan–Sauermann trabajan exactamente sobre
   grafos C-Ramsey, que por el §1 es **la clase entera del problema**.

**Lo que hay que fijar antes de medir** (regla del repo, y ya falló cuatro veces por no
hacerlo): la definición exacta de la RLCD que se mide, la franja de `y`, el host de control
que **debe** degenerar (para que el criterio no pase por vacuidad), y el umbral que separa
"degenera" de "no degenera" — todo escrito antes de correr nada.
