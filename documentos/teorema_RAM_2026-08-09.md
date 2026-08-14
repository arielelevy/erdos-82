# Teorema (RAM) — el enunciado completo, con todas las dependencias

**2026-08-09 (noche).** La redacción de cierre que el plan pedía "si M1+M2 cierran".
**v2 (misma noche, §0): la versión INCONDICIONAL** — (H̄-final) disuelta en la
dicotomía de sesgos (DIC/calco GNNW/perfil de capas, conjunta cumplida). La v1
condicional queda abajo (§1–§4) como registro y como fallback con ventana más ancha.
Etiquetas: **Teorema (arquitectura completa, molienda declarada) / dependencias
etiquetadas**.

## 0. ★ v2 — El enunciado INCONDICIONAL

> **Teorema (RAM) v2 [arquitectura completa; molienda declarada en §0.2].**
> Existen `δ ∈ (0.0192, ~0.03)` y `n₀` tales que
> ```
> f(n) ≥ (½+δ)·log₂ n − O(1)      para todo n ≥ n₀ .
> ```
> Primera cota inferior de `f` cuyo mecanismo no es Ramsey, y estrictamente por
> encima del piso heredado `(0.5192−o(1))·log₂n` (GNNW 2024).

**§0.1 La dicotomía que reemplaza a (H̄-final).** Para el host post-AKS (C-Ramsey,
casi-regular denso) y cada orden `j ≤ 2r` y escala de sesgo `t`:

- **Sesgos raros** (fracción `≤ m^{−C_cake(t)}`, `C_cake(t) = c(1−log₂(1/t)/2) + 4γ`):
  el layer-cake de H-cola corre con el perfil graduado (potencia `w* ≥ y/2`;
  `γ` chico al costo `w₃ = O(c/γ)` — layercake §3) ⟹ el Teorema Ψ y toda la cadena
  probabilística (M1 + M2-min vía (Q)/(TD)) dan `F ≥ y = (½+δ)log₂m`.
- **Sesgos abundantes** (fracción `> m^{−C_cake(t)}` en algún `(j,t)`): pivote de
  prefijo (`perfil_capas` §1) ⟹ `m^{1−C}` filas `(½+t/2)`-densas hacia un conjunto
  fijo ⟹ **Lema 11 de GNNW (local)** con densidad garantizada ⟹
  `hom ≥ (1−C/2)·K(½+t/2)·log₂m > (½+δ)log₂m` ⟹ `F ≥ hom`.
- **La conjunta cumple** (`perfil_capas` §5, criterio prefijado): `C_boost ≥ C_cake`
  para todo `t`, con `δ* = 0.025–0.030 > 0.0192`; binding `t = 0.63`.

**§0.15 El sentido preciso de "no-Ramsey" — escrito acá, no improvisado ante el
referee.** La objeción esperable: "la rama de sesgos grandes concluye vía
`hom = max(ω,α)` usando un lema de un paper de Ramsey — ¿en qué sentido el mecanismo
no es Ramsey?". La respuesta, en tres capas, de la más técnica a la más conceptual:

1. **El número.** "Heredada de Ramsey" significa: deducida de una cota superior de
   `R(k,k)` vía `F ≥ max(ω,α)`. La mejor herencia posible hoy es
   `(0.5192−o(1))·log₂n` (GNNW); este teorema da `(½+δ)·log₂n` con `δ > 0.0192` —
   **excede lo que toda la literatura de Ramsey implica**. El excedente tiene que
   salir de otro lado, y sale de la rama de conteo.
2. **La herramienta vs el teorema.** La rama estructural no usa el *teorema* de GNNW
   (que vale para todo grafo y da 0.5192): usa su **Lema 11, local, con densidad
   garantizada** `p > 0.567` — un régimen que el teorema global no puede asumir y por
   el cual paga su constante. Usar un lema local de un paper de Ramsey sobre una
   estructura que nosotros certificamos (masa de sesgo ⟹ candidato denso por fila) no
   es heredar la cota de Ramsey: es usar su caja de herramientas donde nuestra
   dicotomía la habilita.
