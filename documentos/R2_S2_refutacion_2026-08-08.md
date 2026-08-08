# R2: el Lema S2 es FALSO — refutado con certificado en la re-derivación en frío

**2026-08-08 (noche).** La re-derivación en frío prescrita en el plan (antes de construir
el ensamblaje de R2) dio resultado dispar: el **Lema E resiste** tal como está (con una
nota de borde), y el **Lema S2 queda REFUTADO** — con contraejemplo mínimo, refutación
masiva en grafos chicos, y el error de la prueba localizado en un paso concreto. El
**objetivo** de R2 (sesgo chico en el régimen `y ≪ m`) sobrevive medido: murió el atajo,
no el programa. Etiquetas: **Probado / Refutado / Medido / Abierto**.

## 1. Lema E — re-derivado, RESISTE (Probado)

La cadena completa se re-derivó desde las definiciones: la identidad `D(c, z_a) = m − D(a,c)`
es exacta (Lema P), el triángulo da `D(u,v) ≤ 2(1−x*)m < x*m` para `x* > 2/3`, y los
`ζ`-pobres quedan confinados a `close(a) ∪ {a}`, de tamaño `≤ ζm + 1`. Sin cambios.

⚠ Nota de borde: en `ζ = 1/2` **exacto** el paso `1 − ζ − 2/m ≥ ζ` falla por `O(1/m)`.
Enunciado limpio: vale para `ζ ≤ 1/2 − 1/m`, o con cota `ζm + 3` en `ζ = 1/2`. Ninguna
aplicación lo toca (todas usan `ζ < γ₀` con margen `Θ(1)`), pero en la redacción final
hay que escribirlo así.

## 2. Lema S2 — REFUTADO (con certificado)

El enunciado era: `|E_{|S|=y}[(−1)^{e_B(S)}]| ≤ E[Π_j g_j]`, `g_j = |1 − 2π_j(S_{j−1})|`.

**El error de la prueba.** El paso «`|E[XY]| ≤ E[|X|·|E[Y|ℱ]|]` itera» **no itera**. Al
pelar el paso `y`, los signos anteriores quedan en valor absoluto (`|Π_{j<y}(−1)^{L_j}| = 1`)
y la torre entrega **un solo factor**: `|E[(−1)^{e_B(S)}]| ≤ E[g_y]`. El producto de los
`g_j` exigiría que el sesgo condicional del paso `j` no se correlacione con los signos
anteriores — y sí se correlaciona. Contraejemplo abstracto de dos pasos: `X₁ = ±1` justo,
`X₂ = X₁`: `E[Π g] = 0` pero `E[X₁X₂] = 1`. Los sesgos por paso pueden anularse mientras
el signo total queda determinista.

**Contraejemplo con certificado: `B = C₅`, `y = 4`.** Todo 4-subconjunto del 5-ciclo
induce `P₄` (3 aristas, impar) ⟹ `(−1)^{e_B(S)} = −1` siempre ⟹ **LHS = 1**. Pero tras
exponer un vértice, sus 2 vecinos entre los 4 restantes dan `π₂ = 1/2` ⟹ `g₂ = 0` en toda
cadena ⟹ **RHS = 0**. Violación máxima posible.

**Refutación masiva** (`codigo/refutar_S2.py`, LHS exacto por enumeración, RHS exacto por
DP sobre prefijos):

```
m=4  exhaustivo (64 grafos, y=3,4)          76/128   violaciones   peor: LHS 1.000 vs RHS 0.111
m=5  exhaustivo (1024 grafos, y=3,4,5)    2744/3072  violaciones   peor: LHS 1.000 vs RHS 0.000
m=6  muestra p=½ (3000 grafos, y=3..6)   10328/12000 violaciones
m=7  muestra p=½ (500 grafos, y=4,5,6)    1391/1500  violaciones
```

No es una patología: la desigualdad es falsa **genéricamente** (85–90 % de los casos).
El mecanismo del contraejemplo es otra vez **paridad/retículo**: `e_B(S)` puede ser
constante mod 2 sobre el slice mientras todos los sesgos por paso se anulan.

## 3. El objetivo de R2 sobrevive en el régimen real — Medido

