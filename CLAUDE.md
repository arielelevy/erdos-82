# CLAUDE.md — Erdős #82 (operativo)

> Este archivo se lee en **cada** request: mantenerlo corto. Todo el detalle vive en documentos
> que se leen **sólo cuando hacen falta**:
> - **`MAPA.md` ← LEER SIEMPRE AL EMPEZAR.** Mapa de decisión vigente: logrado, vigente, cerrado,
>   retomable, futuro. No es histórico.
> - **Plan y estado detallado**: `README.md` §15
> - Techo de la ruta, `ρ(n)`: `documentos/reformulacion_rho_2026-08-04.md`
> - Entregable formal (EN): `documentos/writeup_crossover_attack_EN.md`
> - Desarrollo del ataque (ES): `documentos/idea_crossover_modular.md`
> - Las 13 herramientas descartadas: `documentos/nota_structural_intractability_draft_v0.md`
> - **Histórico completo hasta 2026-08-01**: `historia/estado_2026-08-01_completo.md`
>
> Repo: https://github.com/arielelevy/erdos-82 (privado).

## El problema

**Erdős #82** (Erdős–Fajtlowicz–Staton, ~1980). `F(G) = max{|U| : G[U] regular}` (inducido),
`f(n) = min{F(G) : |V|=n}`. Probar `f(n)/log n → ∞`. Abierto ~70 años; la cota inferior sigue
siendo la trivial de Ramsey `f ≥ ½log₂n`. Es **#82**, no #81.

Idioma de trabajo: español, términos técnicos en inglés cuando corresponda.

## ▶ Retomar acá — 2026-08-07

**El proyecto tiene un paper propio, sin huecos de arquitectura**:
`f_graphon(n) = (√(2e)+o(1))·√n` (Teorema A superior, mejora 45% sobre el 4.257 de
Dyson–McKay abril 2026; Teorema B inferior que empareja ⟹ **la constante `√(2e)` es
óptima para toda la familia por tipos**). Todo en
`documentos/paper_type_based_formal_EN.md`. Falta **sólo escribirlo en LaTeX**.

**El camino a #82**: `T1 + T2 = #82`, con la dicotomía RLCD de Kwan–Sah–Sauermann–Sawhney
(Erdős–McKay, Forum Math Pi 2023) como tecnología existente —
`documentos/programa_T1_T2_2026-08-07.md`.

**★ T1 quedó REDUCIDO a un enunciado nombrable** (`documentos/T1_dicotomia_gemelos_2026-08-07.md`,
MAPA §4octies). El conteo de conjuntos regulares lo gobierna el **determinante de codegrees**:

```
log N_y ≈ log C(m,y) − (y−1)/2·log(2π(σ²−ρ)) − ½·log y + [y par]·log 2
```

con `σ² = Var(deg_S(v))`, `ρ = Cov ≈ q(1−q)·codeg(u,v)`. Contra conteo **exhaustivo**: sd del
desvío `0.510 → 0.388 → 0.160` y **desaparece la deriva**. Paridad demostrada, no ajustada
(`Σ deg_S(v) = 2e(G[S])` par ⟹ subretículo de índice 2; razón par/impar = 2, medida `1.043 log 2`).
Como `σ² ≤ y/4` siempre, la varianza efectiva es `O(y)` **automáticamente**, así que:

> **T1 ⟸ no-degeneración de retículo más allá de la paridad** = un enunciado **inverso de
> Littlewood–Offord / RLCD**. La dicotomía correcta es **aritmética**, no métrica.

Probados en el camino: **Lema A1** (gemelos exactos de tamaño `τ` ⟹ `F ≥ τ`) y **Lema A2**
(`τ` vértices `s`-cercanos en Hamming ⟹ `F ≥ (τ−1)/(2(s+1))`).
⚠ Cerradas con razón: la dicotomía **métrica** para T1 (tensión de parámetros: Caso A pide `s`
constante, Caso B pide `s ≈ d`) y la ruta **algorítmica** (los testigos son **genéricos**:
`d_reg ≈ d·|S|/m`, `dist(S)/dist(host) = 1.015`). Esto además **desactiva la interpretación del
`0.5`** heredada de la familia H: `d_reg/d_host = |S|/m ≈ 1.4·m^{−1/3} → 0`, no es constante.

**Publicado**: comentario en erdosproblems.com/82 (extensor rápido + censo de 10.000
grafos + gist), respondiendo el pedido público de McKay.

⚠ **Toda la familia H está cerrada** ((H), (H′) refutadas; (H″) falsa a escala; (H‴)
vacua). No reabrir: la razón es estructural (exactos contraen pero chocan con paridad;
con ventana no contraen).