3. **Dónde vive la dureza.** Los hosts duros de #82 — los minimizadores medidos — son
   espectralmente balanceados (`B̂_σ ≈ 3.9–4.4`, el valor Bai–Yin de una matriz de
   varianza 1 — antes se escribía `B̂_spec ≈ 1` en la normalización a `q = ½`, mismo
   objeto; los hosts estructurados pagan `26 / 60 / 101`; colas en el piso, indistinguibles de
   `G(m,½)` al decimal): caen en la **rama de conteo** (swaps, flujo, ventana-1,
   anticoncentración), donde ningún argumento tipo Ramsey aporta nada. La rama
   estructural cubre exactamente los hosts donde los mecanismos de Ramsey son fuertes
   *más allá de su peor caso* (anti-cuasialeatoriedad = books). La división del
   trabajo es el contenido: **el mecanismo nuevo trabaja donde Ramsey se atasca, y
   Ramsey trabaja donde el conteo necesita ayuda** — y ninguna de las dos ramas sola
   cubre todos los grafos.

Fraseo recomendado para el abstract: *"la primera cota inferior de `f` que supera a
la heredada de Ramsey; el excedente proviene de un mecanismo de conteo de subgrafos
regulares inducidos"* — factualmente blindado.

**§0.16 Vara paramétrica — sensibilidad a mejoras de `R(k,k)` (2026-08-09, pedido
de Ariel).** La vara `0.0192` no es constante de la naturaleza: es `1/log₂B − ½` con
`B = 3.8` (GNNW 2024). El enunciado publicable lleva la dependencia explícita:

> **Teorema (vara paramétrica).** Para todo `B` tal que `R(k,k) ≤ B^{k+o(k)}` esté
> probado: `f(n) ≥ max(1/log₂B, ½+δ*)·log₂n − O(1)`, con `δ* ∈ [0.025, 0.030]`.
> El término `½+δ*` (la contribución de este trabajo) aporta mientras
> `B > 2^{1/(½+δ*)}`: **break-even `B ≈ 3.745`** (δ*=0.025) **/ `3.698`** (δ*=0.030),
> contra el `3.8` vigente — margen 1.4–2.7 %; el paso CGMS→GNNW fue 4.8 %.

> ★★ **ACTUALIZACIÓN 2026-08-13 — el break-even correcto es CONJUNTO, y es más
> favorable: `B = 3.6719`** (`codigo/robustez_conjunta.jl`). El cálculo de arriba fija
> `δ*` mientras mueve `B`, y eso es incorrecto: **las dos constantes salen de la misma
> `G` de GNNW.** La restricción activa de nuestro lado es `R(k, 3.6k)` —off-diagonal,
> `λ* = 3.60` en el borde de la zona libre `p = 0.6125`— y la vara es la diagonal.
> Parametrizando una mejora del método (`G → (1+η)G`) y midiendo las dos a la vez:
>
> | `η` | `B` | vara `= 1/log₂B − ½` | `δ*` | |
> |---|---|---|---|---|
> | 0 | 3.7992 | 0.01929 | 0.02488 | vive, 1.29× |
> | 0.50 | 3.7026 | 0.02951 | 0.03094 | vive, 1.05× |
> | 1.00 | 3.6085 | 0.04013 | 0.03699 | **muerto** |
>
> **`η_crit = 0.662` ⟹ `B = 3.6719`**, con `δ* ≈ 0.0328` ahí (control de consistencia:
> `2^{1/(½+0.03284)} = 3.6724`, coincide a 4 decimales). **Margen sobre el estado del
> arte: 3.4 %**, no 2.7 %.
>
> ★★★ **CORRECCIÓN 2026-08-13 (noche) — este bloque usa `γ = 0.01`, y con eso subvalúa
> las DOS cosas** (`delta_star_gamma_2026-08-13.md`, `codigo/robustez_gamma.jl`):
>
> **(a) `δ*` es una CURVA en `γ`, no un número.** `Hcola_layercake` §3 autoriza `γ → 0`
> pagando `w₃ = O(c/γ)` constante, pero sólo se evaluaron `γ ∈ {0.02, 0.01, 0.005}`:
> `δ*(γ) = 0.02488 / 0.03024 / 0.03345 / 0.03453 / 0.035596` para
> `γ = 0.01 / 0.005 / 0.002 / 0.001 / 0`. ⟹ **`δ* ∈ [0.025, 0.030]` del enunciado debe
> decir `δ* ≤ 0.0356`**, y el margen sobre la vara pasa de 1.29–1.57× a **1.85×**.
> (Controles: `K(0.614)` exacto, los dos `δ*` publicados reproducidos, dos
> implementaciones independientes, spread de grilla 0.0, binding invariante.)
>
> **(b) La restricción activa NO es `R(k, 3.6k)`.** El binding de la conjunta está en
> `p = 0.8112` / `t = 0.6225` —el mismo `t ≈ 0.624` que este documento ya escribía— y ahí
> **`λ* = 2.56`, base `7.106`**. El `p = 0.6125` con `λ* = 3.60` es el **borde de la zona
> libre**, donde **satura** la mejora: es el estudio de **techo**, no la cota de la que
> cuelga el valor de hoy. ⟹ el enunciado paramétrico debe pedir **`R(k, 2.56k) ≤ 7.106^k`**.
> Y el mínimo sobre `λ` es **plano** (`λ=2.5` a 0.01 %, `λ=3.0` a 0.25 %) ⟹ es una
> **envolvente sobre `λ ∈ [2,3]`**, no una cota puntual. La diagonal tiene **+17.9 %** de
> holgura y `λ_bind` nunca baja de ~2.16: **ninguna mejora de `R(k,k)` toca `δ*`**.
>
> **(c) Y entonces el break-even también.** Reparametrizado en `γ`:
>
> | `γ` | `δ*(η=0)` | `η_crit` | `B` | margen sobre 3.7992 |
> |---|---|---|---|---|
> | 0.01 | 0.02488 | 0.662 | 3.6719 | **−3.35 %** ← lo de arriba |
> | 0.005 | 0.03024 | 1.239 | 3.5643 | −6.18 % |
> | 0.002 | 0.03345 | 1.560 | 3.5058 | −7.72 % |
> | 0.001 | 0.03453 | 1.664 | 3.4873 | **−8.21 %** |
>
> El salto CGMS→GNNW fue **4.8 %**: con la ventana de 3.4 % el teorema **no** sobrevivía a
> otro salto igual; con **8.2 %** sí. ⟹ **la vida útil es 2.4× mayor de lo declarado**, y
> la razón de urgencia que `estado` §7.4(i) daba para el manuscrito se cae.

