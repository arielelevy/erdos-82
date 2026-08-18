# NO HAY MOVIMIENTOS LOCALES — y eso explica los tres fracasos con una sola causa

> **Qué es esto.** Buscando maquinaria nueva para `(P-2)` salió algo mejor que una técnica: **la
> razón por la que ninguna de las técnicas estándar puede funcionar.** Tres fracasos que el repo
> registró por separado —absorción sin tracción, la familia secuencial enterrada, y que «todas las
> rutas terminan en `k`-swaps»— tienen **una sola causa derivable**.
>
> Etiquetas: **Derivado (el lema y las tres consecuencias) / y la escapatoria queda cerrada por un
> argumento lógico, no cuantitativo**.

---

## 1. El lema

> **Lema (no-localidad).** Sea `S` un `y`-conjunto en un host de densidad local `p`. Entonces:
> ```
> (i)  todo w fuera de S afecta  |N(w) ∩ S| ~ Bin(y,p)  grados de S, o sea ~py de ellos
> (ii) #{w : |N(w) ∩ S| ≤ t}  ≈  m·P(Bin(y,p) ≤ t)  =  m·e^{−Θ(y)}  para t = o(py)
>      ⟹ con y ≥ C·log m y p = Θ(1), ese conjunto está VACÍO
> ```
> **Ningún vértice tiene efecto local, y los de efecto concentrado son exponencialmente raros.**

*Es un cálculo de dos líneas, y toda la fuerza está en que `y ≥ C log m` es justamente la banda.*

## 2. Las tres consecuencias — los tres fracasos, con una causa

### (a) La ABSORCIÓN no tiene tracción — *y ahora está derivado, no observado*

Absorción (Rödl–Ruciński–Szemerédi) necesita **gadgets** que arreglen un déficit **unitario** sin
tocar el resto. Agregar una `k`-tupla `W` cambia `deg(u)` en `|N(u) ∩ W|`; pedir que el cambio sea
`e_u` (una sola coordenada) cuesta

```
P(|N(u)∩W| = 1 y |N(u')∩W| = 0 ∀u'≠u)  =  k·2^{−ky}      × C(m,k) ≈ m^k
⟹ hace falta  k·log₂m > k·y  ⟺  y < log₂m        ← POR DEBAJO de la banda
```

⟹ **no existen gadgets aditivos unitarios en la banda.** Y los que **sí** existen —las tuplas de
**desplazamiento uniforme** (todas las sumas de columna iguales a `s`), que abundan hasta
`y ≲ 2k·log m/log(πk/2)`— **preservan el perfil relativo**: desplazan todos los grados por igual y
no arreglan nada. **La absorción no falla por falta de destreza: falla porque los únicos gadgets
locales que existen son los que no sirven.**

### (b) La familia SECUENCIAL está enterrada — *el mismo cálculo, en el último paso*

`R1_PR_secuencial`: fijados `v_1..v_{y−1}` el patrón del último vértice queda prescrito en `y−1`
bits, y comprarlo con holgura pide `t = Θ(y^{3/2})` ⟹ `f(N) ≥ N^{2/3}`, más fuerte que #82.
**Es (ii) del lema aplicado al último vértice.**

### (c) Sólo el INTERCAMBIO mueve el perfil, y por eso todas las rutas terminan en `k`-swaps

Un `k`-swap **remueve y agrega**, y las dos contribuciones **se cancelan**: el cambio en `u` es
`|N(u)∩W| − |N(u)∩V|`, una diferencia de dos `Bin(k,½)`, que vale `0` con probabilidad
`p_k = C(2k,k)/4^k`. **Ésa es la única forma de cambiar el perfil sin pagar `2^{−y}` por
coordenada** — y `p_k` es exactamente la constante de `C4` (`R1_kswap_columnas`, verificado).

> ⟹ **la respuesta a «¿todas las rutas terminan en `k`-swaps?» es SÍ, y es un teorema, no una
> coincidencia**: los `k`-swaps son los **únicos** movimientos locales que pueden mover el perfil
> relativo de grados. Las adiciones pagan `2^{−y}` por coordenada prescrita; sólo la cancelación
> remover-contra-agregar es gratis.

## 3. ★ La única escapatoria es DENSIDAD BAJA — y el caso duro es justamente el denso

