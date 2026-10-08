# Ronda #82 — 2026-10-08

Coordinación: Codex, sesión `01a11bac-121b-71c1-8b0d-8469ba81a0c5`, por Lienzo.
Pedido de Ariel: cinco frentes, esta sesión más cuatro sub-CLIs entre las dos PCs.
Modelo confirmado por Ariel: los cuatro hijos con `gpt-6.1-sol` (Codex CLI).
Estado inicial: encargos pendientes; no se marca ninguna tarea completada.

## Punto de partida

Leer `AGENTS.md`, `MAPA.md` y las notas F1–F5 de `documentos/equipo_2026-10-07/`.
La tanda 2 no estaba integrada al mapa. Sus resultados son insumos, no resultados recertificados hoy.

- F2: reducción escrita de #82 a primos, con gate cruzado de F1 sobre el mecanismo. No requiere SUST-w.
- F1 §4: candidato de exponente `(1/2+o(1)) ln s/ln ln s` y primo `n^(1-o(1))`; falta gate de la cola integral.
- F4/F5: banda simple puede caer bajo 1/2; no confundirla con el máximo inducido de spread reducido.
- RAM congelada. No publicar ni cambiar etiquetas por cuenta propia. No afirmar novedad a partir de búsquedas negativas.

## Reparto y propiedad de archivos

| Frente | Encargo | Archivos propios | Criterio de salida |
|---|---|---|---|
| COORD (esta sesión) | Integrar estado, depurar referencias, componer las implicaciones hacia #82 | Documentos primarios y esta ronda | Cadena con cuantificadores y abiertos explícitos |
| A | Gate y reparación de F1 §4, incluidos uniformidad y máximo cercano a 1 | `documentos/equipo_2026-10-08/A/`, `codigo/equipo_2026-10-08/A/` | Prueba completa o hueco/contraejemplo localizado; instrumento independiente |
| B | Selector que mezcla clases: dual LP y matriz `N_u(k)` | Carpetas homónimas `B/` | Condición suficiente con margen, ruido y retención; probar filtros y host bimodal |
| C | Adversario del halving ÓPTIMO bajo F chico, continuando F5 | Carpetas homónimas `C/` | Testigos/cotas certificadas, timeout distinto de UNSAT; banda sólo control |
| D | Endgame spread 1 y extensión prima con un vértice | Carpetas homónimas `D/` | Lema cuantificado o familia obstructora; separar equivalencia a #82 de avance |

## Instrucciones comunes

1. Continuar el corpus; leer antes de rederivar. Español rioplatense. Declarar procedencia y gate.
2. Cada frente escribe sólo en sus dos carpetas. Ninguno toca mapa, plan, AGENTS, notas ajenas ni índice Git.
3. No `git add`, commit, push, stash, reset ni cambio de rama. La coordinadora integra. Nada sale del repo.
4. Para código, aplicar `pruebas-agenticas` secuencial: Explorer → Analyser → Designer → Executor → Detective; reutilizar casos vigentes, evidencia propia, sin aceptar baselines. Aplicar `code-review` a los cambios propios.
5. Una corrida pesada por PC, exclusivamente con turno de la coordinadora. Primero pruebas pequeñas de segundos, un worker; solvers largos en background, snapshot inmutable, logs incrementales, PID propio. Nunca matar por nombre.
6. Fijar enunciado, predicado y criterio antes del cómputo. Medir F exacto o declarar intervalo. Una búsqueda no certifica un mínimo global. No extrapolar n pequeño al régimen asintótico.
7. Filtro de copias, complemento, unión con complemento y unión con join; no interpretar invariancia como margen. La primalidad no se conserva en inducidos de una cadena.
8. Informar a COORD por Lienzo, sin conversación entre frentes. Al terminar un bloque dejar `INFORME.md`: resultado, evidencia, límites, próximo paso y procesos vivos. No declarar #82 resuelto por una reducción.

## Lanzamiento

Usar el skill Lienzo y `coordinar.capacidad(pc,N)` antes de cada lanzamiento. `c.YO` es la sesión coordinadora indicada arriba. Lanzar con `lanzar_y_titular`; verificar pantalla antes del encargo, entrega mediante `enviar_seguro` y regla `on_stop`. No resolver diálogos de confianza por el usuario. En otra PC enviar los insumos por Lienzo y verificar su llegada: los archivos sin commit de la tanda 2 no aparecen con un pull.

