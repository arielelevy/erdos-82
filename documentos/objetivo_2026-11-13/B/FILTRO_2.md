# Segundo filtro de Q₀ ⇒ #82: cuantificadores y costo de regularizar

Fecha: 2026-11-13. Autor: Codex, sesión `01a1d71b-b05c-7390-bcaa-5c0a082e9290`.
Procedencia: encargo de la coordinadora de las 21:34, precisado a las 21:42. Trabajo de papel de una sesión; sin agentes adicionales, cómputo de grafos, VM ni Git. Único archivo escrito en este intento.

**Etiqueta de las cuentas y reducciones propias: prueba candidata del autor, sin gate independiente.** El Teorema A conserva su etiqueta de prueba candidata sin gate. Las referencias publicadas se distinguen de las consecuencias que se proponen aquí. #82 y la recíproca Q₀ ⇒ #82 siguen abiertos.

## 1. Resultado del intento

Se precisó una variante de transferencia exactamente equivalente a la recíproca, pero no se construyó el regularizador. La inmersión universal de cada host con F chico es suficiente y agrega obligaciones de anclaje y escala que la equivalencia lógica, por sí sola, no entrega. Excluir una plantilla no separa las conjeturas.

El primer momento disponible pierde fuerza en el exponente 2/3; eso es un límite de esa estimación, no una cota inferior para todas las completaciones. Se da abajo un modelo exacto de cruce que mantiene las dos copias del host, y se identifica el conteo que falta. Condicionar el modelo logístico a grados fijos elimina exactamente su heterogeneidad. No se obtuvo una construcción de raíz para q.

## 2. La asimetría lógica y una transferencia equivalente

Todos los logaritmos son naturales; cambiar la base sólo cambia las constantes. Para n≥2 y m≥3:

    f(n) = min_{|G|=n} F(G),
    q(m) = min_{|R|=m, R regular} min_{v∈V(R)} F(R−v).

Denotar A = #82 y B = Q₀. Sus cuantificadores son:

    A: ∀K>0 ∃N ∀n≥N ∀G de orden n, F(G)>K log n.
    B: ∀C>0 ∃M ∀m≥M ∀R regular de orden m ∀v, F(R−v)>C log m.

Como q(m)≥f(m−1), A⇒B. Las negaciones correctas permiten un único K o C fijo y órdenes arbitrariamente grandes:

    ¬A: ∃K>0 ∀N ∃n≥N ∃G, F(G)≤K log n.
    ¬B: ∃C>0 ∀M ∃m≥M ∃R regular ∃v, F(R−v)≤C log m.

**Lema lógico candidato.** Dada A⇒B, probar que «B es cierta y A falsa» es refutar #82. Probar que falló una familia de inmersiones no demuestra esa separación. Los resultados obtenidos aquí son «equivalencia no demostrada» y exclusiones de métodos; no «escalón estrictamente más débil» demostrado. Esto corrige la alternativa final de OBJETIVO §3.2.1 sin modificar ese archivo.

La siguiente variante, sin anclaje, sí equivale exactamente a A⇔B:

**TR — transferencia de colas.**

    ∀K>0 ∃C=C(K)>0 ∃N=N(K)
    ∀n≥N:
      f(n)≤K log n ⇒ ∃m≥n+1 ∃R regular ∃v,
                          |R|=m y F(R−v)≤C log m.

**Prueba candidata de la equivalencia.** TR y ¬A producen órdenes n_j→∞ y salidas m_j≥n_j+1→∞ con la misma C(K). Por tanto producen ¬B. Esto prueba B⇒A, y la otra dirección ya se conoce. Recíprocamente, suponer A⇔B. Si A es cierta, para cada K se toma N que vacía la premisa de TR, y cualquier C sirve. Si A es falsa, B es falsa: existe C₀ y hay salidas regulares malas de orden arbitrariamente grande. Para cada entrada n, elegir una salida con m≥n+1; C=C₀ y N=2 sirven. □