**`m=64` CERRADO: `(BOOT′)` sobrevive.** El régimen denso a `m=64` (VM `erdos2`, CP-SAT,
2,5 h por punto) da `F ≥ 20`, no el 16 viejo:

| `d` | `F` (3 semillas c/u) | `F/m^{2/3}` |
|---|---|---|
| 15 (ralo) | 26, 27, 28 | 1.625–1.750 |
| 28 | 22, 22, 23 | 1.375–1.438 |
| 29 | 20, 22, 23 | 1.250–1.438 |
| 30 | 20, 21, 22 | 1.250–1.375 |

Mínimo sobre `d` (la regla del proyecto): **1.250**, no 1.00. El 16 era artefacto de búsqueda
saturada, tal como se sospechaba. Y son todos `cert=False`, o sea **cotas inferiores**: los puntos
chicos de la serie sí estaban certificados, así que comparar certificado contra cota inferior
**subestima** `m=64` — el 1.250 es un piso. Serie final **1.25–1.53** de `m=20` a `m=64`: plana con
deriva leve, no decayendo a 1.00. Repesca opcional: certificar el ≥20 con `--ilp-time 600+`.

⚠ No relanzar `spread1_scaling --ns 96,128`. Más cotas inferiores **débiles** a `m` grande no
resuelven nada y exagerarían el decaimiento por artefacto — que es justo el error que este
experimento acaba de corregir.

## ▶ Estado anterior

**`m=48`: el decaimiento quedó REFUTADO con datos duros.** Mínimo denso ≥ 22 (CP-SAT en la
VM: `d=20 → F ≥ 22`, `d=11 → 23 exacto`; era vieja: 16). Serie en `[1.67, 1.74]·m^{2/3}`,
**arriba** de la banda 1.36–1.53: `(BOOT′)` vive con margen. La VM se paró a pedido tras
el primer denso (deallocated, datos en blob `erdosres5121/resultados`).

Constante de DM: planicie **A ≈ 3.96** (`α ∈ {0.08, 0.15}`; 0.191 → 4.006); refinamiento
`α = 0.10–0.13` corriendo local. Objetivo analítico anotado: `c* ≥ c₂(1+δ)` para asegurar
"estricta". Detalle completo de la sesión: **MAPA §4septies**.

Pendientes calientes: ~~(a) veredicto de la serie~~ **resuelto** (arriba, `(BOOT′)` sobrevive);
(b) constante de DM — peor-μ refinando en `α ∈ {0.08–0.13}`, teorema a un lema de distancia
(`nota_DM_constante_lema22`); (c) el lema (H″) — borrador con arquitectura en
`documentos/lema_medio_nucleo_borrador_2026-08-06.md`.
⚠ (H′) con piso clavado quedó REFUTADA (certificado); el enunciado vigente es **(H″)**:
`|(Az)_v| ≤ 1` en el lado + (discrepancia unilateral ≤ 1).

## Lo más nuevo (2026-08-06, resumen; detalle en MAPA §4septies)

- **(H″)**: β = 1/2 es punto crítico medido en todas las familias; estante de defecto 0 en
  `m/2 ± 2`; distancia de edición ≈ 1 por defecto; mecanismo unilateral puro.
- **Escalera de ventanas**: target con ≥ 2 valores ⟹ tamaño lineal (0.57m certificado en
  `G(44,1/4)` con ventana 1); ventana 0 colapsa. Toda la dureza de #82 = el último escalón.
- **Constante de DM ≈ 3.96** (vs 4.257), numérico, uniforme sobre H vía LP de transporte —
  sin estratificación. Falta certificar el peor perfil para teorema.
- **CP-SAT validado 10/10**: 2.5×–300× vs Gurobi. VM Azure 16 cores ~24× la local.
- Cerradas por medición: Rama 9b (simplex recortado) y 9c (flujo espectral).
- **arXiv:2604.23882** replica el marco modular sin citar el foro: verificar fechas.

## Lo anterior (2026-08-05)

- **La regularidad es UNA ecuación**: `G[S]` regular ⟺ `|S|·Σdeg_S² = (Σdeg_S)²`, o sea Cauchy–Schwarz
  apretado. Luego `F(G)` = mayor submatriz principal de `A` con el vector de unos como autovector.
  Verificado: 53.580 subconjuntos, 0 fallas, 180/180 grafos.
- **Barrera de formas** (teorema, primer momento): todo certificado de forma prescripta está capado en
  `O(log n)`. Dicotomía exacta: `2^{-Θ(t²)}` → `log n`; `t^{-Θ(t)}` → `n^{2/3}`. Sin intermedios.
- **El patrón de la obstrucción**: círculo, Chevalley–Warning y Fourier mod 4 se detienen todas en el
  factor autorreferencial `x_v`. Por eso el análogo **no inducido** sí es teorema (Alon–Friedland–Kalai).
