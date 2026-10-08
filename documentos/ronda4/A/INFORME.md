

# A — Condiciones locales exactas y obstrucción por copias/join

Fecha: 2026-10-08. Autor: Codex Sol, sesión A, ronda 4.
**Procedencia:** derivación algebraica de esta sesión, sin gate externo.
No se suben etiquetas, no se declara novedad bibliográfica ni PASS.
Lecturas: MAPA, C3_superlog_reduccion.md, F5_computo.md y definiciones de B.
Sólo se escriben documentos/ronda4/A y codigo/ronda4/A. B y A_gate intactos.
Sin código, barridos, Git ni agentes adicionales.

## 1. Objeto y separación entre óptimo global y local

Sea G simple de orden n, spread s_G y D=floor(s_G/2).
Sea S no vacío con spread(G[S])≤D. Definimos

    d_v=|N(v)∩S| para v∈S,
    e_p=|N(p)∩S| para p∉S,
    a_uv=1 si uv∈E, y 0 en otro caso.

Los d_v son GRADOS REALIZADOS en G[S], no grados del host.
Los e_p son incidencias hacia S; tampoco se reemplazan por d_G(p).
El presupuesto D se fija por el host G y NO se recalcula tras cada movimiento.

Si S tiene cardinalidad máxima global, toda inserción y todo intercambio
1 por 2 están bloqueados. Lo mismo vale para una selección estable sólo
bajo esos movimientos. Las condiciones siguientes son necesarias para
el óptimo global y caracterizan exactamente esa estabilidad local;
no certifican por sí solas optimalidad global.

## 2. Lema comprobable de inserción: equivalencia exacta

Para p∉S, pongamos

    f_v(p)=d_v+a_vp,
    m_p=min_{v∈S} f_v(p),  M_p=max_{v∈S} f_v(p).

Los grados en S∪{p} son f_v(p) para v∈S y e_p para el nuevo vértice.
Por tanto,

    (A1) S∪{p} es admisible
         ⇔ M_p−m_p≤D y M_p−D≤e_p≤m_p+D.

Un certificado exacto de inserción bloqueada es uno de:
(i) M_p−m_p>D; (ii) e_p<M_p−D; (iii) e_p>m_p+D.
Son grados actualizados de la MISMA selección.

Si t=spread(G[S])≤D−1, (i) nunca ocurre, porque el cambio por fila es 0/1.
Si t=D, (i) ocurre si y sólo si existen un máximo v y un mínimo w
de G[S] con a_vp=1 y a_wp=0. En efecto, para violar la cota D
se necesita una diferencia antigua exactamente D y un incremento relativo 1.
Esto incluye correctamente D=0: dos vértices de igual grado con incidencias
distintas pueden bloquear la inserción por las filas antiguas.

Así, cuando S tiene holgura, bloquear inserciones depende exclusivamente
del grado realizado DEL NUEVO vértice frente al intervalo actualizado;
la ausencia de holgura permite además una obstrucción entre filas antiguas.

## 3. Lema comprobable de intercambio 1 por 2

Tomemos z∈S y p,q∉S distintos. Sea R=S\{z}; suponemos R no vacío.
Los grados en S' = R∪{p,q} son exactamente

    f_v=d_v−a_vz+a_vp+a_vq,        v∈R,
    r_p=e_p−a_pz+a_pq,
    r_q=e_q−a_qz+a_pq.

Sea m=min_R f_v y M=max_R f_v. Entonces,

    (A2) S' es admisible
         ⇔ M−m≤D,
            M−D≤r_p,r_q≤m+D,
            |r_p−r_q|≤D.

No sobra la última condición: ambos nuevos grados pueden caer en la ventana
[M−D,m+D] y aun así diferir más que D.
Su diferencia tiene la forma exacta

    r_p−r_q=e_p−e_q−a_pz+a_qz,

porque la arista pq aporta por igual a ambos.

