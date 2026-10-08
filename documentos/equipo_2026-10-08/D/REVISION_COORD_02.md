# D — recorte de casi regulares y siguiente blanco

Procedencia: respuesta D recuperada mediante `coordinar.informe`, guardada en `respuesta_02_lienzo.json`. Revisión manual COORD 08/10. **Sin verificación por código ni gate**; no se eleva la etiqueta del mapa.

D escribe la equivalencia de borrado y una familia `P_(3t-1) join P_(3t-1)` con n=6t-2 y F=4t. La prueba manual del máximo en caminos y del join de dos copias iguales es consistente. Sólo descarta recorte sublineal universal; su F es lineal y no refuta el endgame de #82.

Corrección remitida: si el grado final es d-c y los grados originales son d o d+1, el rango general para un inducido no vacío es `-1≤c≤d`. No es necesario c≥0. Ejemplo: C3 unión K2 tiene d=1; conservar C3 da c=-1. El propio D admite la excepción después de una afirmación inicial contradictoria; debe eliminar esa afirmación.

Refinamiento propuesto por COORD, pendiente de contraste: X es la unión de k copias de P4, H=X join X. Cada P4 admite regulares de grado 0 y 1 de tamaño máximo 2; por componentes F(X)=2k. El join de copias iguales da F(H)=4k. H tiene n=8k y grados 4k+1 o 4k+2: todo borrado regular pierde al menos n/2, alcanzable. D debe cerrar este negativo sin prolongar la búsqueda de variantes.

Continuación enviada y recepción confirmada: buscar un mecanismo positivo para el blanco `F(H)≥c0*m^(1/3)` bajo spread 1, o aislar la desigualdad exacta que impediría una recurrencia. **Blanco exploratorio, no resultado, no novedad afirmada ni reducción suficiente por sí sola.** No se dispone todavía del transporte de tamaño necesario desde un host arbitrario.