`|E_{|S|=y}[(−1)^{e_B(S)}]|` por Monte Carlo, 400k muestras/punto (error estándar ~0.0016),
`codigo/medir_sesgo_slice.py`:

```
                G(m,½)      C_m        K_m
m=24 y=6       +0.0010    −0.0089    −1.0000
m=24 y=8       −0.0006    −0.0008    +1.0000
m=24 y=10      −0.0011    −0.0003    −1.0000
m=32 y=6       +0.0007    +0.0363    −1.0000
m=32 y=8       +0.0042    −0.0009    +1.0000
m=32 y=10      +0.0015    −0.0004    −1.0000
```

- `G(m,½)` (sin gemelos whp): sesgo **indistinguible de 0** — el enunciado que R2 necesita
  es plausible donde lo necesita.
- `K_m` (gemelos totales): `(−1)^{C(y,2)}` **exacto** (=−1,+1,−1 para y=6,8,10 ✓) — el caso
  degenerado es exactamente el que la rama **rango/gemelos ⟹ A1** absorbe. La dicotomía
  del programa apunta bien.
- `C_m`: ruido salvo `m=32, y=6` (+0.036): host ralo, el régimen que la **banda rala** ya
  aísla como costura aparte.

## 4. Consecuencia para el plan de ensamblaje

El orden viejo — (1) fairness-whp, (2) `w=1` riguroso, (3) interacciones, (4) M2-min —
tenía a S2 como paraguas exacto arriba de todo. Sin S2:

- **Lo que queda en pie sin tocar**: el caso `w = 1` (producto directo sobre el ground
  set, elemental, nunca usó S2) y la contabilidad por coordenada como **heurística** de
  presupuesto (`Σ_w C(y,w)(1−2η)^{yw}` converge con margen).
- **Lo que NO se puede reparar localmente**: ninguna cota de tipo "producto de sesgos por
  paso" es cierta — el contraejemplo mata a toda la familia. La versión válida de un
  factor (`|E| ≤ E[g_y] ≤ (1−2η) + P(unfair)`) da una constante, y el CLT local necesita
  `2^{−Θ(y)}`: **insuficiente por diseño**, no por falta de trabajo.
- **La ruta que queda**: el **motor Gauss-rango** (`R2_gauss_rango_2026-08-08.md`) — el
  decaimiento del sesgo cuadrático es un fenómeno **algebraico** (rango F₂ / gemelos de
  filas), no de martingala. El contraejemplo lo confirma: la única obstrucción que aparece
  es estructural (K_m, paridad), y ésa ya tiene dueño (A1).

**Orden corregido**: (1) `w = 1` riguroso en el slice (elemental, en pie); (2) sesgo
cuadrático vía Gauss-rango — cuantificar `|E[(−1)^{Q_B(S)}]| ≤ f(rango_{F₂}(B), y, m)` en
el slice, con la degeneración de filas gemelas explícita; (3) interacciones/covarianza;
(4) ensamblar M2-min. El paso (2) es ahora el cuello de botella único.

## 5. Estado

```
Lema E (auto-cota de pobreza)             PROBADO     re-derivado en frío; nota de borde ζ=1/2
Lema S2 (supermartingala de exposición)   REFUTADO    C₅/y=4: LHS=1, RHS=0; falso genéricamente
Objetivo de R2 en régimen y ≪ m           MEDIDO      G(m,½): |sesgo| < 0.005; K_m: ±1 → A1
w=1 en el slice                           PROBADO     misma noche: Lema W1 (Krawtchouk+Cauchy),
                                                      R2_w1_slice_2026-08-08.md, 0/560 violaciones
Sesgo cuadrático (pieza central de R2)    ABIERTO     única ruta: motor Gauss-rango (algebraico)
```

**Lectura**: la disciplina de re-derivar antes de construir pagó — el ensamblaje de R2 se
iba a apoyar en una desigualdad falsa. El programa no pierde el objetivo (medido, vivo) ni
la dicotomía (K_m confirma que la excepción es la de A1); pierde el atajo probabilístico y
queda obligado a la ruta algebraica, que ya estaba nombrada como motor.
