# FACTORY 11/11/2026 — objetivo, olas y reparto

Procedencia: coordinadora Claude Code (claude-fable-5-2), por pedido de Ariel del 11/11
(«un objetivo propuesto por vos, olas, 5 agentes Claude en paralelo, Julia»).
**Todo lo de este archivo es propuesta y plan: nada tiene gate. #82 sigue abierto.**

> **HISTÓRICO (nota del 13/11).** Este archivo es el plan del 11/11 y se conserva tal cual. No es el
> estado vigente. En particular:
> - **La conjetura EST de §2 ya no es el blanco.** Se reemplazó por **EST_σ**, con la cláusula de
>   spread en el descenso `spr(G) ≤ σ(L)·spr(H)` (§4bis más abajo; enunciado en `C/INFORME.md` §8;
>   EST\* en `B/INFORME.md` §1.4). EST sin cláusula de spread está enterrada como insuficiente para
>   la cadena (`CIERRE.md` §2). Donde §2–§3 dicen «EST», léase el plan original.
> - La frase de §4bis «`Q_t` con cruce cíclico o bent … retiene ½» está precisada en `CIERRE.md`
>   §2: cíclico, ½ exacto medido en `t = 4..12`; bent, condicional.
> - §5 (máquina Azure sin definir) quedó superado: la VM es `erdos3` (`CIERRE.md` §7).
> - Estado vigente: `CIERRE.md` (incluida su §8 con las olas del 13/11) y `documentos/factory_2026-11-13/`.

## 1. De dónde se parte (estado al 10/10)

- Cadena: ¬#82 ⟹ cociente primo `Q` polinomial con F chico (F2, gate cruzado F1) ⟹ **P_L**
  (halving de spread con retención `(1+ε_L)/2`, `L·ε_L` no acotado; `C3_superlog_reduccion.md` §3)
  ⟹ **Q** (endgame spread ≤ 1).
- Consultas 10/10 (sin gate): `H_r(G)=P4[rG,K_r[G],K_r[G],rG]` retiene `≤ ½+1/r` uniforme en `G`
  y `F ≤ 4rF(G)` ⟹ **P_L universal con θ=½ y `limsup L·ε_L=∞` ya implica #82**, sin endgame.
  Abierto: restringido a inducidos de primos, y otras parejas `(ρ_L,θ_L)`.
- CIERRE 08/10, pedido para la ronda siguiente: **un mecanismo positivo concreto**; no más
  muestreos típicos, tautologías de demanda ni variantes del mismo gadget.

## 2. Objetivo propuesto: el POTENCIAL L (estabilidad del halving)

**Observación de partida (cuenta de la coordinadora, sin gate).** Todas las obstrucciones
conocidas al halving (`Q_t[G]`, `H_r(G)`, `Q4[R_r[G]]`) son sustituciones, y una sustitución
**multiplica F**: `H_r(G) ⊇ rG` da `F(H) ≥ r·F(G)`, con `|H| = 4r|G|`. O sea: el host que resiste
el halving a nivel `ε ≈ 1/r` contiene un inducido `G`, de tamaño `|H|/poly(1/ε)`, cuya constante
`λ(G)=F(G)/log|G|` es `≈ λ(H)/r`. Y en el propio `H_r(G)` hay un paso NO-halving excelente:
quedarse con las puntas `rG` da `(ρ,θ)=(¼, s_G/2N)`.

Como `λ ≥ c₀ > 0` siempre (Ramsey), **un descenso que divide λ por una constante sólo puede
ocurrir `O(log L)` veces**, y cada uno cuesta `O(log L)` en `log M`: costo total `O_L(1)`,
invisible para el presupuesto de C3 §1. La barrera del 10/10 ataca el enunciado «un paso
uniforme en todo host», no la cadena con presupuesto acumulado.

**Conjetura EST (blanco de la factory; forma a afinar en la ola 1).** Existen `λ₀>1` y
funciones `ε(L)`, `p(L)` con `L·ε(L)→∞` tales que todo `H` grande con `F(H) ≤ L log|H|` y
`spr(H) > 1` cumple una de dos:
1. **(halving)** hay `S` con `|S| ≥ (1+ε(L))|H|/2` y `spr(H[S]) ≤ spr(H)/2`; o
2. **(descenso)** hay un inducido `G`, `|G| ≥ |H|/p(L)`, con `F(G) ≤ F(H)/λ₀`.

**Meta de la factory, en orden de ambición:**
- (M1, piso) *Teorema de equivalencia gateado*: `#82 ⟺ P_L[θ=½, limsup L·ε_L=∞]`
  (la vuelta es vacía; la ida es el lema de `H_r`). Hoy es derivación sin gate.