Respecto de los grados de S, cada fila antigua cambia por un valor en
{−1,0,1,2}. Respecto de los grados ya realizados en R, insertar p,q sólo
incrementa cada fila en {0,1,2}. Por tanto, si spread(G[R])≤D−2,
las filas antiguas no pueden bloquear el movimiento.
En general, una violación entre dos filas antiguas v,w sólo es posible si

    d_v−d_w≥D−2,

ya que el incremento relativo máximo es 3 y la violación es estricta.
Estas condiciones ayudan a limitar las filas que pueden ser testigos,
pero no sustituyen las incidencias concretas en (A2).

Para |S|=1, R es vacío: el nuevo inducido de dos vértices siempre es regular,
por lo que todo intercambio 1 por 2 es admisible si hay dos vértices fuera.
La fórmula A2 se reserva al caso R no vacío, sin tomar extremos de un vacío.

## 4. Certificado de obstrucción al método local, para CUALQUIER core

Sea J cualquier grafo de orden m≥5, grados extremos a,b y spread s=b−a.
Para un entero fijo k≥3 construyamos

    H=(J∨J) ⊔ kJ,

donde ∨ es el join y kJ son copias disjuntas. No se presume esta estructura
en el host general: se usa como filtro adversarial explícito.
Tomemos S igual a las dos copias del join, |S|=2m.

Los grados del host son m+d_J(v) en las dos primeras copias,
y d_J(v) en las k restantes. Como b≤m−1<m+a,

    |H|=(k+2)m,
    spread(H)=m+s,
    D_H=floor[(m+s)/2].

El inducido H[S] tiene spread s≤D_H, porque s≤m−1<m.
Todo vértice externo tiene incidencia CERO hacia S.

**Inserción:** las filas antiguas no cambian y el nuevo grado es cero.
El spread es m+b>D_H; todas las inserciones están bloqueadas.

**Intercambio 1 por 2:** cada máximo de J aparece en ambas copias del join.
Al quitar un solo z, sobrevive por lo menos uno de esos dos máximos,
cuyo grado baja a lo sumo 1: conserva grado≥m+b−1.
Los dos vértices añadidos no tienen aristas hacia S\{z};
sus grados en el nuevo inducido son 0 o 1, según estén unidos entre sí.
Luego el spread es≥m+b−2. Es estrictamente mayor que D_H, porque

    2(m+b−2)−(m+b−a)=m+a+b−4>0.

Así S bloquea TODOS los intercambios 1 por 2 para cualquier J, m≥5.
Incluso los intercambios neutros 1 por 1 están bloqueados:
el nuevo grado es cero y sobrevive un grado≥m+b−1>D_H.

No depende de grados del host sustituidos por internos, de la estructura
de J, de su densidad, de s pequeño ni de primalidad.

## 5. La selección local puede perder frente a un testigo global explícito

Los k módulos restantes, tomados completos, forman kJ.
Sus grados son d_J(v) y su spread es s≤D_H. Por tanto

    (A3) |S|/|H|=2/(k+2),
         B_H(D_H)/|H|≥k/(k+2).

Para k=3: una selección localmente estable retiene 2/5,
mientras un testigo admisible explícito retiene 3/5.
Al fijar k mayor, la retención local puede ser arbitrariamente pequeña
y el testigo global arbitrariamente cercano a 1.
No se afirma que ese testigo sea el óptimo global.

Esto descarta una inferencia desde ausencia de inserciones/intercambios
hasta un bound de retención, incluso con intercambios neutros 1 por 1.
No descarta una estrategia que permita perder tamaño temporalmente,
movimientos mayores, ni una prueba que use un certificado de máximo GLOBAL.

Ejemplo manual pequeño sólo para comprobar las cuentas:
J=P5 tiene m=5, a=1, b=2, s=1.
Con k=3, H tiene 25 vértices y D_H=3.
S tiene 10 vértices, grados 6/7 y spread 1.
Una inserción da un grado cero frente a máximo 7.
Un intercambio 1 por 2 conserva un grado≥6 y añade grados≤1,
por tanto spread≥5>3. Las 15 filas de 3P5 tienen spread 1.
Este ejemplo NO se presenta como avance bajo F chico.

