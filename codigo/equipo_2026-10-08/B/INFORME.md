# B — selector mixto, dual y ruido de redondeo

Fecha: 2026-10-08. Autor: Codex, sesión A que continúa B por orden de COORD.
Procedencia: continuación de F4, F5 y C3; instrumento independiente, sin imports del corpus.
**Prueba escrita y Reducción; sin gate independiente.** #82 y la disponibilidad bajo F chico siguen abiertos.
La condición de §§3–4 se fija antes del código y de la corrida.

## 1. Dual reconstruido: el objetivo que realmente certifica

Sea A la matriz de adyacencia de H, m=|H|, s=spread(H), D=s/2, h=D/2=s/4.
El LP de F4 es max 1ᵀx, 0≤x≤1, −h1≤Ax−c1≤h1, con c libre.
Para multiplicadores y,z≥0, la variable c exige Σy=Σz.
Escribir μ=y−z. Maximizar en la caja da Σ_v(1−(Aᵀμ)_v)_+.
El costo es hΣ(y+z). Para cada μ balanceado, minimizar este costo
elige y=μ_+, z=μ_−. Por dualidad de este LP finito factible y acotado,

    OPT_V = min_{Σμ=0} h||μ||₁+Σ_v(1−(Aμ)_v)_+ .             (1)

Esto reconstruye exactamente el dual de F4. No es el dual del problema entero
B_H(floor(s/2)): éste controla grados solamente en S={u:x_u=1}.
Una formulación entera usa x_u∈{0,1}, c∈[0,m−1] y

    c−m(1−x_u) ≤ (Ax)_u ≤ c+floor(s/2)+m(1−x_u).             (2)

La presencia de x_u en la activación es esencial. El LP de F4 no es una
relajación superior de (2); puede dar un óptimo inferior al entero.

## 2. Bimodal n=6: certificado exacto y primera mezcla

Filas (38,21,11,4,2,1): triángulo 0,1,2 con hojas 5,4,3 respectivamente.
Grados (3,3,3,1,1,1), s=2.
μ=(1,1,1,−1,−1,−1) tiene Σμ=0, Aμ=1 y ||μ||₁=6.
(1) da OPT_V≤3; x=1/2 es factible y suma 3. **OPT_V=3 exactamente.**
S={0,1,4,5} tiene grados (2,2,1,1), de modo que B_H(1)≥4.
El instrumento enumera todos los subconjuntos para certificar la igualdad y F.

Cuotas 2 de la clase de grado 3 y 2 de la de grado 1 mezclan clases.
El promedio sin exclusiones es z_high=2, z_low=2/3, rango 4/3>1.
Esto expone un problema preciso: una buena elección correlaciona qué hojas
retiene con qué vértices del triángulo retiene. Las cuotas o su esperanza sola
no describen esa correlación. Un residuo puede REDUCIR el rango esperado;
una cota absoluta de ruido puede perder ese efecto favorable.

## 3. Selector por cuotas con exclusiones y N_u(k)

Elegir exclusiones E y carrier W=V\E. Las clases C_k son las clases de grados
ORIGINALES de H; W_k=W∩C_k, n_k=|W_k|. Definir

    M_uk=|N_H(u)∩W_k|=N_u(k)−|N_H(u)∩E∩C_k|,   u∈W.

Elegir cuotas enteras 0≤r_k≤n_k; cada clase no vacía aporta uniformemente un
r_k-subconjunto de W_k, independientemente entre clases. El tamaño T=Σr_k
es exacto, sin ruido de cardinalidad. Escribir θ_k=r_k/n_k y z_u=ΣM_uk θ_k.
La familia mezcla clases sin imponer una banda ni un perfil afín en el grado.

Un LP en θ con control del carrier maximiza Σ n_k θ_k sujeto a
range_W(Mθ)≤D−2τ, 0≤θ≤1. Su dual, con h'=(D−2τ)/2≥0, es

    min_{Σ_{u∈W}μ_u=0} h'||μ||₁+
         Σ_k(n_k−(Mᵀμ)_k)_+.                              (3)

La demostración es la de §1 con matriz rectangular y objetivo n_k.
El LP no redondea cuotas ni asegura que el carrier adecuado exista.

## 4. Condición suficiente fijada antes de programar: masa, ruido, margen y L

Para u∈W poner

    q_u=Σ_k min(r_k,n_k−r_k,M_uk,n_k−M_uk),
    τ_u=√[(q_u/2) ln(4|W|)]  (τ_u=0 si q_u=0).

**Lema de cuotas (prueba escrita, sin gate).** Si W no es vacío y

    T≥ρ_L m,    ρ_L=(1+ε_L)/2,
    max_{u∈W}(z_u+τ_u)−min_{u∈W}(z_u−τ_u)≤floor(s/2),        (4)

existe una elección S de las cuotas con |S|=T y spread(H[S])≤floor(s/2).

Prueba: cada contribución a d_S(u) es hipergeométrica Hypergeom(n_k,M_uk,r_k).
La desigualdad de Hoeffding para muestreo sin reemplazo da, tras centrar,
mgf≤exp(t²r_k/8). Usar complementos de muestra y éxitos, y la simetría
Hypergeom(n,K,r)=Hypergeom(n,r,K), permite reemplazar r_k por
min(r_k,n_k−r_k,M_uk,n_k−M_uk). Las clases independientes suman los parámetros.
Luego P(|d_S(u)−z_u|>τ_u)≤2exp(−2τ_u²/q_u)≤1/(2|W|).
Los q_u=0 son deterministas. Union bound da probabilidad ≥1/2 de controlar
TODOS los u∈W. En particular controla los u∈S y (4) da el resultado.

