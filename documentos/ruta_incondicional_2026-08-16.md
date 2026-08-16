# ¿Se puede hacer incondicional? — qué está probado que NO, y cuál es la ruta que sí

**2026-08-16.** Pregunta directa: *"¿queda condicional T1? ¿cómo lo hacemos
incondicional?"*. La respuesta tiene dos mitades y la primera es un **no con prueba**.
Estado global: `estado_2026-08-09.md`.

---

## 1. T1 a `0,5356` incondicional: **está probado que no se puede** con esta arquitectura

No es una tarea pendiente, es un entierro con prueba (§4(d) del esqueleto). La vía
estructural —bancos de books— **sí** elimina (H1), el gap de gemelos. Pero **no conserva
`δ`**:

```
con (H1) asumida        δ* = 0,0356    ⟹  ½ + δ*  = 0,5356      (Teorema 1)
eliminando (H1)         δ′ = 0,0224    ⟹  ½ + δ′  = 0,5224      (Teorema 2)
```

El intercambio **cuesta** `0,0132`, y ese costo es la razón de que los dos teoremas tengan
valores distintos. Perseguir "T1 incondicional a `0,5356`" es perseguir algo que la propia
cadena demuestra imposible por esta ruta.

⟹ **La pregunta correcta no es cómo hacer T1 incondicional, sino cómo hacer T2
incondicional.** Ahí el premio es real: `f(n) ≥ 0,5224·log₂n` **sin hipótesis**, contra el
piso heredado `0,5193`. Excedente `+0,0031`, chico pero incondicional y **no-Ramsey**.

## 2. Qué le falta a T2 para ser incondicional: tres cosas, y una está casi

Hoy T2 se enuncia sobre la clase `𝒞` y depende de: **(H2)**, **la vara**, y tres ítems
abiertos del mecanismo. Una por una:

### (a) (H2), la clase espectral — **la más cerca, y hay una tensión que resolver**

`F_recentrado` §1 y F.4 dicen que el residuo cumple `B_spec ≤ m^{b₀}` **por construcción**
(el corte espectral). Si eso es correcto, **(H2) no es una hipótesis: es una construcción**,
y T2 pierde su condicionalidad de host.

Lo que lo frena hoy, y es concreto:

1. **La confusión corte / estimador**, que el gate detectó y se separó el 16/08: el
   **corte** prueba (H2) por construcción pero cobra —hay que absorber el subespacio
   removido—; el **estimador de perfil** no cobra pero es sólo *Medido*. Se venían tratando
   como un solo paso "sin costo". **Separados ya**; falta decidir cuál entra en la
   Definición 3.1.
2. **El costo del corte ya está pagado**: la absorción exige `δ < κ = b₀/4`, y el bautizo
   del 16/08 fijó `b₀ = 0,20` ⟹ `κ = 0,05`, **holgado sobre `δ* = 0,0356`** (margen 1,40×) y
   más aún sobre `δ′ = 0,0224` (margen 2,2×). La banda es no vacía.
3. ~~Falta la uniformidad en la escala~~ ✔ **CERRADO el 16/08 (noche)** —
   `H2_uniformidad_escala_2026-08-16.md`. El motivo por el que sale: la recursión **no baja
   a escala chica**, se queda en `m_f = n^{0,968}` (el bancado consume sólo `σ = 0,0318` de
   `log₂n`), así que `m_i^{−κ}` nunca se degrada y la cota de unión da `o(1)`. La condición
   se aprieta de `δ < κ` a `δ < (1−σ)κ = 0,04841`, y `δ*` la cumple con margen `1,36×`.
   **Margen en `σ`: 9,1×** — no es un cierre al filo.

⟹ ~~Ésta es la que hay que atacar.~~ ✔ **(a) CERRADO el 16/08 (noche)**, en cuatro pasos:
la uniformidad en escala (margen 9,1×), la precondición de banda y el rank real r = 2, la
constante del cociente modulado —medida y **decreciente** en m—, y el **Lema F.3c′** en
banda ancha (Probado + FC2 5/5). ⟹ **(H2) la entrega el corte por construcción, y T2 queda
condicional sólo a la vara y a los tres ítems mecánicos de (c).**

### (b) La vara — de *Medido* a *Probado*  ★ **ruta encontrada el 16/08**

> **Reformulación por Parseval** (`vara_ruta_conteo_2026-08-16.md`): fijado `J₀`, `Ĉ_J` es
> el coeficiente de Fourier del conteo de multiplicidad `f_{J₀}(π) = #{F ⊇ J₀ : π ∈ Π(F)}`,
> así que **`Λ_w` es una probabilidad de colisión del perfil** — chica sii los `Π(F)` se
> dispersan. Con `Λ_w ≈ 1/N_w`, la condición suficiente `Λ_w ≤ ε^{2(k−w)}` se vuelve
> **`N_w ≥ 1,2077^{k−w}`**: un conteo de cores, base `1,21` contra la base `2` del caso
> genérico (**margen 1,66×**), y en absoluto **cuatro cores a siete slots libres**.
> El perfil medido lo cumple **8/8**, con holgura `28×`–`∞` en los `w` que llevan el peso.
> ⟹ el problema cambia de naturaleza: de *probar que una suma con signos cancela* a
> **probar que hay suficientes cores admisibles**. ⚠ Excepción: `w = 0` no sigue el modelo
> `1/N_w` (da `N ≈ 4` donde debería ser máximo) — tratar aparte o descartar por peso.

Exacta en el caso puro hasta `k = 8`; sobre la curva es *Medido*. El repo ya la tiene
catalogada: subirla es **cómputo, no idea** —extender el exacto— o aceptarla como *Medido*
en el enunciado. ⚠ La corrida del 16/08 (17 procesos) **no cambia la etiqueta**: mejora el
margen de `2,8 %` a un proyectado `10,6 %`, que es robustez, no demostración.

### (c) Los tres ítems del mecanismo

Anti-gemelos (imbancables; el arreglo de gap de un solo lado ya está en (H1) pero hay que
escribirlo), la hipótesis `|B_R−B_B| ≤ 2g·L_f` de DIC-B3.1 (margen medido `32×`), y la nota
de re-entrada. Ninguno pide una idea nueva.

## 3. El orden en que conviene atacarlo

```
1.  (H2) por el corte      ← la única que puede quitar una hipótesis ENTERA
    · decidir corte vs estimador en la Definición 3.1
    · probar la uniformidad en escala de F.2(2)
    ⟹ si sale: T2 pasa a depender SOLO de la vara
2.  los tres ítems (c)     ← mecánicos, sin ideas nuevas
3.  la vara                ← cómputo (extender el exacto más allá de k=8)
    ⟹ si sale: f(n) ≥ 0,5224·log₂n INCONDICIONAL
```

⚠ **Y lo que no hay que hacer**: perseguir `0,5356` sin hipótesis. Está probado que esta
arquitectura no lo da, y el techo `δ* = 0,0356` es además **externo** (envolvente de Ramsey
off-diagonal). El objetivo realista y valioso es el `0,5224` limpio.
