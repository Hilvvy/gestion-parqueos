# Matriz de trazabilidad

Corte: 10 de diciembre de 2026. RF-01 a RF-07 y RNF-04 a RNF-06 conservan los identificadores del backlog inicial; los sufijos explicativos son relaciones de refinamiento, no requisitos institucionales nuevos. Las rutas Python parten de parking/. Las pruebas concretas y el resultado obtenido se detallan en casos-prueba.md.

| Historia / issue | Requisito | Código | Casos | Defectos relacionados | Resultado |
| --- | --- | --- | --- | --- | --- |
| HU-01 #3 | RF-01 | services.py, booking_rules.py | CP-01, CP-02 | #31, #34, #36 | Pruebas asociadas aprobadas |
| HU-02 #4 | RF-02 | capacity.py, services.py | CP-03 | #26, #40 | Pruebas asociadas aprobadas |
| HU-03 #5 | RF-03 | services.py, access_views.py | CP-19 | Sin defecto específico registrado | Pruebas asociadas aprobadas |
| HU-04 #6 | RF-04 | services.py, access_views.py, permissions.py | CP-04, CP-05 | #27, #33, #35 | Pruebas asociadas aprobadas |
| HU-05 #7 | RF-05 | queries.py, views.py, static/parking/availability.js | CP-06 | #26, #40 | Pruebas asociadas aprobadas |
| HU-06 #8 | RF-06 | services.py, management/commands/process_no_shows.py | CP-07 | #36, #41, #42, #62 | Pruebas asociadas aprobadas |
| HU-07 #9 | RF-07 | queries.py, views.py | CP-08, CP-12 | #28, #44 | Pruebas asociadas aprobadas |
| HU-08 #10 | RNF-04 | offline.py, access_views.py, static/parking/offline*.js | CP-11 | #33, #37, #38, #39, #41, #43 | Pruebas asociadas aprobadas |
| HU-09 #15 | RNF-05 / ampliación funcional | administration.py, management_views.py | CP-13 | #61, #66 | Pruebas asociadas aprobadas |
| HU-10 #16 | RF-07 / ampliación funcional | excel_reports.py, views.py | CP-14 | Sin defecto XLSX específico registrado | Pruebas asociadas aprobadas |
| HU-11 #17 | RF-01 / regla refinada | booking_rules.py, services.py, forms.py | CP-15 | #31 | Pruebas asociadas aprobadas |
| HU-12 #18 | RNF-05 / identidad | authentication.py, validators.py, forms.py | CP-16 | #29, #39 | Pruebas asociadas aprobadas |
| HU-13 #21 | RNF-05 / recuperación | passwords.py, password_views.py, middleware.py | CP-09, CP-17 | #32 | Pruebas asociadas aprobadas |
| HU-14 #22 | RF-04 / privacidad | confirmation.py, validators.py, views.py | CP-10, CP-18 | #30 | Pruebas asociadas aprobadas |