- (M2) *Reducción con potencial*: `EST ∧ Q ⟹ #82`, con cuantificadores, escrita y gateada;
  y EST verificada en todas las familias-obstrucción del repo.
- (M3) EST probada en una clase no trivial (cografos / ancho modular acotado / clausura por
  sustitución), o **refutada con testigo** — y entonces queda enterrada con certificado.
- (M4) EST general, o la forma inversa «resistencia al halving a nivel ε ⟹ `F/log m ≫ 1/ε`».

**Criterios de corte, fijados antes de medir.**
- EST se da por **refutada** si aparece una familia (incondicional o bajo ¬#82) con retención
  óptima `≤ ½+O(1/L)`, sin inducido `G` de tamaño `≥ |H|/poly(L)` con `F(G) ≤ F(H)/λ₀`
  para ningún `λ₀>1` fijo. Un solo grafo chico no refuta: hace falta familia y escalado.
- El censo exacto sirve si **separa por estructura**: entre los hosts de retención mínima de cada
  orden, fracción con módulo no trivial o con clases de casi-gemelos, **estratificado por `n`**
  y contra el control (hosts de retención mediana). Si los extremales son primos sin
  casi-gemelos ya a `n ≤ 9`, EST pierde su motivación y se declara.
- Todo adversario recocido lleva control de poder y `F` certificado por decisión (UNSAT).

## 3. Olas

### Ola 1 — filtrar EST antes de invertir (5 agentes, en paralelo, LOCAL)

| Frente | Blanco | Entrega |
|---|---|---|
| **A — Gate** | Gate con instrumento propio del lema `H_r` (casos degenerados: partes vacías, `n` chico, `s_G` par/impar, `r=1,2`) y de los cuantificadores bajo ¬#82. Redactar el teorema de equivalencia M1 | `A/INFORME.md` + instrumento Julia |
| **B — Adversario** | Intentar **matar EST**: filtro de 4 operaciones, sustituciones, `(J∨J)⊔kJ`, cruces de Walsh, perturbaciones que vuelvan primo a `H_r` sin el inducido de descenso. Decir si EST ya equivale a #82 | `B/INFORME.md` |
| **C — Reducción** | Escribir `EST ∧ Q ⟹ #82` con presupuesto acumulado (C3 §1), salida de clase, tolerancias de `λ₀, p(L), ε(L)`; verificar EST en `H_r(G)`, `Q_t[G]`, `Q4[R_r[G]]`, `J⊔(J∨J)` | `C/INFORME.md` |
| **D — Censo exacto** | Julia: halving óptimo exacto `h(H)`, `F(H)`, descomposición modular y casi-gemelos para todos los grafos `n ≤ 8` (y `n=9` si entra en presupuesto); extremales por orden; test del criterio §2 | `D/INFORME.md` + datos |
| **E — Estructura** | Lado positivo: desde la identidad anclada (`2d_{H[S]}(v)=(1+q)d(v)+(Az)_v`) qué fuerza la resistencia al halving; primera versión débil de EST o de la forma inversa (`F ≳ (1/ε)·…`) | `E/INFORME.md` |

### Ola 2 — según lo que quede en pie (con VM si hay cómputo)

- Si EST sobrevive a B y D: probarla en una clase (M3); adversario recocido a `n=16–40`
  minimizando retención con `F` certificado (Julia/CP-SAT en la VM); gate cruzado de C.
- Si EST cae: escribir el testigo como entierro certificado, y pasar el blanco a la forma que
  el testigo deja viva (otras parejas `(ρ,θ)` o la dicotomía directa de C3 §6).

### Ola 3 — gate y cierre

Gate adversarial multiagente (instrumento propio) de lo que suba de etiqueta; actualizar
`MAPA.md` y `AGENTS.md`; `grep` de las afirmaciones retiradas; commit por heredoc y push.

## 4. Reglas de la factory

- Cada frente escribe **sólo** en `documentos/factory_2026-11-11/<X>/` y
  `codigo/factory_2026-11-11/<X>/`. Nadie toca `AGENTS.md`, `MAPA.md` ni hace git.
- Cabecera de procedencia y etiqueta (Probado / Reducción / Abierto / Condicional / Medido)
  en cada informe; **sin gate** se declara sin gate.
- Antes de anunciar algo, `grep` en `documentos/` e `historia/` por el objeto: no re-derivar.
- Cómputo: Julia local sin paquetes, ≤ 4 hilos por frente, corridas largas desacopladas con
  salida incremental y PID registrado en el informe; script copiado a snapshot antes de lanzar.
- Verificar que el objeto medido sea el del enunciado; aparear por semilla; estratificar por `n`.

## 4bis. Resultado de la ola 1 e instrucciones de la ola 2 (11/11, noche)

Objetivo en Factory de Lienzo: `ab6c5cbfba82a725448b33f3` (proyecto `teorema`), con las tres olas.
Informes: `A/`, `B/`, `C/`, `D/`, `E/INFORME.md` de esta carpeta. **Nada tiene gate multiagente.**

**Correcciones a §2 (no se borra el texto original, se lee con esto):**
- «Todas las obstrucciones conocidas son sustituciones» **no vale para el cociente**: `Q_t` con cruce
  cíclico o bent es primo, sin casi-gemelos, y retiene ½ (D, E). Tiene F lineal: no toca EST.
- **EST se reemplaza por EST_σ** (B y C, independientes): la rama de descenso lleva además
  `spr(G) ≤ σ(L)·spr(H)`. Sin esa cláusula un descenso puede reiniciar el spread y el presupuesto
  no cierra salvo `λ₀·a > 1` (Teorema B de C). Con ella: `EST_σ ∧ Q ⟹ #82` con la sola condición
  `sup L·ε(L) = ∞` (Teorema A de C); forma unificada con P_L de pareja variable (Teorema U).
- El paso no-halving de `H_r(G)` es `(ρ,θ) = (½, <1/(2r−1))`, no `ρ = ¼` (A, C).
- Constantes del lema `H_r` mejoradas por A: `|S| ≤ 2N+2n−2`, `F(H_r(G)) = 2rF(G)` (`r ≥ 2`).

**Lectura conjunta:** las familias por sustitución quedan resueltas por descenso o por un paso de
θ libre; son obstrucciones a `θ ∈ [½, θ_max]` (A fuera de encargo y C7 de E, independientes). El
núcleo duro es el **halving en hosts casi-extremales de spread chico**, pegado al endgame Q. En
spread `≫ √(m ln m)` E deja el candidato **A1 (COLAPSO)**: resistencia a nivel ε ⟹ hay `Y` con
`|Y| ≥ (½−Cε)m` y `spr(H[Y]) ≤ Cε·s`, que daría `a_L` constante sin F chico hasta ese spread.

### Ola 2 — cinco frentes

| Frente | Blanco | Entrega |
|---|---|---|
| **A2 — Gate cruzado** | Instrumento propio sobre los teoremas A, U, B de C, el lema `F(Q)F(G) ≤ F(Q[G]) ≤ \|Q\|F(G)` y las constantes nuevas de A | `A2/INFORME.md` |
| **B2 — COLAPSO** | Probar A1 desde T5/C6 de E, o refutarlo con adversario de grafones escalonados con control de poder (`K` hasta 8) | `B2/INFORME.md` |
| **C2 — Barrera en θ** | Unificar y probar completa la barrera `θ ∈ [½, θ_max]` (A + C7), con cómputo; enunciar qué queda exactamente abierto de P_L variable (`θ < ½`, `θ → 1`) y cómo se combina con A1 | `C2/INFORME.md` |
| **D2 — Adversario casi-extremal** | Recocido `n = 16–28` minimizando retención con F certificado por decisión y control de poder; halving óptimo de `R[G]` (`R` regular, `s_G` chico); `F^{≤1}` contra `F` en minimizadores | `D2/INFORME.md` |
| **E2 — Cografos** | Probar E3f: todo cografo con `s ≥ 2` tiene `h ≥ ⌈3m/5⌉` (meta M3 en una clase); si cae, testigo | `E2/INFORME.md` |

**Pendientes que NO se descartan (ola 3 o VM):** T1 `H_r` heterogéneo con anti-multiplicación de F
(B); T3 doble cubierta sobre `H_r` (B); `Q_t` bent a `t = 32` sin decidir por CP-SAT en 240 s (E);
E3b restringida a `s ≥ 2` y E3d (E); que `2N+2n−2` se alcanza (A, medido); recocido a `n = 32–40`.

Trampa de infraestructura (E): la ruta `python3.13.exe` de `AGENTS.md` ya no existe; usar
`C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe` (numpy, scipy, ortools).

## 5. Máquina Azure

Al 11/11 las VMs `erdos` y `erdos2` **no aparecen** en ninguna suscripción accesible
(`Visual Studio Enterprise`, `MPN - Azure PC 6`, `innerbi`); sólo hay `arielvm` (Windows Server,
F16as_v6, desalocada) y una VM de producción ajena al proyecto. La ola 1 corre en local.
Para la ola 2 hace falta que Ariel indique qué máquina usar.
