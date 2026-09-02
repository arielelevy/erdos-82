# (RB) Rareza de sesgos de TODO orden desde (H2), y la cuasi-aleatoriedad k-local que el switching necesita — RETRACTACIÓN del §6 de `lema_host_casi_regular`

> **Qué es esto (02/09, tarde).** Ariel eligió intentar el «lema de Ramsey cuantitativo
> nuevo» que `lema_host_casi_regular` §6 declaraba necesario. Al plantearlo con precisión
> resultó que **no hace falta un lema nuevo**: la rareza de sesgos de todo orden `j ≤ k` con
> exponente `> c` sale de la hipótesis espectral **(H2)** vía tres piezas que el repo YA
> TIENE (Lema En-K, Corolario W1, Lema C1-E-c), y su corolario por Parseval es exactamente
> la uniformidad `k`-local de conteos de patrones que el switching de (L-marg) consume.
> ⚠ **El §6 de `lema_host_casi_regular_2026-09-02.md` está RETRACTADO**: usaba sólo el
> layer-cake y olvidó que (H2) es hipótesis de T1/T2 (`DEF_host_preprocesado`, `ESTATUS`).
> El paso que falta vuelve a ser TÉCNICO (switching agregado, género MW), no estructural.
>
> Etiquetas: §1 **Probado (rederivación de piezas del repo con USO nuevo)** · §2 **Probado
> (Parseval, identidad exacta + verificada)** · §3 **Cuenta** · §4 **Reducción / lo que
> falta**. Código: `codigo/rareza_sesgos_H2.py` (criterios RB-1..4 prefijados; RB-1 0 fallas
> en enteros, RB-2 cota ≥ medido en 19/19 `(host,j)`, RB-4 identidad a `1e−15`).

---

## 1. (RB): rareza de sesgos de todo orden — **Probado** (En-K + W1 + C1-E-c)

`σ = 1 − 2A ∈ {±1}^{m×m}`, `bias_J := (1/m) Σ_u Π_{i∈J} σ_ui` para `J ⊆ V`, `|J| = j`.
`N_uv := |N(u) Δ N(v)|` (Hamming entre filas), `β_uv := 1 − 2N_uv/m = (σσᵀ)_uv/m` (el sesgo de
orden 2 = correlación entre filas).

> **Identidad (Lema En-K, `molienda_RAM` §1; re-verificada 0 fallas en enteros).**
> ```
>        Σ_{|J|=j} bias_J²  =  (1/m²) Σ_{u,v} K_j(N_uv; m) ,      K_j(N;m) = [z^j](1+z)^{m−N}(1−z)^N .
> ```
> *Prueba.* `bias_J² = m^{−2}Σ_{u,v}Π_{i∈J}σ_uiσ_vi` y `Σ_{|J|=j}Π_{i∈J}τ_i = e_j(τ) = K_j(#{τ_i=−1}; m)`. ∎

> **Cota (Corolario W1 del repo, `R2_w1_slice`/`TD_cierre` §2.2, sin hipótesis).**
> `|K_j(N;m)|/C(m,j) ≤ e√j·e^{j²/(m−j)}·max(|β|, √(2j/m))^j`, `β = 1 − 2N/m`.

> **(H2) (Lema C1-E-c, `C1_energia_TD` §3, vigente):** `Σ_{u≠v} β_uv² ≤ ‖σσᵀ‖_F²/m² − 1 ≤
> ‖σ‖_op²·m/m² ... `; en la base centrada, `μ₂^c = E_{u≠v}[(β^c_uv)²] ≤ (B̂_σ − 1)/(m−1)` con
> `B̂_σ = ‖Σ‖²_op/m` y **(H2): `B̂_σ ≤ m^{b₀}`, `b₀ = 0,20`**.

> **Lema (RB).** Bajo (H2), para todo `2 ≤ j ≤ k` con `j² = o(m)`:
> ```
>   avg_{|J|=j} bias_J²  ≤  1/m  +  e√j·(1+o(1))·[ (2j/m)^{j/2} + E_{u≠v}|β_uv|^j ]
>                        ≤  1/m  +  e√j·(1+o(1))·[ (2j/m)^{j/2} + μ₂ ]
>                        ≤  m^{−(1−b₀)}·e√j·(1+o(1))            (j ≥ 3; para j = 2 idem sin el (2j/m) )
>   ⟹  frac{ |J|=j : |bias_J| ≥ t }  ≤  e√j·m^{−(1−b₀)} / t²        (Markov).
> ```
> *Prueba.* Diagonal `u = v`: `K_j(0;m) = C(m,j)`, aporta `1/m`. Fuera de la diagonal, W1 con
> `max(|β|,√(2j/m))^j ≤ (2j/m)^{j/2} + |β|^j` y `|β|^j ≤ β²` (`|β| ≤ 1`, `j ≥ 2`); la suma
> `E_{u≠v}β² = μ₂` es la del Lema C1-E-c. ∎ (La versión centrada por columna separa el término
> coherente `(1−2q)^{2j} ≤ 0,088^{2j}`, irrelevante para `t` constante.)

