# ⚠⚠⚠ CORRECCION MAYOR (23/08, al final de la jornada): ESTO ES EN BUENA PARTE UN REDESCUBRIMIENTO

**Antes de leer nada de abajo.** El hallazgo central que esta nota anuncia —«la vara es un
Krawtchouk»— **YA ESTABA EN EL REPO desde el 17/08**, en
`documentos/R1_teorema_estabilidad_2026-08-17.md`:

> §3: «★ La formula cerrada: es un **Krawtchouk** — **Probado**, verificado a `10⁻¹²`» …
> «⚠ **Conecta con maquinaria que el repo ya tiene**: es el mismo Krawtchouk del lado de
> `Σ^{1/k}` en la linea (RAM). **Mismo objeto, otro uso.**»
>
> §5: «⚠ **Refutacion registrada**: la cota multiplicativa `|K̂_t(k)| ≤ |ρ|^t` **es falsa**
> punto a punto — falla siempre en `k ≈ m/2` (razon hasta `10⁶`) … El criterio estaba mal
> planteado, no el teorema.»

⇒ **las DOS cosas grandes de esta nota —que el objeto es un Krawtchouk, y que la asintotica
`ρ^t` falla— son redescubrimientos.** Y el repo ya tenia `kraw()` en `sigma_core.jl` como
control **G2 con tolerancia cero**, mas `val_kraw_puntual.jl`, `val_kraw_banda.jl` y
`val_krawtchouk_estabilidad.jl`.

**El error fue mio y es el que la regla del repo cubre**: grepeé `Lasserre`, `Tutte`,
`palindromo`, `absorcion` — **y no grepeé `Krawtchouk`**, que era el termino central de mi
propia afirmacion. La regla que funciono cinco veces hoy, la salteé justo en lo mas grande.

## ⚠ Y el Lema de §22 tampoco paga donde el repo lo necesita

`R1_teorema_estabilidad` §5 tiene `M_t(ε,m) = max_{|ρ|≤1−ε}|K̂_t(k)|` con `m·M_t ≤ 1`
**MEDIDO**, y ese era el destinatario natural de mi lema. **No alcanza**: mi cota es
**uniforme en `t`**, y ahi `t ≈ log m`, asi que al dividir por `C(m,t)` queda floja por
ordenes de magnitud.

```
     m    t   M_t EXACTO   m*M_t exacto   mi cota M_t      m*cota
    64    6   5,199e-03    3,327e-01      5,263e+02      3,368e+04
   128    8   1,631e-03    2,088e-01      5,538e+09      7,089e+11
   256    8   2,694e-03    6,897e-01      1,093e+30      2,797e+32
```

⇒ **mi lema es ajustado solo en el regimen `t ≈ m/2`** (el de mi cadena) y **inutil en
`t ≈ log m`** (el del teorema de estabilidad). Sigue siendo correcto y autonomo, pero su
aplicabilidad es mas angosta de lo que yo dije.

## ⚠⚠⚠ SEGUNDA CORRECCION, y es mayor: la CADENA ENTERA esta en TD_reparacion §3 (09/08)

Al chequear si mi cadena duplicaba `TD_reparacion` §2 —como me correspondia hacer— resultó
que está en **§3**, y completa:

> **Lema TD-F (factorización del signo)** — *Probado, **0 fallas sobre 4348 tests exactos***:
> `(−1)^{⟨J,π⟩} = ρ(J₀)·(−1)^{w(q_F+1)}·(−1)^{⟨τ,π⟩}·Π_{u∈F∖J₀} χ_{J₀}(u)`, con
> `χ_{J₀}(u) = (−1)^{|N(u)∩J₀|}`.
>
> **Contraste de control (Probado, exacto)**: si la familia fuera libre,
> `T = e_{k−w}(χ_{J'}|_Ω) = **K_{k−w}(N;|Ω|)**` con `N = #{u : χ_{J'}(u) = −1}`, y
> `|T|/C(|Ω|,k−w) = |1−2N/|Ω||^{k−w}·(1+O((k−w)²/|Ω|))`.
>
> «**Krawtchouk otra vez, tercera aparición en esta nota**.»

⇒ **todo lo estructural de esta nota estaba probado el 09/08**: la factorización del signo,
el simétrico elemental = Krawtchouk, el parámetro como conteo de signos negativos, y hasta
la forma `ρ^{k−w}` **con su término de error** (que es justo lo que yo «refuté» hoy sin ver
que el error ya estaba escrito).

**Lo que hice fue una REDERIVACION.** Tiene algún valor como validación independiente —mis
verificaciones exhaustivas son nuevas y dan 0 fallas contra las suyas— pero **lo presenté
como hallazgo y no lo es**.

## Que queda en pie de esta nota

```
la estructura Krawtchouk de la vara      YA ESTABA (17/08). Redescubierta y re-verificada.
la refutacion de rho^t punto a punto     YA ESTABA (17/08). Redescubierta, mismo modo de falla.
el Lema de la integral Beta              CORRECTO y autonomo, pero solo ajustado en t ~ m/2
la cadena signo->corte->3 clases         derivacion propia; NO verifique si duplica
                                         TD_reparacion §2. HAY QUE CHEQUEARLO.
las verificaciones exactas               validas (exhaustivas, y reproducen exacto_w2)
```

---

# ⚠ [REDERIVACION — ver las dos correcciones arriba] La vara como Krawtchouk: el carácter en forma cerrada y la tasa `1/2`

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

---

# ★★ Continuación (23/08): la factorización vale en el ensemble COMPLETO, y sale una cota RIGUROSA

La §4 dejaba la brecha en «el ensemble de la vara no es el casi-regular puro». **Atacada, y
la brecha se cierra en dos pasos, los dos verificados.**

## 7. La factorización del carácter — exacta, y sobre el ensemble de verdad

La admisibilidad de `exacto_w2.jl` es `t_i = q+1−(deg_i + a_i + b_i) ∈ {0,1}`: la ventana
está sobre `D_i := deg_i + a_i + b_i`, **no** sobre `deg_i`. Con `S := {i : D_i = q+1}`:

```
Σ_{i∈J₀} deg_i = Σ_{J₀} D_i − sa − sb = w·q + |J₀ ∩ S| − sa − sb
⟹  signo = (−1)^{wq} · (−1)^{|J₀ ∩ S|} · (−1)^{sa+sb}
              constante    KRAWTCHOUK      carácter EXTRA sobre (a,b)|_{J₀}
```

**(F-1) Verificado exhaustivo: 0 fallas sobre 46.402 comprobaciones** (`k ≤ 5`, `w` par,
todas las configuraciones admisibles). ★ Y el barrido **reproduce `exacto_w2` dígito por
dígito** (`0,021459` a `k=4,w=2`; `0,000348` a `k=5,w=2`): es el mismo objeto, no un primo.

