# Frente C — Reducción con potencial: qué forma de «EST ∧ Q ⟹ #82» es verdadera

**Procedencia:** frente C de la factory del 11/11/2026, Claude (claude-fable-5-2), una sesión.
**SIN GATE.** Nada de esto sube etiqueta en `MAPA.md`. #82, EST, P_L y Q siguen **Abiertos**.
**Etiquetas usadas:** Probado (prueba escrita acá, sin revisión independiente) / Reducción /
Condicional / Abierto / Medido (sólo aritmética escalar y fuerza bruta chica).
**Leído antes de escribir:** `FACTORY.md`, `C3_superlog_reduccion.md` completo, las dos consultas del
10/10, `MAPA.md` («Cadena hacia #82», A_primos), `equipo_2026-10-08/B/INFORME.md` §11 y §14, `CIERRE.md`.
`grep` de «potencial», «descenso», «parejas», «no-halving» en `documentos/`: la reducción con
potencial no estaba escrita; lo más cercano es `ronda4/A_primos/INFORME.md` (factor `γ` de spread en
**cada** reextracción, `A_eff = 1 − ln(1/ρ)/ln(1/(θγ))`), que acá aparece como caso distinto (§4.3).
**Código:** `codigo/factory_2026-11-11/C/C_presupuesto.jl` (+`.log`) y `C_familias.jl` (+`.log`).

---

## 0. Resultado en diez líneas

1. **La forma de EST escrita en `FACTORY.md` §2 NO alcanza** con el presupuesto de C3: el descenso
   `F(G) ≤ F(H)/λ₀`, `|G| ≥ |H|/p` no dice nada del spread de `G`, y un descenso que **reinicia el
   spread** (`spr(G) ≈ |G|` saliendo de un host de spread chico) obliga a repetir una fase entera de
   halvings: el exponente retenido pasa de `a` a `a^{d+1}` y el piso de Ramsey deja de acotar el
   número de descensos salvo que `λ₀·a > 1`, con `a = log₂(1+ε)`. Con `λ₀` fijo y `ε(L) → 0` el
   esquema **no cierra** (adversario escalar explícito, §5). No es una refutación de la implicación:
   es que la prueba por presupuesto no existe para esa forma.
2. **Con una cláusula de spread en el descenso, `spr(G) ≤ σ(L)·spr(H)`, la reducción cierra y es
   Probada (sin gate): Teorema A.** Condición única: `sup_L L·log₂(1+ε(L)) = ∞` (la misma de C3 §3).
   `λ₀(L) > 1`, `p(L)`, `σ(L)`, `N(L)` son **arbitrarios** (finitos para cada `L`): ni `λ₀` uniforme,
   ni `p` polinomial hacen falta. El descenso puede **aumentar** el spread en un factor acotado;
   cuesta `D·log₂σ` halvings extra, `O_L(1)`.
3. La forma que se hereda es la **absoluta**, `F(G) ≤ F(H)/λ₀`: `F` es monótona por inducidos, así
   que los halvings intermedios no la deshacen. Número de descensos `≤ log_{λ₀}(2K/(c₀a)) ≤
   log_{λ₀}(2L/c₀)`; el `1/a` es exactamente la inflación de `λ` que producen los halvings.
4. **Teorema U (unificado):** todo es un potencial monótono
   `Ψ(H) = log|H| − (1−a)·log spr⁺(H) − β·log F(H)`. P_L de C3 es `β = 0`; EST con cláusula de spread
   es `β = [log p + (1−a) log σ]/log λ₀`.
5. **Spread libre: Teorema B**, sólo si `λ₀·a > 1` y `L·a^{D_B+1} > K`. Caso limpio: `ε₀, λ₀`
   constantes con `λ₀·log₂(1+ε₀) > 1`.
6. **Familias (§6):** en las cinco vale la rama (2) con `σ = 1` (el spread **baja** en el descenso),
   `p = |Q|`, `λ₀ ≥ F(Q) ≥ 2` (Q = cociente). 2267 chequeos exhaustivos, 0 fallas.
7. **Sin adornos (§7):** el Teorema A es una generalización genuina de C3 §3 (P_L ⟹ EST, no al
   revés; admite pasos que **no contraen** el spread). Pero **ninguna de las cinco familias necesita
   el potencial**: todas admiten un paso no-halving `(ρ, θ)` con exponente `a ≥ 0,415` uniforme
   (`ρ = ½`, `θ < 1/(2r)` en `H_r`). Son obstrucciones a `θ = ½`, no a parejas variables. Donde el
   potencial sí agrega libertad es en hosts de **spread O(1)**, donde `θ ≥ 1/spr` y P_L variable
   colapsa a halving.

---

## 1. Notación y constantes

Logaritmos naturales salvo indicación. `F(H)` = máximo orden de inducido regular; `spr = Δ − δ`;
`spr⁺ = max(spr, 1)`; `λ(H) = F(H)/log|H|`.

**Piso de Ramsey (Probado, clásico).** `R(k,k) ≤ C(2k−2,k−1) < 4^{k−1}` ⟹ todo `H` tiene clique o
independiente de orden `≥ ½log₂|H|`, que es regular: `F(H) ≥ max(1, c₀ log|H|)`, `c₀ = 1/(2 ln 2)`.

**Monotonía (trivial, y es lo que sostiene todo):** `H' ⊆ H` inducido ⟹ `F(H') ≤ F(H)`.

Para una pareja `(ρ, θ) ∈ (0,1)²`: `a(ρ,θ) = 1 − log(1/ρ)/log(1/θ)`. Con `θ = ½`, `ρ = (1+ε)/2`:
`a = log₂(1+ε) ∈ [ε, ε/ln 2]`, de modo que `sup L·a_L = ∞ ⟺ sup L·ε(L) = ∞`.

**Q (endgame).** Dos formas, que son **equivalentes** (Probado, dos líneas):
- (Q-h) existe `h` no decreciente, `h(m)/log m → ∞`, con `F(H) ≥ h(|H|)` para todo `H` de spread ≤ 1;
- (Q-cl) para cada `L` existe `m_L` tal que ningún `H` con `spr ≤ 1`, `|H| ≥ m_L` cumple
  `F(H) ≤ L log|H|`.

(Q-h) ⟹ (Q-cl) es inmediato. Recíproca: `h(m) := min{F(H) : spr(H) ≤ 1, |H| ≥ m}`; es no decreciente
y para `m ≥ m_L` todo `H` del mínimo tiene `F(H) > L log|H| ≥ L log m`. La reducción usa (Q-cl).

---

## 2. Qué es exactamente el «descenso» (punto 1 del encargo)

Tres candidatos, para `G ⊆ H` inducido con `|G| ≥ |H|/p`:

- **(i) absoluto:** `F(G) ≤ F(H)/λ₀`.
- **(ii) normalizado:** `λ(G) ≤ λ(H)/λ₀`.
- **(iii) de clase:** `F(H) ≥ λ₀·F(G)` «con `G` en clase `L/λ₀`».

**Relaciones (Probado):**
- (ii) ⟹ (i): `F(G) = λ(G) log|G| ≤ λ(H) log|H|/λ₀ = F(H)/λ₀`, porque `|G| ≤ |H|`.
- (i) ⟹ (ii) con pérdida `1+o(1)`: `λ(G) ≤ F(H)/(λ₀(log|H| − log p)) = (λ(H)/λ₀)(1 − log p/log|H|)^{-1}`.
  Para `|H| ≥ N` es (ii) con cualquier `λ₀' < λ₀`.
- (iii) es (i) más una frase redundante: de (i) y `F(H) ≤ L log|H|` sale `F(G) ≤ (L/λ₀)(log|G| + log p)`,
  o sea clase `L'/λ₀` para todo `L' > L` eventualmente. La frase «en clase `L/λ₀`» **sola** (sin la
  desigualdad contra `F(H)`) no sirve: no se acumula. Un segundo descenso «de clase» vuelve a decir
  `F ≤ (L/λ₀) log|·|` con el mismo `L` fijo, no `L/λ₀²`; y la clase no se hereda por los halvings
  intermedios (C3 §4: `K_H = K log n/log|H|`).

**Cuál se hereda:** (i). `F` es monótona por inducidos, así que tras `d` descensos y **cualquier**
cantidad de halvings intercalados, `F(H_i) ≤ F(G₀)/λ₀^d`. No hay nada que «sobreviva»: los halvings
no tocan la cota.

**Conteo de descensos y por qué aparece `1/a`.** Con `F(G₀) ≤ K log n` y el piso de Ramsey,
`λ₀^d ≤ F(G₀)/F(H_i) ≤ K log n/(c₀ log|H_i|)`. Si se cuenta en `λ` en vez de `F`, los halvings
**suben** `λ` (bajan `log|H|` sin bajar `F`); la inflación total a lo largo de toda la cadena es
`log n/log|H_i|`. El conteo sobrevive **si y sólo si la cadena retiene una potencia**:
`log|H_i| ≥ (a − o(1)) log n` da

    d ≤ D := ⌊ log(2K/(c₀ a)) / log λ₀ ⌋     (y como L·a > K:  D ≤ log_{λ₀}(2L/c₀)).

Esto corrige el «`O(log L)` descensos» de `FACTORY.md` §2 en un punto: la cota **presupone** el
control de tamaño, y el control de tamaño presupone la cota de descensos. Con spread controlado el
círculo se cierra (§3, bootstrap). Con spread libre no (§5).

---

## 3. Teorema U: la reducción con potencial, forma unificada

**Hipótesis P^pot_L** (parámetros `a ∈ (0,1)`, `β ≥ 0`, `κ ≥ 0`, `N`, todos funciones de `L`).
Para todo grafo `H` con `|H| ≥ N`, `F(H) ≤ L log|H|` y `spr(H) > 1` existe un inducido **propio** no
vacío `H'` con

    log(|H|/|H'|) ≤ (1−a)·log( spr(H)/spr⁺(H') ) + β·log( F(H)/F(H') ) + κ·1[spr(H') ≤ 1].      (★)

