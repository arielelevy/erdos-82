# GATE 2 del unificado — la DEUDA que quedó abierta (5 bloqueantes cerrados, 17 graves + 25 menores PENDIENTES)

> **Qué es esto.** El segundo gate (dos lentes: referee hostil sobre lo reescrito, auditor de
> etiquetas contra el corpus) dio **RECHAZAR**. Los **5 bloqueantes están cerrados** en el
> commit `17f3794`. Esto registra **todo lo demás**, para que no se pierda: es la lista de
> trabajo del manuscrito, y **ninguna de estas líneas se puede dar por hecha sin tocarla**.
>
> ⚠ Regla que aplica acá: el gate anterior encontró 6 bloqueantes y éste 5 — sobre un texto
> escrito con las lecciones del anterior encima. No hay razón para creer que los graves de
> abajo sean cosméticos.

---

## 0. Cerrado ya (commit `17f3794`) — no volver a tocarlo

```
B1+B2  §8: la hipotesis |B_uw| <= 1/2 es FALSA (la viola hasta G(m,1/2), y el testigo del
       propio cor:C0). Reemplazada por (B^2)_uu <= cm y ||B||_F^2 <= cm^2.
       Y la prueba de lem:E2 era la de la version REFUTADA => Frobenius + Chebyshev.
B3     faltaba la AUTOCITA arXiv:2608.08169, y el claim «no barrera publicada previa»
       estaba sin acotar.
B4     fig_bound fechaba Erdos-Szekeres en 1947 (es 1935) => «77 anos» eran 89.
B5     cor:C0 vale para C > C_0, no C >= C_0.
★      thm:m4false resistio; sus tres retoques ya aplicados y lo mejoran (Theta en vez de
       Omega, y sin dependencia del Remark que no es teorema).
```

## 1. GRAVES pendientes — de mayor a menor daño

