# Tres ideas para atacar #82, con el corpus grepeado y una identidad nueva probada

> **Control posterior 05/09 (Codex):** las lecturas de §2 favorables a F-DENS
> deben pasar por `F_dens_dilucion_2026-09-05.md`: el complemento junto con una
> unión disjunta conserva el orden de F a factor constante y cambia la densidad.
> La simetría del conteo no demuestra concentración de la densidad de hipotéticos
> contraejemplos. La identidad palíndroma se conserva.

> **Qué es esto.** Brainstorming sobre el estado consolidado del 22/08. Cada idea lleva:
> (a) el grep del corpus que muestra que no está enterrada, (b) su obstrucción dicha de
> entrada, (c) el primer movimiento concreto.
>
> Etiquetas: **la identidad palíndroma (§2): PROBADA y verificada exhaustivamente / la ruta
> de dualidad (§1): DIRECCIÓN DE INVESTIGACIÓN, con una objeción seria que se dice / el
> gadget de crecimiento (§3): HIPÓTESIS, sin testear.**

---

## 0. El diagnóstico del que salen, en cuatro líneas

Las herramientas que este repo probó, por familia: **conteo/momentos** (ciego al medio, y
`(M4-j3)` está *refutado*), **movimientos locales** (`k`-swaps, y `R1_no_hay_local` prueba
que son los únicos que existen), **absorción** (enterrada: no hay gadgets unitarios en la
banda), **álgebra** (funciona en característica 2 y no levanta), **Fourier** (amurallada,
cuatro certificados). Y `perfil_por_grado` agrega: **todo lo capeado es de grado EXTREMO** y
el problema vive en el medio.

⟹ lo que **no** se probó es una familia entera: **DUALIDAD**.

## 1. ★★★ Un teorema de DEFICIENCIA tipo Tutte para subgrafos inducidos regulares

**La observación.** Todo problema de estructura *exacta* que la teoría de grafos resolvió,
lo resolvió con un **min-max**: Hall, Menger, Tutte (1-factor), **Tutte (`f`-factor)**,
Lovász (matroid matching). Los cinco dan una **barrera** que certifica la no existencia. Este
repo probó conteo, movimientos locales y álgebra — **nunca dualidad**.

**Lo que pediría.** Una condición tipo Hall que garantice `F(G) ≥ k`, o dualmente: si
`F(G) ≤ k`, exhibir un **testigo estructural** de eso. Caracterizar los testigos **es**
caracterizar los minimizadores — o sea es exactamente «estructura desde la ausencia», que es
la rama B, la línea que el propio paper dice que perseguiría y la única sin cap.

**Grep**: `f-factor` **no aparece** en el corpus. `Tutte` aparece una sola vez, en
`candidato2_lorentzian.md`, y es sobre **polinomios** de Tutte («ninguno trackea uniformidad
de degrees») — objeto distinto: el polinomio es un invariante, el teorema de `f`-factores es
un min-max de existencia. ⟹ no está enterrado.

⚠⚠ **La objeción, dicha de entrada porque es seria.** Decidir si existe un inducido
`d`-regular de tamaño `k` es **NP-completo**, así que un min-max *polinomial* pondría el
problema en `NP ∩ coNP`: es muy improbable que exista en forma limpia y completa.
**Por qué igual vale la pena**: lo que #82 pide no es *computar* `F`, es **acotarlo**
(`F = ω(log n)`). Para eso alcanza una condición **suficiente** tipo Hall, que no tiene que
ser también necesaria — y ésas sí existen para problemas NP-duros.

**Primer movimiento, concreto**: escribir el caso `d = 1` (matchings inducidos), donde ya hay
teoría, y ver qué forma toma la barrera; después `d = 2`. Si la barrera de `d ≤ 2` no
generaliza, entender **por qué** ya es un resultado — sería la cuarta obstrucción con
adversario explícito del repo.

## 2. ★★ La identidad palíndroma del perfil — PROBADA, y tiene una consecuencia inmediata