Medición inicial: ambas PCs conectadas, sin sesiones previas de Teorema vivas; memoria insuficiente para cuatro lanzamientos simultáneos. Se recupera caché de WSL antes de reevaluar capacidad. El reparto físico y las entregas verificadas se registran al lanzar.

### Lanzamientos verificados

- A: PC ariel, terminal nacida `pid-14688`, carpeta `codigo/equipo_2026-10-08/A`. Pantalla confirmó GPT-6.1-Sol; `enviar_seguro` confirmó recepción del encargo.
- D: PC ar-it33940, terminal nacida `pid-17256`, carpeta inicial `D:/apps` porque `D:/apps/Teorema` no existía. Pantalla confirmó GPT-6.1-Sol; encargo y notas F3/C3 enviados completos por Lienzo y recepción confirmada. Debe crear su carpeta Teorema y trabajar allí.
- B y C: pendientes de capacidad. No se informa que estén lanzados.

### Bloqueos observados después de la entrega

- A cambió a sesión `01a11bca-c456-7870-a545-465c7e0be059`; su regla on_stop fue trasladada. Pid 14688. La coordinadora autorizó una lectura de AGENTS, mapa, ronda y skills, tras leer el comando completo en pantalla.
- D cambió a `01a11bcb-7d10-79f1-9899-d8e259f820bc`; pid 17256. Recepción confirmada no equivalió a ejecución: falló leyendo el adjunto con `helper_unknown_error: setup refresh had errors`. Reintento informó política sin `require_escalated`; falló también la creación de carpeta. No se considera el frente productivo ni sus insumos leídos.
- Último intento de B/C: remoto 2,17 GB libres y cero cupos; local 1,72 GB y cero cupos. No se lanzaron. La regla de capacidad del skill Lienzo exige no abrir sesiones cuando `capacidad` devuelve falso. Falta liberar recursos y reparar el entorno de ejecución remoto.
- Reglas on_stop de A y D verificadas en GET /rules. Los cuatro encargos siguen pendientes; no hay veredicto matemático nuevo de esta ronda.

### Primer informe D y seguimiento

COORD recuperó el informe con `coordinar.informe`, lo guardó en `D/respuesta_01_lienzo.json` y lo evaluó en `D/REVISION_COORD_01.md`. La cota voraz de D no cambia el estado del endgame. Continuación entregada y recepción confirmada: borrado con demandas exactas para igualar los grados d y d+1. Sin evidencia por código.

A está trabajando: pantalla verificada con lectura de F1 y diagnóstico del hueco de uniformidad M→1; prepara una reparación. No se adelanta su veredicto. B y C siguen pendientes de capacidad.

Segundo informe D: familia de caminos unidos por join, negativa sólo para recorte sublineal. COORD corrigió el rango de c y propuso la versión con copias de P4 que pierde n/2; cuenta manual pendiente de código/gate. Detalle `D/REVISION_COORD_02.md`. Se pidió pasar a un blanco positivo polinomial para spread 1; recepción confirmada. Última capacidad: local 0,90 GB y remota 2,07 GB, ambas sin cupo.

Tercer informe D: candidato de abundancia sin demostración, evaluado como suficiente y no necesario. D confirmó que queda pendiente de herramientas y corpus, sin nuevas variantes. Ver `D/REVISION_COORD_03.md` y respuestas 03/04.

COORD leyó la prueba A en `codigo/equipo_2026-10-08/A/INFORME.md`: reparación uniforme de la cola escrita; se envió corrección menor del término `-ln 4` en `ln E(t0)`. No se eleva etiqueta ni se declara gate de la reparación. A sigue cerrando evidencia y revisión.

Entrega A: nota también en `documentos/equipo_2026-10-08/A/INFORME.md`; COORD leyó esa copia y controles.json (297/400/404 y 7 endpoints). La igualdad de ln E(t0) en la copia aún requería -ln 4; se reiteró su corrección en ambas copias. Compuerta 2, sin PASS; no se aceptan baselines.