El primer término puede ser negativo (el paso puede aumentar el spread); el segundo es `≥ 0` siempre.
`κ` es una tolerancia que sólo se cobra en el paso que aterriza en spread ≤ 1.

**Teorema U (Reducción; Probado, sin gate).** Supongamos (Q-cl) y que para todo `K > 0` existe
`L` tal que P^pot_L vale con `L·a_L > K`. Entonces #82: `f(n)/log n → ∞`.

Cuantificadores: **primero `K`** (la constante del supuesto de contradicción), **después `L`** y con él
`a, β, κ, N`, todo fijo; **al final `n → ∞`**. `β_L, κ_L, N_L` no tienen restricción de crecimiento en `L`.

**Prueba.** Supongamos que no: hay `K` y una sucesión de `G`, `n = |G| → ∞`, `F(G) ≤ K log n`.
Fijar `L` con `L a > K`. Cadena: `H₀ = G`; dado `H_i`, **parar** si
(X) `F(H_i) > L log|H_i|` (se mira primero), o si no (T) `spr(H_i) ≤ 1`; si ninguna, y `|H_i| ≥ N`,
tomar `H_{i+1} = H_i'` de (★).
Los inducidos son propios, así que la cadena es finita.

*Telescopio.* Para todo host `H_i` de la cadena, sus predecesores `H_j`, `j < i`, no son terminales:
`spr⁺(H_j) = spr(H_j)`. Sumando (★) sobre `j < i`:

    log(n/|H_i|) ≤ (1−a) log( spr(G)/spr⁺(H_i) ) + β log( F(G)/F(H_i) ) + κ
                 ≤ (1−a) log n + β log( F(G)/F(H_i) ) + κ.                                      (1)

