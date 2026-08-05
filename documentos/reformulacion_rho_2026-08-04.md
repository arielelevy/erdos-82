# El techo de la ruta del cruce: ρ(n) = F_mod(n) / f(n)

**2026-08-04.** Reemplaza la lectura de `C*(n)` como `n/F` por el único cociente que la ruta
del cruce puede entregar. Estado de cada afirmación etiquetado.

---

## 1. Lo que estaba mal medido (**Probado**, `witness_audit.py`)

Auditoría de los 22 mejores testigos de `C*` guardados (`cstar_search_*.json`,
`qsweep_*.json`), recalculando `ω` y `α` **exactos por ILP con optimalidad obligatoria** sobre
el grafo reconstruido desde el registro:

```
saturados (F == max(ω,α)):  21 de 22
F/piso:  min 1.00   mediana 1.00   max 1.38
```

En 21 de 22 el mayor subgrafo inducido regular **es** una clique o un independiente. La única
excepción (`qsweep_n26_q14`, F=11 contra piso 8) es un caso donde el recocido no llegó al
mínimo, no una señal estructural.

**Consecuencia**: las cotas inferiores `C* ≥ n/F` registradas (2.24 … 3.64) son exactamente
`n/max(ω,α)` de los grafos hallados. La "planitud de C* en 2.9–3.3" es la planitud del piso de
Ramsey, no información sobre modularidad. Ninguna conclusión sobre el crecimiento de `C*` se
sostiene con esos datos. Es la trampa de §4ter de CLAUDE.md, ahora cuantificada: la señal está
**100 % saturada**, no parcialmente.

Nota secundaria (**Probado**, misma tabla): `F ≥ ⌊m/2⌋` para `k=2` es **falso**, y ya lo era en
los datos existentes sin que se hubiera cruzado la información. `qsweep_n26_q10`: grados
`9¹³ 19¹³` (dos clases exactas), `F = 8 < 13 = ⌊26/2⌋`. También `qsweep_n32_q12`
(`10¹⁶ 22¹⁶`, F=10), `qsweep_n40_q14` (`14²² 28¹⁸`, F=11). Lo que sobrevive de la medición a
`m ≤ 11` es sólo el régimen de **hueco chico**: con `spread ≤ 1` sí se observa `F/n ≈ 0.5`. El
parámetro que gobierna `g(2)` es el **tamaño del hueco**, no el número de clases.

---

## 2. La cuenta que corrige la lectura (**Reducción**)

Sea `F_mod(n) = min{ F(G) : todos los grados de G en una clase residual mod q, q diádico,
q ≥ F(G)/2 }`. Para tal `G` el conjunto `V` entero es `q`-modular, luego `M_q(G) = n` **por
construcción, sin solver**, y por lo tanto

    C*(n)  ≥  n / F_mod(n).                                          (1)

La cota del cruce (condicional a densidad modular en forma de cociente con exponente β) es

    f(n)  ≥  A · n^{1/(1+β)} · C*^{−β/(1+β)},        β = 1:  f ≥ A √(n/C*).   (2)

(2) es **decreciente en `C*`**, así que (1) acota por arriba lo que (2) puede entregar. Con
`β = 1` y escribiendo `F_mod = ρ · f`:

    salida de (2)  ≤  A √( n · F_mod / n )  =  A √(F_mod)  =  A √(ρ · f).     (3)

### 2.1 Lectura de (3)

- **Si `ρ = O(1)`**: la ruta no puede probar más que `O(√f)`. Es decir, nunca puede recuperar
  el orden de `f`, y como herramienta para #82 es un **retroceso neto**: para que `A√(ρf)` supere
  `log n` hace falta `ρ·f ≫ log² n`, o sea probar `F_mod = ω(log² n)`. Con `ρ = O(1)` eso es
  `f = ω(log² n)`, **estrictamente más fuerte que el objetivo `f = ω(log n)` de #82**, y sobre
  una subclase. Se paga generalidad y no se compra nada.
- **La ruta es un atajo genuino ⟺ `ρ ≫ log n`.** Ahí la hipótesis requerida
  `F_mod = ω(log² n)` equivale a `f = ω(log² n / ρ) = ω(log n / ω(1))`, más **débil** que #82.

### 2.2 Enunciado limpio de lo que la ruta necesita

> **(R)** Todo grafo cuyo conjunto de grados tenga todos sus huecos divisibles por un mismo
> `q ≥ F/2` cumple `F = ω(log² n)`.