**(F-2)** El carácter extra **agrega** cancelación, mucha: `319×` a `k=5,w=2`, `3×` a
`k=4,w=2`, y neutro a `k=5,w=4`. La dominación `R_full ≤ R_kraw` se cumple en todas.

## 8. ★★ Y no hace falta la dominación: sale una cota RIGUROSA

Condicionado a `(a, b, q)`, el carácter extra `(−1)^{wq−sa−sb}` es **determinista**. Sale con
valor absoluto sin suponer nada:

```
|E[χ]| = |E[ χ₂ · E[χ₁ | a,b,q] ]|  ≤  E_{a,b,q}[ |E[(−1)^{|J₀∩S|} | a,b,q]| ]
```

Eso **no es una hipótesis**: es Cauchy–Schwarz de pobre, y convierte el problema en acotar,
para cada `(a,b,q)` fijo, el carácter `(−1)^{|J₀∩S|}` sobre **grafos con ventanas de grado
por vértice** — que es exactamente un objeto de enumeración de McKay–Wormald.

**Medido** (`codigo/vara_cota_condicional.py`, criterios (C-1) domina / (C-2) no vacua):

```
  k   w   |E[χ]| real   cota condicional   pérdida   tasa = cota^{1/(k−w)}   vara T2
  4   2      0,021459        0,364807       17,0×          0,604              0,941
  5   2      0,000348        0,239028      686,2×          0,620              0,941
  5   4      0,049808        0,388715        7,8×          0,389              0,941
  6   2      0,003189        0,183212       57,5×          0,654              0,941
```

**(C-1) domina en 4/4 ✓ (C-2) queda `≤ 0,5` en 4/4 ✓** ⟹ **la cota es rigurosa y no es
vacua, y a estos `k` ya CUMPLE la vara** con tasa `≈ 0,62` contra `0,941`.

## 9. ⚠⚠ Y la advertencia que va adelante, no al final

> ✅ **RESUELTA 26/08 bajo `N = 1`** (`vara_1r_tipico_2026-08-26.md` §5, Lema del colapso):
> la suma firmada de los tres Krawtchouks es `K_s^{(k)}(w)` para toda partición ⟹ la media
> condicional FIRMADA no crece — el crecimiento `0,604 → 0,654` era el precio del `|·|`
> adentro de la cota condicional L¹, no del objeto. Queda el tilt de `N` real (n1).

**La tasa de la cota CRECE**: `0,604 → 0,620 → 0,654` a `k = 4, 5, 6`. **Son tres puntos, y
crecen hacia la vara.** No puedo ir más lejos por fuerza bruta: `k = 7` son
`2^21 · 4^7 ≈ 3,4·10^10` configuraciones.

Dos lecturas, y no elijo:
- **artefacto de `k` chico**: el condicionamiento agrupa por `(a,b,q)`, y a `k` chico cada
  grupo tiene pocos grafos ⟹ poca cancelación *dentro* del grupo ⟹ la cota pierde mucho
  (17× a 686×). Al crecer `k` los grupos engordan y debería mejorar. El modelo puro apoya
  esto: su tasa **decrece** hacia `1/2`.
- **real**: el condicionamiento tira justo la cancelación que hace falta, y la cota cruza.

⟹ **eso es lo que hay que decidir, y ya no es fuerza bruta: es la asintótica de la
enumeración condicionada.** El objeto está identificado y es clásico.

## 10. Dónde queda la cadena

```
1. el signo es la paridad del corte                    PROBADO + exhaustivo (168.146 casos)
2. d-regular exacto ⟹ cero cancelacion                 PROBADO (2 lineas)
3. el caracter es (-1)^{|J0 ∩ S|} por la ventana       PROBADO
4. en el ensemble COMPLETO factoriza en dos            PROBADO + exhaustivo (46.402, 0 fallas)
5. condicionar saca el extra sin suponer nada          PROBADO (riguroso)
6. queda: acotar (-1)^{|J0∩S|} con ventanas POR
   VERTICE, uniformemente en k                         ABIERTO -- y es McKay-Wormald
7. en el caso de ventana UNIFORME eso es el
   Krawtchouk, con tasa -> 1/2 << 0,941                FORMA CERRADA
```

⟹ **el paso 6 es todo lo que falta**, y el paso 7 dice que en el caso uniforme la respuesta
es holgada. Lo que no está es el caso con ventanas desparejas.

---

# Paso 6, atacado: el objeto queda EXACTO, y aparece una obstrucción precisa a la ruta producto

## 11. El objeto del paso 6, fijado sin aproximar

Condicionado a `(a,b,q,p_a,p_b)`, la restricción `Σt_i + p_a + p_b = q+1` **fija**
`|S| = s = k − q − 1 + p_a + p_b`. Con `c_i := q − a_i − b_i`:

```
E[(−1)^{|J₀∩S|}]  =  Σ_{|S|=s} (−1)^{|J₀∩S|} N(c + 1_S)  /  Σ_{|S|=s} N(c + 1_S)
```

con `N(d)` = número de grafos etiquetados con secuencia de grados `d`. **Si `N` fuera
constante en `S`, esto es exactamente el Krawtchouk** de §1, que cumple la vara con tasa
`→ 1/2`. Toda la dificultad está en la variación de `N`.

## 12. La hipótesis estructural, y por qué era razonable

```
Σ_i (d_i − d̄)² = Σ c_i² + 2 Σ_{i∈S} c_i + s − const
```

⟹ la dependencia en `S` entra **sólo por `Σ_{i∈S} c_i`**, que es **lineal** en el indicador.
Con la enumeración de McKay–Wormald `N(d) ≈ A·exp(−θ Σ(d_i−d̄)²/2)` eso daría
`N(c+1_S) ≈ A'·exp(−θ' Σ_{i∈S}c_i)`: **una medida producto**, o sea `S` es un `s`-subconjunto
con pesos `w_i = e^{−θ'c_i}` (hipergeométrica no central). Y entonces, por función
generatriz,

```
E[(−1)^{|J₀∩S|}] = [z^s] ∏_{i∈J₀}(1 − w_i z) ∏_{i∉J₀}(1 + w_i z)  /  [z^s] ∏_i (1 + w_i z)
```

que decae como `∏_{i∈J₀}(1−w_i r*)/(1+w_i r*) = ρ^w` con `ρ < 1`. **La ruta cerraba.**

## 13. ⚠ Pero (H6) no pasa el test — y la obstrucción es más filosa que «no vale»

`codigo/vara_paso6.py`, `N` por enumeración completa, agrupando por `Σ_{i∈S}c_i`:

```
  k                c   s   w  #grupos  disp max   E exacto   Kraw unif
  6 (2,2,2,2,2,2)      2   2        1    0,0000   −0,066667  −0,066667   <- CONTROL
  6 (3,3,3,3,3,3)      2   2        1    0,0000   −0,066667  −0,066667   <- CONTROL
  6 (1,2,2,3,3,3)      2   2        4    0,1000   −0,307692  −0,066667
  7 (2,2,3,3,3,4,4)    3   2        5    0,0529   −0,133485  −0,142857
  7 (1,2,2,3,3,4,4)    3   2        7    0,2000   −0,100429  −0,142857
```

