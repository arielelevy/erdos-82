# Cierre de la factory del 11/11/2026

Procedencia: coordinadora Claude Code (claude-fable-5-2). Frentes: 15 frentes Claude en tres olas
(A–E; A2–E2; G1–G4 y T). Los cinco informes de la ola 1 (A–E) están entregados, E incluido.
Verificación cruzada de la ola 1 contra sus informes (13/11): `VERIFICACION_ola1_2026-11-13.md`.
**Continuación del 13/11** (olas 4–5: prueba contra gadget y gate cruzado): §8 y
`documentos/factory_2026-11-13/`. Cierre documental del objetivo: `CIERRE_documental_2026-11-13.md`.
Objetivo en Factory de Lienzo: `ab6c5cbfba82a725448b33f3`.
**Pausa por pedido de Ariel al terminar la ola. #82 sigue abierto. Ningún resultado tiene gate
multiagente: lo máximo es «autor + gate de un agente independiente con instrumento propio».**
Informes completos: una carpeta por frente en este directorio; código y logs en
`codigo/factory_2026-11-11/<frente>/`.

## 1. Lo que queda en pie

| Resultado | Fuente | Estado |
|---|---|---|
| Lema `H_r`: `H_r(G)=P4[rG,K_r[G],K_r[G],rG]` retiene `≤ ½+1/(2r)−1/(2rn)` en todo halving, `|S| ≤ 2N+2n−2`, `F(H_r(G)) = 2rF(G)` (`r ≥ 2`) | A | Lema del 10/10 gateado por A (0 bloqueantes, 0 graves, 6 menores); constantes afinadas de A + gates A2 (CP-SAT) y G1 (literal) |
| **Teorema de equivalencia**: #82 ⟺ `P_L[θ=½]` con `sup L·ε_L = ∞` ⟺ cada clase `F ≤ L ln m` es finita | A §5 | Redactado y probado por A, sin gate propio; el lema que usa sí tiene gate (A2) |
| Barrera para todo `θ ∈ [½,1)`: `ρ ≤ θ+(1−θ)/(2r_L)`, `L·a < 1,94·λ*`; lema REG de regularización; curva exacta `ρ_r(θ)=max(½, θ+(1−θ)/(2r))` | C2 (primeras versiones: A §5.4 y C7 de E, ambas sin gate) | Autor + gate G1 |
| T3: pareja fija literal con `θ < ½` cumple `L·a ≤ λ*` | C2, prueba reparada por G1 (Lema G1-B) | Enunciado + reparación + gate G4 |
| **Corolario**: `P_L` literal de pareja fija con `sup L·a_L = ∞` equivale a #82, sin endgame | C2 | Cuelga de lo anterior |
| Teoremas U y A: `EST_σ ∧ Q ⟹ #82`; forma unificada con pareja variable por host; única condición `sup L·ε(L) = ∞` | C | Autor + gate A2 |
| Teorema B⁺ (spread libre): bastan `λ₀·a > 1` y `L·a > K` | A2 (corrige a C) | Autor + gate G2 |
| Lema de sustitución `F(Q)F(G) ≤ F(Q[G]) ≤ |Q|F(G)` | C | Autor + gate A2 (21.780 pares) |
| Lema N1: una sustitución no puede obstruir todas las parejas | C2 | Autor + gate GB del 13/11 (un agente): ítems (1)–(2) quedan; «transporta, no crea» queda corregido; **su uso para excluir gadgets de TC-2 cae con `Q` irregular** (ver §6.1) |
| Cografos: reducción exacta de la retención mínima a un juego finito; `t ≥ 8951/15881` óptimo para `Δ ≤ 9` | E2 | Autor + gate G2 (36/36 pares recomputados) |
| Herramientas de spread grande (L0, L1, T2, C3, C4, T5, C6) | E | Autor + gate GB del 13/11 (un agente): quedan, con menores |
| E3e: cluster graphs, multipartitos completos y grafos umbral tienen `h ≥ m/2` | E §9.1 | Autor, sin gate (elemental) |
| Prop. 1 (casi-extremales no descienden), Lema R (repetición ⟹ descenso), Lema H-het (retención `≤ ½+1/r−1/N` con módulos distintos), Lema P (perturbación de grado `k` no borra el descenso), `F(G□K₂) ≤ 2F^{≤1}(G)` | B | Autor, sin gate |
| Equivalencia de las dos formas de Q, (Q-h) ⟺ (Q-cl) | C §1 | Autor + gate A2 |
| Lema G4-S (forma exacta de G1-B: un solo borrado) | G4 | Autor + gate GB del 13/11 (un agente): queda, menor de redacción |

## 2. Retractaciones y refutaciones

- ⛔ **EST tal como la propuso la coordinadora** (FACTORY.md §2): insuficiente sin cláusula de
  spread en el descenso (B y C, independientes). No es una refutación de la implicación: es que la
  prueba por presupuesto no existe para esa forma (C §0). **EST pasa a EST_σ** (B la llama EST\*,
  con `κ(L)`), que es un caso del Teorema U. El texto de FACTORY.md §2 se conserva como plan
  histórico; desde el 13/11 lleva al principio un aviso que remite a EST_σ.
