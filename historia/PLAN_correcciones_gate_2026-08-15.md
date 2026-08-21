# PLAN DE CORRECCIONES — gate adversarial + simplificación del 2026-08-15

**Origen**: workflow de 12 agentes (9 atacantes + 2 verificadores independientes + síntesis)
sobre (RAM). **67 veredictos: 55 CONFIRMADOS, 10 PLAUSIBLES, 2 REFUTADOS.** Verificación
con código propio en ~28 de ellos, con criterios prefijados.

**Veredicto global**: **T1 y T2 siguen en pie como enunciados**, pero (i) **seis nodos
tienen etiqueta superior a su estado real** y hay que bajarlas hoy (regla del repo), (ii)
hay **cuatro reparaciones ya identificadas y verificadas** que dejan la cadena más fuerte
que antes, (iii) aparece **el séptimo piso de fluctuación** (toca SMOOTH/E.2/ensamble), y
(iv) la cadena baja de 6 a 5 lemas maestros. **El manuscrito NO sale hasta cerrar el
Bloque 0 y el Bloque 2.**

> ⚠ **Regla que se violó y que este plan restaura**: *"nada sale del repo con etiqueta
> superior a su estado interno"*. Seis nodos están declarados `PROBADO` sobre pruebas que
> tienen un paso sin justificar. Ninguno de ellos hace caer un enunciado — todos tienen
> reparación o degradación limpia — pero el checklist maestro está sobre-declarado.

---

## BLOQUE 0 — Bajar etiquetas (HOY, antes de cualquier otra cosa)

Es mecánico y no requiere matemática nueva. Sin esto, cualquier lectura del repo es falsa.

- [ ] **L2.2′ paso (2)**: `PROBADO cond. clase` → **`Esquema`** hasta aplicar la C-S del
      Bloque 1.1. *(`L22_ventana` §2, `RAM_cierre` §2, `estado` §0quinquies)*
- [ ] **Lema MX**: quitar `PROBADO cond. clase`. La cota `C^r β₂^{r/2}` es **falsa en orden
      alto**: el decaimiento es por **vértices corriendo**, no por orden.
      *(`RAM_redacciones_finales` §3, `RAM_cierre` §2)*
- [ ] **E.2**: `PROBADO cond. clase` → **`Esquema con plantilla`**. La composición de §2(b)
      no está hecha: sumada sobre la expansión que la propia prueba pide, da `m^{0,855}`.
      *(`SMOOTH_E2`, `RAM_cierre` §2)*
- [ ] **DIC-B5 / "(b2) CERRADO" / "el ciclo AKS se disuelve"**: `PROBADO` → **`Esquema con
      hueco`** (ver Bloque 2.1). *(`DIC_B1B2` §2quater y §6, `MAPA` §2.1, `estado`)*
- [ ] **E2T "verificado, 215.940 tuplas × 511 T"**: **sobre-declarado** — corre `s = 1..4`
      de los **9** órdenes, y el régimen donde la cota falla es `s ≥ 5`.
      *(`SMOOTH_E2` §0/§4, `RAM_cierre` §2)*
- [ ] **Borrar la fila `t* = 1−2ε₀ ⟹ T2 = 0,534 (gateado)`** de `DIC_B1B2` §5 y su mención
      en `estado`: **no es una mejora gateada, es una cuenta con la variable equivocada**
      (el `t` de `costo(t)` y el `1−2ε₀` de DIC-B4 **no son el mismo objeto** — dos agentes
      independientes, la trampa que el repo tiene fichada).
- [ ] **Revertir "H-cola sale del camino crítico"**: `δ* = 0,0356` se calcula **con el `γ`
      del layer-cake**, que vive ahí. *(`RAM_simplificacion` §1 y §5; corregir también
      "grep sin consumidores residuales ✓")*

---

## BLOQUE 1 — Reparaciones ya identificadas y verificadas (barato, deja todo más fuerte)

