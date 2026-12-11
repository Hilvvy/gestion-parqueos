# Defectos, Pareto y causas

Corte: 10 de diciembre de 2026. Fuente: etiquetas y estados de los issues del repositorio, conservados en evidencia/defectos.json. El conjunto original solicitado comprende 19 hallazgos (#26 a #44), todos cerrados. El corte ampliado incluye DEF-20 y DEF-21 (#61 y #62), más DEF-22 (#66): 22 cerrados de 22 registrados. El estado cerrado es un dato de gestión; no significa ausencia total de defectos.

Los primeros siete registros son posteriores a la corrección del prototipo. Su fecha de creación no mide cuándo se detectó el defecto. No se calcula tiempo medio de reparación con esas fechas.

## Clasificación

| Módulo | Cantidad | Porcentaje |
| --- | --- | --- |
| acceso | 7 | 31.8 % |
| citas | 6 | 27.3 % |
| identidad | 5 | 22.7 % |
| disponibilidad | 2 | 9.1 % |
| reportes | 2 | 9.1 % |

Severidades: alta: 10, baja: 3, media: 9. Se conservan las etiquetas existentes, sin reclasificar retrospectivamente para mejorar el resultado.

## Pareto

![Pareto por módulo](figuras/pareto.png)

Acceso concentra 7 de 22 hallazgos (31.8 %). No se fuerza una relación 80/20: el gráfico muestra la concentración observada. La prioridad preventiva es probar estados, reloj del dispositivo, orden de eventos y permisos antes de integrar cambios del modo sin conexión.

## Ishikawa

![Ishikawa de acceso](figuras/ishikawa.png)

Las ramas de tiempo, estados, datos y permisos se apoyan en los síntomas y correcciones de #27, #33, #35, #37, #38, #41 y #43. La rama de pruebas preventivas es una recomendación del análisis, no una causa organizacional demostrada ni una evaluación de personas.

## Acciones preventivas

1. Fijar el reloj en pruebas del plazo de llegada y conservar hora capturada y recibida.
2. Ordenar ingreso y salida antes de aplicar la cola; repetir UUID para comprobar idempotencia.
3. Revalidar permisos y cuenta al sincronizar, limpiar la copia local al perder autorización.
4. Ejecutar regresión en SQLite y SQL Server: la portabilidad reveló #61 y #62.
5. Mantener datos demo repetibles y pruebas de conservación de cuentas (#66).

## Registro

| Issue | Descripción | Módulo | Severidad | Estado |
| --- | --- | --- | --- | --- |
| #26 | El panel de disponibilidad usaba totales manuales en lugar de reservas reales | disponibilidad | alta | Cerrado |
| #27 | Las reservas e ingresos no aparecían en el panel del oficial asignado | acceso | alta | Cerrado |
| #28 | La exportación del historial a CSV fallaba | reportes | media | Cerrado |
| #29 | La pantalla de inicio de sesión mostraba credenciales de demostración | identidad | alta | Cerrado |
| #30 | El QR contenía un enlace sin confirmación útil | citas | alta | Cerrado |
| #31 | Las reglas de anticipación y cancelación eran inconsistentes | citas | alta | Cerrado |
| #32 | Administración no podía restablecer claves de usuarios operativos | identidad | media | Cerrado |
| #33 | Una salida en línea podía quedar antes del ingreso con el reloj del dispositivo adelantado | acceso | alta | Cerrado |
| #34 | Se ofrecía cancelar una cita que ya había comenzado | citas | media | Cerrado |
| #35 | La consola ofrecía Ingreso para citas futuras o fuera de tolerancia | acceso | media | Cerrado |
| #36 | Próxima reserva podía mostrar una cita fuera de tolerancia aún no procesada | citas | baja | Cerrado |
| #37 | La cola local podía devolver la salida antes que el ingreso al recargar | acceso | alta | Cerrado |
| #38 | Una sesión invalidada dejaba datos visibles en la consola local | acceso | alta | Cerrado |
| #39 | La cuenta podía cambiar entre preparar y enviar una cola sin conexión | identidad | alta | Cerrado |
| #40 | Un ingreso excepcional podía retener el cupo de una inasistencia no procesada | disponibilidad | media | Cerrado |
| #41 | Un ingreso capturado a tiempo y sincronizado tarde conservaba la marca de vencido | acceso | media | Cerrado |
| #42 | El reglamento aceptaba una tolerancia de llegada de cero minutos | citas | media | Cerrado |
| #43 | La sincronización devolvía error de servidor ante datos mal formados | acceso | baja | Cerrado |
| #44 | El historial de auditoría repetía consultas por cada evento | reportes | baja | Cerrado |
| #61 | La migración 0003 fallaba en SQL Server por una restricción con NOT | identidad | alta | Cerrado |
| #62 | process_no_shows cerraba la conexión de una transacción abierta | citas | media | Cerrado |
| #66 | La semilla modificaba cuentas existentes que nunca habían ingresado | identidad | media | Cerrado |

Cada número corresponde a https://github.com/Hilvvy/gestion-parqueos/issues/NUMERO. La reprueba automatizada actual está en evidencia/pruebas-junit.xml. #44 se verificó mediante inspección de precarga de relaciones, no mediante una prueba específica de número de consultas. Los otros vínculos de reprueba se conservan en el issue y en la matriz de casos.
