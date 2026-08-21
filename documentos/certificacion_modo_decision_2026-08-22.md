# ★★★ La pregunta de clase es una DECISIÓN, no un máximo: seis filas salieron de la cola de la VM en menos de dos minutos

> **Qué es esto.** Al escribir la tabla del §6 del paper unificado con una columna de estado
> de clase apareció que la afirmación estrella —*el 100 % de la inflación adversarial vive en
> `D`*— descansaba en **un solo host certificado en clase**. El resto estaba «sin decidir → VM»
> o sin certificar, y uno estaba mal etiquetado. Fui a cerrarlo y resultó que **no era un
> problema de tamaño: era la pregunta.**
>
> Etiquetas: **Probado (los seis certificados, por infactibilidad de CP-SAT) / la corrección
> de `explotado`: Probado (estaba mal etiquetado en mi propia tabla) / la lección de
> instrumento: regla nueva en `CLAUDE.md`.**

---

## 1. El diagnóstico

`certificar_hom.py` **MAXIMIZA** `ω` y `α`. Eso es correcto si querés el valor, y es lo que se
venía usando para decidir pertenencia a la clase. Pero la pregunta de clase no es el valor:

```
¿esta en clase?   <=>   hom(G) <= cap   <=>   NO existe clique NI independiente de tamano
                                              floor(cap) + 1
```

o sea **una decisión con umbral**. Y la diferencia de costo no es marginal: `j3_m256_d11` tiene
`α = 20` con cap `20`, así que para *maximizar* el solver tiene que cerrar el gap entre el 19
del greedy y el 20 real y **probar que no hay 21** — hace todo el trabajo de la decisión más el
de la optimización. Preguntando directo *«¿hay uno de 21?»* la respuesta es **UNSAT**, y sale
en segundos.

★ Y las dos salidas de la decisión son certificados, ninguna es un heurístico:

```
UNSAT en las DOS direcciones  =>  DENTRO   (por infactibilidad; para acotar hom por ARRIBA
                                            un testigo NO sirve -- regla del repo)
SAT en alguna                 =>  FUERA    (testigo verificado arista por arista)
TIMEOUT                       =>  no decide, y se declara
```

## 2. Medido — las seis filas que faltaban, todas en local

```
host            m    cap    pregunta   omega        alpha        veredicto
j3_m256_d11   256  20,00     >= 21   UNSAT  1,6 s  UNSAT  5,0 s  DENTRO
gnp           128  17,50     >= 18   UNSAT  0,1 s  UNSAT  0,1 s  DENTRO
gnp           256  20,00     >= 21   UNSAT  5,2 s  UNSAT  6,6 s  DENTRO
aks           256  20,00     >= 21   UNSAT 12,2 s  UNSAT 12,4 s  DENTRO
explotado     256  20,00     >= 21   UNSAT  0,2 s  UNSAT 12,7 s  DENTRO
2com          256  20,00     >= 21   UNSAT 60,6 s  UNSAT  3,1 s  DENTRO
```

**`j3_m256_d11` estuvo en la cola de la VM desde el 17/08** — cinco días — por una pregunta más
fuerte que el enunciado. Mismo host, mismo solver, misma máquina.

## 3. ⚠ Y de paso, dos correcciones de etiqueta

### (a) `explotado` estaba mal etiquetado EN MI PROPIA TABLA del §6

Le había puesto «out of class» razonando que un 2-blow-up tiene clases de gemelos y por lo
tanto independientes grandes. **Está DENTRO**, y justo: `α = 20`, exactamente el cap. Y el
caption decía que las filas *out of class* llevan testigo verificado — no llevaba ninguno. Es
exactamente el género que el gate caza (tercera vez en el repo: el bug de `2com`, `advb` fuera
de clase, y ahora esto), sólo que esta vez lo cacé antes corriendo el certificado.

★ Lo que **sí** es cierto, y ahora está en el paper con el número: la **familia** sale de la
clase, porque `α` de un 2-blow-up es `2α(G(m/2,½)) ~ 4log₂m` contra un cap `2,5log₂m`. Misma
forma que el hallazgo del simpléctico (`R1_simplectico_2026-08-22.md`): **en clase a este `m`,
fuera asintóticamente**, y el `m` donde se mide está debajo del cruce.

### (b) `2com` está DENTRO a `m = 256` y FUERA a `m = 1024`

Las dos con certificado (la de `m=1024` es la del gate: clique 26 contra cap 25). No es
contradicción: es la misma lección de tamaño finito, y las dos filas juntas la muestran.

## 4. Lo que esto le cambia al paper

- **Las nueve filas de la tabla del §6 están certificadas EN CLASE.** ⟹ el clasificador
  matricial-vs-`D` es **interno a la hipótesis**: no compara grafos que la cumplen con grafos
  que no, que es lo que la versión anterior de la tabla insinuaba. Es estrictamente más fuerte.
- **La afirmación estrella tiene DOS órdenes**: `61,37` de `61,34` a `m=128` y `64,33` de
  `64,35` a `m=256`, con la parte matricial dentro del `1 %` del genérico en los dos.
- **Los slots [VM-1] y [VM-2] están cerrados**, y ninguno de los tres que quedan es una
  dependencia del argumento: son mejoras de rango ([VM-3], [VM-4]) o un experimento nuevo
  ([VM-5], que decide `(RANK-R)`).

## 5. La regla nueva

> ⚠⚠⚠ **Antes de mandar algo a la VM, verificar que la pregunta sea la del enunciado y no una
> más fuerte.** Un enunciado con umbral se ataca por decisión; maximizar es pedirle al solver
> el trabajo de la decisión **más** el de la optimización. Costó cinco días de cola.

Ya está en `CLAUDE.md` (sección de infraestructura, al lado de la trampa hermana que ya estaba
escrita para `F`: *«`F` exacto barato: preguntar ¿existe inducido `d`-regular de tamaño ≥ k? en
vez de maximizar»* — la misma idea, que nadie había trasladado a `hom`).

## 6. Código

```
codigo/certificar_clase.py           el certificador en modo DECISION, reusable
codigo/certificar_clase_tabla6.py    los cinco hosts de la tabla del §6 (se reconstruyen
                                     con semilla 82 desde R1_dualidad_tensor)
codigo/j3_m256_d11_clase.json        el certificado del host que estaba en la cola
codigo/certificacion_clase_tabla6.json
```
