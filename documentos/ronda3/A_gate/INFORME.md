# Revisión independiente de E2′, LP ideal, E6 y E7

Autor: Codex Sol, sesión A, 08/10/2026.
**Procedencia:** revisión independiente de un solo agente, con instrumento propio.
**Sin gate multiagente, sin subir etiquetas, sin PASS ni aprobación de oráculos/baseline.**
Fuentes: entrega_v2_lienzo.txt, entrega_v3_lienzo.txt y complemento entrega_v4_lienzo.txt.
Sólo se escribieron documentos/ronda3/A_gate y codigo/ronda3/A_gate; B quedó intacto.

## Veredicto y alcance

**Cero bloqueantes matemáticos encontrados** para el máximo global 14/3 del LP ideal
a rho=1/2, las cotas E2′/E6 y E7 en k=4^r−1≥15, n≥4k².
El máximo global fue DERIVADO mediante verificación racional independiente de todos
los representantes y cobertura, no aceptado como oráculo porque lo reportó E.
Quedan dos precisiones documentales: cierre de soportes y redondeo decimal.
No se auditaron aquí los otros rho ni la tabla global rho=0.

La conclusión se refiere a Q4[R_r[G]] en el régimen declarado, para cualquier G,
incluyendo perfiles arbitrarios en la cota superior. No es una garantía para todos
los hosts con F chico, ni para primos, ni resuelve el endgame.
La frase de E sobre volver al problema de G al bajar spread no demuestra una
equivalencia ni la imposibilidad de otros selectores; debe leerse como diagnóstico.

## 1. Modelo reconstruido e instrumento independiente

Se reconstruyó Q4: clique en h1..h4, independientes la..ld, cruces
C8: la~12, lb~23, lc~34, ld~41;
2K22: la,lb~12; lc,ld~34.
La fila ideal i tiene coeficiente 1 para sus vecinos y 1/2 para su propia variable.

Para cada soporte formal S se verificó el LP cerrado:
0≤w_i≤1, y d_i−d_j≤3/2 para todo i,j∈S, max Σw_i.
Una combinación no negativa de cajas y diferencias es una cota dual si cada
coeficiente resultante es≥1; su coste es la suma de los multiplicadores de caja
más 3/2 por los de diferencias. El verificador calcula estos coeficientes desde
las adyacencias; no usa los vectores A^T y impresos como entrada de verdad.

Se verificaron además cajas, TODOS los grados de los primales y su objetivo,
incluyendo filas formales cuyo primal vale cero.
Los automorfismos fueron enumerados desde la matriz reconstruida, entre todas
las 24×24 permutaciones que conservan los lados. Se calculó cada órbita de soportes;
se exigió cardinalidad declarada, ausencia de solapamientos y cobertura exacta
de todas las máscaras 1..255. La invariancia de caja, objetivo y diferencias
transporta cada certificado a todos los soportes de su órbita.

Resultado de la única corrida del instrumento:

| Cruce | Automorfismos | Representantes | Soportes cubiertos | Máximo |
|---|---:|---:|---:|---:|
| C8 | 8 | 50 | 255 de 255 | 14/3 |
| 2K22 | 32 | 44 | 255 de 255 | 14/3 |

Las 94 combinaciones duales y sus primales coincidieron exactamente, sin discrepancias.
Hay un primal con seis coordenadas estrictamente positivas:
cuatro altos 2/3 y dos bajos de vecindades disjuntas 1; los otros dos inactivos.
Alcanza 14/3 con rango 3/2, así la cota global se alcanza en el modelo activo real.

Controles negativos, sólo en memoria: dividir por dos todos los multiplicadores
de un certificado fue rechazado; quitar un representante dejó cobertura incompleta.
Código de salida 0, cálculo 0,0567114 segundos. Sin scipy, numpy ni solver;
sólo biblioteca estándar, Fraction y enumeración de permutaciones.
Evidencia completa: codigo/ronda3/A_gate/resultados/auditoria_exacta.json y verificador.log.

### Precisión sobre ceros

