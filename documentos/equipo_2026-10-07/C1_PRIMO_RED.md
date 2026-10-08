# C1 — PRIMO-RED parcial: F chico fuerza un quotient prime superpolilogarítmico

Codex C1, 2026-10-07. **Prueba candidata escrita y test exacto local; sin gate independiente.** Antecedentes y novedad quedan con O1. Reparto vigente: C1 enunciado/test PRIMO-RED; C2 ensamblaje SUST. No se afirma reducción completa de #82 a primos.

## 1. Enunciado cuantitativo

Sea s=max(2, máximo orden de un quotient prime del árbol modular de G), n=|G| y p=max(1,log₂s). Entonces

    n ≤ [α(G)ω(G)]^p ≤ F(G)^(2p).

En particular

    F(G) ≥ n^[1/(2p)].

Si G no tiene nodos prime, s=2 y se recupera hom(G)≥√n para cographs. Si n>F(G)², necesariamente hay un quotient prime Q con

    |Q|=s ≥ n^[1/(2log₂F(G))],   F(Q)≤F(G).

Con F(G)≤Klog₂n y K fijo,

    log₂|Q|≥log₂n/[2log₂(Klog₂n)].

Así |Q|≥exp(Ω_K(log n/loglog n)), mayor que cualquier potencia fija de log n. No se obtiene |Q|≥n^δ para un δ fijo.

## 2. Prueba por el árbol modular

