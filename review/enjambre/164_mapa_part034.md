# 164 · Mapa de `Part034.lean`

Autor: un agente (Fable 5.2), sin gate. Fuente: `~/howe82/Conjectures/Erdos/P82/Part034.lean` (existe; sólo lectura,
no se recompiló). 2173 líneas, 90 `theorem`, 31 `def`/`abbrev`/`structure`, 23 secciones.
**Leído en la fuente:** el archivo entero, y por `grep` las definiciones externas citadas abajo con su línea.
**No leído:** las pruebas de los lemas de Part026–033 que usa, ni `Ent.eps`, `Ent.M`, `Pool.Rich5`, `Pool.RefSplit`,
`Bundle`, `Physical`, `Pretrial` (no los ubiqué). Lo que digo de ellos es por el nombre y el tipo.

## 1. Qué hace el archivo

1. Es pegamento entre el test modular de Part033 y el ensamblaje final de Part035–036; no tiene un teorema propio «grande».
2. Primera mitad (1–350): pasa los tests «pocas filas no `TwoPopular`» (binario `m = 2` y primo `m ≥ 3`) a forma
   eventual en `n`, con `τ` constante o `τ = (log log n)^{-b}`, y los reempaqueta como `Packet.ResidueBound`.
3. Segunda parte (351–785): contabilidad de tamaños de paquetes (`Sized`, `Parameters`, `fixedUnit`), y la
   estructura `TypeChoice`/`Eligible` que junta todos los parámetros que dependen de `L = log n`.
