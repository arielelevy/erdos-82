# PLAN — el paper unificado A + B + R1: «Second-order obstructions for regular induced subgraphs»

> **Decisión de Ariel (21/08, reafirmada 22/08): NO publicar papers intermedios. Un paper
> potente, unificando A con B y R1, aunque lleve tiempo.** Este documento reemplaza a
> `PLAN_unificado_2026-08-21.md`, cuyo §5 apostaba al lema ventana — apuesta que se cayó el
> mismo día (`documentos/L22ventana_paso1_2026-08-21.md`).
>
> ⚠ **Y reemplaza su §3bis**, que ponía la arquitectura de R1 en «CAPA 3 — NO ENTRA». R1
> entra. Lo que cambió para que pueda entrar: **el cuantificador en `C` está resuelto**
> (`documentos/R1_cap_en_C_2026-08-21.md`), así que el marco `C`-Ramsey ya no entra con una
> advertencia sino con un teorema.

---

## 1. El hilo argumental — una sola historia, tres entradas

```
(1) el problema pide manufacturar coincidencias EXACTAS de grado ⟹ la variable de progreso
    natural es el SPREAD (no el ratio: satura y no compone)                        [de A]
(2) TEOREMA: paso de contracción uniforme de pendiente p>1 + endgame polinomial
    ⟹ f(n) >= n^{(1-1/p)γ}. Y con la forma DÉBIL del endgame ya se sigue la conjetura
    ⟹ el problema queda LOCALIZADO en dos enunciados de la coordenada spread    [de A]
(3) NINGÚN método de primer orden entrega el paso (azar, afín-en-grado, banda por rango):
    probado, con la identidad del tilt y su medición ⟹ el contenido es CUADRÁTICO  [de A]
(4) los mecanismos de SEGUNDO orden sí lo entregan, con pendiente 2, en la familia de todas
    las construcciones extremales conocidas ⟹ allí la conjetura vale con cota POLINOMIAL
    (módulo dos lemas de enumeración en ventana)                                   [de A]
(5) ¿y en el caso general? La hipótesis Ramsey es GRATIS (F >= max(ω,α)), y en ese marco el
    objeto de segundo orden es ANTI-CONCENTRACIÓN CONJUNTA de w grados. Y es EL MISMO objeto
    desde las tres entradas: los arcos de Fourier de orden w = las clases de patrón de
    orden w = el nivel j del tensor.                                           [de R1]
(6) esa jerarquía es UN objeto de dos parámetros, M(j,p) = Σ T_j^p, SIMÉTRICO en (j,p)
    ⟹ subir el momento y subir el nivel son la misma escalera: ningún momento más alto
    esquiva la jerarquía, la recorre                                            [de B]
(7) j=1 es Turán, j=2 sale gratis (los gemelos son una equivalencia), y j=3 es el primer
    caso genuinamente abierto. Ahí probamos DOS OBSTRUCCIONES, y son las dos únicas fuentes
    naturales de palanca:
      (a) ESPECTRAL/2º MOMENTO: ΣT₃⁴ = matricial + D, y el 100,0 % de la inflación
          adversarial vive en D, al que el 2º momento es CIEGO (medido, con dientes)  [B]
      (b) EL PINNING DE DENSIDAD de la hipótesis Ramsey: κ_max(C) = 2^{-2/C} - 1/2
          EXACTO ⟹ se vacía en C₀ = 4,546, y #82 necesita C → ∞               [NUEVO 21/08]
(8) ⟹ la dificultad tiene nombre, nivel, y las dos palancas disponibles tienen cota
    demostrada. Y el camino que NO está capeado queda señalado: estabilidad a j=3.
```

**El paper cuenta una sola historia**: *el problema se reduce a una contracción; la
contracción exige segundo orden; el segundo orden funciona en los extremales conocidos; y en
el caso general el objeto es una anti-concentración conjunta a nivel `j=3` cuyas dos palancas
naturales —el espectro y el pinning de densidad de Ramsey— están **ambas** acotadas, con
certificado y con número.*

⟹ **§7(b) es la pieza que cierra la simetría del argumento** y es nueva. Sin ella el paper
dice «el 2º momento no ve el objeto»; con ella dice «y la otra palanca tampoco, y acá está el
`C₀`». Eso es lo que lo vuelve un teorema de obstrucción y no una colección de negativos.