### 1.1 L2.2′, reescritura completa del paso (2) — *(medio día)*

Cuatro correcciones, las cuatro con evidencia:

- [ ] **Convención de `q_v`**: `Σ_u ζ_v(u) = 0` vale **sólo** si `q_v` es la densidad
      empírica sobre **`V∖L`** (la población sumada). El doc dice "`= m`" y
      `l22_reparacion_vm.py:61` usa `deg/m` global. Con `q` local se anula a `1e-16`; con
      la global vale **1,04** (orden 1). **Corregir doc y script; re-correr.**
- [ ] **El orden `|T|=1` NO se anula** tal como está escrito (por lo anterior): es el
      **término líder** de `ε_D` (0,57–0,92 del total). Enunciar: *"se anula sobre el host
      entero y deja un residuo `O(ℓη/n)`"*.
- [ ] **Reemplazar la cota por la C-S** (la reparación, verificada 20/20 con holgura
      100–500×): de `ε_D = Σ_{T≠∅} 2^{−|T|}θ_T (T_T/n)`, Cauchy–Schwarz da
      `|ε_D| ≤ √(Π_{v∈L}(1+θ_v²/4) − 1)·√Q`, que es **LM1 misma**: determinista por `L`,
      **sin stack, sin Markov, con `η` constante**. ⚠ Dos precisiones: la ley a
      `ℓ = c log₂m` es `m^{−0,22}` (peor que el `m^{−1/4}` que declaré, pero `o(1)`, que es
      lo que hace falta), y **queda autorreferencial en `Q`** ⟹ escribir el cierre de la
      cuadrática.
- [ ] **Gap de gemelos de UN SOLO LADO**: los pares **anti-gemelos** (`w̄ ≈ −1`) violan
      `|w̄| ≤ 1−2ε₀`, **están en clase y son imbancables**. Enunciar `w̄ ≤ 1−2ε₀` (no
      `|w̄|`) y rehacer el paso (3) sobre `Δ⁺` en vez de `|Δ|`.
- [ ] **Corregir CC2**: pasa de *"confirmada en sus dos variables"* a *"confirma la ley
      `ℓη/n`; **refuta** la ley `m^{−1/4}`"*. La medición estaba bien; mi lectura no.

> ✔ **Falso positivo cazado y registrado** (para que no se vuelva a levantar): *"`ε_D` no
> es determinista porque el instrumento es en media"* — **REFUTADO**. El `Avg_U` del Lema
> MX promedia sobre la **tupla de placement**, no sobre `L`; con `T ⊆ L` fijo y un solo
> vértice corriendo, entrega cota **por `L`**. "Determinista dado el host" se sostiene.

### 1.2 Lema MX — reenunciar por vértices corriendo — *(1 día; el resultado MEJORA)*

- [ ] Reenunciar: `|Avg_U[·]| ≤ C^r β₂^{j(T)}` con `j(T)` = **número de vértices
      corriendo**, no el orden total.
- [ ] Re-derivar los **tres** consumidores: `E_den` del ensamble, el `γ_T` líder de E.2, y
      la serie de E.2. **La suma final MEJORA** (queda dominada por `j=1`,
      `O(k·m^{−1/2})`); lo que se reescribe es la ruta, no el resultado.

### 1.3 El SÉPTIMO piso: SMOOTH / E.2 / ensamble — *(2–3 días, es el ítem más pesado)*

- [ ] La delimitación que eximía a (SMOOTH)/E.2/ensamble del piso de PL1 **es falsa por
      `m³`**. Los tres están hoy etiquetados `PROBADO` apoyados en ella.
- [ ] Reparación **del mismo género que 1.2**: contar por **vértices**, no por orden.
- [ ] Cerrar la composición de E.2 §2(b) (hoy da `m^{0,855}`).

### 1.4 DIC-B4 / DIC-B5 — cotas exactas — *(medio día, sube T2)*

