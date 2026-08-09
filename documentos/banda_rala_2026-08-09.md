# Banda rala: la pasada propia — el piso sube, la rama CLT se cuantifica, y queda una rendija Poisson

**2026-08-09.** La costura de la tricotomía de host (`consolidacion_RAM` §1/§3: "tarea
concreta y aislada"). La pasada con constantes da: el piso de independencia estaba
**subestimado un factor log** (sube gratis), la rama CLT-rala queda **cuantificada
exacta** (converge sii `yd/m ≥ (ln y)/2`), y entre las dos queda una **rendija de ancho
`loglog`** donde el régimen es Poisson — con presupuesto sobrado y la misma maquinaria.
Etiquetas: **Probado / Esquema / Costura**.

Host post-AKS `(1+ε₀)`-casi-regular de grado `d`, `y = c·log₂m`.

## 1. La rama de independencia llega hasta `d ≤ m/y` — **Probado** (Turán, dos líneas)

`α(H) ≥ m/(d+1)` (Turán/Caro–Wei). Si `d + 1 ≤ m/y`: `α ≥ y` ⟹ `F ≥ y` directo, sin
cadena. La tricotomía vieja usaba `α ≥ m/2d ≥ y` sólo hasta `d ≤ m/log²m`: **el piso
sube de `m/log²m` a `m/y ≈ 1.8m/log₂m·(1/2c)`** — un factor `log/const` gratis.

## 2. La rama CLT-rala, cuantificada — **Probado el umbral del átomo** (dado W1)

Para `d = o(m)` el átomo por coordenada decae `≈ (1−2d/m)^y = e^{−2yd/m}` y la
contabilidad por coordenada suma

```
Σ_{w≥1} C(y,w)·e^{−2ydw/m} = (1+e^{−2yd/m})^y − 1  ≤  2y·e^{−2yd/m}   sii   yd/m ≥ (ln y)/2 .
```

⟹ **la cadena principal (capa mod-2 + capas q, con los mismos teoremas de la noche)
corre para `d ≥ m·ln y/(2y)`**, con `κ` chico pero positivo. Arriba de eso y hasta
`η₁m`, nada nuevo: cercanía universal (`x_uv ≤ 2.2·d/m ≪ x*` ⟹ Lema E trivial, todos
ricos), abundancia `#swaps ≈ m·y²(d/m)²e^{−O(yd/m)} ≥ m^{1−o(1)}` ✓, y pesos
direccionales `d·(1−x)^y ≫ 1` ✓ en toda la sub-banda.

## 3. ⚠ La rendija Poisson: `m/y < d < m·ln y/(2y)` — **Costura nueva, con presupuesto sobrado**

> **► SUPERADO la misma tarde (`rendija_poisson_2026-08-09.md`)**: el marco
> "CLT-Poisson por coordenada" de esta sección quedó **REFUTADO con criterio prefijado**
> (producto marginal falla 8.8× — los pares compartidos son todo el fenómeno a `λ ≈ 1`);
> el marco correcto es **conteo de patrones `|𝓗(y,r)|`** (McKay–Wormald 1991, la cita
> del paper) + kernel (Q)/S1, validado fresco (ratio 1.014). Y la rendija es **vacía
> para `y ≤ 7`** (`m ≲ 6700`): costura 100 % asintótica, ancho 4 % en su mínimo.

Entre el techo de Turán y el piso del CLT queda una rendija de **ancho multiplicativo
`(ln y)/2`** (un `loglog m`). Ahí:

- `α ≈ m/d ∈ (2y/ln y, y)` — la independencia pierde por un factor `≤ ln y`;
- los grados de `S` son **Poisson** de media `λ = yd/m ∈ (1, ln y/2)`: ni cero (piso de
  independencia) ni gaussianos (banda de arriba).

**El presupuesto cierra con margen enorme** (Esquema): apuntar a `r`-regulares con
`r ≈ λ`: la pérdida por vértice del pinning Poisson es `O(λ) ≤ O(ln y)`, total
`O(y·ln y)`, contra entropía `y·ln(m/y) ≈ (ln2/c)·y² ≈ 1.26·y²` — sobran **dos órdenes**
(`y·ln y ≪ y²`). Lo que falta es la versión Poisson del CLT local (caja de valores
`O(ln y)`, menos frecuencias relevantes que el caso denso) y el flujo idéntico — la
**tercera parametrización de la misma maquinaria** (denso-gaussiano / ralo-gaussiano con
`κ` / Poisson), no una idea nueva. Queda nombrada como la pieza de la banda.

## 4. La tricotomía, refinada a cuatricotomía

```
d ≤ m/y                        INDEPENDENCIA (Turán)              PROBADO, dos líneas
m/y < d < m·ln y/(2y)          RENDIJA POISSON                    COSTURA (presupuesto ✓,
                                                                  CLT-Poisson por escribir)
m·ln y/(2y) ≤ d < η₁m          CLT-RALO (κ chico, cadena entera)  PROBADO el umbral; la
                                                                  cadena corre igual
η₁m ≤ d ≤ m/2                  DENSO BALANCEADO (la cadena)       el caso principal
```

**Lectura**: la banda rala ya no es una costura difusa — es una rendija de ancho
`loglog` con presupuesto holgado y régimen identificado. El patrón del proyecto otra
vez: la pasada de constantes movió un piso gratis (Turán), cuantificó un umbral exacto
(`ln y/2`), y redujo lo abierto a una parametrización estándar de lo ya construido.