### 0.16bis. ►► EL ENUNCIADO PARAMÉTRICO, REESCRITO (2026-08-13)

El de §0.16 tiene **tres** defectos, no uno: parametriza por **una sola** constante (la
diagonal), fija `δ*` cuando `δ*` es una **curva** en `γ`, y nombra la constante
off-diagonal equivocada. Así queda:

> **Teorema (vara paramétrica, v2).** Sean, como entradas externas:
> - `B` con `R(k,k) ≤ B^{k+o(k)}`  — **diagonal**, la que fija el piso heredado;
> - `A(·)` con `R(k, λk) ≤ A(λ)^{k+o(k)}` **para todo `λ` en un entorno de `[2, 3]`**
>   — **off-diagonal**, la que fija `δ*`. ⚠ Es una **familia**, no un punto: la región
>   `ℛ` toma `ymax(x) = min_λ (A(λ)^{-1}/x)^{1/λ}`, o sea la **envolvente**.
>
> Entonces, **para todo `γ > 0`**:
> ```
> f(n) ≥ max( 1/log₂B ,  ½ + δ*(γ; A) ) · log₂n − O_γ(1)
> ```
> donde `δ*(γ; A)` es el óptimo de la conjunta `(w,t)` y el `O_γ(1)` absorbe el
> `w₃ = O(c/γ)` del layer-cake (`Hcola_layercake` §3). `δ*(·; A)` es **decreciente en `γ`**,
> así que vale también con `sup_{γ>0} δ*(γ; A)`.

**Instanciado en el estado del arte** (`B = 3.7992` y `A` = la `h` de GNNW, que da
`A(2.56) = 7.106`):

```
gamma      0.02     0.01     0.005    0.002    0.001    -> 0
delta*    0.01417  0.02488  0.03024  0.03345  0.03453   0.035596      sup = 0.0356
```

- **Restricción activa**: `s = ½`, `t = 0.6225`, `p = 0.8112`, **`λ* = 2.56`**,
  `A(2.56) = 7.106`. El mínimo sobre `λ` es **plano** (`λ = 2.5` a 0.01 %, `λ = 3.0` a
  0.25 %) ⟹ **mejorar `A` en un solo `λ` no mueve nada**: hay que mejorar la envolvente.