```
[G-1]  abstract + intro item 8: «Both facts are certified at finite order by exact
       infeasibility». Solo UNO lo esta (el rincon G_2, rem:certC). El testigo de
       thm:m4false es G_1 = G(m,1-h), otro grafo, y NO tiene certificado CP-SAT en el
       repo: su pertenencia es primer momento asintotico. La propia Tabla 1 lo dice bien
       => el abstract se contradice con la tabla.
       ARREGLO: «The second is certified at finite order ...; the first is asymptotic.»

[G-2]  rem:certC: los certificados certifican pertenencia a un cap ~2x el hom VERDADERO
       del host, asi que no dicen nada sobre la UBICACION de C_0. Medido por el referee
       (CP-SAT OPTIMAL): a C=4,546, m=128 el host tiene omega=9, alpha=14, o sea
       hom/log2m = 2,00 -- es 2-Ramsey con kappa > kappa*. Leida como evidencia finita,
       la tabla probaria el corolario a C=2, que el corolario dice imposible.
       Causa: la inversion de primer momento ignora el termino -2 log_b log_b m.
       ARREGLO: agregar columna con el hom MEDIDO, y decir que a estos ordenes la
       pertenencia es holgada por ~2x, asi que las filas certifican EXISTENCIA de un host
       en clase por encima de kappa*, NO el valor de C_0.

[G-3]  lem:corner solo prueba h(C-eps), y cuatro lugares aguas abajo (abstract x2, intro
       item 8, «One cap, two features», fig_cap) escriben la version SIN eps.
       ARREGLO: o subir el lema a h(C) con la asintotica de segundo orden de omega
       (ya citada: Mat, BE), que son dos lineas, o escribir 2^{1-2/(C-eps)}-1 en los cuatro.

[G-4]  §7, el parrafo de mediciones despues de thm:m4false: la columna «predicted» usa
       SOLO el termino lider binom(m,4) eps^12/m^2, tirando el 3eps^4/m que el teorema
       deriva cinco lineas antes. Resultado: parece un fallo de factor 2 donde la propia
       formula acierta al 2-6 %. Valores con dos terminos: 8,2 / 25,6 / 88,6 y
       33,7 / 122,6 / 465,9.
       ARREGLO: usar la formula de dos terminos y decir que el lider domina recien en
       m >> eps^{-8}.

[G-5]  §12, tabla del clasificador, fila «C-Ramsey de densidad o(1)»: inversion de
       cuantificador. El o(1) es en m; lo que lem:corner da es Theta(1/C), CONSTANTE en m.
       Para C fijo la respuesta es NO (ES fuerza q = Omega(1/(C log C))).
       ARREGLO: «unchanged for fixed C; lo que lem:corner agrega es que el piso constante
       es Theta(1/C), o sea degenera cuando C -> infinito».

[G-6]  rem:meta: la clausula de MAXIMALIDAD es falsa. Que no exista barrera con testigo
       bajo F <= K log m no implica que la nuestra sea la mas fuerte posible: una familia
       con F <= log^2 m o F = m^{o(1)} es compatible con #82 y da una hipotesis
       estrictamente mas fuerte que C-Ramsey. Ese intervalo intermedio es justo donde
       viviria una barrera mas filosa.
       ARREGLO: debilitar a «no witness-based barrier under the hypothesis one actually
       has; whether one under an intermediate hypothesis is possible we do not know», y
       senalarlo como el fortalecimiento natural de prob:fdens.

[G-7]  §11, el parrafo del 0,5224: el enunciado condicional NUNCA SE DICE, el numero no
       tiene etiqueta de estado y no aparece en la Tabla 1 -- contra la regla que el propio
       §1 enuncia. Y dos deslices aritmeticos: Delta = 0,0032 (no 0,0031) y la ventana es
       0,81 % (no 0,79 %) si se usa B = 3,8; el 0,79 % sale de B = 3,7992.
       ARREGLO: enunciar la hipotesis condicional en una frase con su etiqueta, o sacar el
       numeral y dejar lo cualitativo. Y elegir UN valor de B y ser consistente.

[G-8]  §11 «We walked that route»: «verified numerically across the relevant range»
       sobreestima. La vara esta verificada 5/5 en k = 3..7 sobre dos hosts CON el control
       adversarial superandola en k=4,5,6, y el lado k -> infinito es un MODELO (DFT) con
       discrepancia declarada, legible en k = 12..24 y sobre el host puro.
       ARREGLO: «verified numerically at small orders and, in a model computation, over a
       further range».

[G-9]  «The thesis» (§1): «the level-3 machinery the contraction needs» afirma NECESIDAD.
       El corpus dice lo contrario (PLAN §2: (M4-j3) era UN intento, no el unico).
       El cierre de §7 lo dice bien; el parrafo de la tesis no.
       ARREGLO: «one level-3 route to the joint anticoncentration the contraction needs».

[G-10] abstract + intro item 4 + «The thesis»: «a family containing all known extremal
       constructions». Solo AKS esta verificado; de Dyson-McKay el paper dice «of the same
       genre» sin chequear L fijo, [p0, 1-p0] ni espacio de tipos independiente de n.
       ⚠ Y este mismo over-claim ya fue corregido una vez (correspondencia_DM_2026-08).
       ARREGLO: «a family that contains the model of [AKS]; the model of [DM] is of the
       same genre, though we do not verify ...».

[G-11] caption de tab:tensor: «established by CP-SAT infeasibility ... infeasibility is the
       only admissible certificate», pero 3 de las 9 filas se certificaron por OPTIMAL
       (los dos B_adv y j3_m128_d9).
       ARREGLO: «six rows by infeasibility, three by an OPTIMAL value for omega and alpha
       (equally admissible; a mere witness is not)».

[G-12] rem:twohosts: «G_1 has kappa = 0,023-0,054 at m = 1024» -- el 0,054 es de m = 256.
       A m=1024 son 0,0276 / 0,0253 / 0,0228.

[G-13] §5: «within this paper the near-twin band at j=2 is reduced to a spectral hypothesis
       on the uncentred sign matrix» -- esa reduccion NO ESTA en el paper (grep: unica
       aparicion). Vive solo en el corpus.
       ARREGLO: «elsewhere we reduce ...» o borrar la clausula.

[G-14] §5: el enunciado atribuido a Bukh-Sudakov Lemma 2.2. El referee VERIFICO la fuente y
       la parafrasis es correcta, pero el auditor marca que lo unico transcrito en el repo
       es KSSS Def 4.3 + Lema 4.4, que es de GRADOS, no de casi-gemelos.
       ⟹ hay que decidir con la fuente en la mano cual de los dos se cita, y no derivar el
       conteo O(m^{6/5}) del enunciado equivocado.
       ⚠ Ademas el referee marca dos dependencias en C escondidas: la fraccion «lineal» es
       8^{-Theta(C log C)} y la banda es c = 1/Theta(C log C), no el y de (LOW-W) -- contra
       la regla del propio rem:quantifier.

[G-15] Tabla 1: faltan prob:fdens (que «The thesis» llama «the question this paper leaves
       behind») y la cota 0,5224 de §11. Y el texto dice «adds three» cuando son CUATRO
       problemas nuevos.

[G-16] Tabla 1: la fila de §8 dice «proved (near-regular)» -- hay que renombrarla a la
       hipotesis real ahora que cambio.

[G-17] fig_bound, render: los tres puntos son indistinguibles en un eje 0-3, asi que el
       caption promete «each step is an improvement» y la figura no muestra ningun escalon.
       La chatura ES el punto, pero el caption tiene que decirlo.
```

## 2. MENORES pendientes