- [ ] **DIC-B4 con la identidad exacta**: `both = (deg_R(u) + deg_R(v) − dis)/2`, o sea
      `both ≥ (q⁻ − dis/2)M` — el doc **regala un factor 2** (`q⁻ − 2ε₀`).
- [ ] **Decir en QUÉ host y con QUÉ normalización se certifica el par**: con `z`
      normalizado, un par con acuerdo de Hamming `0,8276` **ya rompe** `|w̃| = 0,91`. Los
      dos "gemelos" no son el mismo objeto (⟹ con el `dis` correcto el número no es
      `0,5229` sino **`0,5201`**).
- [ ] **DIC-B5(a)**: no *"cierra sola"* — **garantiza `u_ef = ½+δ` en el min-max**.
      Corregir el criterio (compararlo contra `0,5356`, no contra `0,5193`), y el
      bookkeeping de disjunción: tomar `(B, V∖B)` con `|V∖B| ≥ (1−ε)M`.
- [ ] **DIC-B5(b)**: **reescribir como proceso acumulativo** — borrar re-saca vértices de
      ventana y el costo real por escala es `Θ(1)` bits, no `O(1/log²M)`. Corte en `εM` y
      salida por la rama (a).

### 1.5 Fijar `ε₀` de una vez — *(1 hora, pero bloquea todos los números de T2)*

- [ ] El símbolo se usa con **dos significados** (gap vs 2·gap) y **el piso 0,5212 depende
      de cuál**. Resolver el factor 2 entre `δ ≤ 2γ₀` (layercake §2(v)) y `δ ≤ γ₀`
      (`L22_ventana` §4).
- [ ] Fijarlo en **UN** lugar y propagar. Verificar que cae en la banda de dos lados
      **`ε₀ ∈ [0,044, 0,068]`**: la cadena lo quiere grande (para `δ*`), el banco lo quiere
      chico (para la tasa). **Si algún consumidor pide más, T2 no baja: muere.**

---

## BLOQUE 2 — Huecos reales (lo que falta PROBAR)

### 2.1 ⚠ DIC-B5 restablece la ventana pero **NO la clase** — *(el hueco #1)*

- [ ] Un host con grados en `[0,40, 0,60]` tiene **`B_spec = Θ(m·η_rms²)`** ⟹ "AKS se paga
      una vez" **no se sigue**. *(Coincide con mi propia medición WM2 de esta tarde: banda
      constante ⟹ fuera de clase. No lo crucé con DIC-B5 al escribirlo.)*
- [ ] Lo que hay que probar: **que el preprocesamiento faltante (volver a la clase) no
      cuesta bits por escala**, o que el fallo se certifica en un host donde no hace falta.
- [ ] Presupuesto duro que eso tiene que cumplir: **0,0287 bits por escala** (Bloque 4.3).

### 2.2 La composición de E.2 §2(b) — *(ver 1.3)*

### 2.3 El puente `ε₂ = Q` en el árbol — *(1 día)*

- [ ] `RAM_simplificacion` §1 dice que el enunciado por-nivel *"sale en UN paso"*. **No**:
      sale en el nivel 0; en el árbol la misma ruta da **`m^{0,091}·2^ℓ/m_j`**, no `2·2^ℓ/m_j`.
- [ ] Falta **un puente** (identidad exacta, corolario barato de LM1) que hoy **no está
      escrito**. O re-derivar A.1 en forma L2.2′ (separando su parte diagonal determinista)
      para recuperar la constante 2.

### 2.4 El Lema D no está en ningún documento del 15/08 — *(2 líneas, pero load-bearing)*

- [ ] El **Lema D** (disyunción de coordenadas) tiene **0 menciones** en los docs del 15/08
      y sin embargo es load-bearing dentro del ensamble y de E.2. Meterlo a los
      preliminares del ensamble (o como hipótesis explícita de E.2). Sin él, E.2 §2 tiene un
      paso sin justificar.

### 2.5 Decidir el orden de centrado — *(medio día)*

