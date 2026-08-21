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
    caso genuinamente abierto. Ahí probamos la obstrucción, y ★★ resulta ser UNA SOLA vista
    dos veces, con un parámetro (C) que la gobierna:
      (a) ESPECTRAL/MATRICIAL: ΣT₃⁴ = matricial + D, el 100,0 % de la inflación adversarial
          vive en D, y el 2º momento es CIEGO a D (medido, con dientes).           [B]
          ★ Y la parte matricial tiene FORMA CERRADA (22/08):
            matricial/m⁵ = 3 + 18mu + 6m·mu³,  mu = (1-2q)²
            ⟹ es O(m⁵) SI Y SOLO SI |1-2q| = O(m^{-1/6}).  El baseline 3 que la nota
            reportaba como número empírico queda DERIVADO.                [NUEVO 22/08]
      (b) EL PINNING DE DENSIDAD de la hipótesis Ramsey: la clase ADMITE |1-2q| hasta
          2^{1-2/C} - 1, una CONSTANTE que CRECE con C; y kappa_max(C) >= 2^{-2/C} - 1/2
          ⟹ la deslocalización se vacía en C₀ = 4,546. [NUEVO 21/08]
          ★ y CERTIFICADO a m finito (22/08): el rincón anti-comunidad tiene hom <= C log2 m
            por CP-SAT UNSAT en las DOS direcciones a m = 128 y 256, con kappa_1 medido por
            encima del umbral de escape -- 6/6 filas. R1_cap_worstcase_2026-08-22.md
          ⚠ el enunciado es de ACHIEVABILITY («existe»), no de restricción («todo»): la
            dirección de restricción pide Erdős-Szemerédi y NO hace falta acá.
      ★★ (a) y (b) SE ENCUENTRAN: (a) pide |1-2q| = O(m^{-1/6}) -> 0 y (b) sólo ofrece una
      constante ⟹ igualando, la cadena matricial entrega O(m⁵) SOLO en C ↓ 2, el mismo punto
      donde la ventana de (b) colapsa al punto 1/2. Y #82 pide C → infinito.
(8) ⟹ NO son dos obstrucciones paralelas: la maquinaria de 2º momento funciona exactamente
    donde el pinning de densidad de Ramsey es apretado, y ese pinning se afloja monótonamente
    con C hasta desaparecer. §7 es LA RAZÓN CUANTITATIVA de por qué §6 se degrada.
    Y el camino que NO está capeado queda señalado: estabilidad a j=3 (rama B).
```

**El paper cuenta una sola historia**: *el problema se reduce a una contracción; la
contracción exige segundo orden; el segundo orden funciona en los extremales conocidos; y en
el caso general el objeto es una anti-concentración conjunta a nivel `j=3` que la maquinaria
espectral no ve — y la razón cuantitativa de por qué no la ve es que esa maquinaria necesita
la densidad clavada en `½`, mientras la hipótesis Ramsey sólo la clava en una ventana que se
ensancha con `C` hasta desaparecer.*

⟹ **la pieza nueva, y la que vuelve esto un teorema y no una colección de negativos, es que
las dos mitades se cierran una sobre la otra con un parámetro**: `§6` pide
`|1−2q| = O(m^{−1/6})`, `§7` sólo ofrece `2^{1−2/C} − 1`, e igualando sale `C ↓ 2`. Antes había
dos negativos sueltos («el 2º momento no ve el objeto» y «las constantes degradan con `C`»);
ahora hay **un** enunciado con un umbral, y #82 vive del otro lado.

## 2. Qué entra, con su etiqueta

```
§1  Intro: el problema, el arte, la coordenada spread, y el mapa de la obstrucción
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
§6  ★ La obstrucción     dualidad de momentos M(j,p)=M(p,j) · descomposición
    (el espectro)        ΣT₃⁴ = matricial + D · Schur nivel 2 · la parte matricial en
                         FORMA CERRADA (3 + 18mu + 6m mu^3) · (M4-j3) <== Σf_W³ =
                         O(m² polylog) de un lado · EL HECHO MEDIDO: el 2º momento es
                         ciego a los adversariales de j=3 (100,0 % de la inflación en D)
                         [PROBADO (Lemas D, C, S; error 0 en int64) + MEDIDO — de B]
