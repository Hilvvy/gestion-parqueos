# Prueba cruzada con otro equipo

Estado: pendiente de confirmar el equipo evaluado, su producto y el acceso. Este archivo es el plan y formato de registro, no un acta ejecutada.

El issue #48 asignaba la evaluación al Grupo 2, pero David comentó el 8 de diciembre «Grupo dos somos nosotros no se puede coordinar con el mismo grupo». Esa observación ya existía y debe resolverse antes de atribuir resultados a otro equipo. El número del grupo evaluado queda por confirmar; no se modifica automáticamente el número del equipo en la portada del informe.

Fuente: [comentario de David en #48](https://github.com/Hilvvy/gestion-parqueos/issues/48#issuecomment-7520341195).

## Preparación

Confirmar primero qué equipo debe evaluarse. David coordina URL o instalación, repositorio, versión, cuentas de prueba, alcance permitido y fecha con ese equipo. Usar datos ficticios y un entorno de pruebas. El equipo evaluado confirma sus requisitos antes de ejecutar.

## Casos a adaptar al producto recibido

| ID | Objetivo | Comprobación |
| --- | --- | --- |
| PC-01 | Instalación y arranque | Seguir su manual desde un entorno limpio |
| PC-02 | Autenticación y roles | Acceso correcto y denegación sin permisos |
| PC-03 | Flujo principal | Entrada válida, persistencia y resultado esperado |
| PC-04 | Validaciones | Campos vacíos, formatos y límites definidos |
| PC-05 | Duplicación y estado | Repetir envío y comprobar consistencia |
| PC-06 | Errores y recuperación | Mensaje útil y datos conservados ante fallo |
| PC-07 | Privacidad | No exponer datos a otro usuario |
| PC-08 | Reportes o consultas | Verificar filtros y coincidencia con datos |

Cada caso debe registrar los doce campos de casos-prueba.md. Ninguno se considera aprobado antes de observar el resultado. Registrar capturas, versión, entorno y pasos de cada fallo.

## Formato del acta por completar

Fecha, producto y versión: pendientes. Participantes de ambos equipos: pendientes. Casos ejecutados y aprobados: pendientes. Defectos con severidad, prioridad, pasos y evidencia: pendientes. Recomendaciones, compromisos y confirmación de ambos equipos: pendientes.

Guardar el acta real y sus evidencias en OneDrive y enlazarlas al issue #48. La falta de prueba cruzada permanece visible en el informe final.

Los PR, issues, pruebas de regresión y mensajes de conformidad de Gestión de Parqueos sirven para evaluar nuestro producto y su proceso. Se documentan en calidad-proceso.md, casos-prueba.md y conformidad-equipo.md; no se convierten en una evaluación independiente del producto de otro equipo.