- [ ] Los pasos (1) y (3) de L2.2′ piden **hipótesis incompatibles**: la anulación de LM1
      exige `q` uniforme en `u` (centrado por **columna**), y el `|w̄|<1` invoca el
      re-centrado **por pares**. Elegir: **o** hosts con centrado por columna (y probar
      `|w̄|<1` sin invocar el re-centrado por pares), **o** por clases de modulación (y
      rehacer piso, `n` y el puente a R′(i)).

---

## BLOQUE 3 — Simplificaciones adoptables (la ganancia del recorrido)

- [ ] **`ζ_v = θ_v·z_v` EXACTO** (`θ_v = (1−2q_v)/√(q_v(1−q_v))`, verificado `3,3e−16`) ⟹
      **L2.2′ deja de ser entrada propia del checklist**: es corolario de *"LM1 + Lema M sin
      tirar la diagonal"*, una línea. Y el **Lema W-max baja a corolario** de la misma
      identidad (no es un lema nuevo).
- [ ] **El Lema M subsume a BK-K.1 (= LM2)** con mejor constante y prueba de 3 líneas ⟹
      **la cadena baja de 6 a 5 lemas maestros**; LM2 va al apéndice. ⚠ **BK-K.2
      (Schur/λ_max) NO se toca**: matarlo con la identidad de grado 2 pierde `√m`.
- [ ] **A.1 (árbol) y R′(iii) son el mismo enunciado**, y R′(iii) es **estrictamente peor**
      (`m^{2δ}` sobre el piso) ⟹ escribir el árbol con A.1 + Markov en masa; R′(iii) queda
      como redundancia. **Corregir el `m^{o(1)}` de `RAM_redacciones_finales` §4 a `m^{2δ}`**
      — es un `o(1)` que no es `o(1)`.
- [ ] **El gap de gemelos de L2.2′/ε₂ no es un MÁXIMO sino un CONTEO**, y **lo entrega
      B.1/Frobenius** (`N_heavy ≤ B_spec·m/(1−2ε₀)²`) ⟹ **el gap baja de 3 mordidas a 1**
      (queda sólo MX). Agregar las dos hipótesis que pide: `η·ℓ = o(1)` y la conversión
      `±1 → z`.
- [ ] **W1-central fuera del cuerpo**: no tiene consumidor **y** está dominado por el
      **Lema W1** (probado el 08/08) para todo `ℓ ≥ 2`. Meter W1 al checklist (hoy no está).
- [ ] **Apéndice A (T2) se acorta** a DIC-B4 + DIC-B5 + DIC-B3.1 + DIC-B2 + la cuenta `δ′`:
      **DIC-B1, el Lema 8 y la tricotomía no entran en el número** — lo produce DIC-B4 solo.
      ⚠ Escribir **primero** la nota de re-entrada (4.3), porque es la poda la que fuerza `b=2`.
- [ ] **LM1 graduada = Parseval de tuplas (HE2)**, y su **grado 2 = energía de Frobenius de
      B.1/LM3** ⟹ corte final: *"una identidad graduada (LM1) + una transferencia
      grado-s←grado-1 (Lema M) + un input de host (energía de grado 2 = `B_spec`) + Markov
      (LM4)"*.

---

## BLOQUE 4 — Los números de T2 (REHECHOS y verificados: `codigo/dicb_balance_corregido.py`)

