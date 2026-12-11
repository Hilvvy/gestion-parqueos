# Calidad del proceso: reconstrucción del historial

Consulta: 10/12/2026 23:27, hora de Costa Rica. Se revisaron los issues y PR reales hasta la integración #68, commit documental b3aea2c. El código de producto evaluado sigue siendo 32b9720.

## Método y alcance

Se agrupan los registros en seis ventanas semanales de lunes a domingo, desde la semana de la primera integración de producto. La última ventana termina en la consulta y es parcial. Se usan fechas locales UTC-06:00; por ejemplo, un merge del 13 de noviembre a las 03:17 UTC ocurrió el 12 de noviembre a las 21:17 en Costa Rica.

Estas ventanas son una reconstrucción para analizar el proceso, no fechas de Sprint aprobadas retrospectivamente. GitHub conserva tres hitos, sin fecha de vencimiento; el Project no tiene un campo de Sprint ni una línea base de compromisos por iteración. Por eso se mide cierre del backlog existente y ritmo de entrega, sin llamarlos cumplimiento de un compromiso no registrado.

Las historias consideradas son HU-01 a HU-14 (issues #3 a #10, #15 a #18, #21 y #22). Los habilitadores son TT-01, TT-02 y TT-03 (#1, #2 y #19). Los eventos closed/reopened permiten reconstruir el estado en cada límite; no se encontraron reaperturas en estos diecisiete registros. Los PR posteriores a #68 quedan fuera del conjunto medido.

## Entregas por periodo de 2026

| Periodo local | PR fusionados | HU cerradas | TT cerradas | Autores de PR |
| --- | --- | --- | --- | --- |
| 02 a 08 nov | [#11](https://github.com/Hilvvy/gestion-parqueos/pull/11) | 0 | Ninguno | Hilvvy |
| 09 a 15 nov | [#12](https://github.com/Hilvvy/gestion-parqueos/pull/12), [#13](https://github.com/Hilvvy/gestion-parqueos/pull/13), [#14](https://github.com/Hilvvy/gestion-parqueos/pull/14), [#20](https://github.com/Hilvvy/gestion-parqueos/pull/20) | 12 | [#19](https://github.com/Hilvvy/gestion-parqueos/issues/19) | Hilvvy |
| 16 a 22 nov | Ninguno | 0 | Ninguno | Sin integración |
| 23 a 29 nov | [#23](https://github.com/Hilvvy/gestion-parqueos/pull/23), [#24](https://github.com/Hilvvy/gestion-parqueos/pull/24), [#25](https://github.com/Hilvvy/gestion-parqueos/pull/25) | 2 | Ninguno | Hilvvy |
| 30 nov a 06 dic | Ninguno | 0 | Ninguno | Sin integración |
| 07 a 10 dic, parcial | [#60](https://github.com/Hilvvy/gestion-parqueos/pull/60), [#45](https://github.com/Hilvvy/gestion-parqueos/pull/45), [#46](https://github.com/Hilvvy/gestion-parqueos/pull/46), [#64](https://github.com/Hilvvy/gestion-parqueos/pull/64), [#63](https://github.com/Hilvvy/gestion-parqueos/pull/63), [#65](https://github.com/Hilvvy/gestion-parqueos/pull/65), [#67](https://github.com/Hilvvy/gestion-parqueos/pull/67), [#68](https://github.com/Hilvvy/gestion-parqueos/pull/68) | 0 | [#1](https://github.com/Hilvvy/gestion-parqueos/issues/1), [#2](https://github.com/Hilvvy/gestion-parqueos/issues/2) | Hilvvy, iZen308 |

Resultado: catorce historias cerradas y dieciséis PR fusionados, catorce de producto y dos de documentación (#67 y #68). La ausencia de merges en una semana no demuestra ausencia de trabajo. La autoría de un PR identifica la cuenta que lo abrió, no todo el esfuerzo ni todos los aportes del equipo.

## Cierre del backlog al inicio de cada ventana

| Periodo local | HU abiertas al inicio | HU creadas | HU iniciales cerradas | HU abiertas al final | Cierre del backlog inicial |
| --- | --- | --- | --- | --- | --- |
| 02 a 08 nov | 8 | 0 | 0 | 8 | 0 % |
| 09 a 15 nov | 8 | 4 | 8 | 0 | 100 % |
| 16 a 22 nov | 0 | 0 | 0 | 0 | No aplica |
| 23 a 29 nov | 0 | 2 | 0 | 0 | No aplica |
| 30 nov a 06 dic | 0 | 0 | 0 | 0 | No aplica |
| 07 a 10 dic, parcial | 0 | 0 | 0 | 0 | No aplica |

Fórmula: HU que estaban abiertas al inicio y cerraron en la ventana / HU abiertas al inicio × 100. Cuando no había historias abiertas al inicio se muestra No aplica, no cien por ciento. En la semana del 9 al 15 de noviembre se cerraron las ocho historias iniciales y cuatro nuevas: 8/8 = 100 % del backlog inicial, doce cierres en total. Las dos historias nuevas del 26 de noviembre no formaban parte del backlog inicial de esa semana.

Esta proporción mide resolución del backlog observado. No demuestra que esas ocho historias fueran el compromiso de un Sprint ni permite calcular desviación respecto de una planificación que no se conserva.

## Arrastre observable

| Periodo local | HU que permanecían abiertas | TT que permanecían abiertas |
| --- | --- | --- |
| 02 a 08 nov | [#3](https://github.com/Hilvvy/gestion-parqueos/issues/3), [#4](https://github.com/Hilvvy/gestion-parqueos/issues/4), [#5](https://github.com/Hilvvy/gestion-parqueos/issues/5), [#6](https://github.com/Hilvvy/gestion-parqueos/issues/6), [#7](https://github.com/Hilvvy/gestion-parqueos/issues/7), [#8](https://github.com/Hilvvy/gestion-parqueos/issues/8), [#9](https://github.com/Hilvvy/gestion-parqueos/issues/9), [#10](https://github.com/Hilvvy/gestion-parqueos/issues/10) | [#1](https://github.com/Hilvvy/gestion-parqueos/issues/1), [#2](https://github.com/Hilvvy/gestion-parqueos/issues/2) |
| 09 a 15 nov | Ninguno | [#1](https://github.com/Hilvvy/gestion-parqueos/issues/1), [#2](https://github.com/Hilvvy/gestion-parqueos/issues/2) |
| 16 a 22 nov | Ninguno | [#1](https://github.com/Hilvvy/gestion-parqueos/issues/1), [#2](https://github.com/Hilvvy/gestion-parqueos/issues/2) |
| 23 a 29 nov | Ninguno | [#1](https://github.com/Hilvvy/gestion-parqueos/issues/1), [#2](https://github.com/Hilvvy/gestion-parqueos/issues/2) |
| 30 nov a 06 dic | Ninguno | [#1](https://github.com/Hilvvy/gestion-parqueos/issues/1), [#2](https://github.com/Hilvvy/gestion-parqueos/issues/2) |
| 07 a 10 dic, parcial | Ninguno | Ninguno |

Las ocho historias iniciales permanecían abiertas después de la primera integración del 6 de noviembre. Su cierre ocurrió el 12 de noviembre, tras completar los flujos y controles. No se presenta el incremento inicial como finalización de todo el backlog.

TT-01 y TT-02 siguieron abiertos durante cinco ventanas y cerraron el 8 de diciembre con #60. Su permanencia desde la apertura fue de aproximadamente 42 días. Esto muestra arrastre técnico, pero no atraso frente a un vencimiento: los hitos no tienen fecha límite registrada. TT-03 se creó y cerró el 12 de noviembre.

## Hitos y responsabilidad registrada

| Issue | Hito actual | Apertura local | Cierre local | Asignación actual |
| --- | --- | --- | --- | --- |
| #1 | Primer entregable | 27/10/2026 | 08/12/2026 | iZen308 |
| #2 | Segundo entregable | 27/10/2026 | 08/12/2026 | iZen308 |
| #19 | Entrega final | 12/11/2026 | 12/11/2026 | Sin asignación |

La mayoría de las historias funcionales no tiene persona asignada en GitHub. Las integraciones funcionales #11 a #25 figuran a nombre de Hilvvy. La infraestructura, arquitectura, capacidad, CI, instalación y datos demo #45, #46, #60, #63 y #64 figuran a nombre de iZen308. #65 documenta el cierre de pruebas y la corrección de cuentas demo bajo Hilvvy. Estas cuentas no sustituyen el reconocimiento de ideas o aportes que no aparecen como commits.

## Desviaciones y acciones de mejora

1. La infraestructura y los ADR se completaron después del primer incremento. Acción propuesta: cerrar sus criterios con una instalación limpia desde el primer entregable y revisar el arrastre técnico en cada revisión.
2. HU-09 a HU-12 se registraron pocos segundos después de integrar #14. Es un registro posterior a la implementación, no evidencia de que se planificaran al comenzar una iteración. Acción propuesta: abrir y estimar las ampliaciones antes de programarlas.
3. #24 y #25 corrigieron diferencias entre horarios, interfaz, sesiones y orden de movimientos. Acción propuesta: conservar pruebas de bordes temporales, reintentos y cambios de cuenta como parte de la regresión.
4. SQL Server reveló defectos de portabilidad #61 y #62; la revisión de seed_demo detectó #66. Acción propuesta: mantener los dos motores en CI y comprobar conservación de datos además del arranque.
5. Los hitos no tienen vencimiento y el Project no conserva compromisos de Sprint. Acción propuesta: registrar al inicio fechas, historias, responsables y estimaciones, y anotar los cambios de alcance mientras ocurren.

Las acciones son recomendaciones de este análisis. No se atribuyen a reuniones o acuerdos que no hayan quedado registrados.

## Evidencia reproducible

evidencia/proceso-fuentes.json conserva números, fechas, estados, asignaciones actuales, eventos de cierre, hitos y PR consultados. evidencia/proceso-metricas.json contiene las ventanas y los conjuntos exactos usados en los cálculos. Se comprobó por ventana: abiertas al inicio + creadas - cerradas = abiertas al final; la suma de cierres es catorce y la de PR es dieciséis.

El tiempo entre apertura y cierre de issues creados después de implementar no mide tiempo de desarrollo; por ello no se utiliza como velocidad. Los puntos o compromisos de Sprint faltantes no se rellenan mediante estimaciones retrospectivas.

## Grabaciones

Steven se encarga de localizar y organizar las grabaciones pendientes (#53). Este análisis usa exclusivamente el historial de GitHub y no atribuye acuerdos al contenido de los videos.