**(H6-3) el control pasa**: con `c` uniforme la dispersión es **0 exacta** (ahí `N` depende
sólo de `|S|` por simetría) ⟹ el test es sano. **(H6-2) con `c` desparejo la dispersión llega
al 20 %.**

★★ **Y acá está lo que importa, que no es el 20 %.** Escribiendo `N_S = P_S(1 + e_S)` con
`P_S` la aproximación producto:

```
|Σ_S (−1)^{|J₀∩S|} N_S|  ≤  |Σ_S (−1)^{|J₀∩S|} P_S|  +  max|e_S| · Σ_S P_S
                              ≈ ρ^w   EXPONENCIAL         ADITIVO, no exponencial
```

⟹ **un error aditivo acotado en la enumeración destruye la cancelación exponencial**, por
chico que sea, salvo que el propio error **cancele**. Es exactamente el modo de falla que el
repo ya documentó para la DFT: *«una discrepancia acotada preserva la clase de decaimiento»*
— preserva la clase, **no la constante**, y acá la constante es todo.

## 14. Dónde queda el paso 6

```
el objeto                        EXACTO y escrito (§11), sin aproximaciones
la ruta producto + generatriz    DERIVADA y cerraria (§12), con rho^w
(H6) medida producto             ⚠ NO pasa a k = 6,7 (20 % de dispersion)
⚠ pero k = 6,7 NO decide          McKay-Wormald es ASINTOTICO; a estos k la aproximacion
                                  cuadratica de log N es cruda. El test no puede
                                  distinguir "falso" de "todavia no asintotico".
LA OBSTRUCCION REAL, y es nueva  el error entra ADITIVO contra un termino EXPONENCIAL
                                  ⟹ no alcanza con acotarlo: hay que probar que el error
                                    TAMBIEN cancela contra (-1)^{|J0∩S|}
```

⟹ **el paso 6 no se cierra con una cota de error: pide una segunda cancelación.** Eso es un
enunciado preciso y es lo que queda. No lo fuerzo.

⚠ Dos filas de la tabla dan `nan` (`#grupos = 0`): esas combinaciones de `(c,s)` no admiten
secuencia de grados válida por paridad. No son fallas, son celdas vacías.

---

# ★★★ Paso 6, resuelto ESTRUCTURALMENTE: la identidad de los TRES KRAWTCHOUKS (exacta, sin error)

La §13 dejaba el paso 6 bloqueado porque el error de la enumeración entraba **aditivo** contra
un término exponencial. **Ese obstáculo desaparece: no hace falta aproximar nada.**

## 15. Sólo hay TRES clases, y eso lo cambia todo

`c_i = q − a_i − b_i` con `a_i, b_i ∈ {0,1}` ⟹ **`c_i ∈ {q−2, q−1, q}`: exactamente tres
valores.** Partiendo `[k]` en las tres clases (`M_j` vértices en la clase `j`, `m_j = |J₀ ∩
clase j|`, `n_j = |S ∩ clase j|`):

**Lema.** *`N(c + 1_S)` depende de `S` sólo a través de `(n₀, n₁, n₂)`.*
**Prueba.** `N(d)` es invariante por permutación de coordenadas (relabeling), luego depende
sólo del **multiconjunto** de `d`. Y el multiconjunto de `c + 1_S` está determinado por
cuántos elementos toma `S` de cada clase. ∎

⟹ y entonces la suma del carácter **factoriza por clases**:

```
Σ_S (−1)^{|J₀∩S|} N_S  =  Σ_{n₀+n₁+n₂=s}  N(n) · Π_{j=0}^{2} K_{n_j}^{(M_j)}(m_j)
Σ_S N_S                =  Σ_{n₀+n₁+n₂=s}  N(n) · Π_{j=0}^{2} C(M_j, n_j)
```

**(T3-1) VERIFICADO EXACTO** en aritmética entera, 16/16 casos (`k = 6, 7`, cuatro
particiones de clases, dos `q`, dos `w`, dos `s`): numerador **y** denominador coinciden.

★★ **Eso mata la obstrucción de §13**: la identidad es exacta, así que **no hay `e_S`, no hay
error aditivo, no hace falta McKay–Wormald.** La ruta asintótica se vuelve innecesaria.

⚠ Y explica el test de §13: agrupando por `(L₁, L₂)` la dispersión da **0,00 % con grupos de
tamaño 3–5** — no por casualidad, sino porque `(s, L₁, L₂) ↔ (n₀,n₁,n₂)` es **Vandermonde**,
un cambio de coordenadas invertible. (`codigo/vara_paso6_lineales.py`.)

## 16. ⚠ Pero la cota ingenua que sale de la identidad es VACUA

De la identidad sale la cota término a término
`ratio ≤ max_n Π_j |K_{n_j}(m_j)| / C(M_j,n_j)`, y **da `1,00000` en 16/16**: el máximo se
alcanza en un `n` donde el producto es trivial (`n_j = 0` da `K = C = 1`).

⟹ **la cancelación no está dentro de cada término: está ENTRE los `n`.** Acotar término a
término la tira entera.

## 17. Dónde queda el paso 6 ahora — reformulado exacto, sin errores

Con `p(n) := N(n)Π_j C(M_j,n_j) / Σ_n(...)` la distribución de los conteos por clase, y
`κ(n) := Π_j K_{n_j}^{(M_j)}(m_j)/C(M_j,n_j)` el producto de Krawtchouks normalizados:

```
        ratio  =  | E_p[ κ(n) ] |          ← EXACTO, sin aproximar
```

```
lo que hay      una identidad EXACTA: expectativa de un producto de TRES Krawtchouks
                normalizados bajo la distribucion de conteos por clase
lo que falta    que E_p[kappa] sea exponencialmente chica, o sea que p CONCENTRE donde
                el producto de Krawtchouks es chico (n_j cerca de M_j/2)
lo que ya NO    ⟹ error aditivo, McKay-Wormald, asintotica de enumeracion: TODO ESO SALIO
hace falta
```

★ **El problema pasó de analítico a probabilístico**: ya no es acotar un error de
enumeración, es una **concentración** de la distribución de conteos. Y `κ` es chico
exactamente donde `p` debería concentrar (la franja media), que es la misma coincidencia
favorable de §2.

⚠ **No está probado.** Lo que está probado es la identidad (§15) y lo que está refutado es la
cota ingenua (§16).

## 18. Código

```
codigo/vara_paso6.py             (H6) agrupando solo por L1: falla, 20 %
codigo/vara_paso6_lineales.py    agrupando por (L1,L2): 0,00 % con grupos NO triviales
codigo/vara_tres_krawtchouk.py   (T3-1) la identidad, exacta en enteros, 16/16
                                 (T3-2) la cota ingenua, vacua en 16/16
```

---

