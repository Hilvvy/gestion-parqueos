# Revisión de requisitos

Revisión técnica asistida durante la integración de Hilvvy. Actualización del 10 de diciembre de 2026, 22:15 (Costa Rica): se incorporó la conformidad del equipo aportada mediante capturas. La aplicación técnica del checklist y los mensajes de los compañeros se distinguen a continuación.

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
| HU-01 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Conservar criterios vigentes |
| HU-02 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Conservar criterios vigentes |
| HU-03 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Escenario alternativo corregido |
| HU-04 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Conservar criterios vigentes |
| HU-05 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Conservar criterios vigentes |
| HU-06 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Conservar criterios vigentes |
| HU-07 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Conservar criterios vigentes |
| HU-08 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Conservar criterios vigentes |
| HU-09 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Agregar escenarios de cierre |
| HU-10 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Agregar escenarios de cierre |
| HU-11 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Agregar escenarios de cierre |
| HU-12 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Agregar escenarios de cierre |
| HU-13 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Agregar escenarios de cierre |
| HU-14 | Criterios trazables a código y pruebas; conformidad general del backlog registrada | Agregar escenarios de cierre |

## Hallazgos

1. HU-03 prometía reprogramación sin implementación. Se reemplazó por visitante sin cuenta académica, sujeto a autorización y capacidad.
2. HU-09 a HU-14 no aparecían en el informe. Se incorporaron con escenarios y pruebas existentes.
3. La ventana de 48 horas limita el inicio; no sustituye clase, capacidad ni propiedad del vehículo. Se separaron esas reglas para evitar expectativas incorrectas.
4. El QR público es informativo; consultar el enlace no autoriza el ingreso ni sustituye a Seguridad.
5. Los horarios son autodeclarados o de demostración, sin validación contra matrícula institucional.
6. HU-09 a HU-14 son ampliaciones posteriores al backlog inicial. Su relación con RF/RNF se declara en trazabilidad.md sin inventar requisitos numerados retroactivos.

## Conformidad del equipo

Steven aportó tres capturas de la conversación. Edson respondió afirmativamente a la consulta explícita sobre el proyecto y las historias de usuario. Adrián aprobó su parte y dejó una observación sobre prepararse con el guion. David expresó conformidad general; su captura no muestra el mensaje al que responde.

La [constancia de revisión](conformidad-equipo.md) conserva las transcripciones, las horas visibles y el alcance. Los originales se guardaron en la copia local de entrega, dentro de `evidencia_revisiones`. No se publican las capturas en GitHub porque una muestra un teléfono personal.

Se registra la conformidad general de Edson sobre el proyecto y el backlog, junto con el checklist técnico aplicado a HU-01 a HU-14. Los mensajes no muestran una comprobación individual de cada criterio, una firma ni la ejecución de pruebas por los compañeros. Tampoco acreditan una prueba cruzada o compromisos por Sprint.