*Paso crudo.* `F(H_i) ≥ 1` y `F(G) ≤ K log n`: `log|H_i| ≥ a log n − β log(K log n) − κ`.
Para `n ≥ n₁(K,L)` esto es `≥ (a/2) log n`.

*Bootstrap.* Entonces `F(H_i) ≥ c₀(a/2) log n`, luego `F(G)/F(H_i) ≤ 2K/(c₀a)` y (1) da

    |H_i| ≥ C_L·n^{a},     C_L = e^{−κ}·(c₀a/2K)^{β}.                                           (2)

En particular `|H_i| → ∞` uniformemente en la cadena: para `n ≥ n₂` todo host supera `N` y `m_L`, y
(★) siempre es aplicable hasta parar. **Éste es el único lugar donde entran los umbrales de «H
grande»**, y se pagan con `n`, después de fijar `L`.

*Salida (X).* `F(G) ≥ F(H_i) > L log|H_i| ≥ L a log n + L log C_L > K log n` para `n` grande, pues
`L a > K`. Contradicción. No se usa que la constante de clase se herede.

*Salida (T).* `H_i` tiene spread ≤ 1, `F(H_i) ≤ L log|H_i|` (no salió por X) y `|H_i| ≥ m_L`:
contradice (Q-cl). ∎

**Observaciones.**
- (U1) El potencial `Ψ(H) = log|H| − (1−a) log spr⁺(H) − β log F(H)` es no decreciente a lo largo de
  la cadena (salvo `κ` una vez). `Ψ(G) ≥ a log n − β log(K log n)` y en el final
  `Ψ ≤ log|H| − β log(c₀ log|H|)`. Eso es toda la prueba.
- (U2) El «precio» total que puede pagar el potencial `F` es `β·log(2K/(c₀a))`: **constante**.
  Por eso `β_L` es libre. Y por eso sirve cualquier moneda de cambio entre tamaño y `F`: no hace
  falta que cada descenso divida por una constante. Ejemplo admisible: borrar una fracción
  `β/F(H)` de los vértices para bajar `F` en 1 (`log(F/(F−1)) ≥ 1/F`).
- (U3) **Clases hereditarias.** Si la cadena arranca en una clase `𝒦` cerrada por inducidos (p. ej.
  los inducidos de los cocientes primos iniciales de F2), basta P^pot_L y (Q-cl) **para hosts de
  `𝒦`**. La prueba no cambia. Con F2: `|Q| ≥ n^{c}`, `F(Q) ≤ K log n ≤ (K/c) log|Q|`, se aplica U a
  `Q` con `K/c`.
- (U4) U no pide `spr(H') < spr(H)` en ningún paso.

---

## 4. Teorema A: EST con cláusula de spread

### 4.1 Enunciado

**EST_σ(L)** con parámetros `ρ, θ ∈ (0,1)` (halving: `θ = ½`, `ρ = (1+ε)/2`), `p ≥ 1`, `λ₀ > 1`,
`σ ≥ 1`, `N`: todo `H` con `|H| ≥ N`, `F(H) ≤ L log|H|`, `spr(H) > 1` cumple una de dos:

1. **(contracción)** hay `S` con `|S| ≥ ρ|H|` y `spr(H[S]) ≤ θ·spr(H)`;
2. **(descenso)** hay un inducido `G` con `|G| ≥ |H|/p`, `F(G) ≤ F(H)/λ₀` **y `spr(G) ≤ σ·spr(H)`**.

