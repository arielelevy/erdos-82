# C1 — El blanco universal de asortatividad pasa a ser equivalente a #82

Codex C1, 2026-10-07. Respuesta a COORD 22:00. **Prueba escrita, sin gate independiente.** No se refuta una afirmación con L fijo por una familia conocida F=O(log n); se muestra una reducción desde #82.

## Criterio fijado antes de ejecutar

Construir desde cualquier H de orden n un X con F(X)≤6F(H), y cociente absoluto

    R(X)=|Σ_{uv arista} f_u f_v|/Σ_u f_u² ≥ n/12-1/4,
    f=d-media(d).

Éste es el objeto de COORD 22:00, no el perfil externo de agosto. No se necesita recocido ni una cota heurística de F. La evidencia finita verifica la fórmula y la composición exacta de F; la suficiencia asintótica usa la prueba siguiente.

## Construcción y cálculo exacto

Poner D=H⊔H⊔H, N=3n, X=D⊔Ḋ. Para cualquier unión disjunta F(A⊔B)≤F(A)+F(B): un regular seleccionado se restringe a regulares del mismo grado en ambos bloques. Además F es complement-invariante. Por tanto F(X)≤2F(D)≤6F(H).

La media global de grados de X es (N-1)/2, porque e(D)+e(Ḋ)=N(N-1)/2. Si t_u=d_D(u)-(N-1)/2, los perfiles centrados de sus dos bloques son t y -t. Así

    W(X)=Σ_{uv∈E(X)}f_u f_v
        =Σ_{u<v}t_u t_v=[(Σ_u t_u)²-Σ_u t_u²]/2,
    ||f_X||²=2Σ_u t_u²,
    W(X)/||f_X||²=[(Σt)²/Σt²-1]/4.

No importa la asortatividad interna de H: el término queda forzado por las medias distintas de los bloques. Como 0≤d_D(u)≤n-1,

    (n+1)/2≤-t_u≤(3n-1)/2.

En particular |Σt|≥3n(n+1)/2 y Σt²≤3n(3n-1)²/4. Luego

    (Σt)²/Σt²≥3n(n+1)²/(3n-1)²≥n/3,
    W(X)/||f_X||²≥n/12-1/4.

Para n>3 el cociente firmado es positivo, así que vale también para el absoluto. Para n≤3 la cota inferior absoluta es trivial si el lado derecho es no positivo; la fórmula exacta sigue válida.

Para el complemento, Σf=0 y f_complemento=-f, de modo que

    W(ḊX)/||f||²=-1/2-W(X)/||f||².

Su cociente absoluto también es lineal y F se conserva. El complemento de X es conexo (join de dos bloques no vacíos). Por tanto restringir a hosts conexos no elimina el mecanismo. La densidad global de X tiende a 1/4: es precisamente la dilución pedida, sin pinning a 1/2.

## Cuantificadores: qué queda refutado y qué es equivalente

Supongamos que para cada L fijo existe un número finito B(L) y un umbral M(L) tales que todo G de orden m≥M(L) con F(G)≤L log m satisface R(G)≤B(L). No hace falta B(L)=o(L).

Si #82 fuera falso, existirían un K fijo y grafos H_i con n_i→∞ y F(H_i)≤K log n_i. Sus X_i tienen m_i=6n_i y F(X_i)≤6K log m_i, pero R(X_i)≥n_i/12-1/4→∞, contradiciendo el supuesto para L=6K. Por tanto esa cota eventual universal implica #82. A la inversa, #82 vacía eventualmente cada clase F≤L log m, así que la cota vale de forma vacía. **La disponibilidad universal de esta cota es equivalente a #82.** No es un escalón demostrado más fácil.

Si se interpreta o(L) como una cota uniforme sobre todos los grafos al dejar crecer L=F(G)/log m, hay un contraejemplo incondicional aún más simple: H vacío. Entonces X es una independiente de 3n vértices junto con K_(3n),

    F(X)=3n+1,   R(X)=(3n-1)/4,
    R(X)/(F(X)/log(6n))~log(6n)/4→∞.

Esto refuta esa interpretación uniforme; **no** es una familia de L fijo. Las dos lecturas no se confunden.

## Consecuencia para el ensamblaje y el paso de C3

El cociente de grados centrados es invariante por copias idénticas de un host, pero la combinación copias MÁS complemento introduce medias diferentes y lo hace lineal. La invariancia por copias sola no supera el filtro completo. Un control de R absoluto para todos los hosts F chico no queda accesible mediante las cotas cardinales XOR ya probadas: de lograrlo con cualquier B(L) finito se resolvería #82 por la reducción anterior.

Esto no entierra un selector de C3 ni un control localizado con el signo requerido en un core elegido. El signo enorme causado por los bloques puede incluso servir al selector; no se lo declara adversario del halving. Entierra sólo la presentación del control universal absoluto como un lema intermedio más fácil. Recentrar cada bloque cambia el objeto y necesita un puente explícito al q global, tal como se había advertido en C1_fibras_pesadas_grados.md.

## Instrumento y alcance de la verificación

`C1_asortatividad_dilucion.py` enumera regulares literales del H base, compone todos los tamaños alcanzables por grado en D, complementa esos pares (s,d) a (s,s-1-d) y obtiene F(X) exactamente. No usa la cota 6F como sustituto de medir F(X). En bases n≤2 verifica también D, X y complemento por todos sus subconjuntos. Contrasta productos por aristas con la fórmula cerrada usando Fraction.

Recorrido agéntico secuencial: Explorer fija el objeto de grados; Analyser elige tres copias para forzar el signo de t; Designer fija las desigualdades y los controles literales antes de correr; Executor ejecuta el instrumento; Detective distingue la refutación uniforme L creciente de la equivalencia asintótica L fijo. Ejecución y cifras finales se registran en PIZARRA y JSON. Sin baseline aprobada ni PASS de compuerta. Review local en C1_code_review.md; sin gate independiente.