Equivalente en sucesiones: para cada K cuya clase tiene órdenes no acotados, hay un C y una sucesión (R_j,v_j) con m_j→∞ y F(R_j−v_j)≤C log m_j. **No** exige que R_j contenga un G_j dado, ni que los órdenes estén próximos. Es una reformulación lógica del abierto, no un constructor nuevo.

## 3. REG con inmersión: suficiente, con obligaciones adicionales

Para no confundirlo con el REG de Factory del 11/11, llamar al siguiente **REG-ind**:

    ∀K>0 ∃C(K)>0 ∃a(K)≥1 ∃N(K)
    ∀n≥N(K) ∀G de orden n con F(G)≤K log n,
      ∃R regular ∃v ∃ι:V(G)→V(R)\{v}, inyección inducida,
      n+1≤m=|R|≤n^{a(K)}, F(R−v)≤C(K) log m.

Las constantes se eligen antes de G y n; el vértice prohibido queda fuera de la copia. No se pide algoritmo ni la misma regularidad para entradas distintas.

**Cuenta candidata.** REG-ind⇒TR⇒(A⇔B). Además A⇒REG-ind, por vacuidad eventual de cada clase con K fijo. No se ha demostrado la implicación (A⇔B)⇒REG-ind: cuando ambas conjeturas son falsas, la equivalencia sólo suministra algunos testigos regulares malos. Falta demostrar que puedan contener **cada** G de entrada y encontrarse en su ventana polinomial. Llamar «equivalente» a la versión universal sin resolver esas dos obligaciones escondería el filtro dentro del enunciado.

También ¬REG-ind⇒¬A, por la implicación vacía A⇒REG-ind. Una refutación de REG-ind completo, con sus cuantificadores eventuales y todos los gadgets, ya refutaría #82. La obstrucción condicional B3 a plantillas homogéneas no es tal refutación.

### 3.1 Cuándo el tamaño polinomial es redundante

En REG-ind, con m≤n^a, el control F(R−v)≤C log m equivale, cambiando constantes dependientes de K, al control F(R−v)≤D(K)F(G). En efecto, Ramsey da F(G)≥c log n para una constante absoluta c>0 y n grande, así que C log m≤Ca log n≤(Ca/c)F(G). La dirección inversa usa F(G)≤K log n≤K log m.

Si se parte directamente de F(R−v)≤D(K)F(G), ni siquiera hace falta imponer la cota superior de m: Ramsey aplicado a R−v obliga a

    c log(m−1) ≤ D(K)F(G) ≤ D(K)K log n,
    m ≤ 1+n^{D(K)K/c}.

Esto **no** permite omitir la cota de m cuando la única garantía disponible es F(R−v)≤C log m: comparar dos múltiplos de log m no relaciona m con n.

### 3.2 Qué se intentó con la hipótesis F chico

En vez de exigir una plantilla válida en toda la clase de grafos, se puede conservar G exactamente y dejar libres todos los pares del cruce. Sea A_G su matriz, d_i sus grados y r_i=n−1−d_i. Definir

    C(G) = {B∈{0,1}^{n×n}: Σ_j B_ij=r_i y Σ_i B_ij=r_j}.

La clase no es vacía: B₀=J−I−A_G pertenece a ella. No se impone B simétrica ni diagonal cero, pues B enlaza dos conjuntos disjuntos X,Y. Para cada B poner

             [ A_G   B   ]
    R_B  =   [ Bᵀ    A_G ].

R_B es (n−1)-regular de orden 2n y contiene una copia inducida de G en X. Tomar v∈Y. Esta familia sale de B3: el cruce depende del par de índices y puede ser no simétrico.

**Uso exacto de F chico.** Si R_B[S∪T] es h-regular, S⊆X, T⊆Y, s=|S|, t=|T|, entonces

    Σ_{j∈T}B_ij = h−deg_{G[S]}(i)       (i∈S),
    Σ_{i∈S}B_ij = h−deg_{G[T]}(j)       (j∈T),
    (s−t)h = 2e(G[S])−2e(G[T]).