## 2. Qué entra, con su etiqueta

```
§1  Intro: el problema, el arte, la coordenada spread, y el mapa de las dos obstrucciones
§2  La reducción         Thm bifase · Cor localización débil · Thm techo condicional
                         [PROBADO — de A, gateado dos veces]
§3  Primer orden no basta Prop (azar/afín) · Rem (banda por rango) · defensa vs AKS 1.2
                         [PROBADO — de A]
§4  Segundo orden        Thm banda de tipos (pendiente 2) · Lem SEL · Prop borrado atómico
                         · Thm tipos F >= m^{2/5-o(1)}
                         [PROBADO / condicional a los dos lemas ventana — de A]
§5  El marco C-Ramsey    la dicotomía gratis, el cuantificador dicho bien, y la
                         identificación arcos = clases de patrón = nivel del tensor
                         [PROBADO (la dicotomía) + PROBADO (la identificación, álgebra
                          exacta en el máximo) — de R1]
§6  ★ Obstrucción I      dualidad de momentos M(j,p)=M(p,j) · descomposición
    (el espectro)        ΣT₃⁴ = matricial + D · Schur nivel 2 · (M4-j3) <== Σf_W³ =
                         O(m² polylog) de un lado · EL HECHO MEDIDO: el 2º momento es
                         ciego a los adversariales de j=3 (100,0 % de la inflación en D)
                         [PROBADO (Lemas D, C, S; error 0 en int64) + MEDIDO — de B]
§7  ★ Obstrucción II     el pinning de densidad: κ_max(C) = 2^{-2/C} - 1/2 EXACTO
    (el pinning)         (prueba de 2 líneas + grid exhaustivo a error 0,00 %)
                         ⟹ C₀ = -2ln2/ln(κ*+1/2) = 4,546, y #82 pide C → ∞
                         + el CLASIFICADOR: qué ramas de R1 toca y qué ramas no
                         [PROBADO — NUEVO, 21/08]
§8  Deslocalización      Lemas E1/E2 (gratis / sin hipótesis a λ <= m^{3/4})
                         [PROBADO — de B]
§9  Mapa negativo        los entierros con certificado que el gate B no tumbó (B13) +
                         las cuatro familias enterradas de R1_RAMAS
§10 Evidencia certif.    el protocolo + la serie de retención + los hosts con hom
                         certificado por CP-SAT
§11 Discussion           la coordenada como esquema · el protocolo · el puente KSSS
                         (el análogo VECTORIAL de su control puntual)
§12 Open problems        (P) · (Q) · los dos lemas ventana · el balance de clases ·
                         ★ y la ruta viva: estabilidad a j=3 (rama B), libre del cap
```

## 3. ⚠⚠ Las ocho ramas de R1 se CONSERVAN — ninguna se descarta

Decisión explícita de Ariel (22/08): *no descartar las otras ramas de R1, que son alternativas
y están listadas*. Fuente: `documentos/R1_RAMAS_2026-08-17.md`. El cap en `C` de §7 es un
**clasificador**, no un veredicto sobre R1:

```
rama                              ¿la toca el cap en C?     estado para el paper
A (B) directo vía switchings      NO en su núcleo           viva. §12 (es #82: todo o nada)
                                  (sí el lema de no-local.
                                   vía p >= 1/hom)          ⟹ chequear contra la rama E
★ B estabilidad/containers j=3    NO — libre                ★ LA RUTA VIVA. §12 destacada.
                                                            Sin entierro, con precedente
                                                            (Lemas 9/10), y produce teorema
                                                            aunque #82 no cierre
C Motzkin-Straus regularizado     NO                        viva; instrumento roto, retomable
D B_spec / deslocalización top-r  SÍ — es su única palanca   ⛔ capeada en C₀=4,546 ⟹ ENTRA
                                  macroscópica              como §7, o sea como RESULTADO
E ¿C-Ramsey de densidad o(1)?     es una pregunta de dens.   RE-ENCUADRADA por §7 ⟹ §12
F Frieze-Kannan                   sospechosa (da densidad,   sin examinar. §12, y el examen
                                  no vector de grados)       es leer, no computar
G y adaptativo                    NO                         viva, techo bajo propio. §12
H escalado de (B) a más doblajes  NO                         cómputo puro. VM, no paper
```