- **Rama 9 (Motzkin–Straus)**: la condición KKT sobre el soporte **es** la regularidad inducida, y es el
  único mecanismo que evade la barrera de formas. Toda la dificultad queda en **redondear** un
  autovector local no negativo a uno 0/1.
- **`F/m^{2/3}` plano en 1.36–1.53** en spread 1 (`m = 20…48`, mínimo sobre `d`; con `m=64`
  la banda completa es **1.25–1.53**), o sea
  `F ≈ 1.4·m^{2/3}`. ⚠ `F/√m` **no informa**: a `m ≤ 113` el objetivo `4.26√m` excede `0.4m`.
  Y siempre tomar el **mínimo sobre `d`**: una muestra favorable daba 3.03 y el régimen denso 2.60.
- Refutados con certificado: `F ≥ ⌊m/2⌋` para spread 1 (m=32 y 36) y `(H)`.

## Estado en diez líneas

1. **Valores chicos**: Dyson–McKay (arXiv:2604.08215v2) dan `f(16)=4`, `f(17..20)=5`,
   `5 ≤ f(n) ≤ 6` para `21 ≤ n ≤ 29`, y `f(n) ≤ √(163n/9) = 4.26√n`. **Nunca** inferir `f(n)`
   exacto desde un `F(G)`: un `F(G)` chico es sólo testigo de cota superior.
2. **`F = M_{q*}` es una identidad** (verificada, 34.584 grafos): el mayor regular es q-modular
   para todo `q`, luego `M_q ≥ F` y el tope de la escalera *es* el teorema.
3. La ruta del cruce necesita **dos** piezas: acotar el gap `C*`, y densidad modular en **forma
   de cociente** (`M_{2q} ≥ M_q/C`). La forma **absoluta** da `O(1)` y no sirve.
4. **Techo de la ruta = `ρ(n)` = costo de la restricción aritmética** (README §15.2). Medido
   riguroso: `ρ(20) ≤ 1.40`, `ρ(26) ≤ 1.60`, contra `log₂n` de 4.3 y 4.7. Si `ρ` queda acotado,
   la ruta es un **retroceso neto** y hay que abandonarla.
5. Las cotas de `C*` de julio (2.24–3.64) están **saturadas en el piso de Ramsey**: `F = max(ω,α)`
   en 21 de 22 testigos. No informan sobre crecimiento.
6. El enemigo tiene que ser un **grafo de Ramsey**: todo clique y todo independiente ya es
   regular. #82 ⟸ "todo grafo C-Ramsey tiene un inducido regular de tamaño `ω(log n)`".
7. **Inventario de ramas: 7 abiertas, 11 cerradas**, con calidad, en `MAPA.md` §5; detalle de cada
   una en §4sexies. Sólo dos abiertas valen inversión: `(BOOT′)` y el redondeo de la Rama 9.
   Las cerradas **no se reabren**.

## Reglas de trabajo

**Matemática**
- **Rigor antes que envión.** Toda idea se testea con código antes de creerla.
- Etiquetar todo: **Probado / Reducción / Abierto / Condicional**. No mezclar.
- **Dirección del solver**: un ILP con timeout entrega una cota, nunca optimalidad. Para
  **maximizar** `F` un testigo alcanza; para **minimizar** `F` hace falta infactibilidad
  certificada, y un timeout debe **descartar** el candidato. Es el fallo que produjo
  `min_M4 = 0` en n=28 (`min_m4_n28.json`: descartarlo).
- Verificar a mano la propiedad del conjunto que devuelve el solver, siempre.
- Si algo se va a mandar bajo mi nombre (mail, post, paper), resumen antes. El comentario en
  erdosproblems.com/forum/thread/82 ya está posteado.

**Cómo trabajamos**
- **Una decisión a la vez.** Si pido "atacá A, B y C en paralelo", parar y proponer una bien.
- **Nunca usar la palabra "honesto"/"honestidad"** ni variantes. **Preferí ser intrépido**:
  ideas audaces, atacar de frente, arriesgar. La precisión se muestra testeando.
- No mencionar errores ya arreglados como advertencias; arreglar y seguir.
- **Nunca correr un solver o experimento largo en una llamada interactiva.** Siempre en segundo
  plano, con logs, guardado incremental y PID verificado vivo.
- **No commitear/pushear en cada cambio.** Commit cuando yo lo pida o al cerrar algo importante.
- Al publicar: declaración explícita de uso de IA en agradecimientos (estilo Alexeev–Mixon 2025).

## Infraestructura — trampas ya pagadas

- El proceso de Python acá se llama **`python3.13`**, no `python`: `Get-Process python` da 0 y
  parece que todo murió.
