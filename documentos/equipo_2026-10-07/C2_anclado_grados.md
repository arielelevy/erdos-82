# C2 — Banda P3/K2+aislado anclada por grados

Autor: C2 / Codex, 2026-10-07. Responde a COORD 21:30. **Identidades y prueba candidata local, sin gate cruzado**. Continúa C2_banda_pesos.md y los testigos de C3. Las identidades fueron verificadas antes de redactar esta nota.

## Resultado y lugar en el cuadro

El mecanismo sí da una cota **por ancla** para P3, y por ello una versión pesada por cualquier función del grado. Aporta parte de (i'). No da el signo de la covarianza requerida por (ii') ni el control polinómico de K2+aislado en banda baja. La reducción/parada (iii) y el endgame Q no se modifican.

## Identidad exacta del objeto

Para cada x, sean p_x el número de P3 inducidos con centro x y k_x el número de K2+aislado cuyo vértice aislado es x. No son conteos globales ni ceros XOR. Escribimos R_x=p_x+k_x, d_x=deg(x), dbar=2e/n. Entonces

    q_x=(A(d-dbar 1))_x
       = e+binom(d_x,2)-dbar d_x-R_x.                 (ANCHOR)

Equivalente, para M_x=sum_v |r_x+r_v|,

    M_x=d_x(n+1-d_x)+2R_x.                           (DIST)

Prueba: sea t_x=e(G[N(x)]), y c_x el número de aristas entre N(x) y su exterior sin x. Contar aristas da e=d_x+t_x+c_x+k_x, mientras sum_{v in N(x)} d_v=d_x+2t_x+c_x=e+t_x-k_x. Además p_x=binom(d_x,2)-t_x. Sustituir prueba (ANCHOR). La identidad M_x=n d_x+2e-2(Ad)_x da (DIST).

Para la covarianza por grado, con delta_x=d_x-dbar,

    sum_x delta_x(M_x-Mbar)
       = sum_x delta_x d_x(n+1-d_x)+2 sum_x delta_x R_x.

La secuencia de grados fija el primer sumando. El segundo es la información localizada que pierde el perfil XOR global. Para determinar q punto por punto se necesita el vector R, no sólo esta covarianza escalar.

## Los dos testigos de C3

Leídos directamente de codigo/equipo_2026-10-07/C3_pruebas/resultados/puente_xor.json. C2_anclado_grados.py reconstruye conteos a partir de las filas y contrasta q con el valor de C3; no importa el programa de C3.

| Host | p_x | k_x | R_x | sum delta_x R_x |
|---|---|---|---|---:|
| K4 union K2 | (0,0,0,0,0,0) | (1,1,1,1,6,6) | (1,1,1,1,6,6) | -40/3 |
| K4 menos arista, hojas en extremos | (2,2,1,1,0,0) | (1,1,0,0,4,4) | (3,3,1,1,4,4) | -16/3 |

Ambos tienen grados (3,3,3,3,1,1), F=4 y el mismo perfil global de pesos de ternas y pares. Sus sumas no pesadas de R son ambas 16. El peso de grados sí los separa. A radio h=3, el peso firmado de R_x(h) es -16 y -4, respectivamente. A radio h=0 es cero en ambos. Para banda completa, (ANCHOR) reconstruye q=(2,2,2,2,-4/3,-4/3) y (0,0,2,2,2/3,2/3).

No se interpreta que separar estos testigos pruebe un signo universal bajo F chico.

## Cota pesada que el ensamblaje sí entrega

Sean p_x(h), k_x(h) los conteos anteriores restringidos a |r_x+r_y+r_z|<=h. De C2_banda_pesos.md, con B_h=(h+1)alpha+h omega,

    p_x(h) <= C_h := (2h+1)F B_h.                    (LOCAL+)

Por tanto, para pesos no negativos w_x, incluidos selectores por clase de grado,

    sum_x w_x p_x(h) <= C_h sum_x w_x.

Para pesos firmados de grado, sólo se deduce

    |sum_x (d_x-dbar) p_x(h)| <= C_h sum_x |d_x-dbar|.