**(R) + densidad modular en forma de cociente ⟹ #82.** Y `ρ(n)` mide si (R) es más fácil que
#82 o más difícil. Esto reemplaza el objetivo "`g(k)` acotada" de (★): **no hace falta
`F = Ω(m)`; alcanza `F = ω(log² m)`** — relajación enorme respecto de lo que se venía buscando,
pero sobre una subclase cuyo beneficio es exactamente `ρ`.

---

## 3. La condición es rigidez aritmética, no heterogeneidad (**Abierto**, favorable)

La restricción de la familia **no** es "pocas clases de grado" — es que todos los huecos sean
múltiplos de un `q ≥ F/2`, o sea que el conjunto de grados viva en una **progresión aritmética
de diferencia grande**. Esto no choca con la advertencia de circularidad de §1 de CLAUDE.md
(que es sobre acotar el *número* de clases): es una condición sobre el **gcd** de los huecos.

Y separa: las construcciones extremales de Dyson–McKay son grafos aleatorios **heterogéneos**,
con escalas de grado esparcidas. Escalas geométricas tienen gcd chico —
`gcd{2−1, 4−1, 8−1} = 1` — así que **no** habitan la familia modular y **no** certifican `C*`
grande. Que la heterogeneidad no compre `C*` grande es un punto a favor de la ruta, y es
comprobable: en todo minimizador de `F` hay que medir el gcd de los huecos de grado y ver si
alguna vez llega a `F/2`. `rho_measure.py` lo registra (`gcd_huecos`, `gcd_ge_F_medios`).

---

## 4. Lo que se mide y con qué rigor

`rho_measure.py` minimiza `F` con **el mismo recocido, el mismo presupuesto y el mismo `F`
exacto certificado** en dos modos, de modo que el piso de Ramsey se cancela en el cociente:

- `libre`: toggles de pares, cualquier secuencia de grados → `f̂(n) ≥ f(n)`;
- `modular`: dobles intercambios que preservan **todos** los grados → `F̂_mod(n) ≥ F_mod(n)`.

`F` exacto por **factibilidad con umbral** (`exact_F_fast.py`): se pregunta "¿existe inducido
`d`-regular de tamaño `≥ k`?"; testigo ⟹ cota inferior verificada a mano, `Infeasible` ⟹
`F_d < k` **probado**, timeout ⟹ indeciso y el candidato se **descarta**. Escalando `k` hasta
que todo `d` cierre por infactibilidad se obtiene `F` exacto sin pedirle optimalidad a ningún
ILP. Es más barato que maximizar y es la razón por la que esto llega a `n = 48`.

### Rigor de ρ, por rango de n

- `n ≤ 20`: `f` es **exacto** por Dyson–McKay (`f(16)=4`, `f(17..20)=5`), así que
  `ρ(n) ≤ F̂_mod(n)/f(n)` es una **cota superior rigurosa**. Dato ya disponible:
  `F_mod(20) ≤ 7` certificado ⟹ **`ρ(20) ≤ 1.40`**, contra `log₂ 20 = 4.32`.
- `21 ≤ n ≤ 29`: `f ∈ {5,6}`, luego `ρ(n) ≤ F̂_mod(n)/5`. Con `F_mod(26) ≤ 8`:
  **`ρ(26) ≤ 1.60`**.
- `n ≥ 30`: `f(n)` es desconocido; sólo `f ≥ 5` por monotonía. Ahí `ρ̂ = F̂_mod/f̂` es una
  **estimación**, no una cota: el numerador y el denominador son ambos cotas superiores. Sirve
  para ver la tendencia, no para concluir.

**Dirección de la conclusión**: `ρ` chico es la conclusión *negativa* (la ruta no es atajo), y
`F̂_mod ≥ F_mod` hace que `ρ ≤ F̂_mod/f`. O sea que medir `ρ` chico con `f` conocido es
**evidencia rigurosa contra la ruta**; medir `ρ` grande sólo sería evidencia a favor si el
recocido modular estuviera cerca de su mínimo, que no se puede garantizar.

---

## 5. Lo que ya se sabe con esto

- `ρ(20) ≤ 1.40` y `ρ(26) ≤ 1.60`, contra `log₂ n` de 4.3 y 4.7. A esta escala la restricción
  aritmética cuesta **menos que un factor 2**, muy por debajo de `log n`.
- Si la tendencia se confirma a `n = 32, 40, 48`, la conclusión es que **la ruta del cruce no es
  un atajo** y conviene atacar `f` directamente, no `F_mod`.
- Sigue en pie, e independiente de todo esto: `N_{≥7} ≥ 31` (computacional).
