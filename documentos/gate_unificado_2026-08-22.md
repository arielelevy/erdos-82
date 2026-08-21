# ⚠⚠⚠ GATE del paper unificado: 6 bloqueantes, y el peor mata mi conclusión estrella — todos verificados por mí

> **Qué es esto.** El gate adversarial multi-agente del borrador de `paper/unificado/main.tex`
> (ítem 6 del plan). Cuatro lentes independientes: **referee hostil** de §5–§9, **auditor de
> etiquetas** contra el corpus, **auditor de evidencia** (cada número contra su artefacto), y
> **solapamiento con literatura**.
>
> Resultado: **6 bloqueantes, ~18 graves, ~18 menores.** Los tres gates de agosto habían dado
> 13, 16 y 17 bloqueantes; este da 6 sobre un manuscrito que se escribió con esas lecciones
> encima, lo cual es lo esperable — y **el bloqueante central es el más caro de todos los que
> encontró cualquier gate**, porque no era una etiqueta ni una cita: era la conclusión
> estructural anunciada en el abstract.
>
> Etiquetas: **todos los bloqueantes VERIFICADOS por mí con código propio antes de tocar el
> manuscrito** (`codigo/gate_verificar_puente.py`, criterios (V-1)…(V-5) prefijados) /
> el manuscrito quedó corregido y recompilado (24 pp, 0 errores, 0 overfulls).

---

## 1. ★★★ El bloqueante central: mi puente §6↔§7 confundía densidad GLOBAL con densidad de BLOQUE

**Lo que el paper decía**: «§6 pide `|1−2q| = O(m^{−1/6})`; §7 muestra que la clase sólo
ofrece una constante `2^{1−2/C}−1`; igualando, `C ↓ 2`. **Las dos obstrucciones son una,
vista dos veces.**» Eso estaba en el abstract, en la intro y como cierre del §7.

**El cargo**: la `q` del §6 es la densidad **global** del host; la `h` del §7 es una densidad
**de bloque**. Y el rincón anti-comunidad tiene densidad global **exactamente ½** — la mitad
de sus pares están dentro de bloques (densidad `1−h`) y la otra mitad cruzando (densidad `h`).
Así que el host del §7 **cumple** el pinning que supuestamente violaba.

**Verificado (V-1), `m = 1024`:**

```
   C      h      q_global   |1-2q|    m^-1/6   matricial/m^5   kappa
4,546  0,7372    0,50151   0,00301    0,3150        2,997      0,2395
6,000  0,7937    0,50093   0,00185    0,3150        2,827      0,2953
8,000  0,8409    0,50001   0,00001    0,3150        2,348      0,3412
```

`|1−2q|` es **dos órdenes de magnitud menor** que `m^{−1/6}`, y la parte matricial está en el
baseline genérico `3`, no en `Θ(m⁶)`. ⟹ **el puente, tal como estaba escrito, es falso.**

**Y el host que sí rompe el pinning no sirve para el otro lado (V-2)**: el de **un bloque**
`G(m, 1−h)` tiene `|1−2q| = 2h−1` constante y parte matricial `Θ(m)` — pero su `κ` es
`0,023–0,054`, **un orden de magnitud por debajo** de `κ* = 0,2372`.

```
   C     m     p=1-h    |1-2q|   matricial/m^5   kappa    kappa*
4,546  1024   0,2628   0,47527        78,018    0,0276    0,2372
6,000  1024   0,2063   0,58743       261,734    0,0253    0,2372
8,000  1024   0,1591   0,68232       630,237    0,0228    0,2372
```

⟹ **hacen falta DOS hosts distintos y ninguno lleva las dos cosas.** La unificación no es a
nivel del grafo: es a nivel del **cap**. Enunciado corregido, y es el que quedó en el paper:

> Cada mecanismo pide que un escalar del host esté clavado en `½` a `o(1)`: la **densidad
> global** para la cadena de segundo momento, la **modularidad** para la deslocalización. El
> cap de primer momento `h(C) = 2^{−2/C}` no clava ninguno de los dos —deja una constante en
> cada uno, y la constante **crece** con `C`—. Los testigos son grafos distintos; lo común es
> el cap.

## 2. ★★★ Y el mismo error convierte un ABIERTO en un TEOREMA — el paper mejora

El `prob:M4` que había escrito («¿vale `Σ_{|W|=4} f_W³ = O(m²polylog)` para todo `C`-Ramsey?»)
**no es abierto: es FALSO**, y se refuta en tres líneas con la maquinaria del propio §7.

