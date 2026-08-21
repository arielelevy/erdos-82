# ⚠⚠⚠ NOTA RETIRADA (21/08, gate B) — el contraejemplo estaba mal construido y está fuera de clase

> **ESTA NOTA QUEDA COMO REGISTRO HISTÓRICO. Su conclusión no vale.**
> (1) BUG propio: `R1_deloc.py comunidades(m,[0.75])` construía un `G(m,0.75)` HOMOGÉNEO,
> no dos comunidades (verificado y corregido el 21/08). (2) El `2com` bien construido NO
> está en la clase: testigo CP-SAT de clique 26 verificado a mano contra el cap 25 a
> `m=1024` (primer momento: `ω ≈ 43` en el bloque denso). (3) Con `p_in` dentro del cap de
> densidad de la clase, `κ = λ/m ≤ 0,044` y decreciendo, contra el escape `0,237`.
> ⟹ **`B_spec` global NO está refutada dentro de la clase.** Detalle:
> `GATE_paperB_2026-08-21.md` §1a.

# (histórico) `B_spec` GLOBAL ES FALSA DENTRO DE LA CLASE — y la reparación es DEFLACIÓN (= F.1 de RAM)

> **Qué es esto.** Al identificar el centrado de (RAM) con la **modularidad**
> (`R1_casigem_producto`) apareció el contraejemplo: **dos comunidades aleatorias con densidades
> distintas**. Es `C`-Ramsey (todo es aleatorio con densidades constantes ⟹ `hom = O(log m)`) y su
> modularidad tiene un autovalor `Θ(m)`. **La hipótesis de la que `(P-3)` cuantitativo colgaba es
> falsa tal como estaba enunciada.**
>
> **Y la reparación está medida y funciona**: la estructura comunitaria es de **rango bajo**, y un
> rango bajo infla el **espectro** pero no las **entradas** — los gemelos viven en entradas.
> Deflactar los top-`O(polylog)` autovectores mata la estructura y **conserva los gemelos**.
> **Es exactamente la forma del Lema F.1 de (RAM)** (*«el espectro dañino es SIEMPRE de rango
> `O(log³m)`»*), reencontrada desde R1.
>
> Etiquetas: **Refutación (de `B_spec` global en clase) / Medida (contraejemplo + reparación) /
> la cadena queda condicional a `B_spec`-DEFLACTADA**.

---

## 1. El contraejemplo — derivado y medido

**Host `2com`**: mitad de los vértices con densidad interna `¾`, todo lo demás `½`.

*Derivación.* `E[A]` es de rango 2 por bloques, y `d·dᵗ/(2|E|)` sólo puede cancelar **una**
dirección. Con grados `5m/8` y `m/2`, `2|E| = 9m²/16`, el residuo por bloques es
`±(3/4 − 25/36) = ±1/18` ⟹ **rango 1 con autovalor `m/18`**.

*Medido* (`λ_top(X_c)/m`): `0,0691 · 0,0609 · 0,0602 · 0,0572` en `m = 256..2048` → **`1/18 =
0,0556`** ✓. Y `hom_greedy = 14, 17, 21, 21` contra `2log₂m = 16, 18, 20, 22`: **en la clase**
(⚠ greedy es cota inferior; a estos tamaños sobre hosts aleatorios está cerca del real, pero el
certificado CP-SAT queda pendiente — la VM está caída).

⟹ **`σ_max(X_c) = O(√(m·polylog))` es FALSA para `C`-Ramsey.** La cadena de casi-gemelos, tal
como quedó escrita esta mañana, tiene una hipótesis falsa en la clase: su cota se vuelve
`Θ(m²)`-vacía sobre `2com` — un host que tiene **cero** casi-gemelos.

## 2. ★ Por qué NO mata a (CASI-GEMELOS), y cuál es la reparación

El autovalor estructural es de **rango bajo**, y un rango bajo con autovectores deslocalizados
aporta a cada **entrada** de `X_c²` sólo `λ²·|v_u v_v| ≈ (m/18)²/m = m/324` ⟹
`ρ̌ ≈ 4/324 = 0,012` — **lejos del `ρ̌ ≈ 1` que un casi-gemelo necesita**. La estructura infla el
**segundo momento** (el paso de Markov), no las entradas grandes. **El paso derrochón es Markov,
no la identidad.**

