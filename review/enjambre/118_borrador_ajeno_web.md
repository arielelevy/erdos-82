# 118 · Cotejo de N1 y N2 con el borrador público ajeno

24/12/2026. Autor: frente 118 (`claude-opus-5-6`). Compara enunciados. **No revisa si las pruebas ajenas son correctas.**

## Resultado

| Nuestro | Ajeno | Comparación |
|---|---|---|
| **N2** | Teorema 1.3, segunda parte (`thm:sqrt_n`, ec. `eq:thm2_main`) | **El ajeno es más fuerte:** mismo modelo, orden y tipo de falla, y además constante explícita. Implica N2 |
| **N1** | Teorema 1.2, parte (2) (`thm:hyp41_43`, ec. `eq:thm1_master_cor`) | **El ajeno es más fuerte** en rango, ventana y cota. Implica N1, con una salvedad sobre el umbral `y₀` |

El informe 10 tiene razón en lo que dice de los dos. «Más fuerte» se refiere a lo que se enuncia; el borrador se
presenta como preprint de trabajo, abierto a correcciones.

## Qué se leyó y cómo

- **Fuente:** F. Charroin, repositorio público `levy-regular-induced-subgraphs`, archivo `paper/main.tex`:
  `https://raw.githubusercontent.com/FrancoisCharroin/levy-regular-induced-subgraphs/main/paper/main.tex`.
- **Versión:** rama `main`. La página de commits muestra dos: `7849104` (13/12/2026, v0.1) y `db5beb6` (16/12/2026,
  retoques en las secciones 2 y 3). Lo leído es, entonces, `db5beb6`, salvo un cambio posterior a esa consulta.
- **Método, con su límite:** este frente no tiene lectura web directa. La página la abrió el lector web del entorno, que
  técnicamente es un agente auxiliar (el mismo desvío que declaró el 10). El lector recibió el texto del archivo y
  devolvió **fragmentos literales de hasta 125 caracteres**. Yo no vi el archivo entero. Lo que va entre comillas o en
  bloque es literal según el lector; el resto es paráfrasis.
- **Numeración:** definición y teoremas comparten contador. `def:gtype` es la Definición 1.1, y siguen los Teoremas 1.2,
  1.3 y 1.4. Coincide con el README y con el informe 10.

## Enunciados ajenos

**Modelo** (`def:gtype`):
- «Fix $0 < p_0 < 1/2$»
- «symmetric kernel $W : [0,1]^2 \to [p_0, 1-p_0]$ that is Lipschitz with least constant $L > 0$»
- «meaning $|W(x,y)-W(x',y')| \le L(|x-x'|+|y-y'|)$ for all $x,y,x',y' \in [0,1]$»
- Tipos independientes y uniformes en `[0,1]`; aristas independientes dados los tipos (paráfrasis).

**Teorema 1.2(2), correlación:**
- Encabezado del teorema: «condition on any realization of types $x$», «with $w = O(y^{-1/2})$ as $y \to \infty$».
- «Uniformly over all $S, S' \subseteq B$ with $|S|=|S'|=y$», con «$B = \{i \in [n] : x_i \in [c_0, c_0+w]\}$».
  Ese `c_0` es la posición de la ventana, no la constante `c₀` de N1.
- «overlap $\kappa := |S \cap S'| \in [2,\, \eta y]$ where $\eta := 0.25$».
- La cota, unida de tres fragmentos literales:

```latex
\frac{\Prob(A_S \cap A_{S'} \mid x)}{\Prob(A_S \mid x)\,\Prob(A_{S'} \mid x)}
\le \bigl(1 + o_y(1)\bigr)\exp\!\left(0.52\,\frac{\kappa^3}{y^2} + C_1(p_0)\frac{\kappa^2}{y^2}
+ C_2(p_0,L)\,\kappa^2 w^2\right)
```

