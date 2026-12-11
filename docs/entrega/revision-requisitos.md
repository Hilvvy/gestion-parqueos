# Revisión de requisitos

Fecha: 10 de diciembre de 2026. Revisión técnica asistida realizada durante la integración de Hilvvy. No se presenta como revisión independiente de otro integrante.

## Checklist aplicado

| Criterio | Comprobación |
| --- | --- |
| Claridad | Actor, acción y beneficio identificables |
| Verificabilidad | Criterios observables con datos y resultado esperado |
| Independencia | Dependencias declaradas sin ocultar reglas compartidas |
| Cobertura | Camino válido, alternativo y error |
| Trazabilidad | Issue, código, prueba y defecto relacionados |
| Coherencia | No promete funciones ausentes |

| Historia | Resultado de revisión | Acción |
| --- | --- | --- |
| HU-01 | Criterios trazables a código y pruebas; revisión por pares pendiente | Conservar criterios vigentes |
| HU-02 | Criterios trazables a código y pruebas; revisión por pares pendiente | Conservar criterios vigentes |
| HU-03 | Criterios trazables a código y pruebas; revisión por pares pendiente | Escenario alternativo corregido |
| HU-04 | Criterios trazables a código y pruebas; revisión por pares pendiente | Conservar criterios vigentes |
| HU-05 | Criterios trazables a código y pruebas; revisión por pares pendiente | Conservar criterios vigentes |
| HU-06 | Criterios trazables a código y pruebas; revisión por pares pendiente | Conservar criterios vigentes |
| HU-07 | Criterios trazables a código y pruebas; revisión por pares pendiente | Conservar criterios vigentes |
| HU-08 | Criterios trazables a código y pruebas; revisión por pares pendiente | Conservar criterios vigentes |
| HU-09 | Criterios trazables a código y pruebas; revisión por pares pendiente | Agregar escenarios de cierre |
| HU-10 | Criterios trazables a código y pruebas; revisión por pares pendiente | Agregar escenarios de cierre |
| HU-11 | Criterios trazables a código y pruebas; revisión por pares pendiente | Agregar escenarios de cierre |
| HU-12 | Criterios trazables a código y pruebas; revisión por pares pendiente | Agregar escenarios de cierre |
| HU-13 | Criterios trazables a código y pruebas; revisión por pares pendiente | Agregar escenarios de cierre |
| HU-14 | Criterios trazables a código y pruebas; revisión por pares pendiente | Agregar escenarios de cierre |

## Hallazgos

1. HU-03 prometía reprogramación sin implementación. Se reemplazó por visitante sin cuenta académica, sujeto a autorización y capacidad.
2. HU-09 a HU-14 no aparecían en el informe. Se incorporaron con escenarios y pruebas existentes.
3. La ventana de 48 horas limita el inicio; no sustituye clase, capacidad ni propiedad del vehículo. Se separaron esas reglas para evitar expectativas incorrectas.
4. El QR público es informativo; consultar el enlace no autoriza el ingreso ni sustituye a Seguridad.
5. Los horarios son autodeclarados o de demostración, sin validación contra matrícula institucional.
6. HU-09 a HU-14 son ampliaciones posteriores al backlog inicial. Su relación con RF/RNF se declara en trazabilidad.md sin inventar requisitos numerados retroactivos.

## Revisión por pares pendiente

Otro integrante debe contrastar los catorce renglones con los issues, registrar nombre, fecha, observaciones y conformidad o cambios. La tabla no contiene una firma ni una aceptación atribuida a alguien que no revisó. El PR #65 solicita revisión a iZen308 para los cambios técnicos; esa solicitud no acredita la revisión del backlog.
