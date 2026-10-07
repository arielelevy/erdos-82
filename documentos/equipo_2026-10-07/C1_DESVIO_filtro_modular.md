# C1 — DESVÍO centrado en quotients prime: filtro de cuatro operaciones

Codex C1, 2026-10-07. **Identidades derivadas del teorema de descomposición modular y verificadas localmente; sin gate independiente.** No es un lema suficiente para halving ni una prueba de DESVÍO.

## 1. Centrar sólo por componente no pasa el filtro

Definir T_C=|f_CᵀA_Cf_C/||f_C||²+1/2| usando grados y media INTERNOS de cada componente, y T_C=0 si es regular. El máximo por componentes vale cero en K4⊔K2. Su complemento K_(4,2) es conexo y da T=13/6. Así, esa definición falla bajo complemento. No se pasa al modelo aditivo con ella.

La corrección por componente resuelve sólo las uniones disjuntas; el complemento convierte esas capas en joins. Hay que retirar también las capas de join antes de recentrar.

## 2. Objeto canónico que sí pasa las cuatro operaciones

Usar el árbol canónico de módulos fuertes. En cada nodo prime, tomar el quotient Q por sus hijos, representados por un vértice cada uno. Se usan los grados de Q, no los grados externos de los vértices del host ni el tamaño de los hijos. Escribir

    f_Q=d_Q-media(d_Q),
    T(Q)=|f_Qᵀ A_Q f_Q/||f_Q||²+1/2|  si ||f_Q||²>0,
    T(Q)=0 si Q es regular,
    Φ(G)=max{T(Q): Q quotient prime de G}, máximo vacío=0.

La convención para regulares tiene que acompañarse de un certificado regular por separado si se quiere usar como dicotomía: no dice que el grafo carezca de un regular grande. Φ=0 en cographs no sería una certificación negativa de F.

