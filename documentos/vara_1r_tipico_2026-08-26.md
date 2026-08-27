# (1r′) para hosts típicos: independencia condicional, el modelo de cero parámetros que clava lo medido, y el LEMA DEL COLAPSO que resuelve la advertencia de §9

> **Qué es esto (26/08, segunda iteración de la jornada).** El ataque cuantitativo a
> `(1r′)` (`vara_1r_eta_2026-08-26.md` §2). Salen: un lema de independencia **exacto**
> (§1), un modelo de **cero parámetros** que reproduce lo medido al 0,7–5,9 % y cuyo
> control **refutó mi primera atribución** (§2–3), la identificación correcta del límite
> `m → ∞` de la celda (§3), y el **Lema del colapso** (§5): la suma firmada de los tres
> Krawtchouks es el Krawtchouk global, para toda partición — que bajo `N = 1` hace la
> media condicional al ancla **independiente del ancla** y resuelve la advertencia de §9
> de `vara_krawtchouk` (la «tasa condicional creciente»).
>
> Etiquetas: **Probado / Cuenta / Medido (criterios prefijados) / Declarado**.

## 1. Lema (1r-indep) — **Probado** (dos líneas)

Fijado el host `G` y las **filas ancla** (las de `J₀ ∪ {a,b}`), para `R ⊆ V∖(J₀∪{a,b})`,
`F = J₀∪R`: `α, β, Δ, q`, `deg_F(i∈J₀)` (⟹ `sg`), y los bits `(a_u,b_u,J₀-ady)` de todo
`u` son funciones de las filas ancla + la identidad de `R`; lo único aleatorio en
`X_R = η_F·sg_F·1[compat]` son las aristas internas de `R`: **`X_R` es medible respecto de
`G[R]`**. ⟹ condicionado a las anclas, cores disjuntos son **independientes** (en
cualquier modelo de aristas independientes); cores que comparten `t` vértices dependen
sólo vía sus `C(t,2)` aristas. ∎

## 2. El modelo de cero parámetros — **Medido: clava lo medido al 0,7–5,9 %**

Por el Lema (1r-indep), `ν(perfiles de R, anclas de J₀) := E_{G[R]}[X_R]` es computable
**exacta** a `k = 6` (64 grafos internos × 3876 multiconjuntos de perfiles × 32 clases de
ancla). Simulando el proceso empírico de perfiles (`n ~ Multinomial(m−4, 1/16)`), sin
ajustar nada (`codigo/vara_1r_modelo.py`, criterios M-1/2/3 prefijados):

```
   m    ratio_pred    medido (48 celdas)    desvío
  48     0,122882        0,130568            5,9 %     (M-1) OK
  96     0,115897        0,115061            0,7 %     (M-1) OK
(M-2) pendiente log-log del modelo 48→96: 0,107   (la ley 1/√m habría dado 0,5)
(M-3) CONTROL sin fluctuación de perfiles: 0,113 / 0,110  — NO es ≪ lo medido
```

⟹ la descomposición es correcta (M-1), la caída lenta que el muestreo no podía decidir es
real (M-2), **y el control (M-3) refutó mi atribución**: el término dominante NO es la
fluctuación empírica de perfiles.

## 3. La lectura correcta: el límite de la celda es la MEDIA CONDICIONAL AL ANCLA — **Declarado + Cuenta**

⚠ Mi §2 de la primera versión de esta nota decía «el régimen firmado aparece a `m ~ 10⁵`».
**Falso, y el criterio prefijado lo cazó**: la celda tiene el ancla FIJA, así que por LLN
sobre perfiles su límite `m → ∞` no es la media firmada global del ensemble sino

```
        s_∞(ancla)  =  | E[X | ancla] | / P[compat | ancla]
```

— **una constante en `m`**, distinta por ancla. El modelo la computa: nivel `0,110`
⟹ tasa `0,576`, y el host midió `0,583` a `m = 96`. **Coinciden.** La cascada completa:

```
s_celda  =  s_∞(ancla)  +  O(k·σ_ν/√m)  [perfiles]  +  O(den^{−1/2})  [piso]
             constante        el 4–13 % residual         ya superado a m ≥ 44
```