- ⛔ **«Todas las obstrucciones conocidas son sustituciones»** (FACTORY.md §2): falso para el
  cociente. `Q_t` con cruce cíclico es primo, sin casi-gemelos (distancia mínima entre filas 2),
  con retención exactamente ½ y `F = t = |H|/2` (D, fuerza bruta `t = 4..12`). `Q_t` con cruce bent
  es primo y sin gemelos; retención ½ exacta a `t = 8` y cota `< ½+(2+σ₂)/t → ½` condicional al lema
  de sustitución entera del 10/10, sin gate (E §8). Las dos tienen F lineal: no tocan EST.
- ⛔ **A1 (COLAPSO)**: refutado por B2 con el grafón T4 de 4 partes (`ρ* = ½` exacto,
  `χ_{9/20} = 17/40`), en aritmética racional. Vale en 2 partes, aditivos y rango uno positivo.
- ⛔ **E3f (cografos con `s ≥ 2` retienen `≥ 3/5`)**: refutado por E2,
  `K_{4,4} ⊔ (I₃∨K₂) ⊔ K_{1,3}`, orden 17, `h = 10 < 11`; confirmado por G2.
- ⛔ **«Resistir el halving a nivel `ε < 1/5` exige `P₄` inducido»**: falso (E2).
- ⛔ **Paso `F(T⁺) ≤ F(T*)+1` de la prueba original de T3** (C2 §4.1): falso (G1: `P₄` más un
  vértice forma `C₄`). Reemplazado por el Lema G1-B.
- ⛔ **Teorema B de C, hipótesis `L·a^{D_B+1} > K`**: sobra (A2, G2). Se retiran el «sólo si»
  de C §0.5 y la fila «gana» de su tabla 2.
- ⚠ **«P_L restringido a inducidos de primos»** a secas no restringe nada: todo grafo es
  inducido de un primo. Hay que fijar la familia de primos (G4).
- Otros enunciados refutados con testigo por E: banda de grados ≥ m/2; spread lineal +
  resistencia ⟹ módulo o gemelos; E3a, E3b, E3c.

## 3. Medido, sin decidir

- **Censo exacto `n ≤ 10`** (D, 12.293.427 clases): la retención mínima no separa por estructura;
  los primos igualan el mínimo global; a `n ≤ 10` resistir el halving va con F *chico*, no grande.
  Retención mínima por orden `n = 4..10`: 3/4, 4/5, 4/6, 4/7, 4/8, 5/9, 6/10. Los dos extremales de
  `n = 8` son `Q_4` (cruce cíclico, primo; cruce de bloques, `= H_2(K_1)`). `n = 11` no se corrió.
- **Hosts con F chico, `n = 12..24`** (D2): exceso `h − n/2 ≤ 2` en 191 hosts certificados;
  «despegada» refutada por testigo a `n = 20`. ⚠ **Control de poder fallido desde `n = 16`**
  (no reencuentra `Q_t`): cada mínimo es cota superior, sin inferior.
- **Caso mínimo de spread 2** (T, exacto `n ≤ 11`, búsqueda hasta 24): **no decide**. La
  retención queda en 0,58–0,75 con o sin tope de F. ★ A estos órdenes spread 2 fuerza F grande
  (`F_min ≈ 0,4n`): la hipótesis «F chico» de TC-2 no se realiza a `n ≤ 28`.
- **A1′ (caída de Ψ)** (B2): abierto; el mejor `κ` del adversario crece con el número de partes.
- **`Q_32` bent**: `32 ≤ h ≤ 43`, sin decidir tras 13 h-core de CP-SAT y `2·10¹⁰` nodos.
- `R[G]` con `R` regular: `h` y `F` se multiplican por `|R|` en todo lo decidido (medido).
  `C_5[Q_4]`: orden 40, spread 3, retención ½ certificada, F lineal.

## 4. Bibliografía (G3; registro de búsqueda, no afirmación de novedad)

- AKS Prop 2.2 ya itera un halving de `Δ` con retención `1−1/K`: la forma del exponente
  `a = 1 − ln(1/ρ)/ln(1/θ)` no es nuestra. **Citar Prop 2.2 y Prop 1.5 en el related work.**
- A1′ en spread lineal sale de AKS Thm 1.2 + complemento; lo nuevo sería el caso sublineal, que
  implicaría mejorar AKS Thm 1.3 (abierto en su §4).
- T3 de E2 es Lovász 1966 (original sin abrir).
- No se encontró ninguna reformulación «#82 equivale a…» por halving, spread o sustitución.
- ⚠ **Pendiente a mano:** `erdosproblems.com/82` devolvió 403; un espejo de terceros lo marca
  «solved» y el YAML oficial dice `open`.

## 5. Dónde queda el problema