★ Y el hallazgo que junta las puntas: **el `j=3` de la rama B es el mismo `j=3` de
`R1_dualidad_tensor`**. El frente estructural (desde la ausencia) y el frente tensorial (desde
el conteo) son **el mismo frente**. Eso es material de §5, y es lo que hace que R1 entre como
marco y no como apéndice.

## 3bis. ⚠ Y las rutas R2–R6 del brainstorm, revisadas — TRES huecos, dos con la data ya en el repo

Barrido de `documentos/rutas_nuevas_2026-08-16.md` contra `R1_INDICE` §8. Se repite el patrón
del 20/08 (revisar R2–R6 destapó la reducción por retención, viva y fuera del mapa):

```
R2  ¿F super-multiplicativa?  ⚠⚠ EL TEST DECISIVO NUNCA SE CORRIÓ. Lo medido (R1_r2r3.jl:
    F(G) >= α F(G'), |G'| >= c|G|   F(G)/F(mitad) = 1,25-2,20, media 1,5, consistente con
    ⟹ f(n) >= n^{log α/log(1/c)}    2^{2/3} = 1,587) es en hosts SANOS, y el propio índice lo
    -- POLINOMIAL desde una         marca CIRCULAR. Falta medirlo en los MINIMIZADORES
    ganancia constante              CERTIFICADOS, que es donde puede dar ~1. La data (grilla
                                    108/108 con F exacto) YA ESTÁ en el repo.
                                    ★ Y no está capeada: el certificado es una composición,
                                    no un ω/α final. Verifiqué la aritmética y cierra —
                                    con el piso de Ramsey en el paso base da todavía más.
                                    ⚠ OBSERVACIÓN NUEVA: R2 es EL MISMO esquema de composición
                                    que el Teorema 2.2 del paper A, en la coordenada F en vez
                                    de spread. El repo fue a spread porque F es entera con
                                    mesetas y no compone (regla 8 del README). ⟹ R2 no es una
                                    ruta nueva: es paper A en la coordenada que ya se descartó,
                                    y por eso lo más probable es que α > 1 uniforme sea FALSO.
                                    El contraejemplo es el resultado, y dice cuánto se pierde
                                    por ronda -- un número que el repo no tiene.
R3  Motzkin-Straus regularizado ⚠ abandonada por FALLA DE INSTRUMENTO, no por matemática: el
                                control de verdad falla (en c=0 el soporte debería ser un
                                clique y da grados 6-7 ⟹ el replicador no converge). Nadie la
                                retomó. Es la única rama que evade el Teorema 5.1 del repo, y
                                su existencia es GRATIS (el máximo se alcanza). Retomable.
R4  k-swaps                     C4 pasó y está EN LA BANDA (k=3, 100 % a m=256, y=17);
                                C3 corrió el 11/08 y FALLÓ (τ = O(1), hueco log m).
                                ⚠ la enumeración completa topa en k=4 ⟹ falta instrumento.
R5  frontera h*(m)              ⚠⚠ «datos ya disponibles, SIN LEER» -- textual del índice, y
                                sigue sin leer. Es la grilla (m,h) certificada 108/108 leída
                                como FRONTERA: ¿dónde cae F de Θ(m) a la escala de Ramsey?
                                Da la forma F >= φ(spread), que es la del Lema A2 -- o sea
                                alimenta DIRECTO la coordenada del paper A. Costo: leer un
                                JSON que ya está commiteado.
R6                              enterradas con certificado, no se reabren.
```

⟹ **R5 es el que hay que hacer primero de los tres**: cuesta leer un JSON, y lo que produce
—el mapa cuantitativo de `F` contra el spread— alimenta la coordenada del paper unificado, o
sea entra al §2/§4 en vez de quedar como rama suelta. **R2 segundo**, porque su valor esperado
real es el negativo (cuánto se pierde por ronda), y para eso hay que correr CP-SAT sobre los
minimizadores. **R3 tercero**, que es rehacer un instrumento.

## 4. Qué queda AFUERA, y por qué