§7  ★ La MISMA, vía C    el pinning de densidad: κ_max(C) >= 2^{-2/C} - 1/2, alcanzado en el
    (el pinning)         rincón anti-comunidad (primer momento, 3 líneas + grid exhaustivo)
                         ⟹ C₀ = -2ln2/ln(κ*+1/2) = 4,546, y #82 pide C → ∞
                         + el CERTIFICADO a m finito (CP-SAT UNSAT en las dos direcciones,
                           m = 128 y 256, kappa_1 > kappa*, 6/6)
                         + el CLASIFICADOR: qué ramas de R1 toca y qué ramas no
                         [PROBADO — NUEVO, 21/08; enunciado corregido a achievability 22/08]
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
                         ★ NUEVO: la ventana de densidad WORST-CASE de la clase C-Ramsey
                           (la tierra de nadie 2 < C < 4,55; pide sacarle el log(1/q) a
                           Erdős-Szemerédi) · y (RANK-R)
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
1. ✅ HECHO (22/08, documentos/R1_matricial_cruda_2026-08-22.md). La cadena en CRUDO es
   válida (|rho|<=1 y ||M||_F^2 = m^2, exactos). El matiz «a favor» del gate es FALSO:
   B_spec cruda FALLA en clase por DENSIDAD sola (sigma_max/m -> |1-2q| a tres cifras, razón
   2,00 al doblar m contra 1,41 de sqrt(m)), sin necesidad de comunidades. Y no es la cota:
   es el OBJETO, con ley cerrada Sum'rho^3/m^2 = mu^3 + 3mu/m verificada a 3,3 % a m=1024.
   De ahí la forma cerrada de la parte matricial y la unión con §7 (ver §1(7) de este plan).
2. HECHO (22/08, documentos/R1_b8_dos_umbrales_2026-08-22.md). Degradado y cerrado con
   grep en 5 documentos + 1 script. Y salio la RAZON en forma cerrada: son DOS UMBRALES de
   densidad -- (M4-j3) pide |1-2q| = O(m^{-1/6}) y el blanco pide O(m^{-1/4}) -- asi que el
   blanco es estrictamente mas fuerte y la ventana entre los dos (que se ENSANCHA con m) es
   el contraejemplo del gate, ahora con formula en vez de con un host. Tercera aparicion del
   mismo umbral por densidad => refuerza que §6 y §7 son UNA obstruccion.
3. ✅ HECHO (22/08, documentos/R1_cap_worstcase_2026-08-22.md), y el resultado NO fue el
   esperado: no hacía falta el worst-case, hacía falta INVERTIR la dirección. «La ventana de
   densidad» son DOS enunciados —achievability (existe un C-Ramsey que llega al borde) y
   restricción (todo C-Ramsey está dentro)— y la brecha entre ellos CRECE como log C (razón
   q_IN/q_ES de 2,13 a 8,15). El repo escribió la restricción y probó la achievability.
   ★ §7 y la unión §6+§7 usan SOLO la achievability ⟹ intactas, y el residuo worst-case SALE
   del camino crítico (el paper ya no depende de ES cuantitativa ni de biased-Ramsey).
   ★★ Y §7 deja de ser asintótica: el rincón está CERTIFICADO a m = 128 y 256 (CP-SAT UNSAT
   en las dos direcciones) con kappa_1 medido por encima de kappa* -- 6/6. Los testigos con
   margen real son C = 6 y C = 8 (23 % y 44 %); a C = 4,546 el margen es 1,7 %, dentro de la
   fluctuación de tamaño finito.
   ⟹ a §12 entra un abierto NUEVO con número: la TIERRA DE NADIE 2 < C < 4,55, donde el
   mecanismo no está ni probado muerto ni probado vivo, y cerrarla pide sacarle el log(1/q)
   a Erdős-Szemerédi. Y a corregir: 3 enunciados del corpus (los 4 restantes, intactos, son
   todos los que el paper usa como conclusión).
4. ★ rama B: ARRANCADA (22/08, documentos/R1_ramaB_rango_2026-08-22.md). El hueco j>=3 es
   el RANGO F2: conteo = C(m,j)/2^r, el adversario colapsa r a ~2log2m - 6, y con ese unico
   parametro se derivan seis mediciones que estaban separadas (0,6-3,5 %). La rama B pasa a
   ser UN ESCALAR: (RANK-R) cuan bajo puede ser rank_F2(A) en un C-Ramsey.
   ✅ LITERATURA LEIDA (R1_ramaB_rango_LITERATURA_2026-08-22.md): el rank-Ramsey publicado
   (arXiv:2405.07337) es rango REAL del COMPLEMENTO con solo omega chico => NO es nuestro
   objeto; y el puente rank->hom esta MUERTO sobre F2 (arXiv:2206.11625 + contraejemplo
   propio) => el palomar de gemelos es vacio.
   ✅ Y EL TEST DECISIVO, CORRIDO (R1_simplectico_2026-08-22.md): el simplectico tiene rango
   F2 minimo y esta EN CLASE a m=64 y 256 (hom 8 y 16, CP-SAT OPTIMO), pero su alpha = sqrt(m)
   es teorema y cruza el cap en m=1024 => el CRUCE cae en m~512 y TODOS los datos de j=3 del
   repo (m<=256) viven debajo => no pueden distinguir los dos modelos. Queda una PREDICCION
   falsable para la VM: a m=1024 un grafo en clase no deberia alcanzar rank_F2 = 10.
   ⚠ Y §6 tiene que dejar de citar advb_j3_m256: esta FUERA de clase (testigo verificado).