- **La diagonal no entra en `δ*`**: `λ = 1` tiene **+17.9 %** de holgura, y `λ_bind(p)`
  nunca baja de `~2.16` para ningún punto de operación. `B` entra **sólo** por el piso.
- **Break-even.** Ingenuo (con `δ*` fijo): `B_0 = 2^{1/(½+δ*)}`, que a `δ* = 0.03453` da
  **3.657**. Conjunto (moviendo `B` y `δ*` juntos por `G → (1+η)G`, que es lo correcto
  porque **salen de la misma `G`**): **`B = 3.4873`** a `γ = 0.001`, o sea **8.2 %** de
  margen sobre el `3.7992` vigente — contra el 3.4 % que declaraba §0.16.

> **Cómo enunciarlo en el manuscrito**: `δ*` **no** es un número del teorema, es el valor
> de un programa de optimización explícito con `A` como entrada y `γ` como parámetro libre.
> Escribirlo así (i) lo hace inmune a que Ramsey mejore —el enunciado no caduca, sólo se
> re-evalúa—, (ii) evita repetir el error de citar `0.025–0.030` como si fuera intrínseco,
> y (iii) deja explícito que el pedido a la literatura es sobre la **envolvente
> off-diagonal en `λ ∈ [2,3]`**, no sobre `R(k,k)` ni sobre un `λ` puntual.

Las dos ramas se comportan distinto frente a `B`, y eso VA ESCRITO:

1. **La rama de sesgo compone — pero NO al mismo ritmo: hay carrera y la perdemos.**
   ⚠ *Corrección 2026-08-13 a este ítem.* Es cierto que está construida con el interfaz
   de books de GNNW (Lema 11 local + `K(p)` con su región) y que toda mejora de `B`
   obtenida *por ese interfaz* mejora `K_B(p)` en simultáneo, re-optimizando la conjunta
   hacia arriba. Lo que **no** es cierto es que "no haya carrera": medidas las dos
   pendientes,
   ```
   d(vara)/d(eta)   = 0.0202 ... 0.0212      (crece)
   d(delta*)/d(eta) = 0.0121                 (constante)
   cociente         = 1.67x ... 1.76x
   ```
   **el piso sube ~1.7× más rápido que `δ*`.** Por eso existe break-even incluso dentro
   del interfaz. Lo que la composición compra es correrlo de `3.698` a `3.672`: el
   progreso en Ramsey nos ayuda, pero menos de lo que nos exige.
2. **La rama de conteo es ciega a `B` — y es estructural, no redaccional.** El `½` es
   el exponente de paridad del umbral de swaps (`#swaps ≈ y²m^{1−c}`); `B` no aparece
   en la maquinaria. Dos obstrucciones a "enunciar δ como ganancia sobre `1/log₂B`":
   (a) si algún día `B → √2` (piso → `2log₂n`), ningún conteo con `c < 1` lo persigue;
   (b) unión-de-cliques da `F = max(ω,α)` **exacto** (`k = √n` cliques: ganancia
   cero) ⟹ todo enunciado "piso Ramsey + δ′" es falso host-free — requeriría el
   perfil, y bajo perfil plano la maquinaria no ve `B`. La versión relativa
   (`F ≥ (1+γ)·max(ω,α)` bajo perfil) es un teorema NUEVO, no una re-enunciación.

**Exposición residual, sin vueltas** *(reescrito 2026-08-13 con el conjunto medido)*:
~~sólo las mejoras de `B` ajenas al interfaz de books comen la ventana~~ — **toda** mejora
del método come ventana, porque el piso sube 1.7× más rápido que `δ*`; las ajenas al
interfaz simplemente la comen más rápido (ahí `δ*` no se mueve en absoluto y el break-even
vuelve a `3.698`). El número honesto:

```
break-even, mejora AJENA al interfaz (delta* fijo)   B = 3.698    margen 2.7 %
break-even, mejora POR el interfaz  (conjunto)       B = 3.672    margen 3.4 %
estado del arte hoy                                  B = 3.7992
el salto CGMS -> GNNW fue                                         4.8 %
```

⟹ **`(RAM)` sobrevive a un progreso del tamaño del salto CGNS→GNNW sólo si viene por el
interfaz de books, y a ninguno mayor.** El teorema tiene vida útil finita y medida.