El paso probabilístico puede acreditarse sin una cita pendiente. Para una población
0/1 de n entradas, sea w_i=exp(λ a_i). El mgf de la suma de r extracciones
sin reemplazo es e_r(w)/binom(n,r). A suma de w_i fija, reemplazar dos
w_i,w_j por su promedio no disminuye e_r: los términos dependientes de
ambos son w_iw_j e_{r−2}(resto)+(w_i+w_j)e_{r−1}(resto).
Repetir el promediado y pasar al límite da e_r(w)/binom(n,r)≤(Σw_i/n)^r.
Luego el mgf sin reemplazo queda acotado por el de r Bernoulli independientes
de media K/n. Para un Bernoulli centrado, la segunda derivada del log mgf
es una varianza de Bernoulli tiltado, ≤1/4; integrar dos veces desde cero
da log mgf≤λ²/8. Esto prueba la cota usada, también para λ negativo.
Los complementos y la simetría hipergeométrica preservan el centrado salvo signo.
[Referencia primaria de atribución: Hoeffding 1963](https://www.tandfonline.com/doi/abs/10.1080/01621459.1963.10500830).
La demostración de arriba es autocontenida; no se afirma haber leído el cuerpo del artículo.

Forma con margen: range_W(z)≤D−ηs y 2 max τ_u≤ηs es suficiente.
Retención T/m y margen η deben fijarse junto con el ruido, no inferirse de un LP.
Para que una disponibilidad uniforme de (4) sirva a C3, debe valer para cada L,
para todo H grande con F(H)≤L ln m y s>1, con ε_L>0 y
sup_L L ln(1+ε_L)=∞. L queda fijo antes de m→∞. Un ruido
O(√(m ln m)) consume todo el margen cuando s es pequeño:
no resuelve los niveles finales de la cadena ni el endgame spread 1.

En el bimodal se toma E={2,3}, W={0,1,4,5}, r_3=r_1=2:
q_u=0, z_u=d_W(u), T/m=2/3 y range(z)=1. Es un certificado mixto exacto.
No depende de que el host sea primo.

## 5. Qué es avance del instrumento y qué es Reducción

Si se permite cualquier E y cuotas completas r_k=n_k, (4) tiene ruido cero.
Entonces W=S y (4) es exactamente el predicado del halving entero.
Recíprocamente, cualquier S válido produce ese certificado con E=V\S.
Por tanto la disponibilidad de certificados arbitrarios de (4) **equivale a P_L**.
Se etiqueta **Reducción**, no un lema estructural más fácil obtenido de F chico.

El aporte verificable es reconstruir (1), separar (2), organizar selecciones por
M_uk y dar una condición explícita de redondeo cuando las cuotas son interiores.
Para obtener un resultado nuevo hace falta controlar las exclusiones y hallar cuotas
con margen bajo F chico. El bimodal prueba que sólo Nθ en todo V es insuficiente.

## 6. Filtros: predicados enteros y una precaución fraccional

El complemento preserva exactamente spread(H[S]) para cada S:
d_complemento,S(u)=|S|−1−d_H,S(u). Sin embargo para x fraccional en todo V,

    A_complemento x=(Σx)1−x−Ax,

y el término −x no es constante. La afirmación de simetría del LP libre en
la tabla de F4 NO se sigue de la simetría entera. Se la contrasta por controles
pequeños; no se impone como aserción del instrumento.

**Contraejemplo exacto, ya con s>1, a la simetría LP de F4.**
H=K₁,₃, filas (14,1,1,1), s=2. Si x_c es el centro y t la suma de hojas,
la restricción es |t−x_c|≤1; por tanto suma x=t+x_c≤2x_c+1≤3.
Se alcanza con x=(1,1,1,0). En el complemento K₃⊔K₁, el aislado tiene
Ax=0 y cada par de variables del triángulo debe sumar ≤1.
Sumar las tres restricciones da suma_triángulo≤3/2; con aislado≤1,
OPT_V≤5/2, alcanzado con aislado=1 y variables del triángulo=1/2.
El halving entero tiene tamaño 3 en ambos grafos.
Por tanto la fila «ρ_LP* sí» de F4 §2 es falsa: 3/4 frente a 5/8.
No altera el dual (1), la simetría del predicado entero ni la reducción de C3.
La versión afín de F4 también requiere control propio; aquí no se la gatea.

Copias, H⊔complemento(H) y H⊔(H join H) admiten controles directos del
predicado entero y límites F≤2F(H), 2F(H), 3F(H), respectivamente.
No garantizan que la misma cuota ni el mismo margen se transporten al host.
Para predicados sobre cocientes primos, se conservan los cocientes originales
hasta complemento y repeticiones, como en el corpus; eso es invariancia,
no una prueba de disponibilidad de (4).

## 7. Evidencia y cierre

### Resultados reales

Instrumento `selector_mixto.py`, sin imports F4/F5/C3. Controles de un proceso;
enumeración de subconjuntos hasta n=18 y LP con opción HiGHS threads=1.
Los casos directos finales `--caso positivo`, `negativo` y `borde` dieron
código 0; argv, tiempos UTC y logs en `resultados/ejecuciones-directas.json`.
Las tres invocaciones duraron en total unos 2,50 segundos incluyendo arranque.

| Control del filtro sobre el bimodal | n | F exacto | spread inicial | objetivo | B exacto |
|---|---:|---:|---:|---:|---:|
| Dos copias | 12 | 6 | 2 | 1 | 8 |
| Complemento | 6 | 3 | 2 | 1 | 4 |
| Unión con complemento | 12 | 6 | 3 | 1 | 8 |
| Unión con join de dos copias | 18 | 7 | 8 | 4 | 14 |

Cada óptimo entero tiene un testigo y un certificado de cuotas completas,
con ruido cero, en `resultados/controles-positivo.json`.
Son controles de esas cuatro construcciones, no una prueba de disponibilidad universal.

Bimodal: F=3, B_H(1)=4, LP=3; 3 de las 9 selecciones con cuotas (2,2)
tienen spread 1, las otras 6 tienen spread 2. La dependencia importa.
La mezcla anclada retiene 4/6 y usa dos clases. Positivo determinista n=4:
retiene 3/4 mezclando tres clases originales.
Positivo con cuotas interiores: estrella de orden 18 con una arista adicional
entre dos hojas; excluir el centro, tomar 1 de esas dos hojas y 10 de las otras
15. T=11, objetivo 8, ancho de intervalos medido 2,90499835<8.
El testigo almacenado es independiente de orden 11. Es un control ajeno al
régimen asintótico F chico; no se lo vende como evidencia de la hipótesis.
Tres entradas inválidas se rechazaron explícitamente (vacío, cuota excesiva,
clase omitida), sin fallback.

El contraejemplo LP por complemento de §6 cuenta con cotas racionales escritas
y coincidencia numérica; no depende de creer al solver flotante.

### Registro de skills y revisión

Cinco roles secuenciales registrados en `resultados/roles.json`.
Las marcas de Explorer/Analyser/Designer registran la escritura y validación de
artefactos posteriores a las observaciones directas, no tiempos inventados del
razonamiento. Los tres comandos directos tienen sus tiempos propios preservados.

`delta`, `certificar`, `trazabilidad`: código 1, propuestas sin aprobar.
La trazabilidad validada no tiene hallazgos; eso no aprueba los oráculos ni casos.
`compuerta`: código **2**, falta `actual.json` de una suite aprobada.
**Sin PASS de aceptación, baseline aprobado ni mutaciones medidas.**
Las propuestas quedan nuevas. La mutación no se ejecuta ni se aprueba.

Code review: `code-review-2026-10-08.md`, alcance dos scripts propios.
El registrador se separó por roles y se le agregó timeout de 30 segundos para
validadores; esa corrección fue verificada sin volver a correr controles matemáticos.
Dependencias existentes medidas: numpy 2.4.3 y scipy 1.18.1, declaradas en
`requirements.txt`; no se instaló nada. Hashes de código en `resultados/estado-codigo.json`.
SciPy emitió un OptimizeWarning: pasa la opción threads=1 a HiGHS; el warning
está visible en el log, no se lo ocultó.

### Límite y siguiente paso

La condición suficiente y los contraejemplos quedan como **prueba escrita sin
gate externo**. La disponibilidad arbitraria del certificado sigue siendo
**Reducción equivalente a P_L**. No hay resultado nuevo desde F chico.
El problema exacto pendiente es producir exclusiones y cuotas con retención
y ruido tolerable a todos los niveles de C3, o redondeo correlacionado que
controle el signo del residuo. Los controles positivos de alto spread no
resuelven el caso s pequeño ni el endgame.

Procesos propios vivos: ninguno. La sesión de ejecución 7225 de la primera
corrida fue consultada y terminó con código 0. Sin Git ni etiquetas elevadas.



## 8. Continuación por COORD: K=A+I/2 y redondeo condicionado

Procedencia: propuesta K de COORD, reconstrucción y prueba en esta sesión.
**Prueba escrita, sin gate independiente.** Las predicciones numéricas se verifican
con instrumento nuevo; la condición de redondeo se fija aquí antes de programarlo.

### 8.1 Simetría exacta y dual de todo V

Como A_bar=J−I−A, K_bar=J−K. Para toda x, K_bar x=(Σx)1−Kx,
luego range(K_bar x)=range(Kx). Para x=1_S y u∈S, (Kx)_u=d_S(u)+1/2.
El predicado entero activado coincide exactamente con el de A.
K es simétrico como matriz, por lo que el dual de max Σx en la caja
con range_V(Kx)≤D=s/2 es

    OPT_K,V=min_{Σμ=0} (s/4)||μ||₁+Σ_v(1−(Kμ)_v)_+.         (K1)

La derivación es §1 reemplazando A por K, no una supuesta invariancia de F4.
Bajo complemento tomar μ_bar=−μ: K_bar μ_bar=Kμ para μ balanceado.
Esto transporta exactamente cada certificado dual.

La diagonal no resuelve el control activado: el LP de TODO V todavía puede
dar menos masa que el halving entero. En la estrella vale 14/5<3.

### 8.2 Control activado y su dual distinto

Con m=|V| y h=s/4, un LP de activación Big-M usa x∈[0,1]^V y c libre:

    Kx−c1 ≤ h1+m(1−x),
    −Kx+c1 ≤ h1+m(1−x).                                    (K2)

Para x binario, las filas seleccionadas imponen spread≤s/2;
un centro dentro del rango de los grados seleccionados deja factibles
las filas no seleccionadas con esta holgura m. Los grados seleccionados
son enteros, de modo que esto equivale a spread≤floor(s/2).
(K2) es una relajación SUPERIOR del problema entero, a diferencia de (K1).

Con y,z≥0, μ=y−z balanceado y ν=y+z≥|μ|, el dual inicial es
(h+m)Σν+Σ_v(1−(Kμ)_v−mν_v)_+.
Cada coordenada de ν tiene pendiente h mientras el término positivo está
activo y h+m después: no decrece. Se puede tomar ν=|μ|. Queda

    OPT_K,act=min_{Σμ=0}(h+m)||μ||₁+
                     Σ_v(1−(Kμ)_v−m|μ_v|)_+.              (K3)

Este LP también es exactamente simétrico por complemento (c_bar=Σx−c).
La equivalencia entera NO certifica que su solución fraccional se redondee.
No se usa el valor de (K2) como retención realizable.

### 8.3 Predicciones manuales y certificados racionales

Estrella K₁,₃: por simetrización de sus tres hojas, x=(a,b,b,b).
range(Kx)=|5b−a|/2. La condición de halving es |5b−a|≤2,
por lo que a+3b≤(8a+6)/5≤14/5. Se alcanza con a=1,b=3/5.
Dual: μ=(6/5,−2/5,−2/5,−2/5), Kμ=(−3/5,1,1,1),
costo (1/2)(12/5)+(8/5)=14/5. El complemento comparte primal y dual
transportados: c_bar=Σx−c y μ_bar=−μ.

Bimodal triángulo con hojas: simetrizar simultáneamente los tres pares
centro-hoja permite x_high=a,x_low=b. El rango es (3a+b)/2.
La condición es 3a+b≤2. Entonces 3a+3b≤2+2b≤4,
alcanzado en a=1/3,b=1. Dual μ_high=2/3, μ_low=−2/3:
Kμ_high=1,Kμ_low=1/3; costo 2+2=4.
El LP antiguo de A daba 3 y el entero da 4.
La simetrización es legítima porque el conjunto factible LP es convexo
e invariante por los automorfismos, y el objetivo también lo es.

### 8.4 Cuánto cambia la relajación: cota sin F chico

range(Ax) y range(Kx) difieren en a lo sumo range(x)/2≤1/2.
Si x es factible para una de las matrices con D=s/2>0,
la otra tiene rango≤D+1/2. Multiplicar x por D/(D+1/2)=s/(s+1)
lo hace factible para la otra. Por tanto

    s/(s+1) OPT_A,V ≤ OPT_K,V ≤ (s+1)/s OPT_A,V,
    |OPT_K,V−OPT_A,V|≤m/(s+1).                              (K4)

En spread grande el cambio es pequeño en retención normalizada.
La ventaja de K es reparar exactamente la simetría; (K4) impide presentar
esa reparación sola como una mejora uniforme de ε_L bajo F chico.

### 8.5 Redondeo correlacionado dentro de clases: filas seleccionadas

Usar las clases W_k y cuotas r_k de §3, tamaño exacto T=Σr_k>0.
Los r_k-subconjuntos de cada clase se eligen independientemente ENTRE clases;
dentro de una clase las inclusiones están correlacionadas por la cuota fija.
Sólo considerar u∈W_k con r_k>0, porque los demás nunca están seleccionados.

Condicionado a u∈S, en la propia clase se muestrean r_k−1 vértices de
W_k\{u}, población n_k−1 y M_uk éxitos; en las otras clases no cambia nada.
Escribir n'_{uj}=n_j−1_{j=k}, r'_{uj}=r_j−1_{j=k}.
La media de d_S(u) condicionada a u∈S es

    b_u=Σ_j M_uj r'_{uj}/n'_{uj},                          (K5)

con aporte cero si n'=0. En particular, si n_k>1,

    b_u=z_u−[M_uk/(n_k−1)](1−θ_k).

Así E[(K1_S)_u | u∈S]−(Kx)_u
=(1−θ_k)[1/2−M_uk/(n_k−1)], que puede tener ambos signos.
No se cambia Kx por un grado realizado sin pagar este término.

Para cada u elegible definir soporte condicional exacto

    l_u=Σ_j max(0,r'_{uj}−n'_{uj}+M_uj),
    h_u=Σ_j min(r'_{uj},M_uj),

y q_u^sel=Σ_j min(r',n'−r',M,n'−M), τ_u=√[(q_u^sel/2) ln(4T)].
Poner I_u=[l_u,h_u]∩[b_u−τ_u,b_u+τ_u].

**Condición suficiente (prueba escrita):**

    T≥ρ_L m,   max_u sup I_u−min_u inf I_u≤floor(s/2).      (K6)

El bound condicional de Hoeffding de §4 da fallo ≤1/(2T) para cada u
condicionado a u∈S. Multiplicar por P(u∈S)=θ_k y sumar: Σ_u θ_k=T,
por lo que el fallo total de alguna fila SELECCIONADA es ≤1/2.
Intersectar con el soporte exacto no agrega fallos. Con probabilidad ≥1/2,
todas las filas seleccionadas quedan en sus I_u y (K6) da el halving.
Si q=0, la fila es determinista; la misma conclusión vale sin probabilidades.
Si ya range de los soportes exactos≤D, TODAS las selecciones de esas cuotas sirven.

Forma con margen: range(b)≤D−ηs y 2max τ≤ηs basta, aunque el clipping
por soportes puede dar una condición más fuerte. Retención y dependencia
de L se mantienen como en §4: L fijo, ρ_L=(1+ε_L)/2 y
sup_L L ln(1+ε_L)=∞; disponibilidad uniforme todavía abierta.

### 8.6 Dos redondeos concretos, sin exclusiones

Bimodal: cuotas high=1, low=3. Retención 4/6. Cada centro seleccionado
tiene grado 1; cada hoja tiene grado 0 o 1. Soportes [1,1] y [0,1].
TODAS las tres selecciones posibles tienen spread 1.
Es exactamente la marginal high=1/3,low=1 del óptimo LP_K.
Así este redondeo de cuotas resuelve el bimodal sin las exclusiones
que se usaron en la primera entrega B.

Estrella: cuota centro=1, hojas=2. Retención 3/4, grado del centro 2
y de las hojas seleccionadas 1. TODAS las tres selecciones tienen spread 1.
La cuota de hojas redondea 9/5 hacia arriba a 2; no se pretende que el LP
con control todo V quede factible después del redondeo: sólo se controla S.
Las mismas selecciones en el complemento tienen el mismo spread.

Estas son garantías para esos hosts, no una prueba de disponibilidad general.
Si se permiten exclusiones arbitrarias y cuotas completas, (K6) vuelve a ser
equivalente a P_L, como §5: **Reducción**. Restringir exclusiones y producir
cuotas que cumplan (K6) bajo F chico sigue siendo el abierto real.

### 8.7 Corrección del registro Executor anterior

Se ejecutó ejecutar.mjs COMPLETO con pruebas-agenticas.json vigente,
sin --fijar ni --aceptar. La config tenía casos:[] y mutaciones:[].
El runner pudo iniciar y creó actual.json con resultados:[] (cero casos);
preservó la corrida en resultados/intentos/2026-10-08T16-09-59.387Z-9944.
Después la compuerta ya no señala falta de actual.json: señala falta de baseline.
Códigos y logs en executor-vigente.json, ejecutar-vigente.log y compuerta-vigente.log.
No es ejecución de los tres controles anteriores ni aceptación de una suite.
El faltante anterior de actual.json se debía a que no había corrido ese runner;
no se atribuye únicamente a aprobaciones. Baseline sigue ausente, sin PASS.


### 8.8 Simetría del certificado condicionado completo

Con las mismas selecciones y cuotas transportadas por k↦m−1−k,
d_bar,S(u)=T−1−d_S(u) para u∈S. Por tanto

    b_bar,u=T−1−b_u,
    (l_bar,u,h_bar,u)=(T−1−h_u,T−1−l_u),
    q_bar,u=q_u,   τ_bar,u=τ_u,   I_bar,u=T−1−I_u.

La identidad de q también se verifica por cada clase: M se cambia por
n'−M, y el mínimo de los cuatro argumentos se conserva.
Luego (K6) es exactamente simétrico por complemento, a diferencia del
certificado anterior de medias no condicionadas sobre todo W.
Esta simetría se prueba sobre el objeto seleccionado y con T fijo.

El redondeo de los ejemplos puede perder factibilidad del LP sobre TODO V:
la estrella redondeada tiene rango(K1_S) sobre V igual a 3/2>1,
pero rango sobre S igual a 1. No se confunde un certificado condicionado
con conservación de factibilidad del LP original.


### 8.9 Evidencia final K y límites de aceptación

Instrumento nuevo: selector_k.py; reutiliza únicamente los helpers independientes
de selector_mixto.py propios de B, no el código de F4.
Los predicados nuevos se controlaron en 75 grafos etiquetados de n=1..4:
150 comparaciones LP/complemento (todo V y activado), y el bound (K4).
Se comprobaron además las dos predicciones de COORD con duales Fraction exactos
y soluciones LP numéricas concordantes, tanto en el host como en su complemento.

Cuotas: 931 perfiles, 2.375 leyes de grado condicionado exactas contrastadas
por enumeración de sus selecciones, incluyendo sus soportes y el transporte
por complemento. De esos perfiles, 767 satisficieron la condición suficiente;
se verificó existencia de selección válida en cada uno. Esos conteos no son
una estimación de disponibilidad asintótica. Se usaron carriers V y V\{0},
no se afirma un barrido de todos los carriers.

Las tres selecciones del bimodal con cuotas (1,3), y las tres de la estrella
con cuotas (1,2), tuvieron todas spread 1; certificados sin exclusiones.
La corrida final dio código 0 y tardó 1,209 segundos de cálculo.
Registro: ejecucion-k-final.json y controles-k-review.log.
Datos: K_resultados/controles.json. La repetición final fue necesaria por
una corrección de review (generador común y menor nesting), no por limpiar
un resultado fallido ni por volver a correr los controles viejos de B.

Roles de K registrados en K_resultados/roles.json. Se ejecutó ejecutar.mjs
sin --fijar/--aceptar con pruebas-k.json: código 1, actual.json creado con
cero casos porque casos:[]; compuerta código 2 por baseline ausente.
La ejecución con la config B original quedó aparte en resultados/executor-vigente.json,
también con ejecutar=1, compuerta=2 y cero casos. No hay cobertura aportada
por esas corridas vacías. Los controles matemáticos aquí declarados proceden
de la ejecución directa registrada, no de una suite aceptada.

Delta/certificar/trazabilidad: código 1, propuestas sin aprobar.
Trazabilidad K conserva un faltante: requisito sin caso negativo separado;
el caso conjunto internamente controla también contraejemplos y bordes,
pero eso no elimina la señal del validador. Mutación propuesta, no ejecutada.
**Sin PASS, baseline fijado ni aprobaciones.** No se atribuye la falta histórica
de actual.json sólo a aprobaciones: faltaba ejecutar el runner, y ahora sí corrió.

Review ampliada a selector_k.py y registrar_k.py, con correcciones verificadas,
en code-review-2026-10-08.md. Hashes al cierre en K_resultados/cierre.json.
Nuevos controles pequeños, un proceso y opciones HiGHS de un hilo.
La sesión 97781 del cierre de review terminó con código 0; procesos propios vivos: ninguno.

**Veredicto matemático:** K repara la simetría de la relajación; por sí solo
no aporta disponibilidad ni retención uniforme desde F chico. El criterio
condicionado sí mejora el instrumento de cuotas y redondea los dos ejemplos
sin exclusiones. Su disponibilidad uniforme y la tasa ε_L siguen abiertas.
La versión con exclusiones arbitrarias permanece Reducción equivalente a P_L.
Se conserva la etiqueta sin gate independiente.


## 9. Caracterización exacta del umbral OPT_K=m/2 y déficit cuantitativo

**Procedencia:** Codex, continuación B del 08/10/2026.
**Etiqueta:** derivación algebraica de esta sesión, **sin gate externo**.
No se declara novedad. Por instrucción de COORD y memoria local disponible
(0,39 GB informados), este bloque usa sólo álgebra y lectura:
no se ejecutaron controles, solvers ni pruebas nuevas. No hay cambios de código.
Los registros de §8.9 conservan su veredicto real; no validan experimentalmente
esta sección, no hay PASS ni aceptación de baseline.

### 9.1 Notación y existencia del mínimo dual

Sea G de orden m, con grados d_v, a=min d_v, b=max d_v y s=b−a>0.
K=A+I/2, h=s/4. Se conserva el LP sobre TODO V de §8:

    OPT_K = max {Σx_v : 0≤x≤1, rango_V(Kx)≤s/2}
          = min_{Σμ_v=0} J(μ),
    J(μ) = (s/4)||μ||_1 + Σ_v(1−(Kμ)_v)_+.

El punto x=1/2 es factible: Kx=(d+1/2)/2 y su rango es s/2.
Por tanto OPT_K≥m/2. El primal es factible y acotado; se aplica dualidad LP.
Además J(μ)≥(s/4)||μ||_1 y J(0)=m. El mínimo dual se alcanza en
un conjunto cerrado y acotado, porque s>0. No se usa un ínfimo sin certificado.

Escribimos μ=μ^+−μ^−, con ambas partes no negativas, y

    M=Σμ^+=Σμ^−,   ||μ||_1=2M,
    D(μ)=Σ_v(b−d_v)μ_v^+ + Σ_v(d_v−a)μ_v^−
         =sM−d^Tμ ≥0,
    R(μ)=||1−Kμ||_1 ≥0.

D mide masa fuera de los grados extremos, ponderada por distancia de grado;
R es un residuo sobre TODAS las filas, no sólo sobre el soporte de μ.

### 9.2 Identidad exacta de déficit

Para t=Kμ, la identidad (1−t_v)_+=(1−t_v+|1−t_v|)/2 da

    J(μ)−m/2 = (s/4)||μ||_1 − (1/2)Σt_v + R(μ)/2.

Como K es simétrica, K1=d+1/2 y Σμ=0,

    Σt_v = 1^TKμ = d^Tμ.

Sustituyendo ||μ||_1=2M se obtiene, para TODO μ balanceado,

    (K7)  J(μ)−m/2 = [D(μ)+R(μ)]/2.

En particular, si Δ=OPT_K−m/2,

    (K8)  2Δ = min_{Σμ=0} [D(μ)+||1−Kμ||_1].

Es una igualdad, no sólo una cota de estabilidad. Un certificado arbitrario
μ da Δ≤[D(μ)+R(μ)]/2; un minimizador da igualdad. Obtener un exceso
uniforme requiere una cota INFERIOR del mínimo, no exhibir un dual costoso.

### 9.3 Necesidad y suficiencia: candidato de COORD

Para s>0, son equivalentes:

1. OPT_K=m/2.
2. Existe μ balanceado tal que Kμ=1, μ_v>0 sólo si d_v=b y
   μ_v<0 sólo si d_v=a.

**Necesidad.** Tomamos un minimizador dual. Por (K7), Δ=0 obliga a
D=R=0. R=0 da Kμ=1. Cada sumando de D es no negativo, de modo que
la parte positiva se soporta en grado máximo y la negativa en grado mínimo.

**Suficiencia.** Ese μ tiene D=R=0, luego J(μ)=m/2 por (K7).
El punto primal x=1/2 y la cota dual coinciden.

La masa positiva NO es una condición adicional independiente:
necesariamente

    (K9)  m=Σ(Kμ)_v=d^Tμ=sM,   M=m/s.

Ésta es también la complementariedad con x=1/2, que está en el interior
de cada restricción de caja: la estacionariedad exige Kμ=1; los
multiplicadores positivos/negativos sólo pueden usar las filas superior/inferior
activas de Kx, que son exactamente los grados máximo/mínimo.
La identidad (K7) proporciona la versión cuantitativa de esa complementariedad.

Por complemento, K_bar=J−K y μ_bar=−μ conserva K_bar μ_bar=1.
Los grados extremos intercambian su papel, y D, R, M y Δ se conservan.
La caracterización es exactamente simétrica por complemento.

### 9.4 Versión cuantitativa cerca de m/2

Sea μ balanceado con J(μ)≤OPT_K+η, η≥0, y C=2(Δ+η).
La identidad (K7) implica

    D(μ)+R(μ)≤C.

Además, sumando el residuo y usando d^Tμ=sM−D,

    |m−sM+D|≤R,
    (K10)  |sM−m|≤D+R≤C.

Luego |M−m/s|≤C/s. Para γ>0,

    Σ_{b−d_v≥γ} μ_v^+ + Σ_{d_v−a≥γ} μ_v^− ≤ D/γ ≤ C/γ.

Para grados enteros, γ=1 acota TODA la masa de signos fuera de sus
extremos por C. También, para κ>0,

    #{v : |1−(Kμ)_v|≥κ} ≤ R/κ ≤ C/κ.

No se reemplazan estos bounds por una afirmación de cercanía uniforme
coordenada a coordenada. Son medidas de masa y un residuo L1.

La versión relativa exacta, para ε≥0, es

    (K11) OPT_K≤(1/2+ε)m
           ⇔ existe μ balanceado con D(μ)+R(μ)≤2εm.

El sentido directo usa un minimizador; el inverso usa (K7).
Si ε<1/2, ese certificado tiene M≥m(1−2ε)/s>0. Normalizando cada
parte de μ por M, la suma de sus masas fuera de distancia γ satisface

    masa normalizada fuera de extremos
       ≤ 2εs/[γ(1−2ε)].

Así, Δ=o(m) controla R/m y la masa M a escala m/s;
no garantiza por sí sola concentración normalizada en los grados exactos
cuando s crece. Sí la garantiza fuera de una franja γ=ζs,
para cualquier ζ>0 fijo, si ε→0. Se conserva explícitamente esa escala.

### 9.5 Test manual n=8 y familia que lo explica

Tomamos H=K4, L=I4 y un bipartito cruzado 2-regular.
Los grados son 5 en H y 2 en L, con s=3. Sea

    μ_H=2/3,   μ_L=−2/3.

Está balanceado, M=8/3=m/s, y para cada vértice:

    (Kμ)_H = 3(2/3)+2(−2/3)+(1/2)(2/3)=1,
    (Kμ)_L = 2(2/3)+(1/2)(−2/3)=1.

Los signos están en los extremos, D=R=0. Por tanto OPT_K=4 exactamente:
x=1/2 da 4 y J(μ)=(3/4)(16/3)=4 da la misma cota superior.
Esta comprobación es manual; no se informa una corrida de solver.

Se generaliza a m=2t, t par≥2: H=K_t, L=I_t y bipartito cruzado
t/2-regular. Los grados son 3t/2−1 y t/2, s=t−1. Con

    μ_H=2/(t−1),   μ_L=−2/(t−1),

ambos tipos de fila dan

    (Kμ)_H = [t−1−t/2+1/2]·2/(t−1)=1,
    (Kμ)_L = [t/2−1/2]·2/(t−1)=1.

Así OPT_K=m/2 en toda esta familia. A la vez H y L son inducidos
regulares de tamaño t, por lo que F(G)≥m/2. Esta familia queda fuera
de F chico asintótico; no es un contraejemplo a una mejora bajo F≤L ln m.

### 9.6 Alcance para el frente F chico

La caracterización y (K8) identifican el obstáculo exacto del LP:
un potencial firmado balanceado, casi soportado en grados extremos a la
escala pertinente, cuyo K-potencial vale casi 1 en L1 sobre todo V.
Una mejora Δ≥ε_L m equivale a excluir TODOS los certificados con
D+R<2ε_L m. No se deduce esa exclusión desde F chico en esta sección.

La familia anterior muestra que la igualdad puede coexistir con F lineal.
No prueba que todo certificado de igualdad fuerce F lineal, ni que F chico
impida certificados aproximados. Tampoco se transfiere una mejora del
LP sobre todo V a redondeo o retención de un conjunto inducido:
esos objetos siguen siendo distintos, como consta en §8.

**Registro del bloque:** caracterización necesaria/suficiente y déficit exacto
derivados por álgebra; ejemplo y familia comprobados manualmente.
Sin controles nuevos por la instrucción vigente, sin gate externo,
sin novedad declarada, sin Git y sin modificar la aceptación de pruebas.


## 10. Paridad del certificado único y cotas mediante K inversa

**Procedencia:** Codex, continuación B del 08/10/2026.
**Etiqueta:** derivación algebraica de esta sesión, **sin gate externo**.
Sólo álgebra y lectura según instrucción vigente: sin corridas ni solvers,
sin cambios de código, sin novedad declarada. No cambia la aceptación de pruebas.

### 10.1 Invertibilidad y coordenadas no nulas

Sea M0=I+2A=2K. Es una matriz entera y M0≡I (mod 2).
Por tanto q=det(M0) es impar y no nulo. La identidad polinómica de la
adjunta da adj(M0)≡adj(I)=I (mod 2). Definamos

    z=adj(M0)1.

Cada z_v es un entero impar, luego nunca cero. La única solución de Kμ=1 es

    (K12) μ0=K^−1 1=2z/q.

Cada numerador 2z_v es dos veces un impar. Incluso después de reducir
la fracción, su denominador es impar y su numerador tiene exactamente
un factor 2. En particular TODAS las coordenadas de μ0 son no nulas.
El signo de μ0_v es el de z_v/q; no se supone q positivo.

### 10.2 Fórmula explícita y consecuencias de la igualdad

Por §9, para s>0,

    (K13) OPT_K=m/2
       ⇔ Σμ0_v=0 y D(μ0)=0
       ⇔ Σz_v=0 y
          z_v/q>0 sólo en grado b,
          z_v/q<0 sólo en grado a.

Aquí D se define por la misma suma no negativa de §9, incluso cuando
su argumento no es balanceado. Su identidad D=sM−d^Tμ se usa
únicamente para argumentos balanceados.

Como μ0 no tiene ceros, (K13) obliga a que TODOS los vértices estén
en los grados extremos. Hay exactamente dos grados distintos, a<b:
ambos signos aparecen por balance y ninguna coordenada es cero.
Además Σz_v es la suma de m enteros impares. Si es cero, m es par.
Así:

    (K14) m impar o al menos tres grados distintos
           ⇒ OPT_K>m/2   (para s>0).

Las condiciones "m par y dos grados" son NECESARIAS, no se declaran
suficientes: aún deben verificarse balance y signos en (K13).
La masa positiva sigue siendo m/s, como en (K9).
Si falla el criterio (K13), el mínimo alcanzado de (K8) es positivo.

### 10.3 Certificado constante en cada clase: bloques regulares

Supongamos igualdad y que μ0 toma un valor constante por clase de grado:
p>0 en H={d=b}, y −r<0 en L={d=a}. Sean h=|H|, l=|L|.
Entonces hp=lr=m/s, por lo que

    p=m/(sh),   r=m/(sl).

Para u∈H, escribamos a_u=|N(u)∩H| y c_u=|N(u)∩L|;
a_u+c_u=b. La ecuación Kμ0=1 es

    p(a_u+1/2)−r c_u=1,
    a_u=(1+rb−p/2)/(p+r).

El segundo miembro no depende de u: G[H] es regular.
Para u∈L, escribamos a_u=|N(u)∩L| y c_u=|N(u)∩H|;
a_u+c_u=a. Ahora

    p c_u−r(a_u+1/2)=1,
    a_u=(pa−r/2−1)/(p+r).

También G[L] es regular. Los grados cruzados son constantes por clase,
y h c_H=l c_L por doble conteo. En particular,

    (K15) F(G)≥max(h,l)≥m/2.

Esto explica la familia de §9.5. La conclusión depende de que μ0
sea constante por clase: con coordenadas variables, las ecuaciones
fijan sumas PONDERADAS de vecinos y no sus cantidades. No se extrapola
(K15) al certificado variable ni se deduce aquí que toda igualdad
sea incompatible con F chico.

### 10.4 Cota cuantitativa con normas de K inversa

Sea c=||K^−1||_{1→1}, la máxima suma absoluta de una columna.
Sea D0=D(μ0), B0=|Σμ0_v| y U=||μ0||_∞>0.
Para μ balanceado, ponemos e=1−Kμ y R=||e||_1.
Como μ−μ0=−K^−1 e,

    ||μ−μ0||_1≤c R.

La función por coordenada que define D tiene pendientes −(d_v−a)
y b−d_v, de valor absoluto ≤s; por tanto

    D0≤D(μ)+s||μ−μ0||_1≤D(μ)+scR
       ≤max(1,sc)[D(μ)+R].

Además, por simetría de K^−1,

    Σμ0_v=1^TK^−1 e=μ0^T e,
    B0≤U R≤U[D(μ)+R].

Tomando el mínimo exacto de (K8) obtenemos

    (K16) 2Δ ≥ max{ D0/max(1,sc), B0/U },
           Δ=OPT_K−m/2.

La cota es positiva SI Y SÓLO SI falla (K13):
si D0=B0=0 hay igualdad; si alguno es positivo, (K16) la excluye.
Así convierte el certificado único en un test algebraico completo,
pero su magnitud depende de K^−1. No es un bound uniforme desde F chico.

Para un certificado μ η-óptimo, §9 también da directamente

    ||μ−μ0||_1≤2c(Δ+η).

Un exceso pequeño sólo fuerza proximidad fuerte al certificado único
si la norma inversa permite esa escala. No se omite el factor c.

### 10.5 Versiones enteras y límite de la ventaja estricta

Sea Q=||adj(M0)||_{1→1}; entonces c=2Q/|q|.

Si hay un vértice de grado intermedio, las distancias a ambos extremos
son enteros ≥1. Su aporte a D0 es ≥|μ0_v|≥2/|q|. De (K16),

    (K17) Δ≥1/max{|q|,2sQ}.

La misma cota vale si algún signo de μ0 es incompatible con el extremo:
su aporte es s|μ0_v|≥2/|q|, pues s es un entero positivo.
Estas son cotas suficientes; no se presentan como la mejor estimación.

Si m es impar, Σz_v es impar y |Σz_v|≥1. Como
B0/U=|Σz_v|/max_v|z_v|,

    (K18) Δ≥1/[2 max_v|z_v|].

Más generalmente, si Σz_v≠0, se conserva la cota exacta
Δ≥|Σz_v|/[2 max_v|z_v|].

Los denominadores y adjuntas pueden ser grandes. Por Hadamard,

    |q|≤Π_v sqrt(1+4d_v)≤(4m−3)^(m/2).

Cada cofactor, aplicando Hadamard a sus m−1 filas restringidas, tiene
valor absoluto ≤(4m−3)^((m−1)/2); por tanto
Q≤m(4m−3)^((m−1)/2). Son bounds elementales muy groseros.
En particular (K17)–(K18) pueden certificar sólo una ventaja minúscula,
sin proporcionar Δ≥ε_L m ni la tasa que necesita el halving.

**Alcance:** igualdad completamente caracterizada por el vector racional
único (K12), restricciones de paridad verificadas por álgebra,
regularidad de bloques sólo bajo constancia por clase, y déficit acotado
mediante normas inversas. No hay conclusión nueva bajo F chico,
no hay ejecución experimental de este bloque ni gate externo.


## 11. Filtro por sustitución: el margen LP uniforme suficiente ya implica #82

**Procedencia:** Codex, continuación B del 08/10/2026, propuesta de COORD.
**Etiqueta:** derivación algebraica de esta sesión, **sin gate externo**.
Sólo álgebra, sin código, controles ni solvers. No se declara novedad.
Este filtro se resuelve antes de continuar la estabilidad de K inversa.

### 11.1 Sustitución y regularidad inducida

Sea t par≥2 y Q_t el grafo de §9.5: altos K_t, bajos I_t,
cruce t/2-regular. Sustituimos CADA vértice por el mismo grafo G
de orden n≥1; entre dos módulos ponemos todas las aristas o ninguna
según Q_t. Denotemos el resultado H, m=2tn, y s_G=b_G−a_G.

Para todo conjunto S que induce un regular en H, fijemos un módulo.
Todos sus vértices seleccionados reciben el mismo número de vecinos
seleccionados externos al módulo. Por tanto su grado interno es constante,
y su intersección no vacía con S induce un regular en G. Cada módulo
aporta a lo sumo F(G). Así, sin hipótesis sobre G,

    (K19) F(H)≤2tF(G).

Los grados de una copia de v∈G son

    altos: (3t/2−1)n+d_G(v),
    bajos: (t/2)n+d_G(v).

Como s_G≤n−1 y (t−1)n≥n, todos los grados altos son mayores que
todos los bajos. El spread total es exactamente

    (K20) s_H=(t−1)n+s_G>0.

El grado máximo está en módulos altos con d_G=b_G;
el mínimo, en módulos bajos con d_G=a_G.

### 11.2 Dual constante por módulo: cálculo exacto de D y R

Sea K_H=A_H+I/2 y pongamos

    α=2/[(t−1)n],
    μ=+α en cada módulo alto, −α en cada módulo bajo.

Hay tn coordenadas de cada signo: μ está balanceado. Para una copia de v,

    (K_H μ)_{alto,v}
       =α[(t/2−1)n+d_G(v)+1/2]
       =1+α[d_G(v)−(n−1)/2],

    (K_H μ)_{bajo,v}
       =α[(t/2)n−d_G(v)−1/2]
       =1−α[d_G(v)−(n−1)/2].

No se supone G regular. De aquí,

    (K21) R(μ)=2tα Σ_v|d_G(v)−(n−1)/2|.

Usando los extremos correctos de H en la definición de D,

    D(μ)
      =tα Σ_v(b_G−d_G(v))
       +tα Σ_v(d_G(v)−a_G)
      =tα n s_G.

Así la propuesta de COORD para D y R es exacta.
La identidad de déficit de §9 da una cota superior, no una afirmación
de optimalidad de este dual:

    Δ_H=OPT_{K_H}−m/2 ≤ [D(μ)+R(μ)]/2,

    (K22) Δ_H/m
       ≤ s_G/[2(t−1)n]
          + Σ_v|d_G(v)−(n−1)/2|/[(t−1)n²]
       ≤ (n−1)/[(t−1)n]
       ≤ 1/(t−1).

El segundo bound usa s_G≤n−1 y
|d_G(v)−(n−1)/2|≤(n−1)/2. Para n finito es estrictamente menor
que 1/(t−1). Por tanto

    (K23) OPT_{K_H}/m ≤ 1/2+1/(t−1).

Se verifica cada igualdad sin corridas. H puede tener grados intermedios
y una ventaja estricta de §10; (K22) muestra que esa ventaja puede seguir
siendo pequeña en términos relativos.

### 11.3 Cuantificadores de la obstrucción bajo F chico

Usamos logaritmos naturales y escribimos C para la constante de F chico,
para no confundirla con el operador K.

Supongamos una sucesión n_j→∞ de grafos G_j con

    F(G_j)≤C ln n_j,   C>0 fijo.

Para CADA t par fijo≥2, los H_j construidos arriba satisfacen

    m_j=2tn_j→∞,
    F(H_j)≤2tC ln n_j≤2tC ln m_j,
    OPT_{K_{H_j}}/m_j≤1/2+1/(t−1).

Consideremos una garantía uniforme de la forma:

    para cada L suficientemente grande, existe m0(L) tal que
    todo H de orden m≥m0(L), con s_H>0 y F(H)≤L ln m,
    satisface OPT_{K_H}≥(1+ε_L)m/2, con ε_L≥0.

Si L≥2tC, la sucesión anterior cae en esa clase. Como t es fijo para
ese L y m_j→∞, se supera cualquier m0(L). Comparando cotas,

    (K24) ε_L≤2/(t−1).

No se intercambian límites: primero se fija L, luego t=t(L), y después
se deja j→∞. No se requiere uniformidad del umbral m0(L) en L.

Para L≥4C, elegimos el mayor entero par t≤L/(2C):

    t=2 floor[L/(4C)]≥2.

Entonces t−1≥L/(8C), y (K24) implica

    (K25) L ε_L≤16C  para todo L≥4C
                  en el dominio de la garantía.

Más precisamente, t−1=L/(2C)+O(1), luego

    limsup_{L→∞} L ε_L≤4C.

También L ln(1+ε_L)≤L ε_L queda acotado en esa cola.
La constante 16 no se presenta como óptima; la cota asintótica 4C
expone la escala del filtro.

### 11.4 Consecuencia lógica y límites

La negación de #82, f(n)/ln n→∞, proporciona exactamente una sucesión
como la anterior: hay C finito y órdenes n_j→∞ con f(n_j)≤C ln n_j,
y tomamos grafos minimizadores G_j.

Por contraposición, una garantía LP uniforme como la de §11.3 con
L ε_L no acotado cuando L→∞ (también si L ln(1+ε_L) es no acotado
en esa cola) YA IMPLICA #82. No necesita redondeo ni endgame:
el filtro descarta directamente toda sucesión hipotética con F chico.

No toda mejora positiva del LP implica #82. Un margen ε_L=O(1/L)
es compatible con este filtro. Tampoco sirve inflar ε_L en valores
pequeños de L cuya clase pudiera ser vacía: el cuantificador decisivo
es no acotación en la cola L→∞, no un supremum formal sobre clases vacías.
Así, la mejora LP uniforme con la tasa suficiente no es un escalón
lógicamente más débil que #82.

Este argumento no calcula ni refuta el halving ENTERO. Las restricciones
del LP se imponen sobre todo V; el selector entero sólo sobre el conjunto
seleccionado. La cota dual (K22) no da una cota superior de la retención
entera, ni prueba que la sustitución impida seleccionar una mitad mejor.

**Registro:** K19–K25 derivados algebraicamente, con cuantificadores
explicitados. Se mantiene el frente K=A+I/2 como diagnóstico de relajación;
el margen uniforme suficiente queda filtrado por sustitución.
Sin gate externo, sin corridas nuevas, sin PASS, sin baseline aceptado,
sin Git ni etiqueta de novedad.


## 12. Halving entero de la sustitución: módulos completos y certificado parcial

**Procedencia:** Codex, continuación B del 08/10/2026, propuesta de COORD.
**Etiqueta:** derivación algebraica de esta sesión, **sin gate externo**.
Sin corridas ni cambios de código, sin novedad declarada ni Git.
El LP sobre todo V queda como diagnóstico; no se continúa su estabilidad
para obtener un margen uniforme.

### 12.1 Spread exacto para módulos completos

En H=Q_t[G], sea W un conjunto no vacío de vértices del cociente,
y seleccionemos los módulos completos correspondientes. Cada copia de
v∈G en el módulo i tiene grado

    n d_{Q_t[W]}(i)+d_G(v).

Por tanto, EXACTAMENTE,

    (K26) spread H[S]=n spread Q_t[W]+s_G.

El presupuesto del halving del host es floor(s_H/2), con
s_H=(t−1)n+s_G. Como los grados son enteros, la admisibilidad equivale a

    2n spread Q_t[W]+s_G≤(t−1)n.

Escribamos t=2r. Como 0≤s_G<n, el máximo spread entero permitido es

    floor[(t−1)/2−s_G/(2n)]=r−1.

En consecuencia, para t par,

    (K27) S de módulos completos es admisible
          ⇔ spread Q_t[W]≤t/2−1.

Esto vale también cuando s_G=0. No se usan restricciones del LP.

### 12.2 t=4: máximo cuatro, para C8 y para dos K2,2

El cruce es 2-regular entre cuatro altos y cuatro bajos.
Para t=4, (K27) exige spread≤1 en Q_4[W].
Los cuatro altos solos inducen K4, y los cuatro bajos solos I4:
ambas selecciones son admisibles y tienen cuatro módulos.

Demostramos que ningún W de cinco o más módulos es admisible.
Sean h altos y l bajos seleccionados, E aristas cruzadas seleccionadas.
El grado de un alto es h−1 más su grado cruzado; el de un bajo
es su grado cruzado. Basta analizar h+l≥5.

- h=4, l≥1: cada bajo tiene grado 2 y E=2l.
  El promedio de grados altos es 3+l/2>3.
  Luego algún alto tiene grado≥4, y el spread es≥2.

- h=3, l≥2: cada bajo tiene grado 1 o 2, porque falta un solo alto.
  Si algún bajo tiene grado 1, spread≤1 exigiría que TODOS los altos
  tengan grado≤2; su base ya es 2, así E=0, contradiciendo E≥l.
  Si todos los bajos tienen grado 2, E=2l≥4: entre tres altos alguno
  tiene al menos dos vecinos bajos y grado≥4, frente al grado bajo 2.

- h=2, l≥3: cada alto tiene al menos un vecino bajo seleccionado,
  pues hay como máximo un bajo excluido. Su grado es≥2.
  Además E≤4. Como l≥3, algún bajo tiene grado≤1.
  Si hay un bajo de grado 0, el spread ya es≥2.
  En otro caso todos los bajos tienen grado≥1; spread≤1 exige altos
  de grado≤2, luego grado cruzado≤1 y E≤2, contradiciendo E≥l≥3.

- h=1, l=4: el alto tiene grado 2, dos bajos tienen grado 0,
  y el spread es 2.

No hay otro caso: h=0 no permite cinco módulos y h≤4,l≤4.
La prueba no depende de cómo se distribuye el cruce 2-regular.
Por tanto vale tanto para C8 como para dos K2,2:

    (K28) máximo de módulos completos admisibles =4,
          máximo de vértices por este método =4n=m/2.

### 12.3 Compatibilidad exacta para módulos parciales: SUST-w

Ahora seleccionemos U_i dentro del módulo i, con tamaño w_i.
Para i activo (w_i>0), denotemos por a_i,b_i los grados mínimo/máximo
del inducido G[U_i], y pongamos

    c_i=Σ_{j∈N_Q(i)} w_j.

Los grados reales en el módulo i son c_i+d_{G[U_i]}(v).
Por tanto la condición necesaria y suficiente del halving es

    (K29) max_{i activo}(c_i+b_i)
          −min_{i activo}(c_i+a_i)≤floor(s_H/2).

Retención>1/2 equivale, adicionalmente, a Σw_i>tn.
Tamaños y perfiles deben ser REALIZABLES por subconjuntos del MISMO G:
no basta resolver una desigualdad con extremos internos inventados.

Ésta es la compatibilidad de perfiles de SUST-w aplicada al halving.
Si todos los U_i son regulares de grado e_i, a_i=b_i=e_i;
la condición se reduce al rango de e_i+c_i. Para regularidad exacta
de H[S], ese rango debe ser cero. Para el halving se admite el
presupuesto positivo floor(s_H/2). La fórmula no afirma disponibilidad
de los perfiles ni resuelve el problema bajo F chico.

### 12.4 Certificado positivo explícito: la barrera de módulos completos falla

Tomemos G=I_n, n≥4, de modo que s_G=0 y s_H=3n.
Seleccionemos los cuatro módulos altos completos, y en cada módulo
bajo un subconjunto de tamaño y=floor(n/4). Todos los perfiles internos
son regulares de grado cero. Como el cruce es 2-regular, los grados son

    altos: 3n+2y,
    bajos seleccionados: 2n.

El spread real es n+2y≤floor(3n/2), así el halving es válido y

    |S|=4n+4y>4n=m/2.

Para 4|n, y=n/4 y |S|/m=5/8, con igualdad en el presupuesto.
Para n=4, son 20 vértices de un host de 32, grados 14 y 8,
spread 6=s_H/2. Son cálculos algebraicos, no una corrida.

El certificado vale para C8 y para dos K2,2, e incluso cualquier cruce
2-regular. NO se declara que 5/8 sea el óptimo del selector parcial.
Además F(H)≥4n por los cuatro módulos bajos completos; este ejemplo
tiene F lineal y no prueba una mejora bajo F chico.

También hay un certificado explícito con G=K_n: seleccionemos los
cuatro módulos bajos completos y y=floor(n/4) vértices en cada alto.
Los grados son

    altos seleccionados: (y−1)+3y+2n=2n+4y−1,
    bajos: (n−1)+2y.

El spread es n+2y≤floor(3n/2) y la misma retención 5/8 se alcanza
para 4|n. Aquí los cuatro módulos altos completos ya forman K_{4n},
así también F es lineal.

### 12.5 Qué perfil compra el excedente en un G general

Para un G arbitrario, seleccionemos todos los altos completos y la misma
copia de U⊆V(G) en cada bajo. Sea y=|U|>0, y a_U el grado mínimo
de G[U]. Los grados altos recorren

    [3n+2y+a_G, 3n+2y+b_G],

y los bajos recorren

    [2n+a_U, 2n+b_U].

El intervalo alto está estrictamente por encima del bajo:
3n+2y+a_G−(2n+b_U)≥n+y+1>0, porque b_U≤y−1.
Por tanto el spread es EXACTAMENTE

    n+2y+b_G−a_U.

Esta selección, que retiene (4n+4y)/(8n)>1/2, es admisible si y sólo si

    (K30) 2y+b_G−a_U≤floor[(n+s_G)/2].

Ésta identifica un perfil concreto suficiente, sin exigir U regular:
un tamaño y y un grado mínimo interno a_U que compensen el exceso
de grado de los módulos altos completos. El certificado I_n cumple
(K30) con a_U=b_G=0 y y=floor(n/4).

La versión inversa, bajos completos y la misma copia de U en los altos,
tiene intervalos altos [2n+3y+a_U,2n+3y+b_U] y bajos
[2y+a_G,2y+b_G]. Los altos están estrictamente por encima
(la diferencia mínima es≥n+y+1); su spread es

    2n+y+b_U−a_G.

Es admisible si y sólo si

    (K31) y+b_U−a_G≤floor[(s_G−n)/2].

El certificado K_n cumple (K31): b_U=y−1, a_G=n−1.
Las dos condiciones son realizaciones particulares de (K29),
no condiciones necesarias para todas las selecciones parciales.

**Resultado del filtro entero:** el máximo cuatro de módulos completos
está probado por conteo para ambos cruces; un certificado parcial explícito
lo supera hasta 5/8 en dos familias. Así, usar (K28) como una barrera del
selector entero sería un contraejemplo de método. La compatibilidad exacta
(K29), y los perfiles concretos (K30)–(K31), dejan identificado qué compra
retención extra. No se afirma disponibilidad bajo F chico ni se declara
resuelto el halving. Sin gate externo ni nueva ejecución experimental.


## 13. Ambos lados parciales: mecanismo central y puente con el endgame

**Procedencia:** Codex, continuación B del 08/10/2026, propuesta de COORD.
**Etiqueta:** derivación algebraica de esta sesión, **sin gate externo**.
Sólo álgebra; sin corridas, cambios de código, novedad declarada ni Git.

### 13.1 Límite de las construcciones con un lado completo

Escribamos a=a_G, b=b_G y s=b−a. K30 equivale exactamente a

    2y−a_U≤floor[(n−a−b)/2].

Como a_U≤y−1, su lado izquierdo es≥y+1; luego exige

    a+b≤n−2y−2.

K31 equivale exactamente a

    y+b_U≤floor[(a+b−n)/2].

Como b_U≥0, exige a+b≥n+2y.
Para y≥1, las dos construcciones son imposibles en toda la franja

    (K32) n−3≤a+b≤n+1.

Estas son obstrucciones de esos dos métodos, no del selector parcial
general. No se insiste en K30/K31 para tratar el caso central.

### 13.2 Fórmula exacta con X en altos, Y en bajos

En cada módulo alto seleccionamos la misma copia de X⊆V(G), |X|=x>0;
en cada bajo, la misma copia de Y⊆V(G), |Y|=y>0.
No se exige que X e Y sean disjuntos: pertenecen a módulos diferentes.
Denotemos por a_X,b_X y a_Y,b_Y sus grados internos extremos.
Los intervalos reales de grados seleccionados en H son

    altos: [3x+2y+a_X, 3x+2y+b_X],
    bajos: [2x+a_Y, 2x+b_Y].

El mínimo alto supera al máximo bajo, porque

    x+2y+a_X−b_Y≥x+y+1>0.

Por tanto, para AMBOS cruces de t=4,

    (K33) spread H[S]=x+2y+b_X−a_Y,
          |S|/m=(x+y)/(2n).

La selección mejora la mitad si x+y>n y satisface el presupuesto si

    (K34) x+2y+b_X−a_Y≤floor[(3n+s)/2].

No hace falta que X o Y induzcan regulares.
Ésta es una realización particular de la compatibilidad SUST-w de K29,
con ambos lados parciales y perfiles efectivamente realizables.

### 13.3 Qué compra el excedente

Pongamos δ=x+y−n>0 y definamos el contraste de perfiles centrados

    B(X,Y)=(a_Y−y/2)−(b_X−x/2).

Entonces el spread exacto es

    (3/2)(n+δ)−B(X,Y).

Dado que el spread es entero, K34 equivale exactamente a

    (K35) B(X,Y)≥(3δ−s)/2.

Se requieren todos los grados internos de X por debajo de b_X, y todos
los de Y por encima de a_Y: medias de grado de X/Y no sustituyen esos
extremos. La ventaja la compra ese contraste de perfiles, o el presupuesto
s del host, frente al coste 3δ/2 del excedente de tamaño.

### 13.4 Certificado positivo en el caso central a+b=n

Sea q impar≥3, n=2q. Construyamos G con un bloque alto C=K_q,
un bloque bajo B=I_q y un bipartito cruzado k-regular, k=(q+1)/2.
Tal cruce existe, por ejemplo uniendo k desplazamientos distintos
entre dos copias etiquetadas de Z/qZ.

Los grados de G son

    en C: q−1+k=(3q−1)/2,
    en B: k=(q+1)/2.

Por tanto a+b=2q=n EXACTAMENTE, y s=q−1.
K30/K31 están excluidas por K32.

Tomemos X=B (x=q). Para Y, seleccionemos todo C y cualquier subconjunto
B'⊆B de tamaño r=(q−1)/2≥1. Entonces y=q+r<n y x<n:
ambos lados son realmente parciales.

G[X] es independiente, b_X=0.
En G[Y], cada vértice de B' tiene grado k hacia C; los de C tienen
grado≥q−1≥k. Por tanto a_Y=k EXACTAMENTE, sin depender de B'.
Aplicando K33,

    spread H[S]=3q+2r−k=3q+(q−3)/2,
    floor[(3n+s)/2]=3q+(q−1)/2.

La selección es admisible con holgura 1 y retiene

    (K36) |S|/m=1/2+(q−1)/(8q)>1/2,
          tendiendo a 5/8.

Para q=3: G tiene n=6, grados 4/2 y s=2;
X tiene 3 vértices independientes, Y tiene 4 y grado mínimo 2.
En H, el máximo alto es 17, el mínimo bajo es 8, spread 9≤10;
se retienen 28 de 48 vértices, es decir 7/12.

Es un certificado algebraico explícito para ambos cruces externos,
no una corrida ni una declaración de optimalidad de K36.
F(G)≥q=n/2, por sus bloques clique e independiente. El ejemplo
tiene F lineal; no se le atribuye F chico. Demuestra que la franja
central a+b≈n no impide este mecanismo con ambos lados parciales.

### 13.5 Puente concreto con el endgame, sin disponibilidad tautológica

La fórmula identifica dos mecanismos distintos.

1. Si usamos X=Y=U, |U|=z>n/2, entonces b_X−a_Y=s_U, el spread
   de G[U]. K34 se reduce a

       (K37) 3z+s_U≤floor[(3n+s)/2],
             o s_U+3(z−n/2)≤s/2.

   No basta un halving de G con spread≤s/2: se necesita además
   una HOLGURA de 3(z−n/2) que pague la retención extra.
   Para s=0, esta construcción es imposible con z>n/2.
   Éste es un puente exacto con el endgame de spread pequeño:
   la reducción simultánea de spread debe financiar el exceso de tamaño.

2. Con X distintos de Y, K35 permite comprar el exceso mediante
   contraste de extremos internos. Cuando s es pequeño, exige
   B(X,Y)≥3δ/2−s/2, cuantificando el margen necesario.
   El certificado central anterior lo obtiene con X independiente
   y Y con grado mínimo k, usando la estructura explícita de G.
   No se deduce ese contraste de a+b≈n ni de F chico por sí solos.

Así, ya hay un mecanismo realizable que supera la mitad en el caso central;
lo que falta para el frente F chico es una implicación estructural que
produzca ese contraste cuantificado, o la holgura de K37.
No se presenta K34 como una solución por mera reformulación de disponibilidad:
se proporciona una familia concreta, y se identifica el coste exacto de
transferir un halving interno. Ninguno de los dos puentes se declara probado
bajo F≤L ln n.

**Registro:** límite K32 verificado; K33–K35 exactos; certificado central
K36 y transferencia K37 derivados por álgebra. Sin gate externo,
sin experimentos nuevos, sin PASS ni aceptación de baseline.


## 14. Nueva ronda: filtro del selector uniforme X/Y por sustitución regular

**Procedencia:** Codex, propietario B, 08/10/2026.
**Etiqueta:** derivación algebraica de esta sesión, **sin gate externo**.
Lecturas: MAPA vigente y §13. Sólo álgebra, sin código, corridas, Git,
PASS, aceptación de baseline ni aumento de etiquetas.
No se usan ejemplos con F lineal como avance.

### 14.1 Complemento y copias: qué conserva realmente el criterio

Para G de orden n, definamos el criterio de §13 para X,Y no vacíos:

    x+y>n,   x+2y+b_X−a_Y≤(3n+s_G)/2.

El extremo izquierdo es entero: esto equivale a usar el floor.
En el complemento tomamos X'=Y, Y'=X. Entonces

    b_{X'}^{bar G}=y−1−a_Y,
    a_{Y'}^{bar G}=x−1−b_X,

y el spread calculado es exactamente el mismo:

    y+2x+(y−1−a_Y)−(x−1−b_X)=x+2y+b_X−a_Y.

Tamaño y s_G también se conservan. Por tanto el mecanismo es
exactamente simétrico por complemento, con intercambio de los perfiles.

En r copias disjuntas de G, replicar X,Y da tamaños rx,ry,
pero extremos internos b_X,a_Y y spread del host s_G SIN multiplicar.
La condición de esa replicación es

    r(x+2y)+b_X−a_Y≤(3rn+s_G)/2.

No es un transporte automático del certificado original.
Esto sólo describe los perfiles replicados; no limita todos los perfiles
que pueden elegirse en las copias. El filtro decisivo siguiente sí controla
TODAS las elecciones X,Y en el host sustituido.

### 14.2 Cociente explícito y cálculo algebraico de su norma

Sea r≥1, k=4^r−1. Sobre los vectores no nulos de F_2^{2r},
tomemos una forma bilineal alternante no degenerada B, por ejemplo

    B(u,v)=Σ_{j=1}^r(u_{2j−1}v_{2j}+u_{2j}v_{2j−1}).

Definamos el cociente R_r por uv arista si B(u,v)=1.
Es simple y no dirigido: B(u,u)=0 y B es simétrica en característica 2.
Cada vértice tiene d=2^{2r−1}=(k+1)/2 vecinos.

Dos vectores distintos no nulos son linealmente independientes en F_2.
Por no degeneración, las dos ecuaciones B(u,w)=B(v,w)=1 son
independientes y tienen 2^{2r−2}=(k+1)/4 soluciones; ninguna es cero.
Si A_R es la matriz de adyacencia y c=(k+1)/4, queda

    (K38) A_R²=c(I+J).

Sobre el subespacio perpendicular a 1, A_R²=cI. Por simetría,

    ||A_R|_{1 perpendicular}||_2=λ=sqrt(k+1)/2.

Todo se obtiene contando soluciones de ecuaciones lineales;
no se usa una referencia externa ni una afirmación espectral sin prueba.

### 14.3 Lema de obstrucción para TODOS los perfiles X/Y

**Lema (derivación sin gate).**
Sea G cualquiera de orden n≥1, grado máximo b y spread s.
Sustituyamos cada vértice de R_r por la misma copia de G,
con enlaces completos/vacíos según R_r, y llamemos T al host.
Entonces N=kn, spread(T)=s y F(T)≤kF(G).

Si X,Y⊆V(T) satisfacen el criterio uniforme de §13 y
δ=|X|+|Y|−N>0, necesariamente

    (K39) δ/N≤[4λ+2b/n+1+s/n]/(3k)
                ≤[2sqrt(k+1)+4]/(3k).

Por tanto, al aplicar después Q_4[T] y usar el mismo X en sus altos
y el mismo Y en sus bajos, su retención está acotada por

    (K40) 1/2+[sqrt(k+1)+2]/(3k).

La cota sólo afecta este selector uniforme por dos perfiles.
No es una cota del halving entero general de T ni de Q_4[T].

**Prueba.** Cada vértice de T tiene grado dn+d_G(v), así el spread es s.
En cualquier regular inducido de T, los grados externos son constantes
dentro de cada módulo; su intersección con cada módulo induce un regular
en G. Sumando los módulos, F(T)≤kF(G).

Para cualquier Z⊆V(T), sea z_i el tamaño seleccionado en su módulo,
z=Σz_i>0 y p=d/k=1/2+1/(2k).
Escribamos zvec=(z/k)1+w, con Σw_i=0.
El número de incidencias de aristas cruzadas es zvec^T A_R zvec.
Por K38,

    |zvec^T A_R zvec−p z²|≤λ||w||_2²≤λ n z,

donde Σz_i²≤nΣz_i=nz.
Los grados internos aportan entre 0 y bz incidencias.
Por tanto el promedio de grados en T[Z] está entre

    pz−λn   y   pz+λn+b.

Aplicado a X y Y, sus extremos reales cumplen

    b_X≥p x−λn,
    a_Y≤p y+λn+b.

El contraste de §13 satisface, para TODAS las elecciones,

    B(X,Y)=(a_Y−y/2)−(b_X−x/2)
      ≤(p−1/2)(y−x)+2λn+b
      ≤n/2+2λn+b,

porque |y−x|≤N=kn. La condición exacta K35 exige
3δ≤s+2B(X,Y), y se obtiene K39.
Finalmente b≤n−1 y s≤n−1 dan la segunda cota.
Dividir δ por 2N da K40. No se reemplazan perfiles por medias:
las medias sólo proporcionan bounds necesarios sobre sus extremos.

### 14.4 Cuantificadores bajo F chico y alcance de la obstrucción

Supongamos una sucesión hipotética G_j, n_j→∞, con

    F(G_j)≤C ln n_j,   C>0 fijo.

Para CADA r fijo construimos T_j=R_r[G_j]. Entonces

    N_j=kn_j→∞,
    F(T_j)≤kC ln n_j≤L ln N_j,   L=kC,
    spread(T_j)=spread(G_j).

Estos son hosts con F chico en la hipótesis de contradicción.
Que R_r sea regular no convierte T_j en regular: los grados internos
de G_j se conservan; la cota F(T_j)≤kF(G_j) controla exactamente ese punto.

Si se propone que en TODO host con F≤L ln N existen perfiles X,Y
que satisfacen el criterio y retienen al menos (1+ε_L)/2 en Q_4[host],
para órdenes suficientemente grandes según L, K39 impone

    (K41) ε_{kC}≤[2sqrt(k+1)+4]/(3k),
           k=4^r−1.

Primero se fija r y L=kC, después se deja j→∞, así se supera
cualquier umbral de orden dependiente de L. Finalmente se deja r→∞.
En particular,

    limsup_{r→∞} sqrt(kC) ε_{kC}≤(2/3)sqrt(C).

Este certificado de obstrucción es NUEVO dentro de esta nota:
limita todos los perfiles del selector uniforme en una familia
explícita que preserva F chico bajo el supuesto de contradicción.
No es un ejemplo de F lineal ni un barrido computacional.

### 14.5 Qué descarta y qué sigue permitiendo

El filtro descarta, salvo que #82 ya sea cierto, un margen fijo positivo
uniforme en L para este mecanismo; también descarta garantías con
sqrt(L) ε_L→∞, pues falla en la sucesión L=(4^r−1)C.

No descarta TODAS las tasas suficientes de la parada:
ε_L del orden L^−1/2 todavía puede tener L ε_L→∞.
Tampoco demuestra que el criterio sea imposible con algún exceso
positivo, ni que la cota O(k^−1/2) sea óptima.

El diagnóstico estructural es concreto: tras sustitución regular,
los extremos internos de cualquier perfil quedan ligados a la misma
densidad p≈1/2; el contraste disponible está limitado por
2λn+b+n/2, mientras cada exceso δ cuesta 3δ/2.
Un lema positivo desde F chico debe funcionar dentro de ese presupuesto,
o usar perfiles diferentes por módulo en la compatibilidad completa SUST-w.
No se declara esa disponibilidad ni se renombra P_L como solución.

**Entrega de la ronda:** lema K39 y certificado cuantitativo K41,
con construcción y prueba algebraicas, sin gate externo ni etiquetas mayores.
El selector general y la tasa suficiente para #82 permanecen sin resolver.


### 14.6 Afinamiento por la varianza exacta de tamaños

Sin cambiar el lema anterior, se mejora su constante.
En §14.3 conservamos ahora

    ||w||_2²≤nz−z²/k,
    |promedio cruzado−pz|≤λ(n−z/k).

Además, si x+y=N+δ y x,y≤N, entonces |y−x|≤N−δ.
Por ello,

    B(X,Y)≤(N−δ)/(2k)+λ[2n−(x+y)/k]+b
           =n/2+λn+b−δ(1+2λ)/(2k).

K35 implica

    (K42) δ/N≤[s/n+1+2λ+2b/n]/[3k+1+2λ]
               ≤[sqrt(k+1)+4]/[3k+1+sqrt(k+1)].

Este bound mejora K39; ambos siguen válidos. En la sucesión hipotética
de §14.4 sustituye el lado derecho de K41 por el de K42, y da

    limsup_{r→∞} sqrt(kC) ε_{kC}≤sqrt(C)/3.

La escala sigue siendo O(k^−1/2), con el mismo alcance y las mismas
limitaciones: no excluye ε_L≈L^−1/2 ni acota el selector general.
Afinamiento puramente algebraico, sin corridas ni gate externo.