4. Tercera (786–1085): con eso prueba `Checked`, los riesgos `1/n^{50τ/4096}` y `packet_offers` (lo que consume Part036).
5. Cuarta (1086–2173): capa probabilística `Selection`: remuestreo de un paquete (`redraw`), mezcla sobre conjuntos
   grandes (`packet_mixture`, `raw_exists`) y rebanado por longitud (`Raw.finish` ⇒ `OnePacket`, que consume Part035).

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 11 | `tau_extension` | Si `τ n ≡ t ≤ σ` o `τ n = (log log n)^{-b}`, entonces `τ n = f(log n)` con `1/f` `Tiny` y `∀ᶠ L, 0 < f L ≤ σ`. |
| 35 | `sample_growth` | Para ese `f`: `∀ᶠ n`, `0 < f ≤ σ` y `8 ≤ f(log n)·log n/32` (o sea `τL ≥ 256`). |
| 48 | `eventual_binary_test` | `m = 2`: `∀ᶠ D ∃K ∀ᶠ n`, si no hay `RefSplit(n^{1−τ/64}, n^{1−τ/16}, K(1+log(1/τ))L, η)` y `|X| ≥ n^{1−τ/128}`, toda familia `F` de `h ≥ d`-tuplas con densidad `≥ n^{-B}` tiene menos de `n^{1−τ/32}` filas no `TwoPopular` al nivel `θ`. |
| 100 | `eventual_fixed_test` | Primo `m ≥ 3`, `Rich5 G W ρ σ`, `σ ≤ 1/4`: lo mismo con `∀ᶠ d, ∀ᶠ n` y `θ = cut m σ (tolerance m ρ) (rankRate C B)`. |
| 156 | `cut_cost` | `0 ≤ −log cut(2,t,e^{−x},P) ≤ 1/t + x + 16384(P+1)`. |
| 174, 187, 200 | `rankRate_tiny`, `cut_tiny`, `lengthScale_tiny` | Con `1/τ` `Tiny`: `rankRate`, `−log θ` y `lengthScale D τ α ≤ (D+1)τ^{−2/α}` son `Tiny` en `L`. |
| 220 | `entropyConstant` | `64·m³`, la constante de `Marton.ggmt` (Part026:1886). |
| 242 | `common_test` | Versión no eventual del test para `m ≥ 2` con `RectangleFree` de rango `⌊rankRate·log n⌋`. |
| 292, 316 | `eventual_fixed_bound`, `eventual_binary_bound` | Los tests de 100 y 48 como `Packet.ResidueBound … n^{-1/16} n^{B−1} θ' n^{1−τ/32}`, para todo `h ≥ d` y `2^h γ ≤ θ' ≤ θ`. |
| 386, 446 | `sized_of_volume`, `sized_copies` | Si cada residuo (0 y cada primo `≤ M`) tiene volumen `≥ copies D d = D·d⁵`, vale `Sized … M (2d) (reserve β)`. |
| 481, 503 | `fixedUnit`, `layout_fits` | `fixedUnit d = ∏_{i∈T}(2d_i)!`; si divide a `D`, las copias encajan exactas en longitud `(4d+2|T|)·D·d⁵`. |
| 586, 610 | `Packet.Parameters`, `.layout` | Estructura con las 14 hipótesis de tamaño; da `Fits` y `Sized` para toda elección de longitudes. |
| 682, 724 | `TypeChoice`, `.Eligible` | Parámetros `(Q, D, d(L,·), W(L), K)`, con `γ = e^{−W}`; `Eligible` = todo lo que tienen que cumplir a un `n` dado. |
| 697, 705 | `ScaleOK`, `scale_ok_eventually` | Condiciones entre `d`, `priority d = ⌊√(2d)⌋` y `radius A d`; valen `∀ᶠ d`. |
| 772 | `type_priority_cost` | Si `H` es `Small`: `∀ᶠ n`, todo `a ≤ H(L)` cumple `(a+2)log 2 ≤ 3L/8`, `2a log 2 ≤ σL/24`, `a·log(1/ρ) ≤ 5σL/6`. |
| 815 | `Bundle.checked_of_typed` | Un `Bundle` `Typed` con `Eligible`, `Rich5`, sin `RefSplit` y con `Window` es `Checked`. |
| 887 | `packet_risks` | Bajo `Pretrial`, riesgo `≤ 1/L'^{50}` con `L' = exp(τL/4096)` para originales y emisores. |
| 933, 976 | `Window.collision`, `sound_of_data` | `H(H+k+TJH)·e^{L/16}/e^{(1−τ/256)L} ≤ e^{−τL/4096}/2`; de ahí `Sound`. |
| 1051 | `packet_offers` | Junta 887 y 976: `a.Offers j u h`. |
| 1284, 1424 | `packet_mixture`, `raw_exists` | Existe una mezcla sobre conjuntos `W` de masa `≥ κ` cuya ley de coordenada está a `2κ` de `μ` y cuya densidad es `≤ 2^{|I|}/γ` veces el producto; `Raw` con `C = 2·2^{|I|}/κ^{|I|}`. |
| 1514 | `retained_distribution` | Quedarse con las longitudes de masa `≥ t` cambia las medias en `≤ κ` si `|H|·t ≤ κ`. |
| 2090 | `Raw.finish` | De `Raw` con `|I| = 2d` sale `OnePacket` con densidad `C/t·|I|^{|I|}` y costos de etiqueta `2|I|(a/κ)/t`, `2|I|²(a/κ)/t`. |

Los otros ~60 lemas son auxiliares de estos (proyecciones, soportes, monotonías); los leí, no los listo.

## 3. Constantes y parámetros que fija

- `τ`: constante `≤ σ`, o `(log log n)^{-b}` con `b > 0` libre (13, 51, 319). `η = exp(−(log log n)^M)` (55, 323).
- Exponentes de `n`: pool `n^{1−τ/128}` (61) relajado a `n^{1−τ/256}` (133, 329); `RefSplit` con `n^{1−τ/64}` y
  `n^{1−τ/16}` (62); excepciones `n^{1−τ/32}` (67); densidad `n^{-1/16}` y `n^{B−1}` (126, 277); riesgo `n^{−50τ/4096}` (862).
