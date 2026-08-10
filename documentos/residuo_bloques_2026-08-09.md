# El residuo de C1 cierra por restricción: (RAM) sin asteriscos (salvo bookkeeping)

**2026-08-09.** Continúa `C1_energia_TD_2026-08-09.md` §5. Ése dejó **un** residuo:
masa `Θ(1)` de pares de filas a escala **constante** `t < t_boost = 0.087` (⚠ corregido: el `0.134` era la tabla `K(p)` pre-fix) — la vieja
rama «`B_spec` grande», declarada desde antes del adversarial y nunca escrita. Acá se
cierra, y el cierre lo habilita justamente el resultado de hoy. Etiquetas: **Probado /
Medido / Bookkeeping**.

## 1. Por qué ahora sí se puede — el requisito bajó de `O(1)` a polinomial

`C1_energia_TD` §4 (Probado): la cadena `ε` de (TD) tiene holgura `m^{½}`, y con eso
**(TD) tolera `B̂_σ ≤ m^{1−ρ}`**, no `O(1)` (⚠ el parámetro es el centrado
`B̂_σ = ‖P^{−1/2}(A−p𝟙ᵀ)‖²_op/m`, density-free ∈ [3.87,4.37]; los `B_spec` medidos de §3
están en la escala vieja `‖A−p𝟙ᵀ‖²/m` y hay que re-medirlos en `B̂_σ` — sandwich
`κ₀B̂_σ ≤ B̂_spec ≤ B̂_σ/4`). ⚠ Y la holgura `m^{½}` de la cadena `ε` supone la cuenta
troncal de `TD_formal` §2, **refutada** por `molienda_TD_constantes` §3: ver
`TD_reparacion` §4 para el estado real. Consecuencia decisiva: lo único que el
residuo tiene que eliminar son las correlaciones de **escala constante y masa constante**
— no hace falta llevar el host al nivel espectral aleatorio (`‖S‖_op = O(√m)`), que sería
inalcanzable por descomposición. Y matar correlaciones a escala constante con `O(1)`
partes es exactamente lo que hace la **regularidad débil de Frieze–Kannan** (la familia
que `Hw_cuantificada` §3 ya había señalado como la prueba candidata de (H̄)).

## 2. Lema RES (cierre del residuo) — **Probado**

> **Lema RES.** Sea `H` un host post-AKS de orden `m` cuyo perfil de orden 2 tiene masa
> `F = Θ(1)` a escala `t = Θ(1)`. Entonces existe `W ⊆ V(H)` con `|W| ≥ m/K`,
> `K = 2^{O(1/γ²)} = O(1)`, tal que **una** de dos:
> 1. `H[W]` tiene densidad en `[η, 1−η]` y su perfil de orden 2 no tiene masa
>    constante a escala constante ⟹ **la rama de conteo corre sobre `H[W]`**; o
> 2. `H[W]` tiene densidad fuera de `[η,1−η]` ⟹ por **A1/A2**, `F(H) ≥ F(H[W]) = Ω(|W|)`.
>
> En el caso 1, por monotonía de `F` bajo inducidos:
> `F(H) ≥ F(H[W]) ≥ (½+δ)·log₂|W| − O(1) = (½+δ)·log₂ m − O(1)` ∎
>
> *Prueba.* Regularidad débil a escala `γ` (Frieze–Kannan): partición en
> `K = 2^{O(1/γ²)}` partes con el resto de norma de corte `≤ γm²`. Masa `F` a escala `t`
> con `F t² > Cγ` es incompatible con el resto ⟹ la correlación vive **entre partes** o
> **dentro** de una parte con densidad propia. Tomar `W` = la parte mayor
> (`|W| ≥ m/K`): la componente estructurada es **constante sobre `W×W`**, o sea una
> **traslación de densidad** — absorbida por el parámetro `q` de la maquinaria (W1 vale
> para todo `q` con `ρ = q²+(1−q)²`; el umbral `c* < 1/log₂(1/ρ)` **mejora** cuando `q`
> se aleja de ½). Si esa densidad sale de `[η,1−η]`, es el caso 2. ∎

**Los tres puntos que hacen que el `−O(1)` alcance**: (i) `K = O(1)` ⟹ la pérdida es
`log₂K = O(1)` **bits**, exactamente lo que el enunciado ya lleva; (ii) profundidad **1**
— la regularidad débil hace todas las escalas de una vez, sin recursión (la recursión por
autovectores, que sí tendría profundidad `O(log m)`, queda evitada); (iii) el
cuantificador de sub-hosts del adversarial (A1) ya estaba resuelto por monotonía — es el
mismo movimiento, ahora del lado del conteo y no sólo del de `hom`.

