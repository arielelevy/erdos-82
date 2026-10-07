# C2 — Filtro de cuatro operaciones para la condición de extremos

Autor: Codex C2, 2026-10-07. **Prueba escrita y controles exactos, sin gate independiente.** Encargo del adjunto 20:22. Objeto: condición NECESARIA de extremos de C2_k2_signo.md. No se mide Sigma ni se gatea el selector completo de C3/O1.

## Criterio fijado antes de medir

Para s>0, x=rho 1-alpha f/s, f=d-media(d), q=Af. Requerir x en [0,1]^n y, simultáneamente en todos los pares máximo–mínimo,

    alpha(q_u-q_v) >= s²(rho-1/2)+2sE.

Sean g_min=min(q en grado máximo)-max(q en grado mínimo) y g_max=max(q en grado máximo)-min(q en grado mínimo). Con alpha firmado, los límites de factibilidad son

    A_pos=min(rho*s/max f, (1-rho)*s/(-min f));
    A_neg=min((1-rho)*s/max f, rho*s/(-min f)).

Por tanto existe un alpha factible que satisface esos pares si y sólo si

    max(0,A_pos*g_min,-A_neg*g_max) >= s²(rho-1/2)+2sE.       (EXT)

Experimento predefinido: rho=11/20, E=0, todos los 1.099 grafos etiquetados n<=5, las cuatro operaciones (tres copias para la primera), y X/Y de C3. s=0 se registra aparte, sin dividir. Esto NO controla pares intermedios ni dentro de una misma clase, y NO incluye el régimen de ruido. No se lee EXT como certificado de halving.

## Fórmulas de transporte

Sea n=|G|, mu=media(d), f=d-mu, q=Af, a=mu-(n-1)/2. Todas las fórmulas usan el centrado global del host transformado.

| Operación | Grados y q global | Resultado para EXT |
|---|---|---|
| k copias disjuntas | d,f,q se repiten | Conserva exactamente con E fijo. Con el E de redondeo dependiente de kn no conserva el umbral. |
| Complemento | d'=n-1-d, f'=-f, q'=q+f | Reflexión con desplazamiento, no simple inversión: g'_min=-g_max-s, g'_max=-g_min-s. Puede pasar o fallar. |
| G unión complemento(G) | mu_H=(n-1)/2; q en G=q+a*d; q en complemento=q+f-a*(n-1-d) | Cambia extremos, media y factibilidad. Puede conservar o romper; no falla siempre. |
| G unión (G join G) | mu_H=mu+2n/3; grados d en G y n+d en join; q en G=q-(2n/3)d; q en join=q+(n/3)(n+d), repetido | Para rho=11/20,E=0 pasa SIEMPRE por separación de bloques; prueba debajo. No informa compresión interna. |

No se concluye invariancia de EXT con ruido por repetición: para un G fijo s y la ganancia máxima permanecen fijos, pero E(kn)=sqrt((kn/2)log(4(kn+1))) crece sin límite. Eventualmente ese certificado sobre TODO V falla. Es una limitación de la cota de ruido usada, no del halving real ni de F chico: con k creciente F también puede crecer.

F se conserva en complemento; para las demás operaciones F<=kF(G), <=2F(G), <=3F(G), respectivamente. El último usa F(G join G)<=2F(G), por complementar y aplicar el bound de unión. Preservan una hipotética clase F<=K log n salvo constantes para k fijo. Eso no fuerza el signo de EXT.

## (4) pasa universalmente: prueba, no sólo curva

Sea D=max d, delta=min d y s=D-delta en la base. En H=G unión (G join G), el grado máximo es n+D y el mínimo delta; s_H=n+s. Para u de grado D y v de grado delta, en la BASE:

    q_u-q_v >= -(n-s)s.

En efecto, sum_{N(u)}d >= n*mu-(n-D)D (el complemento de N(u) tiene n-D vértices, cada grado<=D), y sum_{N(v)}d<=delta*D. Luego q_u-q_v>=-(n-D+delta)(D-mu)>=-(n-s)s, pues mu>=delta.

El transporte da, en H, para esos extremos entre bloques,

    q_join,u-q_G,v = q_u-q_v+n²/3+nD/3+2n*delta/3
      >= n²/3-2ns/3+s²+n*delta
      >= (n+s)²/9,

porque la última diferencia es (8/9)(s-n/2)²+n*delta>=0. Por tanto g_min(H)>=s_H²/9.

