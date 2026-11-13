# Verificación del registro de la ola 1 (factory 11/11) contra sus informes

**Procedencia:** Claude Code (claude-opus-5-5), 13/11/2026, encargo documental de Factory sobre la
ola 1 («filtrar EST»). **Sin gate. No hay matemática nueva:** sólo se cotejó `CIERRE.md` contra
`FACTORY.md` y `A/`, `B/`, `C/`, `D/`, `E/INFORME.md`, leídos completos. No se corrió cómputo.
Ninguna etiqueta subió. **#82 sigue abierto.**

## 1. Estado de los cinco informes

| Frente | Archivo | Entregado | Etiqueta que se da el propio informe |
|---|---|---|---|
| A — Gate | `A/INFORME.md` (377 líneas) | sí | Gate de un agente; lema original Probado + verificado; constantes afinadas y teorema de equivalencia Probados **sin gate**; extensión `θ ∈ [½,1)` sin gate ni cómputo |
| B — Adversario | `B/INFORME.md` (271) | sí | **Sin gate**; Probado/Reducción/Medido/Abierto por enunciado |
| C — Reducción | `C/INFORME.md` (422) | sí | **Sin gate**; Probado (sin revisión independiente)/Reducción/Medido |
| D — Censo | `D/INFORME.md` (332) | sí | **Medido, sin gate** |
| E — Lado positivo | `E/INFORME.md` (479) | **sí** (el registro de Factory lo daba por pendiente; el archivo está y FACTORY.md §4bis ya lo usa) | **Sin gate**; tabla de etiquetas en su §0 |

## 2. Tabla cruzada: informe → afirmación clave → estado en `CIERRE.md`

«Coincide» = el número o la etiqueta de `CIERRE.md` es la del informe de origen (o la de un gate
posterior que lo cita). «Corregido» = se editó `CIERRE.md` el 13/11.