En `G(m,1−h)`, que es `C`-Ramsey, los cuatro signos `x_{iv}` (`i ∈ W`) son independientes con
media `ε₀ = 2h−1` ⟹ `E[f_W] = ε₀⁴ + O(1/m)` ⟹ `Σf_W³ ≈ C(m,4)(ε₀¹² + 3ε₀⁴/m) = Θ(m⁴)`,
contra el blanco `O(m²polylog)`. **Verificado (V-3):**

```
   C     m    E[f_W]   eps^4    Sum f^3/m^2   C(m,4)eps^12/m^2
6,000   256   0,1235  0,1191          8,83               4,50
6,000   512   0,1202  0,1191         26,32              18,22
6,000  1024   0,1196  0,1191         89,41              73,29
8,000  1024   0,2160  0,2161        463,56             438,20
```

⟹ **Teorema (nuevo): `(M4-j3)` es FALSO bajo la hipótesis Ramsey sola, para todo `C > 2`,**
con testigo explícito y `matricial/m⁵ = Θ(m)`, `M₄(j=3) = Θ(m²)`. La ruta de segundo orden a
nivel 3 no está «obstruida»: está **refutada**, y le falta una hipótesis de densidad que la
clase no da. Eso es **más fuerte y más limpio** que lo que el paper reclamaba, y es lo que
ahora dice el abstract.

## 3. ⚠ El tercer bloqueante refuta una nota MÍA de esta misma sesión

`R1_b8_dos_umbrales_2026-08-22.md` decía: son **dos** umbrales, `m^{−1/6}` para `(M4-j3)` y
`m^{−1/4}` para el blanco, y la ventana entre ellos **se ensancha** con `m`. **Falso.** El
`m^{−1/6}` es el umbral de la parte matricial **sola**. Como `D/m⁵ = m²ε¹² + 3mε⁴`, el término
`3mε⁴` obliga a `ε = O(m^{−1/4})` también del lado de `(M4-j3)` ⟹ **un solo umbral, ventana
vacía**. Verificado (V-4) a `ε = m^{−1/5}`, *dentro* de la supuesta ventana:

```
    m    eps=m^-1/5   matricial(ley)   D/m^5   3m eps^4
  256      0,3299            6,94       9,20       9,09
 1024      0,2500            5,62      12,06      12,00
 8192      0,1649            4,48      18,22      18,19
```

La matricial **baja** y `D` **sube**: se caen juntos, la ventana no separa nada. La nota quedó
marcada; sobrevive la degradación `⟺ → ⟸` y la necesidad de **las dos** hipótesis.

## 4. Los otros tres bloqueantes

**(a) El Lema E1 es falso sin casi-regularidad.** `(B²)_uu = Σ_w B_uw² ≤ m` necesita
`|B_uw| ≤ 1`, que falla si `d_u d_w > 2e`. Contraejemplo: la estrella `K_{1,m−1}`.
Verificado (V-5): a `m = 256`, `max (B²)_uu = 16320` contra `m = 256`, y la **conclusión**
falla también (`max v(u)² = 0,996` contra `m/λ² = 0,016`). Arreglado con la hipótesis
`|B_uw| ≤ ½` declarada al principio del §8, con el contraejemplo citado ahí mismo.

**(b) El Lema E2 escondía un factor `r³`.** La cota `Σ_{i≤r}(16rλ_i²/(cm))²` con
`λ_i ≤ m^{3/4}` da `256r³m/(c²L⁴)`, que es `O(m·polylog)` **sólo si `r = O(polylog)`** — y el
párrafo siguiente la usaba para todo el espectro por debajo de `m^{3/4}`, donde `r` llega a
`m` y la cota es `O(m⁴)`: vacua. Reemplazado por Markov (válido para todo `r`), y el umbral
libre honesto es **`√m`, no `m^{3/4}`**. ⟹ los autovalores que siguen pidiendo hipótesis pasan
de `≤ √m/4` a `≤ m/4`: el §8 **pierde** su encuadre («la hipótesis queda confinada a `O(√m)`
autovectores»). Lo que sobrevive, y es lo que el Corolario `C₀` usa, es el extremo
macroscópico: sólo `O(1)` autovalores son `Θ(m)`.

**(c) `r* ≥ 0,70 ≫ ½` invierte el cuantificador**, y contradice «no lower bound on `r*` is
claimed» tres párrafos antes, en el mismo §10. El recocido minimiza sobre `G` y reporta la
retención de un grafo que **encontró** ⟹ cota **superior** de `r*`. Una inferior pediría
infactibilidad sobre todos los grafos del orden. Es texto heredado del paper A y **pasó los
dos gates de agosto**. Corregido, y con la consecuencia dicha: nada de esto excluye
`r* < ½`.

## 5. Los graves de literatura, que son de calibración