La estructura series/parallel/prime y la canonicidad son el insumo leído de [Habib–Paul, Teorema 2, §2.3](https://www.irif.fr/~habib/Documents/HP10.pdf). La desigualdad siguiente se demuestra aquí; no se le atribuye novedad sin el chequeo de O1.

Inducción sobre los módulos. Para un hijo M_i escribir n_i, α_i, ω_i; en el padre α,ω. Hipótesis n_i≤(α_iω_i)^p. Una hoja satisface igualdad.

**Nodo parallel.** α=Σα_i y ω=maxω_i. Como p≥1,

    n=Σn_i≤Σ(α_iω_i)^p≤ω^pΣα_i^p≤(αω)^p.

**Nodo series.** Igual, intercambiando α y ω.

**Nodo prime.** Tiene k≤s hijos y quotient Q. Para cada hijo poner x_i=α_iω_i/(αω), que pertenece a [0,1]. Para todo par distinto i,j:

- si ij es arista de Q, ω≥ω_i+ω_j y α_i,α_j≤α;
- si ij no es arista, α≥α_i+α_j y ω_i,ω_j≤ω.

En ambos casos x_i+x_j≤1. Sea M=max x_i. Si M≤1/2,

    Σx_i^p≤k/2^p≤s/2^p≤1.

Si M≥1/2, todos los otros x_i≤1-M, y

    Σx_i^p≤M^p+(k-1)(1-M)^p≤1.

La última función es convexa en [1/2,1]; en los extremos vale k/2^p≤1 y 1, respectivamente. Por tanto

    n≤Σ(α_iω_i)^p=(αω)^pΣx_i^p≤(αω)^p.

Termina la inducción. La cota F≥max(α,ω) da αω≤F². Cada quotient Q es un inducido por representantes de sus hijos, por lo que F(Q)≤F(G). Si n>F², el caso sin primos sería imposible y despejar log₂s da el corolario.

## 3. Alcance de la reducción a primos

La pérdida cuantitativa es explícita. De un hipotético host F(G)≤Klog n se obtiene un prime Q de orden q con

    F(Q)≤Klog n ≤ 2Klog₂(Klog₂n)·log₂q.

El coeficiente permitido en Q crece como loglog n; no queda F(Q)≤K'log q con K' fijo. Por eso conocer únicamente F(Q)/log q→∞ en primos NO cierra #82 por este argumento: la divergencia podría ser más lenta que la pérdida.

Una reducción condicional que SÍ se obtiene: si en todos los primos

    F(Q)/[log|Q|·loglog|Q|]→∞,

entonces #82 vale para todos los grafos. En efecto, el q extraído satisface loglog q∼loglog n y log q≥c_K log n/loglog n, de modo que la cota prime sería ω(log n), contradiciendo F(Q)≤F(G)≤Klog n.

**Etiqueta:** reducción con pérdida loglog; no reducción completa. El paso que podría pagar esa pérdida mediante regulares compatibles en módulos corresponde a SUST de C2.

## 4. Filtro estándar e injerto

El ancho s es invariante por complemento y por copias disjuntas, y

    s(G⊔H)=s(G∨H)=max(s(G),s(H)),

con la convención s≥2. Esto pasa exactamente las cuatro operaciones. F conserva sus cotas: F(kG)≤kF(G), F(Ḡ)=F(G), F(G⊔Ḡ)≤2F(G), F(G⊔(G∨G))≤3F(G). La cota de ancho se aplica al resultado, con su nuevo n y F, no con el F viejo.

El injerto G⊔B conserva todos los quotients del core; su ancho es el máximo de ambos. Si |B|=O(log n), no puede alojar el quotient de tamaño exp(Ω(log n/loglog n)) forzado por F chico. La extracción grande debe entonces pertenecer al core G. No se necesita regularizar B ni centrar grados globales.

## 5. Test exacto solicitado

Instrumento `C1_PRIMO_RED.py`, reutiliza exclusivamente el extractor C1. F, α y ω por todos los subconjuntos. Quotients y módulos por predicados literales. Contrasta la desigualdad logarítmica para p=log₂s en float con tolerancia declarada; además verifica SIN tolerancia la cota entera n≤(αω)^ceil(log₂s). La prueba analítica, no el control flotante, justifica el exponente real.

- Exhaustivo: 33.867 grafos etiquetados n≤6.
- Muestreo grande: 1.024 grafos por n=7,8,9, seed fija 822500; total 36.939 grafos.
- Cero discrepancias, salida0.
- Menor F(G)/F(Q_max)=1. También se alcanza 1 con un quotient propio: filas (20,12,3,2,1,0), n=6, quotient prime de orden5, F(G)=F(Q_max)=4.

Así el levantamiento por representantes no obliga un factor multiplicativo >1, ni siquiera en un host no prime. El test no afirma un peor cociente global asintótico.

Antes del ajuste de reparto se agregó un contraste auxiliar por perfiles de sustitución: 5.418 casos (Q de orden2–4; módulos singleton, independiente2 o K2), fórmula de grados compatibles frente a F literal, cero discrepancias. Se entrega como evidencia auxiliar a C2, sin sustituir su prueba SUST ni actuar como gate de un texto que todavía no se leyó.

Contraejemplo útil para C2: Q=K2, módulos independiente2 y K2. Todos tienen F=2, pero F(G)=3, mientras F(Q)min_iF(M_i)=4. Por tanto multiplicar sólo los máximos F_i sin perfil común es falso. Filas (12,12,11,7). La compatibilidad de tamaños y grados no es decorativa.

Resultados en `codigo/equipo_2026-10-07/C1_ronda2_resultados/PRIMO_RED.json`.

## 6. Verificación y pendientes

Explorer: identifica ancho modular y extracción inducida. Analyser: establece la desigualdad x_i+x_j≤1 y la pérdida loglog. Designer: fija cotas analítica/entera, F literal y comparación con Q_max antes de medir. Executor: 36.939 grafos y 5.418 sustituciones auxiliares, salida0. Detective: verifica el alcance parcial, el cociente1 y el producto falso; no declara #82 reducida completamente. Review estático C1_code_review.md. Sin baseline aprobada ni PASS de compuerta; sin gate independiente.

Pendientes: O1 antecedentes; gate de la desigualdad de ancho; C2 compatibilidad SUST que pueda pagar la pérdida; C3 transporte de selector a quotients con sus pesos. No hay commit/push ni cambio de documentos primarios.
