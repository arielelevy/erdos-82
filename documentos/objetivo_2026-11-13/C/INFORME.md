# Camino C — suma cero y Ramsey con bloques: entierro con certificado de la formulación

2026-11-13. Autor: Codex, sesión `01a1d71b-b05c-7390-bcaa-5c0a082e9290`, ola 3. Una sesión; cinco roles secuenciales, sin agentes adicionales. Fuentes de alcance: OBJETIVO completo, encargo de Factory y correcciones de la coordinadora de las 21:42, 21:46 y 21:59. Criterio anterior a ejecutar: [CRITERIO.md](CRITERIO.md).

**Etiqueta:** las pruebas y deducciones propias son candidatas del autor, sin gate independiente. La verificación exacta por dos cálculos del mismo autor se informa aparte; no sustituye M4. #82 sigue abierto. No se modifica el objetivo, MAPA, AGENTS ni los otros frentes.

## 1. Veredicto y alcance del entierro

La dicotomía exacta «o hay una subfamilia balanceada del tamaño pedido, o una paridad constante lo impide» es falsa bajo las hipótesis escritas. Se entrega un contraejemplo con trazas distintas y envolvente afín completa, y una versión de bloques elegibles dentro de un host regular. Una dependencia de paridad puede ser una obstrucción; no describe todas las obstrucciones.

Alon–Berman garantiza átomos regulares de tamaño acotado en función de la dimensión, sin elegir su cardinalidad. Las cotas generales no son subexponenciales en esa dimensión. Alon–Vũ permite además deducir familias balanceadas mínimas de longitud D^{Ω(D)} con multiplicidades. No se obtiene el paso de tamaño s prescrito ni la regularidad interna del bloque nuevo.

El número Ramsey literal de lifts con cruce c=1 es infinito para t≥2. La lectura ampliada c∈{0,1,2} sí es finita, pero en orden seis coincide con todo el problema del regular inducido de orden exacto seis. Por orden de la coordinadora, no se abre ese censo ampliado.

**Entierro con certificado:** la dicotomía universal exacta, el atajo por paridad y el supuesto censo finito de lifts con c=1. No se entierra toda estrategia posible de bloques. Una versión con hipótesis nuevas, sesgo cuantitativo o una rama alternativa debe enunciarse y probarse por separado. Tampoco se afirma una equivalencia literal con el lema abierto de RAM: la formulación actual ya falla antes de ese puente.

## 2. Qué condiciones exige realmente un bloque

Sean S₁,…,S_ℓ disjuntos de tamaño a; cada uno induce el mismo e-regular y cada cruce es c-birregular. P=∪S_i tiene tamaño D=ℓa y es (e+(ℓ−1)c)-regular. Para agregar Q de tamaño a hacen falta:

1. G[Q] es e-regular.
2. Para cada p∈P, |N(p)∩Q|=c.
3. Para cada u∈Q y cada i, |N(u)∩S_i|=c.

El ZS del objetivo sólo expresa la condición 2. La 3 se puede imponer restringiendo previamente el reservorio a vértices elegibles; no se sigue del balance de coordenadas. La 1 habla de aristas dentro de Q y no aparece en las trazas hacia P.

Esta pérdida importa aun si se encuentra una subfamilia regular del hipergrafo de trazas: igualar sus sumas no certifica un inducido regular en los vértices nuevos.

## 3. ZS y las dos ramas, con cuantificadores

W=(w₁,…,w_N) es una familia de vectores de {0,1}^D. En el enunciado de conjunto son distintos; para trazas de vértices distintos se permiten repeticiones y se conserva su multiplicidad. Suponer N par y

    Σ_{j=1}^N w_j = (N/2)1_D.

Para s par, 2≤s≤N, escribir Z_s(W) para:

    ∃I⊆[N], |I|=s, Σ_{j∈I}w_j=(s/2)1_D,          [igualdad entera].

La rama de paridad obstructiva sería P_s(W):

    ∃Q⊆[D], Q≠∅, ∃b∈F₂:
      ⟨1_Q,w_j⟩=b para todo j,
      s b ≠ (s/2)|Q| (mod 2).

**Cuenta candidata válida:** P_s(W)⇒¬Z_s(W), sumando el carácter sobre I. Es sólo una condición suficiente de imposibilidad.

