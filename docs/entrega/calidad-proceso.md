# Calidad del proceso y entregas

Corte: 10 de diciembre de 2026. GitHub conserva issues, estimaciones y PR; el Project no contiene un campo de Sprint ni una línea base histórica de compromiso. Las semanas del informe anterior no bastan para calcular cumplimiento. Por ello no se asignan retrospectivamente fechas de Sprint ni puntos comprometidos.

## Entregas verificables por periodo

| Periodo calendario UTC | PR fusionados | Cantidad | Autores de PR |
| --- | --- | --- | --- |
| 2026-11-01 a 2026-11-07 | #11 | 1 | Hilvvy |
| 2026-11-08 a 2026-11-14 | #20, #14, #13, #12 | 4 | Hilvvy |
| 2026-11-22 a 2026-11-28 | #25, #24, #23 | 3 | Hilvvy |
| 2026-12-06 a 2026-12-10 | #65, #64, #63, #60, #46, #45 | 6 | Hilvvy, iZen308 |

Métrica reproducible: 14 PR fusionados hasta el corte. La cantidad describe entregas técnicas y no velocidad Scrum. Los periodos usan fecha UTC de mergedAt; una integración nocturna puede corresponder al día anterior en Costa Rica. No se comparan personas por cantidad de PR ni se equipara tamaño de PR con esfuerzo.

## Registro de Sprint pendiente de confirmar

| Dato | Estado / método |
| --- | --- |
| Fecha inicial y final | Pendiente de acta o confirmación del equipo |
| Historias comprometidas al inicio | Pendiente de evidencia de planificación |
| Historias completadas dentro del Sprint | Cruzar cierres y PR con las fechas confirmadas |
| Historias trasladadas | Diferencia entre compromiso y terminado, con motivo documentado |
| Responsables | Usar asignaciones y confirmación del equipo, no solo autoría Git |
| Cumplimiento | Terminadas comprometidas / comprometidas × 100; no calculable sin denominador |
| Velocidad | Puntos aceptados por Sprint; no calculable sin Sprint confirmado |

## Hallazgos y mejora

Los pendientes originales de infraestructura se cerraron en el PR #60; esto muestra por qué se debe separar incremento funcional de criterios técnicos completos. Las regresiones de sincronización motivaron pruebas de tiempo, recarga y cambio de cuenta (#24 y #25). Los datos demo y la instalación en varios sistemas se reforzaron en #63 y #64; la revisión encontró y corrigió la conservación de cuentas en #65.

Acciones propuestas: registrar compromiso antes de cada Sprint, enlazar PR a la historia, conservar actas con fecha y exigir CI del mismo commit antes de integrar. Son recomendaciones del cierre; no se atribuyen a una ceremonia que no se haya revisado.

## Reuniones localizadas

En OneDrive se verificaron cuatro MP4 por nombre: 13/10/2026 20:15:02, 20/10/2026 20:13:18, 27/10/2026 20:10:35 y 03/11/2026 21:10:56. La carpeta se renombró Grabaciones del Proyecto y se movió a la raíz del curso. Los nombres acreditan existencia y fecha nominal, no contenido, asistentes, acuerdos ni tipo de ceremonia. La del 30/09/2026 y dos Daily más una Sprint Review nuevas siguen pendientes de localizar o realizar.