Continuación operativa: se reutiliza la terminal A con gpt-6.1-sol para el encargo B (selector mixto), autorizada a escribir exclusivamente las carpetas B para el trabajo nuevo. A conserva su registro modular. No hay otra terminal B viva, por lo que no hay propiedad concurrente. Título de A actualizado; los cuatro hijos pedidos aún no están lanzados. C pendiente; D pendiente de herramientas. Cupos medidos: local 1,89 GB, remoto 2,12 GB, cero en ambas.

Entrega B verificada documentalmente por COORD: informe en documentos/B; tres ejecuciones directas con código 0 en el JSON, compuerta sin actual.json y sin PASS. Contraejemplo racional a simetría LP F4: estrella 3, complemento 5/2, entero 3 ambos. Cuotas suficientes pero disponibilidad arbitraria equivalente a P_L; ninguna implicación nueva desde F chico.

Corrección -ln 4 de A verificada en ambas copias. Continuación B enviada y recibida: K=A+I/2, identidad Kbar=J-K, dual y redondeo; predicciones de COORD pendientes de contraste LP_K=14/5 en estrella/complemento y 4 en bimodal. No se eleva ninguna etiqueta. Título A: selector simétrico y redondeo.

Entrega B §8 recibida por adjunto Lienzo `20261008-132345-4472e0d22567-mensaje.md` y contrastada con el informe: predicciones racionales 14/5 y 4 verificadas; duales todo V/activado separados; cuotas condicionadas sin exclusiones resuelven los dos ejemplos (tres selecciones válidas cada uno). Cota de cambio de LP m/(s+1); F chico sigue abierto.

Evidencia declarada por el instrumento K: 75 grafos, 931 perfiles, 2375 leyes, salida directa 0. Executor B sí creó actual.json con resultados vacíos; cero casos no es cobertura. Sin baseline/PASS ni gate externo. La anotación anterior «actual ausente» describe el intento histórico, no el último estado. No se marca tarea completada.

Aviso automático A posterior: mismo cierre de B, sin nuevo resultado. Siguiente bloque entregado: caracterización dual de OPT_K=m/2 por complementariedad con x=1/2, e identidad cuantitativa de déficit. COORD propuso como candidato mu balanceado con Kmu=1 y signos soportados en extremos de grado; test manual K4/I4 unidos por bipartito 2-regular (n8, s3). Pendiente de contraste por A; no es contraejemplo F chico. Sólo álgebra/lectura, sin corridas: Windows local 0,39 GB libres. D sigue pendiente de herramientas; no hay nuevos hijos lanzados.

Adjunto `20261008-140209-bb8d792b19f7-mensaje.md`: entrega B §9. COORD leyó K7–K11 y contrastó la identidad mediante (1-t)_+=(1-t+|1-t|)/2. Caracterización y déficit exactos escritos; sin gate ni cómputo nuevo. Sigue abierta su exclusión bajo F chico y el redondeo.

Continuación remitida a A: I+2A tiene determinante impar y adjunta congruente a I módulo2; verificar que la solución de Kmu=1 tiene soporte completo, y que la igualdad requiere n par y dos grados. Caso de mu constante por clase y estimaciones con K inversa, sin confundir positividad estricta con margen útil. Trabajo sólo algebraico.

Adjunto `20261008-140607-5085feddc4ea-mensaje.md`: B §10 confirma soporte completo, restricciones necesarias de paridad/dos grados y F≥m/2 sólo en certificado constante por clase. COORD leyó las cotas inversas y sus límites; sin gate ni corridas nuevas.

Siguiente encargo recibido por A: filtro de sustitución homogénea Q_t[G], m=2tn y F≤2tF(G), con dual firmado constante ±2/((t-1)n). COORD predice D=t*a*n*s_G y R=2t*a*sum|d_G-(n-1)/2|, de donde Delta/m≤1/(t-1). Verificar fórmula y cuantificadores en L: posible equivalencia de mejora LP superlogarítmica con #82, sin usar endgame. No se declara conclusión hasta la derivación. Sólo álgebra.

Adjunto `20261008-142023-62708be0d10b-mensaje.md`: B §11 desarrolla el filtro y COORD lee K19–K25. Fórmulas exactas D/R, ventaja normalizada ≤(n-1)/((t-1)n), y limsup L epsilon_L≤4C bajo negación de #82. Garantía LP con producto no acotado en la cola implica #82 sin endgame. Sólo álgebra, sin gate; no refuta halving entero.

