# Casos de prueba

Fecha: 10 de diciembre de 2026. Se conservan CP-01 a CP-12 y se amplía hasta CP-19. Los resultados corresponden a pruebas ejecutadas, no a una firma de aceptación de usuarios. Cada caso contiene los doce campos solicitados.

## CP-01

| Campo | Valor |
| --- | --- |
| Identificador | CP-01 |
| Historia | HU-01 |
| Objetivo | Crear una reserva válida |
| Precondiciones | Estudiante con vehículo y clase activa |
| Pasos | Crear desde el formulario una cita dentro de clase |
| Resultado esperado | Confirmada, con UUID y QR privado |
| Estado | Aprobado |
| Datos de prueba | Vehículo ABC123; clase mañana, duración 2 h |
| Resultado obtenido | Se crea la reserva dentro de la clase |
| Evidencia | parking/tests/test_reservations.py::test_booking_through_form; evidencia/pruebas-junit.xml; parking/tests/test_reservations.py::test_reservation_normalizes_plate; parking/tests/test_integrated_flows.py::test_detail_and_local_qr_are_private |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-02

| Campo | Valor |
| --- | --- |
| Identificador | CP-02 |
| Historia | HU-01 |
| Objetivo | Rechazar una franja fuera de clase |
| Precondiciones | Mismo escenario, franja sin clase |
| Pasos | Solicitar la reserva fuera del horario |
| Resultado esperado | ValidationError y reserva rechazada |
| Estado | Aprobado |
| Datos de prueba | Inicio fuera del bloque académico |
| Resultado obtenido | El servicio rechaza la franja |
| Evidencia | parking/tests/test_reservations.py::test_rejects_outside_class_schedule; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-03

| Campo | Valor |
| --- | --- |
| Identificador | CP-03 |
| Historia | HU-02 |
| Objetivo | Proteger el último cupo concurrente |
| Precondiciones | Parqueo con un espacio, dos conexiones |
| Pasos | Lanzar dos solicitudes simultáneas |
| Resultado esperado | Una reserva aceptada y otra rechazada |
| Estado | Aprobado |
| Datos de prueba | Capacidad 1; asignación explícita y automática |
| Resultado obtenido | Solo se confirma una solicitud en cada variante |
| Evidencia | parking/tests/test_concurrency.py::test_two_requests_for_last_space; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-04

| Campo | Valor |
| --- | --- |
| Identificador | CP-04 |
| Historia | HU-04 |
| Objetivo | Registrar ingreso y salida |
| Precondiciones | Reserva vigente y oficial autorizado |
| Pasos | Validar ingreso y luego salida |
| Resultado esperado | Estados y eventos con oficial y hora |
| Estado | Aprobado |
| Datos de prueba | ABC123; reserva dentro de tolerancia |
| Resultado obtenido | Ambos movimientos quedan auditados |
| Evidencia | parking/tests/test_reservations.py::test_entry_and_exit_record_audit; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-05

| Campo | Valor |
| --- | --- |
| Identificador | CP-05 |
| Historia | HU-04 |
| Objetivo | Denegar acceso a otro parqueo |
| Precondiciones | Oficial sin asignación al parqueo de la reserva |
| Pasos | Consultar y operar esa reserva |
| Resultado esperado | No revela ni modifica la reserva ajena |
| Estado | Aprobado |
| Datos de prueba | Dos parqueos; asignación al primero |
| Resultado obtenido | Las operaciones fuera de asignación se rechazan |
| Evidencia | parking/tests/test_integrated_flows.py::test_officer_cannot_view_or_operate_another_lot; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-06

| Campo | Valor |
| --- | --- |
| Identificador | CP-06 |
| Historia | HU-05 |
| Objetivo | Actualizar ocupación física |
| Precondiciones | Reserva e inicio de sesión de Seguridad |
| Pasos | Registrar ingreso, consultar disponibilidad y salir |
| Resultado esperado | Ocupación aumenta al ingresar y baja al salir |
| Estado | Aprobado |
| Datos de prueba | Un espacio; reserva confirmada |
| Resultado obtenido | La API refleja ingreso y salida |
| Evidencia | parking/tests/test_reservations.py::test_http_entry_updates_availability_and_exit_releases_it; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-07

