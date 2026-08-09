# Plan de ideas — 2026-08-08 (post-envío del paper)

**Contexto**: paper `√(2e)` enviado a arXiv (prioridad asegurada sobre la v2 de DM = 2.424);
la cadena (RAM) medida de punta a punta con un solo frente teórico (Caso B); `(BOOT′)`
recalibrada a **`F ≥ 2.34√m`** con umbral empírico en `m ≈ 34`. **Sin VM**; la máquina local
ocupada con la regeneración + repesca. ⟹ Este plan es **teoría primero**, con el cómputo
local diferido marcado. Actualiza (no reemplaza) `plan_iteraciones_2026-08-07.md`: las
iteraciones I1–I5 de aquel están hechas; esto es la tanda siguiente.

Etiquetas de costo: **[T]** teoría pura, ya · **[CL]** cómputo local barato, diferido ·
**[VM]** necesita VM (no ahora). Cada idea lleva **criterio de corte prefijado**.

---

## ► Estado de las ideas — actualizado 2026-08-08 (noche)

```
N1  (A_ε explícita)                HECHA     probada: A_ε = √(2e/ε) (N1_ventana_angosta);
                                             alimenta la Ruta B de la consolidación
N2  (teorema condicional H-typ)    HECHA     formalizada 2026-08-08 noche: Teorema N2
                                             (motor) + corolarios N2.1/N2.2; el corte
                                             (¿≡ BOOT′?) NO se dispara
                                             (N2_teorema_condicional_2026-08-08.md)
N3  (construcciones no-graphon)    EN PIE    [CL] cola de cómputo, tras N10
N4  (evicción + Lema E)            HECHA     N4_eviccion_autocota; el Lema E además
                                             RE-DERIVADO EN FRÍO ✓ (R2_S2_refutacion §1)
N5  (casi-módulo ⟹ blow-ups)       RESERVA   N4 supersedió al Caso B como obstáculo
N6  (recursión por potencial)      RESERVA   ídem N5
N7  (modular ⟹ no-degeneración)    ABSORBIDA vive dentro de R2 como motor Gauss-rango;
                                             tras la refutación de S2 es LA ruta única
                                             de la pieza central (ver abajo)
N8  (EQ por emparejamiento)        RESERVA   sin cambios
N9  (T2 pelado dirigido)           BAJADA    2026-08-08 noche: B(G) medido — los hosts
                                             duros son codegree-balanceados al decimal ⟹
                                             no hay sesgo que explotar ahí; N9 queda como
                                             control de la rama "contraer" solamente
                                             (T2_B_codeg_2026-08-08.md)
N10 (minar certificados duales)    EN PIE    [CL] primera de la cola; la repesca está
                                             terminando (2026-08-08 ~18:30)
```

**Lo que cambió esta noche (línea R2 / M2-min)**: la re-derivación en frío prescrita
refutó el **Lema S2** con certificado (`C₅/y=4`; `R2_S2_refutacion_2026-08-08.md`) — toda
cota "producto de sesgos por paso" es falsa. En la misma pasada quedó **probado el átomo
`w = 1`** (Lema W1, Krawtchouk + Cauchy, `R2_w1_slice_2026-08-08.md`, verificado 0/560).
Neto: el objetivo de R2 sigue vivo (medido), y el cuello de botella único es el **sesgo
cuadrático vía Gauss-rango** — es decir, N7 pasa de "apuesta de la semana" a **el frente
central obligado**. La regla de re-derivación quedó **completada** la misma noche: la
**identidad del flujo también resiste** (exacta, 0 fallas; dos costuras de cuantificadores
para M1, una medida en 5–31 % — `RAM_flujo_rederivacion_2026-08-08.md`).

---

## A. `(BOOT′)` — prioridad 1 (el blanco con margen medido)

### N1. `A_ε` explícita: re-optimizar el funcional del paper bajo ventana angosta **[T]** ★★★

El paper tiene el funcional exacto de la familia por tipos y su óptimo `√(2e)` (curvatura
local + determinante). Re-derivarlo **bajo la restricción** razón de grados `≤ 1+ε` (tipos
soportados en una ventana que fuerce `Δ/δ ≤ 1+ε`). Salida: `A_ε` explícita con
`A_ε > √(2e)` — el costo exacto de la ventana para la familia **óptima**, no para la de DM
(el `A(r)` viejo era del funcional de DM). Esto **prueba (H_α) dentro de la familia por
tipos** con `α(ε) = A_ε/√(2e)` explícito.

- Por qué puede funcionar: el optimizador de `√(2e)` tiene una razón de grados `r* > 1`
  (calcularla — análogo del `r(α) = 1.894` de DM); si `r* > 1` estricto, la ventana angosta
  es suboptimal con costo cuantificable.
- **Corte**: si `A_ε → √(2e)` cuando `ε → 0` (la familia no siente la ventana), la idea
  muere y con ella la esperanza de ganar `α` por esta vía dentro de los tipos.