5. VM: hom certificados de los hosts que §6, §7 y §10 citan (2com/4com/mult2 a m >= 1024);
   re-medir las filas 2com de R1_deloc con el host CORREGIDO y el cap FUERTE; el pipeline
   en banda real; la ventana de densidad a m=256 UNSAT; presupuesto >= 2 pasos/arista del
   halving a m=32..44 (ahora para explicar el m=40 = 31/40, no para decidir r*)
6. ✅ LaTeX UNIFICADO: BORRADOR COMPLETO (22/08, `paper/unificado/main.tex`, 20 pp, 0
   errores / 0 overfulls / 0 refs indefinidas, PDF renderizado verificado con pypdf).
   Las doce secciones del §2 de este plan, con §5-§9 escritas de cero:
     §5  Lema free dichotomy + Rem. del cuantificador + Lema «clases = Fourier = tensor»
     §6  Lemas dualidad / descomposición / Schur + Prop. forma cerrada + la tabla con
         COLUMNA DE ESTADO DE CLASE + el Rem. de la ceguera (el absoluto es falso, un lado)
     §7  Lema del rincón (achievability) + Cor. C0 = 4,546 + Rem. certificado a m finito
         + Rem. de la dirección del cuantificador + «las dos obstrucciones son una»
     §8  Lemas E1/E2 y la definición de kappa*
     §9  el mapa negativo: seis rutas cerradas con prueba o testigo
     §12 tres abiertos nuevos: (M4-j3) firmado, la ventana worst-case, (RANK-R)
   ⚠⚠ Y ESCRIBIR DESTAPÓ EL HUECO QUE FALTABA: la afirmación estrella de §6 («el 100 % de
   la inflación vive en D») descansaba en UN solo host certificado en clase.
   ✅ CERRADO EL MISMO DÍA, EN LOCAL, Y NO HACÍA FALTA LA VM (ver la nota
   `documentos/certificacion_modo_decision_2026-08-22.md`): la pregunta estaba MAL
   FORMULADA. «¿Está en clase?» es `hom <= cap`, una DECISIÓN con umbral, no el valor de
   omega/alpha. En modo decisión («¿existe clique o independiente de tamaño floor(cap)+1?»,
   UNSAT en las dos = DENTRO por infactibilidad) las SEIS filas que faltaban cerraron entre
   0,1 s y 60,6 s. ⟹ **las nueve filas de la tabla del §6 están certificadas EN CLASE**, o
   sea el clasificador es interno a la hipótesis, que es más fuerte que lo que estaba
   escrito. Y la afirmación estrella tiene DOS órdenes (m = 128 y 256).
   ⚠ De paso corrigió un error MÍO que el gate habría cazado: la fila `explotado` decía
   «out of class» sin testigo, y está DENTRO (alpha = 20 = el cap exacto).
   ⟹ [VM-1] y [VM-2] CERRADOS; quedan [VM-3], [VM-4], [VM-5], todos mejoras de rango o
   experimentos nuevos, ninguno una dependencia del argumento.
   FALTA: gate final multi-agente (LANZADO, cuatro lentes) -> resumen a Ariel -> decisión.
```

## 6. La apuesta, dicha de nuevo

La apuesta ya **no** es un lema que puede salir o no. Es que **§6 + §7 juntas son un teorema
de obstrucción de dos caras** —el espectro es ciego, el pinning se vacía con número— sobre un
problema donde el estado del arte es una cota de Ramsey de 1947. Eso no depende de que salga
nada más: está probado y medido hoy. Lo que puede agrandarlo es la rama B.

⚠ **Y el riesgo, dicho**: un paper cuyo núcleo es «acá está por qué es difícil» necesita que
la parte positiva (§2–§4) sea sólida y bien puesta, porque es lo que lo separa de un survey.
§2 y §3 están PROBADOS y gateados dos veces; §4 es condicional y hay que enunciarlo así.