**Enunciado.** `U` induce un `d`-regular de tamaño `k` en `G` **si y sólo si** induce un
`(k−1−d)`-regular en `Ḡ`. Luego, con `N_{k,d}` = número de tales `U`:

```
        N_{k,d}(G)  =  N_{k, k-1-d}(complemento de G)        EXACTO
```

**Verificado exhaustivamente** (`/tmp/pal.py`, todos los `(n,k,d)` con conteo no nulo a
`n = 7, 8, 9`). Y sumando sobre `d` —reindexando `d → k−1−d`— sale gratis:

```
        N_k(G) = N_k(complemento de G)      el conteo TOTAL de k-conjuntos regulares
                                            es COMPLEMENTO-INVARIANTE
```

**Grep**: `palindrom` no aparece en el corpus; la simetría `F(G) = F(Ḡ)` sí está (la usa
`prob:fdens` del paper), pero **la versión por grado y la del conteo total, no**.

★ **Por qué importa, y es una mini-barrera.** `N_k` es exactamente lo que todo argumento de
conteo intenta acotar por abajo. Como es **invariante por complemento**, ningún argumento de
conteo puede usar asimetría de densidad: cualquier cota que produzca vale igual para `Ḡ`.
⟹ **explica por qué `(F-DENS)` apunta a `q = ½`** —la única densidad fija por complemento— y
dice que eso no es una coincidencia de las construcciones extremales sino una **simetría
exacta del objeto que se cuenta.**

★★ Y explica la medición del día: para `G(m,½)`, que es autocomplementario *en
distribución*, el perfil es palíndromo alrededor de `d = (k−1)/2` ⟹ **el máximo está forzado
al medio**. El adversario, para aplanar el medio, tiene que romper esa simetría o vivir con
ella.

**Primer movimiento**: medir cuán autocomplementarios son los minimizadores certificados
(comparar el perfil de `G` con el de `Ḡ`). Si tienen que ser casi autocomplementarios, es una
restricción estructural que nadie usó.

## 3. ★ El gadget de CRECIMIENTO (de la nota de la mañana, sigue abierto)

`R1_no_hay_local` enterró absorción porque no hay gadgets **unitarios**, y anotó que los de
**desplazamiento uniforme** —que sí abundan— «no arreglan nada». Eso vale para **reparar** y
es falso para **crecer**: son justo los que agrandan un regular.
⚠ Obstrucción: pide `W` internamente regular **y** uniformemente adjunto; la primera sola es
#82 sobre `G[C_s]` ⟹ puede ser circular como R2. Detalle en
`perfil_por_grado_2026-08-22.md` §3.

## 4. Lo que descarté hoy, y por qué — para que no vuelva

```
absorcion como REPARACION       ⛔ enterrada (R1_no_hay_local): no hay gadgets unitarios
blow-ups / sustituciones        ⛔ multiplican hom: salen de clase por un factor log
matchings inducidos (d=1)       ⛔ G(n,1/2) los tiene Theta(log n): mismo cap de Erdos
R2 (super-multiplicatividad)    ⛔ circular: alpha <= f(n)/f(n/2)
escalera modular                ⛔ enterrada dos veces (MAPA §5) y es el marco de [PT]
interlacing / Haemers           -- da cotas SUPERIORES a F: sirve al adversario, no a nosotros
polinomios de Tutte             ⛔ "ninguno trackea uniformidad de degrees" (candidato2)
```

## 5. ⚠ Y la restricción que ata a las tres: el MURO DE MEDICIÓN

Cualquier idea nueva tiene que ser **testeable a `m ≤ 50`** o ser puramente teórica.
Hoy quedó cuantificado por qué: a `m = 128` el buscador de testigos llega al **42 %** del
objetivo en su propio control, y `F` exacto por CP-SAT ya no cierra a `m = 48` en varios
grados. **Atacar el muro es tan valioso como atacar el problema**, y la vía que no probamos
es usar familias con estructura algebraica (Cayley, autocomplementarias tipo Paley) donde
`F` se calcule por sumas de caracteres en vez de por búsqueda. ⚠ Paley está tocado
(`codigo/R1_paley.jl`): hay que leer eso antes.