```
[m-1]  abstract: «the level-3 fourth moment is Theta(m^2)» -- YA CORREGIDO al probar Theta.
[m-2]  caption tab:tensor nota †: «alpha = 20 exactly equal to the cap» -- el artefacto solo
       certifica alpha <= 20 (UNSAT a 21); no hay testigo de 20 guardado.
[m-3]  §7 proof of lem:corner: las entradas del quotient 2x2 y sus autovalores difieren por
       un factor 2 (el resultado final, kappa = h - 1/2, es correcto).
[m-4]  rem:twohosts: «G_2 has global density exactly 1/2» es falso por O(1/m): el valor es
       1/2 + (2h-1)/(2(m-1)). Inofensivo (esta dentro de O(m^{-1/4})).
[m-5]  §7: «el punto donde las dos cotas saturan simultaneamente» vale solo para las cotas
       de PRIMER MOMENTO y a orden lider; a los ordenes certificados omega y alpha estan
       lejos entre si y del cap (9 y 14 contra 31,82).
[m-6]  prob:M4: la referencia al umbral O(m^{-1/4}) apunta a §7 y se deriva en §6.
[m-7]  §7 abre con «within O(m^{-1/6})» y cierra con O(m^{-1/4}) sin decir que son objetos
       distintos (parte matricial sola vs (M4-j3)).
[m-8]  §5: «in proving a bound of the form f(n) >= K log n one may assume the host is
       K-Ramsey» mezcla bases (lem:free y la definicion estan en log_2).
[m-9]  rem:quantifier: «yields f(n) >= min(C_0 log2 n, ·) = C_0 log2 n» presupone que el «·»
       es >= C_0 log2 n.
[m-10] §5 puente: «the step exists EXACTLY WHEN the induced degrees of a random selection
       fail to spread out» no es equivalencia (prob:P pide ALGUN inducido, y una seleccion
       estructurada podria servir donde la aleatoria no).
[m-11] colision de notacion: C_0 es la constante de balanceo en lem:sel y el umbral 4,546
       en §7. Renombrar una.
[m-12] rem:certC: «23 % y 44 %» mezcla ordenes (23 % es m=128 C=6; 44 % es m=256 C=8). A
       orden fijo son 23/41 (m=128) o 26/44 (m=256).
[m-13] Tabla 1, fila prop:matricial: falta la normalizacion /m^5 y el «=» deberia ser «≈».
[m-14] prob:rank: gramatica rota («the extremal graphs ... is an induced subgraph»);
       alpha del simplectico es sqrt(m+1)-1, no sqrt(m) exacto; y la dicotomia
       log2m+O(1) vs 2log2m-O(1) no es exhaustiva (1,5 log2 m responde que si y no cae en
       ninguna rama).
[m-15] prop:firstorder(b): clausula MEDIDA dentro del enunciado de una Proposicion que la
       Tabla 1 etiqueta «proved». Sacarla a un Remark.
[m-16] §10.4: dos valores «certificados» de F a m=28 en parrafos contiguos (14 y 13) sin
       decir que son datasets distintos.
[m-17] §12, clasificador: cubre seis de las ocho ramas; faltan G (y adaptativo) y H
       (escalado de (B)), y CLAUDE.md dice que las ocho se conservan.
[m-18] §1 intro: «improved only in the constant factor (to (1/2+eps) log2 n, by CGMS)»
       omite GNNW, que §11 y fig_bound presentan como el record vigente.
[m-19] figuras_nuevas.py hardcodea KAPPA = 0,2372 en vez de sqrt(0,9)/4 = 0,2371708, asi
       que su stdout imprime C_0 = 4,5468 contra el 4,546 del manuscrito.
[m-20] §9 item 5: «alpha >= m 2^{-r/2}» deberia ser Omega(...); y no se dice el C del host
       de orden 128 que se exhibe.
```

## 3. Lo que el gate verificó y está BIEN (no volver a mirarlo)

- **`thm:m4false`** reproducido número por número por el referee; su conclusión es correcta.
- **`lem:identify`** correcto en las dos direcciones y en las dos cláusulas «in particular».
- **La aritmética de `C₀`** y toda la columna del cap (`31,82 / 36,37 / 42 / 48 / 56 / 64`).
- **`rem:direction`**: la divergencia `2,137 → 8,14` reproducida.
- **`prob:fdens`**: Caro–Wei y la invariancia por complemento, correctas.
- **§10 entero, reproducido**: retención, la fila `(⌈3m/4⌉−1)/m`, Simpson de R5, la banda,
  el endgame, y el cuantificador de `r*` corregido en los tres lugares.
- **`tab:tensor`**: nueve filas, `advb` ausente como correspondía, los 27 números al último
  decimal contra `dualidad_tensor.json`.
- **Retiradas ausentes**: «las dos obstrucciones son una», `log^{1/4}`, «`j=2` gratis», los
  dos umbrales — `0 hits` las cuatro.
- **`lem:window`/`lem:windowlower`**: el «paso 1» refutado el 21/08 **no** se coló.
- **PDF renderizado**: sin escapes comidos.

---

# ✅ CERRADO POR COMPLETO (22/08 noche)

Los **5 bloqueantes**, los **17 graves** y los **25 menores** están cerrados. El manuscrito
queda en 31 pp, 0 errores, 0 overfulls, 0 refs indefinidas, PDF renderizado verificado.
Falta el **tercer gate** sobre el texto resultante y el resumen para Ariel.
