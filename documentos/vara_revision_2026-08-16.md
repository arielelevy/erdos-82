# Revisión a fondo de la vara: tres hallazgos, y uno me corrige a mí

**2026-08-16 (noche).** Pasada cuidadosa sobre lo que se afirmó hoy acerca de la vara —
tanto lo del repo como lo que escribí yo hace un rato. Estado global:
`estado_2026-08-09.md`. Verificación: `codigo/vara_pendiente_real.py`, `vara_por_delta.py`.

---

## 1. La condición de cierre es una vara **FIJA** — re-derivada

`TD_cierre` §3.1 da `y·ε ≤ C·y²·m^{c−½}/x · (Σ/2^k)`. Con la curva operativa
`k = c·log₂m − 3` y la cota del layer-cake `Σ ≤ (1+ϱ)^k`:

```
Σ/2^k ≤ ((1+ϱ)/2)^k = m^{c·log₂((1+ϱ)/2)}·O(1) ,     m^{c−½} = m^{δ}
⟹ y·ε ≲ (y²/x)·m^{δ + c·log₂((1+ϱ)/2)}
y·ε = o(1)  ⟺  δ + c·log₂((1+ϱ)/2) < 0  ⟺  1+ϱ < 2^{1−δ/c}
```

**Es un umbral fijo, no móvil.** (Y depende de `δ`: la §2 de `vara_probable` sigue en pie.)

## 2. ⚠ `S3` compara contra la cota superior, no contra el cierre

En el código, `rho_typ = lam_cur[2]^{1/(2(k−1))}` — sale de **`Λ` en `w = 1` solamente**,
no del perfil. Y `1+ϱ_typ` es precisamente el **término principal del layer-cake**, o sea
una **cota superior de `Σ^{1/k}`**.

⟹ `S3` verifica que **el objeto crece más despacio que su propia cota**. Eso es un chequeo
de consistencia útil —dice que la cota no se cruza con el objeto— pero **no establece el
cierre**, que se juega contra el umbral fijo de §1. La nota de la vara usaba S3 como
respuesta a la alarma de la extrapolación (*"la comparación correcta no es contra una
constante"*), y **sí es contra una constante**.

## 3. ★ Pero la alarma era un **artefacto del reemplazo** — y esto cambia la lectura

La pendiente `+0,044` que fundaba la alarma está calculada sobre la serie **con el
reemplazo `Λ:=1`**. Y las celdas sin resolver están **exactamente en `k = 5` y `k = 7`**:

```
   k  noresu   gnp S1   gnp pt   spr S1   spr pt
   3   False    1,625    1,626    1,651    1,651
   4   False    1,700    1,701    1,724    1,724
   5    SI      1,811    1,598    1,827    1,624     <- inflados por el reemplazo
   6   False    1,655    1,655    1,680    1,680
   7    SI      1,869    1,584    1,880    1,610     <- inflados por el reemplazo
```

**El reemplazo infla exactamente los dos puntos que crean la pendiente positiva.** Sobre la
serie puntual:

```
            con reemplazo    puntual
gnp             +0,0443      −0,0130
spread          +0,0414      −0,0126
```

**La pendiente real es NEGATIVA en los dos hosts sanos.** El objeto no crece: decrece
levemente. Y con pendiente negativa **no hay cruce** — la extrapolación "cruza en
`k ≈ 8,6`" sale íntegramente del artefacto.

## 4. ⚠ Y me corrijo a mí mismo: mi corrección anterior fue demasiado lejos

Hace un rato escribí que *"la ruta que cité no prueba nada"* porque el DFT muestra
`tasa → 1`. **Eso sobredimensiona el hallazgo.** El DFT mide la tasa **en `w = 1`**
(`ratio^{1/(k−1)}`), y el propio `P1_puro` §10 dice que ahí el aporte al agregado es
`k·k^{−0,9} = k^{0,1}` — despreciable contra `1,947^k`. Lo que el DFT mata es **la lectura
por-vértice uniforme**, no el layer-cake entero: los `w` altos, que es donde vive el
agregado medido, no están tocados por esa medición.

Enunciado correcto: **el layer-cake sigue siendo una ruta viable para el agregado; lo que
está refutado es suponer que un único `ϱ₀` gobierna todos los `w`.**

## 5. Dónde queda la vara, después de revisar

```
la condición                umbral FIJO 2^{1−δ/c} — T1 pide 1,90995, T2 pide 1,94143
el margen hoy               0,79 % (T1) / 2,45 % (T2) en Σ · 1,18× / 1,88× en δ
la tendencia medida         puntual: NEGATIVA (−0,013) en los dos hosts sanos
                            ⚠ la de +0,044 que se citaba es artefacto del reemplazo
S3 como defensa             NO sirve: compara contra la cota superior, no contra el umbral
el DFT (tasa → 1, k ≈ 80)   real, pero es w = 1, donde el aporte es k^{0,1}
la ruta de prueba           layer-cake VIVO para el agregado, con Λ_w por perfil;
                            muerto sólo el ϱ₀ único para todos los w
```

⚠ **Lo que nada de esto prueba.** Cinco puntos con `k ≤ 7` no determinan una asintótica, y
la lección del DFT a `k = 80` es exactamente ésa: una ley `1/k` se disfrazó de geométrica en
ventana corta y produjo un "margen 28 %" que hubo que retirar. **La pendiente negativa del
puntual quita la alarma; no la reemplaza por una garantía.**

⟹ **Y esto vuelve a subir el valor de la corrida que está en la VM**: no sólo mejora el
margen de `0,79 %` a `~10,8 %`, sino que **elimina el artefacto que contamina la tendencia**,
que es el observable del que depende toda la discusión asintótica.