La dicotomía que haría falta demostrar en su lectura literal es

    ∀D≥1 ∀N par ∀W balanceada ∀s par∈[2,N],
                    Z_s(W) o P_s(W).                         (DIC)

Se refuta abajo con s=2. Más aún, para el primer testigo falla la versión debilitada que reemplaza P_s por la mera existencia de cualquier carácter no trivial constante, sin exigir incompatibilidad. No se está refutando una versión restringida por F chico, por una clase RAM o por otra hipótesis que no está en este enunciado.

### 3.1 Certificado distinto de multiplicidades: 16 trazas en dimensión cinco

E es el hiperplano par de {0,1}^5. Tomar

    A={00000,00011,11101,11110},
    W=(E\A) ∪ {1−a:a∈A}.                         (W5)

Las cadenas se leen como vectores; su orden de coordenadas no afecta el argumento. El JSON usa primero el bit menos significativo.

**Prueba candidata en papel.** E tiene 16 elementos y ocho unos por coordenada. Las cuatro filas de A tienen dos unos en cada coordenada: sustituirlas por sus complementos preserva todos los balances. En dimensión impar la complementación intercambia paridad; E tiene exactamente una elección de cada pareja antipodal. El cambio sólo invierte cuatro elecciones, por lo que W sigue teniendo una elección de cada pareja. Así ¬Z₂(W).

Si W estuviera en un hiperplano afín propio de F₂^5, éste tendría 16 puntos. Uno diferente de E contiene sólo ocho puntos de E, pero W contiene doce. E tampoco sirve, porque W tiene cuatro puntos impares. Por tanto la envolvente afín es F₂^5: ningún Q no vacío tiene paridad constante en W. Esto refuta incluso la versión debilitada de (DIC). □

Para D par, usar W6=W5×{0,1}. Tiene 32 elementos, dieciséis unos por coordenada, envolvente afín completa y ninguna pareja antipodal. Más generalmente W5×{0,1}^r mantiene esas propiedades. Es una familia de conjuntos distintos de tamaño 2^{D−1}; la falla no depende de repetir una traza ni queda confinada a una única dimensión chica.

### 3.2 Grafo regular con todos los candidatos elegibles

Codificar cada x∈W5 por

    z(x)=(x₁,1−x₁,…,x₅,1−x₅)∈{0,1}^{10}.

P tiene cinco parejas S_i={(i,0),(i,1)}, sin arista interna. Las aristas entre parejas son (i,a)(j,a), i≠j: P=2K₅ es un 2-lift de K₅, 4-regular. U tiene los 16 vectores de W5, en orden numérico; en U se pone el circulante de Z/16Z con conexiones ±1,±2,±3,8, de grado siete. Cada x se conecta a (i,0) si x_i=1 y a (i,1) si x_i=0.

Cada p∈P tiene cuatro vecinos internos y ocho en U; cada u∈U tiene siete internos y cinco en P. **El host es 12-regular de orden 26**, con 156 aristas. Cada u tiene exactamente un vecino en cada S_i: todos son elegibles para el cruce c=1. Sin embargo, dos vértices de U sólo podrían extender P si sus vectores x fueran complementarios. No existen. La arista entre esos dos vértices, cualquiera que fuese, no resuelve la falta de cruce.

Sí hay paridades constantes forzadas por codificar parejas. Son exactamente las uniones de parejas de coordenadas: para coeficientes (a_i,b_i), el carácter reducido es Σb_i+Σ(a_i+b_i)x_i; la envolvente afín completa de W5 obliga a a_i=b_i. Todos estos Q tienen cardinal par. Para s=2, s b y (s/2)|Q| son ambos cero módulo dos; ninguno obstruye. Se refuta también la versión útil de (DIC) en un reservorio elegible de un host regular.

**Límite explícito:** el host contiene U regular de tamaño 16 y P regular de tamaño diez. No es un contraejemplo a #82, a Q₀ ni a una dicotomía global que pudiera encontrar un regular en otra parte. Certifica el fallo del paso local y de su explicación exhaustiva por paridad.

## 4. Conteo: qué es una identidad y qué era una heurística

