# Escenarios de aceptación

Sustituye el escenario de reprogramación de HU-03, función que no existe. Se documentan los 18 escenarios de HU-09 a HU-14 y su prueba ejecutada.

## HU-09

| Escenario | Dado, cuando, entonces | Prueba aprobada |
| --- | --- | --- |
| Éxito | Dado un administrador, cuando crea un usuario con datos válidos, entonces se guarda la cuenta con su rol. | parking/tests/test_parity.py::test_create_account_from_custom_screen |
| Alternativo | Dado un usuario existente, cuando Administración edita sus datos, entonces conserva la contraseña. | parking/tests/test_parity.py::test_edit_user_does_not_reset_password |
| Error | Dado un estudiante u oficial, cuando intenta abrir Administración, entonces se deniega el acceso. | parking/tests/test_parity.py::test_management_is_not_available_to_students_or_officers |

## HU-10

| Escenario | Dado, cuando, entonces | Prueba aprobada |
| --- | --- | --- |
| Éxito | Dados filtros válidos y permiso de reportes, cuando se exporta Excel, entonces se conserva el conjunto filtrado con fechas nativas. | parking/tests/test_excel_email_window.py::test_excel_export_filters_native_dates_and_private_response |
| Alternativo | Dada una consulta sin resultados, cuando se exporta, entonces se obtiene un archivo válido sin filas de datos. | parking/tests/test_excel_email_window.py::test_excel_empty_results_and_invalid_filters |
| Error | Dado un estudiante, cuando intenta exportar Excel, entonces se deniega el acceso. | parking/tests/test_excel_email_window.py::test_excel_does_not_allow_student_access |

## HU-11

| Escenario | Dado, cuando, entonces | Prueba aprobada |
| --- | --- | --- |
| Éxito | Dado un reloj fijo, cuando el inicio es exactamente 48 horas después y la duración es positiva, entonces se acepta el límite temporal. | parking/tests/test_booking_rules_unit.py::test_booking_window |
| Alternativo | Dado un inicio dentro de 48 horas, cuando el final cae después del límite de anticipación, entonces esa regla temporal no lo rechaza; siguen aplicando clase y capacidad. | parking/tests/test_booking_rules_unit.py::test_booking_window |
| Error | Dado un inicio a 48 horas y un microsegundo, cuando se valida, entonces se rechaza sin crear una reserva. | parking/tests/test_booking_rules_unit.py::test_booking_window |

## HU-12

| Escenario | Dado, cuando, entonces | Prueba aprobada |
| --- | --- | --- |
| Éxito | Dada una cuenta institucional activa, cuando ingresa con correo y clave correctos, entonces inicia sesión. | parking/tests/test_parity_completion.py::test_login_requires_institutional_email |
| Alternativo | Dado un correo institucional con mayúsculas y espacios externos, cuando se valida, entonces se normaliza a minúsculas y sin espacios. | parking/tests/test_validators_unit.py::test_institutional_email_normalizes |
| Error | Dado un correo duplicado en datos heredados, cuando se intenta autenticar, entonces no se elige arbitrariamente una cuenta. | parking/tests/test_parity_completion.py::test_ambiguous_email_does_not_authenticate |

## HU-13

| Escenario | Dado, cuando, entonces | Prueba aprobada |
| --- | --- | --- |
| Éxito | Dado un estudiante con sesión abierta, cuando Administración restablece su clave, entonces la sesión anterior se invalida y se exige cambiar la temporal. | parking/tests/test_v4_passwords_confirmation.py::test_reset_invalidates_existing_sessions_and_forces_change |
| Alternativo | Dado un usuario que conoce su clave actual, cuando la cambia desde su perfil, entonces conserva esa sesión e invalida las otras. | parking/tests/test_v4_passwords_confirmation.py::test_change_password_keeps_current_session_and_revokes_others |
| Error | Dada una cuenta administrativa como objetivo, cuando se solicita restablecimiento operativo, entonces se rechaza. | parking/tests/test_v4_passwords_confirmation.py::test_reset_requires_admin_and_does_not_allow_admin_targets |

## HU-14

| Escenario | Dado, cuando, entonces | Prueba aprobada |
| --- | --- | --- |
| Éxito | Dado el UUID de una reserva, cuando se abre la confirmación pública, entonces aparecen estado, parqueo, horario y placa parcial sin identidad. | parking/tests/test_v4_passwords_confirmation.py::test_public_confirmation_contains_only_allowed_data |
| Alternativo | Dada una reserva cancelada, vencida o finalizada, cuando se consulta el mismo enlace, entonces se muestra su estado actual. | parking/tests/test_v4_passwords_confirmation.py::test_public_confirmation_shows_terminal_and_inside_states |
| Error | Dado un UUID inexistente, cuando se consulta, entonces se devuelve 404 y no se registra ingreso. | parking/tests/test_v4_passwords_confirmation.py::test_public_confirmation_unknown_code_and_read_only |

## HU-03

| Escenario | Dado, cuando, entonces | Prueba aprobada |
| --- | --- | --- |
| Alternativo corregido | Dado un visitante sin cuenta académica, cuando Administración registra su cita válida, entonces se genera código respetando cupo y franja, sin exigir horario de clase. | parking/tests/test_visitors_offline.py::test_visitor_reuses_capacity_and_code |
