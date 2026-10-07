# Ensamblaje: de pares puros a interfaces regulares

**Autor: Codex. Estado inicial: Cuenta candidata y plan de control;
sin gate independiente.**

**Continuado el 06/09:** el log original quedó reproducido y el argumento está
escrito en `ensamblaje_biseccion_2026-09-06.md`. El costo de una interfaz central
es Theta(s log s); la cobertura de todos los regulares por la jerarquía falla.
La continuación conserva la etiqueta Cuenta, sin gate independiente.

## Protocolo antes de medir

Un solo frente: evaluar si ensamblar dos bloques regulares iguales
mediante una interfaz bipartita regular evade el costo de pares puros.

- Control determinista: `F(G)<=F_conn(G)+2b(G)`, donde F_conn usa
  inducidos regulares conexos, y b es el máximo `min(|A|,|B|)` de un
  par anticompleto. Todos los grafos etiquetados hasta n=5.
- B(s,r): matrices binarias s por s con todas las filas y columnas
  de suma r. DP de histogramas contra enumeración literal de filas,
  s=1..5, r=floor(s/2). Cualquier diferencia entera corta el test.
- Antes de usar la cota de conteo, verificar que equilibrar dos
  sumas de columna que difieren por al menos dos no disminuye el
  número de matrices de filas fijas. Se prueban todos los perfiles
  del mismo control literal, sin descartar ceros de destino.
- Verificar en enteros `B(s,r)*(s+1)^(s-1)>=binom(s,r)^s`.
- Serie exacta s=2,4,6,8,10. Sólo mide costo de interfaces producto;
  no demuestra su disponibilidad en un host fijo.

Código: `codigo/ensamblaje_interfaces.jl`.
