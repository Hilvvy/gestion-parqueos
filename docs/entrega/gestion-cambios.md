# Gestión de cambios

Fecha y autoría se toman de los PR fusionados. La fecha es UTC; la responsabilidad de integración final corresponde a Hilvvy. Un PR puede contener aportes de varias personas.

| PR / fecha UTC | Cambio y justificación | Historias afectadas | Autor del PR |
| --- | --- | --- | --- |
| #11 / 2026-11-06 | Prototipo de reservas, accesos y disponibilidad con pruebas y CI. Base funcional y controles automáticos. | HU-01,02,04,05,07 | Hilvvy |
| #12 / 2026-11-13 | Integrar vehículos, QR local, permisos, ausencias y reportes en Django. Integrar reglas, vehículos y trazabilidad. | HU-01 a HU-07 | Hilvvy |
| #13 / 2026-11-13 | Completar flujos de la demo: administración, materias, alertas e indicadores. Adaptar flujos del prototipo del equipo. | HU-01,04,05,07,09 | Hilvvy |
| #14 / 2026-11-13 | Excel, correo ULACIT, reservas a 48 horas y sidebar Material/Metro. Atender refinamientos de alcance y navegación. | HU-09 a HU-12, TT-03 | Hilvvy |
| #20 / 2026-11-13 | Completar visitantes, ingresos excepcionales y acceso sin conexión. Resolver visitantes y continuidad temporal sin red. | HU-03,04,08 | Hilvvy |
| #23 / 2026-11-27 | Integrar recuperación de claves y confirmación QR de la demo v4. Recuperar acceso y limitar datos del QR. | HU-13,14 | Hilvvy |
| #24 / 2026-11-27 | Corregir coherencia de horarios, sesiones y movimientos sin conexión. Corregir discrepancias entre interfaz y servidor. | HU-01,04,06,08,12 | Hilvvy |
| #25 / 2026-11-27 | Impedir salidas anteriores al ingreso tras sincronización. Mantener orden temporal de movimientos. | HU-04,08 | Hilvvy |
| #60 / 2026-12-09 | TT-01 y TT-02: SQL Server 2022, Docker Compose, arquitectura y ADR. Completar portabilidad y despliegue reproducible. | TT-01,02; HU-02,06,09 | iZen308 |
| #45 / 2026-12-10 | Pruebas unitarias del cálculo de ocupación máxima. Aislar el cálculo de capacidad para probar límites. | HU-02 | iZen308 |
| #46 / 2026-12-10 | Cobertura, reportes y análisis de seguridad en CI. Medir cobertura y detectar problemas antes de integrar. | Todas; TT-01 | iZen308 |
| #64 / 2026-12-10 | Instalación confiable en Windows, macOS y Linux. Repetir instalación en varios sistemas. | TT-01 | iZen308 |
| #63 / 2026-12-10 | Demostración completa para la presentación (seed_demo). Preparar una demostración con datos coherentes. | Todas, datos demo | iZen308 |
| #65 / 2026-12-10 | Completa pruebas unitarias y protege los datos demo existentes. Completar pruebas y proteger cuentas existentes. | HU-01,04,09,11,12,14 | Hilvvy |

Enlaces: https://github.com/Hilvvy/gestion-parqueos/pull/NUMERO. Los registros de defectos están en defectos-y-causas.md; no se convierten las fechas de formalización de defectos en fechas de detección.
