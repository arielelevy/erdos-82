# R2 (R-modulación): la identidad exacta mod-2 y el calco de la paridad — probado y medido

**2026-08-08 (noche, cierre de la pasada Gauss-rango).** Tercera pieza del frente:
cómo entran las frecuencias malas al conteo. Resultado: no hace falta un lema-modelo con
arcos — hay una **identidad exacta** de Fourier finito, el término de paridad y las
frecuencias malas son sus términos coherentes, y la predicción cuantitativa pasó el test
con criterio prefijado (error < 0.1 sobre una predicción de +1.0).
Etiquetas: **Probado / Medido / Abierto**.

## 1. Lema Mod-2 (identidad exacta) — Probado, tres líneas

Para `S` fijo de tamaño `y` con vector de grados `(deg_S(v))_{v∈S}` y patrón `ε ∈ F₂^S`:

```
2^y · 1[deg_S ≡ ε mod 2]  =  Σ_{c ⊆ S} (−1)^{c·ε} · (−1)^{Q_c(S)},
Q_c(S) = e_G(c, S∖c)  (aristas cruzantes de la partición de S)
```

*Prueba.* Expandir `Π_{v∈S}(1+(−1)^{deg_S(v)−ε_v})/2` y usar
`Σ_{v∈c} deg_S(v) = 2e(G[c]) + e_G(c, S∖c) ≡ Q_c(S) mod 2`. ∎

Promediando sobre `S`: cada patrón de paridades del vector de grados es una suma de
**sesgos de particiones**. Los términos **coherentes** (la misma `c` como función de `S`,
para todo `S`) sobreviven al promedio; los demás se lavan:

- `c ∈ {∅, S}` (partición trivial): aporta `1 + (−1)^{|ε|}` — **el término de paridad
  ya conocido**: baseline 2 para el patrón todo-par, y 0 para todo-impar con `y` impar
  (la masa se duplica o se mata: el `[y par]·log 2` de `(*)`).
- **Cada frecuencia mala `a` del host** (vía `c = S∩a`, y su gemela `c = S∖a`): aporta
  `±2σ` con `σ = E_S[(−1)^{e_{B_a}(S)}]` para el patrón par, y `±2ξ` con
  `ξ = E_S[(−1)^{|S∩a| + e_{B_a}(S)}]` para el impar.

> **Corolario (modulación aditiva).** `K` frecuencias malas con sesgos `σ_1,…,σ_K` mueven
> las probabilidades mod-2 del vector de grados en a lo sumo `2Σ|σ_j|` **aditivo** sobre
> el baseline 2. El conteo queda positivo mientras `Σ|σ_j| < 1` — las malas modulan,
> no obstruyen. Es exactamente el mecanismo de la paridad (`σ = 1`, el caso extremo que
> sí mata targets, y que la ventana 1 ya evade).

## 2. El test con criterio prefijado — CUMPLE, clavado

Host contraejemplo (bloque `A₀×Y` completo + aleatorio en clases; una frecuencia mala
`a = 1_{A₁}` con `σ ≈ +0.5` y `ξ ≈ +0.5` — calculado antes de correr) contra host control
(bloque cruzante aleatorizado, sin malas). Criterio fijado antes: diferencias
contraejemplo − control de `2^y·P(patrón)` en `[0.6, 1.4]` (predicción `+2σ = +1.0`).
Conteo **exacto** (`codigo/contar_modulacion.py`, las `C(24,8) = 735.471` `S`, `y = 8`):

```
                 2^y·P(todo par)   2^y·P(todo impar)   σ         ξ
contraejemplo        2.917             3.044         +0.500    +0.500
control              2.013             2.036         +0.001    +0.002

dif_par   = +0.903   pred +1.001   CUMPLE
dif_impar = +1.008   pred +1.001   CUMPLE
```

Tres lecturas: (i) la modulación aditiva es **cuantitativamente exacta** (error ≤ 0.1
sobre +1.0); (ii) el control clava el baseline teórico 2 — los términos incoherentes
suman `< 0.04` incluso a `m = 24`: el lavado es real, no asintótico; (iii) `σ` y `ξ`
medidos coinciden con lo calculado a mano (+0.500 ambos).

## 3. Lo que queda — Abierto

```
Lema Mod-2 (identidad + coherentes)       PROBADO   exacto; verificado con criterio prefijado
(R-count): #malas y Σσ chico sin           CONJETURA  la pieza que falta del motor
   casi-módulos
Transfer a cocientes ventana-1 / CLT       ABIERTO   la modulación aditiva pasa a los
   completo                                          cocientes si las fases no conspiran;
                                                     bookkeeping del ensamblaje
Marginalización de localizadas             ESQUEMA   sin cambios
```

**La foto del frente Gauss-rango tras la noche**: G1 (spread) **probado** · R1
(estructura lineal de las malas, paridad = centro) **probado** · puente malas ⟺
casi-módulos **probado** · modulación aditiva (calco de la paridad) **probado y medido
clavado**. Queda UNA pieza matemática nueva — **(R-count)** — y el ensamblaje. El patrón
del proyecto se repite: lo que era "una dicotomía difusa con esperanza" a la mañana es a
la noche "un conteo concreto que falta, con el ejemplo canónico a favor".
