# C2 — K2 anclado: cota con factor n y signo de extremos

Autor: Codex C2, 2026-10-07. **Prueba escrita, sin gate independiente.** Continuación de COORD 22:00. No identifica el perfil de grados con el kernel externo de Lema 4.5.

## 1. Cota pedida: n por polinomio, POR ANCLA

Sea U_x=V\(N(x) unión {x}), m_x=n-1-d_x. Construir H_x(h) sobre U_x: yz es arista cuando yz pertenece a G y wt(r_x XOR r_y XOR r_z)<=h. Entonces k_x(h)=e(H_x(h)).

Para y fijo, cada vecino z en H_x(h) tiene fila en la bola de centro r_x XOR r_y y radio h. El Lema 1 de C2_banda_pesos.md da

    Delta(H_x(h)) <= B_h=(h+1)alpha(G)+h omega(G) <= (2h+1)F(G).

Por suma de grados,

    k_x(h) <= m_x B_h/2 <= n(2h+1)F/2.                 (K-n)

Es la cota polinomial n*poly(F,h) **por ancla** solicitada, sin quotient exponencial. Se puede tomar además el mínimo con C(m_x,2) y con la cota exponencial previa. Para h<2 el conteo es cero: el XOR tiene un 1 en cada punta y,z de la arista, porque x está aislado en la terna.

La bola ya basta para este blanco debilitado. El ensamblaje con ancla aislada no convierte el quotient arbitrario en regular: fuera de N(x), las dos puntas de cada pareja tienen adyacencias IGUALES hacia las otras parejas, no complementarias. El quotient sigue siendo un grafo arbitrario, y sólo F(Q)<=F/2; no se atribuye una mejora polinomial independiente de n a ese paso.

Al sumar anclas:

    sum_x k_x(h) <= [n(n-1)-2e(G)] B_h/2.

Esto es O(n²hF), **no** O(n poly(F,h)). Por pesos w_x>=0, sum w_x k_x(h)<=B_h sum w_x m_x/2. Por pesos firmados sólo una cota absoluta usando |w_x|. Ninguna de estas cotas da signo ni controla la cola de pesos>h. No resuelve el blanco global ni el puente (ii).

## 2. Signo LOCAL exacto de C3

Fuente leída: codigo/equipo_2026-10-07/C3_estadistico_anclado_minimo.md. Allí S_x=M_x-media(M), q=A(d-dbar1), y el certificado exige, para todos los pares ordenados,

    alpha(q_u-q_v) >= s[rho(d_u-d_v)-s/2+2E].

Alpha es el parámetro FIRMADO del selector de C3; no es alpha(G), el número de independencia. El signo requerido es el del producto, no positividad universal de q ni de la asortatividad.

Nuestra identidad, con R_x=p_x+k_x en banda COMPLETA, da para cualquier par

    q_u-q_v = (d_u-d_v)[(d_u+d_v-1)/2-dbar] - (R_u-R_v).

Sean D=max d, delta=min d, s=D-delta y

    T=s[(D+delta-1)/2-dbar].
    g_min=min_{d_u=D}q_u-max_{d_v=delta}q_v
         =T-max_{d_u=D}R_u+min_{d_v=delta}R_v.
    g_max=max_{d_u=D}q_u-min_{d_v=delta}q_v
         =T-min_{d_u=D}R_u+max_{d_v=delta}R_v.

La condición para TODOS los pares máximo–mínimo es EXACTAMENTE

    alpha*g_min >= s²(rho-1/2)+2sE     si alpha>0;
    alpha*g_max >= s²(rho-1/2)+2sE     si alpha<0.

Si el margen derecho es positivo, alpha>0 exige g_min>0: los R de grado bajo deben superar a los R de grado alto por más de -T. Alpha<0 exige g_max<0, con la desigualdad invertida para R. Alpha=0 no paga margen positivo. Si s=0, estas fórmulas de diferencias valen, pero el selector que divide por s no se aplica.

Este test de extremos es NECESARIO para el certificado de C3 sobre TODO V, no suficiente: faltan pares de grados intermedios y pares dentro de cada clase. La envolvente de R en CADA grado recupera la envolvente S de C3, porque M_x=d_x(n+1-d_x)+2R_x. Un promedio firmado no reemplaza esas envolventes.

## 3. Dos hosts: signo que el promedio pierde

Ambos tienen D=3, delta=1, dbar=7/3, s=2, T=-5/3.

| Host | R en grado alto | R en grado bajo | g_min | g_max |
|---|---|---|---|---|
| K4 unión K2 | 1 | 6 | 10/3 | 10/3 |
| K4 menos arista, dos hojas | 1 a 3 | 4 | -2/3 | 4/3 |

Para alpha>0 el primero tiene orientación favorable; el segundo tiene un par extremo desfavorable. Para alpha<0 el primero invierte esa orientación y el segundo aún falla en algún par extremo. Esto concuerda con C3: ambos tienen lambda>0, pero Sigma=5/6 y -5/12. No son certificados combinatorios del régimen con ruido: n=6 no satisface sus condiciones asintóticas.

## 4. Verificación y límites

Instrumento propio C2_k2_signo.py: reconstruye pares K2 con ancla aislada; cuenta bolas literalmente; calcula F/alpha/omega por DP exacta de C2; contrasta las dos envolventes de q con aritmética racional. Usa helpers propios y por ello **no es gate independiente**. Corpus fijado antes de correr: todos los 33.867 grafos etiquetados de órdenes 1–6, todos los radios 0–n, y los dos hosts de C3.

Los controles prueban coherencia del instrumento y de las identidades; no aportan poder asintótico para demostrar disponibilidad de margen bajo F chico. Resultados y salida real: C2_resultados/k2_signo.json y C2_k2_signo.log. Roles secuenciales documentados en roles_ronda4.json. Baseline del plugin sigue sin aprobación; no se declara PASS de aceptación.

Injerto: se conserva la validez universal de (K-n), pero la banda truncada recibe una corrección dependiente del grado. No se transporta gratis el signo global de q; la fórmula de C3 agrega (dbar_core-dbar_nueva)d_x. El signo anterior se evalúa siempre con los grados y la media del host del enunciado.