- `cut 2 τ η P = τη/(16384(P+1))` (161; def. en Part033:287 con `4096·m²`). `256` en `sample_growth` (41).
- `entropyConstant m = 64m³` (220): `C = 512` para `m = 2`, y `α = Ent.alpha(512)` fija el exponente de `lengthScale`.
- Longitud de paquete binario: `d = lengthScale D τ α = ⌈D·τ^{−2/α}⌉` (53, 321; def. Part033:390).
  `B = packetB A d = (A+4)log(2d+1)+11` (Part033:435). Rango: `rankRate C B = 10·M(C)(B+1)/log 2 + 3` (Part033:284).
- Paquetes: longitudes en `[d, 2d]` (504, 807); `copies D d = D·d⁵` (Part029:342); `reserve β = ⌈8/β⌉`, `β = ρ/10`
  (726, 983); `r ≤ (β/100)p` y `r ≤ (β/100)²·card` (391–392); `2·reserve·(6M+6)/β ≤ d` (388); `d³ ≤` total (400).
- `kindTag`: `2` para el tipo binario, `0` para el tipo «prioridad», `q` para cada primo `3 ≤ q ≤ Q` (658).
- `ScaleOK.count`: `A·log(2d+1) + 2 < d/(32·priority d)` (702). `priority d ≥ 2` si `d ≥ 2` (1039).
- `Eligible.available` (729): para `h ≤ 2d`: `2^h γ < ρ^h/2`, y las tres cotas lineales en `L` de 772.
- `Typed` (798): `Controlled (μ j) priority (e^{L/16}) (e^{(B−1)L})`, pool `≥ e^{(1−τ/256)L}`.
- `Sound` (995): parámetros `ρ/100`, `budget Z (ρ/10)`, `2·e^{τL/4096}`. `hroom`: `2H ≤ L'^{61}` (902).
- `raw_exists` (1430): margen `κ^{|I|}/2 + |R|·budget(δ,D,1)^n + 2^{|I|}|R|δ + |I|²b ≤ κ^{|I|}`.
- `finish` (2093): `|I| = 2d`, `(|I|+1)·t ≤ κ < 1`.

## 4. Cada `∀ᶠ`

| Línea | Variable | Condición (y de dónde sale) |
|---|---|---|
| 15 | `L` | `0 < f L ≤ σ`; en el caso `(log L)^{-b}` pide `L > 1` y `(log L)^b ≥ 1/σ` (25–26), o sea `L ≥ exp(σ^{−1/b})`. |
| 36–37 | `L` ⇒ `n` | `256/f(L) ≤ L` vía `Tiny` con exponente 1 (41). Umbral implícito, no explícito. |
| 52 | `D`, luego `n` | `D` de `packet_parameters` (Part033:596, no leído); `n`: 37, `n > 1`, `log n ≥ 1` (74–75). |
| 102, 105 | `d`, luego `n` | `d`: `prefix_packet` (Part033:577) y `d^{−α/2} ≤ σ` (115–116); `n`: `nonbinary_test` (Part033:2044, no leído). |
| 175, 188, 201 | `L` (hipótesis) | `0 < τ L ≤ 1`. Las conclusiones son `Tiny`, que es `∀a>0 ∀ᶠ x, 0 ≤ f x ≤ x^a` (Part028:1507): un `∀ᶠ` por cada `a`. |
| 195 | `L` | `L > 1`. |
| 232 | `n` | `eventual_nonbinary_free` (Part033:2012, no leído); uniforme en `d ≤ D·log n`. |
| 294, 297 | `d`, `n` | Los de 102/105 más `n > 1` (309). |
| 320 | `D`, `n` | Los de 52 más `sample_growth` y `n > 1` (341). |
| 706 | `d` | `ScaleOK`: `packet_scale` (Part033:482, no leído) y `d ≥ d₀`. |
| 774 | `n` | `uniform_priority_cost` (Part032:1705, no leído) con `H` `Small`. |