> **★ Los números ya están rehechos** con las tres correcciones (identidad exacta de
> DIC-B4 + `dis` con `z` normalizado + `ε₀ = 0,0440`). Resultado:
>
> ```
> ventana PUBLICADA [0,40, 0,60]:  both = 0,2824  ⟹  piso = 0,52013   (ε₀ = 0,0842: 0,51943)
>                                  ⟹ T2 = 0,521 es INALCANZABLE ahí, para todo δ ≤ δ*
> ventana ÓPTIMA   q⁺ = 0,570:     both = 0,3411  ⟹  piso = 0,52238   margen +0,00309
> ```
>
> **⚠ HALLAZGO AL VERIFICAR (corrige a la síntesis del gate)**: el piso **crece
> monótonamente al angostar** la ventana (`r → 1 ⟹ dis → 2ε₀ ⟹ both` máximo ⟹ bancado
> barato), o sea **el óptimo NO es interior**: lo fija la **restricción de la rama (a) de
> DIC-B5**, que necesita `K(q⁺) ≥ ½+δ`. Luego
> **`q⁺_óptimo = min{q⁺ : K(q⁺) ≥ ½+δ}` = 0,570** (`K = 0,5371`). La síntesis propuso
> `0,565`, que **no cumple** la restricción (`K = 0,5348 < 0,5356`) — su `0,52255` es
> inalcanzable por 2 milésimas de `q⁺`. **El número correcto es `0,5224`.**

- [x] **4.1 Optimizar la ventana** — HECHO: `q⁺ = 0,570`, con la razón estructural
      (la restricción es `K(q⁺) ≥ ½+δ`, no un óptimo interior). Borrar de DB1 el
      paréntesis "para T2 alcanza `q⁺ = 0,56`": **es falso** (`K(0,56) = 0,5325`).