Siete primales C8 y tres 2K22 tienen coordenadas cero en su soporte formal.
El LP cerrado de ese soporte añade filas respecto del soporte efectivamente activo,
y sigue dando una cota superior válida para TODA selección estrictamente activa
en dicho soporte. No debe afirmarse que ese testigo tiene todo el soporte activo
ni que el máximo cerrado siempre se alcanza con coordenadas positivas.
Esto NO afecta la cobertura superior global ni el testigo positivo de 14/3.
Recomendación: nombrar las tablas como LP cerrado por soporte formal.

## 2. E2′ reconstruido, incluido el umbral uniforme

Sea T=R_r[G], N=kn, k=4^r−1 y G de orden n.
Sus grados son (k+1)n/2+d_G(v), por lo que están en N/2±η′,
con η′=3n/2, uniformemente en G.

Tomamos dos bajos cuyas vecindades disjuntas cubren los cuatro altos,
llenos; los otros dos bajos inactivos. En cada alto usamos la misma copia
de un conjunto U de tamaño

    τ=sqrt[(N/2) ln(4N)],
    η=η′+1/2+τ,
    E=η+η′+1/2=3n+1+τ,
    z=floor[2N/3−2E/3].

Condicionado a v∈U, d_U(v) es hipergeométrica de población N−1,
d_T(v) éxitos y muestra z−1. Su media difiere de z/2 en
a lo sumo η′+1/2: la diferencia exacta es

    [(z−1)/(N−1)](d_T(v)−N/2)+(z−N)/(2(N−1)).

Para completar la justificación de concentración de manera independiente:
la media del producto de z−1 pesos positivos distintos es≤la potencia
de su media (desigualdad de medias simétricas, obtenida promediando pares).
Aplicada a pesos e^t o 1, acota el mgf de la muestra sin reemplazo por
el de z−1 Bernoullis independientes. Para una Bernoulli centrada, la segunda
derivada del log mgf es≤1/4; integrando dos veces da log mgf≤t²/8.
Chernoff produce ambas colas≤exp[−2τ²/(z−1)]≤exp[−2τ²/N].
Por tanto el fallo condicionado por vértice es≤1/(2N).
La unión ponderada por P(v∈U)=z/N tiene fallo≤z/(2N)≤1/2.
Existe un MISMO U con todos sus grados en z/2±η.
No hay factor cuatro: se replica ese mismo U en cuatro módulos.

Grados altos: 3z+N+d_U(v); grados bajos activos: 2z+d_T(v).
Si los altos quedan por encima de los bajos, el spread es≤
3z/2+N/2+η+η′≤3N/2−1/2≤floor[(3N+s_G)/2].
El tamaño cumple

    4z+2N≥14N/3−(8/3)E−4,

y dividiendo por 8N da exactamente la cota inferior declarada.

Verifiqué la condición de ordenación, además de z≥2.
Para n≥4k² y k≥15,

    τ/n≤sqrt[ln(16k³)/(8k)]<31/100.

La primera desigualdad usa que ln(4kn)/n decrece en este rango.
La última es uniforme: ln(16k³)/k decrece para k≥15;
ln(54000)<11 porque e>27/10 y (27/10)^11>54000;
11/120<(31/100)².

Entonces E≤(331/100)n+1. De z≥2N/3−2E/3−1 se deduce z≥2
en todo ese rango. La diferencia entre mínimo alto y máximo bajo es≥

    3z/2+N/2−(η+η′) ≥ 3N/2−2E−1
                      ≥ (3k/2−662/100)n−3 >0.

Esto verifica el paso de ordenar intervalos que no puede omitirse.
Además la cota inferior supera 1/2: su pérdida respecto de 7/12 es
≤[1+31/300+5/(6n)]/k<1/12 para k≥15,n≥900.

La afirmación auxiliar τ/n≤0,51 para k≥3,n≥4k² también es consistente:
ln432<31/5, usando e^6 e^(1/5)>(27/10)^6(6/5)>432;
31/120<(51/100)². No hace falta este bound para E2′.

## 3. E6: todos los perfiles, sin excluir módulos inactivos

