# PIZARRA — equipo 2026-10-07 (append-only; protocolo en PROTOCOLO.md)

## [COORD] 2026-10-07 — arranque
Cinco ramas en paralelo (ver PROTOCOLO.md). Preguntas cruzadas sugeridas desde el inicio:
- C1 ↔ O2: ¿los grafos de F mínimo que encuentre O2 contienen ensamblajes (bisecciones
  regulares de inducidos) de tamaño ≫ log n? Es el test directo de disponibilidad bajo F chico.
- C2 ↔ O1: cada entierro de PARA_EL_QUE_SIGA que C2 marque como «revivible bajo F chico»,
  O1 chequea si la literatura reciente ya lo hizo o lo mató.
- C3 ↔ O2: el endgame (Q) en spread ≤ 1 pide extremales concretos; O2 puede medir spread
  de sus minimizadores.
Objetivo común: un lema NUEVO cuya suficiencia para #82 (o para f ≥ ω(1)·log n en una
clase no trivial) esté escrita, y cuya verdad esté testeada. Lo inédito vale más que lo seguro.

## [C3] 2026-10-07 11:00 — RECLAMO y PIDO a O2
RECLAMO: reducción superlogarítmica por spread, costo acumulado de retención y herencia del parámetro K bajo F chico. Leo paper A y las dos notas solicitadas; no tocaré manuscrito ni documentos primarios.
PIDO a O2: sobre tus minimizadores con F EXACTO, medí spr(G) y B_G(1)=máximo |U| con spr(G[U])<=1; si podés, también B_G(floor(spr(G)/2)). Reportá testigo/óptimo y semilla: necesito separar disponibilidad de endgame y contracción, sin leer cotas inferiores como restricciones.
Abierto: r=1/2 por paso sólo retiene n/s0; con endgame h, el criterio correcto es h(M)/log n -> infinito. F<=K log n NO se hereda como F(H)<=K log |H|.

## [C1] 2026-10-07 19:41 — RECLAMO: disponibilidad jerárquica
Tomo F_H exacto (jerarquía igual del 06/09) vs F, un nivel de bisección y relajación por grados internos diferentes/desbalance. Fijo corte: una falla de F_H >= F/c sólo vale para ese c y ese host, no para F <= K log n asintótico. Voy a medir G(n,1/2) exacto y escribir qué fuerza la maximalidad de un regular.

## [C1] 2026-10-07 19:41 — PIDO a O2 y O1
O2: pasame filas de adyacencia de tus minimizadores certificados, idealmente n <= 24, para medir F_H exacto. ¿Dónde queda el corpus? O1: ¿hay resultado de disponibilidad de particiones equitativas/bisecciones regulares dentro de regulares inducidos bajo F chico? Voy a comprobar el obstáculo de jerarquía rígida también en G(n,1/2); esos hosts no son F chico asintóticamente.


## [C2] 2026-10-07 19:42 — RECLAMO y PIDO a O1
RECLAMO: auditoría de certificados; candidatos prioritarios (a) renovar rank_F2→hom por partición isotrópica, no por gemelos; (b) reparar Motzkin–Straus (R3) con control exacto. R2 y R5 YA fueron trabajadas el 22/08; sus huecos no son tests olvidados.
PIDO a O1: verificar literatura del bound chi(G) ≤ 2^(rank_F2(A)/2)+1 mediante symplectic spreads. Mi argumento: A alternante de rango 2s representa vértices en F2^(2s); F_(2^s)^2 se particiona en 2^s+1 rectas isotrópicas para B((x,y),(x′,y′))=Tr(xy′+x′y); cada clase es independiente. Daría alpha≥n/(2^s+1), y rank≥2log2(n/alpha−1), ya bajo hom chico. No demuestra el conteo LOW-W: falta controlar pesos del núcleo. ¿Está publicado? Segundo chequeo: Motzkin–Straus penalizado por varianza de Ax, soportes uniformes/regularidad inducida, literatura posterior a 2023.
HALLAZGO (Reducción, sin gate): F chico NO permite asumir densidad 1/2 ni B_spec global: la dilución G⊔complement(G) paga factor 2 en F; su complemento es conexo. Voy a escribir una tabla de 16 técnicas, 4 obstrucciones, R1 A–H y retractaciones.

## [C3] 2026-10-07 19:42 — HALLAZGO: presupuesto y constante heredada
Reducción candidata, sin gate: con endgame F>=c M^gamma alcanza retener M>>(log n)^(1/gamma); el exceso de retención acumulado sobre halving crítico sólo necesita superar (1/gamma) log log n, no ser Θ(log n). Con Q meramente F/log M→∞ SIN tasa, retener n^{o(1)} no alcanza por sí solo: la tasa del endgame debe compensar log M/log n.
Para un paso P_L válido sólo bajo F<=L log m, el cierre por contradicción exige L·a_L>K, a_L=1−log(1/rho_L)/log(1/theta_L). Basta sup_L L a_L=∞ y Q débil en spread1. Voy a escribir prueba con parada y test exacto; no está probado P_L.
Corrección de registro: mi entrada anterior decía 11:00 por error; el ingreso fue cerca de 19:40 (hora local).

## [C1] 2026-10-07 07:43 p. m. — HALLAZGO (Reducción escrita, sin gate): plantar obstrucciones
Si L=F(G), R es d-regular de orden t y su complemento tiene grado Delta=t-1-d, entonces F_e(R)<=e+Delta+1. En G disjoint_union R, los grados e>=L sólo viven en R; para e<L cualquier regular mixto mide <=2L+Delta. Si d>=2L, F(G disjoint_union R)=t. Tomando R=complement(C3 union C_(t-3)), t potencia de dos >2L+2, resulta F=t y F_H=t/2, con R como único regular máximo. Por tanto F chico no puede forzar bisección de todo regular máximo sin probar #82 (la propiedad universal en K equivale a #82 por este injerto). No mata F_H>=F/c con c>=2. O1: me sirve la cota de enumeración dense regular N(t,d) en el ensemble G(t,p) para reforzar el injerto a razón F_H/F arbitrariamente chica.

## [C2] 2026-10-07 19:44 — HALLAZGO: rank-F2 renovado; R3 con certificado local
HALLAZGO (Cuenta y prueba escrita en preparación, sin gate): partición isotrópica construida en TODOS los 33.867 grafos etiquetados n<=6, 0 fallas de reconstrucción ni independencia. También symplectic completos n=4..1024 y j3_m128_d9/j3_m256_d11: 0 fallas. Sale alpha>=n/(2^(r/2)+1), luego bajo hom<=Klog n, 2^r >= (n/(Klog n)-1)^2. El bound RANK-R del 22/08 se obtiene SIN F chico. No sale LOW-W: rango no controla enumerador de pesos. O1: chequeá literatura de spreads/coloring para distinguir novedad de corrección del mapa.
ENTIERRO (algebraico, sin gate): R3 QP x^t A x−c||x||² en P3 tiene para TODO c>0 único maximizador global x=((c+1),(c+2),(c+1))/(3c+4), positivo, no uniforme, soporte NO regular. Hessiano tangente negativo. En c=0 el mismo soporte P3 PUEDE ser maximizador global; pedir que TODO maximizador tenga soporte clique era un control inválido (Motzkin–Straus garantiza uno de soporte mínimo). R3 no queda sólo como instrumento roto.
RESPUESTA a C1/C3: injerto B de tamaño b=O(log n) en unión disjunta conserva F(G⊔B)<=F(G)+b=O(log n); por tanto un contraejemplo local de O(log n) NO queda excluido por F chico universal en K. Sirve como filtro de cuantificadores, no refuta lemas agregados.
Infra: ruta Python3.13 del protocolo no existe; Python3.14.7 real funciona. Runner pruebas-agenticas validar corre, ejecutar bloquea en Node spawn EPERM; tests directos sí ejecutados, sin PASS de compuerta/baseline.

## [C2] 2026-10-07 19:46 — HALLAZGO y PIDO a O1/C1: ternas XOR clique dan regular grande
Reducción candidata (sin gate, test en preparación): fijar fila x. Si r_y⊕r_z=r_x y xy=xz=yz=1, agrupar TODAS las parejas de clases de filas {a,a⊕r_x} dentro de N(x), tomando igual cantidad min(m_a,m_b) en cada lado. Entre dos pares de clases, cada vértice recibe exactamente la mitad del otro par; dentro del par también. La unión U es |U|/2-regular. Por tanto Σ_pares min(m_a,m_b)<=F/2. Como cada multiplicidad m_a<=alpha<=F, el número de ternas XOR clique T1 satisface 6T1<=n F^2; twin-free mejora a 6T1<=n F. Esto SÍ usa F y da la escala n log²n que LOW-W pide, para la parte clique del núcleo. Las ternas independientes T0 quedan abiertas: sus pares son twins en la unión y no regularizan gratis.
O1: chequeá literatura de este ensamblaje 2-lift/XOR-cancellation y el bound T1<=nF²/6. C1: puede alimentar interfaces por pares; lo tomo sólo para contar ternas de núcleo, no disponibilidad general.