| Campo | Valor |
| --- | --- |
| Identificador | CP-07 |
| Historia | HU-06 |
| Objetivo | Vencer una ausencia una sola vez |
| Precondiciones | Reserva sin ingreso al superar la tolerancia |
| Pasos | Ejecutar vencimiento dos veces |
| Resultado esperado | Vencida y un solo evento de ausencia |
| Estado | Aprobado |
| Datos de prueba | Reloj fijado en el límite y después del límite |
| Resultado obtenido | Se respeta el borde y no se duplica la auditoría |
| Evidencia | parking/tests/test_integrated_flows.py::test_expiry_boundary_and_idempotent_audit; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-08

| Campo | Valor |
| --- | --- |
| Identificador | CP-08 |
| Historia | HU-07 |
| Objetivo | Exportar los filtros del historial |
| Precondiciones | Seguridad con permiso de reportes |
| Pasos | Filtrar por placa y fechas, exportar CSV |
| Resultado esperado | Mismo conjunto en pantalla y archivo |
| Estado | Aprobado |
| Datos de prueba | Dos placas y fechas distintas |
| Resultado obtenido | Vista y CSV comparten el conjunto filtrado |
| Evidencia | parking/tests/test_integrated_flows.py::test_report_and_csv_share_plate_and_date_filters; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-09

| Campo | Valor |
| --- | --- |
| Identificador | CP-09 |
| Historia | HU-13 |
| Objetivo | Recuperar acceso con clave temporal |
| Precondiciones | Estudiante con una sesión anterior |
| Pasos | Restablecer como administrador e ingresar con clave temporal |
| Resultado esperado | Sesión previa inválida; cambio obligatorio |
| Estado | Aprobado |
| Datos de prueba | Claves diferentes; cuenta estudiantil |
| Resultado obtenido | La sesión anterior expira y se exige cambiar clave |
| Evidencia | parking/tests/test_v4_passwords_confirmation.py::test_reset_invalidates_existing_sessions_and_forces_change; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-10

| Campo | Valor |
| --- | --- |
| Identificador | CP-10 |
| Historia | HU-14 |
| Objetivo | Consultar QR con datos mínimos |
| Precondiciones | Reserva existente y visitante público |
| Pasos | Abrir confirmación pública |
| Resultado esperado | No muestra nombre, correo, cédula ni datos del visitante |
| Estado | Aprobado |
| Datos de prueba | Reserva regular y visitante |
| Resultado obtenido | Solo se muestran los campos públicos permitidos |
| Evidencia | parking/tests/test_v4_passwords_confirmation.py::test_public_confirmation_contains_only_allowed_data; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-11

| Campo | Valor |
| --- | --- |
| Identificador | CP-11 |
| Historia | HU-08 |
| Objetivo | Conciliar movimientos sin duplicarlos |
| Precondiciones | Oficial asignado y reserva activa |
| Pasos | Enviar ingreso y salida capturados; repetir UUID |
| Resultado esperado | Estados correctos y efecto único por UUID |
| Estado | Aprobado |
| Datos de prueba | Dos eventos con horas capturadas válidas |
| Resultado obtenido | El reintento conserva el resultado sin duplicar movimientos |
| Evidencia | parking/tests/test_visitors_offline.py::test_offline_entry_exit_and_idempotent_retry; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-12

| Campo | Valor |
| --- | --- |
| Identificador | CP-12 |
| Historia | HU-01, HU-04, HU-07 |
| Objetivo | Recorrer reserva, acceso y reporte |
| Precondiciones | Datos aislados y roles configurados |
| Pasos | Reservar, ingresar, salir y consultar historial |
| Resultado esperado | Ciclo completo consistente por rol |
| Estado | Aprobado |
| Datos de prueba | Estudiante, oficial y administrador de prueba |
| Resultado obtenido | Finaliza la reserva y conserva trazabilidad |
| Evidencia | parking/tests/test_complete_journey.py::test_student_to_officer_to_administration_journey; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-13

| Campo | Valor |
| --- | --- |
| Identificador | CP-13 |
| Historia | HU-09 |
| Objetivo | Crear un usuario desde Administración |
| Precondiciones | Administrador autenticado |
| Pasos | Completar y enviar la pantalla de creación |
| Resultado esperado | Cuenta y perfil creados con rol correcto |
| Estado | Aprobado |
| Datos de prueba | Correo institucional y contraseña válida |
| Resultado obtenido | La cuenta se crea desde la pantalla propia |
| Evidencia | parking/tests/test_parity.py::test_create_account_from_custom_screen; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-14

