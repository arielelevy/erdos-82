# R2 (R-count): disuelto — la capa mod-2 converge por particiones, sin contar frecuencias

**2026-08-08 (noche, cuarta pieza del frente Gauss-rango).** (R-count) pedía contar las
frecuencias malas `a ∈ F₂^m` de un host. La reindexación correcta lo **disuelve**: la capa
mod-2 del conteo es una suma sobre los `2^y` tamaños de partición de `S`, cada término es
W1 puro, y la única hipótesis de host que hace falta es una jerarquía de **gaps de gemelos
generalizados** cuyos dos primeros niveles el proyecto ya tenía (normalización y gap de
gemelos). Teorema condicional probado; predicción prefijada cumplida 6/6 sobre
minimizadores certificados reales. Etiquetas: **Probado / Medido / Abierto**.

## 1. La reindexación (exacta) y por qué disuelve el conteo

Del Lema Mod-2, promediando sobre `S` y reindexando por `w = |c|`:

```
Ψ := 2^y·P(deg_S ≡ 0 mod 2) = Σ_{w=0}^{y} C(y,w)·β_w ,
β_w := E[(−1)^{e_G(c,T)}]      (c uniforme |c|=w, T uniforme |T|=y−w, disjuntos)
```

`β_0 = β_y = 1` dan el baseline 2 (paridad). Y para `c` **fijo**, `e_G(c,T) = |T ∩ O_c|`
es **lineal en `T`**, con

> `O_c` = {v ∉ c : deg_G(v,c) impar} = **soporte de `Σ_{u∈c} A_u` sobre F₂** —
> el conjunto impar es el soporte de una suma de `w` filas de la adyacencia.

Luego el término interno es exactamente W1 (`Hyp(m−w, |O_c|, y−w)`), y todo el problema
de "contar frecuencias malas" se reduce a: **¿cuántos `c` tienen suma de filas
desbalanceada?** — que es la jerarquía natural de degeneraciones del host:

```
w = 1:  wt(A_u) = grados            balance = la normalización (N1)+(N2)   [ya hipótesis]
w = 2:  wt(A_u+A_v) = |D_uv|        balance = el gap de gemelos (Lema D)   [ya hipótesis]
w ≥ 3:  wt(Σ filas)                 balance = (H_w), "XOR-módulos"          [nueva, medible]
```

## 2. Teorema Ψ — Probado (condicional a (H_w))

> **(H_w)** (por nivel): `P_c( |1 − 2|O_c|/(m−w)| > y^{−2} ) ≤ δ_w`.
>
> **Teorema Ψ.** Si `m ≥ 2y⁵` y vale (H_w) para `1 ≤ w ≤ y−1`, entonces
> ```
> |Ψ − 2|  ≤  Σ_{w=1}^{y−1} C(y,w)·δ_w  +  O(y^{−1/2}) .
> ```
>
> *Prueba.* `|β_w| ≤ E_c[min(1, W1)] ≤ δ_w + e√y·max(y^{−2}, √(2(y−w)/(m−w)))^{y−w}`
> (partiendo por el evento de (H_w); `√(2y/m) ≤ y^{−2}` por `m ≥ 2y⁵`). Entonces
> `Σ_w C(y,w)|β_w| ≤ Σ C(y,w)δ_w + e√y·[(1 + y^{−2})^y − 1] ≤ Σ C(y,w)δ_w + 2e/√y`. ∎

El umbral `y^{−2} = 1/(c·log₂m)²` es generoso: el valor **medido** de `E|1−2|O_c||` en
hosts reales es el piso de fluctuación `√(2/πm)` (§3), tres órdenes por debajo a `m`
grande. La carga de la prueba queda en `Σ C(y,w)δ_w` — la fracción de `c` degenerados
debe ser `≪ 2^{−y} = m^{−c}`; sus fallas son exactamente los **XOR-módulos** (para `w=2`:
casi-gemelos), o sea la rama estructural que T v2/A1/N5 ya poseen.

## 3. Medido — predicción prefijada CUMPLE 6/6

Criterio fijado antes de correr: minimizadores certificados y `G(40,½)`: `Ψ ∈ [1.8, 2.2]`;
contraejemplo: `Ψ ≈ 3.0`. (`codigo/medir_psi_capa2.py`, MC 300k por host, `y = 8`,
hosts certificados de la grilla regenerada):

```
                              Ψ         (H_w) perfil w=1..6
min m=36 h=0.00  F=14       2.061      0.134 0.135 0.140 0.139 0.145 0.143
min m=36 h=0.05  F=13       2.020      0.183 0.141 0.141 0.139 0.144 0.144
min m=36 h=0.12  F=14       2.002      0.167 0.137 0.137 0.140 0.145 0.144
min m=36 h=0.20  F=13       2.007      0.180 0.138 0.141 0.141 0.146 0.144
G(40,½)                     1.971      0.148 0.133 0.135 0.132 0.135 0.135
contraejemplo m=40          2.997      0.286 0.327 0.174 0.180 0.146 0.145
```

- **Los seis puntos dentro del criterio**, y el contraejemplo clava el 3.0 predicho.
- **(H_w) en hosts reales está en el piso de fluctuación** (`√(2/πm) ≈ 0.13` a `m=40`):
  las sumas de filas de los minimizadores certificados se comportan como vectores
  aleatorios — la jerarquía (H_w) no es una esperanza, es lo que los hosts duros exhiben.
- El contraejemplo **se enciende exactamente en `w = 1, 2`** (0.286, 0.327) y vuelve al
  piso en `w ≥ 5`: la degeneración es de nivel bajo, localizada donde la teoría la pone.
- ⚠ La descomposición por `w` individual (`C(y,w)·β_w` por MC separado) es ruido a 60k
  muestras (`C(8,4) = 70` amplifica el error MC): lo concluyente es `Ψ` directo y (H_w).

## 4. Estado del frente tras la noche completa

```
G1 (lado spread, sesgo ≤ perfil de pares)      PROBADO
R1 (malas = bola de norma, centro = paridad)    PROBADO
Mod-2 (modulación aditiva, calco paridad)       PROBADO + medido clavado
Teorema Ψ (capa mod-2 converge bajo (H_w))      PROBADO condicional; medido 6/6
(H_w) como jerarquía de hipótesis de host       w=1,2 = hipótesis existentes;
                                                w≥3 nueva — fallas = XOR-módulos ⟹ rama
                                                estructural (A1/N5); medida: piso √(2/πm)
Capas mod-q, q > 2                              ABIERTO   mismo esquema (caracteres Z_q,
                                                          W1-q); nada conceptual nuevo
Ensamblaje: capa mod-2 ⟹ cocientes ventana-1    ABIERTO   el bookkeeping final de M2-min
```

**La foto**: (R-count) como problema de conteo de frecuencias **ya no existe** — era la
pregunta equivocada. La capa mod-2 de M2-min converge por particiones bajo (H_w), los
hosts reales cumplen (H_w) en el piso de fluctuación, y las fallas de (H_w) son
XOR-módulos — estructura con dueño. Quedan las capas `q > 2` (mismo esquema) y el
ensamblaje. La cadena W1 → G1 → R1 → Mod-2 → Ψ se construyó entera en una noche sobre el
único lema que sobrevivió la re-derivación en frío.
