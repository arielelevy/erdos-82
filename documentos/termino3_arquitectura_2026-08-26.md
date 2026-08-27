# El término (3), partido en dos: la arquitectura (3a)+(3b) con insumos nombrados

> **Qué es esto (26/08, última iteración de la jornada).** El único ítem de investigación
> de la vara (`eslabon2_forma_final` §2.3) atacado estructuralmente: se parte en una parte
> **simétrica en perfiles** (3a) — que es la MISMA maquinaria colapso+tilt ya probada, un
> nivel arriba — y una parte de **aristas** (3b) — que está medida y cuyo blanco son las
> cotas espectrales que Gate 3 §8 ya derivó DESDE RAMSEY. Etiqueta global:
> **ARQUITECTURA** (programa con insumos existentes nombrados), no prueba.

## 1. La partición

Por celda, con `W̄(c)` = probabilidad de ventana del ensemble dado el multiconjunto de
perfiles `c` (los 16 tipos), y `Δ(R) := W(R) − W̄(perfiles(R))`:

```
T  =  T_null + T_Δ ,     T_null = Σ_R χ(R)·W̄(c(R)) ,     T_Δ = Σ_R χ(R)·Δ(R)
```

`T_null` es exactamente lo que `vara_1r_percelda.py` predice con cero parámetros; `T_Δ` es
lo que el host agrega por su estructura de aristas más allá de los perfiles. **Medido**:
en gnp `T_Δ ≈ 0` (med/pred mediana `1,01`, corr `0,901`); en twin `T_Δ` = el excedente
(mediana `1,21`, hasta `1,44×`).

## 2. (3a): `T_null` colapsa con la MISMA maquinaria — el colapso es multiclase

Agrupando `R` por conteos de perfil `c`, `Σ_{R tipo c} χ(R) = Π_p K_{c_p}^{(M_p)}(m_p)`
(familia libre por clase), y

> **Colapso multiclase — Probado (misma generatriz de 2 líneas) + verificado en enteros
> (251/251, `J = 4,6,8`, `codigo/vara_colapso_multiclase.py`):**
> `Σ_{Σc=s} Π_p K_{c_p}^{(M_p)}(m_p) = K_s^{(k)}(w)` para CUALQUIER número de clases.

⟹ si `W̄(c)` fuera producto-tilt en `c`, `T_null` colapsa al Krawtchouk global en
`p(x) = #{u : x_u = −1}` — chico en la rama `x`-insesgada. **Es el análogo exacto de (n1)
un nivel arriba**: lo que falta es el tilt de `W̄(c)` (MW para la probabilidad de ventana
dado el perfil — mismo género que `vara_8b_cita`) y el error aditivo sobre la envolvente
L¹ multiclase. La degeneración (soporte de `x` concentrado en pocas clases de perfil, o
`m_p` extremos) es un sesgo `(H)` del host en `(J₀,a,b)` ⟹ **rama boost**.

## 3. (3b): `T_Δ` contra las cotas espectrales que Ramsey YA da

El blanco: `E_celdas[|T_Δ|²]` expande en estadísticas 4-punto del host (correlaciones de
paridades de aristas contra el carácter), que se contraen contra normas del tipo
`(B²)_uu` y `‖B‖_F²` — **exactamente las dos cotas que Gate 3 §8 derivó de Ramsey solo**
(Lema `lem:E0`, `q = Ω(1/(C log C))` de Erdős–Szemerédi). La conexión con la energía
aditiva de `vara_1r_eta` §4 es la misma moneda: `T_Δ` grande ⟹ cuádruplas/energía ⟹
rango bajo ⟹ rama B/boost.

⚠ **Lo que falta acá es el lema de contracción** (escribir la expansión de `|T_Δ|²` y
verificar que los kernels que salen son los de `lem:E0`), y NO está hecho ni esbozado con
constantes. Es el corazón técnico restante.

### 3bis. (3b) avanzado (madrugada 27/08): la identidad simétrica exacta, y el residuo en su mínima expresión

Promediando sobre celdas (`J₀` uniforme de tamaño `w`), para `D = RΔR′ ≠ ∅` y
`s_i := (−1)^{⟨1_D, r_i⟩}` (signos por FILA del host):

```
E_{J₀}[χ(R)χ(R′)]  =  E[Π_{i∈J₀} s_i]  =  e_w(s)/C(m,w)  =  K_w(N_D; m)/C(m,w)
```

**EXACTO** — es el Contraste de `TD_reparacion` §3 (Probado) aplicado a las filas — con
`|·| ≤ (|1−2N_D/m| + O(w²/m))^w`. Es decir: **el par `(R,R′)` entra suprimido por la
`w`-ésima potencia del sesgo (H) del host en la frecuencia `D`**.

⟹ si `Δ` no dependiera de `J₀`:
`E_celdas[|T_Δ|²]/den² ≤ 2/den (diagonal = piso) + C²·max_{D≠∅}|1−2N_D/m|^{w−O(1)}`, y
**bastaría `max_D |1−2N_D/m| ≤ 0,88`** — una cota `O(1)` de sesgo, MUCHO más débil que el
umbral del boost (`t ≈ 0,1`): margen brutal para la dicotomía.

⚠ **El residuo real, en su mínima expresión**: `Δ(R; J₀)` SÍ depende de `J₀`, pero SOLO a
través de los conteos `(|N(u)∩J₀|)_u` (los grados hacia `J₀` — funciones SIMÉTRICAS de
las filas de `J₀`), mientras el carácter es el XOR tope (antisimétrico). La estrategia:
expandir `Δ` en la base de Krawtchouk/hipergeométrica de los conteos; cada coeficiente
aparea el carácter tope contra momentos mixtos de filas ⟹ otra vez sesgos `f_D` con
órdenes corridos. **El apareamiento «simétrico ⊥ tope» es el mismo objeto de siempre, una
capa arriba, y ahora con la supresión `f^w` exacta ya ganada para la parte libre.**

## 4. Estado del término (3) tras esta nota

```
particion T = T_null + T_Δ                      DEFINIDA; medida (percelda: gnp/twin)
(3a) colapso multiclase                         PROBADO + 251/251
(3a) tilt de W̄(c) + envolvente                 ABIERTO — analogo de (n1), genero MW
(3a) degeneracion => (H) => boost               IDENTIFICADO (rama construida)
(3b) contraccion de |T_Δ|² contra lem:E0        AVANZADO (§3bis): la parte libre quedo
                                                EXACTA (supresion K_w(N_D)/C = f_D^w, y
                                                basta sesgo O(1) <= 0,88 — margen brutal
                                                vs boost); residuo: la J₀-dependencia de
                                                Δ via conteos (simetrico ⊥ tope, una
                                                capa arriba). ABIERTO pero angosto.
```

⟹ el «único ítem de investigación» dejó de ser un enunciado monolítico: es **dos lemas
concretos** ((3a)-tilt y (3b)-contracción), cada uno con su insumo ya existente en el repo
(MW-cita y lem:E0 respectivamente). Ninguno probado — pero ambos del mismo género que los
que hoy sí cayeron.