```
el lema ventana como       su «paso 1» es falso (k²w² = kL², no L²). El paso 1 CORREGIDO
contribución estelar       llega al Lema 4.6, no al 4.5 ⟹ §4 sigue condicional. Se enuncia
                           en §4 con su estado real y en §12 como abierto. NO es el eje.
B2 (Turán) y (ND-w) tamaño dominados por richness de KSSS §4.1 — se CITAN, no se enuncian
B3 (anidación)             falso como identificación; el arreglo es el preorden vicinal
                           CLÁSICO (threshold graphs) ⟹ no es nuestro
B5 (degeneración)          two-graphs de Seidel; y el <=> sólo vale a y=3
B5' (anti-degeneración)    la aplicación de KSSS 10.1 no cumple sus hipótesis
B10 (casi-gemelos)/B_spec  la cadena tiene condicionales sin cerrar ⟹ no como teorema.
                           ⚠ pero B_spec SÍ entra citada en §6 (la parte matricial la usa)
B11/B12 (techos/ventanas)  enunciados falsos como estaban
A1/A2 (bloques y KSSS)     A1 confunde conteo con existencia; «espacio idéntico» es falso
el paso suave no-graphon   Esquema (dos términos Θ(σ√m) sin acotar)
```

## 5. Orden de trabajo

```
0. ✅ R5 HECHA (22/08, documentos/R5_frontera_2026-08-22.md). La frontera h*(m) es ILEGIBLE
   a m <= 48 (pide m >~ 100 certificado = VM, ítem 5). Lo que salió y ENTRÓ al manuscrito
   (§5.2): la ley F vs spread a m fijo, 6/6 órdenes, rho medio −0,625, p = 0,016, pendiente
   −0,241 vértices de F por unidad de spread. ⚠ Y una salvedad que hay que respetar en la
   intro: el spread EMPATA con h en esta grilla (3/6) ⟹ la elección de coordenada la
   sostiene el argumento estructural (h no existe para un grafo general), NO los
   experimentos. ⚠⚠ Trampa nueva declarada: el pooled da rho = +0,278, signo OPUESTO
   (Simpson vía m).
1. ★ REESCRIBIR la parte matricial de §6: la cadena |Σ'ρ³| <= Σ'ρ² <= σ_max² usa la matriz
   ±1 CRUDA, y el gate la tumbó. ★ Matiz a favor que nadie evaluó: retirado el contraejemplo
   a B_spec global (gate §1a), la cadena podría cerrarse con B_spec CRUDA. LOCAL, es álgebra.
2. degradar el <=> de (M4-j3) a <== en todos los lugares donde está escrito.       LOCAL
3. ★ el enunciado worst-case del cap de §7: hoy el cap p <= 2^{-2/C} es para bloques
   ALEATORIOS (primer momento). El worst-case es Erdős-Szemerédi cuantitativa / biased-
   Ramsey. ⚠ Sólo puede ENSANCHAR la ventana ⟹ empeorar el C₀ ⟹ la conclusión de §7 es
   robusta, pero el enunciado hay que escribirlo con el cuantificador correcto.  LOCAL
4. ★ rama B (estabilidad a j=3): el ataque. Es la ruta viva y la que da §12 con dientes.
5. VM: hom certificados de los hosts que §6, §7 y §10 citan (2com/4com/mult2 a m >= 1024);
   re-medir las filas 2com de R1_deloc con el host CORREGIDO y el cap FUERTE; el pipeline
   en banda real; la ventana de densidad a m=256 UNSAT; presupuesto >= 2 pasos/arista del
   halving a m=32..44 (ahora para explicar el m=40 = 31/40, no para decidir r*)
6. LaTeX unificado -> gate final multi-agente -> resumen a Ariel -> decisión de envío
```

## 6. La apuesta, dicha de nuevo

La apuesta ya **no** es un lema que puede salir o no. Es que **§6 + §7 juntas son un teorema
de obstrucción de dos caras** —el espectro es ciego, el pinning se vacía con número— sobre un
problema donde el estado del arte es una cota de Ramsey de 1947. Eso no depende de que salga
nada más: está probado y medido hoy. Lo que puede agrandarlo es la rama B.

⚠ **Y el riesgo, dicho**: un paper cuyo núcleo es «acá está por qué es difícil» necesita que
la parte positiva (§2–§4) sea sólida y bien puesta, porque es lo que lo separa de un survey.
§2 y §3 están PROBADOS y gateados dos veces; §4 es condicional y hay que enunciarlo así.
