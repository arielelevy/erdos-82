# El eslabón 2, en su forma final: la familia ventaneada contra el XOR de las filas ancla

> **Qué es esto (26/08, cierre de la jornada).** Después de que la cadena del ensemble
> quedó completa (`vara_n1_tilt_2026-08-26.md` §4bis), lo único de investigación que queda
> en la vara es el lado host adversarial. Esta nota lo deja en su forma más corta — y
> muestra que **no es un objeto nuevo: es la familia (H_w) del aparato**, evaluada sobre la
> familia ventaneada.
>
> Etiquetas: **Probado (la identidad, 2 líneas) / Abierto (la cota, con estrategia nombrada)**.

## 1. La identidad — **Probado** (2 líneas; es la forma mod-2 de los pasos 1–3, ya verificados 0/809 por host)

Mod 2: `Σ_{i∈J₀}|N(i)∩F| = Σ_{u∈F} Σ_{i∈J₀} A_{iu} ≡ Σ_{u∈F} x_u`, con

```
        x  =  ⊕_{i∈J₀} r_i        (el XOR de las w filas ancla del host)
```

⟹ por celda, con el Lema η± y la constante de rebanada:

```
        T  =  ± Σ_{F ventaneado} (−1)^{|F ∩ supp(x)|}
```

**El objeto host de (1r′) es la correlación entre la familia ventaneada y el carácter de
UN XOR de `w` filas** — la familia `(H_w)` de siempre, el lenguaje nativo del aparato.

## 2. La tricotomía que esto ordena

1. **`x` sesgado** (`N₋ = |supp x|` lejos de `m/2`): eso ES un sesgo `(H_w)` del host en
   `J₀` — exactamente el cliente de la **rama boost/GNNW** (que ya está construida, margen
   8× — `TD_cierre`).
2. **`x` insesgado + familia libre**: `T_free = e_{k−w}(ε) = K_{k−w}(N₋; m)`, tasa
   `= |1−2N₋/m| + O(k/m)` — **ya probado** (Contraste de control, `TD_reparacion` §3).
   Chico gratis.
3. **`x` insesgado + ventana**: lo ÚNICO abierto — que la **ventana** (casi-regularidad
   interna, definida por ARISTAS de `G[R]`) no se correlacione con el **carácter** (que
   depende sólo de QUÉ vértices, no de aristas). Es el «resto» de `TD_cierre`
   («casi-regularidad ⊥ paridad»), ahora con las dos partes en su mínima expresión.

## 3. La estrategia para (3), nombrada — **Abierto**

Expandir la indicatriz de ventana en la base de caracteres de aristas (Krawtchouk/Fourier
sobre los indicadores de arista por vértice): el término libre da (2) [Krawtchouk en `N₋`,
chico]; **cada corrección es un sesgo `(H_{w'})` del host** (correlaciones entre paridades
de aristas y el carácter de vértices) ⟹ o todas chicas (rama unbiased ⟹ la vara) o alguna
grande (⟹ boost). Es la expansión tipo «molienda» (En-K′ / banda central) aplicada a la
ventana. Con el Lema (1r-indep): condicionado a las anclas la ventana es `G[R]`-medible y
el carácter es de selección de vértices — la expansión separa limpio.

Género de la evidencia ya en mano: hosts gnp miden tasa `≈ s_∞` (el valor del ensemble,
`½+o(1)` asintótico) y el único host que la infló (twin) tiene el sesgo (H) que la
tricotomía predice — el control discrimina exactamente en la dirección de (1)/(3).

### 3bis. La primera orden de la expansión, trabajada — y la controla maquinaria existente

Con `R` uniforme sobre `(k−w)`-subconjuntos y `W(R) = W̄·(1 + Σ_{u∈R} φ_u + órdenes ≥ 2)`
(`φ_u` = desviación local de propensión de ventana del vértice `u`, función afín de
`(deg_G(u), a_u, b_u, x_u-vecindades)`):

```
E[χ·W]/E[W]  =  E[χ]_libre  +  c(k,M)·K′-factor · Σ_u ε_u φ_u / M  +  (órdenes ≥ 2)
                 └ Krawtchouk(N₋),                └ EL ESTADÍSTICO DE PRIMER ORDEN
                   Probado, chico
```

⟹ el estadístico de primer orden es **`Σ_u ε_u φ_u`** — una forma bilineal
`x^T A·(pesos)`-tipo entre el carácter XOR y el campo de grados — es decir, exactamente el
género de cantidad que **`B_spec` / la banda central de `molienda` ya acotan en clase**
(y la corrección 1 del 21/08 devolvió `B_spec` a la cadena). ⟹ **el primer orden NO es un
objeto nuevo**; lo abierto de verdad es la convergencia de los órdenes superiores de la
expansión (el análogo host de En-K′), que es donde hay que trabajar.

## 3ter. El null de perfiles, testeado POR CELDA — el instrumento del término (3) — **Medido (PC-1/2/3 prefijados)**

`codigo/vara_1r_percelda.py`: para cada celda de un host fijo, `s_pred` usa SOLO los
perfiles ancla reales del host (internos `G[R]` ensemble-uniformes — el null que el
término (3) viola), sin parámetros; `s_med` es exacto. `k = 6, m = 96`, 24 celdas:

```
            mediana med/pred    corr(s_med, s_pred)    lectura
   gnp           1,01                 0,901            (PC-1) ✓ el null explica el host
                                                       sano CELDA A CELDA (0,90–1,15)
   twin          1,21                 0,410            (PC-2) ✓ el null queda corto
                                                       sistemático (hasta 1,44×):
                                                       EL EXCESO ES EL TÉRMINO (3)
```

⟹ en hosts insesgados los órdenes ≥ 2 de la expansión son despreciables (medido), y el
instrumento **ve** el término (3) exactamente en el host con estructura (H). La dicotomía
de §2 tiene ahora su detector cuantitativo de cero parámetros.

## 4. El mapa de la vara, al cierre del 26/08

```
ENSEMBLE COMPLETO (el enunciado de §41)     COMPLETO como reducción probada, tasa ½+o(1)
  1–6 álgebra exacta · 7 Beta · colapso ·   (escritura fina: Beta-tilteado, rango de w)
  Beta-tilteado + MW citado · envolvente L¹
  · η± · 8b con cita
HOST típico                                 = ensemble + LLN + 2º momento (n3, KSW-género,
                                            escritura); validado por el modelo de cero
                                            parámetros (0,7–5,9 %)
HOST adversarial                            ⟹ §2: tricotomía con (1) y (2) PROBADOS/
                                            construidos; queda (3): ventana ⊥ carácter,
                                            estrategia de expansión nombrada.  ★ ÚNICO
                                            ítem de investigación de toda la vara
ESCRITURA                                   Beta-tilteado fino · (n3) · los 6 ítems de
                                            ESTATUS §6 · LaTeX
CÓMPUTO                                     BigFloat k=32,48 corriendo (evidencia, no
                                            teorema)
```