| Informe | Afirmación clave (con número) | Dónde en CIERRE | Resultado |
|---|---|---|---|
| A §0, §7 | Gate del lema `H_r` del 10/10: 0 bloqueantes, 0 graves, 6 menores | §1 | **Corregido**: CIERRE no lo decía; agregado |
| A §2–3 | `|S| ≤ 2N+2n−2`; retención `≤ ½+1/(2r)−1/(2rn)`; `F(H_r(G)) = 2rF(G)` si `r ≥ 2` | §1 | Coincide. Estado: Probado por A sin gate, luego A2 «correctas» y G1 literal (T1 de C2) |
| A §6, §8 | Que `2N+2n−2` se alcanza: Medido en el rango corrido | §6.5 | Coincide |
| A §4 | `L·ε < 3C` para `L ≥ 4C`; `limsup ≤ 2λ*` (antes `16C`) | — | No citado en CIERRE; sin cambio |
| A §5.3 | Teorema B de A: (a) #82 ⟺ (b) `sup_Λ L·ε_L = ∞` ⟺ (c) `P_L(ε)` ∀ `L, ε` ⟺ (d) cada clase `F ≤ L ln|H|` finita | §1 | Enunciado coincide. **Corregido** el estado: decía «Autor (gate del lema)»; ahora «probado por A, sin gate propio; el lema que usa sí tiene gate (A2)» |
| A §5.4 | Extensión a `θ ∈ [½,1)`: sin gate, sin cómputo | §1 | **Corregido**: CIERRE la atribuía sólo a C2; se agrega el origen (A §5.4 y C7 de E) |
| A §5.4 / M6 | Paso no-halving de `H_r`: `ρ = ½` (no `¼`) | FACTORY §4bis | Coincide en FACTORY; CIERRE no lo repite |
| B §0, §1.4 | EST «no muerta; reformulada» como EST\* con `spr(G) ≤ κ(L)·spr(H)` | §2 viñeta 1 | **Corregido**: CIERRE la ponía bajo ⛔ sin matiz; ahora dice que no es refutación, que EST pasa a EST_σ (EST\* de B) y que el reemplazo en FACTORY.md es la ola 2a |
| B §1.1, §2, §3.1–3.3 | Prop. 1, Lema R, Lema H-het (`≤ ½+1/r−1/N`; fuerza bruta 0 violaciones), Lema P, `F(G□K₂) ≤ 2F^{≤1}(G)`; todo Probado sin gate | §1 | **Corregido**: no figuraban; fila nueva «Autor, sin gate» |
| B §4 | `EST* ∧ Q ⟺ #82` (Reducción); EST\* sola: Abierto | §5 | Coincide en sustancia |
| B §5 | Testigos T1, T2, T3 para la ola 2 | §6.5 | T1 y T3 están; T2 (f oscilante) no: ver §4 abajo |
| C §0, §5 | La EST de FACTORY §2 no cierra con el presupuesto salvo `λ₀·a > 1`; no es refutación de la implicación | §2 viñeta 1 | **Corregido** (misma edición que B) |
| C §3–4 | Teoremas U y A; condición única `sup L·ε(L) = ∞`; `λ₀, p, σ, N` arbitrarios | §1 | Coincide. Estado: C sin gate → A2 «correcto» (0/0/2 y 0/0/1) |
| C §5.2 | Teorema B con `λ₀a > 1` y `L·a^{D_B+1} > K` | §1, §2 | Coincide con la corrección de A2 (1 grave) y G2 (B⁺) |
| C §1 | (Q-h) ⟺ (Q-cl) | §1 | **Corregido**: no figuraba; fila nueva «Autor + gate A2» |
| C §6 | Lema de sustitución `F(Q)F(G) ≤ F(Q[G]) ≤ |Q|F(G)`; cinco familias con `σ = 1`; 2267 chequeos, 0 fallas | §1 | El lema coincide (A2: 21.780 pares, 0 violaciones). Las 2267 verificaciones no están en CIERRE; sin cambio |
| D §0 | 12.293.427 clases, `n = 4..10` (suma de A000088 4..10: verificada) | §3 | Coincide |
| D §0.3 | Retención mínima 3/4, 4/5, 4/6, 4/7, 4/8, 5/9, 6/10 | §3 | **Corregido**: agregada |
| D §3 | No separa por estructura; mínimo entre primos = mínimo global en `n = 5..10` | §3 | Coincide |
| D §4 | A `n ≤ 10` resisten los de F mínimo (Pearson(h,F) 0,21–0,39) | §3 | Coincide |
| D §5 | `Q_t` cíclico: primo, mindist 2, retención **exacta** ½, `F = t = |H|/2`, `t = 4..12` | §2 viñeta 2 | **Corregido**: CIERRE mezclaba cíclico y bent con la misma etiqueta |
| D §5 | Extremales de `n = 8` son los dos `Q_4` | §3 | **Corregido**: agregado |
| E §8.4 | `Q_t` bent: primo, **sin gemelos** (no se midió casi-gemelos); `h = m/2` exacto a `t = 8`; `< ½+(2+σ₂)/t` condicional a un lema sin gate; `t = 32` UNKNOWN a 240 s | §2 viñeta 2, §3 | **Corregido**: CIERRE decía «sin casi-gemelos y retiene ½» para bent. Lo de `Q_32` (`32 ≤ h ≤ 43`) es de la ola 2 y es compatible: `0,6875·64 = 44` |
| E §0 | L0, L1, T2, C3, C4, T5, C6: Probado sin gate | §1 | Coincide |
| E §9.1 | E3e: `h ≥ m/2` en cluster, multipartitos completos y umbral | §1 | **Corregido**: no figuraba; fila nueva |
| E §7 | C7: barrera `θ ∈ [½,1)`, condicional al lema de `H_r` | §1 | **Corregido** (atribución de origen) |
| E §2, §8, §9.3 | Refutados: banda ≥ m/2, E2, E3a, E3b, E3c (`ρ* = 3/5`) | §2 última viñeta | Coincide |
| E §9.4 | E3f Medido (`n ≤ 13`) | §2 | Coincide con su refutación posterior (E2, orden 17; G2) |
| E §9.4 | E3d Medido `n ≤ 11`; E3b con `s ≥ 2` sin decidir | §6.5 | **Corregido**: ninguno figuraba en pendientes (FACTORY §4bis sí los listaba) |
| E §12 | A1 (COLAPSO), Abierto | §2 | Coincide con su refutación posterior (B2) |

Otra corrección: la cabecera decía «13 agentes Claude en tres olas (A–E; A2–E2; G1–G4 y T)», pero
esa lista son **15** frentes, cada uno con su informe. Se corrigió a «15 frentes».

## 3. Rutas comprobadas

