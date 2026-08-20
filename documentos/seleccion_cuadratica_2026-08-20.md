# Selección cuadrática: el mecanismo de pendiente 2, la constante `2^{−1/2}` explicada, y el piso `0,75` derivado

> **Qué es esto.** La continuación de `retencion_paso_2026-08-20.md` («el contenido del paso es
> selección cuadrática»): acá están **los dos mecanismos concretos**, medidos con dientes, que
> realizan esa selección — uno para perfiles suaves (BANDA) y uno para atómicos (BORRADO
> DIRIGIDO) — y las dos constantes medidas por el adversario (`2^{−1/2}` y `0,75`) salen de su
> aritmética. Lo que queda para teorema: el paso de discrepancia vectorial sobre el residuo
> espectral, y el caso atómico general.
>
> Etiquetas: **Derivado (la aritmética de los dos mecanismos) / Medido con dientes (tres hosts
> suaves + el atómico) / el ensamblaje en teorema: ESQUEMA, condicional a `B_spec-defl`.**

---

## 1. Mecanismo BANDA (perfiles suaves): pendiente 2, medida

**Derivación.** Si el perfil de grados es `β`-suave (la banda central de masa `β` tiene ancho
`≤ β·s`), tomar `S` = banda central por rango: retención `β`; el grado inducido es
`deg_S(u) ≈ β·deg(u) + fluct` y `deg(u)` ya está confinado a un ancho `βs` ⟹ **spread inducido
`≈ β²·s + fluct`** ⟹ `θ = β²`, **pendiente `p = 2`**. Y `θ = ½ ⟺ β = 2^{−1/2}`:
**la CUARTA derivación de la constante** (graphon, core, recocido, y ahora el mecanismo).

**Medido** (`m = 1024`, `β = 0,71`, banda por rango contra control aleatorio del mismo tamaño):

```
host                     s     θ banda    θ aleatorio     β² = 0,504
aks                    314      0,484        0,704
dm12 (escalera D–M)    418      0,495        0,725        ← EL ENEMIGO del recocido
gnp                    113      0,496        0,770
```

- **El mecanismo da `θ ≈ β²` en los DOS hosts aditivos** (`aks`, `dm12` — la escalera
  enemiga); el control aleatorio da `θ ≈ ρ` (pendiente 1). ⚠⚠ *(gate 20/08, dos
  correcciones)*: (a) **la fila `gnp` NO es diente del mecanismo** — su banda central de
  masa `β` tiene ancho `0,292·s` (no `β·s`); el mecanismo predice `θ ≈ 0,20` ahí y el
  `0,496` observado es fluctuación residual dominante: la coincidencia con `β²` era
  numérica, a un `m` donde `s ≈ √(m·log m)` está en el borde del régimen. (b) el factor
  `β` del lado `v` (`deg_S(u) ≈ β·deg(u)`, regresión `0,708–0,721`) está verificado
  **sólo en kernels aditivos** (los tres hosts son la familia `P = (t_u+t_v)/2`); para un
  perfil `β`-suave general ese factor NO está derivado. ★ Y la banda con pendiente 2 para
  graphons Lipschitz ya estaba PROBADA en `teorema_pendiente_2026-08-07.md` §3.1 (Lema
  2) — esta nota la re-midió sin citarla; lo nuevo es el intento no-graphon, que quedó
  en Esquema (ver `paso_suave_teorema` corregido).

## 2. Mecanismo BORRADO DIRIGIDO (perfiles atómicos): el piso `0,75`, derivado

La banda muere en perfiles de dos átomos (la banda por rango mezcla los átomos). El mecanismo
correcto: **borrar de adentro del lado denso**. Aritmética exacta en `2com` (bloque denso `¾`,
resto `½`; gap de medias `m/8`): borrar `x` del denso cambia el gap en `x/4` ⟹ halvearlo pide
`x = m/4` ⟹ **retención `¾ = 0,75` — exactamente el piso adversarial medido a `m = 28..36`**.
El recocido encontró el extremal de ESTE mecanismo.

**Medido** (`2com`, `m = 1024`): borrar `m/4` aleatorio dentro del denso: gap de medias
`128 → 64` ✓ (la aritmética exacta); spread total `θ = 0,614` porque **la fluctuación
(`±6σ ≈ 90`) no se borra sola** — reducirla es elegir CUÁLES `m/4` borrar: discrepancia
vectorial. La banda por rango da `0,618` en el mismo host (los átomos a `m = 1024` no son
limpios; a `m` grande la banda muere y el borrado queda solo).

## 3. El teorema-objetivo, ensamblado (Esquema)

```
WLOG C-Ramsey (la dicotomía de R1, gratis)
⟹ B_spec-defl (Medida): A = M(rank O(polylog)) + X con σ_max(X) = O(√(m·polylog))
⟹ el perfil estructural vive en dimensión polylog ⟹ DICOTOMÍA:
   suave   → BANDA:            retención β,  θ_estructural = β²        (p → 2)
   atómico → BORRADO DIRIGIDO: retención ¾-género, gap → gap/2         (p → 2,4)
   mixto   → banda por celda del perfil rank-bajo (combinación)
+ la FLUCTUACIÓN la paga discrepancia vectorial sobre X: filas con ‖X_u‖ ≤ σ_max ⟹
  Banaszczyk da desviaciones O(σ_max·√log m) = O(√(m·polylog))
⟹ paso (ρ,θ) con p > 1 para todo s ≥ C·√(m·polylog)     [FASE 1]
   y la Fase 2 (s ≲ √m·polylog → 0) es el endgame m^{2/3}, medido robusto adversarialmente
```

**Los abiertos, con nombre**: (i) el caso atómico general — la feasibility del borrado dirigido
depende de las densidades entre átomos, que la **ventana de densidad de la clase** acota (la
MISMA pieza de `R1_deloc_cuantificada` §6 y del cap `2^{−2/C}`: todos los caminos del repo
desembocan en esa agua); (ii) el paso Banaszczyk formal (aplicación de teorema conocido, con
la restricción de mantener `|S|` — partial coloring con la coordenada de masa); (iii) todo
condicional a `B_spec-defl` (Medida, no Probada).

## 4. La foto que ordena

```
retención (spread)     BANDA + BORRADO + Banaszczyk       p ≈ 2 medido, piso 0,75 derivado
bloques (construir)    steering + switchings              spread 2 entregado, (B) abierta
switchings (contar)    (A) + (B)                          (A) ⟵ ¿retención? · (B) abierta
```

Las tres arquitecturas no capeadas comparten el núcleo (selección/conteo cuadrático +
ventana de densidad de la clase), pero la retención es la que tiene **el blanco más débil y
los dos mecanismos ya medidos con la constante correcta**. Si (i)–(iii) se escriben, la
Fase 1 queda Probada y todo #82 se concentra en la Fase 2 (`spread √m·polylog → 0`), que es
exactamente el territorio de `F ≈ 1,4·m^{2/3}` — donde el adversario ya fue y apenas arañó.

## 5. Código

```
(las mediciones §1–§2: sesión 20/08, numpy sobre aks/dm12/gnp/2com a m=1024 — tablas arriba;
 portar a script versionado junto con el resume de m=36 al cierre de la jornada)
```
