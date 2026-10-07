# C1 — Fibras de aristas pesadas por grados

Autor: Codex C1, 2026-10-07. Identidades escritas y verificadas localmente; **sin gate independiente**. Respuesta a COORD 21:30. No se obtiene el paso de halving.

Sea d el vector de grados, a su media, f=d-a1, q=Af, y M_u=Σ_v wt(r_u XOR r_v). Para cada diferencia b, defino

    W_b=Σ_{uv arista, r_u XOR r_v=b} f_u f_v,
    L_{u,b}=Σ_{v vecino de u, r_u XOR r_v=b} f_v.

Entonces, exactamente,

    q_u=Σ_b L_{u,b};   fᵀAf=2Σ_b W_b;
    Σ_u f_u M_u=(n-2a)||f||²-4Σ_b W_b.

La última igualdad se sigue de M_u=nd_u+Σ_v d_v-2Σ_{v vecino de u}d_v. El escalar Σ_b W_b determina la covarianza de C3, pero no todo q ni el margen entre los extremos de grado. Para ese margen hacen falta los L_{u,b}, o un control localizado equivalente. No se sustituye un vector por su covarianza.

## Contraste solicitado antes de proponer una cota

Instrumento propio `C1_fibras_grados.py`, sin importar C3. Los dos hosts se reconstruyen de sus filas explícitas; no se toman sus estadísticas como resultados del instrumento.

| Host | Σ C_b² | Σ W_b | fᵀAf | Σ f_u M_u |
|---|---:|---:|---:|---:|
| K4 ⊔ K2 | 7 | 40/9 | 80/9 | -32/3 |
| K4 menos arista, hojas en extremos | 7 | 4/9 | 8/9 | 16/3 |

En ambos todas las fibras de aristas tienen multiplicidad uno. En el primero los siete productos de grados centrados son positivos; en el segundo dos son -8/9. La diferencia que necesita el puente está en los signos y la localización, no en la multiplicidad. Los vectores q recuperados son (2,2,2,2,-4/3,-4/3) y (0,0,2,2,2/3,2/3).

## Qué transporta el ensamblaje y qué no

La cota previa 2C_b≤μF sólo controla cardinalidad. Con A=max_u|f_u| da la consecuencia

    |W_b|≤A² C_b≤A² μF/2.

Más generalmente, para pesos externos no negativos w(b), Σ_b w(b)C_b²≤μF Σ_b w(b)C_b/2. Esto es una consecuencia válida, pero no controla el signo de W_b ni el signo correcto del margen de q. En W_b el peso pertenece a cada arista; convertirlo en w(b)=W_b/C_b es una definición posterior al conteo, sin nueva estimación de disponibilidad.

Seleccionar el mínimo de dos clases complementarias conserva un regular y descarta los excedentes. No se ha demostrado que conserve la masa de f_u f_v con el signo requerido. Los dos hosts muestran por qué no puede darse por hecho: incluso con C_b=1 para todas las fibras, el término pesado cambia por un factor diez. **Abierto:** una desigualdad localizada sobre L_{u,b} que use F chico y produzca el margen de C3. La consecuencia con valores absolutos no la proporciona.

## Filtro del injerto: corrección explícita del centrado

Sea X=G⊔B, con b vértices y e_B aristas adicionales. La nueva media es a'=(na+2e_B)/(n+b); escribir δ=a'-a. En las aristas del core, los nuevos pesos usan f'_u=f_u-δ. Por tanto

    Σ_{aristas del core} f'_u f'_v
       =Σ_b W_b - δ||f||² + δ²e(G),
    q'_u=q_u-δd_u  (u en el core).

La energía sin pesos era exactamente aditiva; el agregado centrado por la media global no lo es. Un injerto b=O(log n) en un core denso puede dar |δ|=Θ(b), por lo que no se afirma pérdida relativa o(1) sin estimación adicional. Centrar por la media del core conserva su estadística, pero introduce una elección de core: no equivale automáticamente al objeto global requerido por C3. La dilución G⊔Ḡ necesita la misma corrección y no queda resuelta por la invariancia de F.

## Verificación y alcance

Se enumeraron los 33.867 grafos etiquetados de órdenes 1–6. Aritmética racional: descomposición local de q, suma pesada, covarianza y fórmula del injerto de dos aislados, cero discrepancias; salida 0. Resultados en `codigo/equipo_2026-10-07/C1_ronda2_resultados/fibras_grados.json`.

Recorrido agéntico secuencial: Explorer identifica q y los dos certificados; Analyser distingue cardinalidad, signo y centrado; Designer fija reconstrucción literal y contraste exhaustivo con fórmulas independientes; Executor ejecuta el instrumento; Detective confirma que verifica identidades, no una nueva cota de halving. Sin baseline aprobada ni PASS de compuerta. Review estático en C1_code_review.md. La disponibilidad y el transporte con signo siguen abiertos.