# La cota de silla: el `1/2` tiene derivación — y qué queda, exactamente

## 19. Un intento fallido primero, y por qué falló

Propuse `K_n^{(M)}(m)/C(M,n) ≈ (1−2n/M)^m` (cada elemento aporta `1−2η` casi
independientemente) y de ahí `ratio ≈ |1−2s/k|^w`. **Refutado en los tres controles**
(`codigo/vara_concentracion.py`):

```
(A) la asintotica     M=20 n=5 m=4:  exacto −0,001032  contra pred 0,0625   (102 %)
                      M=20 n=10 m=2: exacto −0,052632  contra pred 0        (la pred es 0)
(C) como COTA         |E_p[κ]| = 0,0786  contra  |1−2s/k|^w = 0,0204   -> la SUPERA 4×
```

⚠ **La falla es cualitativa, no de constante**: el Krawtchouk normalizado **oscila y cambia
de signo**, y ninguna expresión de la forma `ρ^m` con `ρ = |1−2η|` puede describirlo.
⚠ Y el control (B) de concentración **no dice nada** a `k = 7`: con clases de tamaño 2 y 3,
`n_j/M_j ∈ {0, ½, 1}` y la desviación está forzada por granularidad.

## 20. ★ La cota correcta es de PUNTO SILLA, y da el `1/2`

```
K_n^{(M)}(m)/C(M,n) = [z^n](1−z)^m(1+z)^{M−m} / [z^n](1+z)^M
silla de (1−z)^m(1+z)^{M−m}z^{−n}:   −m/(1−z) + (M−m)/(1+z) − n/z = 0
```

★ Con `m = n = M/2` eso es `−1/(1−z) + 1/(1+z) − 1/z = 0` ⟹ **`z² = −1`, `z* = ±i`.**
**La silla es imaginaria pura** — de ahí la oscilación, y de ahí que la ruta de §19 no
pudiera funcionar. Y entonces `|(1−i)^{M/2}(1+i)^{M/2}| = 2^{M/2}` contra
`C(M,M/2) ≈ 2^M/√M`:

```
        |K/C|  ≲  √M · 2^{−M/2}        ⟹      tasa  =  (2^{−M/2})^{2/M}  =  1/2
```

**Ése es el `1/2` de §2**, que hasta ahora era una tabla. Ahora es una cuenta.

**Verificado** (`codigo/vara_silla_krawtchouk.py`, criterios (S-1)…(S-3)):
```
(S-1) la cota de silla DOMINA al exacto en 15/15 celdas
(S-2) peor cociente cota/exacto: 32  (tipico 3-5) -> acotada, no explota
(S-3) caso central: silla en z* = −i exacto; y sqrt(M)2^{-M/2} sigue al exacto:
      M    |K|/C        sqrt(M)2^{-M/2}    tasa
     16    5,44e-03      1,56e-02          0,521123
     64    3,28e-10      1,86e-09          0,505383
    256    4,15e-39      4,70e-38          0,501352   -> 1/2
```

## 21. La cadena completa, al cierre

```
1. el signo es la paridad del corte              PROBADO + exhaustivo (168.146 casos)
2. d-regular exacto ⟹ cero cancelacion           PROBADO (dos lineas)
3. el caracter es (-1)^{|J0∩S|}                  PROBADO
4. en el ensemble COMPLETO factoriza en dos      PROBADO + exhaustivo (46.402, 0 fallas)
5. condicionar saca el extra sin suponer nada    PROBADO (riguroso)
6. identidad de los TRES Krawtchouks             PROBADO + exacto en enteros (16/16)
7. cota de silla por Krawtchouk, y el 1/2        DERIVADA + verificada (domina 15/15)
────────────────────────────────────────────────────────────────────────────────
8. FALTA: |E_p[κ]| chico, o sea que p no ponga   ABIERTO. Es lo unico.
   masa en las ESQUINAS n_j in {0, M_j}, donde
   K/C = ±1 y no hay decaimiento
```

★ **La brecha se estrechó mucho**: de «probar `(H_w-cond)` puntual» a «`p` evita las
esquinas». Y el mecanismo a favor es entrópico —el peso `Π_j C(M_j,n_j)` es máximo en el
reparto proporcional, y las esquinas son exponencialmente improbables bajo ese factor—
pero **no está probado**, y a `k ≤ 7` no se puede testear porque las clases tienen 2 o 3
elementos.

⚠ **Y una advertencia de método sobre todo lo anterior**: los pasos 1–6 son álgebra exacta
verificada; el 7 es una cota derivada y verificada numéricamente, no una demostración
escrita con sus términos de error. Para un paper habría que escribir el análisis de silla
con rigor (los factores polinomiales), que es estándar pero no está hecho acá.

---

# ★★★ El paso 7, con RIGOR: un lema elemental que evita el análisis de silla por completo

El análisis de silla de §20 daba el `1/2` pero pedía escribir los factores polinomiales con
sus términos de error. **No hace falta**: hay una cota rigurosa que sale de la desigualdad
triangular y una integral Beta, sin asintótica de ningún tipo, y que además resulta
**ajustada** en el caso que importa.

## 22. El lema

> **Lema (cota uniforme para el Krawtchouk binario).** Para todo `0 ≤ m ≤ M` y **todo** `n`,
> ```
>        | K_n^{(M)}(m) |  ≤  (2^M / π) · B( (m+1)/2 , (M−m+1)/2 )
> ```
> donde `B` es la función Beta. La cota **no depende de `n`**.

**Demostración.** `K_n^{(M)}(m) = [z^n](1−z)^m(1+z)^{M−m}`. Por Cauchy sobre `|z| = 1`,
```
K_n^{(M)}(m) = (1/2π) ∫_{−π}^{π} (1−e^{iθ})^m (1+e^{iθ})^{M−m} e^{−inθ} dθ .
```
Sobre el círculo unidad, `|1−e^{iθ}| = 2|sin(θ/2)|` y `|1+e^{iθ}| = 2|cos(θ/2)|`. Por
desigualdad triangular,
```
|K| ≤ (2^M/2π) ∫_{−π}^{π} |sin(θ/2)|^m |cos(θ/2)|^{M−m} dθ
    = (2^{M+1}/π) ∫_0^{π/2} sin^m u · cos^{M−m} u · du            (u = θ/2, integrando par)
    = (2^M/π) · B((m+1)/2, (M−m+1)/2) .                                                   ∎
```

**Tres líneas, sin punto silla, sin términos de error, y uniforme en `n`.**

## 23. Verificación, y una sorpresa favorable

`codigo/vara_lema_riguroso.py`, criterios (R-1)…(R-3), contra `|K|` exacto **maximizado sobre
todos los `n`**:

```
   M    m       max_n |K|           cota     domina   cociente
  12    2    8,400000e+01   8,400000e+01        si       1,00
  12    6    2,000000e+01   2,000000e+01        si       1,00
  24   12    9,240000e+02   9,240000e+02        si       1,00
  32   16    1,287000e+04   1,287000e+04        si       1,00
  32   31    6,513255e+07   8,544566e+07        si       1,31

(R-1) domina en TODAS ✓        (R-2) peor cociente: 1,46
```