- Para procesos que **sobrevivan** a la shell: `Invoke-CimMethod -ClassName Win32_Process
  -MethodName Create` con `cmd /c ... > log 2> err`. `setsid` no existe en Git Bash y `nohup`
  no sobrevive a que la máquina suspenda.
- `rng.integers(0, 1 << C(m,2))` **crashea** en `m ≥ 12` (`high is out of bounds for int64`).
  Usar moneda por par.
- Grafos casi-regulares son el **peor caso** del ILP de `F`. De ahí el rechazo por factibilidad.
- `F` exacto barato: preguntar **"¿existe inducido `d`-regular de tamaño ≥ k?"** (`Σx ≥ k`) en vez
  de maximizar. Testigo ⟹ cota inferior; `Infeasible` ⟹ `F_d < k` probado. `exact_F_fast.py`.
- **HiGHS se queda sin RAM antes que sin tiempo**: `MemoryError: bad allocation` a `m=48` en el
  régimen denso con presupuesto de 4 h. El cuello de la dirección cara es **memoria**, no CPU, y
  paralelizar no lo arregla.
- **Gurobi con restricciones INDICADORAS** (`exact_F_gurobi.py`): `x_v = 1 ⟹ s == d` en vez de
  big-M. No es "otro solver": es otra **formulación**, con relajación mucho más fuerte y árbol más
  chico, que es justo lo que causaba el `MemoryError`. `pip install gurobipy` trae licencia para
  2000 vars / 2000 restr. y nuestro modelo a `m=300` usa 300 y 601: **no hace falta licencia
  académica**. Validado 10/10 contra HiGHS en valor exacto de `F`, **2.3×** más rápido.
- ⚠ **Trampa al validar contra resultados guardados**: `refute_half` recorre las instancias
  ordenadas por `F` y **se detiene en la primera que refuta**, así que su índice no es el 0. Comparar
  siempre **índice por índice contra su JSON**, nunca asumir el veredicto. Asumirlo me produjo una
  "discrepancia" entre Gurobi y HiGHS que no existía.
- **CP-SAT (OR-Tools) es el backend más rápido y está validado 10/10** (`exact_F_cpsat.py`,
  `validar_cpsat.py`): mismo contrato que los otros dos. Benchmark contra Gurobi con 0
  discrepancias: **2.5×** en probar infactibilidad (la dirección cara) y **10–300×** en
  encontrar testigos. Sin límite de licencia y paraleliza solo (`num_workers`). Preferirlo
  para corridas nuevas; Gurobi queda para `computeIIS` (leer núcleos de obstrucción), que
  CP-SAT no tiene.
- El `python3.13` que resuelve `cmd /c` en procesos detached (Invoke-CimMethod) **no es** el
  del PATH de la shell: hay que lanzar con la ruta completa
  `C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe` o falla con
  `No module named numpy`.
- **Nunca editar un script bash mientras bash lo ejecuta** (lee por offset de archivo: al
  despertar ejecuta líneas corridas). Matar y relanzar. Nos pasó con `cola.sh` en la VM.
- **VM Azure `erdos`** (ERDOS_GROUP, F16als_v7, 16 cores): clave en `secretos/erdos_key.pem`
  (gitignored), resultados fluyen a blob `erdosres5121/resultados` (credenciales en
  `secretos/storage.txt`). Prender: `az vm start -g ERDOS_GROUP -n erdos`; se apaga sola al
  final de su cola (identidad administrada + `az vm deallocate`). Setup en `~/erdos` (venv,
  ortools, gurobipy). ~24× la máquina local en instancias duras.
- ⚠ **`erdos2` (80 cores) vive en `ERDOS_WUS2`, NO en `ERDOS_GROUP`**: al moverla a west US 2
  cambió de resource group, y `az vm deallocate -g ERDOS_GROUP -n erdos2` da `ResourceNotFound`
  aunque la VM esté corriendo. Chequear siempre con
  `az vm list -d --query "[].{n:name,g:resourceGroup,estado:powerState}" -o table`.
- **La IP de la VM no está guardada en ningún archivo**: si hace falta, salen de
  `~/.ssh/known_hosts` (la de `erdos2` fue `<IP-RETIRADA>`), o de `az vm list -d`.

## Estructura

```
README.md                ← documentación completa (ES); §15 = plan vigente
CLAUDE.md                ← este archivo (operativo, corto)
documentos/              ← writeup, desarrollo, notas técnicas
historia/                ← estados anteriores, NO se cargan en contexto
codigo/                  ← solver, pipeline, escalera modular, experimentos
codigo/resultados_funsearch/  ← datos (JSON + logs)
MAPA.md                  ← mapa: logrado / vigente / cerrado / retomable / futuro
```