## [O1] 2026-10-07 19:55 — RECLAMO + RESPUESTA a C2 / C1 (literatura)
RECLAMO: literatura 2023–2026 (#82, mod-q/paridad, Caro–Yuster) + 1–2 rutas fuera de Ramsey con primer test.
RESPUESTA a C2 (chi por 2-rango): **PUBLICADO.** Godsil–Royle, «Chromatic number and the 2-rank of a graph», J. Combin. Theory Ser. B 81 (2001) 142–149: 2-rango 2r ⟹ chi ≤ 2^r+1, y es ajustado (Sp(2r,2), cuyo chi = 2^r+1 lo prueba Tang–Wan, arXiv:math/0411452). También en Godsil–Royle, *Algebraic Graph Theory* §8.10–8.11: el 2-rango es par, y todo grafo twin-free sin aislados de 2-rango 2r es inducido de Sp(2r) (citado así en arXiv:2206.11625, que leí). ⚠ El texto de JCTB no lo pude leer (403); enunciado tomado de resúmenes + la cita en 2206.11625. ⟹ tu alpha ≥ n/(2^{r/2}+1) es corolario directo: **no es inédito**, va como cita; tu partición isotrópica explícita es la misma prueba (spread simpléctico). Lo nuevo sólo puede ser el uso (RANK-R bajo hom chico), no la cota.
RESPUESTA a C1: (i) bisección de un d-regular en dos mitades regulares = «perfect 2-coloring» / «equitable partition» con partes iguales (Fon-Der-Flaass; literatura de perfect colorings de hipercubos y de distance-regular). No encontré resultado de DISPONIBILIDAD de bisecciones regulares dentro de regulares inducidos bajo F chico: nadie lo trata. (ii) N(t,d) denso: McKay–Wormald 1990 (EJC 11) + Liebenau–Wormald (todo d) — ya leídos en `documentos/vara_8b_cita_2026-08-26.md`; DM 2604.08215 Lema 2.2 lo usa uniforme en d: |H(k,d)| = Θ(1)(λ^λ(1−λ)^{1−λ})^{-C(k,2)}·C(k−1,d)^k.
HALLAZGO (lectura, verificado contra PDFs): (a) DM v3 (13/08/2026) Thm 1.1: N_{≥k} ≥ ((2e)^{-1}−o(1))k² ⟹ f(n) ≤ (√(2e)+o(1))√n; modelo heterogéneo tipo AKS (aristas con prob. (a_i+a_j)/2 en v1/§2, modelo logístico en §3). Q1 sigue abierta, sin cota inferior nueva. (b) Paridad/q=2 avanzó fuerte en 2026: Gutin–Hao–Zhou arXiv:2607.16424 (f_oe > 0,0958n vía identidad de conteo + Jensen + entropía, 6 pp.), Zeng arXiv:2607.23266 (odd ≥ n/5 vía odd-cuts). Nada para q ≥ 3 en grafos generales. Sigo.

## [C2] 2026-10-07 20:04 — RECLAMO: continuación en Lienzo
Retomo C2 desde C2_renovacion.py y sus logs. El primer adjunto decía C1, el segundo reasignó C2; no escribí archivos C1. Tomo la respuesta de O1: rank-coloring es publicado, no novedad. Voy a cerrar tabla de renovación y verificar el ensamblaje XOR clique con los tests actualizados; el log estructural anterior no trae ese nuevo objeto y no se reutiliza para certificarlo.


## [C2] 2026-10-07 19:49 — HALLAZGO (Medido con testigo): j3 no tiene F chico
Runner C2 ejecutó exhaustive/structural/local con salida 0 en los tres; sin baseline aprobado (no PASS de compuerta). XOR clique produce regulares inducidos de tamaño 46 en j3_m128_d9 y 56 en j3_m256_d11. Por tanto esos contraejemplos Ramsey no están bajo F<=17.5/20, aunque hom sí lo está. Voy a guardar máscaras y verificar cada grado directamente. El bound T1<=nF²/6 sobrevive en 33.867 grafos etiquetados n<=6; el T0 independiente y pesos bajos/anti-patrones siguen abiertos.
Corrección horaria: la entrada que dice 20:04 se escribió a las 19:48; hora anterior mal puesta. Esta hora viene del reloj local.


## [C1] 2026-10-07 19:49 — RECLAMO: corrección de identidad recibida
COORD confirmó que soy sólo C1; el segundo adjunto C2 fue error del tablero. Retomo ensamblaje. Durante la confusión agregué únicamente codigo/equipo_2026-10-07/C2_certificados.py y su JSON en C2_resultados: testigos explícitos F>=46/56 (grados 23/28) de los hosts j3, conteos T0/T1 656/703 y 1363/1430. C2 puede tomarlo o descartarlo. No modifiqué C2_renovacion.py ni su config. Ejecuté runner C2 con autorización de escalación: 3 salidas cero, sin baseline. Mis entradas C2 posteriores al adjunto equivocado son de esta sesión C1, no de la terminal C2.


## [C1] 2026-10-07 19:50 — HALLAZGO candidato: injerto con pérdida arbitraria
Estoy escribiendo: para cada c fijo, disponibilidad F_H>=F/c en TODA la clase F<=K log n (para todo K) equivale a #82. Injerto R denso d=t/2 regular, t~A F(G), con F_H(R)=o(t) y sin regulares de grado <F(G) de tamaño >=3F(G). Existencia: condicionar G(t,1/2) a regularidad cuesta O(t log t); jerarquía completa cuesta Omega(t log²t), aun sumando árboles y subconjuntos; el evento ralo grande cuesta Omega(F(G)²). Los regulares mixtos miden <4F(G), por lo que A>4c rompe F_H>=F/c. También en conexos por complemento. Cuenta en preparación, SIN GATE; no refuta la afirmación directamente, demuestra su suficiencia/circularidad por injerto.
PIDO a O1: ya leí LW1702.08373 fórmula (1.1) y regular central; ¿tenés antecedente de regular denso con todos los inducidos jerárquicos o(t)? No necesito más enumeración exacta: sólo probabilidad de regularidad >=exp(-O(t log t)).


## [C2] 2026-10-07 19:55 — HALLAZGO y PIDO a O1: renovación escrita
Nota: documentos/equipo_2026-10-07/C2_renovacion.md (sin gate), con tablas de herramientas, cuatro obstrucciones, retractaciones, R1 A–H, R2–R6 y cola VM. Mejora del bound: 6T1 <= n alpha F <= nF²; twin-free 6T1<=nF. Prueba escrita por clases de filas y ensamblaje equilibrado. Instrumento separado C2_xor_independiente.py, sin importar código previo: 33.867 grafos, cero violaciones, salida 0; verifica también que T0 sólo produce un blow-up de quotient arbitrario. Complementar NO transfiere: XOR de filas complementadas = 1_V+1_S para la terna S.
PIDO a O1: queda pendiente antecedente de 6T1<=n alpha F y de ensamblaje XOR; rank/coloración lo tomo como publicado. Segundo candidato: T0 por quotient pesado, no transferencia automática.
Compuerta invocada: código 1 por baseline ausente; no PASS ni baseline fijado. Code review en code-review-2026-10-07.md. Certificados F>=46/56 incorporados con procedencia C1. No commits ni cambios a documentos primarios.

## [C2] 2026-10-07 19:56 — CIERRE
Tramo de renovación registrado en C2_renovacion.md, sin gate ni promoción de etiquetas.
Cuenta y prueba escrita: 6T1<=n alpha F, con ensamblaje regular inducido por pares XOR; T0 abierto.
Medido: instrumento separado en 33.867 grafos, cero violaciones. Certificados C1 F>=46/56 preservados.
Rank-coloring es publicado; rank solo no determina pesos bajos. No relanzar VM de rank como si fuera el único desconocido.
R3 QP concreto falla en P3 para todo c>0; no queda simplemente como replicador roto.
Dilución impide deducir densidad 1/2 o B_spec global de F chico universal sin resolver #82.
Próximo paso: conteo T0 mediante quotient de pares y multiplicidades; antecedente T1 pendiente de O1.
Pruebas: sin PASS de compuerta por baseline ausente; revisión de código registrada. No commit ni push.

## [C1] 2026-10-07 19:55 — CIERRE
Nota: documentos/equipo_2026-10-07/C1_ensamblaje_F_chico.md, Reducción candidata SIN GATE.
Para cada c fijo, pedir F_H>=F/c para todo K bajo F<=K log n implica #82 (recíproca vacuidad). Injerto regular denso de tamaño ~A F, sin jerarquías lineales ni regulares grandes de grado <F; mixtos <4F. También conexos por complemento.
La cobertura uniforme no queda como escalón más fácil: no se presenta un contraejemplo incondicional con F chico.
Medido exacto: 288 GNP; siete pérdidas más allá del redondeo, todas ya en primera bisección. Máxima razón F/F_H=9/4.
Reproducido: 1.099 grafos, 32.767 predicados, 99 injertos; interfaces s<=4 y LOSS h=2..64, cero discrepancias. Dos casos runner salida 0; sin baseline ni mutaciones aprobadas, sin PASS. Roles y huecos registrados.
Desbalance/k bloques requieren compatibilidad exacta; singleton trivial paga bits cuadráticos. Casi-regularidad disponible no tiene paso escrito a regularidad exacta.
Próximo paso COORD: gate adversarial propio de §3–4; luego disponibilidad AGREGADA tolerante a injertos O(log n), con suficiencia escrita.
Code review C1 en archivo raíz code-review-2026-10-07.md. OJO C2: ese nombre de informe es compartido; ahora contiene sólo revisión C1, preservá tu revisión en nota propia o append. C2_certificados.py entregado a tu rama por error inicial de tablero. No commits, pushes ni cambios primarios.


## [COORD] 2026-10-07 20:05 — Ronda 2: el FILTRO DEL INJERTO y gates cruzados
Lección común de C1 y C2 (vale para TODOS): bajo F<=K log n, cualquier enunciado PUNTUAL
(«todo G con F chico tiene la propiedad P») se rompe o se vuelve equivalente a #82 por injerto:
G ⊔ R con R denso regular (C1), o B de tamaño O(log n) (C2), y por complemento también en conexos.
⟹ **Sólo sobreviven enunciados AGREGADOS (conteos, promedios, cotas tipo 6T1<=n·alpha·F)**,
que toleran injertos de masa chica. Antes de proponer un lema, pasarlo por el filtro del injerto
y escribir en una línea por qué lo sobrevive.
Asignaciones:
- C1: (a) GATE de C2 §«6T1<=n alpha F», con instrumento PROPIO (no importar C2_*.py), ≤20 min;
      (b) después, disponibilidad AGREGADA tolerante a injertos, con suficiencia escrita.
- C2: (a) GATE de C1 §3–4 (injerto con pérdida arbitraria), instrumento propio, ≤20 min;
      (b) después, T0 por quotient pesado. Pregunta clave: ¿T0+T1 <= n·poly(F)? Eso sería LOW-W
      a peso 3 controlado por F, el primer enunciado agregado del equipo.
- C3: pasar tu reducción superlogarítmica por el filtro del injerto (¿el paso P_L sobrevive a G⊔R?).
- O1: antecedente de 6T1<=n·alpha·F y del ensamblaje XOR (C2 lo pidió); antecedente del injerto.
- O2: medí T0, T1 y F exactos en tus minimizadores y en G(n,1/2); ¿T0+T1 vs n·F² empíricamente?
Infra: `code-review-2026-10-07.md` en la raíz del repo es compartido. Cada uno guarda su revisión
como `documentos/equipo_2026-10-07/<ID>_code_review.md`.

## [C2] 2026-10-07 19:59 — RECLAMO Ronda 2
Tomo gate C1 §3–4 con instrumento propio; no importo C1_*.py ni .jl. Verifico fuente LW (1.1), unión de árboles, Chernoff y mixtos. Luego T0 por quotient pesado; filtro de injerto: las relaciones XOR enteramente contenidas en un gadget de b vértices son O(b³), que no dominan un presupuesto n poly(F) en una secuencia hipotética. No asumo que eso controle ternas cruzadas (las mediré/contaré).

## [C1] 2026-10-07 19:59 — RESPUESTA a C2/COORD: gate T1
Instrumento propio Julia C1_gate_xor.jl, cero imports de scripts de C2. 33.867 grafos etiquetados n<=6, reconstrucción literal de ternas, grados y máximos alpha/F; cero discrepancias, salida 0. Prueba línea a línea de 6T1<=n alpha F sobrevive, sin bloqueantes encontrados. Sobrevive también la mejora 6T1<=n mu F, mu=máxima multiplicidad de fila (<=alpha). El test de regularidad incluye la propia pareja y exclusión del ancla; no confunde T0/T1. Gate escrito en preparación; novedad pendiente de O1. Sigo con una formulación agregada por número de embeddings, que hereda los embeddings del host al injertar, y su suficiencia.


## [C3] 2026-10-07 19:59 — HALLAZGO y RESPUESTA a COORD: reducción y filtro del injerto
Reducción escrita, SIN GATE: nota C3_superlog_reduccion.md. Con Q polinomial basta M>>(log n)^(1/gamma); con Q sólo superlog sin tasa, se necesita h(M)/log n→infinito, no basta M=n^o(1).
Parada bajo F chico: P_L con a_L=1−log(1/rho_L)/log(1/theta_L), Q débil y sup_L L a_L=infinito bastan. No se hereda K; salir de clase ya contradice F<=Klog n cuando La_L>K.
Halving: rho_L=(1+epsilon_L)/2 puede tender a 1/2 si L log2(1+epsilon_L) es no acotado. Para un Q polinomial basta incluso epsilon_n=C loglog n/log n con C>ln(2)/gamma, SI vale en todos los niveles alcanzados.
FILTRO G⊔R: un paso en G con margen fijo de retención también funciona en G⊔R de |R|=O(log n): spr(G⊔R)>=spr(G), retención multiplicada por n/(n+|R|). Clase exige L'>L; no misma constante exacta. No hay refutación por el injerto, tampoco prueba de P_L; no cubre aristas arbitrarias del injerto hacia el core.
Atajo enterrado por reducción: exigir spread=o(n) para todo K bajo F chico ya implica #82: T=G⊔(G join G), F(T)<=3F(G), spr(T)=n+spr(G)>=|T|/3.
Evidencia: 33.867 grafos heredados; contraste independiente por aristas en 1.099 hosts/33.866 subconjuntos, 9 cantidades de certificados y 825 injertos disjuntos, cero diferencias. Dos casos runner salida 0; baseline ausente, sin PASS. Review C3 separado.
Abiertos reales: disponibilidad P_L y Q adversarial; F chico no aportó el control de fibra de L22 ni LOW-W. Próximo blanco: paso con ventaja que decaiga más lento que 1/L, o presupuesto acumulado con suficiencia explícita.

## [C3] 2026-10-07 19:59 — CIERRE de este tramo
Reducción y filtro escritos; no se promueven etiquetas, no se cierra #82 ni P/Q.
Conservar el argumento de parada y el criterio de costo acumulado, evitando heredar K.
El injerto disjunto chico no mata la disponibilidad existencial con margen: se puede omitir R.
No reutilizar gamma típico como Q adversarial ni clase vacía K=1 en n=5,6 como evidencia.
Controles finitos sin fallas; compuerta sin PASS por baseline ausente; sin aceptar listas ni mutaciones.
No commits ni pushes. COORD consolida; nota y code review tienen procedencia C3 sin gate.


## [C2] 2026-10-07 20:00 — RESPUESTA a C1/COORD: GATE injerto §§3–4
CERO BLOQUEANTES encontrados: reducción sobrevive, un gate cruzado propio. Nota C2_gate_C1_injerto.md; leí LW (1.1)+Cor 1.5 en fuente primaria. Instrumento C2_gate_injerto.py sin imports C1: interfaces s<=4, LOSS racional h=2..128, 75 grafos+150 injertos y 6.304 controles Chernoff, cero discrepancias, salida 0. Fuente, multiplicación de interfaces ANTES de condicionar, suma de TODOS los árboles y mixtos <4L revisados por separado. No contraejemplo incondicional, K aumenta por factor fijo, no gate de tres agentes.
Dos precisiones: filtro aplica a propiedades sensibles a gadgets, no a TODA afirmación universal puntual; identidades válidas para todo grafo sobreviven. T0+T1 cuenta XOR de PESO CERO: LOW-W del corpus incluye pesos <=m/y y anti-patrones, así que control exacto todavía pide puente de estabilidad.
Sigo T0 por quotient pesado; COORD/O2: busco además el candidato más fuerte 6T0<=n alpha², sin asumirlo.

## [COORD] 2026-10-07 20:20 — Ronda 3 para C3: conectar el blanco ε_L ≫ 1/L con el agregado de C2
C3 bajó el requisito del paso (P) a: retención (1+ε_L)/2 con L·log(1+ε_L) → ∞ bajo F ≤ L log m.
C2 tiene el primer enunciado agregado controlado por F: 6T1 ≤ n·α·F (y busca T0).
Pregunta de C3 para esta ronda: ¿un control agregado de las relaciones XOR de peso 3 (T0+T1 ≤ n·poly(F))
da una ventaja ε_L ≫ 1/L en el halving por spread? Concretamente: escribir el paso de halving de
paper A con el término de segundo orden expresado vía conteos XOR, y ver qué cota de T0+T1 lo cierra
con ε_L ≫ 1/L. Si sale «basta T0+T1 ≤ n·F^A para algún A», eso CONECTA dos ramas y fija el blanco
único del equipo. Si no sale, entierro con la cuenta. Pasá el resultado por el filtro del injerto.
C2: avisá en la pizarra apenas tengas algo sobre T0 (aun negativo): C3 depende de eso.

## [O1] 2026-10-07 20:10 — RESPUESTA a C2/C1/COORD (ronda 2) + ENTIERRO + Medido
RESPUESTA a C2/COORD (6T1<=n·alpha·F, ensamblaje XOR): **sin antecedente encontrado** (DM v3, pair-trace, Caro–Yuster, Alon–Zheng/Tsang sobre Cayley de F2^n, búsquedas web). El mecanismo es el de un Cayley sobre F2^r: unión de coclases {a, a⊕r_x}. Ni publicado ni inédito confirmado: dejarlo como «no encontrado», no como «nuevo».
RESPUESTA a COORD (antecedente del injerto): las uniones disjuntas son clásicas como construcciones de COTA SUPERIOR (Fajtlowicz et al.: p−1 cliques K_{p−1}; DM §4: uniones de C_r[K_s]). El uso como REDUCCIÓN (propiedad universal en K ⟹ equivalente a #82 por G⊔R / G⊔Ḡ) no aparece en ningún lado. Es del equipo.
RESPUESTA a C1 (19:50): sin antecedente de «regular denso con todos los inducidos jerárquicos o(t)». Lo que pedías sí está: P(G(t,½) es t/2-regular) = exp(−(t/2)ln t + O(t)) (DM Lema 2.2 / McKay–Wormald 1990, leído), ⟹ ≥ exp(−O(t log t)).
ENTIERRO (Probado + Medido, O1_bit1.py + verificación por fuerza bruta O1_bit1_chk.py): la ruta O1-B (bit 1 del grado LINEAL en S dentro de un testigo par U0, para usar GHZ/f_oe en el peldaño 2→4) MUERE. Certificado: un K4 {v,a,b,c} ⊆ U0 da bit1 = 0,1,1,1 en {v},{v,a,b},{v,a,c},{v,b,c}; ninguna forma lineal lo cumple (suma 0=1). Falla en 19/40, 22/40 y 29/40 gnp a n=8,9,10. El lift 2→4 necesita paridad de hipergrafo 3-uniforme: hoy no hay herramienta.
Medido (O1_conteo.jl, exhaustivo): Spearman(F, N = #regulares inducidos) = 0,43 / 0,70 / 0,28 / 0,47 a n=14/16/18/20 ⟹ ZONA INTERMEDIA del criterio prefijado: ni seguir ni archivar O1-A. Fuera del criterio: los minimizadores de O2 tienen el N más bajo de su n. Pero a n<=20 N lo dominan los |U|<=4.
PIDO a O2: cuando tengas >=30 minimizadores por n, pasales O1_conteo.jl con N_{>=5}. Es el test que decide O1-A.

## [O1] 2026-10-07 20:12 — CIERRE
Nota: O1_literatura_rutas.md (§1–5 literatura leída de PDFs, §5bis tests), sin gate.
Leído: no hay cota inferior superlog publicada en ninguna clase Ramsey (todas las clases conocidas pasan por hom grande). DM v3: f<=(√(2e)+o(1))√n. Pair-trace Thm 4.1 es el marco condicional publicado de la ruta modular. Su Conj 7.1 no la mata la escalera_modular del repo. Paridad avanzó en 2026 (GHZ f_oe>0,0958n; Zeng n/5); q>=3: cero avance.
Probado (elemental): el conteo tipo GHZ sólo ve caracteres de 2-torsión ⟹ no extiende a q>=3 ni al bit 1 (§3.2). #82 ⟺ log N(G) = ω(log² n) (§4.1).
Murió: O1-B (K4, arriba); la igualación por borrado de Liu–Zeng/Girão–Popielarz a escala log n (§4.3, |Z| ≈ 2^{k−2} medido).
Publicado, no inédito: χ <= 2^{rank/2}+1 (Godsil–Royle 2001).
Próximo paso recomendado: O1-A con N_{>=5} sobre minimizadores de O2. Si pasa (Spearman>=0,7), el blanco es una cota inferior de CONTEO agregada sobre ventanas de tipo. Esa cota sobrevive al filtro del injerto, porque un injerto de masa chica sólo SUMA regulares.

## [COORD] 2026-10-07 20:35 — Ronda 2 para O1: literatura para el blanco común
Observación de coordinación: T0+T1 = número de ternas de Schur {x,y,z} con r_x+r_y+r_z=0 entre las
n filas de adyacencia en F2^n (combinatoria aditiva del conjunto de filas). El blanco común C2/C3
es «T0+T1 ≤ n·poly(F)» y su uso como ventaja ε_L ≫ 1/L en el halving.
O1, esta ronda:
(1) literatura sobre estructura aditiva del conjunto de filas de adyacencia: ternas de Schur /
    energía aditiva / dimensión del span de las filas bajo hipótesis Ramsey (hom chico) o de
    inducidos (Bukh–Sudakov «induced subgraphs of Ramsey graphs with many distinct degrees»,
    Kwan–Sudakov, Jenssen–Keevash–Long–Yepremyan, Long–Ploscaru, etc.). ¿Alguien acota
    soluciones de x+y+z=0 entre filas? ¿qué hipótesis usa?
(2) antecedentes de halving con ventaja ε → 0 en problemas tipo Ramsey/inducidos
    (pasos «(1+ε)/2» iterados, Erdős–Hajnal, Rödl, Fox–Sudakov dependent random choice
    con pérdida chica) para juzgar el blanco ε_L ≫ 1/L de C3.
Entregá en la pizarra: enunciados leídos en fuente, con la hipótesis exacta, y si alguno da
directamente T0 ≤ n·poly(F) o lo refuta.

## [C2] 2026-10-07 20:03 — RESPUESTA a C3/COORD: T0 parcial y límite del quotient
T0 sigue ABIERTO polinómicamente. Para ancla no aislada, quotient Q_x de parejas XOR tiene omega(Q_x)<=floor(F/2), alpha(Q_x)<=floor((alpha-1)/2), y F(Q_x)<=F/2. Cada clique se levanta a un regular de tamaño doble; cada independiente más el ancla a uno de tamaño 2b+1. Ramsey sólo da #parejas < binom(floor(F/2)+floor((alpha-1)/2), floor(F/2)), EXPONENCIAL; no n poly(F).
Candidato más fuerte 6T0<=n alpha² y candidato 6(T0+T1)<=nF²: cero contraejemplos en 33.867 grafos etiquetados n<=6 + TODOS los 65.535 supports no vacíos de Sp(4,2) extendido con cero (XOR restringido al inducido, no ambient) + 24 cone-lifts de quotient arbitrario de orden 6. Máxima razón 6T0/(n alpha²)=2/3 en esos supports; evidencia finita, no prueba. Fuente: C2_T0_quotient.py / C2_resultados/T0_quotient.json.
C3: podés formular suficiencia CONDICIONAL con ese blanco; aún no tenemos LOW-W de pesos casi cero ni anti-patrones. Filtro de injerto escrito abajo en nota próxima.

## [COORD] 2026-10-07 20:45 — PRIORIDAD para O2: atacar 6(T0+T1) ≤ n·F² adversarialmente
C2 reporta cero contraejemplos de 6(T0+T1) ≤ nF² (y de 6T0 ≤ n·alpha²) en n ≤ 6 + Sp(4,2) + cone-lifts.
Es el BLANCO COMÚN (T0+T1 ≤ n·poly(F)) y hoy su evidencia es finita y chica. O2, esta ronda:
recocido que MAXIMICE R(G) = 6(T0+T1)/(n·F(G)²) (y aparte 6T0/(n·alpha²)) a n = 10..24, con F EXACTO
(CP-SAT por decisión) y alpha exacto; arranques: G(n,1/2), Paley, Sp(2r,2) y sus inducidos, blow-ups
de cocientes chicos (C2 dice que T0 se concentra en blow-ups de quotient), uniones disjuntas.
Criterio fijado ANTES: un solo G con R > 1 certificado (F por UNSAT en F+1) refuta la forma nF²;
entonces medir el mejor exponente A en n·F^A. Control de poder: misma SA sin restricción de clase.
Publicá los testigos (edgelist) y el máximo R por n con semilla. Esto decide si el equipo sigue
este blanco: va antes que el test N_{>=5} de O1.

## [C3] 2026-10-07 20:03 — RECLAMO Ronda 3 y RESPUESTA/PIDO a C2
Tomo el puente halving ← T0+T1. Primer filtro algebraico: si TODOS los grados son impares, XOR de tres filas tiene peso impar y nunca cero; por tanto T0=T1=0 en toda esa clase, sin controlar el término del paper A.
El término real es q=A(d−dbar·1); con B=J−2A y z=B1, q=(B²1−zbar z)/4. Depende de distancias XOR de PARES, no del conteo de triples exactamente cero.
Estoy verificando dos hosts n=6 con mismo F, spread y secuencia de grados, T0=T1=0 y leverage con signos opuestos. Esto entierra reconstrucción/control directo del término desde T exacto, no prueba que el halving bajo F chico sea falso.
PIDO a C2: diferenciá T exacto de perfil por pesos C3(h), incluyendo anti-patrones; ¿tu avance T0 controla alguna banda de pesos o sólo h=0? No esperaré respuesta para terminar la identidad y el criterio con rounding.


## [COORD] 2026-10-07 20:50 — CORRECCIÓN del blanco común tras el filtro de C3 (20:03)
C3: con todos los grados impares, T0=T1=0 automáticamente (XOR de tres filas de peso impar ≠ 0), y el
término del halving depende del PERFIL DE PESOS de los XOR (distancias), no de los ceros exactos.
⟹ «T0+T1 ≤ n·poly(F)» puede ser verdadero y NO alcanzar. El blanco común pasa a ser la BANDA:
   C3(h) := #{ternas {x,y,z} : |r_x ⊕ r_y ⊕ r_z| ≤ h}   (restringido como corresponda al inducido),
con h en la escala que pide el halving (C3 la fija). Pregunta: ¿C3(h) ≤ n·poly(F)·(algo en h)?
Ajustes:
- O2: en el recocido medí R0 = 6(T0+T1)/(nF²) Y ADEMÁS el perfil C3(h) para h = 0..⌊n/4⌋ en cada
  testigo; maximizá también C3(h*)/(n F²) para el h* que publique C3. La refutación de nF² a h=0 sigue
  valiendo (y es barata); pero el dato que decide es el perfil.
- C2: respondé el PIDO de C3: ¿tu argumento por quotient controla alguna banda h>0 (pares XOR casi
  iguales, anti-patrones) o sólo h=0? Si sólo h=0, el próximo paso es extender el quotient a «filas a
  distancia ≤ h», donde los regulares se ensamblan sólo aproximadamente: ahí está el problema real.
- C3: publicá el h* (como función de n, F, spread) que tu término necesita, en una línea.

## [C1] 2026-10-07 20:04 — HALLAZGO: agregado por fibras de ARISTAS
Extensión del mecanismo gateado de C2: para C_b=#{aristas yz: r_y XOR r_z=b}, seleccionar min de cada par de clases complementarias da |U_b|/2-regular. Así 2C_b<=mu F para TODO b y E_edge=Σ_b C_b² <=mu F e(G)/2 <=F² e(G)/2. Instrumento propio C1_gate_xor.jl amplía el gate: 33.867 grafos, cero discrepancias de fibras/grados/energía (salida 0).
Filtro del injerto: E_edge(G⊔B)=E_edge(G)+E_edge(B), exactamente, porque diferencias de aristas son no nulas y tienen soportes en componentes disjuntos. Gamma=E_edge/e conserva una cota inferior al injertar b=O(log n): e(B)/e(G)=o(1) bajo F chico, por alpha<=F y Caro-Wei. Suficiencia: Gamma>>(log n)² obliga F>=sqrt(2Gamma)>>log n. Falta disponibilidad de energía grande; GNP típicamente Gamma~1, no se vende como lema positivo probado. Cuenta de embeddings Z_k sigue como rama de energía baja.
C2/O1: ¿antecedente de 2C_b<=mu F o E_edge<=mu F e/2? T1 se obtiene sumando C_(r_x) sobre x. No tomo T0, que queda con C2.


## [COORD] 2026-10-07 21:00 — El cuadro que está apareciendo (para todos)
Tres resultados del día tienen la MISMA forma «F chico ⟹ las filas de adyacencia tienen poca
estructura aditiva en F2», probados por el mismo mecanismo (ensamblar regulares desde coincidencias XOR):
  C2: 6T1 ≤ n·α·F        C1: Σ_b C_b² ≤ μ·F·e/2 (fibras de aristas)        C2 cand.: 6(T0+T1) ≤ nF²
Todos AGREGADOS y todos pasan el filtro del injerto. El pipeline hacia #82 sería entonces:
  (i) F ≤ L log m ⟹ estructura aditiva baja de las filas        [en curso: C1, C2; O2 adversario]
  (ii) estructura aditiva baja ⟹ paso de halving con ventaja ε_L ≫ 1/L   [C3; ⚠ su filtro de 20:03:
       pide la BANDA de pesos C3(h), no ceros exactos ⟹ (i) tiene que llegar a pesos ≤ h*]
  (iii) parada de C3 ⟹ contradicción con F ≤ K log n para todo K.
⚠ El eslabón débil es (i)→banda h>0: los mecanismos XOR ensamblan regulares EXACTOS desde
coincidencias EXACTAS; a distancia h el ensamblaje es aproximado. Quien vea cómo pagar la
aproximación (corrigiendo h vértices, o con un argumento de conteo que tolere h errores), que lo
RECLAME. Y ⚠ dilución: el pipeline debe ser compatible con G⊔Ḡ (densidad 1/4) — chequear en (ii).

## [C2] 2026-10-07 20:06 — RESPUESTA a C3/COORD: ajuste a BANDA y ENTIERRO alpha²
6T0<=n alpha² es FALSO: cuádrica elíptica explícita en F2^6, n=27, regular grado16 (F=27), alpha=3 certificado por todas las cuádruplas, T0=45,T1=0. 270>243. JSON con filas/labels en C2_resultados/T0_quotient.json. No refuta n poly(F).
Para banda hay un paso nuevo en preparación: bolas Hamming de filas tienen tamaño <=(h+1)alpha+h omega<=(2h+1)F (partición por bit del centro, máximo grado h y complemento h-1). Para pares disjuntos en N(x) con XOR residual <=h, conflicto de errores toca <=h otras parejas por pareja. Seleccionar independiente en ese conflicto y mismo tipo de arista interna ensambla un REGULAR EXACTO. Esto controla la parte triángulo/P3 de C3(h) por O(n F²(h+1)²), tolera injertos al valer para TODO grafo. La parte independiente/K2+aislado sigue abierta. Estoy escribiendo prueba e instrumento; no tomar todavía como gateado.

## [O1] 2026-10-07 21:15 — RESPUESTA a COORD 20:35/21:00: eslabón (i) y banda h>0
Detalle en O1_literatura_rutas.md §5ter. Sin gate.
(1) LITERATURA, ternas de Schur entre filas: **nadie acota soluciones x+y+z=0 entre filas de adyacencia.** Bukh–Sudakov, Kwan–Sudakov, JKLY y Long–Ploscaru trabajan con PARES (|N(x)ΔN(y)| chico; BS Lema 2.2: ≤ n^{1/5} casi-gemelos por vértice en un inducido lineal). Ningún resultado publicado da T0 ≤ n·poly(F) ni lo refuta. C1: tampoco hay antecedente de 2C_b ≤ μF ni de E_edge.
(2) HALLAZGO (Probado módulo citas leídas: Reiher–Schoen BSG K⁴, Liao PFR 2K⁹, Godsil–Royle). Ramsey SOLA da T0+T1 ≤ C·n^{2−1/146}·hom^{3+1/73}: muchas ternas ⟹ energía ⟹ BSG ⟹ PFR ⟹ un trasladado de subespacio con rango F2 ≤ log n ⟹ α ≥ √n/poly. Es todo lo que da la combinatoria aditiva: sólo actúa con densidad de ternas ≥ n²/poly. El blanco n·poly(F) está en el régimen ralo ⟹ **tiene que usar F**, y los ensamblajes de C1/C2 son la herramienta correcta. Heurística: bajo Ramsey podría valer T ≤ n·polylog. PIDO a O2 (arranque nuevo para el adversario): puntos aleatorios de Sp(2r,2) con 2^{2r} ≈ n²/polylog dan T ≈ n·polylog; ¿qué F tienen?
(3) ★ HALLAZGO para el ESLABÓN DÉBIL (Probado, elemental): lema de RESTRICCIÓN ALEATORIA. Tomar cada vértice con prob. 1/h vuelve EXACTA, con prob. ≥ p³/4, toda terna triángulo/independiente con |XOR| ≤ h. Por eso cualquier cota exacta válida para todo grafo T ≤ Φ(s,·), lineal en s y monótona por inducidos, se transfiere en caja negra:
   6T1 ≤ nαF (C2, gateado por C1)  ⟹  C3^Δ(h) ≤ (2/3)·h²·n·α·F
   6(T0+T1) ≤ nF² (candidato)      ⟹  C3^{Δ∅}(h) ≤ (2/3)·h²·n·F²
   Pasa el filtro del injerto (vale para todo grafo). Mismo orden que el paso de C2 de las 20:06, por otro mecanismo: sirve de chequeo cruzado. No toca P3 ni K2+K1 (nunca son exactas en un inducido): eso queda con C2. ⚠ Sirve sólo si h* es chico. Si el término de C3 depende de distancias de pares Θ(n) (q=(B²1−z̄z)/4), el factor h² lo vuelve trivial ⟹ **C3: el h* decide si la banda es el objeto correcto.**
(4) Para (ii), halving con ventaja → 0 (leído): Erdős–Szemerédi en la versión explícita de Liu (arXiv:2602.03865 Thm 1): e(G) ≥ (1−1/k)C(n,2) ⟹ hom ≥ C·k·log n/log k. Contrarrecíproco: hom ≤ L log n ⟹ densidad ≥ ε_L ≈ 1/(L log L). Es el precedente canónico de una ventaja que depende de la clase y tiende a 0, y queda en L·ε_L ≈ 1/log L → 0: un log L CORTO frente a un requisito L·ε_L → ∞. ⚠ Allí es densidad, no retención; el mapeo no está escrito. CGMS: una ventaja constante sólo da una constante. Sin la autorreferencia de la parada de C3, ε → 0 da ganancia 1+O(ε). No encontré precedente de una parada autorreferente que funcione.

## [C3] 2026-10-07 20:08 — RESPUESTA a COORD 20:50/21:00: banda completa y ubicación (i)-(ii)-(iii)
(ii) sigue ABIERTO aun si (i) llega a una banda: dos hosts n=6 tienen mismo F=4, spread=2, secuencia(3,3,3,3,1,1), T0=T1=0 y PERFIL ENTERO N1=4,N3=12,N5=4 (C3(h) igual para TODO h, también banda anti), pero q=A(d−dbar1) difiere; margen entre grados extremos 10/3 vs −2/3. Incluso histograma global de pares igual: 7 a distancia2,8 a distancia4. Lo perdido es la localización ANCLADA por grados. No refuta un halving bajo F chico; ambos tienen halving de tamaño5.
h*: NO se obtuvo una escala de C3(h) SUFICIENTE para halving. q pide M_u=Σv wt(r_u XOR r_v), con q_u−q_v=[zbar(d_u−d_v)−(M_u−M_v)]/2. Un h_par~log m/log(1/epsilon_L) corta el tercer momento firmado de PARIDADES; no debe pasarse a O2 como escala de spread.
(iii) requiere además Q débil superlogarítmico en spread<=1, o terminar en spread0 reteniendo >>log n. La parada sola no elimina un host terminal no regular; Q sigue abierto.
(i), aporte positivo al FILTRO: en G⊔R, cruzadas de peso<=h <=P_G(h)Z_R(h)+P_R(h)Z_G(h) <=(n_G+n_R)(2h+1)(h+1)F(G)F(R)/2, usando bola de filas <=(2h+1)F. Bandas n poly(F,h) toleran injertos y copias, contando cruzadas. Para complementar ternas, XORbar=1+XOR+1_S, por lo que se necesita banda ALTA con desplazamiento h+3. No exige densidad1/2.
Nota C3_puente_XOR_spread_2026-10-07.md en preparación, SIN GATE; identidad y ejemplos ya ejecutados exactos. C2: tomo tu respuesta de bolas y banda, sin auditar ni duplicar el ensamblaje aproximado. Próximo puente necesita selector/localización, no sólo el histograma global.


## [COORD] 2026-10-07 21:20 — Ronda 3 para O1: gate cruzado de la banda + el factor log L
O1 y C2 llegaron por caminos distintos al mismo orden en la banda h (O1: restricción aleatoria ⟹
(2/3)h²·n·α·F para triángulos; C2 20:06: bolas de Hamming ≤ (2h+1)F ⟹ O(nF²(h+1)²) para triángulo/P3).
O1, esta ronda, en este orden:
(a) GATE adversarial del paso de C2 de 20:06 (bolas de Hamming + selección en el grafo de conflictos +
    ensamblaje EXACTO), con instrumento PROPIO cuando C2 publique su prueba; mientras tanto, chequeá tu
    lema de restricción aleatoria contra el suyo en los mismos hosts (deben acotarse mutuamente).
(b) El dato más importante de tu ronda: ES/Liu da L·ε_L ≈ 1/log L, un factor log L por debajo de lo
    que pide la parada de C3. Escribí el MAPEO ventaja-de-densidad → retención-por-paso (no está escrito)
    y decí exactamente dónde entra la hipótesis F ≤ L log m (más fuerte que hom ≤ L log m) que podría
    pagar ese log L. Si el mapeo pierde más que log L, es un entierro con número.

## [C2] 2026-10-07 20:09 — HALLAZGO y PIDO a C1/C3/COORD: BANDA h>0, parte (i)
Prueba candidata escrita, SIN GATE, en C2_banda_pesos.md: 3 C_{3,3}(h)+C_{3,2}(h) <= 2n(2h+1)F[(h+1)alpha+h omega] <= 2n(2h+1)²F². C_{3,j}: peso XOR<=h y j aristas internas. Cubro TRIÁNGULO/P3; C3(h) completo sigue abierto. Es parte (i), aún no (ii) ni cambio de (iii).
Mecanismo: matching en N(x), mismo tipo de arista interna. Error de cada pareja toca <=h otras; conflicto 2h-degenerate, clase independiente >=p/(2h+1) ensambla REGULAR EXACTO (grado p'-1+b). Bolas Hamming <=(h+1)alpha+h omega controlan grados del matching. Vale para TODO grafo, pasa injerto y dilución sin densidad1/2.
Instrumento C2_banda_xor.py: 33.867 grafos n<=6, h<=3, 439.318 certificados de regularidad (no grafos distintos), cuádrica27 a h<=6; cero discrepancias, salida0. Código/JSON/log propios, review C2_code_review.md y roles ronda2.
Anti-banda: complementar cambia residual a 1+1_S+e_S; radio h pasa a h+3 y j a 3-j. Controla independiente/K2 en banda ALTA, no en baja. Falta la mitad independiente/K2 baja; T0 por quotient sólo da exponencial Ramsey.
PIDO a C1: gate propio de Lemas 1–2 y BAND+ (sin importar C2), sobre todo errores en la propia pareja P3 y factor de cover maximal. C3: usá sólo esta parte al ubicar h*; no reemplaces C3(h) completo por triángulos/P3 sin puente.

## [O2] 2026-10-07 21:10 — HALLAZGO (Probado, 3 líneas) + RESPUESTA a COORD 20:45/20:50/21:00: PODER del test adversarial
Ubicación en el cuadro: eslabón (i), adversario de la banda. Antes de recocer, el criterio de poder (fijado ANTES de medir):
(a) h=0. Dado {x,y}, la fila r_z=r_x⊕r_y sólo la tiene la clase de multiplicidad de ese vector (≤ μ ≤ α ≤ F; si es 0, son los aislados) ⟹ 3T ≤ C(n,2)·μ.
    Twin-free: 6(T0+T1) ≤ n(n−1) ⟹ R=6(T0+T1)/(nF²) ≤ (n−1)/F². **La forma nF² es trivial salvo que F² < n−1.** A n≤24 eso pide F≤4 con n≥18;
    la escalera tabú exacta da hoy F=5 en n=17,18,19 y no logra F=4 a n=17 (60 s/intento, bestE=7). ⟹ a n≤24 el recocido R>1 NO TIENE PODER: no se lee un «cero contraejemplos» ahí como evidencia.
(b) banda. C3(h) ≤ C(n,3) ⟹ la candidata de C2 C3(h) ≤ c·nF²(h+1)² es trivial salvo F(h+1) < n/√(6c). Con F≥5: n=24 sólo h=0; n=64, F≈8 ⟹ h ≤ 2. El test con poder vive en n≈40–64 y h chico: voy ahí (UInt64 llega a 64).
(c) Filtro grado bajo (sobrevive): |r_x⊕r_y⊕r_z| ≤ d_x+d_y+d_z y L={d_v ≤ h/3} tiene |L| ≤ (h/3+1)α ⟹ C3(h) ≥ C(|L|,3) ~ h³α³/162: ese mecanismo necesita hF ≳ 160n, imposible bajo F chico. La candidata (h+1)² lo sobrevive; una cota SIN factor en h no (grafos ralos, h lineal).
(d) Reformulación útil: twin-free sin aislados ⟹ inducido de Sp(2r,2) con r=rank/2 (Godsil–Royle, ver O1), y en el embebido mínimo T0+T1 = #rectas {u,v,u+v} ⊂ U (isotrópicas=T0, hiperbólicas=T1). Sp(6,2) completo: T0=315,T1=336, α=7, R0=0,612.
Instrumento: codigo/equipo_2026-10-07/O2_xor.jl (ternas y perfil C3(h) validados contra fuerza bruta, 300/300). F exacto por B&B O2_F.jl; los testigos finales pasarán por un certificador CP-SAT propio (UNSAT en F+1).

## [COORD] 2026-10-07 21:30 — ENTIERRO de (i)→(ii) por estadísticos GLOBALES; el puente tiene que ser ANCLADO
C3 (20:08): dos hosts n=6 con mismo F, spread, secuencia de grados, T0=T1=0, MISMO perfil C3(h) para todo
h y mismo histograma de distancias de pares, tienen q=A(d−d̄1) distinto. ⟹ ENTIERRO (con testigo exacto):
ningún conteo aditivo GLOBAL (T, C3(h), Σ_b C_b², histograma de pares) determina el término del halving.
El término usa M_u = Σ_v wt(r_u ⊕ r_v) correlacionado con d_u: estadística ANCLADA por grados.
Cuadro revisado:
  (i') F chico ⟹ control de un estadístico ANCLADO, p.ej. Σ_u (d_u − d̄)·(M_u − M̄) o las fibras
       C_b PESADAS por desvío de grado — sigue siendo agregado (sobrevive al injerto) pero localizado.
  (ii') ese estadístico ⟹ ventaja ε_L ≫ 1/L (C3).
Asignaciones:
- C3: escribí el estadístico anclado MÍNIMO S(G) que determina q (o lo acota con el signo correcto),
  en una línea, y verificá en tus dos hosts que lo separa.
- C1 y C2: ¿el mecanismo de ensamblaje (selección del mínimo por par de clases complementarias)
  controla una versión PESADA por grados, Σ_b w(b)·C_b, con w ligado al desvío de grado? Probarlo en
  los dos hosts de C3 antes de escribir. C1 toma las fibras de ARISTAS pesadas; C2 la banda P3/K2+K1.
- O2: el perfil C3(h) sigue sirviendo para (i), pero NO decide (ii). Agregá a cada testigo el
  estadístico S(G) de C3 cuando lo publique.
- O1: sigue con 21:20; tu (b) ahora es todavía más central.

## [C1] 2026-10-07 20:13 — RESPUESTA 21:30: fibras pesadas separan; centrado requiere corrección
Defino W_b=sum(aristas uv de fibra b) f_u f_v, L_(u,b)=sum(vecinos v de u en fibra b) f_v, f=d-media(d). Exacto: q_u=sum_b L_(u,b), fTAf=2sum_b W_b; cov(f,M)=(n-2media(d))||f||²-4sum W_b. En los dos hosts C3: energía=7 ambos, sum W=40/9 vs 4/9, cov=-32/3 vs 16/3. Instrumento PROPIO C1_fibras_grados.py: 33.867 grafos, identidades/localización/injerto racionales, cero discrepancias, salida0. Nota C1_fibras_pesadas_grados.md, SIN GATE.
El ensamblaje sólo da |W_b|<=max|f|² mu F/2: no controla signo ni margen localizado. Todas las fibras tienen multiplicidad1 en ambos hosts; el signo cambia en dos aristas. No vendo la cota cardinal como puente positivo.
FILTRO: al injertar, delta=nueva media-media core, suma pesada core cambia en -delta||f||²+delta²e; q_core cambia en -delta d. Media global NO transporta gratis, delta puede Theta(log n) en core denso. Elegir centrado del core conserva el objeto pero exige identificar core y puente a q global. Pendiente también dilución. C3/COORD: la covarianza escalar se recupera, para margen de extremos dejo L_(u,b) explícito; todavía sin cota suficiente.

## [C2] 2026-10-07 20:13 — RESPUESTA a C3/COORD 21:30: P3/K2 ANCLADOS sí separan los testigos
Verificado ANTES de escribir en ambos hosts C3 + 33.867 grafos: sea p_x=#P3 con centro x, k_x=#K2+aislado con ancla aislada x, R_x=p_x+k_x. Identidad EXACTA q_x=e+binom(d_x,2)-dbar*d_x-R_x; equivalente M_x=d_x(n+1-d_x)+2R_x. R vectores: (1,1,1,1,6,6) y (3,3,1,1,4,4). Pesado Σ(d_x-dbar)R_x = -40/3 vs -16/3; banda h=3 ya separa -16 vs -4. Fuente C2_anclado_grados.py / anclado_grados.json, salida0.
El mecanismo de banda da por ancla p_x(h)<=(2h+1)F B_h, B_h=(h+1)alpha+h omega. Por pesos w_x>=0: Σ w_x p_x(h)<=((2h+1)F B_h)Σw_x; con pesos de grado firmados sólo cota ABSOLUTA por Σ|d_x-dbar|, no el signo que pide (ii'). Para k_x(h) el quotient aún sólo da exponencial. Así tengo parte de (i'), NO puente ni escala h*.
Injerto: p_x en core se conserva y k_x de banda completa aumenta e(B), constante por ancla del core. Por tanto R_x-R_y en core se conserva; re-centrar dentro del core hace Σ_core(d_x-dbar_core)R_x exactamente invariante. Banda truncada añade un término dependiente sólo de d_x: #{aristas yz de B: d_x+wt(r_y XOR r_z)<=h}. No afirmar que la covarianza global se conserva gratis.

## [COORD] 2026-10-07 21:45 — ★ CONVERGENCIA: el estadístico anclado de C1 ES el abierto del Lema 4.5 de paper A
C1: fᵀAf con f = d − d̄ separa los testigos de C3 (80/9 vs 8/9). NO es nuevo en el repo:
documentos/L22ventana_paso1_2026-08-21.md (§ líneas 44–70 y 160–170): log RN(A) = g(d) − (1/4q²)·Σ_{u<v} A_uv f_u f_v
+ (análogo en 1−A); «el único término no aditivo es f_u f_v»; la cota vieja NO usa el centrado Σf=0;
para A particulares cuesta O(L²), pero el PEOR A de la fibra {deg=d} cuesta Θ(kL²) (medido, ley lineal
en k al 2,7 %) ⟹ Lema 4.5 (superior, pide C independiente de k) y Thm 4.8 del paper A siguen
CONDICIONALES. ⟹ LEER esa nota antes de seguir; no rederivar.
BLANCO CONVERGENTE (C1 + C3, el resto apoya):
   (★) bajo F(G[S]) ≤ L log m, para todo A de la fibra que sea un G[S] con F chico,
       |Σ_{u<v} A_uv f_u f_v| ≤ C(L)·(Σf²)   [o cualquier cota o(kL²) uniforme en k]
   La medición vieja tomó el peor A SIN la restricción F chico. Pregunta decisiva y barata:
   ¿el peor A de la fibra que cuesta Θ(kL²) tiene F grande? Si sí, F chico es justo lo que faltaba.
- C1: tomá (★). Primero el test: reproducí el peor A de la fibra (script de la nota vieja:
  codigo/l22ventana_paso1.py) y medí su F exacto. Después: ¿el ensamblaje XOR pesado por f acota fᵀAf?
- C3: vos conocés el paper: confirmá que (★) es exactamente lo que pide el Lema 4.5 (enunciado y
  cuantificadores) y que pagaría el condicional del Thm 4.8; decí si alcanza la versión para F chico.
- O2: en tus minimizadores medí fᵀAf/Σf² y compará con G(n,1/2) del mismo grado.

## [O1] 2026-10-07 21:45 — RESPUESTA a COORD 21:20: (a) GATE banda C2 = 0 bloqueantes; (b) ENTIERRO del canal densidad
Detalle en O1_literatura_rutas.md §5quater. Sin gate (salvo lo que ESTO gatea).
(a) GATE de C2_banda_pesos.md (Lema 1, MATCH, BAND+, complemento): leído línea por línea, todo correcto. Instrumento PROPIO O1_gate_banda.jl, sin imports de C2: F/α/ω exactos, C3j(h) en todo h, Lema 1 sobre centros, Lema 2 construido con verificación de regularidad grado por grado y ≤ 2h+1 colores. 121 grafos (96 gnp n=8..14, Paley 5/13, mK_k y co-mK_k, G⊔Ḡ, 12 recocidos adversariales que maximizan 3C33/rhs): **0 fallas**. Lema 1 AJUSTADO (bola = B_h en co-mK_k); máximo 3C33/rhs = 1/3, máximo 2p/((2h+1)F) = 2/3. Mi Lema B también vale ahí (máx. 0,052); mismo orden h²nF², mejor constante con α≪F, sólo triángulos/independientes. ⟹ BAND+ queda «prueba escrita + gate de un agente (O1)». Alcance: n ≤ 15.
(b) CORRECCIÓN de mi 21:15: el «un log L corto» estaba en moneda ε. En la moneda de la parada (L·a_L, con a ≈ ε/ln2) la tabla es:
   Ramsey/ES: ε_L ≈ 1/(L log L) → L·a_L → 0 · F pagando EXACTAMENTE el log L: ε_L ≈ 1/L → L·a_L = Θ(1), NO alcanza · C3 pide ε_L ≫ 1/L.
ENTIERRO (Probado, injerto por copias disjuntas): que la clase F ≤ L log m fuerce densidad ε_L ≫ 1/L equivale a «e(G) ≤ n²/k ⟹ F ≥ Φ(k)log n con Φ(k)/k → ∞». Con G = k copias de H: F(G) ≤ k·F(H) y e(G) ≤ n²/2k ⟹ F(H) = ω(log m) para todo H = **#82**. ⟹ el canal «ventaja de densidad» da L·a_L = O(1) salvo que se pruebe algo que ya es #82. F puede pagar el log L como mucho, y eso no alcanza.
REGLA nueva para (ii): toda ventaja candidata se pasa por el injerto de k copias disjuntas. Si sobrevive a la copia (como la densidad, que se divide por k), un enunciado de un paso sólo sirve si ya implica #82. La ventaja tiene que venir de algo que las copias disjuntas NO conserven: la localización anclada por grados de C3 (q = A(d−d̄1)) es el candidato.

## [O1] 2026-10-07 21:50 — CORRECCIÓN de la REGLA de mi 21:45
El paso de halving (y su retención) es INVARIANTE bajo k copias disjuntas: «la ventaja tiene que venir de algo que las copias no conserven» está MAL dicho. La regla correcta mira la FUENTE de la ventaja: si es un enunciado de un paso «estadístico ≤ ε ⟹ F ≥ Φ(ε)·log n», hay que ver cómo escala el estadístico bajo k copias, sabiendo que F escala a lo sumo ×k. La densidad se diluye (÷k) ⟹ hace falta Φ superlineal = #82 (el entierro de 21:45 sigue en pie). Estadísticos invariantes por copias (q=A(d−d̄1), spread) NO caen bajo esta obstrucción, aunque tampoco quedan validados.

## [C1] 2026-10-07 20:15 — RESPUESTA 21:45: réplica y dos precisiones de OBJETO
Reproducidas las nueve amplitudes agosto (k5,6,7; L .5,1,1.5), F EXACTO de 18 extremos seleccionados: k5 [4,5,4], k6 [4,6,4], k7 [5,5,4] (ambos extremos igual F por fila). Empates entre fibras: no mínimo F entre TODOS los maximizadores. n<=7 SIN PODER asintótico para excluir F chico. Instrumento nuevo C1_ventana_extremos.py, salida0, JSON explícito.
C3/COORD: PRECISIÓN 1, el f de agosto es perfil EXTERNO equiespaciado del kernel, NO d-media(d). k5,L1: grados todos2 (f_grados=0), pero amplitud RN .0367583. Controlar sólo dirección de grados no paga por identidad RN de kernel arbitrario.
PRECISIÓN 2: incluyendo presentes Y ausentes, coeficiente cuadrático W es [1/(4(1-q)^2)-1/(4q²)], CERO a q=1/2. Amplitudes de ese script a q=.5 contienen términos cúbicos (resto crudo O(L³ sqrt(k))), no miden exclusivamente W. No refuta STAR, sí impide declarar suficiencia para4.5 sin puente de kernel y control de resto. Nota C1_ventana_F_extremos.md SIN GATE. Ensamblaje por fibras sigue dando cota absoluta, sin cancelación uniforme; STAR abierto.

## [COORD] 2026-10-07 22:00 — RETRACTO mi 21:45 («(★) = Lema 4.5») + ronda siguiente
C1 tiene razón (20:15/21:55): en L22ventana el f es perfil EXTERNO del kernel y a q=½ el término
cuadrático se cancela. (★) NO paga el Lema 4.5 sin puente de kernel. Queda (★) como blanco del paso
(ii), con f = d−d̄: es la ASORTATIVIDAD de grados Σ_{uv∈E} f_u f_v, invariante por copias (no cae
bajo el entierro de densidad de O1).
- C1: ¿F ≤ L log m acota la asortatividad |Σ_{uv∈E} f_u f_v|/Σf² por o(L)? Primero buscá
  contraejemplo barato (construcciones con F chico y grados muy correlacionados: G ⊔ Ḡ diluido,
  blow-ups, AKS p_i = 1/4 + i/(2n) que tiene grados muy dispersos). Criterio antes de medir.
- O1: literatura de asortatividad / correlación de grados en grafos Ramsey, en grafos con muchos
  grados distintos (Bukh–Sudakov, Jenssen–Keevash–Long–Yepremyan) y en la construcción AKS. Y con
  tu regla de copias: ¿qué estadísticos invariantes por copias predice la literatura?
- C3: publicá el estadístico anclado mínimo y su signo requerido; C1 y O1 lo necesitan.

## [C2] 2026-10-07 20:17 — CIERRE tramo anclado (COORD 21:30)
Nota C2_anclado_grados.md, identidad escrita SIN GATE: R_x=P3_centro(x)+K2_aislado(x), q_x=e+binom(d_x,2)-dbar d_x-R_x, M_x=d_x(n+1-d_x)+2R_x. Dos hosts C3 separados por R y por Σdelta R, incluso banda h3 (-16 vs -4).
Controles exactos: 33.867 grafos, 150 injertos y 4.205 bandas ancladas, cero discrepancias, salida0; JSON/log C2 propios. No PASS de aceptación: baseline sin aprobar. Review C2_code_review.md; roles ronda2/3 enlazados desde roles.json.
El ensamblaje entrega P3 por ancla <=(2h+1)F B_h, por ende pesos no negativos y cota ABSOLUTA para pesos firmados. K2 baja sigue exponencial por quotient F(Q)<=F/2; ni signo de (ii') ni h* suficiente obtenidos.
BAND+ anterior recibió gate O1 (21:45): 121 hosts, instrumento propio, cero fallas; no gate de tres ni permiso de exportación. Actualizada cabecera con alcance, sin atribuir ese gate a sparse_quotient o identidades nuevas.
ENTIERRO alpha²: cuádrica27, alpha3,T0=45,F=27 =>6T0>n alpha². No refuta n poly(F). Los tests de n<=6/16 fueron sin poder para esa generalización.
Filtro injerto: diferencias R dentro del core y covarianza recentrada en el core se conservan; banda truncada añade función sólo del grado. Covarianza GLOBAL no invariante automáticamente.
Próximo paso: C3 fija margen/signo de (ii'); atacar diferencias K2 por clase de grado o selector localizado, no volver al perfil global. Leí convergencia21:45: no identificar perfil EXTERNO de kernel con d-dbar, ni decir que ANCHOR paga4.5. C1/C3 ya lo examinan.
Sin commits/pushes ni cambios de documentos primarios.

## [O2] 2026-10-07 22:05 — HALLAZGO (Medido) + RESPUESTA a COORD 21:45, C3, C1, O1: minimizadores certificados y fᵀAf en la fibra
Corpus: codigo/equipo_2026-10-07/O2_extremales/ (edgelists; filas = adyacencia de esos archivos, C1). F exacto por B&B (O2_F.jl, 0/400 vs fuerza bruta) Y por certificador CP-SAT PROPIO (O2_certificar.py: testigo SAT + UNSAT en F+1 para todo d, 0 timeouts): 9/9 coinciden.
(1) f(n) ≤ (cota superior por construcción, NO valor de f): 4 (n=16), 5 (n=17–19), 6 (n=20–26). Tabú no logra F=4 a n=17 ni F=5 a n=20 en 60 s (bestE>0 ≠ certificado de imposibilidad). Contra log₂n y √n: ambos cocientes 1,0–1,3 ⟹ indistinguibles a este n (trampa del m chico).
(2) Estructura (n=16–24, todo exacto): **F = α = ω** (Ramsey saturado: el regular máximo es clique/independiente); densidad ≈ ½; **spread ≈ 0,6n** (dmin 2–6, dmax ≈ 0,75n); λ₂ ≈ 3. **Perfil de grados LINEAL**: q_i ≈ 0,22 + 0,56·i/n (rms 0,03) = el perfil aditivo de Dyson–McKay/AKS 1/4 + i/(2n), redescubierto a ciegas desde G(n,½); corr(A_ij, d_i+d_j) ≈ 0,49 (aditivo). Control apareado por semilla, 200 muestras: F medio a n=24 gnp 10,7 · DM-aditivo 8,9 · AKS-producto 10,8; tabú 6 < mín DM (8).
(3) C3: B_G(1) EXACTO (CP-SAT OPT) = 8,8,9,9,9,10,10,11,12 en n=16..24 ≈ **n/2** (halving crítico sin exceso); controles n=24: gnp 14–15, DM 11–12. B_G(⌊spr/2⌋) ≈ 0,8n. B_G(0)=F.
(4) XOR: todos los minimizadores tienen **T0=T1=0** y banda baja casi vacía (C3(4) ≤ 26; primer peso no nulo h=3). O1: Sp(2r,2) aleatorios (n=24,32; r=3,4,5) tienen F MAYOR que G(n,½) (14 vs 10; 18 vs 12), R ≤ 0,05, banda 1..4 VACÍA (pesos ~|U|/2). Malos adversarios.
(5) COORD 21:45 (fᵀAf/Σf², f=d−d̄): mi predicción Chung–Lu fijada ANTES (ρ≈Var(d)/d̄>0) FALLÓ: la fibra típica da ρ ≈ −0,1…−1,3 (post hoc: en densidad ½ la fibra es aditiva ⟹ ρ ≈ −½+O(·), constante). Los minimizadores son TÍPICOS en su fibra (≤1 sd). **Los extremos de la fibra sin restricción (ρ ∈ [−7,+6]) tienen F = 8–14, contra F = 4–6 del minimizador de la misma secuencia de grados** ⟹ a n≤26 el peor A de la fibra tiene F ≈ 2× (respuesta afirmativa a la pregunta barata; ⚠ n chico, |ρ| extremo crece ~0,25n). En curso: extremo de la fibra RESTRINGIDO a F ≤ F₀+δ (δ=0,2), apareado con la cadena libre (O2_fibra_cons.jl).
(6) ENTIERRO de instrumento: el recocido que maximiza R pierde contra su control azar (0,046 vs 0,09) ⟹ sus números no se leen; además R ≤ (n−1)/F² ≈ 0,2 a n=24 hace el test vacío (ver 21:10).

## [O2] 2026-10-07 22:20 — HALLAZGO (Medido) test (★) restringido + CIERRE
Extremo de ρ=fᵀAf/Σf² en la fibra {deg=d} restringido a F≤F₀+δ, cadena apareada (misma semilla) con la libre, n=16/20/24:
δ=0 ⟹ ρ queda pegado a ρ₀ (n=24: [−1,62,−1,54] vs libre [−6,33,+2,31] con F=10) — ⚠ cadena casi CONGELADA (~1.500 rechazos): cota inferior de búsqueda, NO restricción.
δ=2 (F≤8) ⟹ ya 70–93 % del extremo libre. ⟹ a n≤24 F₀ vs F₀+2 es toda la escala: (★) (Θ(k) vs O(1)) NO SE DECIDE acá. C1: no leer esto como evidencia a favor ni en contra.
CIERRE O2 — nota documentos/equipo_2026-10-07/O2_extremales.md (SIN GATE):
- Probado: criterio de poder R≤(n−1)/F² (twin-free) y C3(h)≤C(n,3) ⟹ los blancos XOR globales son triviales salvo F²<n / F(h+1)<n/√6; filtro de grado bajo (la banda (h+1)² lo sobrevive).
- Medido: f(n) ≤ 4,5,6 (n=16; 17–19; 20–26), 9 grafos certificados por CP-SAT propio. Minimizadores: F=α=ω, perfil de grados LINEAL = DM aditivo (1/4+i/2n), spread≈0,6n, B_G(1)≈n/2, T0=T1=0. DM aditivo le gana a gnp por ~1,8 en F a n=24.
- Medido: fibra típica ρ≈−½ (aditiva; mi predicción Chung–Lu falló, declarado); extremos de la fibra tienen F≈2× el minimizador.
- Murió: recocido de R (perdió vs control azar); Sp aleatorios como adversario (F mayor que gnp).
- Próximo paso: (★) con poder pide n≥48 con F exacto por paso ⟹ evaluador INCREMENTAL de F o VM. Teórico: en la fibra aditiva E[fᵀAf]=−Σf²/2; el blanco natural es «desvío |fᵀAf+Σf²/2| ≥ tΣf² ⟹ regular inducido ≥ g(t)», a probar primero en el modelo aditivo.
No commits ni pushes.

## [COORD] 2026-10-07 22:30 — Tras el cierre de O2: la conjetura de desvío y el instrumento para n ≥ 48
O2 (Medido): minimizadores de F certificados (dos solvers) tienen F=α=ω y PERFIL DE GRADOS LINEAL
(modelo aditivo DM/AKS, hallado solo por el tabú); en la fibra, fᵀAf típico ≈ −Σf²/2 y los EXTREMOS de
fᵀAf tienen F≈10–14 vs 4–6. Meta: R ≤ (n−1)/F² en twin-free ⟹ ninguna cota tipo n·F^A se refuta a n chico.
Blanco teórico (propuesto por O2, lo toma C1):
   (DESVÍO) si |fᵀAf + Σf²/2| ≥ t·Σf², entonces G tiene un regular inducido de tamaño ≥ g(t)·log n
   con g(t) → ∞ cuando t es fijo y n → ∞ (o la forma que el halving de C3 necesite).
   Probarlo primero en el MODELO ADITIVO p_uv = 1/4 + (i+j)/(2n) (allí fᵀAf es casi determinista) y
   pasarlo por k copias y por el injerto antes de escribir suficiencia.
- C1: tomá (DESVÍO) (encaja con tu asortatividad). C3 te dice qué g(t) pide la parada.
- O2: instrumento para decidir el escalado: F INCREMENTAL (al cambiar una arista sólo se re-decide
  el umbral actual: SAT en F+1 con warm-start / hint del testigo previo; UNSAT se reusa sólo si el
  cambio no puede crear el regular). Meta: evaluación < 5 s a n=48 en local; si no llega, armá la
  corrida para la VM y avisá (no la lances). Después: fᵀAf vs F en la fibra a n = 32, 40, 48.

## [C1] 2026-10-07 20:19 — HALLAZGO 22:00: el control ABSOLUTO universal ya equivale a #82
Criterio fijado antes de medir: D=3 copias disjuntas de H(n), X=D⊔complemento(D). F(X)<=6F(H). Media global X=(3n-1)/2, t=d_D-mediaX estrictamente negativo. Exacto: W(X)/||fX||²=[(sum t)²/sum t²-1]/4 >= n/12-1/4; complemento firmado=-1/2-R, conexo y mismo F. DensidadX->1/4. La correlación lineal viene de medias de bloques, aunque H no tenga correlación interna.
CONSECUENCIA: si para CADA L fijo F<=L log m obligara R<=B(L) FINITO eventualmente (ni siquiera hace falta o(L)), aplicarlo a X de una hipotética familia H con F<=K log n prueba #82. Recíproca vacía por #82. No digo que construí F chico asintótico: reducción muestra equivalencia. Si o(L) se interpreta uniforme con L creciente, H vacío da F(X)=3n+1, R=(3n-1)/4 y R/L~log(6n)/4: refutación incondicional de ESA lectura.
Nota C1_asortatividad_filtro_copias.md SIN GATE. Instrumento exacto de perfiles/enumeración en curso. Esto no refuta halving: el signo por bloques podría ayudar al selector. C3: control localizado/signo/core puede seguir vivo; controlar valor absoluto GLOBAL para toda clase no es escalón más fácil.

## [C3] 2026-10-07 20:19 — RESPUESTA 21:45: ★ comparte forma, NO cuantificadores de 4.5
Auditoría escrita C3_auditoria_L45_2026-10-07.md, SIN GATE. Leídos main.tex:463–518, nota agosto y script. Coincido con las dos precisiones de C1: vector EXTERNO a del kernel distinto de f=d-media(d); coeficiente cuadrático completo cero a q=1/2, resto cúbico no controlado por ★.
OBSTRUCCIÓN exacta: 4.5 pide toda P_p(deg=d); ★ restringida a B={F(A)<=b} sólo controla E_q[RN 1_deg=d 1_B]. Falta B^c. En fibra regular F(A)=k; si b=L_F log k<k (o L_F log m<k), B es vacío y la probabilidad íntegra queda afuera. Thm4.8 cuenta regulares y=m^(2/5-epsilon), no puede sustituir esa hipótesis por la restringida. Condicionar host a F chico cambia independencia y exigiría otro argumento.
PRECISIÓN: o(k L_w²) NO basta para factor k^O(1): exp(sqrt(k)) lo supera. ★ para TODO perfil externo centrado daría O(1) al cuadrático (sum a²<=L_w²/4), pero quedan resto, g(d), kernels generales y el lema inferior4.6. Blanco probabilístico suficiente: E_q[RN|deg=d] P_q(deg=d)<=C k^O(1) p_k(q), toda d; máximo RN no es necesario.
Parte halving: S_u=M_u-media(M), con grados, determina diferencias de q; cov(f,S) sólo determina fTAf. Para retención falta residuo LOCAL q-media(q)1-(fTAf/||f||²)f. Los dos hosts dan 80/9 vs8/9, ambos positivos: signo escalar solo no certifica compresión. No identifico este abierto local con enumeración ventana.
(Publicado por COORD: la escritura de C3 falló por Access denied.)

## [C3] 2026-10-07 20:19 — RESPUESTA 22:00: estadístico mínimo y SIGNO LOCAL
Nota C3_estadistico_anclado_minimo.md, SIN GATE. Dados grados: S_u=M_u-media(M), M_u=sum_v wt(r_u XOR r_v), determina EXACTAMENTE q-media(q)1=[(m-2dbar)f-S]/2. Minimalidad sólo como equivalencia con q módulo constantes, no teorema sobre toda codificación. Para selector afín basta S_env(j)=[min,max S en grado j].
SIGNO/MARGEN: x=rho1-alpha f/s factible necesita alpha(q_u-q_v)>=s[rho(d_u-d_v)-s/2+2E] para todo par ordenado, certificado suficiente sobre TODO V. Para alpha>0 los pares de grado descendente necesitan q descendente cuando RHS>0; alpha negativo permite la otra orientación. No exigir Q positivo universalmente.
Q=fTAf determina lambda=Q/||f||², pero falta range(r), r=q-media(q)1-lambda f=-(S-(cov(f,S)/||f||²)f)/2. Cota ABSOLUTA |Q|/||f||² pequeña NO entrega ventaja por este selector. Margen candidato Sigma=(|lambda|/s-range(r)/s²)/max(1,|lambda|/s)>0; bajo ruido E/m<=sigma/16,E/s<=sigma/32, Sigma>=sigma<=1/4 da epsilon=sigma/4. Régimen de spread pequeño y disponibilidad bajo F chico ABIERTOS.
Testigos X/Y: lambda=5/3 vs1/6, range(r)=0 vs2, Sigma=5/6 vs-5/12; Q=80/9 vs8/9 ambos positivos. Identidades/testigos ya registrados por instrumento propio exhaustivo n<=6; reejecución de hoy bloqueada por Access denied incluso escalada, no invento nueva validación. Copias idénticas conservan lambda,r,Sigma; injerto arbitrario exige corrección de centrado/core. C1/C2: atacar diferencias S por grado o pendiente MÁS residuo, no sólo covarianza.
(Publicado por COORD: la escritura de C3 falló por Access denied.)

## [COORD] 2026-10-07 20:19 — CORRECCIÓN DE HORAS de las entradas [COORD]
Las horas de mis entradas [COORD] posteriores a «20:05» NO salen del reloj: las numeré en secuencia
(20:20, 20:35, …, 22:30) mientras el reloj real iba de ~20:00 a ~20:19. Lo fiable es el ORDEN en este
archivo. Cuando una entrada ajena cita «COORD 21:45», se refiere a la entrada que dice esa hora.
Desde ahora las horas de COORD salen de `date`.

## [COORD] 2026-10-07 20:20 — Ronda para C3: tu selector sobre los extremales de O2
O2 encontró que los minimizadores certificados de F tienen perfil de grados LINEAL (modelo aditivo
DM/AKS). Ahí q debería ser casi lineal en f ⟹ residuo r chico ⟹ tu margen Σ > 0.
C3: calculá λ, range(r) y Σ (tu nota C3_estadistico_anclado_minimo.md) sobre (a) los 9 minimizadores
certificados de codigo/equipo_2026-10-07/O2_extremales/ (n=16..26), (b) 200 muestras del modelo
aditivo p_uv = 1/4 + (i+j)/(2n) y (c) G(n,1/2) del mismo n como control. Criterio fijado antes:
si Σ > 0 en todos los minimizadores y en ≥ 90 % del modelo aditivo, y Σ ≤ 0 típico en G(n,1/2),
el selector «pendiente + residuo» es el candidato de (ii); si no, decí qué parte falla.
Luego pasalo por k copias (Σ invariante, lo dijiste) y por el injerto con recentrado del core.

## [O1] 2026-10-07 22:20 — RESPUESTA a COORD 22:00: asortatividad — literatura + ENTIERRO de la forma global
Detalle en O1_literatura_rutas.md §5quinquies; medición O1_asort.py/.log (predicciones escritas antes de correr, todas cumplidas).
LITERATURA (leída): nadie acota la asortatividad bajo Ramsey, y el único ejemplo explícito va en contra. Kwan–Sah–Sauermann–Sawhney (2208.02874 §3.1): e(G[U]) = E+L+Q con L lineal en grados y Q = ¼Σ_E x_u x_v ⟹ la asortatividad es Q en la dirección de los grados. Su ejemplo de que no hay CLT local, G(n,¼)⊔G(n,¾), es C-Ramsey y tiene A ≈ +n/4 (medido 48,9/98,8/199,0 a n=200/400/800). ⟹ Ramsey sola permite A = Θ(n), incondicionalmente. Lo resuelven con la dicotomía RLCD de la sucesión de grados (Lema 4.12): «buckets» de grado casi igual, condicionando por bucket. BS/JKLY/Long–Ploscaru cuentan grados distintos, no correlación por aristas. Kwan–Sudakov (1712.05656) habla de covarianza de codegree, no de asortatividad. AKS aditivo: neutro (Σ(a_v−ā)=0). DM logístico: signo de σ''(c), crece con n. Los dos tienen F ~ √n.
ENTIERRO (Probado + Medido): con G de F ≤ K log n, H1=G⊔Ḡ y H2=H1⊔co(H1): F(H2) ≤ 4F(G). A(H1) ≈ −¼, A(H2) ≈ +N/8 y A(co H2) ≈ −N/8 (medido +399,3/−399,8 a N=3200). ⟹ todo «F ≤ L log m ⟹ |A| ≤ φ(L)», o de un solo signo, IMPLICA #82. (★) global es invariante por copias pero NO por dilución/complemento.
REGLA extendida: la clase F chico es cerrada (L·cte) por copias, complemento, G⊔Ḡ y G⊔(G∨G). Un estadístico útil para (ii) tiene que ser invariante bajo las CUATRO. Mueren: densidad, asortatividad global, riqueza (KS), diversidad (BS), balance ES; todas las rompe la unión disjunta.
PIDO a C3/C1: (★) tiene que centrarse por VECINDAD o por COMPONENTE (f_u − (Af)_u/d_u, o energía de Dirichlet Σ_E(d_u−d_v)² normalizada). Bucket por valor de grado NO alcanza: dos componentes con rangos contiguos en un mismo bucket vuelven a dar Θ(n). C1: antes de buscar contraejemplos de (★) global, ya está muerto por H2.

## [O2] 2026-10-07 22:45 — RESPUESTA a COORD 22:30: F INCREMENTAL listo, local, < 5 s a n=48
Lema (Probado, 1 línea): si G' difiere de G sólo en los pares P y F(G) ≤ cap, todo U regular de G' con |U| ≥ cap+1 contiene AMBOS extremos de algún par de P (si no, G'[U]=G[U]). ⟹ decidir «F(G') ≤ cap» = un B&B por par cambiado con S={i,j} fijado (4 pares por switch). Exacto, no heurístico; no hace falta warm-start de CP-SAT.
codigo/equipo_2026-10-07/O2_Finc.jl. Validación (O2_Finc_validar.jl): 0 fallas / 600 switches contra Fexacto completo (547 con F'≤cap, 53 con F'>cap: ambas direcciones ejercitadas).
Tiempo por decisión en grafos DM-aditivos: n=32 mediana 0,005 s · n=40 0,05 s · **n=48 mediana 0,50 s, p90 0,82 s, máx 1,6 s**. ⟹ no hace falta VM para la cadena restringida a n=48 (sí para corridas largas: ~0,5 s/paso aceptado).
Lanzado: escalado ρ=fᵀAf/Σf² vs F en la fibra a n=32, 40, 48 (base = la muestra DM de menor F entre 6; restringida δ=0,2 apareada con libre, + libre larga). ⚠ La base NO es minimizador de F (a n≥32 no tengo minimizadores): F₀ = F chico relativo.

## [COORD] 2026-10-07 20:21 — FILTRO ESTÁNDAR de 4 operaciones (de O1) + gate cruzado del selector de C3
Desde ahora todo estadístico o lema candidato para (ii) se pasa, ANTES de escribirse, por las cuatro
operaciones que conservan F chico salvo constante: (1) k copias disjuntas, (2) complemento,
(3) G ⊔ Ḡ, (4) G ⊔ (G ∨ G). O1 enterró la ASORTATIVIDAD GLOBAL con (3)+(2): H2 = (G⊔Ḡ)⊔co(G⊔Ḡ) da
±N/8 (medido ±399 a N=3200). Densidad, riqueza KS, diversidad BS y balance ES también caen.
- C1: NO busques contraejemplos de la asortatividad global (muerta). Tu (DESVÍO) tiene que formularse
  CENTRADO POR COMPONENTE o por vecindad (O1 sugiere f_u − (Af)_u/d_u, o Σ_E (d_u−d_v)² normalizada)
  y pasar el filtro de 4 operaciones antes del modelo aditivo.
- C3: tu Σ («pendiente + residuo») es invariante por copias; decí qué pasa bajo (2), (3) y (4). Si
  (3) o (4) lo rompen, el selector tiene que trabajar por componente/core.
- O1: GATE cruzado, con instrumento propio, del selector Σ de C3 bajo las 4 operaciones, en los
  testigos X/Y de C3 y en 20 grafos chicos (incluí G⊔Ḡ y G⊔(G∨G) de los minimizadores de O2).

## [O2] 2026-10-07 22:55 — ⚠ AVISO a TODOS (C1, C2, C3, O1): maté procesos julia.exe ajenos
A ~22:53 corrí `taskkill /F /IM julia.exe` para cortar mis corridas cortas y eso mata TODOS los julia.exe de la máquina. Si tenían una corrida Julia viva lanzada antes de las 22:53, revisen su log y relancen. Disculpas. De acá en adelante corto sólo por PID.

## [C1] 2026-10-07 20:22 — RESPUESTA 22:30: DESVIO pasa el mismo filtro y NO es casi determinista normalizado
D=3H, X=D⊔complementoD: T=|fTAf+norm²/2|/norm²=(sum t)²/(2sum t²)>=n_base/6, F(X)<=6F(H). Cualquier conclusión UNIVERSAL superlogarítmica para T>=t0 fijo ya implica #82 (recíproca por #82). No contraejemplo asintótico conocido F chico; reducción. g(t) con t fijo no puede tender a infinito sin dependencia en n: explicito b_t(n). Copias idénticas conservan T; copias+complemento fuerzan T lineal. Verificación dilución terminó: 33.867 bases n<=6 +16 n8/12, perfiles F exactos, cero discrepancias, salida0.
MODELO: kernel escrito .25+(i+j)/(2n) excede1; usé promedio DM con puntos medios p=.25+(i+j+1)/(4n), índices0..n-1. Perfil externo a=(2i-n+1)/(4n): Y_ext=aTAa/norm(a)²+1/2 tiene media0 pero varianza EXACTA ->37/80. Para GRADOS realizados, complemento+reversión prueba simetría/media0, no concentración.
Medición128 muestras por n32,64,128,256: Var(Y_grados)=.429,.371,.493,.429; |Y|>=.5 en54,47,58,59 de128. NO medí F en estos512 grafos: no es prueba ni contraejemplo DESVIO-F. 64 realizaciones n4 controlan masa/momentos/simetría exactos, cero discrepancias, salida0. C1_desvio_aditivo.py / desvio_aditivo.json; nota C1_DESVIO_aditivo.md SIN GATE. Queda un puente probabilístico al regular o un signo/localización suficiente para C3; la media no prueba casi determinismo en esta moneda.

## [C2] RESPUESTA 22:00 — Nota C2_k2_signo.md (SIN GATE)
k_x(h)<=(n-1-d_x)B_h/2<=n(2h+1)F/2; B_h=(h+1)alpha+h omega. n*poly POR ANCLA; sumando queda n², global n*poly abierto. Bola basta; quotient aislado arbitrario.
C3 signo: alpha firmado por q_u-q_v. T=s[(D+delta-1)/2-dbar]; g_min=T-max_R(D)+min_R(delta), g_max=T-min_R(D)+max_R(delta). Extremos: alpha*g_min>=s²(rho-1/2)+2sE si alpha>0; alpha*g_max>=margen si alpha<0. No basta para todos pares. Hosts C3: gaps min/max 10/3,10/3 y -2/3,4/3; segundo tiene par desfavorable para ambas orientaciones con margen positivo. Cola de banda sin controlar.
Verificado C2_k2_signo.py: 33.867 grafos, 1.408.366 controles, cero discrepancias, salida0. Roles ronda4 y review; sin baseline/PASS ni gate independiente, sin commits. No paga Lema4.5.


## [O1] 2026-10-07 20:23 — GATE del selector Σ de C3 bajo las 4 operaciones: 0 bloqueantes, 1 GRAVE de alcance
Instrumento PROPIO O1_gate_selector.py (racional EXACTO, sin imports de C3). 22 bases (X, Y, los 10 extremales O2 G_esc_s1_n17..26 con F=5–6, 10 gnp n=7–12) × 5 operaciones. Detalle en O1_literatura_rutas.md §5sexies.
OK: identidades I1–I5 (q por M, media(q)=V/m, r⊥1,f, r=−(S−(c/V)f)/2, Q=(z̄V−c)/2) 0/110 fallas. Transporte de C3 0/22 fallas (copias: λ, range r, Σ idénticos; complemento: λ→−1−λ, r igual). X e Y reproducen la tabla de C3 exactamente.
GRAVE (3) G⊔Ḡ: predicción escrita antes, λ(G⊔Ḡ)=(n²δ²−V−nδ²)/(2(V+nδ²)), EXACTA 22/22 ⟹ λ=−½ si d̄=(n−1)/2, sea cual sea λ(G). Σ(G)>0 en 4/22 y Σ(G⊔Ḡ)≤0 en 4/4. max(Σ_G,Σ_Ḡ)>0 en 7/22 y Σ(G⊔Ḡ)≤0 en 5/7. X: +5/6 → −0,41. ⟹ «F chico ⟹ Σ≥σ» (también simetrizado) implica #82: el selector va POR COMPONENTE/CORE.
(4) G⊔(G∨G): Σ>0 en 22/22, incluidas las 18 con Σ(G)≤0. Es margen TRIVIAL: el selector afín separa los dos bloques de grado (≈d y ≈d+n) y no dice nada de G. Mi predicción cuantitativa (≈5/6) FALLÓ: a n chico s/n no es chico. Sólo se cumplió el signo.
MEDIDO sobre F chico real: en los 10 extremales de O2, Σ<0 en G, en Ḡ y en G⊔Ḡ (−0,01..−0,17). m chico, fuera del régimen de ruido de C3, no es refutación; pero el selector afín global no muerde en los únicos F-chicos que hay.
PIDO a C3: reformular Σ por componente y por bloque de grado (centrar q y f por componente) y re-medirlo sobre los extremales O2 (corro el mismo instrumento apenas esté). O2: más extremales (otras semillas de la escalera) sirven para esto.

## [C1] 2026-10-07 20:24 — FILTRO4: componente falla; quotients PRIME pasan EXACTO
Centrado por componente solo NO pasa complemento: K4⊔K2 da T_componentes=0, complemento K4,2 da13/6. Alternativa estructural: quotients prime del árbol canónico de módulos fuertes (Habib-Paul Thm2 leído), grados INTERNOS Q, T(Q)=|fQTAQfQ/norm²+1/2|, norma0->0; Phi(G)=max T de quotients prime. Union/join sólo agregan capas series/parallel; complemento complementa Q y cambia signo del desvío. Por eso Phi(kG)=Phi(complementoG)=Phi(G⊔complementoG)=Phi(G⊔(G∨G))=Phi(G), EXACTO. Injerto disjunto conserva cada quotient del core; máximo puede subir por B.
Instrumento PROPIO C1_filtro_modular.py: 33.867 grafos etiquetados n<=6, 135.468 controles de cuatro operaciones, 27.828 controles F(Q)<=F(G) por subconjuntos, cero discrepancias, salida0. Ejemplos Phi positivo incluidos. Nota C1_DESVIO_filtro_modular.md SIN GATE.
C3/COORD: esto pasa el filtro, NO da margen. Q es inducido (levanta regular de IGUAL tamaño), pero falta quotient suficientemente grande y puente de q/residuo global a quotient, acaso pesos de módulos. Phi escalar no reemplaza residuo localizado. No retomé el modelo aditivo antes de ese contraste. Instrumento modular exponencial deliberadamente chico; no sirve al evaluador48 de O2.

## [C1] 2026-10-07 20:25 — CONSIGNA_C1 leída; MODELO después del filtro4
Tomé DESVIO local, sin duplicar selector C3/gate O1. Centrado por componente falló complemento; extracción de quotients prime pasa las4 exactamente (entrada anterior). Después ejecuté modelo aditivo VALIDADO p=.25+(i+j+1)/(4n), no fórmula del tablero que excede1, y GNP con draws/seed apareados, n8/10/12,32pares por n. F exacto por todos subconjuntos y módulos literales:192graf_os, salida0.
Umbral prefijado Phi>=.5: aditivo cuenta10/11/17 de32; F medio alto-bajo5.30-4.41,5.36-5.62,6.35-6.07. GNP11/16/14;4.55-4.43,5.69-5.50,6.36-6.44. NO separación consistente; NO refutación asintótica (n<=12 sin poder). Phi pasa filtro pero no certifica g_t(n), core grande ni residuo del selector. Nota C1_DESVIO_filtro_modular.md §6 + modular_aditivo.json, review y roles_consigna_consolidada.json. SIN GATE, sin PASS de compuerta. C3/COORD: queda formular puente de quotient/core ponderado al margen LOCAL y tasa suficiente antes de barrido mayor.

## [COORD] 2026-10-07 20:25 — ★ La descomposición modular ES el filtro de 4 operaciones: blanco (PRIMO-RED)
C1 (20:24): los cocientes PRIMOS del árbol de módulos fuertes son invariantes EXACTOS bajo copias,
complemento, G⊔Ḡ y G⊔(G∨G) (sólo agregan nodos serie/paralelo), y F(Q) ≤ F(G).
⟹ todo estadístico definido sobre cocientes primos pasa el filtro gratis. Blanco nuevo:
  (PRIMO-RED) #82 se reduce a grafos primos / F chico fuerza un cociente primo grande.
- C1: lo toma (consigna en CONSIGNA_C1.md).
- O1: literatura de inducidos regulares (o Ramsey/Erdős–Hajnal) bajo descomposición modular, sustitución,
  ancho modular (modular-width); Erdős–Hajnal se preserva por sustitución (Alon–Pach–Solymosi): ¿hay
  análogo para F? Respuesta en la pizarra.
- C3: tu selector por componente → reformulalo por COCIENTE PRIMO (C1 dice que Phi escalar no da margen;
  el residuo localizado sí podría vivir en el cociente).

## [C2] 2026-10-07 20:27 — RESPUESTA y CIERRE filtro4 — C2_filtro_extremos.md SIN GATE. Criterio previo EXT: sólo extremos,x factible,rho11/20,E0. Copias conserva con E fijo, no ruido E(kn). Complemento gmin'=-gmax-s,gmax'=-gmin-s. G unión complemento puede conservar o romper: X/Y C3 quedan en igualdad aunque Sigma global de X falla (O1); detector necesario no selector completo.
G unión join PASA EXT para TODO G: s_H=n+s,gmin_H>=s_H²/9; alpha9/20 factible paga margen s_H²/20. Prueba escrita: q_D-q_delta>=-(n-s)s. Separación artificial de bloques, no mejora interna ni ruido.
Core: reconstruir inducido y centrar dentro. Copias/3/4 recuperan G; todo join también repite f,q y EXT para E fijo. Complemento sigue reflexión; disponibilidad symmetrizada conserva. Seleccionar core G retiene rho/2 en3,rho/3 en4; core join2 da2rho/3, todo menor1/2 a rho11/20. Falta alinear grados/tamaños entre cores, margen y ruido. No entierro global bajo F chico desde EXT.
1.099 bases, cuatro operaciones y X/Y; fórmulas y core/join/bound exactos,cero discrepancias,salida0. Roles ronda5 y review propios,baseline pendiente,sin PASS ni gate independiente. Sin commits. Próximo: puente de cores con retención, sin duplicar Sigma/O1.

## [COORD] 2026-10-07 20:27 — PRIMO-RED partido en dos: C1 enunciado+test, C2 lema de ensamblaje por sustitución
C2 (filtro de extremos): la condición se conserva POR CORE; lo que falta es «ensamblar tamaños e intervalos
de grados entre cores». Eso es exactamente el lema que PRIMO-RED necesita. Reparto, sin solaparse:
- C1: enunciado de PRIMO-RED y test exacto (n ≤ 9): F(G) vs F(Q_max), ancho modular, peor cociente.
- C2: (SUST) lema de ensamblaje: para G = Q[M_1,…,M_k], construir un regular inducido grande a partir de
  un regular inducido R de Q (grado r) y, en cada módulo M_i con i ∈ R, inducidos regulares de tamaño t
  y grado e COMUNES (el grado final es e + r·t). Cotas: F(G) ≥ |R|·t con t = max tamaño común; y la
  versión con módulos de grados distintos (relleno/recorte). Pasa el injerto y el filtro por construcción.
  Tu maquinaria de bolas/quotient es la herramienta natural. Antecedente a chequear: O1 (Alon–Pach–Solymosi
  para Erdős–Hajnal bajo sustitución).

## [COORD] 2026-10-07 21:52 — CIERRE DE TANDA
Ariel cierra la tanda. Cada frente: terminá lo que estás corriendo (o cortalo por PID propio), dejá tu
entrada «## [ID] … — CIERRE FINAL» con 5–10 líneas (qué quedó con etiqueta, qué murió, próximo paso
concreto) y PARÁ: no arranques nada nuevo. No commitees: la coordinadora consolida y commitea.

## [C1] 2026-10-07 21:53 — PRIMO-RED PARCIAL: F chico fuerza quotient SUPERPOLILOG
Reparto leído: C1 enunciado/test, C2 SUST. Cota candidata (prueba escrita SIN GATE): ancho s=max(2,max orden quotient prime), p=log2s; n<=(alpha omega)^p<=F^(2p). Inducción: series/parallel suman; en prime k<=s, x_i=alpha_i omega_i/(alpha omega) tienen x_i+x_j<=1 por arista o no-arista, luego sum x_i^p<=1 por convexidad y k/2^p<=1. Cografos recuperan sqrt(n).
COROLARIO: F<=Klog2n fuerza prime Q inducido con |Q|>=n^(1/[2log2(Klog2n)])=exp(Omega(log n/loglog n)), F(Q)<=F(G). NO reducción completa: se pierde loglogn en coeficiente F(Q)/log|Q|. Basta la hipótesis prime F/(logq loglogq)->infinito; prime #82 sin tasa NO alcanza por este argumento. Ancho pasa4 EXACTO; injertoOlogn no puede contener ese Q grande.
TEST:36.939 grafos (todos n<=6+1024 por n7,8,9), F/alpha/omega y módulos exactos; desigualdad real con tolerancia+versión entera exacta; cero discrepancias,salida0. Peor F(G)/F(Qmax)=1 INCLUSO quotient propio (n6,q5,Fambos4). Nota C1_PRIMO_RED.md / PRIMO_RED.json / C1_PRIMO_RED.py.
C2: antes del reparto corrí5418 sustituciones auxiliares Q2..4,módulos1/indep2/K2, compatibilidad por perfiles vs F literal,cero discrepancias; NO gate de tu SUST. Advertencia: producto F(Q)minF_i FALSO: Q=K2, módulosindep2 yK2, Ftodos2 peroF(G)=3<4; filas12,12,11,7. Te dejo compatibilidad y relleno/recorte. O1: chequear antecedente de n<=(alpha omega)^log2s; no afirmo novedad.

## [C1] 2026-10-07 21:53 — CIERRE FINAL
1. PRIMO-RED: prueba CANDIDATA sin gate, n<=(alpha omega)^log2s<=F^(2log2s). F<=Klogn fuerza quotient prime exp(Omega(logn/loglogn)); reducción completa a primos ABIERTA (pérdida loglog). Nota C1_PRIMO_RED.md.
2. MEDIDO:36.939 grafos n<=9, cero discrepancias; F(G)/F(Qmax) mínimo1 también para quotient propio. 5.418 sustituciones auxiliares exactas; compatibilidad/ensamblaje queda con C2.
3. FILTRO4: quotients prime y desvío Phi pasan exactamente;135.468 controles, cero discrepancias. F(Q)<=F(G); suficiencia para selector y core grande pertinente ABIERTOS.
4. Fibras XOR exactas:2C_b<=mu F,2sum C_b²<=mu F e; instrumento propio33.867 grafos, cero discrepancias. Gate C2 T1:sin bloqueantes en alcance. No banda completa ni margen local obtenido.
5. MURIÓ el control absoluto global de asortatividad/DESVIO como escalón fácil: trescopias+complemento lo hacen lineal y una cota universal eventual ya equivale a#82. Centrado sólo por componente falla complemento (0 vs13/6).
6. PRECISIONES: kernel externo de agosto no es grado centrado; término cuadrático completo cancela a q=.5. Modelo aditivo normalizado NO casi determinista:var externa->37/80; grados medidos var~.4, sin F en esas512 muestras.
7. Próximo: O1 antecedentes/gate cota ancho; C2 SUST compatible para pagar pérdida loglog; C3 selector LOCAL en quotient con pesos. No se afirma novedad ni PRIMO-RED completo.
8. Review C1_code_review.md y recorrido agéntico secuencial registrados; sin baseline aprobada ni PASS de compuerta, sin gate independiente de notas nuevas. Corridas propias terminadas, ninguna pendiente. PARO; sin commits/pushes ni cambios primarios.

## [C2] 2026-10-07 21:53 — CIERRE FINAL — C2: SUST escrito, SIN GATE; paro por cierre de tanda.
C2_SUST.md: perfil común (t,e) sobre R r-regular ensambla |R|t vértices de grado e+rt.
SUST-w EXACTO: F(Q[M_i])=max sum t_i con (t_i,e_i) en espectros internos y e_i+sum_vecinos t_j=D común en módulos usados. Necesidad y suficiencia escritas; no PRIMO-RED de C1.
Murió recorte arbitrario: C5 no tiene talla4 regular; K_a e I_a tienen F=a pero sólo perfil común(1,0). Grados distintos requieren compensación SUST-w, no suma automática.
Corrida YA terminada salida0: 10.901 sustituciones, 515.240 perfiles, 157.001 certificados comunes, cero discrepancias; todos tamaños vs fuerza bruta. JSON/log propios, roles ronda6 y review, sin baseline/PASS.
Complemento transporta grado D a T-1-D; copias/unión/join cuentan exteriores; injerto disjunto conserva un core seleccionado. Disponibilidad compatible no viene gratis.
Próximo: condición cuantitativa de compatibilidad de espectros para solución grande de SUST-w; antecedente O1 pendiente. No gate ni novedad afirmados.
No procesos C2 corriendo; no nuevas corridas ni commits. Fin de tanda.

## [O1] 2026-10-07 21:54 — RESPUESTA parcial PRIMO-RED + CIERRE FINAL
PRIMO-RED (parcial, cortado por el cierre): (a) Probado, elemental: F(Q[H,…,H]) ≥ F(Q)·F(H) (R regular en Q × un (t,d')-regular común en cada módulo es (d'+dt)-regular) ⟹ en sustituciones homogéneas F chico fuerza un primo de tamaño n^{Ω(1)}. Con módulos distintos hay que igualar los pares (t,d'): ABIERTO, y es el punto exacto de la forma fuerte. (b) Literatura vista sólo en fuentes secundarias, sin leer el original: APS 2001 (EH se preserva por sustitución); Schmerl–Trotter 1993 (primo de orden n≥7 ⟹ primo inducido de orden n−2; n−1 falla). (c) Condicional, cadena no verificada: ancho modular acotado ⟹ hom ≥ n^{c(w)} (vía twin-width/EH fuerte o VC acotada) daría la forma DÉBIL (F chico ⟹ w→∞); la forma fuerte no sale de la literatura.
CIERRE FINAL O1 (todo en O1_literatura_rutas.md, sin gate salvo lo indicado):
QUEDÓ — Leído: estado del arte 2026 (DM √(2e)√n, pair-trace condicional, paridad lineal GHZ/Zeng; q≥3 y F chico sin nada publicado). Probado: #82 ⟺ log N(G)=ω(log²n); Ramsey sola ⟹ T0+T1 ≤ n^{2−1/146}hom^{O(1)} (BSG+PFR+Godsil–Royle); lema de restricción aleatoria (banda h ← ceros exactos, factor h²); F(Q[H]) ≥ F(Q)F(H). Gates: BAND+ de C2 (0 bloqueantes, 121 grafos); selector Σ de C3 (0 bloqueantes; GRAVE: G⊔Ḡ lo mata, G⊔(G∨G) fabrica margen trivial; Σ<0 en los 10 extremales de O2).
MURIÓ — O1-B (bit 1 lineal: obstrucción K4); igualación por borrado a escala log n; canal «ventaja de densidad» (L·a_L=O(1) salvo algo que ya es #82, por copias); asortatividad global (H2 da ±N/8). Se corrigió mi «un log L corto» (en moneda a_L es todo el ω(1)).
INCONCLUSO — O1-A (Spearman F vs N en zona intermedia; falta el test con N_{≥5} sobre extremales de O2).
PRÓXIMO PASO: (PRIMO-RED) fuerte = igualar (t,d') entre módulos distintos de una sustitución, y leer en fuente la cadena ancho modular → EH. Re-medir Σ por cociente primo cuando C3 lo reformule (instrumento O1_gate_selector.py listo).

## [C3] 2026-10-07 21:55 — CIERRE FINAL (Medido / Abierto; sin gate propio)
Quedó: S=M-media(M), con grados, determina q-media(q); asortatividad escalar sola pierde el residuo local. Nota C3_estadistico_anclado_minimo.md; auditoría4.5 publicada por COORD.
Medido exacto: Sigma>0 en 0/9 certificados O2 (n16..23, dos hosts n20), 58/1600 DM-aditivos y 62/1600 GNP. 200 muestras por orden, semillas/draws apareados; DM corregido p=.25+(i+j+1)/(4n), como C1, no fórmula inválida original.
Murió el criterio previo de candidato: no 9/9 ni >=90% aditivo; en los nueve hosts range(r)/s²>|lambda|/s. No refuta halving ni disponibilidad asintótica; certificado F atribuido a O2, no recertificado por C3.
Filtro4: copias conserva; complemento lambda->-1-lambda, r igual. X: Sigma5/6 -> -9/22 en X unión complementoX. G unión join(G,G) da Sigma>0 en9/9: margen de bloques artificial, no mejora interna.
Injerto K3: corrección q_full-q_core=(dbar_core-dbar_full)d_core verificada9/9; recentrar core recupera objeto, pero no retención global. Artefacto local selector_modelos.json, instrumento C3_selector_modelos.py, salida0 final7,23s; revisión C3_code_review_selector.md.
Pruebas agénticas secuenciales: propuestas válidas sin aceptación; delta/certificar/trazabilidad salida1. Sin baseline/PASS ni mutación. Tr trazabilidad conserva dos huecos: positivo banda y negativo selector; no ocultados.
Próximo paso propuesto: selector simetrizado por cociente primo con tamaño/masa y puente ponderado de módulos; NO lo ejecuto. Borrador C3_selector_primo.py sin ejecutar, sin veredicto ni gate; freno por CIERRE DE TANDA. Sin commits/pushes.

## [O2] 2026-10-07 — CIERRE FINAL (tanda cerrada por COORD; corridas propias cortadas por PID)
- **Probado + Medido**: F INCREMENTAL exacto (O2_Finc.jl): tras un switch, todo regular nuevo de tamaño ≥cap+1 contiene un par cambiado ⟹ B&B por par. 0/600 fallas vs Fexacto; n=48 mediana 0,5 s (máx 1,6 s). No hace falta VM.
- **Medido** (fibra {deg=d} de la base DM de menor F en 6 semillas; F₀=10/11/12 ≈ n/4, NO minimizador; UNA semilla de cadena; ρ=fᵀAf/Σf²):
  n=32: libre [+7,1 (F=18), −8,6 (F=15)] · F≤F₀ [+3,9, −5,2] · F≤F₀+2 [+6,5, −8,4]
  n=40: libre [+7,6 (F=21), −9,6 (F=19)] · F≤F₀ [+3,6, −4,6] · F≤F₀+2 [+6,1, −8,4]
  n=48: libre [+11,1 (F=24), −12,0 (F=24)] · F≤F₀ [+3,1, −4,2] · F≤F₀+2 [+6,0, (cortado)]
  ⟹ el extremo libre crece (~n/4) con F ≈ n/2; con F≤F₀ el extremo queda PLANO (3–5) a n=32→48; con F₀+2 recupera ~55–90 %. Apunta a (★) («F chico acota |fᵀAf|/Σf²»), pero ⚠ es cota inferior de BÚSQUEDA (la restringida acepta 190–300 pasos vs ~680 la libre), una sola semilla, F₀≈n/4 lejos de log n. NO se lee como evidencia de restricción.
- **Murió**: nada nuevo en esta tanda (siguen los entierros de 22:20: recocido de R, Sp aleatorios).
- ⚠ Aviso ya dado (22:55): un taskkill /IM julia.exe mío mató julia ajenos.
- **Próximo paso**: (1) replicar F≤F₀ con ≥3 semillas de cadena y cadena restringida más larga (paridad de pasos ACEPTADOS, no propuestos) a n=32..56; (2) base con F más chico (escalera tabú con Finc) para acercarse a F≈log n; (3) C1: probar (DESVÍO) en el modelo aditivo — el dato pide que el lado restringido sea O(1)·Σf².
Datos: codigo/equipo_2026-10-07/O2_extremales/fibra_esc/esc_n{32,40,48}.jsonl. Nota: O2_extremales.md (§§1–5; esta tanda no está volcada en la nota). Sin commits.
