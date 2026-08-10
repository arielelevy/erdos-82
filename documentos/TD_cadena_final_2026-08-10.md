# La cadena final de (TD), y el único enunciado que queda — con el gap nombrado

**2026-08-10.** Después del Lema TD-DFT, (TD) se reduce a la capa mod-q. Esta nota
resuelve a qué exactamente, leyendo el estado real de `R2_capas_q_2026-08-08.md` (que es
mejor que su resumen en CLAUDE.md), y **nombra el único gap que queda**, que no es el que
yo esperaba. Etiquetas: **Probado / Reducción / ⚠ Gap nombrado**.

## 1. La cadena, corregida

```
(TD)  ⟸  |Θ| chico para O(y⁴) caracteres mod-Q        [Lema TD-DFT, probado]
      ⟸  Teorema Ψ-q                                   ★ YA PROBADO condicional a (H_w-q)
      ⟸  (H_w-q):  ĝ₁ de g_c en el piso whp
```

**Corrección de estado importante**: `R2_capas_q` §4 dice, textual,
*"Teorema Ψ-q (condicional a (H_w-q)) — **PROBADO**, misma composición que Ψ"*. Lo que
**falló** a `y=6` fue la *validación numérica* de `Ψ_q`, no el teorema, y la autopsia lo
separó limpio: baseline finito mal calibrado (independencia exacta da `Ψ₃ = 1.555`, no 1)
y `q=4` fuera del régimen de equidistribución a esa escala (`λ₄ = 0.707` converge a
escala no computable). **Y lo que sí se midió, se confirmó fino**: el perfil `(H_w, q=3)`
contra `√(λ₃^{2w} + piso²)` **sin un solo parámetro ajustado** — predicho
`0.520/0.286/0.188/0.153/0.148`, medido `0.524/0.279/0.189/0.160/0.153`; y el
contraejemplo elevado en **todo** `w` (estructura detectada).

⟹ **(TD) queda reducido a (H_w-q)**, no a "probar Ψ-q".

## 2. Cómo se disolvió el análogo mod-2, y qué transfiere

`(H̄-final)` (la versión mod-2) se disolvió **sin probarla**, por el perfil graduado
(`Hcola_layercake` §3bis): se sustituye la hipótesis por el perfil de la dicotomía,
porque `C_cake(t) + (c/2)log₂(1/t) ≥ c+4γ` **por construcción**, y la negación del perfil
a cualquier escala activa la rama boost.

Lo que transfiere sin cambios: el layer-cake sólo usa **el sesgo por coordenada** y la
potencia `ℓ ≥ y/2`. En mod-q el objeto análogo es `|ĝ₁|/M` (el balance del histograma de
los grados `ℤ_q`-pesados), y W1-q (**probado**, dos regímenes) entrega exactamente el
mismo tipo de cota: `|E| ≤ e√Y·exp(−Y(1−|ĝ₁|/M) + …)` en el régimen grueso, y el piso de
fluctuación `(γY/M)^{Y/2}` en el fino. **La aritmética del cake es la misma con `t := |ĝ₁|/M`.**

## 3. ⚠ El gap, nombrado — y no es el que yo esperaba

La sustitución del perfil funciona **si la negación activa la rama boost**. En mod-2 esa
traducción es transparente: `(H̄)` falla ⟹ XOR-módulo ⟹ el conjunto donde el XOR vale 1
está desbalanceado ⟹ **sesgo de densidad** ⟹ Lema 11. En mod-`q ≥ 3` el objeto que
aparece es distinto:

> `ĝ₁` grande ⟺ `Σ_{v∈c} t_v·A_v` **concentrada mod `q`** — que `R2_capas_q` §1 identifica
> con los **objetos `M_q` del arsenal modular**.

**Y la rama boost consume sesgo de DENSIDAD, no concentración modular.** Que una suma
pesada de filas esté concentrada mod 3 no dice, de entrada, que ningún par de conjuntos
tenga densidad `≠ ½`. Ése es el gap, y es el único que le queda a (TD):

> **(TD-MOD)** Concentración mod-`q` de `Σ_{v∈c}t_vA_v` sobre `u ∈ Ω`, con `|c| ≤ y+1`,
> ⟹ sesgo de densidad `t ≥ t_boost` en algún par de conjuntos de tamaño lineal.

Tres razones para creer que es alcanzable, y una para no darlo por hecho:

- **A favor (i)**: `A_{uv} ∈ {0,1}`, así que `g_c(u) = Σ_v t_v A_{uv}` está determinado por
  el **patrón de vecindad de `u` sobre `c`** — a lo sumo `2^{|c|}` valores. Concentración
  mod `q` del histograma es entonces un desbalance de los **átomos de Venn de `c`**, que
  es precisamente la clase de objeto que el pivote de prefijo convierte en candidato denso
  (`perfil_capas` §1).
- **A favor (ii)**: el proyecto ya tiene el diccionario en la otra dirección (`F = M_{q*}`
  es identidad, probada, 34.584 grafos): los objetos `M_q` **son** subconjuntos regulares.
- **A favor (iii)**: medido, el contraejemplo aparece elevado en **todo** `w` del perfil
  `(H_w,q=3)` — o sea que la estructura modular *sí* se ve en el mismo lugar donde la
  dicotomía la necesita.
- **⚠ En contra**: la "ruta modular" del proyecto tiene techo propio `ρ(n)` medido
  (`≈ 1`), y ese techo dice que la traducción modular↔densidad **no es gratis**. No se
  puede asumir; hay que escribir el paso, y `q = 4` además arrastra la sombra de la
  paridad (`λ₄ = 0.707`, recursa a la capa 2).

## 4. Estado

```
(TD) ⟸ O(y⁴) caracteres mod-Q                    PROBADO      Lema TD-DFT
Teorema Ψ-q condicional a (H_w-q)                PROBADO      R2_capas_q §4 (ya estaba)
W1-q (grueso + fino)                             PROBADO      Cauchy 2º orden
(H_w, q=3) medido contra √(λ₃^{2w}+piso²)        CONFIRMA     2–3 decimales, 0 parámetros
Aritmética del cake con t := |ĝ₁|/M              TRANSFIERE   §2
★ (TD-MOD): concentración mod-q ⟹ sesgo denso    ⚠ GAP        §3 — el único que queda
Ψ_q a y=6                                        NO VALIDABLE  autopsia: escala, no mecanismo
```

**La foto**: (TD) quedó colgando de **un solo enunciado**, y es uno **nuevo en su forma
pero viejo en su contenido**: el puente entre el arsenal modular (`M_q`) y el sesgo de
densidad que la rama boost consume. El proyecto tiene las dos puntas del puente
construidas —`F = M_{q*}` es identidad probada de un lado, el pivote de prefijo del
otro— y tiene medido el techo `ρ(n)` que dice que el puente **cuesta**. Ese es el trabajo.