**Teorema A (Reducción; Probado, sin gate).** Supongamos (Q-cl) y que para todo `K` existe `L` tal
que EST_σ(L) vale con parámetros que cumplen

    L·a_L > K,       a_L = 1 − log(1/ρ_L)/log(1/θ_L)   ( = log₂(1+ε(L)) con θ = ½ ).

Entonces #82. Equivalentemente: basta `sup_L L·ε(L) = ∞` sobre los `L` donde vale EST_σ(L);
**no hay ninguna condición sobre `p(L)`, `λ₀(L) > 1`, `σ(L)`, `N(L)`** más que ser finitos para cada `L`.

**Prueba.** EST_σ(L) ⟹ P^pot_L con el mismo `a`, `κ = log(1/ρ)` y

    β = [ log p + (1−a)·log σ ] / log λ₀.

Rama 1, si `spr(H[S]) > 1`: `log(|H|/|S|) ≤ log(1/ρ) = (1−a) log(1/θ) ≤ (1−a) log(spr(H)/spr(H[S]))`.
Si `spr(H[S]) ≤ 1`, se cobra `κ = log(1/ρ)` (con `θ = ½` ni siquiera hace falta). `S` es propio
porque `spr(H) > 0`.
Rama 2: `spr⁺(G) ≤ σ·spr(H)` (pues `σ ≥ 1` y `spr(H) > 1`), así que
`(1−a) log(spr(H)/spr⁺(G)) ≥ −(1−a) log σ`; y `β log(F(H)/F(G)) ≥ β log λ₀ = log p + (1−a) log σ`.
Suma `≥ log p ≥ log(|H|/|G|)`. `G` es propio porque `F(G) < F(H)`. Se aplica U. ∎

### 4.2 Versión contable (la que verifica el instrumento)

Con `c := log p + (1−a) log σ` (costo de un descenso, incluidos sus `log σ/log(1/θ)` contracciones
extra) y `D := ⌊log(2K/(c₀a))/log λ₀⌋`: si `log n > 2(D+1)c/a`, entonces en toda la cadena

    #descensos ≤ D,     #contracciones < (log n + D log σ)/log(1/θ) + 1,
    log|H_i| ≥ a·log n − D·c − log(1/ρ).

*Prueba directa.* Un host no terminal tras `t` contracciones y `d` descensos tiene
`1 < spr ≤ n θ^t σ^d`, o sea `t log(1/ρ) < (1−a)(log n + d log σ)`. Si ocurriera el descenso `D+1`,
su resultado `G'` tendría `log|G'| > a log n − (D+1)c` y `F(G') ≤ K log n/λ₀^{D+1} < c₀ a log n/2`;
Ramsey da `c₀(a log n − (D+1)c) < c₀ a log n/2`, falso en el rango de `n`. ∎

**Medido (aritmética, `C_presupuesto.jl`, tabla 1):** búsqueda **exhaustiva** sobre todas las
estrategias de un adversario escalar (elige contracción o descenso en cada paso, respetando
monotonía de `F` y Ramsey), 5 juegos de parámetros × 5 tamaños, `log₂ n` hasta `1,5·10⁵`. Sobre el
umbral `u₀ = 2(D+1)c/a`: **0 violaciones**, `#descensos ≤ D` siempre, y la cota es ajustada
(p. ej. `x_min = 0,19056` contra cota `0,19040`). Debajo del umbral el adversario gana (7 descensos
contra `D = 4` a `log₂ n = 40`): el umbral no es decorativo, es el «H grande» del punto 3.

### 4.3 Respuestas al punto 2 del encargo

- **¿Tiene el descenso que reducir el spread? No.** Puede mantenerlo o multiplicarlo por `σ(L)`.
- **¿Cuánto cuesta si lo aumenta?** `log σ/log(1/θ)` contracciones extra por descenso, `≤ D` veces:
  `(1−a)·D·log σ` en `log M`. Es `O_L(1)`: invisible.
- **Crecimiento polinomial**, `spr(G) ≤ |H|^τ·spr(H)`: cada descenso cuesta `(1−a)τ log n`, que el
  potencial `F` (acotado por una constante, U2) **no puede pagar**. Queda exponente
  `a' = a − D(1−a)τ` con `D = ⌊log(2K/(c₀a'))/log λ₀⌋`; hace falta `L·a' > K`. Como `a_L → 0` en el
  régimen interesante, esto exige `τ_L ≲ a_L/D`: en la práctica, `τ = 0`. (Tabla 4 del `.log`.)
- **Reinicio total** (`spr(G)` sólo acotado por `|G|`): §5. Ahí se rompe.
- **Diferencia con A_primos (`ronda4`):** allá **cada** paso lleva un factor `γ` de spread (la
  reextracción), y el exponente cae a `1 − ln(1/ρ)/ln(1/(θγ))`. Acá sólo los `≤ D` descensos lo
  llevan, y por eso el exponente `a` no se toca.

### 4.4 Respuestas al punto 3 (salida de clase y uniformidad)

