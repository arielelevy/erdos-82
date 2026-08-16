# Definición del host preprocesado: el término que el Teorema 1 usa y que no estaba definido en ningún lado

**2026-08-16.** El gate del manuscrito encontró que *"host post-normalización"* (o
*"post-AKS"*) aparece en el enunciado del Teorema 1 y en **cinco documentos internos**
—`banda_rala`, `BOOST_ES`, `consistencia_post_centrado`, `DIC_B1B2`, `DIC_Hfinal`— **cada
uno asumiendo una versión distinta, y ninguno definiéndolo**. Esta nota lo fija.
Estado global: `estado_2026-08-09.md`.

## Definición (el preprocesamiento, en cuatro pasos)

> **Definición.** Dado `G` de orden `n`, el **host preprocesado** `H = H(G)` es el
> resultado de aplicar, en este orden:
>
> **(P1) WLOG de densidad** (Lema COMP). Como `F(G) = F(Ḡ)`, se toma el complemento si
> hace falta para tener `q̄ ≥ ½`; el rango operativo queda `q̄ ∈ [½, 0,544]`.
> **(P2) Normalización de grados** (Alon–Krivelevich–Sudakov). Se extrae un inducido
> `(1+ε)`-casi-regular de tamaño `γ·n`. ⚠ **`γ = γ(ε, p)` depende de la densidad, no sólo
> de `ε`** — por eso este paso va **después** de (P1) y no antes, que es como estaba
> escrito hasta el 16/08. El Teorema 1.2 de AKS pide `densidad ≥ p` y entrega
> `γ = ½(ε/6)^{144ln(1/p)/ε²}`; la versión general sin densidad (su Teorema 1.3) da sólo
> `n^{ε²/(250ln(1/ε))}`, **insuficiente para nosotros**. Con `p = ½` garantizado por (P1):
>
> ```
>  ε      exponente 144ln2/ε²      log₂(1/γ) = costo en bits
> 0,20         2 495                1,23·10⁴
> 0,14         5 093                2,76·10⁴
> 0,10         9 981                5,90·10⁴
> ```
>
> **Costo**: `log₂(1/γ)` bits, una sola vez — absorbido en el `o(log n)` **asintóticamente**,
> pero ⚠ **es un segundo generador del `n₀`**, del mismo orden que el layer-cake
> (`log₂n₀ ~ 2,5·10⁴`), y hay que declararlo como tal: el umbral del enunciado es
> `log₂n₀ ≳ max(layer-cake, log₂(1/γ))`, no sólo el layer-cake.
> **(P3) Ventana de grados.** Se mantiene `deg(v)/m ∈ [q⁻, q⁺]` para todo `v` por la
> dicotomía barata: si una fracción `≥ 1/log²m` cae fuera, la rama estructural cierra la
> escala; si no, se borran (costo `O(1/log²m)`, acumulativo con corte).
> **(P4) Re-centrado por pares** (F-recentrado). Se estima el perfil de densidad del
> propio host (identificable desde los grados) y se re-centra por pares, entregando
> `B_spec ≤ m^{b₀}`. **Costo: cero bits** — no borra vértices. (⚠ `b₀`, bautizado el
> 16/08, **no** es el `ε₀` de gemelos: ver `b0_y_H2_escala_2026-08-16.md`.)
>
> Sobre `H` así construido se definen los estadísticos con **centrado por columna**:
> `q_v :=` densidad empírica de la columna `v` **sobre la población que se promedia**.

## Las dos hipótesis de host, sobre `H`

Ninguna de las dos la entrega el preprocesamiento; **las dos son hipótesis**:

- **(H1) gap de gemelos**: `⟨z_u, z_{u′}⟩ / n ≤ 1 − 2ε₀` para todo par `u ≠ u′` de la
  población, **de un solo lado**, con `n` el tamaño de esa población. ⚠ **El divisor es
  `n`, no `m`** — la población es `V∖L`, y con `/m` la normalización no es la que usan las
  identidades. *(Unificado acá; algunos documentos internos escribían `/m`.)*
- **(H2) clase espectral**: `B_spec = λ_max(X̃)²/m ≤ m^{b₀}`, con `b₀ = 0,20` y `X̃` la
  matriz **re-centrada** (sobre la de signos es falsa: spike `Θ((2q̄−1)²m)`). Y se pide
  **por escala** —`(H2_i)`—, re-establecida por el corte, no heredada.

⚠ **(P4) apunta a (H2) pero NO la garantiza**: el re-centrado la restablece en los
regímenes medidos (`η ≤ 0,15`, energía de 75,8 a 3,99), pero **no hay teorema** que diga
que siempre lo logra. Por eso (H2) figura como hipótesis y no como consecuencia del
preprocesamiento — es la corrección que el gate obligó a hacer.

## Qué asumía cada documento (y por qué había que unificar)

```
banda_rala           "post-AKS (1+ε₀)-casi-regular de grado d"        → sólo (P1)
BOOST_ES             "denso en las dos direcciones (post-AKS)"        → (P1)+(P2)
consistencia §W4     "post-AKS: p_v ∈ [η,1−η], p̄ ≤ ½ WLOG"            → (P1)+(P2), otra ventana
DIC_B1B2 §2quater    "el host post-AKS" (para el ciclo de bancos)      → (P1), sin (P4)
DIC_Hfinal           "el host post-AKS es C-Ramsey"                    → (P1), + una propiedad
```

⟹ **cinco lecturas distintas del mismo término**, y el Teorema 1 lo usaba sin decir cuál.
Con la definición de arriba, todas quedan cubiertas: las cuatro primeras son prefijos de
`(P1)–(P4)`, y la quinta (`C-Ramsey`) es una **consecuencia** del enunciado que se está
probando, no parte del preprocesamiento — **no debe figurar en la definición** (sería
circular).

## Lo que falta

- Fijar el valor de `ε` en (P2) y el de `[q⁻,q⁺]` en (P3) de forma consistente con la
  tabla de notación (hoy la ventana de bancado y la operativa son distintas **a
  propósito**, y eso hay que decirlo en la definición). ⚠ La elección de `ε` **no es
  gratis**: mueve `log₂n₀` por un factor `4,8×` entre `ε = 0,20` y `ε = 0,10`.
- Verificar que `(P3)` y `(P4)` conmutan, o fijar el orden como parte de la definición
  (hoy está escrito el orden, sin justificarlo).
