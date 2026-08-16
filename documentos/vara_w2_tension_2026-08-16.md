# Especializar TD-F′ a `w = 2`: sale una predicción que el perfil medido **contradice** — hay que validar antes de correr

**2026-08-16 (noche).** Continuación de `vara_es_Hw_2026-08-16.md`. El signo para `w`
general está Probado, pero **especializarlo a `w = 2` produce una predicción que no cuadra
con lo medido**. Se registra antes de implementar nada. Estado global:
`estado_2026-08-09.md`.

---

## 1. La especialización, paso a paso

De TD-F′: `Π_{u∈F∖J₀} χ_{J'}(u)` con `χ_{J'}(u) = (−1)^{|N(u)∩J'|}`.

**`w = 1` (impar, `J' = J₀∪{a}`)**, con `J₀ = {v₁}`:

```
Π_{u∈F∖J₀} (−1)^{[u∼v₁] + [u∼a]}
    = (−1)^{Σ_u [u∼v₁]} · Π_u (−1)^{[u∼a]}
    = (−1)^{deg_F(v₁)}  ·  Π_u (−1)^{[u∼a]}
```

⟹ el `[u∼v₁]` **se colapsa en un solo factor `(−1)^{d₁}`** sobre el vértice marcado
(porque `Σ_u[u∼v₁] = deg(v₁)`), y el `[u∼a]` **queda como twist individual** en cada
vértice del resto. **Es exactamente lo que hace el código**: `v1N += (isodd(d1) ? −mono :
mono)` y `fN += (aj == 1 ? −mono : mono)`. ✓

**`w = 2` (par, `J' = J₀`)**, con `J₀ = {v₁, v₂}`:

```
Π_{u∈F∖J₀} (−1)^{[u∼v₁] + [u∼v₂]}  =  (−1)^{deg'(v₁) + deg'(v₂)}
```

⟹ **el twist individual sobre los vértices del resto DESAPARECE**: no hay `a` en `J'`, y
las dos adyacencias se colapsan sobre los dos vértices marcados. Además `η_F` se simplifica,
porque `(−1)^{wπ_a} = +1` para `w` par.

## 2. ⚠ La predicción que sale, y por qué no cuadra

Si el twist del resto desaparece, entonces en la DFT `fN = fD` para los `k−2` vértices del
resto, y **la única cancelación viene de los dos vértices marcados**. Eso predice

> para `w` **par**, **menos** cancelación que para `w` impar ⟹ `Λ_w` **mayor**.

**El perfil medido dice lo contrario.** A `k = 7` (gnp):

```
w:        0      1      2      3      4      5      6      7
Λ_w:   0,26   0,01   ~0     ~0     0,02   0,21   0,67   1,00
       par   impar   PAR   impar   PAR   impar   PAR   impar
```

`w = 2` (par) tiene **más** cancelación que `w = 1` (impar), no menos. Y no hay ningún
patrón par/impar visible en el perfil: la forma es un valle suave, no una alternancia.

## 3. Las tres salidas posibles — y ninguna se decide especulando

1. **La especialización está mal.** El colapso `Σ_u[u∼v_i] = deg(v_i)` supone que el
   producto corre sobre *todo* `F∖J₀` con adyacencias internas al core; si el
   parametrizado de la DFT cuenta esas adyacencias en otro lado (están en `deg`, que ya
   entra en el monomio), habría **doble conteo** y el colapso sería incorrecto.
2. **`Λ_w` de `sigma_celda` y el `ratio` de `p1_puro` no son el mismo objeto.** Uno se mide
   **sobre celdas de un host**; el otro sobre el **ensemble puro** a `w = 1`. Compararlos
   directamente puede ser justamente la trampa que el repo ya tiene anotada —*"un objeto
   medido y uno teórico con el mismo nombre no son el mismo objeto"* (`kswaps_julia`
   §7octies).
3. **La predicción es correcta y el efecto está tapado** por la dependencia en `k−w`:
   `Λ_w = E[ϱ^{2(k−w)}]`, y a `w = 2` el exponente `2(k−w) = 10` aplasta cualquier `ϱ < 1`.
   Un `ϱ` **mayor** puede convivir con un `Λ` **menor** si el exponente es más grande.

⚠ **La (3) es la más probable, y de hecho la aritmética la respalda**: en `ϱ_eff` —que ya
normaliza el exponente— el perfil da `w=1: 0,681` y `w=2: 0,589`. Sigue siendo `w=2` menor,
pero la diferencia se achica mucho respecto de `Λ` crudo (`0,01` contra `~0`). O sea que
**buena parte del "valle" es efecto del exponente, no de la cancelación**.

## 4. El protocolo, antes de tocar la DFT

**No implementar la DFT de `w = 2` y creerle.** El repo tiene el método y lo usa para
validar ports con tolerancia 0:

```
1. extender la ENUMERACIÓN EXACTA a w = 2   (factible hasta k ≈ 6: 2^{C(k,2)+2k})
2. calcular alli el ratio |T|/Σ|η| directamente de la definicion de TD-F′
3. implementar la DFT de w = 2 y exigir que COINCIDA con el exacto a 6 digitos
   — es el mismo control m1 = dft que ya existe para w = 1
4. recien entonces correr k = 24..80
```

⚠ **Y el criterio prefijado de la §3 sigue en pie**: `ϱ_eff(w = k/2)` a `k = 80` debe
quedar `≤ 0,91`. Pero **antes** hay que pasar el paso 3, porque una DFT de `w=2` que no
reproduzca el exacto mide otra cosa.

## 5. Estado

```
el signo para w general        PROBADO (TD-F′, 0/4348)          ✔
la especializacion a w = 2     DERIVADA, pero con una tension
                               contra el perfil medido           ⚠ sin resolver
la DFT de w = 2                NO implementar hasta pasar el
                               control contra el exacto          ⛔ bloqueada por (4)
```

**Lo que NO hay que hacer**: implementar la DFT con la especialización de la §1 y leer el
número. Si el colapso está mal, el número va a ser plausible y falso — que es exactamente
el modo de falla que la jornada viene pagando.