- «$C_2(p_0,L) := \frac{3L^2}{v_0}$», «$C_1(p_0) := 3 + \frac{330}{v_0} + 1.2\,C_\Theta(p_0)$». `C_Θ(p₀)` es un supremo
  sobre `v ≥ v₀`, definido en la Proposición `prop:2d_poisson`; su finitud la doy por buena, no la verifiqué.
- No se enuncia tasa para `o_y(1)`, ni de qué depende, ni un umbral para `y`.

**Teorema 1.3, segunda parte, orden `√n`:**
- «Let $G \sim \Gtype$ satisfy Definition~\ref{def:gtype}.»
- «and for any $\delta > 0$ set $c_\delta(p_0, L) := \exp\!\bigl(\frac{1}{2}(1 + \phi^*(p_0,L) - \delta)\bigr)$.»
- «Partitioning $[0,1]$ into $J = \lfloor 1/w \rfloor = \Theta(n^{1/4})$ disjoint slices»
- «yields a constant $q_0 = q_0(p_0,L,\delta) > 0$ such that for all sufficiently large $n$,»

```latex
\Prob\bigl(F(G) < c_\delta(p_0, L)\sqrt{n}\bigr) \;\le\; \exp\bigl(-q_0\, n^{1/4}\bigr).
```

- `φ*(p₀,L)` es el máximo sobre `γ > 0` del mínimo, sobre `v ∈ [v₀,1/4]`, de
  `\ln\gamma - \tfrac{1}{2}\ln(2\pi v) - \frac{L^2\gamma^2}{8v}`. En la prueba, la ventana es `w := \gamma y^{-1/2}`.

## N2 contra el Teorema 1.3

| Punto | N2 | Ajeno | |
|---|---|---|---|
| Modelo | Definición 1.2 de la v2, `L > 0` | Definición 1.1, `L > 0` | igual |
| Orden | `c√n` | `c_δ√n` | igual |
| Falla | `≤ e^{−c'n^{1/4}}` | `≤ e^{−q₀n^{1/4}}` | igual |
| Dependencia | `c, c'` de `p₀, L` | `c_δ` de `p₀, L, δ`; `q₀` también | igual, fijado `δ` |
| Constante | sin calcular | explícita, para todo `δ > 0` | **ajeno más fuerte** |
| Rango de `n` | `n` grande | `n` grande | igual |

**Implicación (cuenta mía).** Con `δ = 1`, `c = c_1(p₀,L)` y `c' = q₀(p₀,L,1)`, pasar al complemento da N2 palabra por
palabra. N2 no devuelve el enunciado ajeno, porque no controla el valor de `c`.

**Los valores numéricos.** El borrador anuncia `2.23149` para `(p₀,L) = (0.25, 0.25)` y `1.57790` para `(0.25, 0.5)`.
Rehice la cuenta a mano con la fórmula de arriba. El máximo cae en `L²γ² = s₀ = 4v₀ ln(1/(4v₀))/(1−4v₀) = 0,86305`, y:
- con `δ → 0`, `c = 2,2880` para el primer caso;
- con `δ = 0,05`, `2,2880 · e^{−0,025} = 2,2315`, y al dividir por `√2`, `1,5779`.

Los dos valores coinciden con `δ = 0,05`, y el texto lo declara: «At $\delta = 0.05$, the certified constant
$c^*(p_0,L) := c_{0.05}(p_0,L)$ attains $c^*(0.25, 0.25) = 2.23149$». Si se citan esos números, no son el supremo
de `c_δ`.

## N1 contra el Teorema 1.2(2)

| Punto | N1 | Ajeno | |
|---|---|---|---|
| Tipos | todo perfil `x` | «any realization of types» | igual |
| Pares | todos los `S, S' ⊆ B` de tamaño `y` | uniforme sobre todos | igual |
| Rango | `2 ≤ κ ≤ c₀y`, `c₀ ≤ 1/32` sin calcular | `2 ≤ κ ≤ y/4` | **ajeno más fuerte** |
| Ventana | `w = ωy^{−1/2}`, con `ω² ≤ v₀/(8L²)` | `w = O(y^{−1/2})` | **ajeno más general** |
| Factor delante | `K₀(p₀)` | `1 + o_y(1)` | **ajeno más fuerte** |
| Exponente | `C₀(p₀)κ²/y`, sin calcular | tres términos, con fórmula | **ajeno más fino** |
| Umbral | `y₀(p₀,L)` | no lo enuncia | **N1 más preciso** |