No hay ningún `∀ᶠ` después de la línea 782: la capa `Selection` (1086–2173) es toda finita y explícita.
Ninguno de los `∀ᶠ` de este archivo trae un umbral con exponencial iterada escrito; los umbrales grandes, si
los hay, están dentro de los cinco lemas de Part032–033 marcados «no leído». ABIERTO desde acá.

## 5. Dependencias y usos

- **Importa** `Part033` (línea 1). Usa: Part033 (`lengthScale` 390, `packetB` 435, `priority` 438, `radius` 441,
  `rankRate` 284, `cut` 287, `tolerance` 1999, `packet_scale` 482, `packet_rank_bound` 551, `prefix_packet` 577,
  `packet_parameters` 596, `scaled_test` 1568, `eventual_nonbinary_free` 2012, `nonbinary_test` 2044, `binary_test` 2069);
  Part032 (`Window` 1555, `uniform_priority_cost` 1705); Part029 (`copies` 342, `length` 345, `reserve` 348, `need` 366,
  `many_copies` 369, `Choices` 821); Part028 (`Tiny` 1507, `Small` 1616, `budget` 1764); Part027 (`deplete` 114,
  `resampling_bound` 305, `resampling_restricted` 355, `survivor_bound` 882, `OnePacket` 1952); Part026 (`Marton.ggmt` 1886).
- **Lo usan** (`grep` en Part035 y Part036; no hay Part037):
  - `Raw.finish` → Part035:152. `raw_exists` → Part035:174.
  - `eventual_fixed_bound` → Part035:1734. `eventual_binary_bound` → Part035:1846.
  - `packet_offers` → Part036:250.
  - `TypeChoice.Eligible` → 12 apariciones en Part035 (desde 443). `Parameters.layout` → Part035:587; `Parameters` → 1790.
  - `scale_ok_eventually` → Part035:1733, 1753, 1797. `type_priority_cost` → Part035:1953.
  - `lengthScale_tiny`, `cut_tiny` → Part035:1853. `Bundle.Typed` → Part035:563. `fixedUnit` → Part035:1775 (`divisor`).
  - Sólo uso interno: `sound_of_data`, `Window.collision`, `checked_of_typed`, `packet_risks`.
  - `redraw_length_density` (1161): **sin ningún uso** en Part034–036.

## 6. Dónde se pierde cuantitativamente

Todo lo que sigue es lectura de los enunciados; no calculé qué pérdida domina la tasa final. Etiqueta: PARCIAL.

1. **`|I|^{|I|}` con `|I| = 2d`** (1820 `embeddings_le`, usado en 2101 y 2135): la densidad de `OnePacket` lleva
   `(2d)^{2d}`, por la unión sobre todas las inmersiones `J ↪ I` (1695).
2. **`2^{|I|}/κ^{|I|}`** (1152, 1243, 1435): `C = 2·(2/κ)^{2d}`, por la unión sobre todos los `S ⊆ I` y por
   condicionar a `W^I`. Con 1, la densidad total es `≤ 2(2/κ)^{2d}(2d)^{2d}/t`, con `t ≤ κ/(2d+1)`.
3. **`δ` exponencialmente chico** (1430): el margen fuerza `δ ≤ κ^{2d}/(2·2^{2d}|R|)`; `1/δ` es la cota global de
   `Controlled` (1646, 2004), que en `Typed` se toma `n^{B−1}` (812).
4. **Factorial** (481): `D` múltiplo de `∏_{i∈T}(2d_i)!`, y la longitud total es `H = (4d+2|T|)·D·d⁵` (506).
   Por Part035:1775 (`splice d 1`) el producto corre sólo sobre los tipos fijos (prioridad y primos `≤ Q`), cuyos
   `d_i` salen de `∀ᶠ d` sin depender de `n` — esto último lo infiero de 294 y no lo verifiqué en Part035.