- [x] **4.2 Recalcular DB3** — HECHO (arriba). ⟹ **el enunciado de T2 pasa a `0,5224`**.
- [ ] **4.2bis El peel sin reparar mata T2**: con el overhead medido por el gate
      (0,13–0,46 bits/**escala** = 0,065–0,23 por vértice) el piso va de `0,52130` a
      **tasa negativa** ⟹ **T2 muere en el peor caso**. La reparación de DIC-B5(b)
      (1.4) **es obligatoria**, no cosmética.
- [ ] **4.3 La nota de re-entrada deja de ser cualitativa**: tiene un número que cumplir,
      **0,0287 bits de overhead por escala**. Adoptar 4.1 y 1.4 **antes** de escribirla — es
      lo que la vuelve holgada.
- [ ] **4.4 El enunciado de T2, con sus condiciones** (cuatro correcciones que un revisor mira primero):
      - **`T2 = 0,521` sale de una fila que NO llega**: con la contabilidad `t = 0,10` que
        el propio doc llama "EL ENUNCIADO", da `0,520946 < 0,521`; y con la ventana
        publicada el techo es `0,52013`. Citar la ruta DB3 **corregida**.
      - Enunciar como *"para todo `δ < δ*`, `f(n) ≥ (½ + δ′(δ))log₂n` con
        **`sup δ′ = 0,0224`**"* (ventana `q⁺ = 0,570`), no `"f(n) ≥ 0,521 log₂n"` a secas.
      - **El margen real sobre el piso de Ramsey es `+0,0019`**, y el mecanismo **se anula
        si la constante diagonal baja ~4 %**. No presentar "0,521 vs 0,5193" como margen.
      - **T2 consume el 94 % de `δ*`** ⟹ es **condicional a `δ ≥ 0,0336`**: cualquier
        pérdida de `δ` en el pase en limpio **mata T2 antes que a T1**. (Con 4.1 + 1.4 ese
        requisito baja a ~0,025 — ése es el argumento fuerte para adoptarlos.)
- [ ] **4.5 T2 es un COROLARIO de T1**, no un teorema independiente: el min-max exige
      `δ > g − ½ = 0,019290` **en la escala buena**, y ahí corre (RAM) entera. La línea de
      `RAM_cierre` §1 (*"companion incondicional — sin hipótesis de host"*) es correcta en
      **hipótesis** pero engañosa en **aparato**.
- [ ] **4.6** Cambiar la **razón** del entierro de "quitar gemelos de T1 vía bancos": hoy se
      justifica con un número que ya cambió tres veces; la justificación correcta es la
      identidad **`δ′ = δ ⟺ c = 0`**. Y decir que **DIC-B5 no abre la vía**.

---

## BLOQUE 5 — Notación (barato, y evita citar el lema equivocado)

- [ ] Fijar la tabla de notación **ANTES** de escribir. **Cuatro colisiones de nombre**
      detectadas; como mínimo, símbolos distintos para:
      - las **dos ventanas** (bancado vs escalas buenas),
      - los **dos "gemelos"** (acuerdo de Hamming vs `w̃` normalizado),
      - el **`t`** de `costo(t)` vs el `1−2ε₀` de DIC-B4,
      - el **`γ`** del layer-cake vs el `γ₀` del gap.
- [ ] Los nombres nuevos que sobreviven: `L2.2′`, `Δ`/`ε_D`, `θ_v`, `DIC-B1/B2/B3.1/B4/B5`.
      **Salen**: `ζ_v`/`γ_T` (se disuelven en `θ_v z_v`) y `W-max` (baja a corolario).

---

## BLOQUE 6 — Re-mediciones (VM, con criterios prefijados ANTES)

- [ ] **6.1 `l22_reparacion_vm.py` con `q` local** (`deg_{V∖L}/n`) — rehacer CC2 con la ley
      correcta `ℓη/n`.
- [ ] **6.2 E2T con `s = 1..9`** (hoy corre 1..4) y con la **ley por-vértices** como
      criterio. Es el test que decide si 1.3 cierra.
- [ ] **6.3 La vara**: la ruta C-S (perfil `k`-dimensional → escalar `Σ_w C(k,w)Λ_w`) pasa
      la vara con **11–15 % de margen**… **pero los `Λ_w` de `k=5,6` vienen de celdas que el
      propio log marca `noresu`**. ⟹ **Adoptar el objeto** (es el correcto, y la ruta a
      LM1+Frobenius es la buena), **pero NO vender que elimina el problema de resolución**
      hasta re-medir con celdas resueltas. Correr además el control twin a `k` grande.
- [ ] **6.4** Verificar el `m₀` del ensamble: la serie **es `o(1)`, pero el `m₀` es
      astronómico** (`≥ 2^45` con la cuenta escrita) y **domina el `n₀` del teorema**.
      Corregir el registro de método de `RAM_cierre` §4 (*"cinco cotas con constante ≈ 1"*
      no cubre esta rama).

---

## Orden de ejecución y criterio de salida

```
1. BLOQUE 0 completo            (hoy, mecánico)          — sin esto el repo miente
2. 1.5 (fijar ε₀) + 1.1 (L2.2′) + 6.1                    — desbloquea todo lo demás
3. 1.2 (MX) → 1.3 (séptimo piso) → 2.2 → 6.2             — el ítem más pesado
4. 1.4 + 4.1 + 4.2 + 4.3 + 4.4 + 2.1                     — cierra T2 de verdad
5. 2.3 + 2.4 + 2.5                                        — huecos restantes
6. BLOQUE 3 (simplificaciones) + BLOQUE 5 (notación)      — al escribir
7. 6.3 + 6.4                                              — antes de citar la vara y el n₀
```

**El manuscrito sale cuando**: Bloque 0 ✔, Bloque 1 ✔, Bloque 2 ✔ (los cuatro huecos
cerrados o degradados a hipótesis explícita en el enunciado), y 4.4 escrito con el
enunciado de T2 con sus condiciones. **Los Bloques 3/5/6 no bloquean** la salida, pero 6.3 sí bloquea
*citar la vara como evidencia*.

**Lo que este gate NO tocó** (sigue en pie sin objeciones): `ε₂(F) = Q(F)` — confirmada y
**más fuerte** de lo declarado (`β_c = T_c/n`, un renombre); la identidad L2.1; el valor
`Q ≤ 2·2^ℓ/n`; DIC-B3.1 y el punto diagonal de `ℛ` (legítimo, en la frontera, encogiendo
por `η > 0`); el anidamiento de DIC-B2; y el entierro de "quitar gemelos vía bancos"
(correcto, y ahora por la razón estructural).