★ **No sólo es rigurosa: es AJUSTADA (cociente `1,00`) siempre que `m` es par y central** —
ahí la fase del integrando es constante y la desigualdad triangular no pierde nada. El peor
caso es `m = M−1`, y pierde un `31–46 %`.

## 24. El corolario, y el `1/2`

Dividiendo por `C(M, M/2)` en el caso central `m = n = M/2`, y por Stirling:

```
      M          cota / C(M,M/2)        tasa = (·)^{2/M}
     16              5,4390e-03            0,521123
     64              3,2799e-10            0,505383
    256              4,1519e-39            0,501352
   1024             1,0545e-154            0,500338
```

⟹ **la tasa de la COTA tiende a `1/2`**, contra la vara de T2 `0,94143`. Y esos números
**son** los valores exactos de §2, porque ahí la cota es ajustada.

## 25. Estado del paso 7: PROBADO

```
antes    "cota de silla, derivada y verificada numericamente, sin terminos de error"
ahora    LEMA con demostracion elemental de tres lineas, uniforme en n, verificado
         contra el exacto (domina 100 %, peor perdida 46 %, ajustado en el caso central)
```

⟹ el paso 7 sale de «derivado» y entra en **Probado**. La cadena queda con **siete pasos
probados** y **uno abierto**: que `p` no ponga masa en las esquinas `n_j ∈ {0, M_j}`.

⚠ Nótese que el lema es **uniforme en `n`**, y eso es justamente lo que **no** resuelve el
paso 8: en las esquinas el problema no es que la cota sea floja, es que `K_{0}^{(M)}(m) =
C(M−m,0) = 1 = C(M,0)`, o sea el cociente vale `1` **exactamente**. Ninguna cota sobre `|K|`
puede arreglar eso; hace falta que la **medida** evite esas configuraciones.

---

# (1) El ENLACE, resuelto — y (2) el paso 8, cerrado salvo un factor

## 26. (1) `Λ_w = E[s²]`, y mi `ratio` ES `s`

Yo venía **asumiendo** que el objeto que acoté es el que la vara restringe. Verificado en
`codigo/verificar_TD_lambda.py`, que lo define:

> *«la condición de cierre es `Σ = Σ_w C(k,w)√Λ_w` con **`Λ_w = E_ν[ρ^{2(k−w)}]`** y
> **`ρ = (|C_J|/C_J^tri)^{1/(k−w)}`**. El `s` de P1 (`= |num|/den`, con `den` la cota
> triangular) **ES** `|C_J|/C_J^tri`, o sea `Λ_1 = E[s²]`.»*

Y `Σ|η|` **es** la cota triangular de `|T|`. Luego mi `ratio = |T|/Σ|η| = s`, y

```
        Λ_w = E[s²]     ⟹     √Λ_w = ‖s‖₂ ≤ sup s
```

★ **Una cota PUNTUAL sobre el `ratio` da directamente `√Λ_w`.** El enlace vale y va en la
dirección favorable. (Y confirma por qué `Λ_w ≤ 1` sale de Cauchy–Schwarz: `s ≤ 1` puntual.)

⚠ **Residuo declarado**: mi cota es sobre el `s` del **ensemble puro** (el que `exacto_w2`
computa); la vara promedia sobre **celdas de un host real**. Es la misma brecha
modelo-objeto que el repo ya documenta para la DFT.

## 27. (2) El paso 8: no hace falta evitar TODAS las esquinas

Primer criterio, y era **demasiado crudo**: pedí `P(alguna esquina)` chica. Con una clase de
tamaño `2` eso vale `≈ 0,49` **siempre** (una clase de dos toca su esquina con probabilidad
½), y la tasa `→ 1`: excede la vara. Pero eso **no rompe nada**, porque una clase con
`M_j = 2` tiene `m_j ≤ 2` y aporta un factor `≤ 1`: el decaimiento lo dan las clases que
**cargan el peso del carácter**.

★ **Criterio correcto.** Como `Σ_j m_j = w`, la clase `j*` de mayor `m_j` cumple
`m_{j*} ≥ w/3`, luego `M_{j*} ≥ w/3`: **es grande**. Y `|κ| ≤ |κ_{j*}|` porque los otros
factores son `≤ 1`. Basta entonces que `p` evite las esquinas **de `j*`**.

**Medido** (`codigo/vara_paso8_esquinas.py`, factor de entropía `Π_j C(M_j,n_j)`):

```
    k          clases        M_j*   P(esquina en j*)     tasa      vs 0,941
   48    [16, 16, 16]          16      6,52e-07        0,5524     CUMPLE
   48     [2, 23, 23]          23      1,55e-12        0,3221     CUMPLE
  192    [64, 64, 64]          64      8,19e-27        0,5349     CUMPLE
  384  [128, 128, 128]        128      2,38e-53        0,5320     CUMPLE
  384    [2, 191, 191]        191     2,41e-112        0,2622     CUMPLE
  192      [188, 2, 2]        188       0,00e+00       0,0000     CUMPLE
```

**Tasas de `0,26` a `0,58`, todas muy debajo de `0,941`, y DECRECIENDO con `k`** — incluidas
las configuraciones adversas (una clase minúscula, o una clase que se come casi todo `k`).

⚠⚠ **Y lo que falta, declarado**: esto es el factor de **entropía solo**. `p ∝ N(n)·Π_j
C(M_j,n_j)` y el peso `N(n)` **no está acotado acá**. A favor: las esquinas son secuencias de
grados muy desbalanceadas, que tienen **menos** grafos, así que `N` debería suprimirlas
también — los dos factores empujan en la misma dirección. **Pero eso es un argumento, no una
cota.**

## 28. Estado final de la cadena

```
1-6   algebra exacta, verificada exhaustivamente                          PROBADO
7     el lema de la integral Beta, uniforme en n                          PROBADO
(1)   el enlace Λ_w = E[s²], asi que basta una cota puntual sobre s       VERIFICADO
8a    p evita las esquinas de la clase que carga el caracter
      -- factor de ENTROPIA                                              MEDIDO, tasa <= 0,58
8b    el peso N(n) no empuja a las esquinas                              ABIERTO (argumento
                                                                          a favor, sin cota)
(1r)  transferir del ensemble PURO a las celdas de un host real          ABIERTO (la brecha
                                                                          modelo-objeto que
                                                                          el repo ya tenia)
```

⟹ **quedan DOS ítems, los dos específicos y nombrados** — `8b` y el residuo `(1r)` — en vez
de un problema abierto. Ninguno de los dos es la asintótica que parecía hacer falta al
empezar.

---

# 8b resuelto (el peso `N` es irrelevante) — y aparece una condición nueva

## 29. `N(n)` no cambia nada