Se retira la mejora LP uniforme como siguiente escalón más débil. Encargo siguiente a A entregado: halving entero en Q_t[G], módulos completos primero (spread=n*spread_cociente+s_G), t4 con cruces C8/dos K2,2, y luego qué compra seleccionar módulos parcialmente. Sin extrapolar selector restringido al óptimo entero. Estado primario actualizado.

Adjunto `20261008-142540-70ef89445507-mensaje.md`, B §12: COORD leyó la prueba por casos de máximo cuatro módulos completos, la compatibilidad exacta parcial y certificados I_n/K_n de retención 5/8 (n múltiplo4; F lineal). Sin gate/corridas, sin inferencia bajo F chico.

Continuación enviada y recibida: contrastar que K30 exige a_G+b_G≤n-2y-2 y K31 exige a_G+b_G≥n+2y; ambas fallan si n-3≤a_G+b_G≤n+1. Propuesta COORD: altos X, bajos Y, ambos parciales y x+y>n, spread x+2y+b_X-a_Y. Verificar fórmula y buscar mecanismo realizable en el caso central, sin reformular el objetivo como supuesta solución.

Adjunto `20261008-142904-b35aea8d83f6-mensaje.md`, B §13: COORD leyó la derivación de ambos lados parciales y el ejemplo central. Confirma algebraicamente la exclusión K30/K31 y la fórmula propuesta; ejemplo q=3 retiene 28/48 con spread 9 frente a presupuesto 10, familia con retención tendiendo a 5/8. F es lineal: no hay implicación desde F chico. Para X=Y, la holgura necesaria es s_U+3(|U|-n/2)≤s_G/2; s_G=0 excluye sólo ese selector. MAPA actualizado; sin nuevas corridas, gate, PASS ni tarea marcada completada. Queda pendiente el puente de disponibilidad bajo F chico.

## Ronda 3 — pedido ampliado, 08/10 15:15

Ariel pide cinco hijos Sol 6.1, tres locales y dos remotos. Reparto en RONDA3_ENCARGOS.md.
Se reutilizan A y D; B/C locales y E remoto aún no lanzados. Ninguna terminal nueva se abrió:
capacidad falló antes de los intentos. Última medida: local 1,69 GB, remota 2,09 GB, cero cupos.
Se liberó caché y compactó WSL, sin obtener capacidad suficiente. No se cerraron aplicaciones ajenas.
A recibió y trabaja el filtro de perfiles de §13; D recibió diagnóstico y repitió
`helper_unknown_error: setup refresh had errors`, sin poder leer/escribir ni crear carpetas.
Se pidió al usuario liberar recursos o indicar una aplicación que autoriza cerrar; pendiente.

La coordinadora actual fue identificada por su pantalla como `pid-22328`, cwd D:/Apps/Teorema;
el UUID anterior ya no está vivo. Se tituló y marcó coordinadora. Reglas on_stop nuevas activas
verificadas: A `859eaa66b75e`, D `1d049a7058c8`, destino pid-22328. Las antiguas permanecen desactivadas.

Adjunto `20261008-151702-4a830085a2e8-mensaje.md`: B §14 leído por COORD, incluyendo
afinamiento §14.6. Filtro de sustitución regular simpléctica para todos los perfiles X/Y
del selector uniforme; cota δ/N de orden k^(-1/2), constante asintótica 1/3.
Cuantificadores: fijar r, luego tamaño del host, finalmente r→∞. No acota halving general
ni elimina tasas suficientes de orden L^(-1/2). Revisión algebraica manual, sin gate ni cómputo nuevo.
MAPA registra el resultado y mantiene abierta la ruta; ningún lanzamiento nuevo en esta lectura.

### Claude Fable solicitado explícitamente, 15:28

Mezcla prevista corregida: cuatro Codex Sol 6.1 y un Claude CLI Fable, tres locales y dos remotos.
Se cerró D con /exit y se verificó alive=false; sus herramientas seguían bloqueadas.
Con capacidad remota verificada de 2,71 GB (un cupo), se lanzó E mediante agent=claude,
model=claude-fable-5-1, cwd D:/apps. Tarjeta pid-16708, regla on_stop 0f21556b9912 activa.
Pantalla verificada: diálogo de confianza de D:/apps, opción inicial No, exit.
No se aceptó ni se envió encargo: el skill Lienzo reserva esa decisión al humano.
Modelo solicitado al lanzar; aún pendiente de verificar modelo efectivo tras el diálogo.
Estado real: A vivo; E lanzado esperando confianza; D cerrado; B/C y reemplazo D pendientes.

