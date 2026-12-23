# Erdős #82 · revisión de Charroin v0.1 frente a Levy v2

14/12/2026 · Objetivo `53b93a1e3d57de7790763538` · Dictamen de un frente, pendiente de revisión independiente.

**4.1 en las escalas de la v2 tiene una deducción corta** por conteo regular y Jensen (§3 de este informe). La prueba más precisa del borrador, §§2.1–2.3, también pasa el cotejo asintótico. Retiraría la garantía de tamaños chicos. **4.3 tiene huecos con arreglo.** En particular, la uniformidad relativa de la Proposición 3.5 sobre una semirrecta es falsa. El uso sólo exige un compacto. En §5 dejo una segunda vía para la cota (5) que evita la suma theta y el cálculo racional de cumulantes. Son cuentas de esta revisión, sujetas a control independiente.

**Condicional.** Con esas estimaciones, el armado de orden √n es consistente. El parámetro decisivo es el margen exponencial de la diagonal del segundo momento. La constante universal de la Conjetura 1.3 de Levy y el problema determinista #82 quedan **Abiertos**. El borrador sigue **sin validar**.

## 1. Fuentes fijadas

Cito **C** por página impresa de `paper.pdf` y numeración de `paper/main.tex` del [commit 78491047e88514d6b1db773ca35cff3bef85abe3](https://github.com/FrancoisCharroin/levy-regular-induced-subgraphs/tree/78491047e88514d6b1db773ca35cff3bef85abe3). Las copias están en `.temp/charroin-78491047/`. Cotejé los identificadores de objeto Git con esa revisión.

| Archivo | SHA-256 local | Objeto Git |
|---|---|---|
| C, `main.tex` | `fa52b39661159aab8670f78c97fc97d85c964349e321e2677b90394fa34ed8e7` | `5b85c5ab1ae38003df8b2cf3139b947fd5a8d809` |
| C, `paper.pdf` | `4fd07827363cb765872978a7ccbbf88117a530f7bf0586eb1445e7a678222063` | `5e662ad70a39ad8a97988168afefa8a8c26ebee4` |
| **V**, `levy_v2_arxiv.tex` | `7d61196461f03a7eb0dd4318fc28bdc70960ea51e96592e341bb5612f477fba7` | `a9b25fef8d8ee3f765d85e19bd760380aa22c437` |

V es el miembro `regular_induced_typebased.tex` de `paper/publicados/arxiv/erdos82_arxiv_v2.tar.gz`, SHA-256 `88aa5a95fa1fe7fe6cc64cd3a5d6635e6c6bd80c9f75564478cc6357b17ddc1d`. Coinciden el objeto del miembro y el de la copia. Usé el envío v2 de arXiv:2608.08169, fechado 14/08, y excluí la edición posterior.

**IM** y **BH** son los PDF de `documentos/objetivo_2026-11-13/A/pdf/`, respectivamente `IsaevMcKay2018_1604.08305.pdf` (v4) y `BarvinokHartigan2013_1003.0356.pdf` (v3). Tomé la crítica de la correspondencia indicada, `documentos/correspondencia_DM_2026-08.md`, entrada del 12/08, y de V, Obs. 4.2 y 4.4. No cotejé el adjunto original de once páginas. V, líneas 535–556 y 676–690, identifica el problema de las variaciones de una arista, los logaritmos potencialmente infinitos y el cambio de probabilidades al cambiar S. C usa la integral conjunta y los pesos inversos de V.

## 2. Qué exige V y qué dicen (1), (2) y el Teorema 1.2 de C

V, líneas 8–16, comparte el contador de teoremas por sección. En V §4 cuento hipótesis, observación, hipótesis, observación, proposición, observación, dos lemas y lema hipergeométrico antes de la observación asintótica.

| Referencia de C | Cotejo con V |
|---|---|
| p. 2, Def. 1.1 → V Def. 1.2, `def:model`, 83–87 | Núcleo simétrico fijo con valores en [p₀,1−p₀], tipos uniformes independientes y aristas independientes dados los tipos. C explicita la métrica ℓ¹ y adelanta L>0, que V exige desde la conjetura y el teorema. Para las constantes usar esa misma métrica. |
| p. 2 → V Conj. 1.3 y Teor. 1.4, 98–125 | Correctos el objetivo (√(2e)−o(1))√n y la conclusión condicional n^(1/2−ε), 0<ε<1/8. |
| p. 2, (1) → V Hip. 4.1, `hyp:llt`, 502–511 | Coincide en contenido. Existen c,C>0 sólo de p₀. Con probabilidad 1−o(1) sobre los tipos, para **todo** S de tamaño y en B, tomar el menor entero t≥μ̄ con yt par. Se pide P(grado común t dado x) ≥ (c/√y)^(y−1) exp(−C Σ(t−μᵤ)²/y). |
| p. 2, (2) → V Hip. 4.3, `hyp:cor`, 526–533 | Coinciden el cociente ≤ (1+o(1)) exp(Cκ²/y), los pares de tamaño y, 2≤κ≤y/√log n y A de **cualquier grado**. Falta en C la cláusula de probabilidad 1−o(1) sobre los tipos. La transcripción no es literal. |
| p. 28 → V Lema 4.8, `lem:bigoverlap`, 625–649 | La potencia citada es correcta. La cota completa, tras dividir por P(A_S dado x), es y(C₁/√κ)^(y−κ), incluso en κ=y. |
| pp. 3 y 13 → V Obs. 4.10, 747–752 | Referencia imprecisa. Trata el carácter asintótico y la lentitud de la convergencia. El corte lo fija 4.3, lo explica 4.4 y lo usa la demostración, líneas 669–674. |

En C p. 3 se condiciona a **cualquier** realización. Si y→∞ y w=O(y^(−1/2)), el menor t de V dista menos de 2 de μ̄ y entra en el intervalo de (3)–(4). En V, w=n^−1/4 e y=⌈n^(1/2−ε)⌉ dan yw²→0. Eventualmente 1/√log n≤1/4. Dividir el exponente de (5) por κ²/y da a lo sumo 0,52/√log n+C₁/y+C₂yw². Así, **si se justifica 1.2**, implica ambas hipótesis de V a las escalas requeridas. El error debe ser uniforme antes de promediar. No hay unión probabilística sobre todos los S. Fijo p₀,L y una cota de w√y al tomar límites.

## 3. Literatura y una vía independiente para 4.1

**Reducción propia a BH, Teorema 1.4, pp. 2–4, (1.3.1)–(1.4.2).** Para δ fijo en (0,1/2), secuencia D de suma par cuya matriz z de máxima entropía tiene entradas en [δ,1−δ], BH cuenta grafos simples con D mediante

    |G(D)| = (1+o(1)) 2 exp(H(z)) exp(−μ/2+ν) / ((2π)^(y/2) √det Q).

Q es la covarianza de grados bajo z, μ=E f² y ν=E h según (1.3.2). El último factor exponencial está entre constantes positivas de δ. Para precisión ε≤1/2 basta y≥(1/ε)^γ(δ). La fórmula cuenta grafos. En general el peso bajo P varía dentro de G(D), como señala C p. 2. Tampoco se puede citar sin adaptación BH §§7–8 para cualquier matriz inclinada, pues parten de la matriz de máxima entropía.

**Para V basta lo siguiente.** Sea q=t/(y−1). Por V, 481–511, |q−pₑ|≤2Lw+2/(y−1), luego q∈[p₀/2,1−p₀/2] eventualmente. Por simetría y concavidad estricta z≡q para D=t·1. Bajo q cada grafo regular tiene probabilidad exp(−H(z)). BH y Hadamard, Qᵤᵤ≤y/4, dan P_q(Aₜ)≥a(p₀)(√(2/π)/√y)^y. Condicional a Aₜ cada arista tiene media q por simetría. Jensen para el cociente de probabilidades da

    log[P_P(Aₜ)/P_q(Aₜ)] ≥ E_q[log(dP/dP_q) | Aₜ]
                             = −Σₑ D_KL(Ber(q) ‖ Ber(pₑ))
                             ≥ −Σₑ (q−pₑ)²/[pₑ(1−pₑ)].

La última desigualdad sale de log u≤u−1. El costo es O_{p₀}(L²y²w²+1)=o(y) en V. La holgura 2^y absorbe ese costo, √y y la constante de BH si c=1/√(2π). Se obtiene incluso la cota sin penalización, que implica 4.1 con cualquier C>0 fijo. Esto explica por qué la objeción de equiprobabilidad no impide **esa** deducción. Para w=γ/√y el costo puede ser de orden y y depender de Lγ. Esta cuenta no entrega (4), (42) ni 4.3.

## 4. Inclinación, integral local y colas

### (a) Correcta · C pp. 6–7, Lema 2.1, (12)–(16)

La Hessiana es la suma de vₑ(eᵤ+eᵥ)(eᵤ+eᵥ)ᵀ. El piso v_min(y−2) de (14) y la diagonal entre (y−1)v_min y (y−1)/4 permiten IM 4.9(b) con r=y/[4v_min(y−1)] y γ=4v_min(y−2)/(y−1). Así ‖A₀⁻¹‖∞=O_{p₀}(1/y). Para R=2‖A₀⁻¹g₀‖∞=O_{p₀}(Lw+|Δ|/y), el cambio de Hessiana por fila es ≤2(y−1)R/(3√3) porque |v'|≤1/(6√3). La contracción de razón ≤1/2 lleva la bola en sí misma. Si R=0 ya hay solución. La convexidad estricta da unicidad global. Para cubrir |Δ|≤δ₁y en el teorema, tomar δ₁ menor que la mitad del radio admisible en los lemas y luego Lw≤δ₁.

En (15) es constante el **cociente** de pesos sobre Aₜ. El signo es exp(Λ*)≤1. En el segmento al óptimo cada probabilidad es monótona y su varianza cóncava como función de la probabilidad tiene mínimo en un extremo. Completar el cuadrado da (16), incluida la constante 1/[2ṽ_min(y−2)].

### (b) Correcta en el límite · C pp. 7–9, (17)–(21), Prop. 2.2

**Hipótesis de IM 4.4, pp. 26–27, en notación N=y o 2y.** Constantes c₁,c₂,c₃,ε,ρ₁,ρ₂,φ₁,φ₂ no negativas, c₁,ε>0. A real simétrica definida positiva, T real con TᵀAT=I. Ω medible, U(ρ₁)⊆T⁻¹Ω⊆U(ρ₂), U(r) cubo de radio r en norma máximo. f compleja y g real medibles en todo el espacio, h compleja medible acotada en Ω. Pseudovarianzas finitas para la gaussiana de densidad proporcional a exp(−zᵀAz). Escribo Bᵢ=T U(ρᵢ), a=‖T‖₁, b=‖T‖∞. H(f,B) toma **supremos entrada a entrada** de |∂ⱼₖ f| (IM p. 21).

| IM | Condición | C, con r=log y/√y, A=Ã/2 |
|---|---|---|
| (a) | c₁(log N)^(1/2+ε)≤ρ₁≤ρ₂ | IM Obs. 4.5 p. 28 permite U(ρ₁b)⊆Ω⊆U(ρ₂/‖T⁻¹‖∞). Usar r/b y r‖T⁻¹‖∞, ambos Θ(log y), ε=1/4. |
| (b) | En B₁, 2ρ₁a maxⱼ abs(∂ⱼf)≤φ₁N^(−1/3)≤2/3 y 4ρ₁²ab‖H(f,B₁)‖∞≤φ₁N^(−1/3) | Cada coordenada entra en O(y) sumandos de (20). Gradiente O(yr²), suma por fila de supremos O(yr). Ambos productos son O(log³ y/√y), basta φ₁=O(log³ y/y^(1/6)). |
| (c) | Re f≤g en Ω. En B₂ o bien 2ρ₂a maxⱼ abs(∂ⱼg)≤(2φ₂)^(3/2)N^(−1/2), o bien gradiente y Hessiana con los dos productos de (b) ≤φ₂N^(−1/3) | g=Re f en todo el espacio. En B₂ las coordenadas son O(r). Gradiente O(yr³). El primer producto es O(log⁴ y/y), basta φ₂=O((log y)^(8/3)/y^(1/3)). |
| (d) | En todo el espacio, módulos de f,g ≤ N^c₃ exp(c₂ zᵀAz/N) | Para u=zᵀAz/N, el piso espectral da ‖z‖²≤C u. Los O(y²) monomios agrupados por arista cuestan O_{p₀}(y²(u^(3/2)+u²)). Alcanzan c₂=1,c₃=3 eventualmente. |

**IM 4.9, pp. 33–34.** D diagonal real con mínimo d>0 y máximo D_max. A simétrica semidefinida positiva, ‖A−D‖_max≤rd/N, r>0 y zᵀAz≥γ zᵀD^(1/2)(I−P_D)D^(1/2)z, 0<γ≤1, P_D proyección sobre D^(1/2)ker A. Acá el núcleo es trivial. En (b), ‖A⁻¹‖∞≤(r+γ)/(γd) y ‖A⁻¹−D⁻¹‖_max≤(r+γ)r/(γNd). En (d), para r acotado y γ separado de cero, a,b=O(d^(−1/2)) y ‖T⁻¹‖∞=O(√D_max). En C p. 8 la diagonal tiene orden y, los demás elementos son O(1) y (14) vale con ṽ_min≥p₀(2−p₀)/4. Las constantes son uniformes en S.

**Error de IM.** Para g=Re f, el factor por diferencias de medias y varianzas es 1. Si b₀=exp(−ρ₁²/2), queda la cota de IM p. 27

    |K| ≤ C exp(Var(Im f)/2) [exp(φ₁³+b₀)−1 + 2(exp(φ₂³+b₀)−1) + supΩ |exp(h)−1|].

C depende sólo de c₁,c₂,c₃,ε. El resto de (19) suma O(y²r⁵). Para completar la mención a Wick en p. 9, sean Zₑ las fases gaussianas de arista. Su varianza es O(1/y). Hay O(y³) pares que comparten un vértice o bloque, con covarianza O(1/y), y O(y⁴) restantes con O(1/y²) por IM 4.9(b). En Cov(Zₑ⁴,Z_f⁴) hacen falta dos contracciones cruzadas. La suma es O(y³/y⁴+y⁴/y⁶)=O(1/y). Para E[Zₑ³Z_f³] basta una, dando O(y³/y³+y⁴/y⁴)=O(1). E Q₄=O(1). La paridad anula la covarianza cúbica-cuártica. La pseudovarianza resta E Ψ₃². Resulta (21) con O(log⁹ y/√y). Para la comparación homogénea de p. 9, restar las dos ecuaciones de grado controla |ηᵤ−ηᵥ| por O_{p₀}(Lw), usando que la derivada logística tiene módulo ≥ṽ_min. La identidad de resolvente de C pp. 24–25 aplicada a bloques de tamaño uno da los errores de covarianza O(Lw/y) y O(Lw/y²). La sola norma espectral no daría el segundo.

### (c) Correcta asintóticamente · C pp. 9–11, (22)–(23)

Pongo v=ṽ_min, a₀=vρ₀². La traslación simultánea por π conserva el producto porque yt es par. A cubre |Σcos|≤(1−δ₀)y y paga Ω(vδ₀y²) contra volumen y normalización de logaritmo O(y log y). Fuera de A elegir el signo de Σcos. B cubre algún ángulo mayor que ρ₀ en módulo. C cubre el resto exterior al cubo, también en la traslación. Las cotas admiten solapamiento de regiones.

En B, Markov deja menos de η₀y coordenadas fuera del cubo diminuto. Cada grande cuesta ≥0,36a₀y por sus cruces. Al quitar m grandes se pierde diagonal ≤m/8, con piso ≥0,4vy en la forma inducida. La traza cuesta ≤m/(6v) y el volumen y las elecciones O(m log y) en logaritmo. La suma sobre las coordenadas intermedias y diminutas cuesta a lo sumo 0,025a₀y para y grande, usando H_bin(η)≤η log(e/η), η₀=0,01a₀/log(100/a₀), el factor (7/5)^(η₀y/2) y ε_tiny<0,0006a₀. Queda margen para 0,3a₀y.

En C la sustitución por los radios en la suma de cuadrados da **desigualdad**. El cambio de rango m cuesta (5/3)^(m/2). Para m≥2 se pagan 8(m−1)log y. Para m=1 queda un factor O(y). La pérdida común tiene logaritmo ≤y ε_in si ε_in≤1/2, con ε_in=100 log y/[6v²(y−2)]. Gana (v/25)log² y. En particular hace falta log y>100/v para que ρ_small<ρ_box y basta asintóticamente log y mucho mayor que v^−3 para esta absorción, además de los demás requisitos de A, B e IM. No es una garantía práctica.

**Hueco con arreglo en C pp. 3 y 11.** Hadamard y el factor 2^(y−1) dan (1) eventualmente. El umbral y₀∈{4,5,6} no se desprende de la desigualdad impresa para todo p₀. Por ejemplo, con p₀=0,01 la cota permitida v=p₀(2−p₀)/4 da 1/(12v)>16, mientras 5 log 2<4. Tampoco se controla a ese tamaño el error de (21). Retirar esa generalización. La constante 4/[p₀(2−p₀)] sirve en (16), pero su cociente con 1/(2v₀) es 8(1−p₀)/(2−p₀), no 1,05. Para el grado cercano sí se puede usar por separado (1+o(1))/(2v₀) como cota del coeficiente normalizado.

### (d) Hueco con arreglo · C pp. 11–14, Lemas 3.1–3.2 y (24)–(29)

Descartar las aristas comunes deja por copia (y−2)‖θ_A‖²+(y−κ)‖θ_I‖²+(Σ_S θ)²−(Σ_I θ)². Por Cauchy el coeficiente en I queda ≥y−2κ≥y/2. Así (26) da piso vy/4 para A=A₁₂/2. D₂ reúne las submatrices principales de cada vértice duplicado y las diagonales restantes. Sus autovalores están entre vy/4 y O(y). Con S₀=D₂^(−1/2), M=S₀AS₀ tiene bloques diagonales identidad, entradas restantes O_{p₀}(1/y) y λ_min≥(vy/4)/‖D₂‖. Basta este piso para IM 4.9 con D=I. Se recuperan todas las normas de (b) con T=S₀T_M y la inversa por bloques más resto O_{max}(y^−2). La misma cuenta antes de inclinar justifica Banach. Cada fase tiene hasta cuatro coordenadas y cada coordenada O(y) incidencias.

**Corrección espectral.** En p. 13 la afirmación de dos autovalores simétricos estrictamente mayores que 1 falla para κ=2. Con d=y−κ, en el bloque simétrico homogéneo normalizado, det(M₊−I)=[2(d−1)(κ−1)−dκ]/[(y−1)(y+κ−2)]<0 allí. En el antisimétrico los autovalores son 2 y 1−κ/(y−1). El piso anterior evita necesitar 0,70 o 0,74. Para justificar esos números, el bloque simétrico tiene diagonal 1+(d−1)/(y−1), 1+2(κ−1)/(y+κ−2) y cruce √(dκ/[(y−1)(y+κ−2)]). Restar (1−κ/(y−1))I deja matriz positiva semidefinida. Los modos de suma cero dan 1−1/(y−1) en privados y 1, 1−2/(y+κ−2) en comunes. Una perturbación O_{p₀}(Lw+δ₁) permite los pisos con δ₁ chico, sin llamar o(1) a δ₁ fijo.

**Cuatro picos.** El Lema 3.2 verifica la fase para ambas paridades admisibles. Cada conjunto privado tiene triángulos y fuerza un único ángulo 0 o π en su copia para módulo 1. Los cruces fuerzan el mismo ángulo en I dentro de esa copia. Esto prueba exhaustividad en el rango usado. En A, o se dispersa la parte privada o ≥0,7y privados diminutos penalizan >η₀y desviaciones. Fuera de A se traslada cada copia por separado. En B quedan ≥0,7y privados diminutos por copia, piso ≥0,24vy aun al borrar sólo una coordenada de un par duplicado, contando como comunes todos los índices originalmente comunes que quedan en cada copia. La traza de corte por coordenada es ≤[(y−κ)+3(κ−1)]/8≤3y/16 para comunes y ≤(y−1)/8 para privadas. El peso cuártico privado es ≤y/12 y el común ≤11y/48. La entropía 2H_bin(η₀), la pérdida por (4/3)^(η₀y) y ε_tiny<0,003a₀ caben en 0,05a₀ por y con η₀ de p. 13. En C tomar ε_in=ρ_small²/v, pagar 4(m−1)log y contra las elecciones entre 2y y absorber el polinomio como en (c). Sale (29) para grados admisibles en Ω_deg.

## 5. (e) Correlación · huecos con arreglo

### Cotejo de la ruta escrita

- **C pp. 14–15, Lema 3.3, (30)–(31).** Evaluar el mínimo conjunto en los dos mínimos separados cancela aristas privadas y términos lineales. Queda exactamente la desigualdad (30). En (31) la expresión para λ₁ usa η′₂ que aún depende de Δ₂. Para que sea fija, usar su valor en Δ₂=0. En efecto ∂η/∂Δ=−Ã⁻¹1 y, al restar la derivada del desplazamiento homogéneo, queda O_{p₀}((Lw+|Δ|/y)/y) en norma máximo por resolvente. Integrar da el resto de (31). Además κ(κ−1)/(y−1)≤κ²/y, con desigualdad en general.
- **C pp. 15–21, Lema 3.4(a), (32)–(34).** (32) es Schur exacto. En homogéneo, restringir (I−J/[2(y−1)])/(y−2) a I y multiplicar por (κ−2)I+J da (κ−2)/(y−2) con multiplicidad κ−1 y (κ−1)(2y−2−κ)/[(y−1)(y−2)] una vez. El primero es cero para κ=2. El segundo es ≤x(2−x), x=κ/y. El término de suma cero cuesta ≤[−8 log(15/16)]κ³/y²<0,52κ³/y². El equivalente con coeficiente 1/2 requiere además κ→∞. En p. 18, para la perturbación de los κ−1 modos, al coeficiente de primer orden 32/15 hay que añadir O(ε_var) antes de multiplicar por ε_var. El margen hasta 3,74 permite hacerlo. La comparación de productos se puede justificar directamente intercalando X,Y y B_I en orden positivo y usando que UV y VU comparten los autovalores no nulos. La vía de abajo evita depender de las constantes de las derivadas de (33).
- **C pp. 21–24, (35)–(36), Prop. 3.5.** La red hℤ tiene h=1 para y par y 2 para y impar. Para la gaussiana exacta de (35) el jacobiano cancela el prefactor. Derivar los modos no axiales y aplicar 2|mn|≤m²+n² da (36). El producto triple da mínimo positivo en h/2. **Falla** la uniformidad relativa en v sin techo, p. 22. Para h fijo y b>0 chico, los cuatro modos |m|=|n|=1 dominan cuando v→∞. El cociente C_Θ(v,h;b)/C_Θ(v,h;0) crece como exp(8π²vb/h²), sin cota uniforme 1+O(b). Basta v∈[v₀/2,1] por la varianza efectiva de pp. 23–24. Ahí convergen uniformemente las series y sus derivadas y el denominador tiene mínimo positivo. Para h=1 usar C_Θ(v,1;b)=C_Θ(4v,2;b) en el compacto ampliado.
- **C pp. 22–25, grados centrales.** El exponente acoplado lleva precisión con diagonal 1/σ² y cruce −ρ′/σ². Por eso la varianza efectiva es σ²/(1−ρ′²). Queda el factor [ (1−ρ²)(1−ρ′²) ]^(−1/2), además de los cambios de media y varianza theta. El texto sí los trata. En p. 22 escribir la derivada de la varianza con error **aditivo** dentro del numerador, 1−2p̄_B+O(Lw+|Δ|/y). Con p̄_B=1/2 la forma multiplicativa se anula indebidamente. La deriva es O(1), puede ser cero. La extensión positiva al retículo sirve de cota superior del numerador central. Para el denominador basta truncar por debajo. Esto solo no cubre los demás grados.

### Cuenta alternativa del frente para controlar (5) sin (33) ni theta

**Reducción.** Detallo el argumento para que se pueda revisar por separado. Uso (26), (29), (30), (32) y la estimación de η′ del Lema 3.3. En el centro |Δⱼ|≤D=√(30 log y), pongo a=Lw, b=a+D/y, x=κ/y, V una varianza original de la ventana. Todas las varianzas, también las inclinadas, son V+O_{p₀}(b). Los errores siguientes son uniformes.

1. El Lema 3.3 da |sⱼ,ₑ|≤[2a(1+o(1))+O(D/y)]/V. Integrar la derivada mixta de h en (30) cuesta ≤(V+O(b))|s₁s₂| por arista. Usando (u+v)²≤1,25u²+5v² y a lo sumo κ²/2 aristas,

       ΔΛ* ≤ (2,5+o(1))κ²a²/v₀ + O_{p₀}(x² log y).

2. Al pasar de los dos mínimos separados al conjunto, el residuo del gradiente está soportado en las 2κ coordenadas comunes y cada entrada es O(κb) por (24). La Hessiana integrada en el segmento tiene las mismas cotas por bloques de §4(d), incluida norma 1 de la inversa O(1/y). Por tanto ‖δη‖₁=O(κ²b/y). Sumando sobre aristas, el cambio de varianzas en los bloques diagonales cuesta O(y‖δη‖₁+κ²b)=O(κ²b). En el logaritmo de los dos cocientes diagonales de (32) cuesta O(κ²b/y), pues cada forma de arista contra la inversa es O(1/y) en todo el segmento.
3. Para el último factor de (32) se puede usar que cada matriz de varianzas en forma cuadrática está entre (1±O(b)) veces la homogénea. Con la notación X,Y,B_I de C p. 18, los autovalores de X B_I Y B_I son los de X^(1/2) B_I Y B_I X^(1/2). Acotar primero Y por arriba y luego X, intercambiando factores, los acota por (1+O(b)) veces los de (X₀^(1/2) B_I X₀^(1/2))² con X₀ la restricción inversa homogénea a varianza V. Finalmente acotar B_I. Vale aun con rango uno. Los dos autovalores homogéneos ya calculados dan una contribución al semilogaritmo

       ≤ [−8 log(15/16)+O(b)] κ³/y² + O(x²).

4. **Cumulantes sin fórmula racional.** Comparar con dos copias independientes usando sus propias inclinaciones. Por (25) la diferencia de precisiones tiene norma de fila O(κ+yb). Por resolvente la diferencia de covarianzas tiene norma de fila O((x+b)/y). Para las fases de arista, cada fila de covarianzas tiene máximo O(1/y) y suma absoluta O(1), porque cada coordenada participa en O(y) fases. Entre aristas privadas, las diferencias respectivas son O((x+b)/y) y O(x+b). En ambas listas hay O(κ²) fases comunes o duplicadas que se pueden borrar con costo O(κ²/y²). En efecto, por fase el cuarto momento cuesta O(y^−2) y la suma en f de las contracciones cúbicas también, usando

       E[Zₑ³ Z_f³] = 9 Var(Zₑ) Var(Z_f) Cov(Zₑ,Z_f) + 6 Cov(Zₑ,Z_f)³.

   En las fases privadas restar factor a factor, con los límites de diferencia anteriores y cambio O(b) de coeficientes. El costo por fase es O((x+b)/y²). Queda exceso O(x+b), suficiente aunque desaparezca la expansión de C p. 21.
5. Para cualquier η>0 fijo, la suma de los errores O(x+b+x² log y+κ²b/y) es ≤ηκ³/y²+o(1). Para κ≤y^(3/5) todos son o(1), pues b=O(y^(−1/2)). Por encima, dividir los términos con κ por κ³/y² da O(y/κ²+log y/κ+yb/κ)=o(1). Como −8 log(15/16)<0,52, hay margen fijo. Así (29) da en el centro el lado derecho de (5) incluso omitiendo C₁x². Multiplicar por las dos probabilidades marginales **de cada grado** y sumar. Sus sumas parciales son ≤P(A_S) y ≤P(A_S′). No se suman cocientes sin pesos.

### Las dos colas son necesarias y están contempladas

**Moderada, C pp. 25–26, §3.3(ii).** Dentro de Ω_deg basta que **uno** de los dos grados salga del centro. Comparar contra tⱼ⁰ admisible más cercano, rⱼ=tⱼ−tⱼ⁰. En el punto de prueba ηⱼ⁰+αⱼ1 el costo cuadrático por αⱼ es ≤(1/4+5/64)y²<y²/3. El 5/64 sale de (1/2+2)κ²/2≤5y²/64. Para |s₁|+|s₂|≤0,05 la derivada mixta es ≤1,06vₑ. Los términos puros y cruzados tras Young cuestan ≤(1,06+2·0,141)4,02κ²a²/(2v₀)+o(κ²a²)+O(1), con coeficiente límite <2,7. Con αⱼ=−3rⱼ/(2y) resulta −3Σrⱼ²/4+O(1+Σ|rⱼ|)+2,7κ²a²/v₀. Para los determinantes basta el argumento anterior en t⁰ y luego variar la inclinación conjunta en O(Σ|rⱼ|/y) por (26) y §4(d). Eso cuesta O(Σ|rⱼ|) en log determinante. Los cumulantes quedan O(1) por §4(b). Alternativamente (34) y Young añaden 0,25κ²a²/v₀+O_{p₀}(1). Hay ≤y² pares. En p. 26 sustituir el O(1) final de la estimación en el borde por O(√log y), por el desplazamiento y el término lineal. El total relativo a (5) es ≤y^(2−22,5+o(1))=O(y^−20).

**Extrema, C p. 26, §3.3(iii).** Si cualquier |Δⱼ|>δ₁y, la cantidad de aristas de esa copia se aparta ≥δ₁y²/2. Hoeffding y unión sobre las dos copias dan ≤4 exp(−δ₁²y²). Por (1) el denominador es ≥exp(−O(y log y)). La contribución desaparece uniformemente. Las tres regiones cubren todos los pares admisibles. Esto incluye κ=2 y el extremo κ=⌊y/4⌋.

## 6. (f) Solapamiento alto y segundo momento

**Correcta. C pp. 26–28, Lema 4.1 (37) y Prop. 4.2 (38).** Restar (d−2)(d−C)/2 de (23) y usar Σcos²≥C²/d deja al menos C(d−2)(d−C)/(2d)≥0 en el semiespacio C≥0. La traslación por π duplica esa mitad de la integral, salvo frontera nula. Condicionar en G[S] fija G[I]. Un vértice de I deja ≤d+1 grados posibles. Fijado el cruce, la inversión de Fourier en los d nuevos vértices da 2B(v_min(d−2)/2)^d, B(z)=exp(−z)I₀(z). Al promediar el cruce, las estrellas de los y−d comunes usan aristas disjuntas y dan B(v_min d)^(y−d). Para d=1,2 el máximo puntual da respectivamente 1−p₀ y p₀²+(1−p₀)² por estrella, con 2 o 3 grados posibles. Para d≥3, B(z)≤min(1,√(π/(8z))). La abreviatura de p. 28 debe ser log U(d)≤−(y/2)log d+O_{p₀}(y). Borrar el factor C^y de (C/√d)^y como igualdad pierde justo el orden relevante.

**Armado correcto con ajustes de notación. C pp. 28–31, (39)–(43).** En el evento de tipos de §4.2, M=(1+O(n^−1/8))nw simultáneamente. Con pesos inversos, ya presentes en V, 676–690, la esperanza es N=binom(M,y) y el segundo momento dividido por N² es un promedio de cocientes. Para y=⌈c√n⌉ y w=γ/√y, m=y²/M∼c²√y/γ. En (41) m²w²=(1+o(1))y⁴/n² para el M observado. La igualdad exacta usa nw.

| Rango de (40) | Estimación y margen |
|---|---|
| 0≤κ≤⌊20m⌋ | Para 0,1 hay independencia. Hasta (1+ε)m con (1+ε)²<1,05, (5) da ≤(1+o(1))exp(1,05 C₂ c⁴). El resto tiene masa hipergeométrica exp(−Ω(m)) y cociente acotado. Para y=⌈√n/ω⌉, ω→∞, ω≤log n, m²w²∼ω^−4 y la suma es ≤1+o(1). |
| ⌊20m⌋<κ≤⌊y/4⌋ | H(κ)≤(em/κ)^κ por unión sobre κ elementos. La envolvente por κ es log(em/κ)+0,52(κ/y)²+C₂γ²κ/y+o(1). Su parte explícita es convexa y negativa en ambos extremos, con margen fijo. La suma es o(1). |
| κ>⌊y/4⌋, d=y−κ | Diagonal d=0 por (42)–(43). Para 1≤d≤⌊y/log²y⌋ el cociente H(y−d)/H(y) cuesta exp(O(d log y))=exp(o(y)). Basta usar min(1,U(d)) en lugar de U(d). Para d mayor, (38) cancela el +(y/2)log y de la normalización. H deja ≤−(y/8)log y+O(y log log y) en el logaritmo. |

**Dónde decide la constante.** En (42) la dispersión de las medias es ≤Lwy y Popoviciu da varianza ≤L²γ²y/4. (16) y (4) a un grado admisible cercano dan

    log P(A_S)/y ≥ −½ log(2πvⱼy) − L²γ²/(8vⱼ) − o(1).

El redondeo cuesta O(1) en la cota cuadrática total, O(1/y) por vértice. En (43), log binom(M,y)=y log(eM/y)+O(log y+y²/M). No vale la equivalencia multiplicativa de p. 30 para su inversa, pues y²/M diverge. Sí vale la precisión o(y) usada. Resulta

    log T₃(0)/y ≤ 2 log c − 1 − φ(γ,vⱼ) + o(1),
    φ(γ,v) = log γ − ½ log(2πv) − L²γ²/(8v).

Por tanto c_δ=exp((1+max_γ min_v φ−δ)/2) deja margen δ fijo. Es un **umbral suficiente de primer momento con deriva de peor caso** para N min_S P(A_S), usado en la diagonal ponderada. No determina el umbral real de existencia ni el primer momento exacto de una ventana. La concavidad en 1/v reduce el mínimo a v₀ y 1/4. Las dos curvas se cruzan entre sus máximos individuales en γ=√s₀/L, s₀=4v₀ log(1/(4v₀))/(1−4v₀). Sustituir da (8). C p. 4 llama c* a c_{0,05} y cita 2,23149 y 1,57790 para p₀=0,25 y L=0,25 o 0,5 respectivamente. Son cifras del borrador, sin auditoría numérica de este frente.

**Amplificación.** En la escala c√n se puede tomar q₁=½ exp(−1,05 C₂ c⁴)>0 para n grande por Paley–Zygmund. Dados los tipos, las aristas internas de J=⌊1/w⌋ ventanas disjuntas son independientes. Descartar el sobrante. La falla conjunta es ≤exp(−q₁J), más la falla de tipos exp(−Ω(n^(1/2))). Aquí J=Θ(n^1/4). Para √n/ω hay J de orden n^1/4/√ω y alcanza una ventana. La monotonía permite truncar ω para la conclusión sobre F, sin inferir la misma razón de momentos para tamaños arbitrariamente chicos.

## 7. Dependencias y alcance de la formalización

| Conclusión | Qué necesita | Qué queda si falta |
|---|---|---|
| V Teor. 1.4 incondicional | 4.1 y 4.3 sólo a escalas V. Sirven §3 y (a)–(e) restringidos a κ≤y/√log n. V 707–744 resuelve el resto con su Lema 4.8. | Si falla sólo el rango lineal adicional o (f), se conserva esta ruta. Sin 4.3 sublineal sigue condicional. |
| Fourier–Bessel | (f), (37)–(38), independencia y p₀>0 | Sigue aun si falla 1.2. Por sí sola no alcanza el solapamiento típico. |
| C Teor. 1.3, Ω(√n) y (7) | (a)–(c) para (42), (d)–(e) para (5), (f) para los tres rangos y la amplificación | Sin la precisión de (42) no se recupera por esta cuenta el c_δ anunciado. Sin la probabilidad positiva uniforme por ventana, la independencia sola no da (7). |
| Rebanadas disjuntas | Independencia condicional y cota inferior q₁ en cada una | El producto de fallas vale con cualquier prueba de q₁. Sin amplificar, el segundo momento acotado garantiza probabilidad positiva en la escala fija. |

**(g) Aparte, con una dependencia puntual.** C pp. 21 y 24–25 usa la cota del Lema 3.4(b), obtenido junto con 1.4(1), para la contabilidad explícita de (5). No requiere la serie en sí. §5 de este informe permite prescindir de la fórmula racional. El techo de caja de 1.4(2), C §4.3, no interviene. No dictamino la exactitud de 1.4.

**Lean.** El `README.md` del commit, objeto `b7c33afa69f192211ffd99426a51a5f3b05f5038`, distingue cinco verificaciones sustantivas y siete auxiliares. Leí [LevyRegularLemmas.lean](https://github.com/FrancoisCharroin/levy-regular-induced-subgraphs/blob/78491047e88514d6b1db773ca35cff3bef85abe3/lean4/LevyRegularLemmas.lean), objeto `2bb259285b998609727afd50ddea880d966d66e3`, en ese mismo commit. Sus doce enunciados cubren lo siguiente.

- Líneas 48, 107, 162, 231 y 313. Signo supuesto el mínimo, cuadrado completo supuesta la convexidad fuerte, fases de dos y cuatro picos, comparación de potencias y cancelación de términos supuesta la optimalidad.
- Líneas 354 y 442. Cancelación de potencias escalares, Young y desigualdad logarítmica de Schur. La identidad de cumulantes parte de funciones racionales ya definidas.
- Líneas 520 y 666. Desigualdad trigonométrica completa de (37), producto de potencias y máximo puntual para dos Bernoulli.
- Líneas 703, 723 y 810. Cancelación algebraica del ancho ideal, margen logarítmico, (1−q)^J≤exp(−Jq), radicales y comparaciones de caja.

No formaliza existencia de inclinaciones, aplicación de IM, integración de colas, derivación de las funciones de Wick, suma de Poisson, segundo momento probabilístico ni 1.2–1.4 completos. Las órdenes de inspección de axiomas de líneas 852–863 no certifican por lectura su salida. No compilé Lean ni ejecuté auditorías. Los experimentos de C §5 no sustituyen esas pruebas.

## 8. Dirección de Ariel

**Recomendación para contestarle a François.** La prioridad actual de Ariel es el problema determinista. El punto de colaboración concreto sería revisar juntos la correlación de dos copias y separar el resultado por tipos antes de optimizar constantes. En particular, la propuesta del 12/12 arranca por grupos disjuntos de filas parecidas, sigue con la distancia al doble complementario para Q₀ y deja los circulantes primos para después. Son propuestas sin revisión independiente. No atribuirle un programa específico sobre núcleos discontinuos.

En V, Def. 1.2 y líneas 104–113, se excluyen núcleos discontinuos, probabilidades extremas y espacios dependientes de n. Una conclusión con alta probabilidad en cada modelo fijo permite excepciones. No da una cota inferior para f(n)=min_G F(G). En particular no prueba f(n)/log n→∞. Q₀ pregunta por todo regular R y todo vértice v si F(R−v)=ω(log |R|). La vuelta de Q₀ a #82 sigue abierta. Lo documentan la cabecera de [AGENTS.md](../../../AGENTS.md), [MAPA.md](../../../MAPA.md), [objetivo del 13/11, §§1 y 3.2](../../../documentos/objetivo_2026-11-13/OBJETIVO.md) y [caminos del 12/12, olas 1–3](../../2026-12-12/caminos-nuevos.md).

PRUEBA: Cotejo en papel de C §§1–4.2 y V §§1 y 4, IM 4.4, 4.5 y 4.9, BH 1.4, correspondencia, README y doce enunciados Lean. Verifiqué huellas, numeración, escalas y dependencias. Sin ejecución del repositorio externo, VM, correos ni publicación.

ARCHIVO: review/2026-12-14/charroin/INFORME.md

RESUMEN:
4.1 se deduce en las escalas de la v2 por Barvinok–Hartigan y Jensen. La garantía de tamaños chicos queda sin justificar.
4.3 tiene arreglos para el espectro y la uniformidad theta. El §5 propone una vía independiente de theta y de la fórmula racional.
Las dos colas de grados están cubiertas. La moderada conserva O(y^−20) al corregir el error del borde.
Fourier–Bessel y la amplificación por rebanadas se sostienen. La constante surge del margen de la diagonal bajo deriva de peor caso.
El resultado es para modelos por tipos. La constante universal y Erdős #82 siguen abiertos.

ESTADO: Borrador sin validar. Revisión en papel entregada para control independiente de la coordinadora.