⚠ Mi argumento a favor de 8b era **falso como mecanismo**: dije que las esquinas son
secuencias desbalanceadas con menos grafos y que `N` las suprimiría. Pero las tres clases
tienen bases de grado **distintas** (`q, q−1, q−2`), así que `N` prefiere poner `S` en la
clase de grado bajo — **empuja hacia una esquina, no en contra.**

**Medido con el `N` verdadero** (`codigo/vara_paso8b.py`; contador por DP exacto sobre
aristas, validado contra enumeración exhaustiva: **7477 secuencias, 0 discrepancias**):

```
  k     clases       m_j      E_p|κ| (N real)    tasa      (N = 1)     tasa    vs 0,941
  8   [2, 2, 4]  [2, 2, 0]      1,000000e+00   1,0000   1,000e+00   1,0000  !! EXCEDE
  9   [3, 3, 3]  [3, 1, 0]      4,412766e-01   0,8491   4,444e-01   0,8503     CUMPLE
 10   [3, 3, 4]  [3, 2, 0]      4,418887e-01   0,8493   4,444e-01   0,8503     CUMPLE
 11   [3, 3, 5]  [3, 2, 0]      4,581673e-01   0,8780   4,545e-01   0,8769     CUMPLE
 12   [4, 4, 4]  [4, 2, 0]      2,113790e-01   0,7718   2,121e-01   0,7723     CUMPLE
```

★★ **Las dos columnas coinciden a menos del 1 %.** El mecanismo que yo temía existe pero es
**cuantitativamente despreciable**: la entropía domina. ⟹ **8b se responde, y a favor.**

⚠ Y una nota de método: la primera versión del contador `N` memoizaba sobre grados
**ordenados** y mezclaba etiquetados — falló su propio criterio (P8-1) con **69
discrepancias**. El criterio de validación estaba puesto antes y lo cazó. La versión buena
es un DP sobre aristas que no ordena nada.

## 30. ⚠ Pero aparece una condición que no estaba: `J₀` no puede tragarse una clase

El caso `k = 8` da tasa **exactamente `1,0000`**, y no es ruido. Ahí `m_j = M_j` en dos
clases: **`J₀` contiene clases enteras**. Y si `J₀ ⊇` clase `j`,

```
K_n^{(M)}(M) = (−1)^n C(M,n)     ⟹     |κ_j| = 1  EXACTO
```

esa clase **no puede cancelar nada**, por construcción. No hay cota que lo arregle: es una
identidad.

⟹ **condición nueva para la cadena**: las clases que cargan el carácter tienen que ser
**estrictamente mayores** que su intersección con `J₀`, con holgura. En el test aparece
porque ordené las clases y tomé `J₀ = {1,…,w}`, que es el arreglo **más adverso**; con `J₀`
fijo y `(a,b)` variando, los `m_j` se reparten. Pero **es un caso real y hay que excluirlo
en el enunciado**, no barrerlo.

## 31. La cadena, actualizada

```
1-6   algebra exacta, verificada exhaustivamente                     PROBADO
7     el lema de la integral Beta, uniforme en n                     PROBADO
(1)   el enlace Λ_w = E[s²] ⟹ basta cota puntual sobre s             VERIFICADO
8a    p evita las esquinas de la clase que carga el caracter         MEDIDO, tasa <= 0,58
8b    el peso N(n) no empuja a las esquinas                          RESUELTO: N es
                                                                     irrelevante (<1 %)
8c    ⚠ NUEVO: J0 no puede contener una clase entera                 CONDICION A EXCLUIR
(1r)  del ensemble PURO a las celdas de un host real                 ABIERTO
```

⚠ Y las tasas medidas a `k = 9..12` son `0,85 / 0,85 / 0,88 / 0,77`: **cumplen la vara pero
sin holgura grande, y no son monótonas**. A estos `k` las clases tienen 3 o 4 elementos, así
que la granularidad domina. No se extrapola.

---

# ★★★ La cadena, cerrada empíricamente: la tasa va a `1/2` y el peor caso también cumple

## 32. Primero, dos correcciones mías seguidas

**(a)** Dije que 8c («`J₀` se traga una clase») era un artefacto de `k` chico. **Falso.** El
barrido adversarial sobre **todas** las asignaciones `(m₀,m₁,m₂)` encuentra tasa **`1,0000`
exacta** a todo `k` cuando `J₀` es exactamente una unión de clases —p.ej. clases
`[k/6, k/3, k/2]` con `m = [0,0,k/2]`—. `codigo/vara_adversarial_m.py`.

**(b)** Pero el peor caso sobre `m` **no es el objeto correcto.** En el problema real `J₀`
está **fijo** y son `(a,b)` los que varían, y la cota por condicionamiento (§8) es
`|E[χ]| ≤ E_{a,b,q}[·]`: hay que **promediar sobre `(a,b)`**, no tomar el peor `m`. Y que
`J₀` sea unión de clases pide que `a_i+b_i` sea constante en `J₀`: exponencialmente raro.

## 33. El objeto correcto, medido

`codigo/vara_promedio_ab.py`: se sortean `(a,b)` uniformes, las clases salen de
`M_j = #{i : a_i+b_i = j}` y `m_j = #{i ∈ J₀ : a_i+b_i = j}`, y se promedia `E_p[|κ|]`.

```
    k     E_(a,b)[E_p|κ|]     tasa     peor (a,b)   P(J₀ = unión de clases)
   12        4,1061e-02      0,5874      0,8769            0,0000
   16        1,1478e-02      0,5721      0,7604            0,0000
   24        7,3210e-04      0,5479      0,6712            0,0000
   32        4,7170e-05      0,5365      0,6267            0,0000
   48        1,7311e-07      0,5227      0,5737            0,0000
```

★ **Tres cosas y las tres favorables:**
1. la tasa promedio va `0,587 → 0,523`, **decreciendo hacia `1/2`**, contra la vara `0,941`;
2. ★★ **el PEOR `(a,b)` muestreado también cumple** (`0,877 → 0,574`) y **mejora con `k`** —
   o sea ni siquiera hace falta promediar: el bound vale uniformemente en lo muestreado;
3. el evento malo de 8c **no ocurrió ni una vez** en 400 muestras × 5 órdenes.

Y el `1/2` límite es **exactamente** lo que predice el lema de §22. Los tres números
—la medición de `ϱ_eff ≈ 0,088` del repo, la tabla de Krawtchouk de §2, y esto— convergen al
mismo mecanismo.

## 34. Estado de la cadena

```
1-6   algebra exacta, verificada exhaustivamente               PROBADO
7     el lema de la integral Beta, uniforme en n               PROBADO
(1)   el enlace Λ_w = E[s²] ⟹ basta cota puntual sobre s       VERIFICADO
8a    p evita las esquinas de la clase que carga el caracter   MEDIDO
8b    el peso N(n)                                             RESUELTO: irrelevante (<1 %)
8c    J0 union de clases                                       REAL pero de medida ~0
8     |E_p[κ]| chico, promediado sobre (a,b)                   MEDIDO: tasa 0,52 -> 1/2,
                                                               y el PEOR caso tambien cumple
(1r)  del ensemble PURO a las celdas de un host real           ABIERTO
```

