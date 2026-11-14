# Compuerta de C-ZS-certificados-remotos: FAIL

- Casos: 1 de 1 pasaron

## Fallas (1)

- actual.json es de otro estado del código: volver a correr ejecutar.mjs (si ya se corrió hace un momento: los casos escriben archivos dentro del repo que cambian en cada corrida; agregarlos a .gitignore)

## Para una persona (3)

- no hay medición de mutación (mutar.mjs): no se sabe si los casos en verde detectan algo
- no hay casos.json aprobado (trazabilidad.mjs --aceptar): los casos propuestos no los revisó una persona
- no hay requisitos.json aprobado (certificar.mjs --aceptar): la verdad de las pruebas no está certificada