- Orden de los cuantificadores: `K`, luego `L` (con `ε, p, λ₀, σ, N`), luego `n`. Nada depende de `n`.
- La clase **no** se hereda y no hace falta: la cadena para en cuanto `F(H) > L log|H|`, y esa salida
  es contradicción porque `|H| ≥ C_L n^{a}` con `L a > K`.
- Umbrales: todo host de la cadena tiene `|H_i| ≥ C_L·n^{a_L}`, con `C_L` explícita en (2). Se elige
  `n` con `C_L n^{a_L} ≥ max(N(L), m_L)` y `log n > 2(D+1)c/a`.
- `λ₀` puede depender de `L` y acercarse a 1 (p. ej. `λ₀ = 1 + 1/L`): sólo crece `D`, y con él el
  umbral de `n`.
- Lo que **no** se puede: `ε` dependiente del orden actual del host sin cota uniforme (C3 §2), ni
  `p`, `σ` dependientes de `|H|`.

---

## 5. Spread libre: dónde se rompe, y el Teorema B

### 5.1 El mecanismo (Probado como cuenta del esquema)

Sin cláusula de spread, tras un descenso sólo se sabe `spr(G) ≤ |G| − 1`. Una fase de contracciones
que parte de tamaño `m` y spread `≤ m` puede necesitar `log m/log(1/θ)` pasos y deja tamaño `m^{a}`.
Si el descenso llega **al final** de una fase (host de spread 2) y reinicia el spread, la fase
siguiente vuelve a elevar a la `a`. Con `d` descensos: exponente `a^{d+1}` en vez de `a`.

Entonces el piso de Ramsey dice `λ₀^d ≤ K/(c₀·a^{d+1})`, es decir `(λ₀ a)^d ≤ K/(c₀ a)`:
**si `λ₀·a ≤ 1` no acota `d`.** Cada macro-paso «descenso + fase» multiplica `λ` por `1/(λ₀a) ≥ 1`:
el descenso no baja el potencial normalizado, lo sube. La trayectoria escalar
`log|H| ≈ a^{d+1} log n`, `F = K log n/λ₀^d` es consistente con monotonía y Ramsey para todo `d`, y
cae por debajo de `x = K/L` (donde salir de clase ya no contradice nada) para **cualquier** `L`.

**Medido (`C_presupuesto.jl`, tablas 2):** con `ε = 0,25`, `λ₀ = 2` (`λ₀a = 0,644`), `K = 2`: el
adversario gana con `L = 10³` desde `log₂ n = 10³`, y con `L = 10⁹` desde `log₂ n = 10⁶` (12–17
descensos). Con `λ₀ = 3` (`λ₀a = 0,966`) igual. Con `λ₀ = 4` (`λ₀a = 1,288`) los descensos se
estabilizan en 5, `x → a⁶ = 0,001113`: gana contra `L = 10³` (`K/L = 0,002`), pierde contra `L = 10⁹`.

**Alcance.** Es un adversario **escalar**: muestra que la prueba por presupuesto no existe para
EST sin cláusula de spread cuando `λ₀ a ≤ 1`. No exhibe grafos, y no puede: sería ¬#82.
Que el fenómeno es real en grafos (un host de spread chico con inducidos grandes de spread grande)
está en el repo: testigo de A_primos, `Q6` primo de spread 2 dentro de un host 10-regular de orden 19;
en general, todo blow-up **balanceado** de un cociente irregular (`P3[I_n, I_{2n}, I_n] = K_{2n,2n}`).

### 5.2 Teorema B

**EST_libre(L):** como EST_σ(L) pero la rama 2 sin la condición de spread.

**Teorema B (Reducción; Probado, sin gate).** Supongamos (Q-cl) y que para todo `K` existe `L`
tal que EST_libre(L) vale con `a = a_L < 1`, `λ₀ = λ₀(L)` y

    λ₀·a > 1,      L·a^{D_B+1} > K,      D_B := ⌊ log(2K/c₀) / log(λ₀ a) ⌋.

Entonces #82.

**Prueba.** Fases: la fase `j` empieza en `G_j` (resultado del descenso `j`; `G₀ = G`), de orden
`m_j`, con `spr(G_j) < m_j`. Un host no terminal de la fase `j` tras `t` contracciones cumple
`θ^t m_j > 1`, luego `ρ^t = θ^{t(1−a)} > m_j^{−(1−a)}` y su orden es `> m_j^{a}`. Así
`m_{j+1} ≥ m_j^{a}/p` y por inducción `log m_j ≥ a^j log n − c'`, `c' = log p/(1−a)`.
Si hubiera descenso `D_B+1`: `c₀(a^{D_B+1} log n − c') ≤ F(G_{D_B+1}) ≤ K log n/λ₀^{D_B+1}`, o sea
`(λ₀a)^{D_B+1}(1 − c'/(a^{D_B+1} log n)) ≤ K/c₀`; pero `(λ₀a)^{D_B+1} > 2K/c₀`: falso para
`a^{D_B+1} log n ≥ 2c'`. Luego `≤ D_B` descensos y todo host cumple
`log|H_i| ≥ a^{D_B+1} log n − c' − log(1/ρ)`. Salidas (X) y (T) como en U, con `L a^{D_B+1} > K`. ∎