El número exacto de soluciones es el coeficiente

    C_s(W)=[z^s x₁^{s/2}…x_D^{s/2}] ∏_{j=1}^N(1+z x^{w_j}).

Para multiplicidades se repite el factor correspondiente. La identidad no supone independencia. La dicotomía válida tautológicamente es C_s(W)>0 o C_s(W)=0; la segunda rama necesita un certificado adicional para ser útil.

En trazas aleatorias independientes equiprobables, el primer momento de referencia es

    binom(N,s) [binom(s,s/2)/2^s]^D.

Para s grande su logaritmo tiene término principal s log(N/s)−(D/2)log s. Esto explica la franja de conteo del objetivo en ese modelo; no es un teorema para todos los W balanceados. W5×{0,1}^r tiene C₂=0 aunque el primer momento del modelo independiente en esos parámetros crezca. El umbral D≈2 log₂N para parejas es de tipo cumpleaños aleatorio, no una garantía de palomar para familias arbitrarias.

En particular, una esperanza grande no demuestra existencia con alta probabilidad, y mucho menos existencia en cada host. La rama de conteo necesita una estimación local inferior del host real; no se compró exactitud sólo por escribir el producto generador.

## 5. Bibliografía leída y costos precisos

### 5.1 Alon–Berman: grado del átomo, no cardinalidad prefijada