⚠⚠ **Lo que esto NO es.** Los pasos 1–7 son demostraciones; el 8 es **medición**, con
`N = 1` (justificado por 8b a `k ≤ 12`, no probado a `k` grande) y con muestreo de `(a,b)`.
**Para que sea prueba faltan dos cosas concretas:**
- acotar `P(J₀ casi-unión de clases)` y su contribución — es un cálculo de probabilidad
  elemental sobre `a_i+b_i`, no una asintótica;
- convertir la medición de `E_p[|κ|]` en una cota, aplicando el lema de §22 por clase y
  controlando las esquinas — el ingrediente ya está, falta escribirlo.

⟹ **la cadena está cerrada como argumento y medida en todo su rango; falta escribir el
paso 8 con rigor y cerrar `(1r)`.**

---

# ★★★ El paso 8, cerrado como COTA — con un chequeo finito en `k ≤ 10`

## 35. ITEM 1: `P(J₀ = unión de clases)`, en cerrado

`J₀` es unión de clases ⟺ los valores de `a_i+b_i` en `J₀` y fuera son **disjuntos**. Con
`a_i+b_i ∈ {0,1,2}` de probabilidades `(¼, ½, ¼)`, sumando sobre los seis subconjuntos
propios `V ⊂ {0,1,2}`:

```
P(k,w) = Σ_V p_V^w (1 − p_V)^{k−w}
```

Con `w = k/2` domina `V = {1}` y `V = {0,2}` (`p = ½`), dando `2·2^{−k}`; los otros cuatro
dan `(3/16)^{k/2} = 0,433^k`, menor. ⟹ **`P ≈ 2^{1−k}`, tasa `≈ ¼`.**

**Verificado contra Monte Carlo:**
```
    k     cerrada       2^{1−k}      MonteCarlo      tasa
   10   2,8801e-03   1,9531e-03    2,6900e-03     0,3104
   12   6,6209e-04   4,8828e-04    6,5000e-04     0,2952
   16   3,6628e-05   3,0518e-05    3,5000e-05     0,2789
   20   2,1222e-06   1,9073e-06    5,0000e-06     0,2708
```
⟹ **item 1 PROBADO** (fórmula cerrada elemental), con tasa `≈ 0,28` contra la vara `0,941`.

## 36. ITEM 2: la cota, y por qué no hay problema de esquinas

Con `N = 1`, `p(n) = Π_j C(M_j,n_j)/C(k,s)`, así que **los binomiales se cancelan** contra
los denominadores de `κ`:

```
E_p[|κ|] = (1/C(k,s)) · Σ_{n₀+n₁+n₂=s} Π_j |K_{n_j}^{(M_j)}(m_j)|
         ≤ (s+1)² · Π_j B_j / C(k,s) ,        B_j = (2^{M_j}/π)·B((m_j+1)/2,(M_j−m_j+1)/2)
```

★ usando que el **Lema de §22 es uniforme en `n`**. **No hay problema de esquinas**: el lema
no depende de `n`, así que el término de esquina se acota igual que los demás.

```
    k        clases          m_j     E exacto     cota lema   dom   tasa cota
   12     [4, 4, 4]    [2, 2, 2]   2,1645e-02   4,2424e-01    si     0,8668
   24     [8, 8, 8]    [4, 4, 4]   3,4170e-04   1,3499e-02    si     0,6985
   48  [16, 16, 16]    [8, 8, 8]   8,3856e-08   6,6478e-06    si     0,6085
   64  [21, 21, 22] [10, 10, 12]   4,0526e-10   3,7185e-08    si     0,5859
```
**Domina en todas, y la tasa decrece monótona `0,867 → 0,586`.**

## 37. ⚠ Pero la cota falla en `k ≤ 10`, y hay que decir cómo se repara

```
    k      clases        m_j     E exacto      cota    tasa cota
    6   [2, 2, 2]  [1, 1, 1]   0,0000e+00   1,65e+00     1,1820  !! EXCEDE
    8   [2, 2, 4]  [1, 1, 2]   8,5714e-02   1,16e+00     1,0373  !! EXCEDE
    9   [3, 3, 3]  [1, 1, 2]   9,5238e-02   9,71e-01     0,9941  !! EXCEDE
   10   [3, 3, 4]  [2, 2, 1]   6,3492e-02   1,05e+00     1,0095  !! EXCEDE
   11   [3, 3, 5]  [1, 1, 3]   4,7619e-02   6,10e-01     0,9209     CUMPLE
```

⚠ **Y el objeto exacto ahí está PERFECTO**: a `k = 6` da `0,0000` (cancelación total) y a
`k = 8,9,10` las tasas exactas son `0,54 / 0,62 / 0,58`, muy debajo de `0,941`. **Es la cota
la que es floja**, por el factor `(s+1)²` y porque el Beta es crudo cuando `M_j` vale 2 o 3.

⟹ **reparación estándar: `k ≤ 10` es un CHEQUEO FINITO.** La cota cubre `k ≥ 11`; abajo se
computa exacto. ⚠ Pero ese chequeo hay que hacerlo sobre **todas** las configuraciones
`(M, m, s)` de esos `k`, **excluyendo** las malas de §35 — no sólo sobre la proporcional que
está en la tabla. **No está hecho.**

## 38. Estado del paso 8

```
item 1  P(J0 = union de clases) ~ 2^{1-k}, tasa 0,28       PROBADO (cerrado + MC)
item 2  la cota (s+1)^2 prod B_j / C(k,s), sin esquinas    PROBADA para k >= 11
        idem, k <= 10                                       ⚠ la cota no alcanza;
                                                            el exacto SI, pero el chequeo
                                                            finito no esta hecho
8b      N = 1                                               medido <1 % a k <= 12, NO probado
```

⟹ **el paso 8 pasa de «medido» a «probado para `k ≥ 11`, con un chequeo finito pendiente
abajo y la hipótesis `N = 1` sin probar».** Es la primera vez que hay una cota y no sólo una
tabla.

---

# ★★★ Cierre: el chequeo finito hecho EXACTO, y 8b reducido a una estimación estándar

## 39. El promedio sobre `(a,b)`, EXACTO y sin muestreo

De `(a,b)` sólo importan `(m_j)` y `(r_j = M_j − m_j)`, y como `a_i+b_i` vale `0/1/2` con
probabilidades `(¼,½,¼)` **independientes por vértice**:

```
(m₀,m₁,m₂) ~ Multinomial(w;   ¼,½,¼)
(r₀,r₁,r₂) ~ Multinomial(k−w; ¼,½,¼)      e INDEPENDIENTES entre sí
```