Consecuencias, en orden: **(i) publicar rápido** — la ventana es de 3 %, y el resultado
compite contra un área activa; **(ii) enunciarlo paramétrico en las DOS constantes**
(diagonal para la vara, `λ = 3.6` off-diagonal para `δ*`), con las pendientes medidas,
de modo que el lector pueda recalcular el break-even cuando Ramsey se mueva — es lo que
hace que el enunciado envejezca con gracia en vez de quedar obsoleto en silencio;
**(iii) la contribución primaria es el mecanismo** (§0.15): los mecanismos sobreviven a
las carreras de constantes, los números no; **(iv) el paper de maquinaria** (split del
veredicto adversarial) es **inmune a `B`** por completo, y ese blindaje sube de valor
justamente porque la ventana numérica es angosta.

**§0.17 C1 resuelta (misma jornada, `C1_energia_TD_2026-08-09.md`).** La costura
(TD)×perfil del adversarial quedó cerrada como fue enunciada: la cadena `ε` de (TD)
tiene holgura `m^{½}` (el piso `Σ S_J² ≤ C(m,w)·O(m)` era suficiente, no necesario),
la energía colapsa al perfil de orden 2 (En-K + W1: `μ_w = E[β̃₂^w]`), y el **Lema
C1-E-c** (`μ₂^c ≤ (B̂_σ−1)/(m−1)`, dos lados, verificado exacto; ⚠ constante **1**, no
4 — el `4` era el jacobiano de `σ = 2A−J` a `q = ½`) mata toda masa
polinomialmente rara. Bonus: (TD) tolera `B̂_σ ≤ m^{1−ρ}`, no necesita `O(1)`.
Residuo: masa Θ(1) a escala `< 0.087` (⚠ corregido: `0.134` era la tabla `K(p)`
pre-fix) = la rama `B̂_σ`-grande de §3 (declarada
desde antes), cuantificada como rango `O(1)` graphon; plantilla de cierre =
estratificación de plantillas + cancelación en (Q) (mecanismo Mod-2), junto con C2.

**§0.18 ⚠ Estado post-centrado (2026-08-09, `consistencia_post_centrado_2026-08-09.md`).**
Cuatro cosas que cambian la lectura de §1–§3 y que van acá para que nadie cite la
versión vieja:

1. **El parámetro espectral es UNO y es `B̂_σ = ‖P^{−1/2}(A−p𝟙ᵀ)‖²_op/m ∈ [3.87,4.37]`,
   density-free** (`centrado_y_conjunta` §3, sandwich probado `κ₀B̂_σ ≤ B̂_spec ≤ B̂_σ/4`).
   Los tres nombres viejos (`B̂_½` de C1-E, `B̂_spec = λ/m` de S1, `B_spec` de T2) eran
   el mismo objeto mal normalizado — salvo el de T2, que sigue siendo otra escala.
2. **WLOG `q ≥ ½`** (Lema COMP, probado) reemplaza a la vieja «WLOG `d ≤ m/2`», y con
   ella la cadena sólo se necesita en `q ∈ [½, 0.544]`. ⚠ **Consecuencia no trivial: las
   tres ramas ralas de la cuatricotomía (fila 2 de §2) quedan VACÍAS** — un host ralo se
   complementa. Decisión pendiente, no aplicada.
3. **(TD) NO está probada en la ventana** `c = ½+δ`: la cuenta troncal de `TD_formal` §2
   fue refutada (`molienda_TD_constantes` §3, factor `2^y`) y reparada sólo hasta
   «condicional a (TD-NA) agregada con `κ ≥ 0.10`» (`TD_reparacion` §4/§7), cuya negación
   cae en la rama GNNW. **Toda la fila 8 de §2 hereda ese estado.**
4. **`t_boost` post-fix**: `0.0626` a la vara / `0.0871` en el punto de trabajo
   `δ* = 0.0249`. El `0.134` que aparece en `calco_GNNW`, `C1_energia_TD` §5,
   `residuo_bloques` y §0.17 de acá es **pre-fix y está muerto**.

**§0.2 Molienda declarada de la v2** (además de la lista §3 de la v1): afinado
`ℛ*`/`L₀`/`o(k)` del Lema 11 y de `K(p)` (`K_p_gnnw.py` usa la región interior por
su propio `G` — sólo puede mejorar); la conversión sesgo→densidad con constantes
(`ε₀`-casi-regularidad en la identidad `acuerdo = 2|N(v)∩Z|`); el lado
anticorrelacionado (color azul del candidato — el Lema 11 ya es bicolor); y el perfil
graduado `F(t)` escrito dentro de la prueba del layercake (§2 de esa nota, cambio
mecánico de la capa alta).

