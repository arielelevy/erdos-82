# La contabilidad del ensamble por bloques: steering `Θ(√ω)` y endgame en `½ln b`

> ⚠ **El consumidor de esta contabilidad cambió (21/08, `documentos/GATE_paperB_2026-08-21.md` A1)**: la arquitectura **no
> reemplaza el ingrediente (A)** (pide conteo, entrega existencia). La contabilidad de
> exponentes sigue siendo correcta *dado* que se resuelva qué la consume. ⚠ Y el equilibrio
> del steering (`Φ* = n²σ₁²/8lnN`) es una **heurística de valor extremo**, no un teorema.

> **Qué es esto.** El ítem 3 del plan de `R1_PR_bloques` §6: la contabilidad completa de
> exponentes de la arquitectura `(N1)+(N2)+(N3)`, ANTES de invertir en pruebas. Resultado: **los
> exponentes cierran con el mismo margen `log m/log log m` de la ruta de switchings**, el error
> del steering es `Θ(√ω)` **independiente de `m`**, y la cuenta identifica exactamente qué
> cantidad del host decide vida o muerte: la **varianza de la nube de candidatos** — que es lo
> que el experimento (X-2) de `R1_pr_pipeline.py` mide.
>
> Etiquetas: **Derivado (la aritmética de exponentes) / Esquema (el steering formal: la
> derivación usa valor extremo gaussiano heurístico; la versión probada pediría un teorema de
> discrepancia tipo Spencer) / los insumos de host (abundancia κ y no-degeneración de la nube)
> quedan como los ABIERTOS medibles.**

---

## 1. El equilibrio del steering (N2)

Parámetros: `b = c·log₂m` (bloque), `L = ω` bloques, `y = ωb`, densidades `p_v ≈ ½`,
`σ₁² = b·pq ≈ b/4` (fluctuación del cross-degree de un vértice a UN bloque).

Estado: `ê(u) = deg-parcial(u) + esperado-futuro(u) − r`, potencial `Φ = Σ_{u colocados} ê(u)²`.
Al colocar un bloque eligiendo el mejor de `N` candidatos válidos:

```
ΔΦ  ≈  n·σ₁²  +  O(b)  −  2·√(2 ln N)·σ₁·√Φ
       └ deriva ┘ └nuevos┘  └ ganancia de valor extremo del término lineal Z_B = Σ ê·δ_B ┘
```

Punto estacionario: `Φ* = n²σ₁²/(8 ln N)` ⟹ **error típico por vértice**

```
ê  =  σ₁·√(y/(8 ln N))  =  √(ω·c/(32·κ·ln 2))  =  Θ(√ω)      con  ln N = κ·b·ln m
```

**Independiente de `m`.** Dos lecturas: (i) el steering no elimina el error — lo baja de
`Θ(√y)` (sin dirigir) a `Θ(√ω)`, un factor `√b = √(c log m)`; (ii) todo el beneficio viene de
`ln N = Θ(b ln m) = Θ(log²m)` — la abundancia de la nube, que es (N1) cuantitativo.

Spread final (máximo sobre `y` vértices, colas gaussianas): **`E₀ = Θ(√(ω·log y))`**.

## 2. El endgame (N3) cierra con margen

Con `k = E₀ = Θ(√(ω log y))`, el costo por vértice de la factibilidad de swaps
(`R1_kswap_columnas`: `f_k ≈ ½ln y − ln(k+1)`):

```
f_k  ≈  ½·ln(ωb) − ½·ln(ω·ln y)  =  ½·ln b − O(ln ln)  =  Θ(ln log m)
presupuesto por vértice:  ln(m/y)  =  Θ(ln m)
⟹  margen  =  Θ(log m / log log m)      — el MISMO margen de la ruta de switchings
```

Y la ventana natural: la prescripción interna necesita `√y ≪ b` (los targets en `[0, b−1]`),
o sea `ω ≪ b` ⟹ **`y` alcanza hasta `o(log²m)`** — más de lo que #82 pide (`ω → ∞` cualquiera).

⚠ El endgame **no** esquiva `(B)`: la conversión spread → regular exacto sigue pasando por el
conteo local de patrones del host. La arquitectura reemplaza `(A)`, no `(B)` — consistente con
lo que `R1_PR_bloques` §3 ya decía.

## 3. Chequeo de información (que no haya magia)

La libertad consumida: `N^L = e^{Θ(b ln m)·ω} = e^{Θ(y ln m)}` — el orden de `C(m,y)`. La
regularidad cuesta `(b/2)ln b` por bloque = `(y/2)ln b` total, contra el `(y/2)ln y` del LLT
global: el ensamble paga MENOS porque delega la exactitud al endgame. El balance neto es el del
§2: nada aparece gratis, y nada explota.

## 4. Vida o muerte: la varianza de la nube

La ganancia `√(2 ln N)` requiere que el término lineal `Z_B = Σ_u ê(u)·δ_B(u)` **varíe** sobre
los candidatos: `Var_B(Z) ≈ σ₁²·‖ê‖²·(1 − corr)`. Un adversario que **correlacione la nube**
(todos los bloques válidos con el mismo perfil de cross visto desde el pasado) mata el steering
sin tocar la feasibility. ⟹ los DOS insumos de host de la arquitectura, ya en forma medible:

```
(κ)   abundancia:      ln #{bloques válidos} ≥ κ·b·ln m         (X-1 del pipeline)
(ν)   no-degeneración: la contribución por coordenada cruza su mediana y toma ≥ 3
      valores sobre la nube                                      (X-2 del pipeline)
```

Ambos son enunciados a escala `b = c log m` — el género P–R/bi-densidad, no el género LLT.

## 5. Predicción prefijada para el pipeline en curso

A la escala del experimento (`m = 256, b = 12, y = 36, ω = 3, N ≈ 40`):
`ê ≈ σ₁·√(24/(8·ln 40)) ≈ 1,6` ⟹ **spread con steering ≈ 4–6, sin steering ≈ 8–12**.
Si el medido cae ahí, la fórmula del §1 queda respaldada a escala chica; si el spread con
steering NO es menor que el control, la heurística de valor extremo está mal y esta nota baja
a conjetura.

## 6. Qué falta para que esto sea una prueba

1. `(N1)` cuantitativo: `ln N ≥ κ b ln m` para hosts C-Ramsey — P–R con clases + conteo a
   escala `b` (género conocido; escribirlo).
2. `(N2)` formal: reemplazar el best-of-N heurístico por discrepancia con potencial (Spencer /
   Beck–Fiala sobre la nube) — el enunciado exacto sale del §1.
3. `(ν)` para hosts adversariales — el abierto de host genuino de esta ruta, hermano de `(B)`.
