# ★★★ La hipótesis que el repo nunca usó: `F` chico, no `hom` chico — y por qué la barrera de hoy está sobre-vendida

> **Corrección 05/09 (Codex, sin gate):** §5 mezcla cuantificadores. F-DENS para
> todo K equivale a #82 por dilución `G disjoint_union complement(G)`; «existe K»
> puede ser vacuo. No se usa como escalón más fácil. Ver
> `F_dens_dilucion_2026-09-05.md`, prueba y 1.099 controles exactos.

> **Qué es esto.** La pregunta salió de un control de Ariel: *«¿eso nos acerca a 82?»* sobre la
> lista de trabajo. Al contestarla honestamente apareció que **el teorema de refutación del
> 22/08 tiene el alcance mal declarado**, y que hay una hipótesis disponible, estrictamente más
> fuerte que la que todo el corpus usa, que **nadie tocó nunca** (grep del repo entero: cero).
>
> Etiquetas: **el defecto de alcance de la barrera: Probado (es aritmética de KSW) / la
> tendencia `F` vs densidad: Medida, 5/5 estratificada / la pregunta central: ABIERTA, y
> **no testeable** con nada que el repo tenga / mi criterio (F-3): mal diseñado, declarado.**

---

## 1. El defecto de alcance, y es mío

El Teorema del 22/08 dice: **`(M4-j3)` es falso en la clase `C`-Ramsey para todo `C > 2`**, con
testigo `G(m, 1−h)`. Verdadero. Pero yo le colgué la lectura *«la ruta de segundo orden a
`j=3` está refutada»*, y **eso es más ancho que el teorema**:

```
el testigo G(m, 1-h) es un grafo ALEATORIO
  => por KSW, F(G(n,1/2)) = n^{2/3+o(1)}   (esta citado en la pagina 1 del propio paper)
  => y el §4 del paper dice que el conteo de 2o momento de KSW se aplica a hosts de
     aristas independientes «without any contraction»
  => en el testigo, F es POLINOMIAL. Es el caso FACIL de #82.
```

⟹ el testigo **satisface la conclusión de #82 por otra vía**, así que no testimonia que la
*ruta* falle: testimonia que la *herramienta* no es uniforme sobre la clase Ramsey. Una prueba
que parta en dos regímenes —densidad cerca de `½`, donde usa `(M4-j3)`; densidad extrema, donde
KSW da `F` polinomial directo— **no queda bloqueada por nuestro testigo**.

## 2. ★★ Y de ahí sale la hipótesis que nadie usó

El contrapositivo de #82 no da `hom` chico: da

```
F(G) <= K log m        que es ESTRICTAMENTE mas fuerte, porque F >= max(omega,alpha) = hom
```

Todo el corpus arranca debilitando `F ≤ K log m` a `hom ≤ C log m` con la dicotomía gratis, y
ahí **tira el resto**. Y el resto es enorme: `F` chico dice que **para todo `d` y todo `U`
grande, `G[U]` no es `d`-regular** — una familia gigante de configuraciones prohibidas, contra
`hom` chico que prohíbe exactamente dos.

★ **Grep del repo entero: la hipótesis `F` chico nunca se usó como hipótesis de trabajo.**

⟹ y eso le da al paper la tesis que le faltaba:

> **La reducción cómoda es LOSSY, y lo medimos**: la maquinaria que la contracción necesita es
> falsa en la clase Ramsey, y sin embargo la clase contiene grafos donde `F` es polinomial. El
> primer paso que todo el mundo da es donde se pierde el problema.

## 3. La pregunta medible, y el resultado

> **¿`F` chico FUERZA densidad cerca de `½`?** Si sí, el testigo de la barrera (densidad
> `1−2^{−2/C}`, lejos de `½`) queda **fuera del alcance** de la hipótesis verdadera.

Medido sobre `spread1_certified.json` (91 grafos con `F` **exacto** certificado), criterios
(F-1)…(F-5) prefijados:

**(F-1) poder ✓** 5/5 órdenes discriminan (rango/max de `F` entre 0,29 y 0,38).

**(F-2)+(F-3) el argmin: INDECISO**, `|1−2q*| ≤ 0,15` en 0/5 y `≥ 0,35` en 3/5.