Elegir rho=11/20, alpha=9/20 es siempre factible: |f_H|<=s_H implica 1/10<=x<=1. Entonces alpha*g_min>=s_H²/20=s_H²(rho-1/2). EXT pasa para TODO G, incluidos regulares. Para rho<=11/20 y rho>1/2 se puede usar alpha=1-rho. No hay margen universal demostrado para E>0 ni control de todos los pares. (4) no puede ser el entierro solicitado de ESTA condición necesaria.

## Datos exactos y contraste con O1

Salida0, cero discrepancias de las fórmulas: 1.099 bases, cuatro operaciones, inducidos core reconstruidos literalmente. Transiciones en bases no regulares:

| Operación | pasa a pasa | pasa a falla | falla a pasa | falla a falla |
|---|---:|---:|---:|---:|
| tres copias | 790 | 0 | 0 | 282 |
| complemento | 508 | 282 | 282 | 0 |
| G unión complemento | 574 | 216 | 102 | 180 |
| G unión join | 790 | 0 | 282 | 0 |

Regulares: 27; en (3), 13 siguen regulares y 14 pasan EXT; en (4), los 27 pasan. Testigos explícitos de cada transición guardados con filas en filtro_extremos.json. No se certifica F de los hosts transformados; estos datos NO son un adversario asintótico F chico.

X de C3: margen optimizado EXT=41/20; complemento=17/5; G unión complemento=0; unión join=139/10. Y: -1/5; complemento=7/10; unión complemento=0; unión join=56/5. En ambos G unión complemento tiene g_min=g_max=-1/2 y s=1: alpha=-1/10 da igualdad. O1 obtuvo Sigma negativa en X unión complemento: no hay contradicción, porque EXT sólo prueba los pares extremos. Estos dos hosts ilustran exactamente lo que se perdería al confundir la condición necesaria con el selector completo.

## Versión por core y repetición del filtro

Para un core C, definir A_C=A[G[C]], d_C=A_C1, mu_C=media(d_C), f_C=d_C-mu_C1, q_C=A_C f_C, s_C=spread(G[C]); usar R_C y EXT_C dentro del inducido. **No** restringir q global a C: q_C es otro objeto, y se reconstruye desde sus filas restringidas.

* Copias: cada core copia conserva exactamente EXT_C con rho,E propios del core.
* Complemento: core C pasa a complemento(G[C]); se conserva la reflexión con desplazamiento. La disponibilidad en al menos una de las dos orientaciones complementarias es invariante por complementar dos veces, no cada orientación individual.
* G unión complemento: elegir el bloque G como core recupera la base exactamente; el otro bloque recupera su complemento. Se elimina el corrimiento de media global.
* G unión join: el bloque G recupera la base. En TODO el bloque join J=G join G, el centrado f_J repite f_G y q_J repite q_G, porque cada fila recibe sum(f_G)=0 de la otra copia. s_J=s_G y EXT_J coincide con EXT_G para E fijo. Además, Ax_J repite Ax_G más la constante sum(x_G); el spread fraccional interno sí se conserva. Usar una copia como core también recupera G literalmente.

Este transporte algebraico no es un paso de retención global: quedarse sólo con un core G produce rho/2 del host (3), o rho/3 del host (4); usar todo J da 2rho/3. Con rho=11/20 ninguno supera 1/2. Si se usan varios cores, falta controlar los tamaños retenidos y ALINEAR sus intervalos de grados; en un join, el conteo seleccionado en el otro core añade un desplazamiento. No se declara resuelto ese puente.

## Veredicto

Se rompe la **invariancia** global de EXT en (2)/(3), pero no se demostró falla universal bajo F chico. (4) satisface EXT universalmente en el criterio fraccional fijado: la separación artificial vuelve débil este detector. Por tanto estos resultados NO entierran el selector global completo y NO duplican el gate de O1. La versión por core elimina el corrimiento en (1)/(3)/(4); complemento conserva su fórmula de reflexión. Quedan abiertos el margen local dentro del core, ruido y ensamblaje de retención entre cores.

Pruebas agénticas secuenciales y review: roles_ronda5.json y C2_code_review.md; sin baseline aprobado, sin PASS de aceptación. Código propio C2_filtro_extremos.py, racional stdlib, helpers C2; no instrumento independiente. Sin commits/pushes.
