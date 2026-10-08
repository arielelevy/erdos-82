# D — primera respuesta y continuación

Procedencia: respuesta de D (Codex gpt-6.1-sol) recibida por Lienzo; revisión de COORD el 08/10. Sin gate matemático independiente ni verificación por código. Captura íntegra: `respuesta_01_lienzo.json`.

D deriva para un inducido H de orden m, grados en {d,d+1}, la cota
`F(G) ≥ max(m/(d+2), m/(m-d))`, mediante independientes en H y su complemento.
La cuenta elemental es correcta; no se incorpora como avance nuevo del proyecto.
El refinamiento por distribución de los dos grados conserva ese alcance.

Su candidato de cota polinomial de F para spread 1 sigue abierto. La variante superlogarítmica necesita además controlar el tamaño del testigo respecto del host original. La respuesta no demuestra ese transporte ni resuelve #82.

Se envió y confirmó la recepción de una continuación: para grados `d+b(v)`, borrar W deja un inducido regular de grado `d-c` exactamente cuando
`|N(v) ∩ W| = b(v)+c` para todo v fuera de W. Buscar condiciones suficientes no tautológicas para W pequeño, o una obstrucción explícita. No asumir independencia de restricciones ni recorte libre de regulares.

El fallo de herramientas remoto sigue pendiente; D puede razonar en conversación, pero no se declara evidencia ejecutada ni nota escrita por él en la PC remota.
