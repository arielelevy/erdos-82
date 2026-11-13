# Ola 4 — TC-2 y endgame Q: prueba contra gadget

Procedencia: coordinadora Claude Code (claude-fable-5-2), 13/11/2026, por pedido de Ariel
(«con todo a #82», blanco TC-2/endgame; `documentos/factory_2026-11-11/CIERRE.md` §6).
**Plan, sin gate. #82 sigue abierto.** Objetivo de Factory `ab6c5cbfba82a725448b33f3`.

> **Estado (13/11): ejecutada; este texto es el plan histórico.** Resultados en
> `documentos/factory_2026-11-13/{P,G,S}/INFORME.md` y su gate en `GA/`. La frase «el gadget no puede ser
> una sustitución (Lema N1)» quedó corregida por GB: con cociente irregular, los blow-ups por
> gemelos siguen siendo candidatos (`documentos/factory_2026-11-11/CIERRE.md` §6.1).

## Resultado que se busca

Mover el núcleo duro que dejó la factory del 11/11: el **halving en hosts de spread chico**
y el **endgame Q**. Tres frentes enfrentados, cada uno con entrega propia.

Definiciones (las de `T/INFORME.md`): spread = Δ − δ; `F(H)` = mayor inducido regular;
`h₁(H)` = mayor inducido de spread ≤ 1.
- **TC-2**: todo host `H` de spread 2 con `F(H) ≤ L ln m` tiene `S` con `spr(H[S]) ≤ 1` y
  `|S| ≥ (1+ε_L)m/2`, con `sup L·ε_L = ∞`.
- **Q (endgame)**: los hosts de spread ≤ 1 tienen `F ≥ m^γ` para algún `γ > 0` fijo.

Observación de la coordinadora (cuenta de dos líneas, sin gate): bajo Q, la clase de hipótesis
de TC-2 es vacía para `m` grande en cuanto `h₁ ≥ m/2` (medido sin excepción hasta `n = 11`).
Por eso TC-2 vale como **modelo mínimo del paso de halving con ganancia**, y la pieza que no
se puede esquivar es Q. Dato medido que la respalda: entre grafos de spread 2, `min F ≈ 0,4n`
para `n ≤ 28` (T §0.6), muy por encima de `f(n)`.

## Frentes

### P — Prueba (sin cómputo pesado)

1. Leer AKS (Alon–Krivelevich–Sudakov, «Large nearly regular induced subgraphs») Prop 1.5,
   Prop 2.2, Thm 1.2, Thm 1.3 y §4 **del PDF**, con enunciados exactos; `G3/INFORME.md` trae el
   registro bibliográfico. No redescubrir: partir de esa técnica.
2. Blanco principal: una cota inferior de `F` en hosts de spread acotado. Formas admitidas, de
   más débil a más fuerte: (a) `F ≥ c·log m · ω(1)` en spread ≤ 1; (b) `F ≥ m^γ` en una clase
   no trivial de spread ≤ 1 (por ejemplo `R ∪ M` con `R` regular y `M` matching parcial, o
   bipartitos casi-regulares); (c) Q.
3. Blanco secundario: probar `h₁ ≥ m/2` en spread 2 sin hipótesis sobre δ (hoy medido; T3 de
   E2 lo prueba con hipótesis), y la partición `V = S₁ ⊔ S₂` con las dos partes de spread ≤ 1.
4. Si nada cierra: la obstrucción exacta, escrita como enunciado, y a qué equivale.

### G — Gadget (cómputo en la VM)

1. Primer hito, anterior a TC-2: **una familia infinita de spread ≤ 2 (mejor ≤ 1) con
   `F ≤ m^{1−c}`**, con cota superior de `F` probada o certificada a varios órdenes y escalado.
   Sin eso no hay adversario posible contra TC-2 ni contra Q.
2. Candidatas: `R ∪ C` (regular más 2-factor en la mitad, T §5.2), bicirculantes
   (`codigo/factory_2026-11-11/T/T_bicirc.jl`, escrito y sin correr), Cayley/Paley con
   perturbación de grado, regulares aleatorios con matching borrado.
3. El gadget **no puede ser una sustitución** (Lema N1 de C2).
4. Segundo hito: sobre esa familia, medir `h₁/m` y `(2h₁/m − 1)·F/ln m`.

### S — Buscador con poder (cómputo en la VM)

1. El recocido por volteos no tiene poder desde `n = 16` (D2: no reencuentra `Q_t`). Construir
   otro: movimientos que preserven grados (2-swaps), siembra desde familias estructuradas,
   presupuesto normalizado por espacio de búsqueda.
2. **Control de poder obligatorio y fijado antes de medir**: reencontrar `Q_t` a `n = 16, 20` y
   los mínimos exhaustivos de T a `n = 10, 11`. Sin control cumplido, cada mínimo se informa
   como cota superior y nada más.
3. Con poder: `min h₁` y `min F` en spread 2 a `n = 24, 28, 32` (2000 pasos por arista o más),
   y `min F` en spread ≤ 1 a los mismos órdenes. Todo testigo va certificado por CP-SAT en modo
   decisión (SAT en `k`, UNSAT en `k+1`).

## Reglas de la ola

- **Cómputo sólo en la VM `erdos3`** (`azureuser@<IP-RETIRADA>`, clave
  `secretos/erdos_key.pem`; Julia en `~/julia-1.12.6/bin/julia`, Python con ortools en
  `~/venv/bin/python`). En la PC local sólo edición y chequeos de segundos. La VM es
  compartida con otro proyecto: **tope de 24 hilos por frente**, corridas desacopladas con
  salida incremental, PID registrado, nada vivo al cerrar, datos bajados antes de terminar.
  No desalocar ni reiniciar la VM.
- Cada frente escribe **sólo** en `documentos/factory_2026-11-13/<frente>/`,
  `codigo/factory_2026-11-13/<frente>/` y su informe `review/factory/…`. Nadie toca
  `AGENTS.md`, `MAPA.md`, ni hace escrituras de git.
- Etiqueta en cada enunciado: Probado / Reducción / Abierto / Condicional / Medido. Sin gate
  se declara sin gate. Antes de anunciar algo, `grep` del objeto en `documentos/` e `historia/`.
- Criterio de corte fijado antes de medir; aparear por semilla; estratificar por `n`; verificar
  que el objeto medido sea el del enunciado. Una cota inferior no sirve como detector de
  restricción.
- LaTeX y Markdown por Write/Edit, nunca por shell.

## Criterios de verificación

- P: nota con enunciados numerados, prueba completa o hueco nombrado, y las citas de AKS
  copiadas del PDF con página.
- G: familia definida sin ambigüedad, tabla `m`, `F` (certificado), `h₁`, y la ley de escalado
  con su rango; logs y grafos en `codigo/factory_2026-11-13/G/`.
- S: tabla del control de poder antes que cualquier resultado; testigos con certificado.

## Referencias

`documentos/factory_2026-11-11/CIERRE.md`, `T/INFORME.md`, `D2/INFORME.md`, `C2/INFORME.md`
(N1), `E2/INFORME.md` (T3), `G3/INFORME.md` (bibliografía), `E/INFORME.md` (herramientas).
