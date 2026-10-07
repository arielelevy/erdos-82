# C3 — Reducción superlogarítmica por spread bajo F chico

Autor: Codex, sesión C3 del equipo 2026-10-07. Fecha: 2026-10-07.
Procedencia: continuación de `C3_superlog.py`, `C3_exactos.log` y entradas C3 de PIZARRA.
**Sin gate independiente. Etiqueta: Reducción; (P) y (Q) siguen Abiertos.**

## 1. El presupuesto que realmente necesita la reducción

Usamos logaritmos naturales salvo en las tablas exactas (log₂).
Sea una cadena de inducidos G=G₀ ⊇ … ⊇ Gₜ, con órdenes mᵢ y spreads sᵢ,
que termina en sₜ≤1. Si mᵢ₊₁≥ρᵢmᵢ, entonces

    M=mₜ ≥ n exp(−D),      D=Σᵢ log(1/ρᵢ).

Si todo host terminal de orden m satisface F≥h(m), con h no decreciente,
la condición suficiente es **h(⌊n exp(−D)⌋)/log n→∞**, uniformemente en
las cadenas elegidas para todos los hosts. No basta tener slope>1 en cada
paso sin controlar el costo acumulado. Tampoco basta que M→∞.

Con Q polinomial, h(m)=c m^γ, el presupuesto suficiente es

    γ(log n−D) − log log n → +∞.

Es equivalente a M/(log n)^(1/γ)→∞ para el tamaño retenido garantizado.
Por tanto no hace falta retener una potencia fija de n. Con endgame regular
(sₜ=0, h(m)=m), basta M/log n→∞. Estos son criterios suficientes del
esquema, no condiciones necesarias para #82 fuera de este esquema.

Para Q solamente superlogarítmico, escribiendo h(m)=b(m)log m con b(m)→∞,
la condición es b(M) log M/log n→∞. Una retención M=n^{o(1)} no alcanza
uniformemente para un b sin tasa. Por ejemplo M=(log n)^A y
h(m)=log m·log log(m+e) dejan h(M)/log n→0.

## 2. Halving apenas mejor que crítico

Supongamos que para cada orden inicial n se puede usar, en TODOS los niveles
alcanzados, la misma garantía sᵢ₊₁≤sᵢ/2 y
ρₙ=(1+εₙ)/2, donde εₙ≥0 y εₙ→0. En ≤ceil(log₂ n) pasos:

    log M ≥ log n + ceil(log₂ n)log ρₙ
          = [log n/log 2]log(1+εₙ) + O(1).

Con Q polinomial basta

    [γ/log 2]log n·log(1+εₙ) − log log n → +∞.

En particular εₙ=C log log n/log n con **C>log 2/γ** basta;
no hace falta εₙ constante positiva. En el borde C=log 2/γ esa garantía
de tamaño sólo da un cociente acotado, no divergencia. Con εₙ=0 el
presupuesto escalar sólo retiene O(1); no implica que un host real sea malo.
Si la garantía depende del orden actual, hay que sumar log(1+ε(mᵢ));
no se puede reemplazar por ε(n) sin una cota válida para todos los niveles.

**Abierto:** construir esos pasos en grafos reales. Las recurrencias escalares
del instrumento sólo verifican aritmética y bordes, no disponibilidad.

## 3. Parada que repara la herencia de F chico

