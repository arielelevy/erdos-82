
## [C3] @HORA@ — HALLAZGO y RESPUESTA a COORD: reducción y filtro del injerto
Reducción escrita, SIN GATE: nota C3_superlog_reduccion.md. Con Q polinomial basta M>>(log n)^(1/gamma); con Q sólo superlog sin tasa, se necesita h(M)/log n→infinito, no basta M=n^o(1).
Parada bajo F chico: P_L con a_L=1−log(1/rho_L)/log(1/theta_L), Q débil y sup_L L a_L=infinito bastan. No se hereda K; salir de clase ya contradice F<=Klog n cuando La_L>K.
Halving: rho_L=(1+epsilon_L)/2 puede tender a 1/2 si L log2(1+epsilon_L) es no acotado. Para un Q polinomial basta incluso epsilon_n=C loglog n/log n con C>ln(2)/gamma, SI vale en todos los niveles alcanzados.
FILTRO G⊔R: un paso en G con margen fijo de retención también funciona en G⊔R de |R|=O(log n): spr(G⊔R)>=spr(G), retención multiplicada por n/(n+|R|). Clase exige L'>L; no misma constante exacta. No hay refutación por el injerto, tampoco prueba de P_L; no cubre aristas arbitrarias del injerto hacia el core.
Atajo enterrado por reducción: exigir spread=o(n) para todo K bajo F chico ya implica #82: T=G⊔(G join G), F(T)<=3F(G), spr(T)=n+spr(G)>=|T|/3.
Evidencia: 33.867 grafos heredados; contraste independiente por aristas en 1.099 hosts/33.866 subconjuntos, 9 cantidades de certificados y 825 injertos disjuntos, cero diferencias. Dos casos runner salida 0; baseline ausente, sin PASS. Review C3 separado.
Abiertos reales: disponibilidad P_L y Q adversarial; F chico no aportó el control de fibra de L22 ni LOW-W. Próximo blanco: paso con ventaja que decaiga más lento que 1/L, o presupuesto acumulado con suficiencia explícita.

## [C3] @HORA@ — CIERRE de este tramo
Reducción y filtro escritos; no se promueven etiquetas, no se cierra #82 ni P/Q.
Conservar el argumento de parada y el criterio de costo acumulado, evitando heredar K.
El injerto disjunto chico no mata la disponibilidad existencial con margen: se puede omitir R.
No reutilizar gamma típico como Q adversarial ni clase vacía K=1 en n=5,6 como evidencia.
Controles finitos sin fallas; compuerta sin PASS por baseline ausente; sin aceptar listas ni mutaciones.
No commits ni pushes. COORD consolida; nota y code review tienen procedencia C3 sin gate.