La última igualdad es necesaria por igualdad de las dos sumas del cruce. Si S o T es vacío, F(G)≤K log n elimina inmediatamente los testigos grandes. Para los mixtos sólo se deduce, sin estimación nueva,

    spr(G[S])≤t, spr(G[T])≤s,

y los márgenes anteriores deben ser enteros entre 0,t o 0,s. F chico prohíbe inducidos **regulares** grandes; no prohíbe que estas dos secuencias irregulares se cancelen con el cruce. Usarlo como esa prohibición sería el paso no demostrado.

Fijado v en Y y B uniforme en C(G), definir N_G(S,T,h) como la cantidad de matrices de C(G) con esos márgenes en B[S,T]. Para L>F(G), una condición suficiente completamente precisa es

    Σ_{S⊆X,T⊆Y\{v}, s,t≥1, s+t>L} Σ_{h=0}^{s+t−1}
             N_G(S,T,h)/|C(G)| < 1.                         (CRUCE)

Por unión, entonces existe una completación sin regular mayor que L que evite v. Si (CRUCE) se demostrara uniformemente con L=C(K)log(2n) para toda entrada con F(G)≤K log n, se obtendría REG-ind con orden lineal. La condición es suficiente, no necesaria: puede haber buenas completaciones aunque la suma sea grande.

**Hueco del intento dentro de esta familia:** una cota uniforme de estos conteos de rectángulos que use F(G)≤K log n. No se probó. B₀ muestra que hay completaciones malas incluso para una entrada hipotética con F chico: sus uniones de parejas inducen regulares de orden 2n−2 evitando v. F chico no elimina ese miembro de C(G). Tampoco se ha probado que todos sus miembros sean malos.

## 4. Primer momento: el 2/3 es un umbral de la cota, no una imposibilidad

### 4.1 El cálculo que sí se puede hacer con A

Como referencia, considerar H=R−v en el modelo uniforme de grados del §5, y una partición fija en dos partes de tamaños n y n−1, con |R|=2n. Para subconjuntos balanceados de k vértices de cada parte, A5, sumando grados y separando el rango extremo mediante A6, proporciona el término de referencia

    P(H[S∪T] regular) ≤ exp(O(k)) k^{−k} n^{εk}

en el régimen medio cubierto por A; todos estos lemas siguen siendo candidatos. Hay a lo sumo binom(n,k)^2 pares. La cota del primer momento es por tanto

    E X_k ≤ exp(2k log n−3k log k+εk log n+O(k)).        (FM)

Para k=n^α, con α fijo en el régimen de A5 (α≥0,6 y α<1), el coeficiente principal es 2−3α+ε. El término extremo de A6 es despreciable aquí porque k²≫n log n. Si α>2/3, se puede elegir ε<3α−2 y obtener una cota que tiende a cero. Si 0,6≤α<2/3, esta cota deja de ser pequeña. Para α<0,6 A5 ni siquiera da esa estimación. No se ha obtenido una cota nueva a escala logarítmica.

**Dos restricciones decisivas.**

1. (FM) es una cota superior. Que su lado derecho crezca no da una cota inferior para E X_k. Incluso conocer E X_k→∞ no implica que X_k>0 con alta probabilidad: una variable que vale n² con probabilidad 1/n y cero en otro caso tiene esperanza n. Tampoco excluiría completaciones excepcionales con X_k=0, que bastarían para construir REG-ind.
2. En C(G) están congelados ambos bloques internos. A estudia el uniforme de la secuencia completa, sin congelarlos. Tras condicionar a dos copias de un G arbitrario, esa ley cambia; la estimación A5 no se transporta sin un lema adicional. No se obtuvo (FM) para C(G), ni una ley inferior de los mixtos bajo la sola hipótesis F chico.

