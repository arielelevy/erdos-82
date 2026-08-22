# ⚠⚠ La escalera modular, leída: su primer peldaño es un abierto de ~30 años — y la ruta por particiones está muerta por `K_n`

> **Qué es esto.** El paso (1) que la propia nota de la escalera dejaba primero: *«LEER la
> literatura antes de trabajar»*. Hecho, y el resultado degrada mi propia propuesta de hace
> dos horas. Vale la pena que quede escrito con el mismo cuidado que si fuera un hallazgo
> positivo, porque **es la regla del repo funcionando**: leer costó una hora y evitó
> semanas.
>
> Etiquetas: **el estado de CKR: citado textual de un survey / la brecha
> congruente-vs-divisible: Medida, exacta, `n ≤ 20` / el argumento de `K_n`: Probado, tres
> líneas / lo que sobrevive: una REDUCCIÓN, y hay que decirla como tal.**

---

## 1. El hecho duro

La pregunta de **Caro–Krasikov–Roditty** —*¿existe `c(q)` tal que todo grafo admite una
partición de vértices en `c(q)` clases, cada una induciendo un subgrafo con todos los grados
divisibles por `q`?*— está, textual de un survey del área:

> **«This deterministic problem is very much open.»**

Y el estado por `q`:

```
q = 2, grados PARES    M_2 >= n/2               Gallai. Elemental, 1963.
q = 2, grados IMPARES  linear                   Ferber-Krivelevich (resolvio un problema de Alon)
q >= 3                 ABIERTO                  ni la particion ni la version de un solo bloque
```

Lo que sí está probado a `q ≥ 3` es de otro objeto: **Scott, *On graph decompositions modulo
k*** da una **edge-partition** en `5k²log k` clases con todos los grados `≡ 1 mod k` —
partición de **aristas**, no de vértices, así que no da `M_q`. Su Lema 2 sí es del género
correcto (*si `e(S) > |S|k log k` hay un subgrafo no vacío con grados divisibles por `k`*),
pero es sobre **subgrafos**, no **inducidos**, y sale de la maquinaria de suma-cero
(van Emde Boas–Kruyswijk, Meshulam) sobre `Z_k^{|S|}`.

⟹ **el primer peldaño de la escalera, `2 → 4`, pide `M_4 = Ω(n)`, que es una versión de un
problema abierto desde los 90.** No es una idea fresca.

## 2. La única rendija que quedaba, medida — y no alcanza

Nuestro `M_q` pide grados **congruentes entre sí** (uno **elige** el residuo `r`); CKR pide
`r = 0`. Formalmente `M_q = max_r M_q^{(r)} ≥ M_q^{(0)}`, con `q` veces más libertad. Si la
brecha fuera grande, la escalera **no** heredaría el abierto. Medido exacto por CP-SAT,
criterios (D-1)…(D-5) prefijados:

```
host        brecha M_q / M_q^{(0)}     comentario
gnp             1,00 - 1,11            elegir r no compra casi nada
aks             1,00 - 1,11            idem
umbral          1,00 - 1,11            idem
estrella+       1,75 - 1,90            ⚠ pero es una estrella con matching: alpha enorme,
                                          lejisimos de la clase Ramsey
mediana global 1,11 · <= 1,15 en 19/32 celdas · el max se alcanza en r = 0 en 8/32
```

⟹ **en los hosts que importan la libertad de elegir el residuo es de segundo orden.** El
`1,9` aparece exactamente donde los grados son muy desparejos, que es un régimen que la
hipótesis Ramsey excluye. **La escalera hereda el abierto de CKR.**

## 3. ★ Y la ruta por PARTICIONES está muerta, por `K_n`

Aunque CKR se resolviera afirmativamente, el palomar que uno querría usar —*partición en
`c(q)` clases ⟹ `M_q ≥ n/c(q)`*— **no puede dar #82**, y se ve en tres líneas:

> En `K_n`, una clase de tamaño `t` induce `K_t`, de grados `t−1`, así que hace falta
> `t ≡ 1 (mod q)`. Si la partición tiene `c` clases, sumando: `n ≡ c (mod q)`. Como `n` es
> arbitrario y `c ≤ c(q)`, hace falta `c(q) ≥ q`.

⟹ `M_q ≥ n/c(q)` con `c(q) ≥ q` da, a `q ≈ n`, **`F ≥ 1`**: vacío. Y en el lenguaje de la
escalera, `c(q) = q^{log₂C}` con `c(q) ≥ q` es **`C ≥ 2`** — exactamente el palomar trivial,
que es el umbral que había que batir.

★ **La lección técnica**: cualquier ataque modular tiene que trabajar con `M_q`
**directamente**, no vía particiones. El palomar sobre particiones pierde precisamente el
factor que hace falta. *(Y `K_n` muestra que la pérdida es real, no un artefacto: ahí
`M_q = n` mientras la cota por partición da `1`.)*

## 4. Lo que SOBREVIVE, y hay que decirlo como lo que es

No es una ruta abierta: es una **reducción**, y como tal vale.

> **Reducción.** Si existe `C < 2` tal que todo grafo cumple `M_{2q}(G) ≥ M_q(G)/C` para todo
> `q` diádico, entonces `f(n) ≥ n^{1−log₂C}/2`, o sea #82 con cota **polinomial**.
> Y la cota superior conocida `f = O(√n)` **fuerza `C ≥ √2`**, de modo que la ruta vive en
> `√2 ≤ C < 2`, con el borde izquierdo dando exactamente `f = Θ(√n)`.

Lo que aporta, y no encontré escrito en ningún lado:

1. **Conecta #82 con la línea de Caro–Krasikov–Roditty / Scott / Ferber–Krivelevich**, que es
   una literatura distinta de la de Ramsey por la que todo el mundo entra al problema.
2. **Cuantifica qué haría falta**: no `M_q = Ω(n)` para todo `q` —que es lo que esa línea
   pregunta— sino sólo **cociente acotado por `2`**, o sea *batir al palomar por poco*.
3. Y **`C = 2` es exactamente el palomar**, así que el enunciado tiene una lectura limpia:
   ¿se puede elegir la clase de congruencia mejor que al azar, aunque sea marginalmente?

⟹ va al §12 del paper como problema abierto con su reducción, **no** como frente de trabajo.

## 5. El balance, sin maquillaje

```
lo que pensaba a las 20:00   «un frente nuevo para (I), simple, con caso base probado»
lo que es a las 22:00        una reduccion limpia a un abierto de 30 anos, mas la
                             observacion de que la ruta por particiones esta muerta
```

La coordenada modular **sigue siendo la mejor que tenemos para `(I)`** —caso base probado,
no capeada por Ramsey, motor de composición ya escrito— pero su peldaño de entrada es un
problema que la comunidad no movió en tres décadas. Eso no la descarta; la reclasifica: **no
es trabajo de una semana.**

⚠ Y la regla que funcionó: leer **antes** de invertir. La nota de las 20:00 ponía «LEER» como
paso (1) y esto es lo que devolvió.

## 6. Código

```
codigo/escalera_modular.py                    la escalera y sus cocientes
codigo/escalera_congruente_vs_divisible.py    (D-1)..(D-5): la brecha M_q vs M_q^{(0)}
```

## 7. Fuentes

- A. Gallai, la partición en dos con grados pares (⟹ `M_2 ≥ n/2`).
- A. Ferber, M. Krivelevich, *Every graph contains a linearly sized induced subgraph with all
  degrees odd*.
- Y. Caro, I. Krasikov, Y. Roditty — la pregunta de partición, **abierta para `q ≥ 3`**.
- A. D. Scott, *On graph decompositions modulo k* — edge-partition en `5k²log k`; su Lema 2 y
  la maquinaria de suma-cero (van Emde Boas–Kruyswijk; Meshulam).
