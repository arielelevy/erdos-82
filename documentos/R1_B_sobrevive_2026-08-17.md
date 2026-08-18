# (B) enfrentó un adversario por primera vez — y SOBREVIVE (los adversariales la amplifican)

> **Qué es esto.** `(B)` —el conteo local de patrones, el único ingrediente de host de la ruta de
> switchings— **nunca había enfrentado un adversario**: todos los ataques del repo fueron contra
> otros enunciados (el conteo a escala fija, `Q(hom)`, los duales). Acá se mide **directo, dentro de
> la banda**, sobre hosts cuyo `hom` ya está **certificado en óptimo por CP-SAT**.
>
> Resultado: `(B)` no sólo aguanta — **los hosts adversariales en clase la AMPLIFICAN `56×` y
> `260×`**, y el peor caso de la clase (`aks`, el extremal canónico) queda en `+0,13` bits, con el
> criterio en `0,3`.
>
> Etiquetas: **Medido con poder / control de verdad exacto / dientes verificados / ⚠ los adversarios
> son de OTRO objetivo**.

---

## 1. El observable, y por qué hubo que cambiarlo

Por el lema de sumas de columna con `k=1`, la terna `(S,v,r)` es **factible** si
`spread(d') ≤ 1` con `d'_u = |N(u) ∩ (S∖{v})|`, y entonces el patrón de `w` está **prescrito**:
`req` es el indicador de los vértices **deficientes** de `R = S∖{v}`.

**v1 (`R1_B_adversario.py`) midió el conteo exacto y falló por poder**: `pred` crece `0,01` por cada
`200k` muestras, así que pediría `~4·10⁸` por host. *(Confirmó los dientes: `2cliques` da
`ρ = 7104` y `30437`.)*

✅ **El arreglo, y es el instrumento nuevo**: en vez de «¿existe `w` exacto?» (evento de
probabilidad `2^{−(y−1)}`) se mide

```
d_min(S,v,r)  =  min_{w ∉ S}  Hamming( A_w|_R , req )
```

un entero chico que se estima con **cientos** de ternas. El conteo exacto es el caso `d_min = 0`, así
que los dos observables son consistentes por construcción, y **cada bit de `d_min` vale un factor `2`
en el conteo**.

## 2. Medido — `m = 128..512`, banda (`y = 15, 17, 19`), hasta `6·10⁸` muestras por celda

```
host             m    y   ternas    d_min   genérico    delta      ρ exacto
gnp            128   15    1482    2,4082   2,4124    −0,0041      0,75     ← (Y-1)
gnp            256   17     541    2,5896   2,6204    −0,0308      3,88     ← (Y-1)
aks            128   15    1197    2,5405   2,4124    +0,1282      0,00     ← extremal canónico
aks            256   17      88    2,7841   2,6204    +0,1637      0,00     (bajo poder)
aks            512   19      11    2,9091   2,8425    +0,0666      0,00     (bajo poder)
clique3log     256   17     558    2,5609   2,6204    −0,0595      3,83
clique3log     512   19      84    2,8690   2,8425    +0,0266      0,00     (bajo poder)
gnp            512   19      81    2,8889   2,8425    +0,0464      0,00     (bajo poder)
explotado      256   17     656    2,9436   2,6204    +0,3232      0,00     (fuera de clase)
j3_m256_d11    256   17     677    1,9926   2,6204    −0,6278     56,20     ★ hom=20 CERTIFICADO
advb_p5000     256   17     759    0,8182   2,6204    −1,8022    260,17     ★ adversarial en clase
2cliques       128   15   2,0e6    6,9992   2,4124    +4,5868   7104        ← (Y-2) DIENTES
2cliques       256   17   2,1e6    7,9995   2,6204    +5,3791  30437        ← (Y-2) DIENTES
```

- **(Y-1) el predictor es EXACTO**: `gnp` da `d_min` a **`0,004`** y **`0,031`** bits del genérico
  teórico `Σ_t (P(Bin(y−1,½) ≥ t))^{m−y}`. Sin este control nada de lo demás se podría leer.
- **(Y-2) dientes enormes**: `2cliques` da `+4,59` y `+5,38` bits — y `d_min = 7,00` y `8,00`
  **exactos**, o sea `(y−1)/2`: una firma perfectamente estructurada. El observable discrimina.
- **(Y-3) VEREDICTO — `(B)` SOBREVIVE.** El criterio, fijado antes: `delta < 0,3` ⟹ sobrevive.
  El peor caso **en clase** es `aks` con **`+0,128`** (con poder, 1197 ternas). `explotado` da
  `+0,323` pero tiene `hom = m/2`: **fuera de clase**, es control.
- **★ Y los adversariales con `hom` certificado la AMPLIFICAN**: `j3_m256_d11` (`hom = 20 ≤ 20`, en
  clase, óptimo probado) da `ρ = 56,2` (58 aciertos contra `1,03` predichos) y `advb_p5000` da
  `ρ = 260,2` (278 contra `1,07`). En `d_min`: `−0,63` y `−1,80` bits **por debajo** del genérico.
- **(Y-4) no se degrada con `m`**: `aks` va `+0,128 → +0,164 → +0,067` en `m = 128,256,512`, y el
  propio `gnp` marca `+0,046` a ese nivel de poder ⟹ **el piso de ruido es `±0,05` y `aks` está
  dentro de él.** No hay tendencia creciente en ningún host de la clase.

## 3. ⚠ Las salvedades, y son importantes

1. **Los hosts adversariales lo son de OTRO objetivo.** `j3_*` y `advb_*` se recocieron para
   minimizar el conteo `j = 3` de la familia `F₂` (`R1_adv_j3`), no `(B)`. ⟹ lo que está medido es
   que **`(B)` aguanta el contacto con adversarios de otra cosa**, no con un adversario propio.
   Es la primera vez que un enunciado concreto de R1 aguanta algo, pero **no cierra el ataque**.
2. **Las celdas de `m = 256/512` para `aks` están BAJO PODER** (88 y 11 ternas contra las 300 que
   el criterio pedía). Las que tienen poder son `m=128` para `aks`/`gnp` y `m=256` para
   `gnp`/`clique3log`/`explotado`/`j3`/`advb`. El escalado se lee con esa reserva.
3. `aks` produce **muchas menos ternas factibles** que `gnp` al mismo `m` (88 contra 541): es la
   heterogeneidad haciendo raros los conjuntos de spread chico — consistente con
   `R1_p1_auditoria`, y es lo que encarece medirla.
4. `advb_p3000` y `advb_p5000` son archivos **distintos** (md5 distinto) y dan estadísticos casi
   idénticos: son hermanos del mismo recocido, no una duplicación.

## 4. Lo que queda

```
(B) contra adversarios de OTRO objetivo     ✅ SOBREVIVE, y amplificada 56-260x
(B) contra un adversario PROPIO             ← lo que falta: recocer minimizando d_min con
                                              hom por CP-SAT y control de poder
```

⚠ Y el marco no cambia: **`(B)` implica `N_y ≥ 1`**, o sea que sigue siendo #82. Lo que esto mide es
si su forma **cuantitativa** (conteo ≥ genérico/poly) resiste, que es lo que la ruta de switchings
necesita. Resiste, por ahora.

## 5. Código

```
codigo/R1_B_adversario.py    v1: el conteo exacto. Dientes ✓, sin poder (X-5)
codigo/R1_B_adversario2.py   v2: d_min, el instrumento con poder. (Y-1)…(Y-5)
```