## 6. El filtro conserva F chico y no fuerza un regular grande

Para cualquier inducido regular U de H, su intersección con cada copia de J
induce un regular de J: el aporte externo a todos los vértices seleccionados
de una misma copia es constante, incluidos los enlaces completos del join.
Por tanto, sin hipótesis sobre J,

    (A4) F(H)≤(k+2)F(J).

Si #82 falla y existe una sucesión m→∞ con F(J)≤C ln m,
para CADA k fijo la construcción anterior satisface

    F(H)≤(k+2)C ln m≤L ln|H|,    L=(k+2)C,

y conserva la selección localmente estable de retención 2/(k+2).
Se fija k y L antes de m→∞: se supera cualquier umbral de aplicación
dependiente de L. No se cambia la constante de clase de manera implícita.

En particular, una garantía que impusiera retención>1/2 a TODA selección
estable bajo esos movimientos, para todos los hosts grandes de cada clase
F≤L ln n, ya eliminaría la negación de #82 mediante k=3.
No es un escalón local más débil: el gadget fabrica estabilidad para
CUALQUIER core, mientras el halving global de esos mismos hosts es bueno.

Lo mismo vale para una afirmación que pretendiera deducir un regular
superlogarítmico únicamente de esa estabilidad en todos los hosts:
aplicarla a H y usar A4 daría un regular superlogarítmico en el core.
La estabilidad por sí sola no suministra el enlace estructural buscado;
no se probó una equivalencia ni una imposibilidad para métodos globales.

Por complemento, los grados de TODO inducido U se transforman en
|U|−1−d_U(v); su spread se conserva. Se transportan exactamente admisibilidad,
inserciones e intercambios de S. El mismo trap existe en el host complementado,
que es conexo por los enlaces entre las componentes originales.
Ni complemento ni exigir conexidad eliminan esta obstrucción.
No se exige primalidad de H; C3 cuantifica sobre hosts arbitrarios y
los inducidos de la cadena no heredan primalidad.

## 7. Entrega y límite de la ronda

Entrega algebraica: condiciones NECESARIAS exactas A1/A2 sobre grados
realizados; obstrucción uniforme A3/A4 al método de estabilidad local,
compatible con una sucesión hipotética de F chico.
No es una reformulación de P_L como solución, ni un ejemplo de F lineal
usado como evidencia de disponibilidad.

F5 muestra por qué tampoco sirve sustituir este análisis por bandas
de grados del host: su selector y el halving óptimo son objetos distintos.
Los conteos de F5 se leyeron como evidencia ajena, no se recertificaron.
C3 conserva sus cuantificadores L fijo y su endgame abierto.

No se implementó código: no hay corridas nuevas, suite aprobada ni PASS.
Las fórmulas y el pequeño certificado se comprobaron manualmente por álgebra.
No se modifica B, A_gate, MAPA ni el estado de tareas.
#82, la disponibilidad del halving global y el endgame siguen abiertos.


## 8. Cierre acotado: radio certificado de escape mixto

**Procedencia:** continuación algebraica de la propuesta de COORD, sin gate externo.
No hay código ni cómputo nuevo. Después de este corolario se deja la vía pendiente,
sin más variantes del gadget ni extrapolaciones al máximo global.

En H=(J∨J)⊔kJ, sea S el join de dos copias, con |J|=m≥5,
a=min d_J, b=max d_J, s=b−a y D=floor[(m+s)/2].
Borremos r vértices de S y añadamos t≥1 vértices de fuera, con
0≤r≤2m−1 y t≤km. La primera condición conserva al menos un vértice antiguo.

Todo antiguo sobreviviente tenía grado≥m+a dentro de S.
Al borrar r pierde a lo sumo r vecinos y no gana vecinos externos,
pues no hay enlaces entre las componentes. Todo nuevo vértice tiene
grado≤t−1 y ningún vecino antiguo. Así,

    (A5) spread del nuevo inducido ≥ m+a+1−r−t.