15:32: E superó el diálogo de confianza y quedó en UUID 47990287-7970-4925-bf70-eefbcaa1be43.
Pantalla confirma Claude Code Fable 5.1. El aviso automático inicial no era un informe:
last_reply vacío, informe=None. Se envió encargo independiente con MAPA, informe B completo
y RONDA3_ENCARGOS incluidos en el mensaje; enviar_seguro confirmó recepción.
Revisará §§11/14 y desarrollará una alternativa positiva con alcance preciso. Propiedad exclusiva
documentos/ronda3/E y codigo/ronda3/E en la remota; primero álgebra. Regla on_stop activa
verificada con el UUID nuevo. Sin conclusión matemática ni evidencia de ejecución remota aún.

### Entrega E, 16:14

Informe recuperado por coordinar.informe: Fable declara lectura completa, herramientas funcionales
y notas escritas en documentos/ronda3/E/INFORME.md y codigo/ronda3/E/NOTA.md remotos.
Reporta revisión independiente de B §§11/14 sin errores. Nuevos candidatos: E1 extiende
K40 a perfiles distintos con ocho módulos activos; E2 usa módulos inactivos para retener
9/16 menos errores en Q4[R_r[G]]. COORD sólo recibió el resumen: pidió texto completo
antes de validar pruebas o cambiar etiquetas. Sin código ejecutado en esta entrega.

Continuación enviada y recepción confirmada: LP finito de tamaños a densidad 1/2, C8 y
dos K2,2, todos los soportes, certificados exactos y constantes/umbrales del redondeo.
Turno remoto para cálculo pequeño, sujeto a memoria y sin otra tarea pesada; pruebas-agenticas
y code-review obligatorios, sin aprobar baseline. Se envió C3_superlog_reduccion.md íntegro.
Respuesta COORD a la duda C3: se necesita elegir L*a_L>K para CADA K hipotético;
una cota positiva fija no basta. Producto no acotado basta; no es necesario un límite infinito.

Entrega E v2 recuperada íntegra y guardada en E/entrega_v2_lienzo.txt. Reporta LP ideal global
14/3, construcción real 7/12 menos errores y retractación explícita de la duda C3.
COORD auditó el dual escrito de seis módulos: altos (2/3)(-1/2+1+1)=1;
bajos activos (2/3)(1/2+1/2)+1/3=1; objetivo 14/3. No verifica los 255 soportes.
Se pidieron certificados globales o prueba por casos, sin promover el oráculo global ni baseline.
Continuación enviada y recibida: promedios reales por módulo implican factibilidad ideal
con presupuesto ampliado; escalar tamaños conserva soporte/caja y daría cota superior real
7/12+7(sqrt(k+1)+2)/(18k), condicionada al óptimo global. Pendiente contraste E.
Se pidió precisar n0(k) y evitar deducir optimalidad global desde un solo dual. Código remoto
reportado con 7/7 casos en cero pero Executor 1 y compuerta 2; sin PASS ni inspección local aún.

Entrega E v3 guardada íntegra en E/entrega_v3_lienzo.txt. E6 contrasta afirmativamente
el escalado de COORD; tablas de 50/44 órbitas, cobertura declarada 255 por cruce,
umbral inferior n0(k)=4k². No se validan automáticamente certificados generados por el autor.
Se reutilizó A (Sol6.1) para revisión independiente, recepción confirmada y título actualizado.
Propiedad nueva exclusiva documentos/ronda3/A_gate y codigo/ronda3/A_gate; no importar
solver/verificador de E. Revisar duales, automorfismos, ceros en soporte, E2' y E6.
E recibió encargo sólo documental: corolario uniforme para n≥4k² y límites bajo F chico;
después esperar revisión A, sin nuevas corridas ni frente nuevo. Sin elevar etiquetas.