**Corolario B1.** Si EST_libre(L) vale para todo `L` grande con **constantes** `ε₀`, `λ₀`
independientes de `L` y `λ₀·log₂(1+ε₀) > 1` (`p(L)`, `N(L)` arbitrarios), entonces con Q sale #82.
(`D_B` depende sólo de `K`; se elige `L > K·a₀^{−(D_B+1)}`.) Ejemplos: `ε₀ = ½, λ₀ = 2`
(`λ₀a = 1,17`); `ε₀ = 1/6` (retención 7/12), `λ₀ ≥ 5`; `ε₀ = ¼`, `λ₀ ≥ 4`.

**Corolario B2 (régimen `ε → 0`).** Con `λ₀(L)·a_L ≥ κ₀ > 1` (el descenso divide `F` por **más
que `1/a_L ≈ ln 2/ε(L)`**) la condición es, a grandes rasgos, `log²(1/a_L) = o(log L)`:
`ε(L) ≥ exp(−c√log L)`. Mucho más exigente que `L·ε(L) → ∞`.

**Lectura.** B no contradice el filtro del 10/10: en `H_r(G)` la rama 1 falla para `ε > 2/r`, pero la
rama 2 vale con `λ₀ = 2r`. En la barrera, `λ₀·ε ≈ 4`: el intercambio de `H_r` está **en la escala
exacta** `λ₀ ~ 1/ε` que pide B2. No se afirma que B1 o B2 sean plausibles; son las únicas formas de
EST sin cláusula de spread para las que hay prueba.

---

## 6. Las familias-obstrucción, con cuentas exactas (punto 4)

**Lema de sustitución (Probado; K19 del repo más la cota inferior).** Para todo cociente `Q` y todo
`G` de orden `n`: `F(Q)·F(G) ≤ F(Q[G]) ≤ |Q|·F(G)`.
*Superior:* en un regular inducido de `Q[G]` los grados externos son constantes en cada módulo, así
que su traza en cada módulo es regular en `G` (K19). *Inferior:* si `W` induce un `d`-regular en `Q`
y `U` un `e`-regular máximo en `G`, la copia de `U` en cada módulo de `W` tiene grado `d|U| + e`.

En todas, el descenso es **una copia de `G`** (un módulo): `p = |Q|`, `λ₀ ≥ F(Q)`, `spr(G) = s_G`.

| Familia `H` | `|H|` | `spr(H)` | `F(H)/F(G)` | Rama 1: halving `θ = ½` | Rama 2: `G`, `p`, `λ₀` | Spread en el descenso | Paso no-halving `(ρ, θ)`, exponente `a` |
|---|---|---|---|---|---|---|---|
| `H_r(G) = P4[rG, K_r[G], K_r[G], rG]`, `N = rn` | `4rn` | `2N − n + s_G` | `∈ [2r, 4r]` | retención `∈ [½, ½ + 1/r − 1/(rn)]`: `ε ≤ 2/r`. **Falla** para `ε(L) > 2/r` | **vale siempre**: `p = 4r`, `λ₀ = 2r` | **baja**: `s_G/spr(H) < 1/(2r)`; `σ = 1` | dos puntas `2rG`: `ρ = ½`, `θ < 1/(2r)`, `a > 1 − 1/log₂(2r)` (`r=2`: `½`; `r=1`: sólo `> 0`) |
| `Q_t[G]` (altos `K_t`, bajos `I_t`, cruce `t/2`-regular) | `2tn` | `(t−1)n + s_G` | `∈ [t, 2t]` | retención `∈ [½, ½ + (2+σ₂)/t)`; Walsh: `ε = O(t^{−1/2})` | **vale siempre**: `p = 2t`, `λ₀ = t` | **baja**: `< 1/t`; `σ = 1` | bajos `tG`: `ρ = ½`, `θ < 1/t`, `a > 1 − 1/log₂ t` |
| `Q4[R_r[G]]`, `k = 4^r − 1`, `T = R_r[G]` | `8kn` | `3kn + s_G` | `∈ [4k, 8k]`; `F(T) = k·F(G)` exacto | retención `→ 7/12` (`k ≥ 15`, `n ≥ 4k²`, CIERRE): **vale** con `ε → 1/6` (`ε ≥ 0,02` ya en `k = 15`) | **vale**: `p = 8k`, `λ₀ = 4k` | **baja**: `< 1/(3k)`; `σ = 1` | bajos `4T`: `ρ = ½`, `θ < 1/(3k)`, `a > 1 − 1/log₂(3k) ≥ 0,81` |
| `J ⊔ (J∨J)` | `3n` | `n + s_J` | `∈ [2, 3]` | **vale**: el join retiene `2/3`, `ε ≥ 1/3`, para todo `J` | **vale**: `p = 3`, `λ₀ = 2` | **baja**: `s_J/(n+s_J) < ½`; `σ = 1` | el join: `ρ = 2/3`, `θ < ½`, `a > 0,415` |
| `(J∨J) ⊔ kJ` | `(k+2)n` | `n + s_J` | `∈ [k+1, k+2]` | **vale**: `kJ` más un lado del join, `(k+1)` copias disjuntas, retención `(k+1)/(k+2)`, `ε ≥ k/(k+2) ≥ 1/3` | **vale**: `p = k+2`, `λ₀ = k+1` | **baja**: `< ½`; `σ = 1` | las mismas `k+1` copias: `ρ ≥ 2/3`, `θ < ½`, `a > 0,415` |

