# La cadena de casi-gemelos en la convencion de (RAM): identidad reescrita y verificada

> **Que es esto.** Cierra el pendiente que `R1_empalme_producto` abrio hace un rato: la identidad
> de `R1_casigem_doble` esta en la convencion **aditiva** y (RAM) usa la de **producto**, asi que
> habia que reescribirla. Hecho, y **verificado a `2,41e-15`**.
>
> Etiquetas: **Derivado / Verificado (precision de maquina, 21 celdas) / la cadena queda en la
> convencion de (RAM)**.

---

## 1. El objeto resulta ser conocido

Con `Q_{uv} = 1 - 2·deg_u deg_v/(2|E|)` el modelo producto en `+-1` y `M = J - 2A`:

```
Y := M - Q = -2·[ A - d·d^T/(2|E|) ] = -2·X_c
```

⟹ **el centrado por producto ES la matriz de MODULARIDAD** `X_c = A - d d^T/(2|E|)`.

## 2. La identidad nueva — *Derivada y verificada*

> Con `s_u := Σ_{w∈N(u)} deg_w` (suma de grados de los vecinos) y `S₂ := Σ_w deg_w²`:
> ```
> (X_c²)_{uv} = codeg(u,v) - (deg_v·s_u + deg_u·s_v)/(2|E|) + deg_u·deg_v·S₂/(2|E|)²
> ```
> y `ρ̌(u,v) := ⟨Y_u,Y_v⟩/m = 4·(X_c²)_{uv}/m`.

**(P-1) verificada a `2,41e-15`** — precision de maquina, 7 hosts x 3 tamanos.

## 3. La cadena, con la misma estructura

```
#{d(u,v) ≤ δm}  ≤  Σρ̌²/η̌²  =  (16/(m²η̌²))·tr(X_c⁴)  ≤  (16/(m²η̌²))·λ_c²·‖X_c‖_F²  =  O(m)
```

**(P-2)** `tr(X_c⁴) ≤ λ_c²‖X_c‖_F²` vale en 21/21 · **(P-3)** la desigualdad de la cadena vale en
21/21 · **(P-4) dientes**: `umbral` y `2cliques` (fuera de clase) dan `λ²/m` creciendo como `m`, y
`explotado` queda **admitido** (`cota/m = 3,1-3,3` con exactamente `m` casi-gemelos reales).

## 4. Y la comparacion entre convenciones

```
λ²/m           m=256   512   1024        (sobre A, no sobre M: son 4x mas chicos que en la otra nota)
gnp   producto  1,002 0,996 1,014        gnp   aditivo  1,001 0,996 1,013
aks   producto  0,990 0,966 0,987        aks   aditivo  0,990 0,965 0,976
mult2 producto  0,961 0,953 0,970        mult2 aditivo  0,961 0,953 0,968
umbral producto 15,34 30,68 61,35        umbral aditivo  6,64 13,13 26,08
```

- **A `m ≤ 1024` las dos convenciones dan lo MISMO** en los hosts en clase — coherente con
  `R1_empalme_producto`, donde la divergencia recien aparece a `m ≥ 4096`. ⟹ **no hay
  contradiccion**: el motivo para preferir la de producto es la evidencia de `m=4096` mas el hecho
  de que es la de (RAM).
- ★ **Y una salvedad que no esperaba**: para `umbral` la convencion de **producto es 2,3x PEOR**
  que la aditiva. O sea que **ninguna domina**: la de producto gana contra estructura
  multiplicativa y pierde contra estructura de umbral. Las dos crecen como `m` ahi (esta fuera de
  clase, asi que no afecta la cadena) — pero conviene tenerlo escrito.

## 5. Estado

```
(P-3) cuantitativo  ⟸ (CASI-GEMELOS) ⟸ tr(X_c⁴) ≤ λ_c²‖X_c‖_F²  +  B_spec sobre X_c  +  p₀
      identidad EXACTA en la convencion de (RAM) ✓ · cadena verificada 21/21 ✓
      ⟹ el empalme con el lema B.1/B.2 de (RAM) queda hecho: mismo objeto, misma convencion
```

⚠ **Sin poder para la version fina**: `#cerca = 0` en todos los hosts en clase, asi que el `η̌`
exacto no se puede medir ahi (mismo limite que en la convencion aditiva). Lo que se verifica es
la identidad, la desigualdad, y los dientes.
⚠ Y `B_spec` sigue siendo **Medida y no Probada** — ahora sobre `X_c` en vez de `PAP`.

> ⚠⚠⚠ **REFUTADA COMO GLOBAL el 19/08 — `R1_bspec_falsa_en_clase_2026-08-19.md`**: el host `2com` (dos comunidades aleatorias, `hom` en la clase) tiene modularidad con autovalor `m/18 = Θ(m)`. ✅ La reparación es **DEFLACIÓN** de los top-`O(polylog)` autovectores — medida: mata la estructura y **conserva los gemelos** — y el enunciado corregido **es el F.1 de (RAM)**. La cadena queda condicional a **(B_spec-defl)** + **deslocalización del top-r**.

## 6. Codigo

```
codigo/R1_casigem_producto.py   la identidad y la cadena en la convencion de producto, (P-1)…(P-5)
```
