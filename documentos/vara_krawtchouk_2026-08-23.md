# ★★★ La vara es un KRAWTCHOUK: el carácter se reduce en forma cerrada, y en la franja media la tasa tiende a `1/2` contra una vara de `0,941`

> **Qué es esto.** Intento de resolver la cuenta que falta para hacer T2 incondicional. **No
> la cierra**, pero identifica el mecanismo de cancelación en **forma cerrada** y localiza lo
> que falta en un solo enunciado, que es de dominación y no de análisis asintótico.
>
> Etiquetas: **la cadena (K-1)→(K-3): PROBADA (elemental) y verificada EXHAUSTIVAMENTE sobre
> todos los grafos etiquetados `k ≤ 6` / (K-4): forma cerrada, evaluable a cualquier `k` /
> ⚠ el alcance: vale para el ensemble casi-regular PURO, no para el ensemble completo de la
> vara — ver §4, que es la parte honesta.**

---

## 1. La cadena, en cuatro pasos elementales

**(i)** De `vara_signo_cruce` (exhaustivo, 168.146 casos): el signo de TD-F′ es
`(−1)^{Σ_{i∈J₀} deg(i)} = (−1)^{e(J₀, J₀ᶜ)}` — **la paridad del corte**.

**(ii)** Si el grafo fuera **exactamente `d`-regular**, `e(J₀,J₀ᶜ) = wd − 2e(J₀) ≡ wd`:
**constante**, y la cancelación sería **cero**. ⟹ toda la cancelación viene de la ventana.

**(iii)** Con la ventana `{d, d+1}` y `S = {v : deg(v) = d+1}`:
```
Σ_{i∈J₀} deg(i) = wd + |J₀ ∩ S|      ⟹      signo = (−1)^{wd} · (−1)^{|J₀ ∩ S|}
```
⟹ **el carácter es la paridad de cuántos vértices de grado alto caen en `J₀`.** Nada más.

**(iv)** ★ **Y `S` es uniforme.** El número de grafos con conjunto de grado alto **exactamente**
`S` depende **sólo de `|S|`**, por simetría de relabeling del ensemble. Luego, condicionado a
`|S| = s`:
```
E[(−1)^{|J₀∩S|}]  =  (1/C(k,s)) Σ_j (−1)^j C(w,j) C(k−w, s−j)  =  K_s^{(k)}(w) / C(k,s)
```
**un polinomio de KRAWTCHOUK normalizado** — objeto clásico, con asintótica madura.

**Verificación (K-1)…(K-3), exhaustiva** sobre todos los grafos etiquetados `k ≤ 6` y todas
las ventanas `{d,d+1}`: la uniformidad se cumple en **todas** las filas, y el promedio medido
coincide con `K_s(w)/C(k,s)` **a `10⁻¹²` en todas**.

## 2. ★ La respuesta en la franja media — forma cerrada, no medición

```
    k      |K_s(w)|/C(k,s)     tasa = (|K|/C)^{1/(k−w)}      vara T2 = 0,94143
    8         8,571e-02                0,5411                    CUMPLE
   12         2,165e-02                0,5279                    CUMPLE
   16         5,439e-03                0,5211                    CUMPLE
   24         3,417e-04                0,5142                    CUMPLE
   32         2,141e-05                0,5107                    CUMPLE
   48         8,386e-08                0,5072                    CUMPLE
   64         3,280e-10                0,5054                    CUMPLE
  128         7,652e-20                0,5027                    CUMPLE
  256         4,152e-39                0,5014                    CUMPLE
```

**La tasa decrece monótonamente hacia `1/2`**, contra una vara de `0,941`. Y esto **no es una
medición**: es una fórmula cerrada evaluable a cualquier `k`, sin BigFloat, sin VM, sin
límite de precisión.

⚠ Y el barrido en `s` alrededor de `k/2` muestra que `s = k/2 ± 1` da **exactamente 0** (el
Krawtchouk impar se anula por simetría) y `s = k/2, k/2±2` dan `≈ 0,51`: **el caso central no
es especial ni particularmente favorable** — es el peor de su vecindad y aun así cumple.

## 3. Lo que esto ordena

Explica de una las tres cosas que el corpus tenía como hechos empíricos sueltos:

```
por que Lambda = 1 en w = 0 y w = k     no hay vertices marcados / no hay resto:
                                        K_s(0)/C = 1 exacto
por que hay un VALLE en la franja media el Krawtchouk normalizado es minimo cerca de
                                        w = s = k/2
por que la tasa es PLANA en k           porque tiende a un limite: 1/2
```

Esa última era la que el repo estaba midiendo con BigFloat a costa de horas de CPU
(`0,0873 / 0,0886 / 0,0864 / 0,0898` a `k = 12,16,24,32`). **La planitud tiene ahora una
razón**, no sólo una medición.

## 4. ⚠⚠ Lo que NO prueba, y es la parte honesta

**El ensemble de esta nota no es el de la vara.** Acá el ensemble es «grafos casi-regulares
puros con grados en `{d,d+1}`». El de `exacto_w2.jl` lleva además los vectores `a`, `b`, los
bits `p_a`, `p_b`, el índice `τ` y los pesos `η_F ∈ {0,±1,±2}`. **Esa estructura extra no
está en el modelo de acá**, y por eso los números no coinciden con los ratios exactos de
`exacto_w2` (que a `k=5,6, w=1` dan `0,111` y `0,127`).

⟹ **lo que está probado es el mecanismo, no la vara.**

★ **Pero localiza lo que falta en un enunciado, y no es análisis asintótico: es DOMINACIÓN.**
La medición del ensemble completo da `ϱ_eff ≈ 0,088`, y el modelo Krawtchouk da `≈ 0,50`:
**el ensemble completo cancela MÁS, no menos.** Si eso es general —si la estructura extra
sólo agrega cancelación— entonces el Krawtchouk es una **cota superior** de la tasa
verdadera, y como `1/2 < 0,941`, **la vara se sigue con un margen enorme**.

```
LO QUE FALTA, en una linea:
   probar que la estructura (a, b, p_a, p_b, tau, eta) no DESTRUYE la cancelacion
   del caracter -- o sea una desigualdad de dominacion, no una asintotica nueva.
```

⚠ Y la evidencia a favor es fuerte pero no es prueba: `0,088` medido contra `0,50` del
modelo, en todo el rango limpio. Puede haber un régimen donde se invierta.

## 5. Por qué esto es mejor que la ruta de punto silla

El intento anterior era resolver las ecuaciones de silla del integrando
`∏_{mismo lado}(1+z_iz_j)·∏_{cruzando}(1−z_iz_j)` con la silla **desplazada**. Eso es trabajo
técnico pesado y con final incierto. **La reducción a Krawtchouk lo evita por completo**: el
objeto colapsa a un polinomio clásico antes de necesitar análisis complejo, porque la
paridad del corte sólo depende de `|J₀ ∩ S|` y `S` es uniforme.

⟹ **la silla no hace falta.** Lo que hace falta es la dominación de §4.

## 6. Código

```
codigo/vara_signo_cruce.py    (X-1) el signo ES la paridad del corte, exhaustivo
codigo/vara_krawtchouk.py     (K-1)..(K-4): la cadena, la uniformidad, la identidad
                              exacta contra Krawtchouk, y la tabla en forma cerrada
```