Todo el lema depende de `p = Θ(1)`. Con densidad `p` chica la localidad **sí** existe (un vértice
toca `py` vértices de `S`) y además **`(B)` se abarata**: el patrón prescrito tiene `r ≈ yp` unos,
así que

```
costo del patrón =  P(A_w|_R = req)  ≈  p^{yp}(1−p)^{y}   ⟹   exponente  ≈  y·p·ln(1/p)
     p = ½          ⟹  y·ln 2                             (el caso conocido)
     p = 1/log m    ⟹  y·log log m / log m  =  o(y)       ← esencialmente GRATIS
```

¿Cuánto puede bajar `p` dentro de la clase?

```
Caro–Wei          α ≥ m/(d+1)     ⟹  p ≥ 1/hom = Ω(1/log m)                        elemental
tipo Shearer      α = Ω((m/d)·log d/log r) para K_r-libre, con r = hom
                                  ⟹  p = Ω(1/log log m)                            ⚠ no estándar
```

⟹ la escapatoria vale **a lo sumo un factor `log log m`**. Y las dos construcciones naturales se
salen de la clase: la que satura Caro–Wei (unión de `hom` cliques) tiene `ω = m/hom`, **enorme**; y
`G(m, 1/log m)` tiene `α ≈ (2/p)ln(pm) = Θ(log²m)`. **Las dos violan `hom ≤ 2log₂m`.**

> ⚠⚠ **Y acá está el punto lógico que cierra el asunto, y es más fuerte que el cuantitativo**:
> R1 tiene que valer para **todo** host de la clase. Si los hosts ralos **existen**, son el **caso
> FÁCIL** (`(B)` casi gratis). Así que **el caso duro es densidad `Θ(1)` de todas formas** — y ahí
> el lema de no-localidad vale sin escapatoria. **La dicotomía aclara, no reduce.**

⟹ **no hay movimientos locales en el caso duro, y punto.** La búsqueda de una técnica alternativa
tiene una respuesta negativa **estructural**, no circunstancial.

⚠ Queda una pregunta que igual vale la pena tener escrita, aunque ya no sea una ruta: *¿existe un
grafo con `hom ≤ 2log₂m` y densidad `o(1)`?* No es testeable a `m` chico —a `m = 24` con
`k = 10` la unión de `10` cliques de tamaño `2–3` da `p = 0,062` **y está en clase** (`ω = 3`), pero
eso es la ventana vacía otra vez: la construcción sale de la clase en cuanto `m > k²`. Hay que
**derivarlo**, no medirlo.

## 4. Lo que esto le hace al mapa

```
absorción / RRS            ⛔ enterrada por (a): no hay gadgets aditivos unitarios en la banda
secuencial / embedding     ⛔ enterrada por (b) (R1_PR_secuencial)
método polinomial          ⛔ enterrado por conteo de variables (R1_p2_rutas_nuevas §1)
k-swaps / switchings       ← los ÚNICOS movimientos locales posibles, por (c). No es que sean la
                             mejor opción: son la única
Fourier                    amurallada (cuatro certificados + el LLT no transporta)
⟹ métodos GLOBALES         la única familia viva, y (c) dice por qué
```

⚠ **Y lo que NO dice**: no dice que el switching cierre. `(B)` sigue abierta. Dice que la búsqueda
de una **técnica alternativa** tiene respuesta negativa **estructural** ⟹ el esfuerzo va a `(B)`, y
no a buscar la sexta técnica.

⚠ El `p = Ω(1/log log m)` lo apoyo en cotas tipo Shearer para `K_r`-libres con `r` **creciente**, que
no es un enunciado estándar; el `p ≥ 1/hom = Ω(1/log m)` de Caro–Wei sí es elemental. Pero el
argumento del §3 **no depende de cuál de los dos valga**: los hosts ralos, si existen, son el caso
fácil, así que el caso duro es denso en cualquier caso.

⚠ Y la etiqueta correcta del lema: es **Derivado**, con la aritmética de `Bin(y,p)`. Lo que NO está
es escrito con la constante uniforme sobre la clase (hace falta `p₀ ≤ p ≤ 1−p₀` uniforme, que es la
misma hipótesis que `(P-3)` cuantitativo ya pide).