[Alon–Berman, JCTA 43 (1986), pp.91–97](https://www.cs.tau.ac.il/~nogaa/PDFS/Publications/Regular%20hypergraphs%2C%20Gordon%27s%20lemma%2C%20Steinitz%27s%20lemma%20and%20Invariant%20Theory.pdf): su objeto es un multihipergrafo regular indescomponible sobre D puntos. D(D) denota su grado máximo. Lemma 2.1 da finitud; Proposition 3.2 da D(D)≤(2D+1)^D/2. Para k-uniformes, el afinamiento tras Proposition 3.3 es D(D,k)≤binom(D,k)k^{D/2}. Se comprobaron las fórmulas en las páginas escaneadas 94–95; no se usó la lectura OCR de «1/2» como «4».

**Deducción candidata:** quitar hiperaristas vacías y tomar un submultihipergrafo regular positivo minimal produce un átomo con a lo sumo D·D(D) hiperaristas, pues cada una aporta al menos una incidencia. En el caso k-uniforme tiene exactamente Dd/k. No fija s, ni la razón c/s en el caso no uniforme, ni las aristas internas del nuevo bloque de vértices.

### 5.2 Balance mitad: una cota elemental, con tamaño no elegido

Para W balanceada, los vectores v_j=2w_j−1 suman cero y tienen norma infinito uno. Tomar una subsucesión de suma cero minimal, de longitud L. El [lema de Steinitz, formulado en Eisenbrand–Weismantel §1.2](https://arxiv.org/html/1707.00481), permite ordenarla con todas las sumas parciales de norma ≤D. Las L sumas antes del retorno final son distintas por minimalidad y son puntos enteros de [−D,D]^D. **Deducción candidata:**

    ∃subfamilia mitad-balanceada no vacía de tamaño par L≤B(D):=(2D+1)^D.

No garantiza L=s. Si N>B(D), sí fuerza que esa subfamilia sea propia. El argumento vale con multiplicidades y respeta sus capacidades, porque se toma una subfamilia del reservorio dado. Su costo es exp(O(D log D)), no exp(o(D)).

En lenguaje de Hilbert/Graver, se buscan vectores enteros no negativos del núcleo de la matriz con columnas v_j, acotados por las multiplicidades disponibles. Acotar generadores no garantiza que exista uno de una longitud prescrita ni que satisfaga la condición interna sobre G[Q]. No se invoca una base como certificado de ese paso faltante.

### 5.3 Cotas inferiores publicadas y una conversión candidata

[Füredi, Discrete Math.101 (1992), Proposition 1.1 y §4](https://www.renyi.hu/~furedi/PUBS3/furedi_116_Indecomposable-regular-graphs-and-hypergraphs.pdf) construye multihipergrafos 3-uniformes indescomponibles con D(D,3)≥2^{(D−6)/2}. Refuta la conjetura polinomial de Alon–Berman para k fijo. Esta afirmación trata multihipergrafos; no se convierte sin más en una cota inferior para conjuntos de trazas distintas mitad-balanceadas.

[Alon–Vũ, Proposition 3.4.3](https://web.math.princeton.edu/~nalon/PDFS/av1.pdf) da matrices B∈{−1,1}^{D×(D+1)}, rango D, con razón de coordenadas de su núcleo ≥2^{(D/2)log₂D−O(D)}. **Conversión candidata:** cambiar signos de columnas hace no negativo su vector entero primitivo w. Repetir la columna i w_i veces y convertirla a (b_i+1)/2 da un multiconjunto mitad-balanceado de longitud L=Σw_i, al menos esa razón. Toda subfamilia balanceada corresponde a 0≤u≤w, Bu=0; núcleo unidimensional y primitividad obligan a u=0 o w. Así no hay subfamilia balanceada propia y L≥D^{D/2}2^{−O(D)}. Ésta es una deducción de la proposición, no una construcción nueva atribuida al paper. La codificación por parejas del §3.2 también conserva esta minimalidad.

Por tanto no existe una cota universal exp(o(D)) de tamaño de átomos mitad-balanceados para trazas **con multiplicidad**. No se afirma aquí ese límite para conjuntos de trazas todas distintas; el contraejemplo distinto del §3 responde otra pregunta, la cardinalidad s prescrita y la paridad.

### 5.4 La escala del objetivo necesita una corrección

De B(D)=exp(D log(2D+1)) se obtiene n^{o(1)} si D=o(log n/log log n). En D=Θ(log n/log log n), esa cota sólo da n^{Θ(1)}. El signo «≲» de OBJETIVO §3.3 no basta para concluir n^{o(1)}. Si el tamaño k de cada hiperarista fuese fijo, el afinamiento uniforme sí da exp(O(D)) y en aquella escala n^{o(1)}; las trazas no tienen k fijo en general, ni siquiera después de imponer elegibilidad cuando crece el número de bloques.

La cota inferior anterior no refuta #82 ni convierte esta escala en una imposibilidad global: el obstáculo es a garantizar un átomo pequeño en cada reservorio usando sólo sus trazas y balance.

## 6. Comparación exacta con TD-cierre §4 y RAM

`documentos/TD_cierre_2026-08-09.md` §4 pide convertir alineación **sobre la familia de cores compatibles**, con sus pesos η_F y medida ν_w, en sesgo de caracteres en el host. El hueco que identifica es conectividad y cobertura de los 2-swaps admisibles, además del transporte de masa. No dice que toda falta de una suma entera tenga un carácter constante en los vértices.

Las diferencias impiden declarar una reducción literal:

- Aquí Z_s es un predicado de una sola fibra de cardinalidad y sumas exactas; allí la casi-constancia es de productos de caracteres sobre una familia ponderada de conjuntos admisibles.
- Si la fibra ZS está vacía, no nace por ello una medida de alineación de masa positiva sobre esa fibra. Ese paso no es el antecedente de TD §4.
- En bloques aún falta imponer elegibilidad e inducido interno regular. Es la misma clase de no separabilidad que aparece en η_F de TD §2.4, pero compartir un obstáculo no prueba equivalencia de enunciados.
- El carácter exacto de (DIC) ni siquiera existe en W5. Una variante de sesgo menor que uno requeriría un enunciado nuevo; sus umbrales y medidas no se identifican con la tasa ϱ de TD sólo por cambiar el nombre.

**Balance:** no hay herramienta nueva que cierre ninguna rama. No se ha demostrado una equivalencia con el abierto RAM. El entierro actual tiene un certificado más directo: la premisa de que sólo la paridad obstruye el ZS es falsa. Para reabrir harían falta hipótesis que excluyan estos testigos, un conteo inferior local válido, y una conversión de la rama estructural a un bloque regular con ganancia de tamaño. Ninguno se da por probado.

## 7. Peldaño s=2: las dos lecturas

### 7.1 Lifts con c=1, lectura literal del encargo

L_t es la familia de grafos sobre t parejas de vértices, con la misma elección e∈{0,1} de arista de fibra y un matching perfecto entre cada par de fibras. Tienen grado t−1+e. Definir

    R_lift(t)=min{n: todo G de orden n contiene inducido algún H∈L_t},

con valor infinito si no existe tal n. Entonces, como prueba candidata elemental,

| t | R_lift(t) | Certificado |
|---|---:|---|
| 1 | 2 | Cualquier pareja es K₂ o 2K₁; un vértice no alcanza. |
| 2 | ∞ | El vacío de cualquier orden evita L₂={2K₂,C₄}. |
| 3 | ∞ | Todo miembro requiere aristas de cruce; el vacío evita la familia. |
| 4 | ∞ | El mismo certificado para todo orden. |

La tabla permite ambas elecciones de e. Si se fija de antemano una sola, t=1 también tiene valor infinito: el vacío evita K₂ y el completo evita 2K₁. Para t≥2 el certificado de infinito no cambia.

No se sustituye el infinito por una cota finita ni se llama censo a esta prueba. La coordinadora confirmó la falla de formulación a las 21:46 y excluyó abrir el problema ampliado. Tampoco un censo hasta una cota finita probaría infinito: lo prueba la familia vacía para todos los órdenes.

### 7.2 Familia completa de bloques, c∈{0,1,2}

B_t permite e∈{0,1} y un c común en {0,1,2}; cada cruce es c-birregular. Para c=0 es vacío, para c=2 completo, para c=1 un matching perfecto. Es cerrada por complemento: (e,c) pasa a (1−e,2−c). Su número Ramsey sí es finito, pues incluye vacío y completo de orden 2t.

**Proposición candidata:** B₃ es exactamente la familia de todos los regulares de orden seis, con ocho clases de isomorfismo.

**Prueba.** La inclusión B₃⊆regulares vale por el grado e+2c. Recíprocamente, complementar reduce cualquier regular de seis vértices a grados 0,1,2. Para grado 0 sólo hay el vacío, de tipo (0,0). Para grado 1 hay 3K₂: usar las aristas como fibras, tipo (1,0). Para grado 2, cada componente es un ciclo de longitud al menos tres, luego sólo hay C₆ y 2K₃. En 2K₃ se emparejan vértices correspondientes de los dos triángulos; en C₆ se emparejan vértices opuestos del ciclo. En ambos casos las fibras son independientes y cada cruce es un matching: tipo (0,1). Sus complementos cubren grados 3,4,5. Estos ocho grafos son distintos (por grado o por componentes y complemento). □

Así el número de B₃ es exactamente N₆, el de regulares inducidos de orden **exactamente** seis; no N_{≥6}. B₂ da análogamente todos los regulares de orden cuatro. La [fuente Dyson–McKay v3](https://arxiv.org/html/2604.08215v3) registra N₄=8 y N₆≥28. Se usa esa cota publicada, no un valor exacto nuevo para N₆. Para B₄ ni siquiera se tienen todos los regulares de orden ocho: sus grados posibles son 0,1,3,4,6,7, por lo que C₈ y su complemento quedan fuera. Los números de B₃ y B₄ quedan como preguntas nombradas, fuera del censo autorizado tras la aclaración.

El control del instrumento revisa descomposiciones de los ocho modelos canónicos de orden seis, mediante todas sus particiones en parejas. La exhaustividad de esos ocho es la clasificación de papel anterior; no se computa un nuevo censo Ramsey.

## 8. Evidencia, revisión y reproducción

Todo el cálculo matemático se hizo en erdos3. `construct.py` usa XOR y rango afín; `audit.py` no lo importa: lee sólo los vectores y aristas JSON, suma cada pareja coordenada por coordenada y enumera todos los caracteres. También cuenta todos los grados del host y comprueba cada entrada del inducido P y la elegibilidad por pareja.

Resultados exactos del autor, sin gate:

| Objeto | Tamaño / dimensión | Balance por coordenada | Parejas solución | Caracteres constantes no triviales |
|---|---|---|---:|---:|
| W5 | 16 / 5 | 8 | 0 | 0 |
| W6 | 32 / 6 | 16 | 0 | 0 |
| Trazas elegibles del host | 16 / 10 | 8 | 0 | 31, todos compatibles con el objetivo módulo dos |

El sesgo absoluto máximo no constante fue 1/2 en los tres objetos. El host tiene 26 grados iguales a 12 y 156 aristas. Los controles detectan dos parejas en el cubo de dimensión dos y una obstrucción de paridad genuina en el código par de dimensión tres. No se calculó F ni h₁.

Artefacto [evidencia.json](evidencia.json): vectores completos, partición, fibras y lista de aristas. SHA-256 normalizado LF: `5db8f6c8bca897b27f39374f18d343523e89e14518b91641abe203b3894a68fd`. [verificacion.json](verificacion.json) conserva el recibo remoto con sus fuentes y ambas salidas; SHA-256 LF `18c8dccdcc3c171fe53d1868c5f36807094d13c488ba3d920d5409ba2cc60e79`.

La primera reconstrucción y auditoría remotas tardaron 0,045 s de cálculo. El caso del runner remoto inicial dio código 0 en 35.173 ms; el runner salió 1 sólo por ausencia de baseline. Tras leer resultados y logs, se fijó por IA: código de runner 0 y caso 0 en 35.718 ms. El cálculo no se movió a la PC. Las tres fuentes Python remotas coinciden por hash con las entregadas.

Para repetir matemáticamente con la VM encendida: `node codigo/objetivo_2026-11-13/C/verify_vm.mjs`. Requiere Azure autenticado y permiso de run-command, no SSH ni cambio de NSG. Ese comando **no** se declara como PRUEBA automática con la VM apagada.

La comprobación automática portátil es `node codigo/objetivo_2026-11-13/C/verify_artifact.mjs`: sólo verifica integridad de bytes, recibo, fuentes y transporte contra hashes congelados, normalizando CRLF para copia limpia. No genera grafos, no recalcula parejas ni caracteres y no sustituye una repetición matemática independiente. El caso local vigente dio código 0 en 55 ms, igual al baseline; el runner dio 0. Se conservan `integridad-final.json`, `integridad-final.log` e `integridad-baseline.json`. El cambio de contrato remoto→integridad fue pedido por la coordinadora con la VM apagada; no se presenta como una reducción de costo manteniendo la misma cobertura.

La compuerta inicial devolvió FAIL por cambio de la huella global del repo; se conserva [compuerta-remota.md](compuerta-remota.md). Se midió que `.temp/` de C no estaba ignorada, y se corrigió con un ignore local a C, sin ocultar fuentes ni evidencia. La consulta final, antes de archivar sus salidas, dio **ESCALAR, código 3**, sin fallos de casos: faltan mutación y aceptaciones humanas de casos/requisitos. Se conserva [compuerta.md](compuerta.md); no se afirma PASS ni gate M4. Dentro del sandbox hubo además `spawn EPERM` al lanzar el subproceso Node: se repitió con el contexto de permisos autorizado y dio 0, sin cambiar la prueba. La revisión proporcional del autor está en [CODE_REVIEW.md](CODE_REVIEW.md); registro de roles en [roles.json](roles.json).

## 9. Antecedentes, pendientes y cierre

Antes de anunciar se buscó `Alon.?Berman`, `Steinitz`, `indecompos`, `Graver`, `suma cero`, `zero.sum` y `lift` en documentos/ y codigo/. Antecedentes concretos: `equipo_2026-10-07/O1_literatura_rutas.md` §4.3 y `codigo/equipo_2026-10-07/O1_steinitz_kernel.py` ya trataban núcleos primitivos y costo de igualación. La suma cero tampoco era nueva en `zerosum_absorption.py` y `selfreference_attack.py`. Se amplía la lectura con fuentes primarias y con certificados adecuados a este ZS; no se anuncia invención de Steinitz ni del mecanismo de circuitos.

Pendientes reales: gate de otro frente con instrumento propio; una dicotomía reparada con hipótesis explícitas; control de la regularidad interna de un bloque producido por trazas; números de la interpretación ampliada, que no se encargó censar tras la corrección. No hay pruebas ocultas, UNKNOWN convertidos en exactitud, ni separación de #82.

El alcance autorizado de esta ola se entrega como **entierro con certificado de la formulación propuesta**, con las cotas y huecos anteriores. El criterio textual de corte que hablaba de «reducción literal a RAM» no se certifica: el fallo es previo y más directo. Las demás estrategias de RAM y de bloques conservan sus etiquetas y estado.