**Implicación (cuenta mía).** Sean `κ ≤ y/4` y `w² = ω²/y`, con `ω² ≤ v₀/(8L²)`. Entonces:
- `0,52κ³/y² ≤ 0,13·κ²/y`;
- `C₁κ²/y² ≤ C₁/16`;
- `C₂κ²w² = (3L²ω²/v₀)·κ²/y ≤ (3/8)·κ²/y`.

Cuando el `o_y(1)` es a lo sumo 1, el cociente queda acotado por `2e^{C₁(p₀)/16} · e^{0,505κ²/y}`. Es N1 con
`C₀ = 0,505`, `K₀ = 2e^{C₁/16}` y cualquier `c₀ ≤ 1/32`. Las constantes dependen sólo de `p₀`, como pide N1.

**Salvedad.** N1 pide que el umbral dependa sólo de `(p₀,L)`. El enunciado ajeno no dice de qué depende su `o_y(1)`. Si es
uniforme en `W` y `x` para `p₀, L, ω` fijos, la implicación es completa; si no, da N1 con un umbral menos uniforme. El
lector vio en la prueba, para los grados centrales, un error `O_{p_0}(Lw + y^{-1}\sqrt{\log y})`. Es compatible con la
lectura uniforme, pero no lo seguí hasta el final.

**No vale la recíproca:** N1 no llega a `y/4`, no da el factor `1+o(1)` y fija el ancho de la ventana.

## Efecto sobre la v3

- La sección «Priority» de `v3_propuesta.tex` describe bien lo leído: rango `0.25y`, constante explícita, falla
  `e^{−Ω(n^{1/4})}` y `Θ(n^{1/4})` ventanas.
- Esa sección cede la prioridad del orden `√n`. **La forma de la Proposición N1 tampoco es nueva frente al borrador**, y
  conviene que el texto lo diga donde la enuncia. Lo propio es el camino de prueba, por una copia, y que el umbral y las
  dependencias quedan escritos.
- La v3 cita el commit `78491047`. El lector comparó su introducción con la de `main`, leyendo y sin `diff`: **los dos
  enunciados son los mismos**. La única diferencia que vio está en el Teorema 1.2(1): el umbral pasó de
  «$y_0(p_0) \in \{4,5,6\}$» a «$\bigl\lceil 3 + \frac{2}{3 p_0(2 - p_0)} \bigr\rceil$». La cita de la v3 sirve como está.

## Qué queda probado

- Los dos enunciados ajenos existen, con los cuantificadores citados, en `paper/main.tex` de `main` y de `78491047`.
- Como enunciados, el Teorema 1.3 ajeno implica N2, y el 1.2(2) implica N1 salvo por la uniformidad del umbral.

## Qué no

- Que las pruebas ajenas sean correctas.
- De qué depende el `o_y(1)` del Teorema 1.2(2): el enunciado no lo dice.
- Que las pruebas de los dos commits coincidan: sólo se comparó la introducción.

## Primer paso que falta

Leer el `o_y(1)` del Teorema 1.2(2) en su prueba y decidir si es uniforme para `p₀, L` fijos.

## Siguiente paso concreto

Agregar en la v3, donde se enuncia la correlación (`prop:cor`, que es N1), que el borrador ya anuncia una cota de esa
forma hasta `κ ≤ y/4` (Teorema 1.2(2)), y citar el Teorema 1.3 para el orden `√n`.

ESTADO: PROBADO, los enunciados ajenos se citan de `paper/main.tex` (rama `main`, fragmentos literales vía lector web): el Teorema 1.3 es más fuerte que N2 y lo implica; el 1.2(2) es más fuerte que N1 y lo implica salvo por la uniformidad del umbral `y₀`, que no enuncia.