Existen y están versionados: `FACTORY.md`, `CIERRE.md`, `PROPUESTA_modo_research_lienzo.md`, los 15
`*/INFORME.md`, y los códigos y logs que citan A–E (`codigo/factory_2026-11-11/A/hr_gate.jl`,
`A/cuantificadores.jl`, `A/resultados/*.log`, `B/B_hetero_Hr.jl`, `B/B_censo_perfiles.jl`,
`C/C_presupuesto.jl`, `C/C_familias.jl` con sus `.log`, `D/censo.jl`, `D/datos/analisis_n4_10.md`,
`D/datos/extremales_n{9,10}.csv`, `D/datos_familias/familias_resumen.md`, `E/E_Qt_bent.py`,
`E/E_colapso.py` y sus logs). G3 no tiene carpeta de código (no hizo cómputo); la frase de CIERRE
«código y logs en `codigo/factory_2026-11-11/<frente>/`» vale para los demás.

## 4. Lo que sigue sin gate y las dudas abiertas (etiqueta real)

Lo que falta gatear, sin adelantar las olas siguientes (el gate multiagente es la ola 3):

| Objeto | Etiqueta real hoy | Qué falta |
|---|---|---|
| Teorema de equivalencia (M1), A §5.3 | Redactado y probado por un agente; **sin gate propio** (A2 gateó las constantes que usa, no el teorema) | Gate multiagente con instrumento propio |
| Reducción `EST_σ ∧ Q ⟹ #82` (M2): Teoremas A y U de C | Gate de **un** agente (A2), 0 bloqueantes | Gate multiagente |
| Teorema B de C / B⁺ de A2 | Gate de un agente (G2) | Gate multiagente |
| Lemas de B (Prop. 1, R, H-het, P, `G□K₂`) | **Sin gate** | Gate de cualquier tipo |
| Herramientas de E (L1, T2, C3, C4, T5, C6) y E3e | **Sin gate** (E §14 pide gate de L1/T2/C4/T5) | Gate |
| C7 de E | Condicional al lema de `H_r`; superado por la barrera de C2 (gate G1) | — |
| Censo de D | **Medido, sin gate**; conteo de primos a `n = 10` sin contraste con A079473 | Recomputar `h` y primalidad desde la definición, `n ≤ 8` y `Q_t`, `t ≤ 8` (D §7) |
| Retención de `Q_t` bent `→ ½` | **Condicional** a la cota de sustitución entera del 10/10, sin gate | Gate de esa cota |
| `2N+2n−2` se alcanza para todo `(n,r)` | **Medido** en el rango corrido | Prueba |

Dudas abiertas que deja la ola 1 (no resueltas por este registro):
- ¿EST\*/EST_σ **sola** (sin Q) implica #82? Abierto (B §4).
- Testigo T2 de B (`f` oscilante, casi-extremales homogéneos con `λ → ∞`): D midió extremales hasta
  `n = 10` (4/8, 5/9, 6/10), sin decidir si se despegan de `½+Θ(1/n)`. No figura en CIERRE §6.
- (HOM-∞) y (AM) de B §3.1: abiertos; son lo que haría falta para matar EST\* con `H_r` heterogéneo (T1).
- Familia de spread `O(1)` con paso `s → ⌊s/2⌋` de retención `≤ ½+O(1/L)` y descenso sólo con spread
  mayor (C §9): es la obstrucción posible a EST_σ; hoy es TC-2.
- `EST_libre ∧ Q ⟹ #82` con `λ₀a ≤ 1` por otro esquema (C §9): abierto.
- Conteo de primos a `n = 10` (8.110.356) sin contraste externo (D §1).
- Discrepancia menor no corregida, por estar fuera de CIERRE: FACTORY §4bis da el paso no-halving
  de `H_r` como `θ < 1/(2r−1)` (A); C da `θ < 1/(2r)`. Las dos son ciertas; la de C es más fina.
- `FACTORY.md` §5 dice que la VM está sin definir; `CIERRE.md` §7 registra `erdos3`, definida
  después (ola 2). No es contradicción del registro de la ola 1; no se tocó.

Fuera del alcance de esta verificación: reemplazar EST por EST_σ en `FACTORY.md` (ola 2a), cualquier
gate, cómputo o uso de la VM, `AGENTS.md` y `MAPA.md`, y git.