⚠ **Y mi criterio estaba mal diseñado, hay que decirlo.** La grilla llega sólo hasta
`q = 0,44`, o sea `|1−2q| ≥ 0,12`: **el discriminante `0,15` era apenas alcanzable en el borde
extremo**. Peor: `F/m` toca su piso `½` en una **meseta** que va de `q ≈ 0,35` a `q = 0,44`, y
el veredicto **cambia según cómo se desempate** (primer punto de la meseta: `0,30`, falla;
último: `0,12`, pasa). Un criterio cuyo resultado lo decide la regla de desempate no es un
criterio. Género (C1) del repo, y van dos veces mías esta semana.

**(F-4) la tendencia, que sí se lee** — estratificada por `m`, como manda la regla de Simpson:

```
   m     n    rho(q, F/m)
  20    25       -0,523
  24    25       -0,636
  28    25       -0,749
  32    10       -0,910
  36     6       -0,664
```

**5/5 negativas** (signo, `p = 2^{−5} = 0,031`): **acercar la densidad a `½` baja `F`.** Es
soporte direccional para «`F` chico quiere densidad cerca de `½`», dentro del alcance del dato.

## 4. ⚠⚠ Pero el hallazgo real es que la pregunta NO ES TESTEABLE con lo que el repo tiene

```
   m   F/m minimo   F minimo   F/log2(m)
  20      0,500        10        2,31
  24      0,500        12        2,62
  28      0,500        14        2,91
  32      0,531        17        3,40
  36      0,556        20        3,87
```

**Todos los minimizadores certificados tienen `F ≥ m/2`**, y `F/log₂m` **crece** con `m`
(`2,31 → 3,87`). O sea: los grafos que la hipótesis `F ≤ K log m` describe **no existen en el
corpus**. Ni uno. Estamos midiendo en el régimen `F = Θ(m)` y preguntando por el régimen
`F = Θ(log m)`.

⟹ **la ruta empírica a esta pregunta está bloqueada**, y no por presupuesto: para ver `F/m`
chico hace falta `m` bastante mayor con `F` certificado, que es exactamente el ítem que está
fuera del alcance local. Es la trampa del `m` chico en su forma más pura — la octava vez.

## 5. ⟹ Hay que atacarla teóricamente, y Erdős–Szemerédi sola no alcanza

Lo único gratis que hay es, otra vez, ES vía `F ≥ hom`:

```
F <= K log m  =>  hom <= K log m  =>  q·log(1/q) >= c/K  =>  q = Omega(1/(K log K))
```

que es la **misma** cota de siempre y **no** clava la densidad cerca de `½`. ⟹ si `F` chico
fuerza densidad cerca de `½`, la prueba **tiene que usar la regularidad**, no sólo `hom`. Y ésa
es exactamente la pregunta nueva:

> **(F-DENS)** ¿Existe `K` tal que todo grafo de `m` vértices con `F(G) ≤ K log m` tiene
> densidad `|1−2q| = o(1)`? ¿Y con qué tasa?

Si la respuesta es sí con tasa `O(m^{−1/4})`, la barrera del 22/08 se **vacía** bajo la
hipótesis verdadera y `(M4-j3)` vuelve a ser un blanco vivo. Si es no, la barrera **se
fortalece**: pasa a valer bajo la hipótesis fuerte, que es lo que un referee va a pedir.

## 6. Lo que hay que corregir en el manuscrito

```
§7 Teorema thm:m4false   el enunciado esta BIEN. La LECTURA que lo rodea («la ruta de 2o
                         orden a j=3 esta refutada») hay que acotarla: lo refutado es que
                         (M4-j3) se deduzca de la hipotesis RAMSEY SOLA. Y hay que decir que
                         el testigo tiene F polinomial, o sea que es un caso facil de #82.
abstract                 «is not merely obstructed but refuted» -> con el alcance dicho
§5 rem:quantifier        agregar que la dicotomia gratis DEBILITA F <= K log n a hom <= C log n,
                         y que la perdida es cuantificable: §7 es la medida de esa perdida
§12                      (F-DENS) entra como problema abierto, y es el que decide el alcance
                         de nuestro propio teorema
```

★ Con eso el paper gana lo que le faltaba: una **tesis sobre el problema** —la reducción
cómoda es lossy y acá está la medida— en vez de dos negativos sueltos.

## 7. Código

```
codigo/F_chico_vs_densidad.py   (F-1)..(F-5) prefijados, sobre los 91 grafos con F exacto.
                                Determinista, sin RNG.
```
