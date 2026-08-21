# ★★★ (CASI-GEMELOS) se sigue de `B_spec` — en dos líneas

> ⚠⚠ **NOTA SUPERADA (19/08, dos veces).** (i) `R1_empalme_producto_2026-08-19.md`: el doble
> centrado **FALLA** contra estructura multiplicativa (cruce derivado y medido en `m ≈ 4400`);
> el centrado correcto es el **por PRODUCTO** de (RAM) (= la matriz de modularidad).
> (ii) `R1_casigem_producto_2026-08-19.md` reescribe la cadena en esa convención con identidad
> exacta a `2,4e−15` (21/21). ⚠ Y su §4 declara estado GLOBAL («(P-2) es la única pieza
> abierta»), lo que la regla del repo reserva a `CLAUDE.md`/`MAPA.md` — y era falso el mismo
> día (`R1_bspec_no_es_gratis`). Queda como registro de la idea (Markov + Gram), no de la
> convención ni del estado.

> **Qué es esto.** (CASI-GEMELOS) era **el** enunciado abierto de `(P-3)` cuantitativo: *un
> `C`-Ramsey tiene `O(m·polylog)` pares a distancia de Hamming `≤ m/log m`*. Sobrevivió el
> ataque adversarial (la ley `Q(hom)`), y nadie lo había atacado por prueba.
>
> **Se sigue de `B_spec`** —la hipótesis espectral que (RAM) ya tiene trabajada y que el corte
> entrega «por construcción» ((H2), cerrada el 16/08)— por una cadena de **dos desigualdades
> elementales**, verificada en cinco hosts.
>
> Etiquetas: **Derivado (la cadena) / Verificado (cinco hosts) / Condicional a `B_spec`**.

---

## 1. La cadena

Sea `M = J − 2A` la matriz `±1` (`M_{uv} = (−1)^{A_{uv}}`), `G = M Mᵀ/m` la Gram de sus filas
(`G_{uu} = 1`, `G_{uu'} = ρ(u,u') = 1 − 2d(u,u')/m`), y `θ = 1 − 2/log₂m`, o sea
`|ρ| ≥ θ ⟺ d ≤ m/log₂m`.

```
(1)  #{ pares con |ρ| ≥ θ }  ≤  ( tr(G²) − m ) / θ²          Markov sobre ρ²
(2)  tr(G²)  ≤  σ_max(M)²
```

*Prueba de (2).* `tr(G²) = Σ_i λ_i(G)² = Σ_i (σ_i²/m)² = (Σ_i σ_i⁴)/m² ≤ σ_max²·(Σ_i σ_i²)/m²
`= σ_max²·‖M‖_F²/m² = σ_max²`, porque `‖M‖_F² = m²` para una matriz `±1`. ∎

> ⟹ **`#{casi-gemelos} ≤ σ_max(M)²/θ²`.**
> Y `(CASI-GEMELOS)` pide `O(m·polylog)`, o sea que **basta `σ_max(M) = O(√(m·polylog))`**:
> exactamente **`B_spec`**.

## 2. Verificado — cinco hosts, `m = 192`, `θ = 0,7363`

```
host          tr(G²)     σ_max²   (2) vale?   #casigem   cota σ²/θ²
gnp             378        740       ✓            0        1364  = 7,1·m
aks             405       1197       ✓            0        2208
densa (¾)      2471       9101       ✓            0      1,68e+04
umbral        1,20e+04  1,50e+04     ✓         9316      2,77e+04
explotado       794       1694       ✓          192        3125
                                                          m·log₂m = 1456
```

- **(2) vale en los cinco** ✓ (y con holgura: `378 ≤ 740`, `794 ≤ 1694`).
- **(1) vale en los cinco** ✓ (es una desigualdad; el control es que no se viole nunca).
- **Para `gnp` la cota es `7,1·m`, POR DEBAJO de `m·log₂m = 1456`** ⟹ la cadena no sólo es
  correcta, es **suficientemente fina** en el host sano.
- `explotado` (los `m/2` pares de gemelos exactos): `#casigem = 192 = m` exacto ✓, y la cota
  `3125 = 16m` lo admite. `umbral` (fuera de la clase): `9316 = 48m` casi-gemelos, y la cota
  `2,77e+04` los admite — o sea que la cota **no** excluye a los degenerados, y no tiene por qué.

## 3. ⚠ Lo que la cadena necesita, y es exactamente el re-centrado