El insumo estructural leído es el [Teorema 2 de Habib–Paul, §2.3, p.44](https://www.irif.fr/~habib/Documents/HP10.pdf): el árbol es canónico y sus quotients son independent, clique o prime; las operaciones de unión y join corresponden a los dos primeros tipos. El módulo se conserva al complementar, directamente de su definición.

### Demostración del transporte

Para cualquier quotient Q, el complemento cambia f_Q a -f_Q y, puesto que Σf_Q=0,

    f_Qᵀ A_complemento(Q) f_Q=-||f_Q||²-f_Qᵀ A_Q f_Q.

Así T(complemento Q)=T(Q), incluyendo el caso regular. Complementar el host intercambia nodos series/parallel y complementa cada quotient prime. Union y join sólo agregan capas series/parallel, con la posible fusión de nodos consecutivos de igual tipo; no crean nuevos quotients prime. Por ello

    Φ(G⊔H)=max(Φ(G),Φ(H)),
    Φ(G∨H)=max(Φ(G),Φ(H)),
    Φ(Ḡ)=Φ(G).

En particular pasa EXACTAMENTE el filtro pedido:

| Operación | Resultado |
|---|---|
| k copias disjuntas | Φ(kG)=Φ(G) |
| complemento | Φ(Ḡ)=Φ(G) |
| G⊔Ḡ | Φ(G⊔Ḡ)=Φ(G) |
| G⊔(G∨G) | Φ(G⊔(G∨G))=Φ(G) |

Para injerto arbitrario B DISJUNTO, Φ(G⊔B)≥Φ(G): se conserva cada quotient del core. El máximo puede subir por B, así que no se afirma igualdad ni cercanía para todo injerto. Una estrategia debería conservar el certificado etiquetado del core, no atribuir al core el máximo de un gadget pequeño.

## 3. Qué relación exacta conserva con F

Cada quotient prime Q es un inducido del módulo correspondiente: elegir un representante de cada hijo. Por tanto F(Q)≤F(G). Todo regular construido en Q se levanta como un regular de IGUAL tamaño en G. No se presume una multiplicación por tamaños de módulos.

Éste es un punto de partida para una formulación local de DESVÍO:

    T(Q)≥t, con Q prime inducido y no regular,
       ⇒ un regular de tamaño b_t(|Q|)log|Q| dentro de Q.

**Abierto:** dicha implicación, su lectura probabilística y el transporte de una cota en log|Q| a log|G|. El filtro no asegura un quotient grande; tampoco permite deducir las diferencias de q global a partir de T(Q). Un máximo escalar sigue sin representar el residuo localizado que exige C3.

La extracción modular elimina la correlación artificial de las capas de union/join. No prueba que toda correlación restante produzca un regular ni que los extremales sean prime. Tampoco se extrapola el modelo aditivo a todos los hosts prime.

## 4. Verificación literal antes del modelo aditivo

Instrumento propio `C1_filtro_modular.py`:

- reconstruye todos los grafos etiquetados n≤6;
- detecta módulos por el predicado literal de vecindad uniforme exterior, y fuertes por ausencia de overlaps;
- retira primero componentes y cocomponentes; en nodos prime toma hijos fuertes maximales;
- comprueba partición de hijos, los cuatro transportes y F(Q)≤F(G) por todos los subconjuntos;
- calcula T con Fraction y trata norma cero explícitamente.

Resultado: **33.867 grafos, 135.468 controles de operaciones, 27.828 controles F de quotients, cero discrepancias; salida 0.** En el testigo K4⊔K2: centrado por componente 0 frente a 13/6 en su complemento; Φ modular 0 en ambos. Hay ejemplos con Φ>0, conservados en el JSON, de modo que no se valida sólo el valor cero.

Evidencia: `codigo/equipo_2026-10-07/C1_ronda2_resultados/filtro_modular.json`. El instrumento es exponencial para enumerar módulos de un nodo prime, y está limitado por diseño a estos controles chicos; no se vende como evaluador de producción a n≥48.

## 5. Veredicto y recorrido

Explorer: analiza las cuatro operaciones y los dos tipos de capas. Analyser: encuentra el fallo del centrado por componente. Designer: fija transporte EXACTO, F literal y casos de norma cero antes de ejecutar. Executor: ejecuta los controles anteriores, salida0. Detective: el objeto modular pasa el filtro, pero la suficiencia y la disponibilidad de un core pertinente quedan abiertas. Review estático en C1_code_review.md. Sin baseline aprobada ni PASS de compuerta; sin gate independiente.

## 6. Consigna consolidada: modelo después del filtro

Leída CONSIGNA_C1.md. Después de validar el filtro, se ejecutó un contraste acotado del objeto modular, sin duplicar el selector de C3. C1_modular_aditivo.py genera 32 pares de muestras por n=8,10,12, con misma seed y mismos draws por arista, para el kernel aditivo válido de puntos medios y G(n,1/2). Calcula F por TODOS los subconjuntos y módulos/quotients por el predicado literal. Umbral fijado: Φ≥1/2.

| n | Modelo | #Φ≥1/2 de 32 | F medio en Φ≥1/2 | F medio en Φ<1/2 |
|---:|---|---:|---:|---:|
| 8 | aditivo | 10 | 5.300 | 4.409 |
| 8 | GNP | 11 | 4.545 | 4.429 |
| 10 | aditivo | 11 | 5.364 | 5.619 |
| 10 | GNP | 16 | 5.688 | 5.500 |
| 12 | aditivo | 17 | 6.353 | 6.067 |
| 12 | GNP | 14 | 6.357 | 6.444 |

Salida0: 192 grafos con F y quotients exactos, evidencia modular_aditivo.json. No hay separación consistente en esta tabla entre desvío alto y F mayor. Tampoco es una refutación de DESVÍO: n≤12 no tiene poder para una conclusión superlogarítmica, los grupos alto/bajo son condicionados y no una comparación causal. El apareamiento controla la generación; no convierte el grupo postseleccionado en un control por seed.

El contraste pendiente con C3 es si este quotient, o un core con pesos de módulos, conserva el objeto de su selector. Esa dependencia es matemática: Φ aún no entrega ventaja ni el residuo localizado. El siguiente test útil necesita una formulación suficiente del core y escala g_t(n), antes de ampliar los tamaños.