Entrega documental E v4 archivada en E/entrega_v4_lienzo.txt: E7 reúne inferior y superior
con errores dependientes sólo de k, para n≥4k². COORD comprobó la monotonía usada para
τ/N≤sqrt(ln(16k³)/(8k³)) y 5/(6N)≤5/(24k³). No reemplaza la revisión de sus premisas.
Pantalla de A verificada: trabajando en la revisión propia, sin diálogo abierto.
Se le envió v4 como complemento sin reiniciar su encargo; recepción confirmada.
E espera la revisión, sin nuevas corridas. Próximo paso: resolver los hallazgos reales de A.

Adjunto 20261008-165336-7abf459bc02c-mensaje.md: A_gate entrega revisión independiente
con cero bloqueantes matemáticos para rho1/2 y E2'/E6/E7. COORD leyó INFORME.md,
auditoria_exacta.json (inicio) y log completo resumido: 94 certificados, coberturas255/255,
máximo14/3, controles negativos efectivos, cálculo0,0567114s. No ejecutó de nuevo el código.
Se enviaron a E el informe completo y las correcciones: soporte formal frente a activo,
decimales aproximados, y no inferir equivalencia al bajar spread. Recepción confirmada.
Sin gate multiagente, sin aprobar oráculo/baseline ni PASS. Rho0 fuera del alcance revisado.

E confirmó por Lienzo todas las correcciones documentales; respuesta archivada en
E/correcciones_confirmadas_lienzo.txt. No hubo código, corridas ni Git nuevos. COORD registra
la confirmación del autor, sin afirmar relectura del archivo remoto corregido. E queda esperando;
no se envía otra confirmación que reactive innecesariamente la sesión. No se marca tarea completada.
Decisión: conservar E7 revisado por Sol y priorizar la disponibilidad general/endgame sobre
más optimización de esta familia modular; no hay avance nuevo en esos abiertos en este aviso.

## Ronda 4 — continuación solicitada por Ariel, 17:08

Sol A recibió frente de halving general por inserción/intercambios 1 por 2, condiciones
necesarias sobre grados internos realizados y filtro de injertos; propiedad documentos/ronda4/A
y codigo/ronda4/A. Fable E recibió endgame spread1 por demandas exactas de borrado,
incluyendo c=-1 y selecciones de una sola clase; propiedad documentos/ronda4/E y codigo/ronda4/E.
Ambas recepciones confirmadas. Sin hipótesis modular, sin extrapolaciones de muestras ni
cómputo pesado. Código requiere pruebas-agenticas y code-review, sin baseline/PASS.

Coordinadora actual identificada en sesiones como 01a11ca7-4900-74d0-b453-b040bb484cb0.
Capacidad inicial local 1,88 GB sin cupos; remota 2,56 GB con un cupo, pero al comprobar
inmediatamente antes del lanzamiento bajó a 2,02 GB sin cupos: no se abrió D.
Continúan dos hijos reales (A/E), no cinco. Se actualizó título y cableado hacia la coordinadora.
COORD añadió advertencia a gamma_spread1_2026-08-22.md sobre pendiente finita y monotonicidad
entre muestras, y la envió explícitamente en el encargo de E.

Adjunto 20261008-171407-624dc82bb05d-mensaje.md: leído informe completo ronda4/A.
Condiciones A1/A2 y trap (J∨J)⊔kJ revisados manualmente; sin gate/código.
MAPA registra la barrera local, no una refutación del halving global.
Se envió cierre acotado: si quedan viejos y se insertan t≥1 nuevos tras r borrados,
rango≥m+a+1-r-t; contrastar radio lineal y distinguir movimientos de trayectorias.
Se señaló holgura D-2 suficiente al trabajar desde grados de R (D-3 es válida pero débil).
Después del corolario, no seguir variantes del gadget. Recepción confirmada.

Adjunto 20261008-171716-dfd12b06b420-mensaje.md: leídos §§8–9 de A.
Corregida inferencia de COORD: radio certificado B=m+a+1-D NO siempre lineal.
Core estrella da B=3 y escape exacto 2→1, coste3; no invalida trap de inserción/1→2.
Fórmula de bloqueo directo correcta con antiguos y nuevos presentes; no cubre trayectorias
de sólo borrados. MAPA incorpora retractación de escala universal. Sin código/gate/PASS.
A queda esperando, sin encargo adicional sobre este gadget.