La cota se vacía si `σ_max(M)` es grande, y `σ_max(M)` **es grande cuando la densidad se aparta
de ½**: para densidad `p`, `M` tiene una parte de rango uno de norma `≈ m|1−2p|`, luego
`σ_max² ≈ m²(1−2p)² = Θ(m²)` y la cota da `O(m²)` — **inútil**.

**Medido**: `densa` (`p = ¾`) da `σ_max² = 9101` contra `m²(1−2p)² = 9216` ✓ — la predicción a
`1 %`.

> ⚠⚠ **CORREGIDO — `R1_lema_casigemelos_2026-08-17.md` §4.** Acá dije que `aks` **no** lo rompe (porque su
> perfil es simétrico alrededor de `½` y a `m ≤ 256` daba `σ_max² = 6,2m`). **Sí lo rompe**: el
> ⚠⚠⚠ **Y ESTO TAMBIÉN QUEDÓ CORREGIDO el mismo día — `R1_bspec_no_es_gratis_2026-08-17.md`:**
> la constante **es `1/48`, no `1/72`** (el ajuste de abajo usó dos tamaños, donde el ruido `Θ(m)`
> domina; con cinco da `λ²/m² → 0,020833`), **y el centrado por FILAS no arregla `aks`**: `Σρ̃²/m`
> crece como `1 + m/2304` (medido a ~3 % en cinco tamaños), así que la frase «con `ρ̃` se queda
> plano» vale para `densa` pero **no** para `aks` — el `1,13` era `m` chico. **Hace falta DOBLE
> centrado**, y con él `aks` da `λ²/m = 3,90` plano. Leer esa nota antes de usar esta sección.
>
> ajuste `σ_max²(aks) = m²/72 + 4m` reproduce `749` y `1933` a `<1 %`, o sea **`Θ(m²)`** — no se
> veía porque la constante es `1/72`. Es la trampa que el repo tiene escrita (*a `m` chico las
> escalas coinciden numéricamente*). ⟹ **el lema va sobre el objeto CENTRADO, y ahí sí cierra**:
> con `ρ̃ = ρ − c_uc_v`, `Σρ̃²/m` se queda **plano** (`densa`: `0,61 → 0,58 → 0,56` mientras el
> crudo va `8,1 → 16,5 → 25,2`).

> ⟹ **la cadena pide densidad `≈ ½` en el sentido espectral, que es precisamente `B_spec` sobre
> la matriz RE-CENTRADA** — y eso es lo que (RAM) ya tiene: `(F-recentrado)` completo, el
> espectro dañino de rango `O(log³m)` (Lema F.1), y `(H2)` cerrada el 16/08 porque **el corte la
> entrega por construcción**.

⚠ Y hay que decir en qué dirección vale: la cadena es **suficiente**, no necesaria.
`(CASI-GEMELOS)` podría valer sin `B_spec`; lo que se prueba es que `B_spec ⟹ (CASI-GEMELOS)`.

⚠ `σ_max` se calculó por iteración de potencia (120 iteraciones). Converge rápido al primer
valor singular, y la desigualdad (2) se cumplió con el valor calculado en los cinco casos —
pero es un valor numérico, no un certificado.

## 4. ★ Lo que esto cambia en el mapa de R1

```
(P-1)  término principal          HECHA
(P-3)  exacta                     CERRADA (Lemas 10/11: todo dual espurio cuesta hom = Ω(m))
(P-3)  cuantitativa               reducida a (CASI-GEMELOS)  ⟹  ahora ⟸ B_spec  ★
(P-2)  error genérico             ABIERTA — y por Fourier está amurallada (cuatro certificados)
```

⟹ **`(P-3)` cuantitativo queda condicional a `B_spec`, y `(P-2)` es la única pieza abierta.**
Y como la vía de Fourier para `(P-2)` está cerrada con certificado, la que queda es la cota
inferior sin Fourier (concentración + movimientos locales), cuya mitad de **disponibilidad**
`λ_k` también aterriza en la misma familia espectral.

⚠ **Y una advertencia que hay que tener sobre la mesa**: el **Lema 7** refutó «`λ` chico ⟹ el
conteo a escala `y` alcanza su predicción», con certificado. Eso **no** contradice lo de acá
—esto usa `λ` para acotar un **segundo momento**, que es un blanco mucho más débil que el
conteo, y la refutación del Lema 7 además vive **fuera** de la ventana operativa
(`R1_p2_colisiones_refutada` §5)— pero la lección de fondo sigue: **`λ` no es una llave
universal**, y cada uso hay que justificarlo por separado.

## 5. Código

```
codigo/R1_casigem_espectral.py   la cadena medida: tr(G²), #casi-gemelos y la cota, por host
```