| Campo | Valor |
| --- | --- |
| Identificador | CP-14 |
| Historia | HU-10 |
| Objetivo | Exportar Excel filtrado |
| Precondiciones | Usuario con permiso de reportes |
| Pasos | Aplicar filtros y descargar XLSX |
| Resultado esperado | Fechas nativas, filtros respetados y respuesta privada |
| Estado | Aprobado |
| Datos de prueba | Rango de fechas, placa y estado |
| Resultado obtenido | Se abre y comprueba el libro XLSX y su contenido |
| Evidencia | parking/tests/test_excel_email_window.py::test_excel_export_filters_native_dates_and_private_response; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-15

| Campo | Valor |
| --- | --- |
| Identificador | CP-15 |
| Historia | HU-11 |
| Objetivo | Verificar los bordes de 48 horas |
| Precondiciones | Reloj fijado y franja con duración positiva |
| Pasos | Validar ahora, futuro, 48 h y exceso mínimo |
| Resultado esperado | Acepta 48 h exactas; rechaza exceso, pasado y duración inválida |
| Estado | Aprobado |
| Datos de prueba | 12 variantes, incluyendo 48 h + 1 microsegundo |
| Resultado obtenido | Pasan las 12 variantes unitarias sin base de datos |
| Evidencia | parking/tests/test_booking_rules_unit.py::test_booking_window; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-16

| Campo | Valor |
| --- | --- |
| Identificador | CP-16 |
| Historia | HU-12 |
| Objetivo | Exigir correo institucional al ingresar |
| Precondiciones | Cuenta con correo institucional |
| Pasos | Intentar acceso con correo y con identificador corto |
| Resultado esperado | Solo acepta el correo institucional |
| Estado | Aprobado |
| Datos de prueba | Cuenta y contraseña correctas; identificador corto alternativo |
| Resultado obtenido | El acceso por identificador corto se rechaza |
| Evidencia | parking/tests/test_parity_completion.py::test_login_requires_institutional_email; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-17

| Campo | Valor |
| --- | --- |
| Identificador | CP-17 |
| Historia | HU-13 |
| Objetivo | Proteger cuentas administrativas |
| Precondiciones | Estudiante, oficial y administrador |
| Pasos | Intentar restablecimiento sin autorización o sobre administrador |
| Resultado esperado | Permiso denegado y clave conservada |
| Estado | Aprobado |
| Datos de prueba | Actor sin rol administrativo y objetivo administrador |
| Resultado obtenido | El servicio bloquea ambos supuestos |
| Evidencia | parking/tests/test_v4_passwords_confirmation.py::test_reset_requires_admin_and_does_not_allow_admin_targets; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-18

| Campo | Valor |
| --- | --- |
| Identificador | CP-18 |
| Historia | HU-14 |
| Objetivo | Reflejar estados finales en el QR |
| Precondiciones | Reserva cancelada, vencida o finalizada |
| Pasos | Consultar la confirmación pública |
| Resultado esperado | Muestra el estado vigente sin autorizar ingreso |
| Estado | Aprobado |
| Datos de prueba | Estados parametrizados de reserva |
| Resultado obtenido | La confirmación refleja cada estado probado |
| Evidencia | parking/tests/test_v4_passwords_confirmation.py::test_public_confirmation_shows_terminal_and_inside_states; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |

## CP-19

| Campo | Valor |
| --- | --- |
| Identificador | CP-19 |
| Historia | HU-03 |
| Objetivo | Crear una visita autorizada |
| Precondiciones | Administrador y parqueo con capacidad |
| Pasos | Registrar visitante, placa y franja |
| Resultado esperado | Crea código y respeta capacidad |
| Estado | Aprobado |
| Datos de prueba | Visitante sin cuenta ni clase |
| Resultado obtenido | La visita reutiliza el control de capacidad y el UUID |
| Evidencia | parking/tests/test_visitors_offline.py::test_visitor_reuses_capacity_and_code; evidencia/pruebas-junit.xml |
| Responsable | Ejecución automatizada de integración, cuenta Hilvvy |
| Fecha | 2026-12-10 |