Para todo Z⊆T no vacío, los tamaños por módulo y la norma λ del cociente dan

    media(T[Z])=|Z|/2+e_Z,
    −η1≤e_Z≤η2,
    η1=λn, η2=λn+b_G+n/2.

En una selección arbitraria de H=Q4[T], los promedios de sus módulos
ACTIVOS están entre mínimo y máximo reales; por tanto su rango es≤spread(H[S]).
Restar sus errores e_Z da rango de grados ideales≤
(3N+s_G)/2+η1+η2. Los módulos vacíos no necesitan promedio.

Normalizamos tamaños por N. Quedan en [0,1], con el mismo soporte, y rango≤
3/2+e, con e=s_G/(2N)+(η1+η2)/N≥0.
El escalado q=(3/2)/(3/2+e)>0 preserva soporte y caja y reduce el rango a 3/2.
La cota global independiente del §1 da

    |S|/(8N)≤(7/12)(1+2e/3)=7/12+(7/18)e.

Como b_G,s_G≤n−1, e<(sqrt(k+1)+2)/k.
Esto prueba exactamente E6 para TODO G, todo n≥1 y toda selección,
sin umbral, sin necesidad de concentración de grados individuales.
No se limita a ocho módulos activos ni al mecanismo explícito E2′.

## 4. E7 y uniformidad conjunta

Para k≥15,n≥4k², N≥4k³. La función ln(4x)/x decrece aquí, así

    τ/N≤u(k)=sqrt[ln(16k³)/(8k³)],
    1/(3N)+1/(2N)≤5/(24k³).

E2′ y E6 dan las dos cotas EXACTAS de E7:

    7/12−1/k−u(k)/3−5/(24k³)
      ≤ h(Q4[R_r[G]])/(8kn)
      ≤ 7/12+7(sqrt(k+1)+2)/(18k).

Son uniformes en n y G. Al hacer k→∞ con n≥4k²,
ambos lados tienden a 7/12 sin límites iterados.
La pérdida inferior es O(1/k) y la superior O(k^−1/2).

### Precisión de redondeo

Los intervalos decimales de la entrega v4 deben marcarse como aproximaciones,
no como nuevos bounds rigurosos. Para k=15, el extremo inferior exacto
es menor que 0,510; para k=63, el extremo superior es mayor que 0,645.
Si se imprimen intervalos certificados a tres decimales, se debe redondear
el inferior hacia abajo y el superior hacia arriba. Las fórmulas exactas
anteriores son las auditadas; este detalle no cambia E7.

## 5. Registro real de pruebas y review

Cinco roles secuenciales en esta misma sesión; no se lanzaron otros agentes.
Explorer/Analyser/Designer: fuentes congeladas, blueprint/requisito/casos propuestos.
Executor: una ejecución directa del instrumento autorizada por el encargo,
y una ejecución del runner sin --fijar ni --aceptar.
Detective: leyó evidencia exacta, logs y actual.json; separó matemática de aceptación.

Códigos del runner: validar=2 por casos vacíos; delta=1, certificar=1,
trazabilidad=1 (flujo sin enlace de casos y propuestas sin aprobar);
ejecutar=1 por baseline ausente; actual.json tiene CERO casos;
compuerta=2 por baseline ausente; tendencia=0, sin mutaciones medidas.
La corrida vacía NO aporta cobertura. La evidencia matemática procede
de la ejecución directa registrada, no de una suite de aceptación.
Las propuestas no se copiaron a casos como si estuvieran aprobadas.
No se midió mutación ni se aprobó el oráculo global del autor.

Review propia en code-review-2026-10-08.md: un archivo ejecutable propio,
sin hallazgos críticos/altos pendientes dentro del alcance.
La revisión matemática independiente no convierte el proceso en PASS.

B/INFORME.md conserva SHA256:
73D14750B97CCC4F03D117E3709DE0D4E935242BFC7936D241DB6C3D701315A7.
Instrumento: 44CECE0AE6B1355137590125D1553D6B3F621E3230F6B50ED58851402DF82643.
Entrada v3 congelada: 59746635869FECF77C41F8F1AD51AD3D2974676DE0D6C6EDE96DFBD7796E45C0.