### N2. El teorema condicional: "tipos extremales en la clase angosta ⟹ #82" **[T]** ★★★

Con N1 en mano, formalizar: **(H-typ)** si todo grafo `(1+ε)`-casi-regular `H` cumple
`F(H) ≥ (1−o(1))·min{F sobre modelos por tipos de ventana `≤ 1+ε`}`, entonces
`F(H) ≥ (A_ε−o(1))√m ≥ α·f(m)` con `α > 1` y el bootstrap dispara: `f(n) ≥ n^δ`, **#82**.
Es el paralelo exacto del Corolario C: pone TODA la dificultad restante en una sola
hipótesis de extremalidad limpia y nombrable ("los tipos también son extremales en la
ventana angosta").

- Valor: aunque (H-typ) sea del peso de #82, su **forma** es finitaria y comparativa — el
  mismo movimiento que convirtió la ruta del bootstrap en (BOOT′). Publicable como programa.
- **Corte**: si al escribirlo (H-typ) resulta lógicamente equivalente a (BOOT′) sin ángulo
  nuevo (sin la palanca de N1), registrar la equivalencia y no venderlo como avance.

### N3. Construcciones NO-por-tipos: atacar `√(2e)` desde arriba **[T ahora, CL después]** ★★

El Corolario C dice que cualquier mejora de la cota superior — y todo contraejemplo a EFS —
vive **fuera** de los graphon. Nadie está buscando ahí todavía; nosotros tenemos el mapa.
Candidatas con la "menor cirugía" posible sobre los tipos:
1. **XOR de dos modelos por tipos** independientes (no es graphon: la operación no es
   monótona en densidades);
2. **tipos con geometría**: tipos sobre un círculo con correlación local (graphon + métrica);
3. **tipos + perturbación firmada de rango bajo** (sale del cono de los graphon).

Diseño teórico ya; medición local (annealing con F exacto, `m ≤ 36`) cuando se libere la
máquina. **Corte prefijado**: si el mínimo de la familia nueva no baja del de los tipos en
`m = 28…36` (bandas solapadas, mismo presupuesto de búsqueda en ambos lados), cerrarla.

---

## B. Caso B de (RAM) — el único frente teórico de la clausura

### N4. La deficiencia viaja con el cupo, no con el vértice (evicción) **[T]** ★★★

En el b-matching pedimos dirección por vértice (`N(w) ∩ cerca(a)` grande para subir el grado
de `w`). Pero el steering puede **echar a `w`**: el swap con `u = w` elimina la restricción
de `w` y el recién llegado hereda `deg_S(w) ± 1` en un vértice **fresco** con pool de
testigos nuevo. La realización de `Δ` no necesita direcciones por vértice fijo — necesita
suministro global de movimientos sobre un conjunto de cupos **dinámico**.

- **Pista empírica ya en mano**: el greedy de `medir_steering.py` elige `u` libremente
  (evicción implícita) y cierra 99–100 % — puede ser exactamente por esto que la dinámica
  real no sufre la obstrucción `γ₀ + η > 1`.
- Si funciona: mata la tensión de parámetros del Caso A/B (la que fija `γ₀ > 1−η`) y el
  Caso B se achica o desaparece.
- **Corte**: escribir el lema de realización con evicciones (Gale–Ryser dinámico); si la
  cuenta reintroduce la misma intersección `γ + η > 1` en otro lugar, cerrar y documentar.

### N5. Rama concentrada = casi-módulo ⟹ enchufar la maquinaria de blow-ups **[T]** ★★

Si los desacuerdos del conglomerado `W` se concentran en `W×W`, las filas son casi idénticas
**fuera** de `W`: `W` es un casi-módulo, y un host con módulo grande es un casi-blow-up —
y la densidad modular de blow-ups está **probada** en este proyecto (⟹ los duros son
twin-free). Cuantificar la interpolación con el parámetro `κ` (concentración, ya lo calcula
`medir_clausura.py`): `κ` bajo ⟹ rama spread (steering restringido); `κ` alto ⟹ casi-módulo
⟹ blow-up ⟹ A1/twins. **El trabajo es el `κ` intermedio.**

- **Corte**: si queda una ventana de `κ` no cubierta por ninguna rama, medir dónde viven los
  minimizadores reales en `κ` **[CL]** y decidir si el hueco es real o vacío en la práctica.

### N6. Profundidad de recursión por potencial (y el círculo virtuoso del blow-up) **[T]** ★

La rama módulo recursa (`F(G) ≥ F(G[W])`, pérdida aditiva `c·log₂(1/μ)` por nivel). Buscar
un invariante que baje geométricamente por nivel (diámetro de Hamming efectivo, energía de
codegrees) y acote la recursión a `O(1)` / `O(log log)`. Observación prometedora: **la
recursión infinita de módulos anidados es exactamente un blow-up iterado, y los blow-ups
iterados tienen `F` lineal por el Lema A1** — o sea que recursar para siempre fuerza la
estructura que A1 mata. Esbozar ese argumento de dicotomía dinámico.

- **Corte**: intentar el contraejemplo a mano (cadena de casi-módulos anidados que evada A1
  en cada nivel); si se construye, la recursión necesita otra cota y la idea baja a ★.

---

## C. T1 / (EQ) / T2 — #82 propiamente dicho

### N7. La ruta modular muerta como lema de no-degeneración para T1 **[T]** ★★★

Lo que le falta a T1 es (b): no-degeneración de retículo más allá de la paridad. Una
degeneración es una relación modular robusta `Σ a_v·deg_S(v) ≡ c (mod q)` sobre muchos `S` —
**exactamente el objeto `M_q` del proyecto**. La maquinaria del cruce (identidad
`F = M_{q*}`, Fourier sobre `Z_q`, el catálogo negativo: mod 4 no restringe, L1 vacío)
existe y está calibrada. El programa: degeneración mod `q ≥ 3` ⟹ estructura de coset en las
filas ⟹ inducido homogéneo grande ⟹ `hom ≫ log m` ⟹ contradicción con C-Ramsey. La ruta
que murió como camino a #82 renace como **el lema técnico que T1 necesita** — con activos
propios que KSSS no tiene.

- **Corte**: si la implicación "degeneración ⟹ coset" exige coeficientes `a_v` acotados y
  el retículo real los tiene grandes, el transporte falla; documentar el contraejemplo.

### N8. (EQ): cancelación por emparejamiento en la primera ronda **[T]** ★★

(EQ) muere por la gran desviación de la ronda 2 (`e^{−Θ(y²/t)}` contra entropía `t·log m`).
Idea: que la ronda 1 no deje fluctuación que absorber — **emparejar columnas
complementarias**: elegir los `y` vértices en pares `(v, v′)` con `ξ_v + ξ_{v′} ≈ 0` (las
fluctuaciones se cancelan por pares; costo entrópico `O(log)` por par, no gran desviación).
El emparejamiento es otra vez un **b-matching** — la herramienta nueva del proyecto aplicada
al punto exacto donde (EQ) resistió. Después la ronda 2 sólo ajusta `O(√y)` residual.

- **Corte**: si existir suficientes pares complementarios exige codegrees atípicos con la
  misma cuenta imposible del acceso 1 (`η ≳ k/t`), cerrar — sería el cuarto acceso cerrado
  por la misma razón, y eso también es información.

### N9. T2 por pelado dirigido (b-matching inverso a escala del host) **[T, CL después]** ★★

T2 pide contracción de spread con pendiente `p > 1`; random da `p = 1` clavado y lo medido
llega a 5.2 — el margen existe, falta el mecanismo demostrable. Idea: **pelado con
dirección**: en cada paso elegir qué vértice sacar mirando el grafo de disponibilidad del
host (qué cupo libera más contracción de spread), como b-matching inverso. Es el dual del
steering: allá movíamos grados hacia la constante; acá podamos hacia la banda.

- **Corte**: si el pelado dirigido no supera `p = 1 + ε` medido en `m ≤ 48` **[CL]** contra
  el pelado por cores (0.749), cerrar. El criterio numérico se fija antes de la medición.

### N10. Minar los certificados duales (Rama 7 — pendiente desde hace 3 días) **[CL]** ★★

Los refutadores certificados (`m=32`: `F ≤ 15 < 16`; `m=36`: `F ≤ 17 < 18`) llevan
certificados de infactibilidad que **nunca se leyeron**: extraer con `computeIIS` (Gurobi,
instancias chicas, local) qué restricciones ligan — por qué no existe un 16-regular-inducido.
Es la ruta empírica a construcciones (el lado de la cota superior, donde el progreso es
posible) y la primera tarea natural cuando la máquina se libere.

- **Corte**: 3 refutadores sin patrón legible ⟹ cerrar la rama de nuevo, esta vez con datos.

---

## Orden de trabajo propuesto (sin VM, máquina ocupada)

1. **N1** (`A_ε`) — hoy/mañana: es lápiz y papel sobre maquinaria propia, y alimenta N2.
2. **N4** (evicción) — en paralelo: corto, y puede desarmar el Caso B entero.
3. **N7** (modular → no-degeneración) — la apuesta grande de la semana.
4. **N2** (condicional) — cuando N1 dé número.
5. N5/N6 — si N4 no desarma el Caso B.
6. N10 → N3 → N9 **[CL]** — cola de cómputo local para cuando termine la repesca.
7. N8 — reserva: el ataque nuevo a (EQ) si N7 abre la puerta de T1.

**Regla de siempre**: una a la vez, criterio de corte antes de medir, y los negativos se
documentan con razón.