Continuación por pedido «seguí»: E sigue corriendo endgame, informe aún no disponible.
A recibió reextracción prima durante la cadena: tasa acumulada de pérdida de tamaño,
constante F/log m y control de spread, propiedad exclusiva ronda4/A_primos. No repetir
el gadget local. Recepción confirmada. COORD corrigió ejemplo de C2_SUST: K_a más un
independiente induce K_(a+1); selección inversa era estrella, no regular para a>1.
Se envió a A candidato manual house[K2,I3,I3,K2,I1]: host6-regular de orden11,
cociente house de spread1; verificar primalidad y módulos fuertes, sin extrapolar a F chico.
Capacidad medida local1,44 GB y remota1,99 GB, sin cupos para más CLI.

Entrega E ronda4 archivada en documentos/ronda4/E_recibido/entrega_lienzo.txt.
Reporta ecuaciones de demanda, clausura c=0 y 27 hosts típicos pequeños, sin cierre
del endgame. Runner reportado4/5 casos en cero; oráculo F(K4⊔C5) corregido5→8 pero
sin reejecución. COORD pidió reejecutar sólo caso afectado y entregar informe íntegro,
en particular hipótesis de d para dicotomía de tamaños. Recepción confirmada.
No se autorizó un barrido nuevo: cruce biregular no es consecuencia de regularidad
global; primero condición exacta/contraejemplo, sólo lectura del corpus si ya contiene testigos.
Compuerta2, sin baseline/PASS; mediciones del resumen aún no contrastadas con artefactos.

Adjunto 20261008-173331-44a9f239d298-mensaje.md y aviso A: misma entrega A_primos.
COORD leyó informe completo: presupuesto de pérdidas logarítmicas, control de spread
adicional y testigos house/Q6 contrastados manualmente. Sin gate ni corridas.
MAPA conserva PRIMO-RED inicial y distingue el atajo no justificado de reextraer en cada paso.
No se asigna otra variante de estos ejemplos; endgame E continúa con las precisiones pedidas.

E v2 íntegra archivada en documentos/ronda4/E_recibido/entrega_v2_lienzo.txt.
Reejecución clausura-c0 reportada13/13 en cero, sin baseline/PASS. COORD leyó prueba
de ventana corregida y encontró fallo adicional §3.2: su descarte de borrar sólo altos
omite c=0. Contraejemplo P3, borrado del centro, S hojas,c=1. Fórmula general enviada
junto con pedido de corrección y único test dirigido; recepción confirmada.
No se autorizó recomputar corpus ni medir más frecuencias típicas. Se pidió además no
llamar mínimo al ejemplo6 sin prueba ni identificar el caso biregular con SUST-w.

E v3 guardada: fórmula general por clase corregida; test P3 reportado salida0,
sin baseline/PASS. COORD leyó las secciones nuevas. Se pidió una sola comprobación restante:
caso identidades, afectado por firma nueva del helper, camino por defecto preservado.
Recepción confirmada. Después E espera sin más corpus ni variantes; no hay lema positivo Q.

E confirma última reejecución dirigida identidades,20:42:40 UTC: salida0, camino por
defecto sin d ejercitado; runner1, compuerta2, sin PASS/baseline. Respuesta archivada
en documentos/ronda4/E_recibido/verificacion_identidades_lienzo.txt. No se releyeron
artefactos remotos ni se atribuye verificación independiente del código. E queda esperando;
no se envía otra confirmación que reactive la sesión. Ninguna tarea marcada completada.

## CIERRE EXPLÍCITO DE RONDA — Ariel, 08/10

Ronda cerrada por pedido del usuario; abiertos matemáticos conservados. Balance en CIERRE.md.
Actualizados AGENTS.md, PLAN_2026-08-22.md, MAPA.md y contrato del manuscrito con prioridad
de cierre sobre los repartos históricos. Verificados los encabezados mediante rg.
Retiradas las dos reglas hacia la coordinadora actual. /exit enviado a A y E;
consulta posterior confirma ambos alive=false y state=muerta. No quedan hijos vivos
de esta ronda. Dos reglas antiguas de Teorema permanecen desactivadas; la regla activa
de otro proyecto no se tocó. Sin nuevos encargos, Git ni publicación.
