# D · La demostración, segunda mitad: residuos, banco corrector y entropía

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PARCIAL.** Lectura de la arquitectura del Lean, no de cada
lema. La validez la da el kernel (informe B).

## 1. La obstrucción de paridad
En todo grafo la suma de grados es par (`handshaking`, Part000). Entonces los déficits `d − grado` no pueden ser
arbitrarios. La prueba toma `d` par; así la suma de los déficits es par (`sender_parity`) y la obstrucción desaparece.

## 2. El banco corrector: potencias de dos
Se reservan vértices que funcionan como un banco (`Bank`, Parts 000, 003 y 004).
- El ancho es una potencia de dos, del orden de `L/(log L)^8`.
- Cada corrección cambia los déficits en cantidades controladas. Las unidades se arreglan primero y los acarreos pasan
  al nivel siguiente, como en una suma binaria.
- `Rounded` dice que todo vector de déficits con norma euclídea `≤ R` se escribe con coeficientes enteros `|c_j| ≤ m`.
- `finish` (Part000) aplica las correcciones y entrega un conjunto regular de tamaño `|X|+|Y|+2|S|`.

Los momentos del informe C garantizan que los déficits sean chicos y que el banco no se agote.

## 3. Cómo se prueba `SplitLemma`: residuos por primo
Para un conjunto rico se intenta construir el regular directamente. Falla sólo si los grados se concentran módulo algún
entero. Hay tres tipos de prueba (`choose_types`, Part035):
- residuos módulo cada primo impar `q ≤ Q`, con `Q` dependiente de `A` y no de `n`;
- el tipo binario, módulo potencias de dos;
- el tipo de tamaño real.

`ResidueBound` (Part032) da la dicotomía para cada primo: o el residuo se reparte bien, o hay concentración. La
concentración produce muchos vértices con filas aditivamente relacionadas.

## 4. Donde entra la entropía (tipo PFR)
De filas aditivamente relacionadas hay que pasar a **rango bajo**. Lo hace el teorema de Marton (conjetura polinomial de
Freiman–Ruzsa) en torsión acotada, de Gowers–Green–Manners–Tao.
- Versión usada: `ggmt : GGMT m (64·m³)` (Part026). Está probada dentro del desarrollo, no asumida.
- Trabaja con la distancia de Ruzsa entrópica. Un minimizador, que existe por compacidad, resulta uniforme en una
  clase lateral de un subgrupo.
- Salida: un subgrupo chico que captura una masa polinomial. Eso es la matriz de rango `O(log n)` de `RefSplit`.
- Iterado, da el decaimiento de energía `≤ |F|^{−3/4}` que usa el paso 3 del informe C (`cap_energy`, Part008).

## 5. Cierre lógico
1. Reservorio rico, con regulares `≤ 2C log|R|`.
2. `SplitLemma` con `A = 4(C+1)`: la salida regular es imposible, así que hay rango bajo.
3. `PoolLemma`: bloques con norma chica.
4. `SampleConstruction`: muestra con grados exactos y banco.
5. Corrección: inducido regular de al menos `(A/2)·log|R| = 2(C+1)·log|R|` vértices. Contradice `≤ 2C log|R|`.

## Relación con el trabajo previo del repo
El equipo había aislado estructura aditiva de filas en `F₂` y energía. La prueba usa ese tipo de objeto, pero con dos
piezas que acá no estaban: PFR para convertir energía en rango, y un banco que corrige los grados.