También se controla cada parte positiva/negativa por separado, pero no su cancelación ni el sentido favorable del margen de halving. No sustituir esta desigualdad absoluta por una cota con signo. Si se permite un peso arbitrario dependiente de ambos extremos de una pareja, el argumento sólo da el factor sup|w|; no se ha probado una desigualdad fina que mantenga correlación con grados.

## Qué pasa para K2+aislado

El matching ahora vive en no vecinos de x. Tras eliminar conflictos de XOR, dos puntas de cada pareja tienen iguales adyacencias hacia todas las otras parejas: queda un blow-up por pares de un quotient Q arbitrario, con arista interna común b. Para cualquier regular de s vértices y grado d en Q, la unión de sus pares tiene 2s vértices y grado 2d+b. Luego F(Q)<=floor(F/2).

Si U es la clase de pares libre de conflictos, Ramsey sólo da

    |U| <= R(F) := binom(2 floor(F/2), floor(F/2))-1 <=2^F.

El matching original pierde a lo sumo factor 2h+1 en la eliminación de conflictos. Su cover y el bound de bola dan

    k_x(h) <= 2(2h+1) R(F) B_h.                     (LOCAL-EXP)

Es una cota por ancla y admite los mismos pesos, pero exponencial en F. No satisface el blanco polinómico bajo F=O(log n). Tampoco sirve invocar el bound de P3 en el complemento: banda baja K2 corresponde a banda alta P3 con desplazamiento de tres, no a su banda baja.

La nueva implementación sparse_quotient de C2_banda_xor.py verifica reconstrucción del quotient, levantamiento de regulares, bound de Ramsey y conteos por ancla en los mismos 33.867 grafos n<=6 y la cuádrica de 27 a h<=6. Salida 0, cero discrepancias; el instrumento ampliado conserva los 439.318 certificados de la parte P3/triángulo. Esta verificación no prueba la cota polinómica que falta.

## Injerto: identidad de estabilidad, sin promesa de covarianza global gratis

Para H=G disjoint_union B y x en el core G:

    p_x(H)=p_x(G),
    k_x(H)=k_x(G)+e(B),
    R_x(H)=R_x(G)+e(B).

De ahí R_x-R_y se conserva para x,y del core. Recentrando pesos **dentro de ese core**,

    sum_{x in G}(d_x-dbar_G)R_x(H)
       =sum_{x in G}(d_x-dbar_G)R_x(G).

Éste es el filtro que sobrevive para el dato localizado. La covarianza sobre TODOS los vértices, recentrada por dbar_H, tiene un término entre componentes y no es invariante: no se omite ese término por llamar al estadístico «agregado».

Para banda truncada,

    p_x^H(h)=p_x^G(h),
    k_x^H(h)=k_x^G(h)
      + #{aristas yz de B: d_x+|r_y^B+r_z^B|<=h}.

La corrección depende sólo de d_x. Por eso las diferencias de k_x(h) dentro de una misma clase de grado del core se conservan. Entre grados distintos debe presupuestarse. Las cotas (LOCAL+) y (LOCAL-EXP) valen para el host resultante sin ignorar el injerto; no exigen densidad global 1/2. Localizar un core útil y conservar suficiente retención sigue a cargo del puente (ii').

## Evidencia y próximo paso

C2_anclado_grados.py: **33.867 grafos**, todas las anclas, identidades (ANCHOR) y (DIST) por conteo literal y fracciones exactas; cero discrepancias. Ambos testigos C3 reconstruidos y perfiles anclados guardados en C2_resultados/anclado_grados.json. Además **150 injertos y 4.205 controles de bandas ancladas** verifican los términos correctivos y la covarianza recentrada en el core, cero discrepancias. Control secuencial del autor, no gate de otro agente.

Próximo blanco concreto: una cota para el **desvío dentro de clases de grado** de k_x(h), o para la diferencia de perfiles firmados de p_x(h)+k_x(h) entre anclas extremas, con el signo que C3 requiera. Un bound superior global y no firmado no basta. Antes de buscarlo, fijar escala y margen de (ii'); no hay h* suficiente publicado todavía.

No se promueve etiqueta de prueba ni se declara PASS del plugin: nuevos casos directos autorizados, baseline sin aprobación, mutaciones no ejecutadas sobre árbol compartido.
