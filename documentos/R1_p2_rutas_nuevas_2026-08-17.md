# (P-2): barrido de rutas NUEVAS — un entierro con certificado, una grieta, y dos auditorías

> **Qué es esto.** Con Fourier amurallada (cuatro certificados + el LLT que no transporta) y los
> switchings con la contabilidad cerrada pero reducidos a `(B)`, la pregunta es si hay **otra**
> forma de atacar `(P-2)`. Cinco candidatas, con veredicto. Etiquetas por ítem.

---

## 1. ⛔ El MÉTODO POLINOMIAL no está disponible, y es estructural — **Probado**

Es la herramienta canónica para «subgrafo regular» (Alon–Friedland–Kalai vía
Chevalley–Warning), así que hay que decir por qué no sirve acá. La cuenta es una desigualdad:

```
Chevalley-Warning (con el truco 1 − g^{p−1}):   (p−1)·#restricciones  <  #variables
```

```
versión ARISTAS (subgrafo p-regular)     variables = aristas = m·d̄/2 ,  restricciones = m
   ⟹ (p−1)·m < m·d̄/2  ⟺  d̄ > 2(p−1)          ← ES el umbral de AFK
versión INDUCIDA (#82)                   variables = VÉRTICES = m ,     restricciones = m
   ⟹ (p−1)·m < m  ⟺  p < 2                     ← IMPOSIBLE para todo primo
```

> **Control de validez**: la misma cuenta reproduce el umbral publicado de AFK,
> `d̄ > 2(p−1)`, para `p = 2,3,5,7,11` ✓. Si no lo reprodujera, la cuenta estaría mal.

⟹ **el método polinomial falla por PARIDAD DE CONTEO, no por falta de destreza**: en el caso
de aristas hay `d̄/2` veces más variables que restricciones y por eso AFK funciona; en el caso
**inducido** hay **exactamente una variable por restricción** y la desigualdad de
Chevalley–Warning nunca se cumple. **No reabrir.**
★ Y dice qué habría que cambiar para reabrirlo: **más grados de libertad que restricciones**.
Cualquier reformulación de #82 que no gane variables está condenada por la misma cuenta.

## 2. ★★ LA GRIETA: Prömel–Rödl al revés — **Abierto, sin instrumento, el techo más alto**

**Prömel–Rödl** (enterrado en el repo *con certificado*): todo `C`-Ramsey contiene **todo** grafo
de `c·log n` vértices como inducido. Enterrado porque da `c·log n` y no `ω(log n)`.

> **Pero #82 no pide todos los grafos: pide UNO regular.** Y la familia objetivo es enorme:
> de los `2^{C(y,2)}` grafos en `y` vértices, una fracción `≈ y^{−y/2}` es regular ⟹
> **`2^{C(y,2)}·y^{−y/2}` objetivos**, contra **uno** en el enunciado de P–R.
> ⟹ el debilitamiento es **exponencial en `y²`**, y nadie chequeó qué da la maquinaria de P–R
> bajo esa relajación.

⚠ Y hay un límite duro que hay que respetar: a `y ≫ log n` un grafo **específico** no puede
aparecer (conteo: `C(n,y) ≪ 2^{C(y,2)}`), así que el enunciado tiene que ser existencial sobre
la familia desde el principio. Eso es lo que hace la relajación no trivial y no una gradación.
**Es la única ruta del barrido que no está capeada ni amurallada. Sin instrumento todavía.**

> ⚠⚠ **RESUELTO EL MISMO DÍA — `R1_PR_secuencial_2026-08-17.md`.** La grieta **es real**
> (el cap de P–R es contenido de información, no obstrucción), pero **ningún método
> SECUENCIAL la alcanza**: fijados `v_1..v_{y−1}` el patrón del último vértice queda
> **prescrito**, o sea que la libertad se gasta antes del último paso; y comprarla con
> holgura pide `t/y ≈ √y/e` ⟹ `t = Θ(y^{3/2})` ⟹ la ruta necesitaría `f(N) ≥ N^{2/3}`,
> **más fuerte que #82**. ⟹ **enterrada la familia secuencial**, y queda explicado por qué
> sólo un método **global** (el switching) accede a la libertad.

## 3. ⚠ AUDITORÍA de (P-1): un host heterogéneo mata el primer momento a `y = Θ(log m)`
   — salvo que `S` se tome en una BANDA de grados

**Derivado.** Si `u` tiene densidad `p_u`, su grado inducido en un `y`-conjunto es
`≈ Bin(y−1, p_u)`, centrado en `(y−1)p_u`. Pedir que **todos** los grados valgan `r` cuesta, por
desviaciones grandes, `≈ exp(−2y²·var(p))` — y el presupuesto es `C(m,y) ≈ e^{y·ln(m/y)}`:

```
e^{y ln(m/y)} · e^{−2y² var(p)} ≥ 1   ⟺   y  ≲  ln(m/y) / (2·var(p))
```

⟹ para `var(p) = Θ(1)` —y `aks`, que **es** `C`-Ramsey, tiene `var(p) = 1/48`— el primer momento
**muere en `y = Θ(log m)`**, o sea justo donde #82 necesita `ω(log m)`. Sería un techo del mismo
género que el que capeó a (RAM).

✅ **Pero se arregla, y el arreglo es una restricción estructural**: tomar `S` dentro de una banda
de `p` de ancho `≈ 1/√y` (así el desparramo de grados esperados, `y·ε`, queda por debajo de la
fluctuación `√y`). Esa banda tiene `m/√y` vértices y `C(m/√y, y) = e^{y·ln(m/(y√y))}` — se pierde
`y·ln√y`, **nada** contra `y·ln m`.

