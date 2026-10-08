# Cierre de ronda — 08/10/2026

Estado: ronda cerrada por pedido explícito de Ariel. Se cierra la actividad, no los abiertos matemáticos.
Coordinación: Codex. Participación efectiva: Sol A local y Claude Fable E remoto; D Sol remoto
se cerró por herramientas bloqueadas. No se alcanzaron los cinco hijos simultáneos pedidos.

## Avance que queda

- Familia H=Q4[R_r[G]], k=4^r−1≥15, n=|G|≥4k²: el halving entero óptimo, admitiendo
  cualquier selección, tiene retención que converge uniformemente a 7/12 al crecer k.
  Inferior: 7/12−1/k−sqrt(ln(16k³)/(8k³))/3−5/(24k³).
  Superior: 7/12+7(sqrt(k+1)+2)/(18k).
  Fable escribió construcción y certificados; COORD propuso el escalado por promedios;
  Sol revisó independientemente 94 certificados racionales, cobertura de 255 soportes
  por cruce y las pruebas E2'/E6/E7, sin bloqueantes matemáticos encontrados.
  Es revisión independiente de un agente, no gate multiagente ni afirmación de novedad bibliográfica.
  Fuentes locales: E/entrega_v2_lienzo.txt, entrega_v3_lienzo.txt, entrega_v4_lienzo.txt,
  correcciones_confirmadas_lienzo.txt y documentos/ronda3/A_gate/INFORME.md.
- Reparación modular A: cola uniforme J_s(δ)≤δ H_s con H_s→0, y corrección −ln4.
  Prueba escrita sin revisión independiente de esa reparación. PRIMO-RED de F2 conserva
  su revisión cruzada anterior; no depende de la mejora candidata.
- El filtro Q_t[G] limita el margen LP uniforme: una tasa con Lε_L no acotado ya
  implicaría #82. No se traslada esa barrera al halving entero.
- Estabilidad local no certifica retención: (J∨J)⊔kJ admite un estable de tamaño
  2/(k+2) frente a un testigo válido de k/(k+2). El radio de escape NO es siempre
  lineal: core estrella permite un movimiento 2→1 de coste3.
- Reextraer primos en cada paso exige pagar pérdidas logarítmicas acumuladas y controlar
  el spread, que puede aumentar al pasar al cociente fuerte primo. No invalida la
  extracción inicial ni descarta una selección de cocientes con garantías adicionales.

## Endgame y correcciones

No se obtuvo un lema positivo para spread1. Las ecuaciones de demanda son exactas,
pero no garantizan disponibilidad. La ventana de tamaños tiene hipótesis explícitas;
«borrar sólo altos evita N(L)» vale sólo con c=0. P3 refuta el descarte general.
Regularidad global no exige cruce biregular: los grados internos y cruzados pueden compensarse.
Las 27 muestras pequeñas son testimonios finitos, no evidencia asintótica adversarial.
Se corrigieron además el ejemplo K_a∨I_a de C2_SUST y las inferencias excesivas sobre
pendientes y monotonía entre muestras en gamma_spread1_2026-08-22.md.

## Evidencia y límites

La revisión A_gate tiene instrumento propio con controles negativos; su runner tuvo cero
casos y no aporta cobertura. Fable reportó pruebas dirigidas corregidas, incluida identidades
tras cambiar su firma. Se archivaron respuestas, no se inspeccionaron aquí todos los archivos
de código remotos. Sin PASS, baseline aprobado, aceptación de oráculos ni gate multiagente.
No hubo Git add/commit/push de COORD en esta ronda ni publicación. No se elevan etiquetas.
Los archivos remotos de Fable siguen en D:/apps/Teorema/documentos y codigo/ronda3/E,
y ronda4/E; las entregas textuales recibidas están archivadas localmente.

## Para la próxima ronda

1. Elegir un mecanismo positivo concreto para disponibilidad bajo F chico o endgame;
   no prolongar muestreos típicos, tautologías de demandas ni variantes del mismo gadget.
2. Si se usa reducción a primos, separar extracción inicial de reextracción iterada y
   explicitar pérdidas, constantes de clase, umbrales y control de spread.
3. Antes de publicar o subir etiquetas, aplicar el gate requerido y comprobar fuentes
   y artefactos completos. El 7/12 es sobre esta familia, no una solución de #82.

Estado operativo final de procesos y reglas: RONDA.md. No hay nueva ronda autorizada por este cierre.