**Derivaciones que no estaban escritas.**
- `H_r`: grados `N + d_G(v)` en puntas y `3N − n + d_G(v)` en centros (coincide con la consulta).
  `F(H) ≥ 2r·F(G)` por las dos puntas (`2r` copias disjuntas) o por `K_{2r}[U]` en los centros; `FACTORY.md` usaba `≥ r·F(G)` y la consulta `≤ 4r·F(G)`. Las puntas son admisibles:
  `s_G ≤ ⌊(2N − n + s_G)/2⌋ ⟺ s_G ≤ (2r−1)n`.
- `Q_t`: `F(H) ≥ t·F(G)` por los bajos o los altos. Bajos admisibles: `s_G ≤ (t−1)n`.
- `R_r` es `(k+1)/2`-regular, luego `F(R_r) = k` y `F(T) = k·F(G)` exacto; `F(Q_4) = 4` (fuerza bruta).
- `(J∨J)⊔kJ`: las `k` copias y **un** lado del join son `k+1` copias disjuntas de `J`: spread `s_J`,
  admisible porque `s_J ≤ ⌊(n+s_J)/2⌋`. Esta familia **no** resiste el halving.

**Tamaño de `p` dentro de la clase `L`.** `F(H) ≥ F(Q)·c₀ log n` y `F(H) ≤ L log(|Q|n)`. Si
`n ≥ |Q|`: `F(Q) ≤ 2L/c₀`, o sea `r ≤ L/c₀`, `t ≤ 2L/c₀`, `k ≤ L/(2c₀)`, `k+1 ≤ 2L/c₀`. Sin esa
condición (`n ≥ 2`), `F(Q) = O(L log L)`. En todos los casos `p = |Q| = O(L log L)`: polinomial en
`L`, aunque el Teorema A no lo necesita.

**Verificación (Medido, `C_familias.jl`):** fuerza bruta sobre **todos** los subconjuntos, todos los
`G` etiquetados de orden `n`: `H_r` con `(r,n) ∈ {(1,2),(1,3),(1,4),(2,2),(2,3),(3,2)}`; `Q_t` con
`(t,n) ∈ {(2,2..4),(4,1..3),(6,2)}`; `R_1[G]`, `n ≤ 4`; `Q4[R_1[K_1]]` (24 vértices);
`J⊔(J∨J)`, `n ≤ 5`; `(J∨J)⊔kJ`, `k ≤ 4`. Se chequean spread, las dos cotas de `F`, la admisibilidad
del selector y que el spread baja en el descenso: **2267 chequeos, 0 fallas**. Halving óptimo exacto
de `H_r`: máximos `10/16`, `16/24`, `14/24` para `(2,2)`, `(2,3)`, `(3,2)` — coinciden con la fuerza
bruta de la revisora del 10/10. `F(H)/F(G)` toca `2r` en casi todos y llega a `2,33·` en `(1,4)`:
la cota inferior es ajustada y la superior no se alcanza en estos tamaños.
⚠ Tamaños chicos: confirman las **identidades**, no dicen nada asintótico del halving.

**Lectura de la tabla.** EST_σ vale en las cinco con `σ = 1`. En `H_r` y `Q_t` (las dos que son
obstrucción real a `θ = ½`) la rama que vale es la 2; en las otras tres valen las dos. En ningún
caso el descenso sube el spread: en una sustitución con cociente irregular `spr(H) ≥ n > s_G`.

---

## 7. Comparación con lo ya probado (punto 5), sin adornos

1. **Como teorema, A no es un caso particular de C3 §3: es al revés.** `P_L[ρ,θ] ⟹ EST_σ(L)`
   (rama 2 nunca usada), y la condición es la misma, `sup L·a_L = ∞`. La hipótesis de A es
   estrictamente más débil y la conclusión es igual. Lo nuevo: se admiten pasos que no contraen el
   spread (`σ ≥ 1`), pagados con `F`.
2. **Como idea, es el mismo presupuesto con un término telescópico más** (`β log F`), acotado por
   Ramsey más retención de potencia. No hay mecanismo nuevo. El Teorema U lo dice con una línea.
3. **P_L con parejas variables por host** (el «Abierto: otras parejas» de `FACTORY.md` §1) es U con
   `β = 0`: cada host elige su `(ρ_H, θ_H)` con `a(ρ_H, θ_H) ≥ a_L`, con `θ_H` medido contra `spr⁺`.
   **Reducción Probada** por U; no estaba escrita en C3, que fija la pareja por `L`.