Por lo tanto no se demostró «la regularización aleatoria no puede bajar de m^{2/3}». Lo demostrado en este cálculo es más limitado: la cota de primer momento de A deja de certificar ausencia por debajo de ese exponente, en su propio modelo. Una obstrucción para toda completación necesitaría controlar también las realizaciones excepcionales; una obstrucción típica necesitaría un argumento inferior, por ejemplo un segundo momento válido en el modelo pertinente.

### 4.2 Por qué no alcanza invocar KSW

[Krivelevich–Sudakov–Wormald, Thm 1.1](https://www.math.tau.ac.il/~krivelev/reg-ind-ran.pdf) prueban en G(n,1/2) una cota superior 2n^{2/3} y existencia con alta probabilidad para órdenes admisibles k=o(n^{2/3}). La parte inferior usa más que la divergencia de una esperanza. Esa ley no es el uniforme regular, ni el uniforme condicionado a los dos bloques G de C(G). No se usa como teorema sobre ninguno de esos dos modelos.

## 5. La versión polinomial: una cota condicional para q, sin separación de exponentes

### 5.1 La raíz para f sí pertenece al problema correcto

[Dyson–McKay v3, Thm 1.1](https://arxiv.org/html/2604.08215v3) demuestra N_{≥k}≥((2e)^{-1}−o(1))k²; invirtiendo, f(n)≤(√(2e)+o(1))√n. Se trata de excluir **todos** los regulares de orden al menos k, no sólo el orden exacto k. Sus construcciones de orden exacto son otra sección. AKS tenía el factor log^{3/4}n adicional.

### 5.2 A implica una cota superior para q

**Corolario candidato condicionado al Teorema A.** Para cada δ>0, para todo m suficientemente grande,

    q(m) < (m−1)^{2/3+δ}.

**Prueba candidata.** Elegir d con md par y d/(m−1)→1/2, 0<d<m−1. Existen d-regulares simples; fijar un vértice v y un conjunto N de d vecinos. Quitar v es una biyección entre los d-regulares con N_R(v)=N y los grafos H de orden h=m−1 con grados d−1 en N y d fuera de N. La ley uniforme del primer conjunto induce exactamente la uniforme del segundo. La secuencia es no constante, de spread 1, y su densidad media es

    [(m−2)d]/[(m−1)(m−2)] = d/(m−1) → 1/2.

Es gráfica porque se obtiene de un d-regular; cualquier conjunto N de ese tamaño se realiza por relabelado. A se aplica y da al menos un H con F(H)<h^{2/3+δ}; reponer v produce el R requerido. Sólo hace falta un v, pues q minimiza en v. □

Este corolario no eleva la etiqueta de A ni constituye un gate suyo. Es la mejor cota superior para q que se logró justificar en este expediente, **condicionada a A**. La búsqueda bibliográfica realizada no certifica que sea la mejor publicada; no se encontró aquí una construcción de raíz para q.

### 5.3 Condicionar el modelo logístico no conserva el argumento de raíz

En el modelo de [Dyson–McKay, §3](https://arxiv.org/html/2604.08215v3), p_ij=σ(x_i+x_j). Para un grafo etiquetado H,

    P(H|x) = exp(Σ_i x_i deg_H(i)) / ∏_{i<j}(1+exp(x_i+x_j)).

**Identidad candidata elemental:** al fijar el vector de grados, esta expresión es constante sobre su fibra. Su integral en x también. Por tanto condicionar a d-regularidad da exactamente el uniforme d-regular; condicionar a regularidad sin fijar d da una mezcla de esos uniformes. Se pierde el mecanismo heterogéneo usado para la raíz. Esto descarta trasladar esa prueba por simple condicionamiento; no descarta otras inmersiones ni una mejora para realizaciones excepcionales del uniforme.

### 5.4 Qué brecha se puede afirmar

Las relaciones disponibles son

    c log m ≤ f(m−1) ≤ q(m),
    f(n) ≤ O(√n),                                  [fuente publicada],
    q(m) ≤ m^{2/3+o(1)}                             [consecuencia candidata de A].

La última notación significa «para cada δ>0, eventualmente ≤m^{2/3+δ}»; no se ha construido una tasa efectiva del o(1).

No hay aquí una cota inferior q(m)≥m^{2/3−o(1)}, ni siquiera q(m)≥m^{1/2+ε}. Por ello las dos cotas superiores no prueban exponentes distintos para f y q. Sólo muestran una diferencia entre los exponentes de las construcciones justificadas en este expediente. Además, un constructor con m≈n^a y F(R−v)=O(√n) daría O(m^{1/(2a)}) a lo largo de sus órdenes de salida; comparar exponentes exige declarar ese cambio de escala y si se cubren todos los órdenes o una sucesión.

No haber regularizado una construcción de raíz no decide la versión polinomial; faltan o una construcción para q o una cota inferior que la excluya. Tampoco decidir una separación polinomial, si se obtuviera, separaría automáticamente las dos afirmaciones superlogarítmicas.

## 6. Antecedentes consultados y límites

Búsqueda previa por `REG`, `PRIMO-RED`, `P_L`, `injerto`, `logístico`, `condicionar` y variantes en documentos/ y codigo/. Lecturas relevantes:

- `B/INFORME.md` B1–B3bis: inclusión de clases, doble complementario, plantillas homogéneas y Sidon; no se reescriben ni se presentan como nuevos.
- `equipo_2026-10-07/F2_primo_red_completo.md` §5: extracción de un cociente primo inducido de tamaño polinomial bajo F chico. El archivo y su gate tienen su propia procedencia; aquí sólo se usa como antecedente de localización. Ser primo no da completación regular de un vértice.
- `equipo_2026-10-07/C1_DESVIO_filtro_modular.md` §§2–3 y `C3_superlog_reduccion.md` §§4,7: invariantes de cocientes, injerto y la vacuidad eventual de clases con F≤K log n bajo #82. Agregar una componente regular grande evita v y crea un testigo grande: no suministra el anclaje que falta.
- `factory_2026-11-11/C2/INFORME.md` §3.1: su REG supone ¬#82 **y** un paso P⁺ de pareja fija, y sólo produce spread relativo o(n). No es REG-ind, no da un regular menos un vértice y no se importa como reducción incondicional.
- `factory_2026-11-11/CIERRE.md`: las equivalencias de pareja fija P_L ya registradas no construyen el regularizador de TR.
- `equipo_2026-10-07/F3_primos_F_chico.md` §6: antecedente del contraste de exponentes KSW/AKS-DM. Se conserva aquí la distinción entre heurística de primer momento y teorema inferior.
- `A/INFORME.md` A5–A7 y Teorema A: se leyeron los regímenes y exclusiones antes de proponer §4 y §5.2. No se ejecutó ni se revisó independientemente su código.

## 7. Hueco exacto de salida

La equivalencia sigue necesitando ¬#82⇒¬Q₀. REG-ind bastaría, pero el puente no está construido. TR expresa exactamente lo que hace falta sin imponer innecesariamente un host de entrada anclado ni una ventana de órdenes.

En el intento concreto C(G), falta elegir un cruce con los márgenes prescritos que impida **todos** los rectángulos grandes capaces de cancelar las dos secuencias de grados internos. F chico elimina los testigos de una sola copia y no se ha probado que controle esos rectángulos. A no cubre el condicionamiento a G congelado; su primer momento tampoco da una prohibición por debajo de 2/3. El condicionamiento logístico da el uniforme, y no entrega un constructor de raíz para q.

**Veredicto:** equivalencia no demostrada; ninguna separación lógica ni polinomial demostrada; cuentas y variantes anteriores candidatas sin gate. Sin ejecución ni PASS nuevo. El intento de B termina con este hueco; no se activa el criterio de corte por equivalencia y no se cambia el estado de la ola C desde este archivo.