⟹ **`C'(t) = 1 − b₀ = 0,80 > c = 0,52` para todo `t` constante y todo orden `j ≥ 2`.** Esto es
lo que `lema_host_casi_regular` §6 pedía como «lema de Ramsey cuantitativo nuevo»; no es nuevo
ni es de Ramsey: es (H2). (El repo lo tenía como «En-K + W1: toda la energía colapsa al
perfil de orden 2» y «C1-E-c mata toda masa polinomialmente rara», `teorema_RAM` §0.17, usado
para la H-cola; el uso para la vara no estaba hecho.)

**Verificado** (`rareza_sesgos_H2.py`): identidad exacta 0 fallas (`m ≤ 14`, `j ≤ 5`);
cota ≥ medido en 19/19 `(host, j)` para gnp `m = 28, 48`, adversarios `m = 28, 32`, twin
(`j = 2..5`); `avg·m ≈ 1,00` en gnp (puro diagonal), `1,0–2,3` en hosts estructurados. ⚠ A
`m ≤ 48` la cota es floja (`√(2j/m) ≈ 0,6`): su contenido es asintótico.

## 2. Corolario: cuasi-aleatoriedad k-local de los conteos de patrones — **Probado (Parseval)**

Para `S ⊆ V`, `|S| = s`, y un patrón `π ∈ {0,1}^S`, sea `N_S(π) := #{u : A_{u·}|_S = π}`.

> **Identidad (Parseval; verificada exacta `1e−15`).**
> ```
>   (1/2^s) Σ_π ( N_S(π)/(m/2^s) − 1 )²   =   Σ_{∅≠J⊆S} bias_J² .
> ```
> ⟹ el **RMS relativo** de los conteos de patrones sobre `S` es `√(Σ_{J⊆S} bias_J²)`.

> **Corolario (k-local RMS).** Promediando sobre `S` uniforme de tamaño `s = k+2`:
> ```
>   E_S[ Σ_{∅≠J⊆S} bias_J² ]  =  Σ_j C(s,j)·avg_{|J|=j} bias_J²  ≤  2^s·( 1/m + e√s·m^{−(1−b₀)} )
>                              ≈  m^{c−1} + m^{c+b₀−1}   =   m^{−0,48} + m^{−0,28}      (c = 0,52, b₀ = 0,2)
> ```
> ⟹ para todo `S` salvo una fracción `m^{−0,14}`, los conteos de patrones sobre `S` son
> uniformes en RMS relativo `≤ m^{−0,07}` (Markov); con más margen si se pide menos.

**La condición es `c < 1 − b₀`**: `2^{k+2} ≪ m^{1−b₀}`. Con `c = 0,52` y `b₀ = 0,20` hay
`0,28` de margen en el exponente. ⚠ A `m ≤ 48` no se ve nada de esto: `2^{k+2} = 256 > m`
(menos de un vértice por patrón, RMS medido `≈ 3`), la trampa del `m` chico en su forma más
literal. Lo que se verifica a `m` chico es la IDENTIDAD, no la pequeñez.

## 3. Qué le da esto al switching de (L-marg) — **Cuenta**

El switching de `lema_host_casi_regular` §3.3 (`R → R − x + y`, `y` con el patrón de `x` sobre
`F∖x ∪ {a,b}` salvo bits `i` y `u`) necesita, para el conteo doble, que **el número de `y`
disponibles ≈ (M − d_i)/2^{k+1}** (forward) y **≈ d_i/2^{k+1}** (backward), uniformemente sobre
los `(x,u)`. Con el corolario de §2 sobre `S = F∖x∪{a,b}∪{i}`: para `S` típico los conteos
son uniformes en RMS `m^{−0,07}`; el conteo doble suma sobre `≈ r²/4` patrones, y la
desviación agregada queda controlada por la RMS. ⟹ `ρ̃_i = ρ_i^{libre}·TILT·(1 + O(m^{−0,07}))`
para las celdas típicas, con el `TILT = O(1)` de §3.3 (`≈ 1` en casi-regular a densidad `½`).

## 4. Estado tras esta nota — y lo que falta, nombrado

```
(RB) rareza de sesgos de todo orden, C' = 1 − b0 > c        PROBADO (En-K + W1 + C1-E-c + (H2))
k-local RMS-uniforme para S tipico                          PROBADO (Parseval + Markov), si c < 1 − b0
(L-marg) mecanismo (dos puntos en el valor clavado)         PROBADO (libre) + MEDIDO 13/13 (compatible)
(L-marg) switching agregado con la entrada de §2            ESQUEMA — lo que falta escribir:
   (a) la seleccion: los patrones que el conteo doble consume son los de x ∈ R (un core
       compatible), no patrones al azar; hay que mostrar que la RMS sobre S tipico controla
       tambien esos (o promediar sobre x, u como MW)
   (b) el TILT (r−ℓ')p_int/(ℓ(1−p_int)) acotado O(1) y ≈ 1 en casi-regular
   (c) el empalme celdas tipicas / celdas atipicas (masa m^{-0,14}) en el layer-cake
(L-corr) = (H1)/(H_2); misma maquinaria a segundo orden      ABIERTO (forma dicha)
```

★ **Balance del día para «probar RAM»**: la evaluación de viabilidad de la mañana estaba
equivocada por un olvido de hipótesis. Con (H2) la cadena de la vara del lado host queda
**REDUCIDA a un switching agregado con entradas probadas** — el mismo género de lema que el
repo ya escribió para el ensemble (n3 §3bis, fibras). No hay obstrucción estructural
identificada. La etiqueta de T2 no cambia hasta que ese switching esté escrito y gateado.