---

## 1. El enunciado (v1, condicional — registro y fallback con ventana ancha)

> **Teorema (RAM) [condicional].** Existen `δ ∈ (0.02, 0.131)` y `m₀` tales que, si
> todo host `(1+ε₀)`-casi-regular denso de orden `m ≥ m₀` satisface
> **(H̄-final)** (`P(β̃_J > m^{−γ'}) ≤ m^{−C}` a órdenes constantes, con `C > c+¼`) y
> **B_spec = O(1)**, entonces
> ```
> f(n) ≥ (½+δ)·log₂ n − O(1)   para todo n.
> ```
> Primera cota inferior de `f` cuyo mecanismo no es Ramsey; supera el piso heredado
> `0.5192·log₂n` (GNNW 2024) para todo `δ > 0.0192`.

## 2. La cadena, pieza por pieza

```
 1. Normalización (N1/N2): WLOG casi-regular denso        PROBADO   (AKS Teor 1.2 + complemento)
 2. Cuatricotomía de host → tricotomía                    PROBADO/CITADO/VALIDADO
    · d ≤ m/y: Turán                                      PROBADO (2 líneas)
    · rendija: 𝓗-conteo                                   CITADO (MW 1991) + kernel (Q); CR2' ✓
    · CLT-ralo: umbral yd/m ≥ ln y/2                      PROBADO (dado W1); cadena idéntica
    · denso balanceado: la cadena principal ↓             el caso central
 3. Umbral de swaps + álgebra (retículo de suma par)      PROBADO Y MEDIDO
 4. Teorema T v2: A1 (F ≥ ηm, listo) ∨ E[Z] = Ω(y²)       PROBADO
 5. Clausura: Lemas P/E/E1 + dirección por unión          PROBADO (excepción → A1)
 6. Flujo: identidad + telescopio destino-agregado (M1)   PROBADO; presupuesto cierra con
                                                          subidas triviales (K < 2/(1−ν'))
 7. M1-desc (bajadas por nivel)                           REDUCCIÓN a 5 + (Q) con
                                                          multiplicidad Θ(t²); ley medida
 8. Último escalón (M2-min): Σ N₁(S) sobre 𝒲              la pieza central ↓
 8a. Reducción a cocientes (Q) host/sub-host              PROBADA (identidad, ensamblaje §1)
 8b. (Q) capas mod-2 y mod-q                              PROBADAS cond. (H̄-final)
                                                          (Ψ, W1-q, H-cola layer-cake)
 8c. (Q) gaussiano ⟸ (TD)                                 PROBADO (R1: switching de
                                                          gemelos-sobre-core, sin residuo)
 8d. (TD) ⟸ energía (H_w) + H-cola                        ⚠ NO PROBADA en c = ½+δ. TD-X
                                                          exacto (0/200) y energía centrada en
                                                          el piso (En-K-c) son incondicionales;
                                                          la cuenta troncal fue REFUTADA
                                                          (molienda_TD §3: factor 2^y) y la
                                                          reparación (TD_reparacion §4) queda
                                                          condicional a (TD-NA) agregada con
                                                          κ ≥ 0.10 — su negación ⟹ rama GNNW
 8e. S1 (parámetros del sub-host)                         PROBADO (Lema S1, todo par, 0/2400;
                                                          forma centrada Σdev² ≤ m·B̂_σ·D)
 9. (H̄-final) + B_spec = O(1)                             ⚠ SUPERADAS las dos: (H̄-final)
                                                          disuelta en el perfil (§0.1);
                                                          B_spec → B̂_σ ∈ [3.87,4.37]
                                                          density-free (§0.18)
10. Paridad / factibilidad de targets                     PROBADO (única degeneración; la
                                                          ventana-1 la evade)
```

**Respaldo empírico transversal** (criterios prefijados, todos CUMPLEN): (Q) = 1
exhaustivo (CQ1/CQ2 10/10) · (TD) z² ≈ 1 con contraejemplo separado 3× · tilt = 1 ·
ley de bajadas 0.3(t/y)² universal · fosos sólo en Φ=2/c≳1 (fuera de ventana) ·
𝓗-conteo 1.014 · S1 margen 100× · escalamiento (H̄-final) acelerando.