> ⚠ **Ítem accionable**: `(P-1)` está etiquetado **HECHA**. Hay que verificar que su primer
> momento se toma **dentro de una banda de grados de ancho `1/√y`**; si se toma sobre `y`-conjuntos
> uniformes, `(P-1)` es **falsa para los hosts extremales conocidos**, que son exactamente los
> perfiles heterogéneos. Es una lectura de derivación, no cómputo.

> ⚠⚠ **CORRIDO EL MISMO DÍA, Y ESTA SECCIÓN ESTÁ MAL — `R1_p1_auditoria_2026-08-17.md`.**
> `(P-1)` **sobrevive**: el costo de la heterogeneidad medido es `e^{−Θ(y)}` —un factor constante
> por vértice— **no `e^{−Θ(y²)}`**. Mi predicción falló por `2,91× · 6,86× · 17,77×` (criterio
> `(A-2)`, declarado). La razón: `E_S[e^{−c·var_S(p)}] ≫ e^{−c·E[var_S]}` por Jensen ⟹ **el primer
> momento se AUTO-SELECCIONA sobre los `S` atípicamente homogéneos**, y yo evalué el exponente en
> un `S` típico, que es justo lo que el promedio no hace. Medido: la banda compra apenas
> `1,04–1,33×`, no el `≥5×` que el criterio pedía ⟹ **la banda no hace falta**. Y el ancho que
> escribí acá (`1/√y`) está mal por `√y`: el correcto es `1/y`. Control cruzado que sí valida el
> modelo: la predicción **para la banda** acierta a `1,02–1,24×`.

## 4. ⛔ El PIGEONHOLE de perfiles no llega — **Probado que no**

Idea: los perfiles de grados con spread `≤ s` son `≤ y·C(y+s−1,s) = poly(y)` para `s` fijo, y los
conjuntos con spread `≤ s` son `≥ C(m,y)·e^{−y f_s}` ⟹ por palomar **una clase de perfil tiene
`≥ C(m,y)e^{−yf_s}/poly(y)` miembros**. Eso mejora `(A)` de los switchings —de «concentración de
`φ`» a un palomar elemental— y es cierto.

⚠ **Pero no alcanza para llegar al perfil CONSTANTE**, y la cuenta lo dice:

```
#perfiles típicos (y grados en una ventana de ~√y)   ≈ e^{Θ(√y·log y)}
P(perfil constante)                                  ≈ y^{−y/2} = e^{−(y/2)log y}
```

`e^{−Θ(√y log y)} ≫ e^{−(y/2)log y}` ⟹ **el perfil constante está exponencialmente por debajo del
típico**, así que ningún palomar sobre perfiles lo alcanza: hay que **moverse** hasta él, que es
el intercambio. ⟹ el palomar sirve como `(A)` (elemental, y mejor que Chebyshev) pero **no**
reemplaza `(B)`.

## 5. ○ `y` es un parámetro LIBRE con `~√m` valores, y sólo se usó la paridad — **sin explorar**

R1 es existencial en `y`: alcanza **un** `y` de la banda. La banda tiene `Θ(√m)` valores y lo
único que el repo explotó es `y ≡ 1 (mod 4)` (gratis, `log ϱ ≈ −0,20` contra `+0,30`). Palanca no
usada: **elegir `y` (y `r`) adaptados al perfil del host**, o sea aproximación diofántica
simultánea de los `y·p_u` a enteros. ⚠ Techo visible: Dirichlet alinea `k` valores a costa de
`Q^k`, así que sirve para `O(1)` clases de grado, no para `m`. **Barato de explorar, techo bajo.**

## 6. Veredicto del barrido

```
1. método polinomial (AFK/CW)     ⛔ ENTERRADO CON CERTIFICADO — falla por conteo de variables,
                                    y la misma cuenta reproduce el umbral de AFK (control)
2. Prömel-Rödl relajado           ★★ LA GRIETA ES REAL (el cap de P-R es contenido de
                                    informacion, no obstruccion) PERO ningun metodo SECUENCIAL
                                    la alcanza: el ultimo paso esta pinchado y la holgura que lo
                                    compra pide t = Theta(y^{3/2}) ⟹ f(N) >= N^{2/3}, mas fuerte
                                    que #82. ⟹ familia secuencial ENTERRADA; solo un metodo
                                    GLOBAL (switching) accede a la libertad
3. banda de grados en (P-1)       ✅ AUDITADA Y CERRADA: (P-1) SOBREVIVE. El costo de la
                                    heterogeneidad es e^{-Theta(y)}, no e^{-Theta(y^2)}; mi
                                    prediccion fallo 2,9x-17,8x. El primer momento se
                                    AUTO-SELECCIONA (Jensen) ⟹ la banda no hace falta
4. palomar de perfiles            ⛔ mejora (A) y es elemental, pero NO alcanza el perfil constante
5. y adaptativo                   ○ palanca real sin explorar, techo bajo (Dirichlet: O(1) clases)
```

⟹ **las dos que iban primero se corrieron el mismo día y las dos se cerraron**: (3) exonera a
`(P-1)` y (2) entierra la familia secuencial. **Lo que queda del barrido es `(B)`**, y el barrido
agrega la razón externa de por qué tiene que atacarse **globalmente**.
