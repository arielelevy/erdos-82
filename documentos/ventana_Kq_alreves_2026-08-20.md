# El lema K(q)-al-revés, hecho — y NO era escritura: la ventana probada existe pero es 1000× más débil que la que se necesita

> **Qué es esto.** El intento de escribir el lema-ventana leyendo las curvas del repo y la
> literatura al revés. Resultado en tres piezas: (1) **la curva `K(q)` de (RAM) es VACÍA para
> la clase de R1** (tope probado `0,75`, con la mejora pendiente `1,04`, contra `C_R = 2,5`);
> (2) **la ventana constante SÍ existe con constantes probadas** (Erdős–Szemerédi con la
> versión explícita de Liu 2026): `q̄₀ ≈ 3,5·10⁻⁴` a `C_R = 2,5` — cierra lo CUALITATIVO;
> (3) **la brecha cuantitativa tiene nombre y es una pared clásica**: los consumidores piden
> `q̄₀ ≈ 0,26–0,43` y ni la constante optimista `c_ES = 1` llega (`0,14`) — la ventana afilada
> es pariente de mejorar las tasas de cotas inferiores de Ramsey (la barrera `½`-vs-`2`).
>
> ⚠⚠ **Y esto corrige mi etiqueta de ayer**: dije que el lema era «empalme de escritura sobre
> curvas ya computadas». **Falso** — al ir a escribirlo, la curva computada no llega ni al
> orden de magnitud. Segunda vez en dos días la misma lección (`R1_A_no_es_elemental`):
> *«es escritura» es una afirmación, y se testea escribiendo.*
>
> Etiquetas: **Probado (la ventana débil, con constantes) / Derivado (los cruces y la
> lectura al revés) / la ventana FUERTE queda como HIPÓTESIS de host (Medida por la curva
> adversarial de `ventana_densidad`, no Probada) / la brecha: pared clásica, con nombre.**

---

## 1. La curva `K(q)` del repo, evaluada y leída al revés

`conjunta_np.K` (la envolvente GNNW de (RAM), validada contra dos implementaciones):

```
q        0,50    0,60    0,75    0,90    0,99    0,999
K(q)    0,505   0,551   0,621   0,695   0,746   0,751     ← tasa PROBADA hom ≥ K(q)·log₂m
```

Tope `≈ 0,75` (con la mejora pendiente `K(p→1) → 2·0,5193 ≈ 1,04`, aún sin escribir).
⟹ **leída al revés** («`hom ≤ C_R·log₂m` ⟹ `q ≤ K⁻¹(C_R)`»): para `C_R ≥ 0,76` (o `1,04`)
**no existe `K⁻¹(C_R)`: la ventana vía `K` es VACÍA**. La clase de R1 es `C_R = 2–2,5`.
La curva `K` sirve del lado (RAM) (donde `C ≈ ½ + δ`), no del lado R1. **Eso es lo que mi
etiqueta de ayer no vio.**

## 2. La ventana que SÍ está probada: ES con constantes explícitas (Liu 2026)

**Teorema (Erdős–Szemerédi 1972; versión con dependencias explícitas: D. Liu,
arXiv:2602.03865, feb 2026):** si `G ⊆ K_n` tiene `≥ (1−1/k)·C(n,2)` aristas, entonces
`hom(G) ≥ C·k·log n/log k` con `C = 0,01`, válido para `k ≤ n/(3C)`.

**Al revés** (`0,01·k/ln k ≤ C_R/ln 2`), y con el trivial Erdős–Szekeres (`½log₂m`) y `K(q)`
como pisos en el medio:

```
C_R     k₀           ventana probada (ambos lados, por complemento)
2,0     2.224        q̄ ≥ 4,5·10⁻⁴
2,5     2.872        q̄ ≥ 3,5·10⁻⁴
3,0     3.536        q̄ ≥ 2,8·10⁻⁴
(ES con c = 0,01 recién supera al trivial ½log₂m en q̄ ≤ 2,3·10⁻³)
```

⟹ **Lema (ventana débil, Probado):** todo `C_R`-Ramsey tiene todas sus densidades de
inducidos `Θ(m)` en `[q̄₀, 1−q̄₀]` con `q̄₀ = q̄₀(C_R)` **constante** (tabla). Es la primera
ventana con constantes del repo, y cierra lo **cualitativo** (existe ventana constante).

## 3. La brecha cuantitativa — y es una pared con nombre

```
lo que piden los consumidores      q̄₀ ≈ 0,26  (deloc: κ_max ≤ 0,237 en el grid)
                                   q̄₀ ≈ 0,43  (la ventana random 2^{−2/C})
lo probado (c_ES = 0,01)           q̄₀ ≈ 3,5·10⁻⁴          — 1000× por debajo
con c_ES optimista = 1             q̄₀ ≈ 0,14               — TODAVÍA por debajo
```

Ni siquiera la constante `c_ES = 1` (muy por encima de lo probado) alcanza el `0,26` que la
deslocalización necesita. **La razón es estructural**: en densidad moderada, la mejor cota
inferior probada de `hom` es `Θ(1)·log₂m` con constante `≤ 1`, mientras el random vale
`2log₂m/log₂(1/q̄)` — el mismo gap `½`-vs-`2` de las cotas inferiores de Ramsey diagonales,
abierto desde Erdős 1947. ⟹ **la ventana FUERTE es equivalente-en-dificultad a mejorar las
tasas biased-Ramsey**: no es escritura, no es empalme; es una pared clásica y famosa.

## 4. Dónde queda cada consumidor

- **La ventana fuerte pasa a HIPÓTESIS de host** — misma categoría que `B_spec-defl`:
  **Medida** (la curva adversarial de `ventana_densidad_2026-08-20`: afeite aditivo, no
  aplanamiento, con instrumento de poder certificado), **no Probada**. Los enunciados
  condicionales de deloc/bloques-atómico/borrado deben citarla así.
- **Cualquier mejora en biased-Ramsey lower bounds transfiere directo** a los tres — la
  pieza es exógena y compartida, como `δ*` lo era para (RAM).
- La ventana débil probada (`3,5·10⁻⁴`) sí excluye los extremos `q̄ = o(1)` — suficiente
  para los usos donde el adversario necesitaría densidades degeneradas, no para el cap de κ.

## 5. Código y fuentes

```
codigo/conjunta_np.py         la curva K (existente); evaluada arriba
(los cruces k₀(C_R): cuenta de 10 líneas, sesión 20/08 — tabla §2)
arXiv:2602.03865 (Liu 2026)   ES con dependencias explícitas, C = 0,01
```