Las formas de `P_L` con pareja fija son todas equivalentes a #82: no eran un escalón más fácil.
La única forma que todavía puede ser más débil es la de **pareja variable o descenso con control
de spread, más Q** (Teorema U). El núcleo duro es el **halving en hosts casi-extremales de spread
chico**, pegado al endgame Q; caso mínimo nombrado: **TC-2** (de spread 2 a spread ≤ 1 con
`(1+ε_L)/2` de los vértices, `sup L·ε_L = ∞`).

## 6. Para la próxima ronda (Ariel: «con todo a #82»)

1. **Blanco único: TC-2 / endgame**, con dos equipos enfrentados (prueba y gadget). El gadget no
   puede ser una sustitución (N1). ⚠ **Corregido el 13/11 (GB, grave G-N1b):** eso vale sólo con
   cociente regular; con `Q` irregular, los blow-ups por gemelos `T[K₂]`, `T[2K₁]` de un terminal de
   spread 1 siguen siendo candidatos a gadget.
2. **Otro buscador**: el recocido por volteos no tiene poder desde `n = 16`. Movimientos que
   preserven grados, siembra desde familias estructuradas, y la bicirculante de T sin correr.
3. **Partir de la técnica de AKS** (Prop 2.2 y §4), no redescubrirla.
4. **Gate multiagente** del bloque §1 antes de llevarlo al paper; gates pendientes: N1, G4-S,
   las cuentas de G3 §1.4–1.5, las herramientas de E, el teorema de equivalencia (A §5), los
   lemas de B y el censo de D (D §7 pide recomputar `h` y primalidad desde la definición).
   Estado al 13/11: N1, G4-S, G3 §1.3–1.5 y las herramientas de E tienen gate de **un** agente
   (GB). Siguen sin gate multiagente, y sin ningún gate el teorema de equivalencia, los lemas de B y
   el censo de D.
5. Pendientes que no se descartan: T1 (`H_r` heterogéneo con anti-multiplicación) y T3 (doble
   cubierta) de B; `inf t(δ,s) > ½` en cografos; A1′; `Q_32` bent; `n = 28, 32` de D2 y T;
   que `2N+2n−2` se alcanza (medido); E3b restringida a `s ≥ 2` y E3d en cografos (E; E3d sin
   violaciones hasta `n = 18` según E2, sigue abierta).

## 7. Operativo

- **Cómputo sólo en la VM**, por orden de Ariel (los frentes saturaron su PC en la ola 2).
  VM `erdos3` (F80als_v7, 80 cores, westus2, suscripción Visual Studio Enterprise del tenant
  innerBI): queda **encendida** porque Ariel la usa en otro proyecto. Las `erdos`/`erdos2`
  viejas ya no existen. Datos de la VM bajados; nada de la factory quedó vivo.
- Trampa: la ruta `python3.13.exe` de `AGENTS.md` ya no existe; usar
  `C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe`.
- Propuesta de «modo research» para Factory: `PROPUESTA_modo_research_lienzo.md`, enviada a la
  coordinadora de Lienzo.
- 13/11: la VM se desalocó y se volvió a arrancar entre olas. Su estado lo maneja la coordinadora:
  no leer «queda encendida» como estado vigente. La regla SSH del NSG admite ahora dos IPs públicas
  de la PC, la anterior y <IP-RETIRADA>; la nueva se agregó con autorización de Ariel.

## 8. Continuación del 13/11 (olas 4 y 5) — `documentos/factory_2026-11-13/`

Nada de esto tiene gate multiagente; #82, TC-2, Q y EST_σ siguen abiertos.

- **Ola 4, prueba contra gadget.**
  - **P** (`P/INFORME.md`): ninguna cota inferior de `F` en spread acotado cerró. Dejó las citas de AKS
    textuales y la hipótesis nombrada (LOC).
  - **G** (`G/INFORME.md`): familias de spread 1 y 2, todas primas, con `F` certificado hasta `m = 40`
    y pendiente ≈ 0,70. No se separan de `G(m,½)`; la ley asintótica es condicional.
  - **S** (`S/INFORME.md`): buscador nuevo. Su control de poder es parcial: no reencuentra `Q_t`, así
    que sus valores son cotas superiores de búsqueda. `h₁` = 15 y 17 a `n` = 24 y 28, certificados.
- **Ola 5, gates de un agente.**
  - **GA** (`GA/INFORME.md`) gateó la ola 4:
    - **Bloqueante: P9 cae tal como está escrito.** El testigo es la secuencia de grados `d+2, d, d+1, …`,
      que da `h₁ ≥ m−1`.
    - **Grave:** el rango de (LOC) no alcanza para P9, P10 ni G1.
    - **Grave:** se corrige la lectura del primer momento en G §3.
    - Todos los números de G y S se reprodujeron con fuerza bruta propia.
  - **GB** (`GB/INFORME.md`) gateó los pendientes del 11/11: N1 queda corregido y deja de excluir los
    blow-ups por gemelos; G4-S, G3 §1.3–1.5 y E quedan.
- **Núcleo abierto, con lo que agregó el 13/11:** TC-2 y Q siguen siendo el núcleo. El blow-up por
  gemelos de un terminal de spread 1 es candidato a gadget, sin decidir.