⟹ `Λ_w`-host `→ E_anclas[s_∞²]` : **(1r′) típico se reduce a un objeto del ENSEMBLE — la
media condicional al ancla — más términos de segundo momento estándar** (género KSW 2008,
`candidato1_pro_concentracion.md`). Y la pregunta pasa a ser: ¿decae `s_∞` con `k`? Eso es
EXACTAMENTE la advertencia abierta de `vara_krawtchouk` §9 («la tasa de la cota
condicional CRECE `0,604 → 0,654` a `k = 4,5,6, tres puntos, y no puedo ir más lejos por
fuerza bruta»).

## 4. T2 vive en `k = Θ(log m)` — **Cuenta**

T2 (`f ≥ 0,5224 log₂ n`) busca regulares inducidos de tamaño `y ≈ 0,52 log₂ m` ⟹ el `k`
de la vara es `Θ(log m)`. Ahí los términos de error entran holgados: la vara pide
`0,94143^{k−w}` y `0,886^{−2k} = m^{0,091} ≪ m/k²`; `1/den ≪` todo salvo `w ≈ k`, donde el
consumidor real pondera por `den²` (`𝒞_w/𝒞_w^{tri} = Σden²s²/Σden²`) y las celdas ralas
entran con peso despreciable. ⟹ para hosts típicos **todo el peso de (1r′) cae en `s_∞`**.

## 5. ★★★ El Lema del COLAPSO — **Probado** (2 líneas) + verificado (21.980/21.980 en enteros)

> **Lema.** Para toda partición `k = M₀+M₁+M₂`, todo `m_j ≤ M_j` con `Σm_j = w`, todo `s`:
> ```
> Σ_{n₀+n₁+n₂=s} Π_j K_{n_j}^{(M_j)}(m_j)  =  K_s^{(k)}(w)
> ```
> **Prueba.** `Σ_n K_n^{(M)}(m) z^n = (1−z)^m(1+z)^{M−m}`; el producto de las tres clases
> es `(1−z)^w(1+z)^{k−w}`, cuyo coeficiente de `z^s` es `K_s^{(k)}(w)`. ∎

(`codigo/vara_kraw_colapso.py`: exhaustivo `k ∈ {6,9,12}`, todas las composiciones y todos
los `m, s` — **0 fallas sobre 21.980 en aritmética entera**.)

**Corolario (la media condicional firmada, bajo `N = 1`).** Con `p(n) ∝ Π_j C(M_j,n_j)` y
`κ(n) = Π_j K_{n_j}(m_j)/C(M_j,n_j)`, los binomiales cancelan y

```
   E_p[κ | ancla]  =  K_{s(ancla)}^{(k)}(w) / C(k, s(ancla))     PARA TODA PARTICIÓN
```

— **la media condicional FIRMADA no depende del ancla más que por `s`**, y es el
Krawtchouk global. Consecuencias, y las tres calzan con lo que el repo ya sabía:

1. **La advertencia de §9 queda resuelta bajo `N = 1`**: la tasa «creciente
   `0,604 → 0,654`» era el precio del `|·|` ADENTRO (la cota L¹ de `|κ|`, que §8 usaba por
   no tener el objeto firmado); el objeto firmado es Krawtchouk exacto y su tasa en la
   franja media (`w ≈ s ≈ k/2`) **decae a `½`** (la tabla de §2 de `vara_krawtchouk`).
2. **`w` chico**: `|K_s(w)|/C(k,s)` con `w` fijo decae sólo POLINOMIALMENTE en `k` ⟹
   cruza la vara — **y eso es exactamente el «`w = 1, 2` cruzan la vara pero son
   REGALABLES (`Λ_w ≤ 1` probado)»** que CLAUDE.md ya registra: `C(k,w)` chico los
   absorbe. La identidad reproduce el fenómeno conocido, no lo contradice.
3. `PARA_CERRAR_RAM` §7(a) había observado la coincidencia **promediada sobre `(a,b)`**
   («la cadena cierra consigo misma»); el lema es la versión **puntual por partición**,
   que es la que el límite host consume.

## 6. Dónde queda (1r′) después de esta iteración

```
(1r-indep) + LLN + 2º momento           el límite de la celda es s_∞(ancla), objeto del
                                        ensemble; términos de error estándar (KSW-género)
s_∞ bajo N = 1, ensemble puro           = |K_s(w)|/C(k,s): franja media → ½   PROBADO
                                        (colapso); w chico regalable (ya probado)
lo que FALTA, nombrado:
 (n1) N real: la suma firmada bajo el tilt suave de 8b (log N cuadrático, rango e^{O(1)}
      por MW) — un paso analítico concreto: tilt suave sobre suma Krawtchouk. ABIERTO.
 (n2) puro → completo: la estructura extra sólo agrega cancelación (F-2: medido 3–319×;
      η± exacto por el Lema η±). ABIERTO como cota, medido a favor.
 (n3) los pasos estándar del 2º momento: P(ambos compat | t) ≤ γ^t P², cola inferior de
      𝒞^tri, borde w ≈ k por ponderación den². ESCRITURA (género KSW).
 (n4) hosts adversariales: todo lo anterior es para aristas independientes; el host
      adversarial mueve s_∞ sólo moviendo sus estadísticas de perfiles ancla — objetos
      (H_w) — o la distribución de G[R] inducidos. Sigue siendo la dicotomía boost.
```

⟹ **(1r′) típico quedó reducido a (n1)+(n3)** — un paso analítico nombrado y escritura
estándar — **y la advertencia de §9 está resuelta bajo `N = 1`**. Lo adversarial (n4) es,
como siempre, la dicotomía: pero ahora con el término exacto que un host tiene que mover.

## 7. Mediciones de respaldo (k = 6, m creciente, 48 celdas donde importa)

```
   m    celdas   tasa_agg    piso      #F med
  32      12      0,594     0,549        103
  48      48      0,601     0,453        402
  64       8      0,601     0,384       2299
  96      48      0,582     0,304      12514
límite del modelo (ancla-condicional):  0,576      vara: 0,94143
```

Twin converge a gnp al diluirse (`0,73 → 0,61`): para mantener el control discriminante a
`m` grande hay que anclar `J₀` en pares gemelos (nota de instrumento, no de matemática).

## 8. Código y datos

```
codigo/vara_1r_modelo.py        el modelo de cero parámetros (M-1/2/3)
codigo/vara_kraw_colapso.py     el Lema del colapso, exhaustivo en enteros
codigo/vara_1r_host.py          las mediciones por host (corridas nj0=48)
codigo/resultados_funsearch/vara_1r_host_k6_nj48.json / vara_1r_modelo.log
```
