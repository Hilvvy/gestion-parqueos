# Notas para la defensa

## 1. Gestión de Parqueos ULACIT

Abrir con la necesidad de coordinar reserva, ingreso y ocupación. Presentar al equipo según el orden de exposición acordado.

Fuente: Informe final, código 32b9720 y evidencia del 10/12/2026.

## 2. Reserva y acceso en un mismo registro

La problemática proviene de la propuesta del equipo. No hay medición de filas del campus para afirmar impacto real. Delimitar la demostración académica.

Fuente: Informe final, código 32b9720 y evidencia del 10/12/2026.

## 3. Monolito Django con reglas compartidas

Explicar por qué una transacción facilita proteger el último cupo. Modelos y servicios usan OOP, y las reglas puras se prueban sin base. Ideas funcionales del prototipo de Edson se adaptaron al repositorio Django.

Fuente: ADR-001 a ADR-003 y docs/arquitectura.md.

## 4. Catorce historias funcionales verificables

Mostrar una historia en GitHub y su vínculo con código y prueba. Los estados cerrados acreditan gestión del backlog, no aceptación institucional.

Fuente: docs/entrega/trazabilidad.md y issues #1 a #22.

## 5. Una reserva debe cumplir todas las reglas

Demostrar crear una reserva y cancelar otra. Probar un rechazo fuera de clase o fuera de 48 horas. Preparar el horario el mismo día. El final de la reserva puede superar las 48 horas si cumple clase y capacidad.

Fuente: CP-01, CP-02 y CP-15.

## 6. Seguridad valida el movimiento

Demostrar salida de la motocicleta ya dentro, para no esperar el inicio de una cita. Distinguir reserva futura de vehículo dentro y explicar la actualización cada cinco segundos.

Fuente: CP-04 a CP-07, CP-10 y CP-18.

## 7. La cola sin red conserva movimientos pendientes

No presentar un movimiento local como aceptado. La idempotencia protege reintentos. La cola no cambia de identidad cuando otra cuenta inicia sesión. Si el tiempo de exposición es corto, explicar con el test de navegador y conservar la demo en línea.

Fuente: CP-11, scripts/offline-sync.test.cjs y check_offline_browser.py.

## 8. Administración y reportes

Exportar un reporte filtrado y abrir el XLSX. Explicar que desactivar conserva historial. El restablecimiento invalida sesiones y exige cambio, pero no se aplica a objetivos administrativos.

Fuente: CP-08, CP-09, CP-13, CP-14, CP-17 y CP-19.

## 9. Las pruebas cubren reglas y recorridos

La cobertura no mide aceptación de requisitos. Hay 71 casos unitarios en los cuatro archivos nuevos, y el resto de la suite combina otros niveles. Mostrar el borde exacto de 48 horas con patch.

Fuente: JUnit, cobertura.xml y CI de main 32b9720.

## 10. Los defectos orientan la prevención

Distinguir cierre de issue de ausencia total de fallos. Los primeros siete se registraron después de corregirse. El Ishikawa está en el informe y señala hipótesis preventivas sin juzgar personas.

Fuente: Issues #26 a #44, #61, #62 y #66.

## 11. La instalación se valida en varios entornos

Abrir la ejecución de CI del commit evaluado. El benchmark local dio P95 de 0,0533 s para buscar y validar, y 0,2098 s para historial con 10 000 registros, sin red ni navegador. No extrapolar esos resultados al campus.

Fuente: Actions de main: 48495826201, 48495826383 y 48495826420.

## 12. Validación externa y cierre documental

Cerrar con alcance académico. Si el equipo completa estas actividades antes de presentar, actualizar el informe y esta diapositiva con evidencia real. El prototipo no integra matrícula, SSO ni hardware institucional.

Fuente: Issues #48, #53, #54 y #57.