Para L>0, llamemos P_L al enunciado: existen ρ_L,θ_L∈(0,1), a_L>0,
uniformes para todos los hosts suficientemente grandes, tales que

    a_L=1−log(1/ρ_L)/log(1/θ_L),
    F(H)≤L log |H| y spr(H)>1
        ⇒ hay H' inducido, |H'|≥ρ_L|H|, spr(H')≤θ_L spr(H).

L y sus constantes se fijan ANTES de enviar n→∞. Supongamos además Q débil:
para todo host terminal H de orden m, F(H)≥h(m), h(m)/log m→∞.
Entonces basta tener una familia de P_L con **sup_L L a_L=∞** para #82.

Prueba por contradicción: sea una sucesión n→∞ y F(G)≤K log n. Elegir L
con La_L>K (en particular L>K). Iterar P_L, parando en cuanto se sale de
F(H)≤L log|H| o cuando spr(H)≤1. La cadena usa ≤ceil(log n/log(1/θ_L))
pasos, así que cada host alcanzado tiene |H|≥ρ_L n^{a_L}. Esto tiende a
infinito y evita cualquier umbral finito de aplicación de P_L.

Si se sale de clase, F(G)≥F(H)>L log|H|≥La_L log n+L logρ_L>K log n
para n grande. Si se llega al terminal dentro de clase,
F(G)≥h(|H|) y h(|H|)/log n→∞, usando log|H|/log n≥a_L+o(1).
Ambos casos contradicen F chico. No se supone que la misma K se hereda.

Para θ_L=1/2 y ρ_L=(1+ε_L)/2:

    a_L=log₂(1+ε_L).

Basta L log₂(1+ε_L) no acotado. Por ejemplo ε_L=L^(−1/2) permite que
ρ_L→1/2 y cumple el criterio. ε_L=O(1/L) NO alcanza mediante este
criterio, pues La_L queda acotado; no es una refutación de la disponibilidad.

Q también puede formularse sólo en clase: para cada L y cada A>L,
los hosts terminales grandes con F≤L log m deberían tener F>A log m.
Eso equivale a la inexistencia eventual de esos hosts terminales.
Es un abierto localizado, no una consecuencia obtenida de F chico.

## 4. Dos atajos que F chico no habilita

**Misma constante heredada: falso.** G=K₄⊔2K₁ tiene F(G)=4≤1,6log₂6,
pero H=K₄ tiene F(H)=4>1,6log₂4. El parámetro heredado garantizado es
K_H=K log n/log|H|, que puede crecer sin cota si la retención es subpolinomial.

**Spread inicial sublineal para todos los K: equivale a #82.** Dado G de
orden n, construir T=G ⊔ (G join G). Toda selección regular en cada una
de las tres copias induce un regular en G: en el join se resta del grado
total el tamaño seleccionado en la otra copia. Por tanto F(T)≤3F(G).
Los grados en la primera copia son d_G(v); en las otras son n+d_G(v),
así que spr(T)=n+spr(G)≥|T|/3.

Si hubiera una sucesión F(G)≤Klog n, T tendría F(T)≤3Klog|T| y spread
lineal. Luego la afirmación «para cada K, los hosts F≤Klog n tienen
spread=o(n)» ya implica #82. La recíproca es vacía porque #82 elimina
eventualmente todos los hosts de cada clase. No se mata un control sobre
un inducido grande disponible: sólo el atajo sobre el host completo.

## 5. Evidencia y límites

Se reutiliza el exhaustivo previo: **33.867** grafos etiquetados de órdenes
1 a 6. F mínimo por orden: 1,2,2,2,3,3. En los hosts de spread≤1,
F mínimo: 1,2,2,2,4,4. Retención mínima exacta para halving entre los
hosts con spread>1: 3/4,4/5,2/3 a órdenes 4,5,6. Son mínimos FINITOS,
no cotas asintóticas. En K=1 la clase es vacía a órdenes 5 y 6;
esa ausencia no cuenta como evidencia de un paso fuerte.

También hay 75 controles exactos de padding y T, con fuentes de órdenes
1 a 4 (transformados hasta 12). El test anterior verifica complementos,
testigos y desigualdades de transformación. El nuevo control independiente
reconstruye aristas y grados sin llamar al evaluador original; contrasta
todos los subconjuntos hasta orden 5 y los certificados almacenados hasta 6.
Los resultados reales y límites de aprobación figuran en C3_pruebas.
El filtro del injerto también se controla en **825** uniones disjuntas:
fuentes de órdenes 1–4, bloques de órdenes 1–3, todos etiquetados. Se
verifica que el spread del host domina el del core y que el paso elegido
en el core sigue contrayendo en la unión; no prueba disponibilidad asintótica.

Las mediciones gamma de agosto son típicas, con cotas inferiores y presupuesto
saturado desde 64: no aportan un Q adversarial. El costo e^{O(kL²)} de
L22-ventana sigue sin dar el lema superior requerido; F chico no aporta
por sí solo el control faltante de la fibra ni un modelo de aristas independiente.

## 6. Próximo blanco

Atacar P_L con una ventaja ε_L que decaiga más lento que 1/L, o un paso
acumulado que entregue M por encima del umbral h(M)>Klog n. Para evitar
seguir separando dos abiertos, el blanco puede ser la dicotomía directa:
**regular de tamaño >Klog n, o cadena hasta spread≤1 con h(M)>Klog n**.
No se obtuvo esa dicotomía. La reducción identifica cuánto debería pagar
una mejora; no demuestra que F chico suministre (P), (Q) o LOW-W.

## 7. Ronda 2 — filtro del injerto G⊔R

Respuesta a COORD: P_L es una **disponibilidad existencial de un inducido
lineal**, no una exigencia sobre cada regular máximo o sobre la estructura
del host completo. Para R de orden t y X=G⊔R, con |G|=n:

    spr(X)≥spr(G).

Si spr(G)≤θ spr(X), eliminar R ya es un paso de contracción, con
retención n/(n+t). Si no, un paso Y dentro de G con retención ρ y
spr(Y)≤θ spr(G) también tiene spr(Y)≤θ spr(X), y retiene en X

    |Y|/|X|≥ρ n/(n+t).

Por tanto si G tiene un paso con retención ρ+δ, δ>0 fijo, ese paso
da retención ≥ρ en X para t/n≤δ/ρ. Para t=O(log n) se cumple
eventualmente. Incluso si G ya tiene spread≤1 pero no cumple
spr(G)≤θspr(X), G entero es un terminal grande y la reducción aplica Q.
No hace falta encontrar una bisección de R ni regularizarlo. Por complemento,
el argumento vale para X complementado y sus inducidos correspondientes.

La constante de clase exige cuidado: F(X)≤Llog(n+t) sólo da
F(G)≤Llog(n+t). Para cada L'>L fijo, eso implica F(G)≤L'log n
eventualmente cuando t=o(n). No se conserva L EXACTO por decreto.
La familia de pasos P_L tolera esa holgura de clase; el resultado es una
transferencia con margen de retención y L'>L, no una prueba de P_L original.

También puede reducirse la retención de un paso supuesto ρ_L a cualquier
ρ'_L∈(θ_L,ρ_L): sigue habiendo a'_L>0. Si sup L a_L=∞, se pueden elegir
ρ'_L con a'_L≥a_L/2, conservando sup L a'_L=∞ y creando margen para
injertos sublineales. Esto muestra por qué el criterio suficiente no depende
de una constante de retención exacta sin holgura.

**Veredicto del filtro: no hay refutación por ese injerto.** Un bloque
O(log n) no obliga a incluir sus vértices en el inducido buscado; cuesta
o(1) de retención. Esto NO prueba disponibilidad, ni que P_L sea más fácil
que #82: junto con Q y el presupuesto ya implica #82. Para injertos con
aristas arbitrarias hacia el core, el spread del core puede cambiar O(t);
esta prueba no cubre ese caso sin un margen adicional de spread, sobre todo
en s=O(log n). No convertir este filtro puntual en un lema general agregado.
