# (F-recentrado), el ataque: el rank es GRATIS, la dicotomía es por spike (spread/localizado), y las tres piezas constructivas ya están verificadas

**2026-08-15 (cierre).** Primer ataque al único frente externo del programa
(`frente_espectral_2026-08-15.md` §4). Tres resultados que reordenan el plan:
**(1)** el rank de la modulación **no importa** para el re-centrado (sólo importaba para
la ruta de bloques, muerta) — la referencia absorbe TODO el espectro sobre el umbral sin
costo; **(2)** la dicotomía correcta es **por spike**: spread ⟹ re-centrable en banda;
localizado ⟹ lo absorben los cuantificadores de tipicidad que la cadena ya tiene;
**(3)** las tres piezas constructivas están verificadas: identidad por-par EXACTA,
el re-centrado repara (oráculo Y estimado del propio host — identificabilidad), y el
localizado es inofensivo. Etiquetas: **Probado (identidad por-par; el argumento de
rank-gratis) / Verificado (FR1b/FR2/FR3) / Esquema (F.2 formal; F.3 la re-derivación de
referencias) / ⚠ FR1a fallado por calibración — y CONFIRMA la fórmula**. Código:
`f_recentrado_test.jl`. Estado global: `estado_2026-08-09.md`.

## 1. El rank es gratis — corrección al plan del frente

`frente_espectral` §1 delimitó el espectro dañino a rank `O(log³m)` (F.1) pensando en
identificabilidad/bloques. Para el RE-CENTRADO la restricción no existe: la referencia
`q_{uv} := q̄ + M_{uv}` con `M := Π_{λ² ≥ m^{1+ε₀}}(Ā)` es una matriz determinista
legítima sea cual sea su rank, y el residuo cumple `B_spec ≤ m^{ε₀}` **por
construcción** (el corte espectral). Lo que sí restringe es la BANDA (§2). Además el
consumidor más exigente es `Σλ⁴` (L2.2): `Σλ⁴ ≤ λ_max²·‖Ā‖_F² ≤ m^{1+ε₀}·m²/4` ⟹
`B_eff ≤ m^{ε₀}/4` ✓ — el corte en `λ² = m^{1+ε₀}` alcanza para TODOS los consumidores.

## 2. La dicotomía por spike — **Esquema (F.2), con las dos patas verificadas**

Para cada spike `(λ, w)` sobre el umbral:

- **Spread** (`‖w‖_∞ ≤ m^{−1/2+κ}`): sus entradas de modulación son
  `|λ·w_uw_v| ≤ λ·m^{−1+2κ}` — para todo `λ ≤ m` quedan `≤ m^{2κ}·(λ/m)`: EN BANDA
  para `κ` chico ⟹ re-centrable. Si la modulación agregada saliera de la banda
  `[0,456, 0,544]`, eso es desviación de densidad CONSTANTE sobre masa polinomial ⟹
  **la dicotomía clásica perfil/boost dispara** (el caso que la cadena ya come).
- **Localizado** (masa de `w` en `m^{o(1)}` vértices): sus entradas explotan pero un
  `L` típico no interseca el soporte (overlap esperado `ℓ·m^{−1+o(1)}`) ⟹ **absorbido
  por los cuantificadores "todos salvo `m^{−δ}`"** que R′/árbol ya cargan — no hay que
  re-centrarlo. Los intermedios se parten (la parte spread se re-centra; la localizada
  se tipifica) — el bookkeeping de F.2 formal es la interpolación en `‖w‖_∞`.

## 3. Lo verificado (FR1–FR3, `f_recentrado_test.jl`)

```
FR1a difuso, centrado por vértice:  Q/esc = 1,16 vs gnp 0,96 — ⚠ el criterio pedía 10×
     y FALLA por calibración (tercera vez el patrón): el exceso medido (+0,20) CLAVA la
     fórmula cosh (12η⁴ℓ²/esc = 0,25) — a m = 2048 con η en banda la inflación es 1,2×;
     el quiebre 10–200× es asintótico (m ≳ 10⁷), como el propio frente_espectral §0
     calculó. La fórmula queda CONFIRMADA cuantitativamente; el criterio, registrado.
FR1b difuso, centrado por PAR (oráculo):   Q/esc = 1,00 — repara EXACTO; y la identidad
     χ² por-par (L2.1 con q_{uv}) verificada exacta (1e−9): las identidades del stack
     sobreviven el centrado por pares, ahora MEDIDO, no sólo chequeado.
FR2  centrado por PAR con el perfil ESTIMADO del propio host (autovector top de Ā):
     Q/esc = 1,00 — IDENTIFICABILIDAD: no hace falta conocer la modulación.
FR3  parche denso localizado (21 vértices @ 0,9): Q/esc = 0,94 — inofensivo para L
     típico, como la dicotomía predice.
```

## 3bis. LA CONFIRMACIÓN ASINTÓTICA (FRV1, VM, mismo día) — enfermedad y cura medidas a escala

Host difuso perezoso (splitmix64 — ⚠ el `hash` de Julia tiene bits bajos correlacionados
entre claves vecinas, medido joint 0,07 vs 0,25: mezclador real obligatorio, trampa
nueva de infraestructura), `η = 0,044` = **el borde de la banda del perfil**, χ² por
celdas (lineal en `m`), criterio prefijado FRV1:

```
 m        Q_vert/esc (por vértice)   Q_par/esc (por par, oráculo)   predicción cosh
 2^16          1,46                        1,04                          1,7
 2^20          3,72                        1,03                          5,6
 2^24         17,2                         1,02                         27,5
(i) crece con m OK   (ii) ≥ 5× a 2^24 OK   (iii) el par repara OK  — FRV1 ENTERO
```

**La enfermedad crece polinomialmente con la ley predicha (constante ~0,6×) y la cura
por-par es plana en 1,0 a toda escala, con la modulación EN BANDA.** El mecanismo de
(F-recentrado) queda confirmado de punta a punta: el quiebre es real (no artefacto de
`m` chico), y el re-centrado lo elimina exactamente.

## 4. Lo que queda de (F-recentrado), reordenado

```
F.2 formal (dicotomía por spike, interpolación en ‖w‖_∞ + interfaz de banda)   ESQUEMA
F.3 re-derivación de referencias por-par (ventanas/combos de (SMOOTH) con q_uv;
    género RQ1/RQ2 — la maquinaria de P1 ya es paramétrica en q)               REDACCIÓN LARGA
F.4 residual = clase (B_spec ≤ m^{ε₀} por corte ✓; gemelos y normalización son
    propiedades del host, sobreviven re-referencia)                            CORTO
```

Las piezas conceptuales están: rank gratis (§1), dicotomía con ambas patas verificadas
(§2–3), identidades locales medidas por-par (FR1b), identificabilidad (FR2). **Queda
trabajo mecánico largo (F.3) y bookkeeping (F.2/F.4) — sin ideas faltantes declaradas**,
con la reserva metodológica de siempre: cada redacción se re-verifica antes de creerla.
El estado global vive en `estado_2026-08-09.md`.