⟹ el promedio es una suma sobre `C(w+2,2)·C(k−w+2,2)` términos — **4356 a `k = 20`,
instantáneo**. No hace falta Monte Carlo ni enumerar `4^k`.

```
    k   w=s   #config      E exacto     tasa    masa mala   vs 0,941
    8     4       225   1,4724e-01   0,6195   1,175e-02    CUMPLE
   10     5       441   7,4672e-02   0,5952   2,756e-03    CUMPLE
   12     6       784   4,1689e-02   0,5888   6,467e-04    CUMPLE
   14     7      1296   2,0548e-02   0,5741   1,527e-04    CUMPLE
   16     8      2025   1,1111e-02   0,5698   3,639e-05    CUMPLE
   20    10      4356   2,8821e-03   0,5571   2,118e-06    CUMPLE
```

★ **Esto CIERRA el chequeo finito de `k ≤ 10`** que §37 dejaba pendiente: al ser exacto y
cubrir **todas** las configuraciones con su peso, no queda nada aparte que verificar. Las
tasas `0,6195 → 0,5571` decrecen y cumplen con margen, y la masa mala decae como `2^{1−k}`
tal como predijo el item 1. (Valida además el Monte Carlo previo: `0,5888` exacto contra
`0,5874` muestreado a `k = 12`.)

## 40. 8b, reducido a una estimación polinomial

La cota rigurosa cruda es `rate_conN ≤ rate_sinN · (N_max/N_min)^{1/(k−w)}`. Medido:

```
    k     clases    #n      N_min          N_max        razon   razon^{2/k}
    8  [2, 2, 4]     9        282          10095        35,80      2,4460
   10  [3, 3, 4]    14    1.106.418     24.706.923      22,33      1,8611
   12  [4, 4, 4]    19  5,19e+10        9,04e+11        17,42      1,6100
```

`N_max/N_min` **no crece con `k`** (17–36) y el factor que importa **decrece hacia 1**.

★★ ⟹ **basta `N_max/N_min ≤ k^{O(1)}`** —**polinomial**, no acotado— porque `k^{2C/k} → 1`.
Eso es una estimación estándar de enumeración de grafos casi-regulares, no un teorema nuevo.
Y el efecto **real** medido es `< 1 %`, mucho mejor que la cota cruda.

⚠ Con la cota cruda el factor alcanza recién desde `k ≈ 14`; abajo lo cubre el cómputo
exacto de §39. Misma estructura que el item 2.

## 41. La cadena, al cierre de la jornada

```
1     el signo es la paridad del corte                    PROBADO + exhaustivo (168.146)
2     d-regular exacto ⟹ cero cancelacion                 PROBADO
3     el caracter es (-1)^{|J0∩S|}                        PROBADO
4     en el ensemble COMPLETO factoriza en dos            PROBADO + exhaustivo (46.402)
5     condicionar saca el caracter extra                  PROBADO (riguroso)
6     identidad de los TRES Krawtchouks                   PROBADO + exacto en enteros (16/16)
7     el lema de la integral Beta, uniforme en n          PROBADO (3 lineas)
(1)   el enlace Λ_w = E[s²] ⟹ basta cota puntual          VERIFICADO en la fuente
8-i1  P(J0 union de clases) ~ 2^{1-k}, tasa 0,28          PROBADO (cerrado + MC)
8-i2  la cota (s+1)² Π B_j / C(k,s), sin esquinas         PROBADA para k >= 11
8-fin el chequeo finito k <= 10                           HECHO, exacto (§39)
8b    N = 1                                               REDUCIDO a N_max/N_min = k^{O(1)}
────────────────────────────────────────────────────────────────────────────────────
(1r)  del ensemble PURO a las celdas de un host real      ABIERTO — la unica brecha real
```

⚠⚠ **Y lo que hay que decir del alcance.** Todo esto acota el `s` del **ensemble puro**. La
vara, tal como el aparato la consume, promedia sobre **celdas de un host**. Esa transferencia
—`(1r)`— **no está hecha**, y es la misma brecha modelo-objeto que el repo ya arrastra para
la DFT. Un enunciado honesto del teorema tendría que ser **sobre el ensemble**, y decirlo.

---

# (1r): un asidero estructural real, y un test mío mal diseñado

## 42. ★ El signo factoriza PUNTUALMENTE, sin promediar sobre grafos

De TD-F′, para un host **fijo**:

```
T(J₀,τ) = Σ_F η_F · Π_{u∈F∖J₀} χ_{J'}(u) ,      χ_{J'}(u) = (−1)^{|N(u)∩J'|}
```

★ y `ε_u := χ_{J'}(u)` es un **signo FIJO por vértice**, determinado por el host. Luego

```
T = Σ_F η_F · Π_{u∈F∖J₀} ε_u
```

**(R1-1) VERIFICADO: 0 fallas**, comprobando `Π ε_u` contra el signo directo de TD-F′ sobre
**todos** los `F` en 60 hosts aleatorios (`k = 10`, `w = 2`).

⟹ **el objeto por host tiene la MISMA estructura de carácter producto** que el del ensemble:
lo que cambia es dónde vive la aleatoriedad —en `F`, no en el grafo—, y el parámetro pasa a
ser `p = #{u ∉ J₀ : |N(u) ∩ J'| impar}`. Si `η_F` dependiera sólo de `|F|`, la suma interna
sería el simétrico elemental `e_j(ε)`, o sea otra vez un Krawtchouk con parámetro `p`.

**Eso es un asidero real para (1r)**: la brecha deja de ser «el modelo es otro objeto» y pasa
a ser «hay que controlar `η_F`».

## 43. ⚠ Y un test mío que no sirve, registrado

Para medir el lado cuantitativo puse `η ≡ 1`. **Degenerado por construcción**:

```
Σ_F Π_{u∈F∖J₀} ε_u  =  Π_u (1 + ε_u)  =  0    en cuanto UN SOLO ε_u = −1
```

Por eso los 60 hosts dieron ratio `0,000000` y la correlación salió `nan`. El test no
discrimina nada. (Y de paso: `max_j |K_j(p)|/C(M,j) = 1` siempre, porque `j = 0` da `K = C`.)

⟹ **medir el lado cuantitativo de (1r) pide el `η_F` real**, que vive en `sigma_celda.jl` y
no es un toy. No está hecho.

## 44. Estado de (1r)

```
la estructura       ★ el signo factoriza PUNTUALMENTE como prod de signos fijos por
                    vertice  --  VERIFICADO, 0 fallas, y es consecuencia directa de TD-F'
el parametro        p = #{u fuera de J0 : |N(u) cap J'| impar}   -- bien definido por host
lo que falta        controlar eta_F: si dependiera solo de |F| saldria un Krawtchouk en p
                    y (1r) cerraria. No depende solo de |F|.
mi test             ⚠ mal diseñado (eta = 1 lo vuelve identicamente 0). No se lee.
```

⟹ (1r) pasa de «brecha conceptual» a «una pregunta concreta sobre `η_F`». Sigue **abierta**.