5. **Potencia alta de `log L`** (53, 200–209): `d = ⌈Dτ^{−2/α}⌉`; con `τ = (log L)^{-b}` es `d ≈ D(log L)^{2b/α}`,
   `α = α(512)`. No leí `Ent.eps`; si `α` es chico el exponente `2b/α` es grande.
6. **`exp((log L)^M)`** (55, 159, 189): `1/θ ≤ exp(1/τ + (log L)^M + 16384(P+1))`; casi-polinomial en `L`.
   El archivo sólo registra que es `Tiny` (`≤ L^a` eventualmente), sin umbral.
7. **`4096` en el exponente** (862, 936, 995): riesgos y colisiones se miden contra `n^{τ/4096}`; y
   `Choices.messages` (Part029:830) pide `(1+Hk)^{TJ²} ≤ n^{τ/4096}` (usado en 948). Ahí se acota `k`.
8. **`Tiny` es cualitativo** (174–209, 772): toda la parte de escala se prueba «`≤ L^a` para todo `a`, eventualmente».
   Es la razón estructural por la que este archivo no da tasa: el umbral en `L` nunca se escribe.

## 7. Tres cambios baratos (candidatos, sin compilar)

1. **Inmersión canónica por subconjunto** (1801 `slice_layout`, 1686 `varying_projection`, 1820): `e s` se elige por
   `choice` para cada `s`; si se elige como función de `pick s` solamente, la unión de 1695 corre sobre los
   subconjuntos de tamaño `l` y el factor `(2d)^{2d}` baja a `C(2d,l) ≤ 4^d`. Ahorra `d·log d` en el exponente.
   Requiere tocar `varying_projection` (unión sobre la imagen de `e`, no sobre todo `J ↪ I`). PARCIAL: no verifiqué
   que ese factor sea el que manda aguas abajo en Part035.
2. **Usar `redraw_length_density`** (1161, ya probado y sin uso): como `finish` rebana por longitud `l`, la cota
   `2^{|I|}` de `source_density` (1243) puede ser `C(|I|, l)`. Mejora sólo una constante en el exponente (`2^{2d}` → `≤ 4^d`
   en el peor caso, igual orden): ganancia real sólo si `l` queda cerca de `d` o de `2d`. Probablemente nula. PARCIAL.
3. **`fixedUnit` por mcm** (481, 519–523): `layout_fits` sólo usa que cada cardinal `a ∈ [d_i, 2d_i]` divide a `D`.
   Alcanza `D` múltiplo de `mcm(1..2·max d_i)`, del orden de `e^{2 max d_i}`, en vez de `∏(2d_i)!`. Baja `H` y con
   él el umbral de `type_priority_cost` y de `Window`. Si los `d_i` fijos son constantes (punto 6.4), sólo mueve
   constantes y umbrales, no el orden. PARCIAL.

## Qué queda probado

Nada nuevo: es un mapa de lectura. Queda registrado, con línea, que `Part034` no contiene exponenciales iteradas
ni `∀ᶠ` con umbral explícito, y que su parte `Selection` es finita.

## Qué no

No decidí cuál de las pérdidas de §6 entra en la tasa final ni si alguno de los cinco `∀ᶠ` heredados de Part032–033
esconde un umbral alto. No compilé ningún cambio de §7.

## Primer paso que falla o falta

Falta leer `Ent.eps`/`Ent.alpha` (Part033:250) para saber el valor de `2b/α`, y Part035:1733–1960, donde se
instancian `d`, `W`, `K` y se ve qué cota de §6 fija `W(L)`.

## Siguiente paso concreto

Leer Part035:1840–1960 (elección de `TypeChoice`) con este mapa al lado y anotar `W(L)` en función de `d`, `κ`, `t`:
eso dice si el cambio 1 de §7 mueve algo.

ESTADO: PARCIAL — mapa de lectura; leí los 90 lemas y 31 definiciones del archivo, y tabulé los 20 principales con su línea.