## 3. Lo que falta para quitar el "[condicional]" o publicarlo — exhaustivo

**Las hipótesis (ideas):**
- **(H̄-final)**: probarla (candidata: no-step/P27b, tipo Frieze–Kannan) **o** publicar
  condicional. Es LA hipótesis; todo lo demás es técnica.
- **B_spec = O(1)**: hoy es hipótesis medida; la rama `B_spec` grande debería caer en
  estructura (A1/N5) — costura declarada, no escrita.

**Las pasadas (molienda, sin ideas nuevas):**
- (TD): constantes de §2 de `TD_formal` (bordes de universo, estratos, variación |Π|).
- Energía (H_w) en el piso: cerrar `Σ_{|J|=w} S_J² ≤ C(m,w)·O(1)` desde
  `Hw_cuantificada` (momentos + B_spec).
- S2 (a ∼ b, pasos dobles) y S3 (arcos menores/Q₀): plantillas declaradas.
- Suma sobre plantillas (margen η, Lema E/E1): escribir la cuenta agregada.
- Entrada blanda `P(Φ ≤ Ky)` (Berry–Esseen por coordenada) y cola Warnke de M1.
- `λ ↔ B_spec` (rango ≤ 3): cálculo corto.
- ~~Pasada final de constantes del telescopio (K = 1.5) y del balance `ν, ν', c*`.~~
  **HECHA** (`integracion_constantes_2026-08-09.md` §2): `K = 1.5` cierra en toda la
  ventana con margen 1.51× (conservador `ν'=ν`) / 2.5× (típico `ν'=1−c`); exponente
  sobrante ≥ `0.337·y`. Sale de la lista.
- ~~Banda rala: patrón-pesos del 𝓗-conteo en host determinístico.~~ **REDUCIDA**
  (id. §5): no faltan constantes (S1 idéntica dimension-free, `c*` se libera porque
  `ρ → 1`, MW1991 citado con margen `O(ln y) ≪ √y`); falta **un enunciado**, (Q)-ralo
  = (TD) a densidad `q` — o sea el MISMO ítem que la incompatibilidad §4.2. ⚠ Y hay que
  registrar que el lema de conteo espectral **no sirve** ahí (corto por
  `m^{Θ((loglog m)²)}`).

> **★ INTEGRACIÓN FINAL HECHA (`integracion_constantes_2026-08-09.md`)**: el sistema de
> constantes **es simultáneamente satisfacible a `q = ½`** — `δ* = 0.0249` vs vara
> `0.01929` (margen 29 %), testigo completo en §6, criterios prefijados S1–S4 CUMPLEN.
> Tres hallazgos que la lista no tenía: (i) **⚠ los dos `B̂_spec` no son el mismo
> parámetro** (difieren `Θ(m(1−2q)²)`; C1-E es falso con el de S1 — medido); (ii) **⚠⚠
> (TD) exige `μ₂ = o(y^{−4})`, que con caracteres no centrados obliga a
> `q = ½ ± O(1/log m)` — y AKS/RES entregan `q ≠ ½` a propósito** (medido: viola por
> 10⁹–10¹⁰); arreglo mecánico (centrar) pero **obliga a re-correr la conjunta**;
> (iii) **⚠ hueco `μ₂ ∈ ((log m)^{−4}, (log m)^{−1})`** entre lo que (TD) tolera y lo
> que RES puede restaurar barato. Además: `γ ≤ 0.0152` tiene pared (γ=0.02 ⟹ δ*=0.0142
> ✗), `t_boost = 0.087` (no 0.134 — tabla `K(p)` vieja en `calco_GNNW` §3),
> `ε_reg ≤ 0.0172` (nuevo presupuesto), `δ_cake = 4γ`, y `n₀ ≥ 2^{3.3·10⁴}` forzado.

## 4. Cómo se publica

Encuadre (nota `piso_GNNW`): *primera cota inferior de `f(n)` cuyo mecanismo no es
Ramsey* — comparación explícita contra `0.5192·log₂n` (GNNW) y contra el techo
`(2+o(1))·log₂n` de toda la ruta Ramsey (Erdős 1947): #82 **requiere** un mecanismo
no-Ramsey y éste es el primero. La versión condicional es publicable por sí misma si
(H̄-final) se enuncia como conjetura con su evidencia de escalamiento (el patrón
Alexeev–Mixon de declaración de IA aplica). El núcleo (M2-min/(TD)) es el caso base de
T1-débil: el mismo teorema, fortalecido, es el camino a #82.