4. **Las cinco familias no distinguen EST de «P_L variable».** Todas admiten un paso `(ρ,θ)` con
   exponente uniforme (`≥ 0,415`; `→ 1` en `H_r`, `Q_t`, `Q4[R_r]` al crecer el cociente): quedarse
   con los módulos de grado bajo. La observación de partida de la factory («el host que resiste el
   halving contiene un `G` con `λ/r`») tiene una explicación más barata: **el host que resiste el
   halving admite un paso de media retención que contrae el spread por `2r`**. El filtro del 10/10
   es una barrera contra `θ = ½`, no contra el esquema de C3 con `θ` libre. El descenso a **una**
   copia (`ρ = 1/(4r)`, `θ < 1/(2r)`) no es un paso `(ρ,θ)` válido (`a < 0`); el de `2r` copias sí.
5. **Dónde el potencial agrega algo de verdad.** En un host de spread `s`, todo paso tiene
   `θ ≥ 1/s`. Con `s = O(1)` la libertad de `θ` desaparece: P_L variable exige retención
   `≥ s^{−(1−a)}`, que con `s = 2` es halving puro. Ahí la única moneda extra es `F`, y el Teorema A
   la acepta con `σ = 1` (spread igual). El candidato natural a obstrucción de ese tipo es
   `T = R[G]` con `R` **regular** y `s_G` chico: `spr(T) = s_G`, `F(T) ≥ F(R)F(G)`, descenso a `G`
   con spread **igual**. Que `R_r[G]` resista el paso `2 → 1` es **Abierto** (B §14 sólo acota el
   selector X/Y en `Q4[T]`). Es el experimento que separaría EST de P_L variable.
6. **Lo que la reducción no hace:** no dice que EST sea más fácil que #82 (si #82 vale, EST es
   vacía); no toca Q; no dice nada restringido a inducidos de primos más allá de (U3).

---

## 8. Recomendación de enunciado para la ola 2

Reemplazar la EST de `FACTORY.md` §2 por:

> **EST_σ.** Para cada `L` existen `ε(L) > 0`, `λ₀(L) > 1`, `p(L)`, `σ(L)`, `N(L)`, con
> `sup_L L·ε(L) = ∞`, tales que todo `H` con `|H| ≥ N(L)`, `F(H) ≤ L log|H|`, `spr(H) > 1` tiene
> (1) `S`, `|S| ≥ (1+ε(L))|H|/2`, `spr(H[S]) ≤ spr(H)/2`; o
> (2) un inducido `G`, `|G| ≥ |H|/p(L)`, `F(G) ≤ F(H)/λ₀(L)`, **`spr(G) ≤ σ(L)·spr(H)`**.

Cambios respecto de la forma de trabajo: (a) cláusula de spread en (2), **obligatoria**;
(b) `λ₀` puede depender de `L`; (c) `p(L)` sin restricción; (d) `sup`, no `lim`; (e) la rama (1)
puede generalizarse a cualquier `(ρ_H, θ_H)` con `a ≥ a_L`.
El criterio de refutación de `FACTORY.md` §2 debería agregar «o con ese inducido pero
`spr(G)/spr(H)` no acotado en `L`».

## 9. Abiertos que deja este frente

- **(Abierto)** ¿Existe, bajo ¬#82, una familia de spread `O(1)` con paso `s → ⌊s/2⌋` de retención
  `≤ ½ + O(1/L)` y descenso sólo con spread mayor? Sería la obstrucción a EST_σ (no a EST_libre).
- **(Abierto)** Halving óptimo de `R_r[G]` (cociente regular): §7.5.
- **(Abierto)** ¿Vale la implicación «EST_libre ∧ Q ⟹ #82» con `λ₀a ≤ 1` por otro esquema? El
  adversario escalar sólo descarta el presupuesto.
- **(Sin hacer)** Gate con instrumento propio de U, A, B y de la columna «rama 1» de la tabla, que
  cita cotas de otras notas sin gate (7/12 de CIERRE; `½+1/r` de la consulta del 10/10).

## 10. Registro de cómputo

| Script | Qué mide | Resultado |
|---|---|---|
| `codigo/factory_2026-11-11/C/C_presupuesto.jl` → `C_presupuesto.log` | adversario escalar exhaustivo (spread controlado y libre), condición de B, tabla `τ` | 0 violaciones sobre umbral; spread libre: gana sii `λ₀a ≤ 1` o `L a^{d+1} ≤ K` |
| `codigo/factory_2026-11-11/C/C_familias.jl` → `C_familias.log` | identidades de las cinco familias por fuerza bruta, ≤ 24 vértices | 2267 chequeos, 0 fallas |

Corridas de segundos a ~2 minutos, en local, Julia 1.12.6 sin paquetes. Sin procesos vivos.
En la tabla «spread libre» el valor `x` del voraz al ganar puede quedar por debajo del exhaustivo
porque salta varios halvings de una vez y cruza `K/L` sin detenerse en el cruce; el veredicto
(gana/pierde) coincide en todas las filas exhaustivas.