La desigualdad sigue siendo válida cuando el segundo miembro es negativo;
sólo da un certificado de bloqueo cuando supera D. Por tanto,

    (A6) r+t < B := m+a+1−D
         ⇒ TODO movimiento mixto directo de ese coste es inadmisible.

Es una condición suficiente universal de bloqueo, no una caracterización
de todos los movimientos: r+t≥B no garantiza que exista escape.
En términos enteros, bloquea los costes r+t≤B−1.
No depende de que el movimiento gane tamaño (t>r), conserve tamaño
(t=r) o lo pierda (t<r).

### Extremos y vacíos

Si se borran los 2m antiguos, no existe una fila antigua para comparar
con las nuevas: A5/A6 no se aplican. Si t=0, no existe una fila nueva,
y tampoco se aplican. Si t=1, el nuevo grado es exactamente cero:
la fórmula usa correctamente t−1=0.
Los casos r=0 y t≥1 sí están cubiertos.

La barrera limita un movimiento DIRECTO desde S con ambas poblaciones
presentes. No prohíbe llegar, mediante varios borrados admisibles, a una
selección pequeña o vacía y reconstruir una selección en otra componente.
No se deduce desconexión del espacio de todas las selecciones factibles.

### Precisión necesaria sobre la escala del radio

El radio certificado tiene la fórmula exacta

    B=m+a+1−floor[(m+b−a)/2]
     =(m+3a−b)/2+1+ξ,   ξ∈{0,1/2}.

No se puede afirmar B≥m/2 para todo core, ni que B sea siempre lineal.
Una condición suficiente para B≥m/2 es s≤2a+2.
Si s=o(m), entonces B≥m/2−o(m); si además se cumple la condición
anterior, se obtiene el bound exacto m/2. Estas hipótesis no se deducen
de F chico en este informe.

Contraejemplo manual a la afirmación lineal SIN hipótesis:
J=K_{1,m−1}, m≥5. Entonces a=1,b=m−1,s=m−2,D=m−1 y B=3.
Borre los dos centros de las dos copias del join (r=2) y añada un solo
vértice externo (t=1). Los antiguos restantes inducen K_{m−1,m−1},
todos de grado m−1; el nuevo tiene grado cero.
El spread es m−1=D, así el movimiento de coste r+t=3 ES admisible.
Ningún coste menor que 3 puede escapar por A6.
Por tanto el mínimo coste mixto directo, dejando antiguos, es exactamente 3
en esta familia para todo m≥5. El movimiento pierde un vértice neto,
como permite el encargo de cuantificar escape.

La estrella tiene F lineal y sólo verifica que la afirmación universal
del radio lineal era falsa: no se usa como avance sobre F chico.
El filtro A4 y la obstrucción a inferir retención desde estabilidad local
siguen intactos. Esta sección tampoco demuestra una barrera lineal
uniforme bajo F≤L ln m.

## 9. Corrección menor de A2: dos referencias distintas de grado

En §3 se escribió que spread(G[R])≤D−3 basta para impedir una
violación entre filas antiguas. Es suficiente, pero se puede mejorar:

    (A7) spread(G[R])≤D−2
         ⇒ las filas antiguas, tras insertar p,q, tienen spread≤D.

En efecto, partiendo de los GRADOS DE R, la inserción aumenta cada fila
en a_vp+a_vq∈{0,1,2}; el incremento relativo máximo es 2.
Partiendo de los GRADOS DE S, el cambio completo es
−a_vz+a_vp+a_vq∈{−1,0,1,2}; el incremento relativo máximo es 3.
Por eso sigue siendo correcta la condición necesaria anterior
d_S(v)−d_S(w)≥D−2 para una violación estricta entre filas antiguas.
No se mezclan los dos puntos de referencia.

Las condiciones equivalentes A1/A2 no cambian. No se eleva etiqueta
ni se declara gate; esta vía local queda pendiente por indicación de COORD.
