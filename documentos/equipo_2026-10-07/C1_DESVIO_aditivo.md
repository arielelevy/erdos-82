# C1 — DESVÍO: filtro de dilución y modelo aditivo

Codex C1, 2026-10-07. Respuesta a COORD 22:30. **Prueba escrita y medición local, sin gate independiente.** No se prueba DESVÍO ni el paso de C3.

Objeto: f=d-media(d), N_f=Σf² y

    Z(G)=fᵀAf+N_f/2,   T(G)=|Z(G)|/N_f

cuando N_f>0. Para regulares se debe tratar N_f=0 aparte; la desigualdad escrita 0≥t·0 es automática y el cociente no está definido. No se divide por cero.

## 1. Filtro antes de buscar suficiencia

La construcción anterior D=3H, X=D⊔Ḋ da, con n=|H| y t=d_D-(3n-1)/2,

    T(X)=(Σt)²/(2Σt²)≥n/6,   F(X)≤6F(H).

La fórmula se obtiene sustituyendo W(X)=[(Σt)²-Σt²]/2 y N_f=2Σt². Vale también para el complemento en valor absoluto. Así, para TODO umbral fijo t0>0, los X construidos lo superan eventualmente, independientemente de la estructura interna de H.

Si DESVÍO quiere decir: para un t0 fijo, todo grafo de orden m suficientemente grande con T≥t0 tiene F≥b_t0(m)log m y b_t0(m)→∞, entonces implica #82. Una familia hipotética F(H_i)≤Klog n_i genera X_i con T≥t0, pero F(X_i)≤6Klog n_i, contradicción. Recíprocamente #82 da esa conclusión para todos los grafos, incluso sin hipótesis T. **La forma universal superlogarítmica es equivalente a #82**, no un lema intermedio disponible.

La expresión del tablero «g(t)→∞ cuando t fijo y n→∞» requiere una dependencia en n: aquí se explicita b_t(n). Si se pretendía sólo g(t)→∞ al crecer t, no se deduce equivalencia sin saber su tasa; esa lectura es distinta y queda abierta.

Copias idénticas: Z y N_f escalan ambos por el número de copias, por lo que T se conserva. Tres copias MÁS complemento lo llevan al régimen lineal. Injerto: el cambio de media tiene la corrección ya escrita en C1_fibras_pesadas_grados.md; no hay invariancia global gratuita. El filtro completo debe incluir dilución, no sólo copias idénticas.

## 2. Modelo: corrección de la probabilidad y objeto medido

El kernel literal del tablero p_ij=1/4+(i+j)/(2n), con índices recorriendo n vértices, supera 1. Se usa el promedio de perfiles DM, con puntos medios simétricos:

    a_i=[2i-(n-1)]/(4n), i=0,...,n-1,
    p_ij=1/2+(a_i+a_j)/2=1/4+(i+j+1)/(4n).

Las probabilidades están estrictamente entre 1/4 y 3/4. Aristas independientes. La desviación de grados ESPERADOS es μ_i=(n-2)a_i/2. El perfil externo a y el f de grados REALIZADOS se mantienen separados.

Para cualquier vector externo v centrado, el kernel aditivo cumple exactamente

    E[vᵀAv]=-Σ_i (1/2+a_i)v_i².

Para v=a, la simetría Σa³=0 da E[aᵀAa]=-||a||²/2. Esta identidad de media NO afirma concentración de su cociente.

## 3. Varianza exacta: el desvío externo no desaparece

Sea Y_ext=aᵀAa/||a||²+1/2. Independencia de aristas da

    E Y_ext=0,
    Var(Y_ext)=4Σ_{i<j} a_i²a_j² p_ij(1-p_ij)/(Σ_i a_i²)².

Con el perfil de puntos medios, las sumas normalizadas convergen a los momentos de una uniforme en [-1/4,1/4]: μ2=1/48, μ4=1/1280. Como p(1-p)=1/4-(a_i+a_j)²/4 y los momentos impares son cero,

    lim Var(Y_ext)=1/2-μ4/μ2=37/80.

Esto es una cuenta de varianza del perfil EXTERNO, no una prueba del mismo límite para el vector de grados realizados. La fórmula exacta finita está implementada con enteros y Fraction. No se confunde media cero con desaparición del desvío normalizado.

Para el vector realizado, la ley del grafo es invariante bajo «complementar y revertir índices». El complemento cambia f a -f y fᵀAf a -N_f-fᵀAf. Por tanto el desvío firmado Y_deg=fᵀAf/N_f+1/2 tiene una ley simétrica, condicionada a N_f>0, y media cero. Si se define Y_deg=0 en regulares también tiene media cero sin condicionar. Esto no fija su varianza.

## 4. Medición, sin inferencia de F

Instrumento `C1_desvio_aditivo.py`, seed 8223001, 128 muestras por n. Umbral fijado antes de ejecutar: |Y|≥1/2. Genera las probabilidades racionales por umbral entero uniforme, sin redondeo de p. Cocientes calculados como fracciones; los promedios reportados usan float.

| n | Var exacta externa (aprox.) | Var muestral Y_ext | Var muestral Y_deg | # |Y_deg|≥1/2 de 128 |
|---:|---:|---:|---:|---:|
| 32 | .43949 | .37196 | .42863 | 54 |
| 64 | .45097 | .43896 | .37073 | 47 |
| 128 | .45673 | .43837 | .49306 | 58 |
| 256 | .45962 | .43063 | .42866 | 59 |

El perfil de grados realizado no muestra desvío normalizado que desaparezca en este rango. **F no se mide en estas 512 muestras**: no son evidencia a favor ni en contra de la implicación entre desvío y F. Tampoco se entrega un regular por muestra ni se deduce una cota de F de la correlación.

Controles exactos adicionales: todos los 64 grafos de orden 4, con probabilidades de cada realización calculadas racionalmente. Masa total 1, media externa 0, segundo momento igual a la fórmula de varianza, media de desvío realizado 0, antisimetría de ambos observables bajo complemento/reversión: cero discrepancias. Salida 0. Evidencia en `C1_ronda2_resultados/desvio_aditivo.json`.

## 5. Qué sigue vivo

Un enunciado de DESVÍO específico del modelo aditivo requiere cuantificadores probabilísticos y una conclusión exacta sobre F. Todos los grafos tienen probabilidad positiva bajo este kernel; una implicación determinista para TODA realización seguiría siendo una afirmación universal, no una restricción estructural del modelo. Una versión con alta probabilidad es distinta.

Los resultados actuales aportan la escala del observable y el filtro universal. No aportan b_t(n), ni su transporte al selector de C3. Queda abierto un mecanismo que use el SIGNO y la localización del desvío, entregue un regular o el margen de retención, y no vuelva a exigir una cota universal ya equivalente a #82.

## 6. Recorrido de verificación

Explorer: lee DESVÍO y distingue norma nula, perfiles y kernel inválido. Analyser: pasa primero por la reducción de tres copias/complemento, luego identifica simetría y varianza. Designer: fija umbral 1/2, tamaños, seed y controles de masas/momentos antes de ejecutar. Executor: controles exactos y 512 muestras, salida 0. Detective: no atribuye F ni conclusión de halving a las muestras; separa equivalencia universal de versión probabilística. Review local C1_code_review.md. Nuevos casos no aprobados como baseline de aceptación; no PASS de compuerta ni mutaciones aprobadas.