El gate de literatura confirmó lo importante —**no hay barrera publicada para #82**— pero
encontró que **cinco lemas del paper son clásicos con otro nombre**: Schur es Horn–Johnson
§5.5; la matriz de modularidad es Newman y el autovalor `h−½` es Nadakuditi–Newman;
`h(C) = 2^{−2/C}` es invertir Matula / Bollobás–Erdős; el lema de identificación es
Xiao–Massey en lenguaje booleano; la dualidad de momentos es `hom(K_{j,p}) = hom(K_{p,j})`
con `K_{j,p} ≅ K_{p,j}`, o sea folklore. Todos re-etiquetados como observaciones con cita.

★ Y dos hallazgos que **agregan matemática**:

1. La caracterización simpléctica es **Godsil–Royle Thm 8.10.1** (lo dice el propio paper de
   `F₂`-rank), y de ahí sale un corolario que no estaba usando: **el rango `F₂` de una
   adyacencia es siempre PAR** ⟹ la dicotomía de `(RANK-R)` tiene que respetar paridad.
2. `prob:rank` ignoraba **Kwan–Sauermann** (Discrete Anal. 2020:12): sobre `ℝ` la pregunta
   está **resuelta** en sentido fuerte (la adyacencia de un `C`-Ramsey tiene rango alto
   **robusto**, `Ω(n^{2r})` submatrices invertibles). Eso es justo por qué la versión `F₂` es
   la abierta, y sin decirlo el problema parecía ignorar el estado del arte.

Más: el techo de AKS es `O(n^{1/2}log^{3/4}n)`, **no** `O(√n log^{1/4}n)` — verificado contra
el abstract de arXiv:0710.2106; estaba en la primera página de los **dos** papers, en
`CLAUDE.md` y en dos notas, y pasó los dos gates. Y faltaba la **referencia primaria del
problema** (Fajtlowicz–McColgan–Reid–Staton, Ars Combin. 39 (1995) 149–154). Bibliografía:
**+11 entradas**.

## 6. La auditoría de evidencia: 118 cantidades, 115 exactas

El auditor rastreó cada número de §5–§9 hasta su artefacto y **reprodujo seis scripts de punta
a punta** más cuatro certificaciones CP-SAT propias. Resultado: **115/118 coinciden al último
decimal**, incluido el `m` al que se midieron. Dos no son objetos del repo (los conteos `j=4`
en Julia, y los dos teoremas de literatura). Y **una no coincidía**:

> `Σ|f_W|³ = 0,0660·m^{5/2}` es un número **inflado**. El medido es `0,0633` a `m=128` y
> `0,0603` a `m=64`, y no existe medición a `m=256`. ★ Pero la corrección **mejora** el
> enunciado: la predicción gaussiana a `m` **finito** es `0,0634` y `0,0604`, o sea el acuerdo
> real es de **0,2 %** y **0,1 %** — mucho más fuerte que el `0,7 %` que el número inflado
> insinuaba contra la constante asintótica `0,0665`.

Y el auditor confirmó lo que más importaba: **ningún «certified/optimal/unsat» del paper
descansa en un heurístico**. Todos son infactibilidad de CP-SAT, o `OPTIMAL` con el conjunto
re-verificado par por par.

## 7. Lo que el gate NO tumbó

- Los Lemas de identificación, dualidad, descomposición y Schur: **verificados exactos** por
  el referee (a `w=4, m=9`; `m=7,9`; `m=8,10,12,14`; y la identidad `HHᵀ = T₂∘T₂ − mJ`).
- El `hom` y el `κ = h−½` del rincón: medidos `0,2376 / 0,2950 / 0,3414` contra
  `0,2372 / 0,2937 / 0,3409` a `m=1024`.
- `C₀ = −2ln2/ln(κ*+½) = 4,5461` con `κ* = √0,9/4 = 0,23717`.
- Las nueve filas de la tabla del §6, re-certificadas **independientemente** por el auditor.
- Toda la aritmética del §10 (las siete fracciones, la fila `(⌈3m/4⌉−1)/m`, la serie del
  endgame, la inversión de Simpson de R5).

## 8. Veredicto y qué sigue

El referee hostil votó **RECHAZAR**, y con razón: la conclusión anunciada era falsa. Después
de la corrección, **el resultado es más fuerte que el que se reclamaba** (un teorema de
refutación donde había un problema abierto), pero la reescritura fue del núcleo, no
cosmética, así que **corresponde un segundo gate sobre el texto corregido** antes de cualquier
envío — en particular sobre §7, que se reescribió entero, y sobre §8, que perdió su encuadre.

## 9. Código

```
codigo/gate_verificar_puente.py   (V-1)..(V-5): el rincon vs un bloque, la refutacion de
                                  prob:M4, la ventana vacia, y la estrella contra E1.
                                  Determinista (semilla 82).
```