---

## §0.18 ►► EL TEOREMA, FORMA FINAL CONDICIONAL — 2026-08-14 (capstone de la campaña)

Tras la campaña del 13–14/08 (port a Julia con tolerancia 0; `Σ^{1/k}` resuelta sobre la
curva; Ψ-q exacto; `δ*(γ)` barrida; (TRANS) formulada y su lado rebanado probado;
P1-puro exacto hasta `k=24` con ley polinomial hasta `k=300` por modelo; (RATIO-EQ) con
sus dos extremos verificados), el teorema queda así:

> **Teorema (RAM), forma final.** Sea `A(·)` una familia con `R(k,λk) ≤ A(λ)^{k+o(k)}`
> en un entorno de `λ ∈ [2,3]`. Condicional a **(RATIO-EQ)** y al **bookkeeping declarado**
> (lista abajo), para todo `γ > 0`:
> ```
> f(n) ≥ (½ + δ*(γ; A))·log₂n − O_γ(1) ,      sup_γ δ*(γ; h_GNNW) = 0,0356 .
> ```

**El único enunciado con contenido pendiente:**

> **(RATIO-EQ)** — *el cociente autonormalizado de P1-H (la ley de los grados internos de
> `w = O(1)` vértices sobre la familia compatible) se transfiere del host puro a los hosts
> bajo el perfil con distorsión `O(poly(k))`.*
>
> Estado de evidencia (14/08): **verificado EXACTO** en toda la ventana homogénea
> (`p ∈ [0,50, 0,544]`, distorsión en `[0,80, 1,15]`, ∀m); **verificado MC 6/6** en la
> inhomogeneidad máxima de dos bloques; y la exigencia es débil porque la formulación
> operativa es P1-frac con barra CONSTANTE (`E[s²] ~ k^{−1,8} ≪ 0,646`). La prueba formal:
> expansión alrededor del homogéneo con primera corrección en `Σ(q_v−q̄)²` (C1-E-c).

**El bookkeeping declarado** (nada de esto es mecanismo nuevo; cada ítem tiene su nota):

1. La cola de `Hw_cuantificada` §2 (momentos `2k`): **Esquema con constantes pendientes** —
   el pase media→instancia del colapso pasa por acá. (La media está probada sin tope de
   orden: `TRANS_rebanado` §5.)
2. El Lema (H_w-cond, rebanado): **probado** (`TRANS_rebanado`), condicional al colapso.
3. `(EB-Ψ)`: Lema EB-L² probado + recursión + (EB-cond) ⟸ rebanado ⟹ **cerrado
   condicional al stack**.
4. Las pérdidas `o(k)` de GNNW, `ℓ ≥ L₀`, masa→sesgo: van al `−O(1)` del enunciado
   (declarado desde `perfil_capas` §5).

**Lo que la campaña dejó PROBADO o EXACTO (selección):**
- `δ*(γ)` es una curva con `sup = 0,0356`; binding `s=½, t=0,6225, λ*=2,56` (base 7,106);
  el `λ=3,6/9,304` es el techo — **verificado por migración** (`conjunta.jl techo`).
- La vara por término (0,947/vértice) **muere asintóticamente**: la tasa de `w=1` cruza en
  `k ≈ 85–90` (ley polinomial `~k^{−0,9}`, exacta hasta `k=24`, modelo hasta `k=300`).
  **P1-frac (barra constante) es la formulación** — la cancelación es agregada.
- `Σ^{1/k}` sobre la curva: `1,6878 / 1,6140 / 1,6549` (`k=4,5,6`, `noresu={}`) contra
  vara 1,947, con control S6 a igual `k` y presupuesto (margen ~0,30). **Medido.**
- Ψ-q: exacto en host puro (`r₃ → 1` a 6 decimales), respaldado bajo el perfil, exacto en
  dos bloques (MC clava el exacto en 7/7 con `|z| ≤ 0,82`).
- Grilla **108/108 certificados** (gist listo).

**Vida útil**: ventana **8,2 %** sobre el `3,7992` vigente (a `γ=0,001`), contra el salto
histórico de 4,8 % — el teorema sobrevive a un salto igual al mayor conocido.