✅ **Reparación: DEFLACIÓN.** `X_d := X_c − Σ_{i≤r} λ_i v_i v_iᵗ` con `r = O(polylog)`, y Markov
sobre `ρ̃ = 4(X_d²)_{uv}/m`. Medido con `r = 8`:

```
host        m     λ_top/m    Σρ̌²/m sin defl   Σρ̃²/m defl   ρ̃_max defl   #casigem
gnp       1024     0,032         1,002           0,942         0,137          0
2com      1024     0,060         1,069           0,835         0,151          0
4com      1024     0,037         1,008           0,931         0,140          0
explotado 1024     0,044         2,996           2,664         0,990       1024
```

- **`2com` y `4com` bajan al nivel de `gnp`** (`0,84–0,93`): la deflación mata la estructura. ⚠ A
  `m ≤ 1024` el `Σρ̌²` sin deflactar **todavía parece sano** (`1,07`) porque el término estructural
  `16c⁴m` recién domina a `m` grande — la trampa del `m` chico, una vez más; por eso el
  contraejemplo se estableció por el **autovalor** (`Θ(m)` limpio), no por el segundo momento.
- ★ **Y `explotado` RETIENE `ρ̃_max = 0,979/0,990` tras deflactar**: los gemelos sobreviven,
  porque su señal está **concentrada en entradas**, que es ortogonal a estar concentrada en el
  espectro. **La deflación separa exactamente lo que hay que separar.**

## 3. ★★ El enunciado corregido — y es el F.1 de (RAM)

> **(B_spec-defl)** Para todo `C`-Ramsey existe `r = O(polylog m)` tal que
> `σ_{r+1}(X_c) = O(√(m·polylog))` — el espectro de la modularidad, **quitando `r` direcciones**,
> es del orden aleatorio.

Eso **es** la forma del **Lema F.1 de (RAM)**: *«el espectro dañino es SIEMPRE de rango
`O(log³m)`»*. R1 la reencuentra desde el contraejemplo — y le da un contenido nuevo: el rango bajo
**es** la estructura de comunidades que un `C`-Ramsey puede tener sin subir su `hom`.

La cadena queda:

```
#{casigem} ≤ (16/(m²η̃²))·tr(X_d⁴) + (aporte del top-r a las entradas: ≤ 4rλ_max²/m² por entrada,
              chico si los autovectores están deslocalizados)
⟹ (P-3) cuantitativo  ⟸  (B_spec-defl)  +  deslocalización del top-r  +  p₀
```

⚠ **Dos hipótesis nuevas donde había una**: la deflactada **y** la deslocalización (un autovector
localizado en `O(1)` coordenadas rompería el argumento del aporte por entrada — hay que decirlo).
⚠ Y (B_spec-defl) sigue **Medida, no Probada** — pero ahora es un enunciado que **no** tiene el
contraejemplo obvio, y que coincide con lo que (RAM) ya usa.

## 4. La secuencia del día, dicha entera

```
mañana   la cadena "cierra con doble centrado"          → convención equivocada (aditiva)
mediodía reescrita en la convención de (RAM) (X_c)      → identidad exacta, empalme hecho
ahora    B_spec global sobre X_c: FALSA EN CLASE        → contraejemplo 2com, λ = m/18
         reparación: DEFLACIÓN                          → medida, y ES el F.1 de (RAM)
```

Cada paso corrigió al anterior, y el objeto final es **más débil, más verdadero y coincide con lo
que la otra línea del repo ya tenía**. Eso es señal de estar cerca del enunciado correcto.

## 5. Código

```
codigo/R1_casigem_producto.py   la cadena en convención de producto (la de esta mañana)
(el contraejemplo y la deflación: scripts efímeros de esta nota, tablas arriba; portar a la VM
 cuando vuelva para certificar hom de 2com con CP-SAT y escalar a m = 4096..16384)
```