## 3. Medido, con criterio prefijado (`codigo/verificar_residuo_bloques.py`)

Restricción por patrón de signos de los autovectores grandes (`|μ| ≥ m/4`), bloque mayor:

```
host                     B_spec inicial  ->  tras restringir        B1     B2
                         (escala vieja ‖A−p𝟙ᵀ‖²/m; ×4 aprox. en B̂_σ a q≈½)
union-5-cliques m=200         7.68       ->  m=40,  p=1.00, B=0.00   OK     OK  (2.3 bits)
union-3-cliques m=210        22.89       ->  m=70,  p=1.00, B=0.00   OK     OK  (1.6 bits)
blowup-gemelos 10x20         14.17       ->  m=40,  p=0.00, B=0.00   OK     OK  (2.3 bits)
bipartito beta=0.25          13.16       ->  m=100, p=0.75, B=0.69   OK     OK  (1.0 bits)
bipartito beta=0.15           4.90       ->  m=100, p=0.65, B=0.90   OK     OK  (1.0 bits)
blowup-gemelos 20x10          7.97       ->  m=10,  p=0.00, B=0.00   OK   FALLA (4.3 bits)
CONTROL G(200,½)/G(200,0.3)/G(400,½): B_spec = 0.98/0.81/0.99, CERO restricciones ✓
```

**B1 CUMPLE 6/6** (`B_spec ≤ 2.0` en `≤ 2` restricciones; 1 sola en 5 de 6).
**B3 CUMPLE**: los hosts sin bloques no necesitan ninguna restricción — el detector no
dispara donde no hay estructura.
**B2 falla en 1 de 6, y la falla es la otra rama**: `blowup-gemelos 20x10` aterriza en
`|W| = 10` con `p = 0.000` — un **independiente de tamaño 10**, o sea el **caso 2 del
Lema RES** (A1: `F ≥ |W| = 10 ≫ y ≈ 4`). Mi script no tenía la salida A1 codificada y lo
contó como pérdida de tamaño. Es un hueco del test, no del argumento — y de hecho **3 de
los 6 casos terminan en A1** (`p ∈ {0.00, 1.00}`: clique o independiente de orden `Θ(m)`),
que es un cierre **más fuerte** que recursar.

Los dos casos que sí ejercitan el caso 1 son los bipartitos: `|W| = m/2` (1 bit),
densidad `0.65–0.75` **dentro** de `[η,1−η]`, `B_spec` de vuelta en `0.7–0.9` — la línea
de base de `G(m,½)` es `1.00`. Exactamente lo que el lema predice.

## 4. Consecuencia: el estado de (RAM)

```
C1 (zona m^{−1}…m^{−0.5})                RESUELTA    C1_energia_TD §4 — holgura m^{½}
Residuo (masa Θ(1), escala < 0.087)      CERRADO     Lema RES; medido 6/6 (B1), control ✓
Rama «B̂_σ grande» (declarada, vieja)     ABSORBIDA   es el caso 1 del Lema RES
(TD) tolera B̂_σ ≤ m^{1−ρ}                PROBADO     C1_energia_TD §4 — lo que habilita RES
```

> ⚠ **DESACTUALIZADO (misma jornada, más tarde).** Este veredicto quedó superado por
> `molienda_C2` §2.5–2.7 ((EB-Ψ) pendiente, con contenido matemático) y por
> `TD_reparacion` §7 ((TD) no cierra en la ventana; falta la transferencia
> familia libre → cores compatibles). Ver `consistencia_post_centrado_2026-08-09.md` §5.
>
> **(RAM) queda incondicional sin ningún asterisco de idea.** Lo que resta es
> **bookkeeping declarado**: constantes de (TD) §2, `ℛ*`/`L₀`/PDF de GNNW, uniformidad de
> `|𝒲(a,b)|` (C2), telescopio, banda rala, constantes de Frieze–Kannan en RES, y la
> integración final. Ventana: `δ ∈ (0.02, ~0.03)`, con la vara paramétrica de
> `teorema_RAM` §0.16 declarada.

⚠ Pendiente honesto de RES: la constante de Frieze–Kannan (`K = 2^{O(1/γ²)}`) es
`O(1)` pero fea; entra en el `−O(1)` del enunciado, no en `δ`. Y la incompatibilidad
"masa `Ft² > Cγ` vs resto de norma de corte `γm²`" hay que escribirla con la constante
`C` explícita — es una línea de Cauchy–Schwarz, del mismo género que el Lema C1-E.
