# Sistema de Gestión de Parqueos ULACIT

Universidad Latinoamericana de Ciencia y Tecnología

Departamento de Ingeniería Informática

Steven Josue Chinchilla Delgado, Adrián Santiago Díaz Víctor, David Aguilar Leiton, E. Ricardo Sáenz Salazar y Edson Rojas Mejía

108_3CO26_16-0589_1 Pruebas de Aseguramiento de la Calidad del Software

Profesor: Clarence Ricketts Torres

10 de diciembre de 2026

## Resumen

Se desarrolló un prototipo web para reservar espacios, registrar ingresos y salidas y consultar ocupación de los parqueos de ULACIT. La solución usa un monolito Django con reglas de clases, capacidad, roles y auditoría. Integra visitantes, reportes Excel y operación temporal sin conexión. La evaluación del código 32b9720 reúne 270 pruebas Python y ocho JavaScript aprobadas; la cobertura de líneas de aplicación es 93.26 %, excluyendo las pruebas. El repositorio contiene catorce historias funcionales y tres habilitadores técnicos cerrados. Se mantiene pendiente la evidencia de prueba cruzada, revisión independiente del backlog y planificación por Sprint. Los resultados técnicos corresponden a entornos de prueba, sin atribuirles aceptación institucional ni impacto operativo medido en el campus.

## 1. Problema y contexto

La propuesta del equipo identifica registros manuales dispersos, dificultad para conocer la ocupación y demoras al comprobar citas. La oportunidad es reunir la reserva, la validación y los movimientos en una herramienta consultable por Seguridad y Administración. El prototipo representa tres parqueos y tres perfiles: estudiante, Seguridad y Administración.

El alcance responde a esa necesidad mediante un flujo demostrable. No se dispone de un estudio de campo que cuantifique la duración actual de las filas ni de una medición antes y después; por ello no se afirma una reducción real de tiempos del campus. Los cupos y usuarios de demostración son datos sintéticos.

## 2. Objetivos, alcance y planificación

### 2.1 Objetivo general y metas

Desarrollar y verificar durante el cuatrimestre un prototipo que centralice reservas, disponibilidad y acceso, con permisos y trazabilidad de las operaciones.

| Meta verificable | Criterio | Evidencia |
| --- | --- | --- |
| Reserva y acceso digital | Crear, cancelar, ingresar, salir y vencer sin inconsistencias | Casos CP-01 a CP-07 y CP-12 |
| Consulta oportuna | Búsqueda y validación menor de 10 s; historial menor de 5 s en ensayo local | 30 muestras por operación con 10 000 registros |
| Calidad del código | Cero fallos de suite y cobertura de líneas al menos 90 % | JUnit, cobertura y CI |
| Reproducibilidad | Instalación documentada y validada en varios entornos | Scripts, nueve combinaciones de instalación y Docker |

Estas metas delimitan una evaluación académica. Digitalizar los flujos del prototipo no acredita reemplazar el cien por ciento de las bitácoras institucionales.

### 2.2 Alcance y acta consolidada

Se incluyen cuentas por correo institucional, perfiles, vehículos, materias semanales, reservas, capacidad, QR, visitas, excepciones, reportes, indicadores, auditoría y cola temporal sin red. Se excluyen SSO, matrícula institucional, sensores, barreras, pagos, despliegue productivo y certificación de seguridad. Los horarios autodeclarados se identifican como tales.

La coordinación corresponde a Steven Chinchilla. El entregable académico es el código reproducible, sus pruebas y la documentación. Las restricciones son el plazo del curso, la disponibilidad del equipo y la infraestructura de demostración. David participa como integrante y referente del equipo; no se atribuye patrocinio institucional ni aprobación firmada que no conste en evidencia.

### 2.3 Desglose del trabajo y riesgos

La estructura de productos comprende gestión (alcance y backlog), diseño (modelo y ADR), construcción (reservas, acceso, administración y consultas), calidad (pruebas, defectos y métricas) y entrega (manuales, informe y defensa). Cada producto se vincula con un archivo o issue revisable.

Los riesgos principales son reglas temporales ambiguas, sobreasignación del último cupo, pérdida de conectividad, permisos incorrectos y divergencia entre documentación y código. Se atienden con reglas compartidas, transacciones, cola con conflictos visibles, pruebas negativas y un corte de evidencia identificado por commit. Las reuniones o revisiones faltantes permanecen como deuda documental.

## 3. Equipo y gobernanza

| Integrante | Responsabilidad y evidencia |
| --- | --- |
| Steven Chinchilla, Hilvvy | Coordinación, desarrollo e integración; creador del repositorio y autor de los PR funcionales iniciales. |
| E. Ricardo Sáenz, iZen308 | Infraestructura, arquitectura, CI, métricas y pruebas de capacidad; PR #45, #46, #60, #63 y #64. |
| Edson Rojas | Aporte de ideas y prototipo compartido por ZIP; referencia funcional para la integración. |
| David Aguilar | Tareas asignadas de pruebas, defectos y prueba cruzada (#47 a #50). La asignación no acredita su ejecución personal. |
| Adrián Díaz | Tareas asignadas de validadores, requisitos, escenarios y trazabilidad (#56 a #59). La asignación no acredita revisión independiente. |

El desarrollo conservó las ideas del prototipo compartido por Edson y adaptó sus flujos al repositorio Django organizado por Steven. No se presenta como una creación sin antecedentes. Las pruebas y materiales de cierre fueron preparados mediante integración asistida por herramientas de IA bajo la cuenta Hilvvy; no se atribuye automáticamente esa autoría a quienes tenían tareas asignadas. El equipo debe comprender y revisar el material que entregue.

Los cambios se registran mediante issues, ramas y PR. El código evaluado incluye 14 PR fusionados hasta 32b9720; las modificaciones documentales posteriores quedan fuera de ese conteo de producto. La aceptación del docente y las firmas de los integrantes no se deducen de un merge (Grupo 1, 2026).

## 4. Arquitectura y producto

La aplicación es un monolito modular Django 5.2.19 en Python. La presentación usa plantillas HTML, CSS y JavaScript con navegación lateral Material/Metro morada. Las vistas coordinan formularios y servicios; los servicios contienen las transiciones y reglas, y los modelos representan entidades y restricciones. Las consultas de ocupación e historial se separan de las operaciones que modifican datos.

SQLite permite ejecutar localmente sin servicios adicionales. SQL Server 2022 es el motor alternativo documentado y validado en CI. Docker Compose reúne base, aplicación y procesador de ausencias. Los ADR-001 a ADR-003 justifican monolito, motor y una app de dominio con módulos internos. No se usan API Gateway ni Redis.

Las entidades principales son usuario y perfil, vehículo, materia, clase, parqueo, política, reserva, asignación de Seguridad, evento de auditoría y movimiento sin conexión. La reserva conserva placa histórica y UUID; no se eliminan registros operativos para simular cancelación o retiro de un vehículo.

Las operaciones relevantes usan transacciones para guardar cambios y auditoría de forma consistente. Django documenta atomic como unidad de confirmación o reversión; la aplicación lo utiliza en sus servicios, sin activar una transacción general para toda petición (Django Software Foundation, s. f.). La capacidad se calcula por intervalos simultáneos y se serializa la asignación por parqueo; una prueba con dos conexiones comprueba el último cupo.

El diseño usa objetos para entidades y servicios con una responsabilidad definida. Las funciones puras de ventana, placa, correo y capacidad evitan depender de HTTP o de una base para probar reglas aisladas. OOP no exige añadir herencia ni clases sin una necesidad concreta.

### 4.1 Seguridad y privacidad

Se usa autenticación de Django, contraseñas hash, sesiones y CSRF. Los grupos y asignaciones determinan qué parqueos puede operar Seguridad. La clave temporal invalida sesiones previas y obliga a cambiarla; una consulta pública de QR solo muestra estado, parqueo, franja y placa parcial.

Los controles se contrastan con el propósito de ASVS de definir requisitos verificables de seguridad web (OWASP Foundation, 2025). No se afirma cumplimiento certificado de un nivel completo de ASVS. La cola local no tiene cifrado adicional y exige un dispositivo controlado. Las opciones de desarrollo no constituyen una configuración productiva.

## 5. Backlog y criterios de aceptación

El backlog inicial de ocho historias se amplió a catorce. Las seis adicionales formalizan administración de usuarios, Excel, anticipación, correo institucional, recuperación de claves y confirmación pública. Se conservan tres tareas técnicas. Los estados proceden de GitHub; el cierre administrativo se acompaña con pruebas y límites.

| ID | Contenido | Issue | Estado al corte | Evidencia |
| --- | --- | --- | --- | --- |
| HU-01 | Reservar dentro de clase | #3 | Cerrado | CP-01, CP-02 |
| HU-02 | Respetar capacidad | #4 | Cerrado | CP-03 |
| HU-03 | Autorizar visitantes | #5 | Cerrado | CP-19 |
| HU-04 | Validar ingresos y salidas | #6 | Cerrado | CP-04, CP-05 |
| HU-05 | Consultar ocupación física | #7 | Cerrado | CP-06 |
| HU-06 | Liberar inasistencias | #8 | Cerrado | CP-07 |
| HU-07 | Consultar historial | #9 | Cerrado | CP-08, CP-12 |
| HU-08 | Registrar movimientos sin red | #10 | Cerrado | CP-11 |
| HU-09 | Administrar usuarios | #15 | Cerrado | CP-13 |
| HU-10 | Exportar Excel | #16 | Cerrado | CP-14 |
| HU-11 | Limitar anticipación a 48 h | #17 | Cerrado | CP-15 |
| HU-12 | Ingresar con correo ULACIT | #18 | Cerrado | CP-16 |
| HU-13 | Restablecer claves | #21 | Cerrado | CP-09, CP-17 |
| HU-14 | Consultar confirmación pública | #22 | Cerrado | CP-10, CP-18 |
| TT-01 | Base, Docker, SQL Server y CI | #1 | Cerrado | README y docs/adr/ |
| TT-02 | Arquitectura y ADR | #2 | Cerrado | README y docs/adr/ |
| TT-03 | Sidebar Material/Metro | #19 | Cerrado | Pruebas de navegación y Chrome |

### 5.1 Refinamiento y coherencia

La propuesta distribuida se acotó a un monolito; SQL Server y Docker se incorporaron posteriormente en #60. El QR se definió como comprobante y consulta pública, sin sustituir el permiso de Seguridad. La ventana se fijó en 48 horas para el inicio, y la cancelación se permite antes de comenzar.

Se eliminó de HU-03 el escenario de reprogramación de visitas porque esa función no existe. El alternativo válido es registrar una visita sin cuenta ni horario académico, con autorización administrativa y cupo. HU-09 a HU-14 tienen tres escenarios cada una, vinculados a pruebas ejecutadas en escenarios-aceptacion.md. El checklist aplicado a las catorce historias está en revision-requisitos.md; falta conformidad de otro integrante para acreditar revisión por pares.

## 6. Sprints, reuniones y calidad del proceso

Se conservan reuniones fechadas en OneDrive el 13, 20 y 27 de octubre y 3 de noviembre de 2026. Se reunieron en Grabaciones del Proyecto, en la raíz del curso. La revisión de sus nombres acredita existencia, no permite afirmar que fueran Daily o Review ni atribuirles acuerdos sin revisar el contenido. La grabación del 30 de septiembre sigue pendiente de localizar.

El Project no tiene un campo de Sprint ni una línea base de historias comprometidas. No se reconstruyen fechas o porcentajes de cumplimiento a partir de commits. calidad-proceso.md muestra entregas por periodos calendario UTC y deja el registro de Sprint listo para completar con actas: fechas, compromiso, terminado, traslado y responsables.

La métrica disponible es 14 PR de producto fusionados hasta el corte. No se denomina velocidad Scrum ni mide el esfuerzo de cada persona. El cumplimiento por Sprint debe calcularse como historias comprometidas terminadas dividido entre historias comprometidas, y requiere un denominador confirmado. Las dos Daily y la Sprint Review nuevas requieren participación real del equipo.

## 7. Aseguramiento de la calidad

La estrategia combina validación de requisitos, separación de responsabilidades, reglas compartidas, controles estáticos, pruebas aisladas, gestión de defectos y trazabilidad. Ruff comprueba estilo y formato; Django revisa configuración y migraciones; pytest y Node verifican comportamiento, y Chrome cubre interacción y almacenamiento local.

Se considera terminado un cambio técnico cuando sus criterios están descritos, no contradice reglas vigentes, tiene pruebas suficientes, no rompe regresión y aprueba CI del mismo commit. La historia debe conservar enlace a código, prueba y resultado. La revisión por pares y aceptación del usuario son evidencias distintas que no se sustituyen por el porcentaje de cobertura.

## 8. Métricas

| Métrica | Método | Resultado | Límite |
| --- | --- | --- | --- |
| Aprobación Python | Aprobadas / ejecutadas | 270 / 270, 100 % | Solo casos incluidos en la suite |
| Aprobación JavaScript | Aprobadas / ejecutadas | 8 / 8, 100 % | Lógica de sincronización |
| Cobertura de líneas | Líneas ejecutadas / medibles | 93.26 % | parking y config; excluye parking/tests/* |
| Defectos cerrados | Cerrados / registrados | 22 / 22 | Incluye registros posteriores a corrección |
| Backlog funcional | Historias cerradas / registradas | 14 / 14 | No equivale a aceptación institucional |
| Tareas técnicas | Habilitadores cerrados / registrados | 3 / 3 | Docker, ADR y navegación incluidos |
| Validación de ingreso | P95 de 30 muestras | 0.0533 s | Cliente Django local, sin red ni navegador |
| Historial filtrado | P95 de 30 muestras | 0.2098 s | 10 000 registros sintéticos, SQLite |

El benchmark usa Windows AMD64, Python 3.12.4 y Django 5.2.19. Sus 30 muestras cumplen las metas locales de 10 y 5 segundos, respectivamente. No miden tiempo de una persona, red del campus, carga concurrente de usuarios ni rendimiento de SQL Server. La cobertura tampoco mide porcentaje de historias aceptadas. evidencia/resumen.json conserva las definiciones y resultados.

## 9. Plan y niveles de pruebas

El plan cubre caminos válidos, límites y errores de reserva, propiedad de vehículo, clases, cupo, permisos, estados, sesiones, exportaciones y sincronización. Cada escenario crea sus datos y usa una base temporal. El reloj se fija en los bordes para que las pruebas sean repetibles.

La base incorpora 71 casos unitarios sin base de datos en cuatro archivos nuevos, además de otras pruebas existentes de ese nivel. La suite completa mezcla unidades e integración, migraciones y concurrencia; no se presentan las 270 pruebas Python como unitarias puras. El recorrido de Chrome comprueba móvil, formularios, operación sin red, orden, sesiones y QR. No se asignan porcentajes teóricos a una pirámide como si fueran distribución medida.

## 10. Casos de prueba

Se conservaron los identificadores CP-01 a CP-12 y se amplió hasta CP-19 para cubrir las catorce historias, incluyendo visitantes. Cada caso tiene doce campos: identificador, historia, objetivo, precondiciones, pasos, esperado, estado, datos, obtenido, evidencia, responsable y fecha. La descripción completa está en casos-prueba.md y su versión estructurada casos-prueba.json.

| Caso | Historia | Objetivo | Estado |
| --- | --- | --- | --- |
| CP-01 | HU-01 | Crear una reserva válida | Aprobado |
| CP-02 | HU-01 | Rechazar una franja fuera de clase | Aprobado |
| CP-03 | HU-02 | Proteger el último cupo concurrente | Aprobado |
| CP-04 | HU-04 | Registrar ingreso y salida | Aprobado |
| CP-05 | HU-04 | Denegar acceso a otro parqueo | Aprobado |
| CP-06 | HU-05 | Actualizar ocupación física | Aprobado |
| CP-07 | HU-06 | Vencer una ausencia una sola vez | Aprobado |
| CP-08 | HU-07 | Exportar los filtros del historial | Aprobado |
| CP-09 | HU-13 | Recuperar acceso con clave temporal | Aprobado |
| CP-10 | HU-14 | Consultar QR con datos mínimos | Aprobado |
| CP-11 | HU-08 | Conciliar movimientos sin duplicarlos | Aprobado |
| CP-12 | HU-01, HU-04, HU-07 | Recorrer reserva, acceso y reporte | Aprobado |
| CP-13 | HU-09 | Crear un usuario desde Administración | Aprobado |
| CP-14 | HU-10 | Exportar Excel filtrado | Aprobado |
| CP-15 | HU-11 | Verificar los bordes de 48 horas | Aprobado |
| CP-16 | HU-12 | Exigir correo institucional al ingresar | Aprobado |
| CP-17 | HU-13 | Proteger cuentas administrativas | Aprobado |
| CP-18 | HU-14 | Reflejar estados finales en el QR | Aprobado |
| CP-19 | HU-03 | Crear una visita autorizada | Aprobado |

La responsabilidad de estos registros es la ejecución automatizada de integración de Hilvvy, sin atribuir ejecución manual o conformidad a otros compañeros. El archivo JUnit acredita las pruebas concretas; las capturas apoyan presentación visual, no sustituyen las aserciones.

## 11. Ejecución y resultados

El 10 de diciembre se ejecutaron 270 casos Python, ocho Node y el recorrido real en Chrome, sin fallos. Ruff, formato, chequeo Django y migraciones pendientes aprobaron. Bandit no reportó hallazgos medios o altos y dejó dos observaciones bajas visibles; pip-audit de requirements.txt no encontró vulnerabilidades conocidas en el corte. Estos análisis cubren un alcance concreto, no certifican ausencia de vulnerabilidades.

El PR #65 reúne las pruebas de 48 horas, placas, correo y códigos, con dos regresiones de conservación de cuentas demo. Su CI valida también SQL Server, Docker y nueve instalaciones limpias. La evidencia reproducible se conserva en docs/entrega/evidencia; el historial completo del PR y Actions permite identificar versión y resultado. Los artefactos temporales de Actions vencen a los 30 días, por lo que se guardó un resumen estable en el repositorio.

## 12. Defectos, causas y cambios

El conjunto original #26 a #44 contiene 19 defectos cerrados. Se agregaron los dos hallazgos de portabilidad #61 y #62 y la conservación de cuentas demo #66. El corte ampliado registra 22 cerrados de 22. Se distinguen tres conjuntos para no mezclar las cifras antiguas con las actuales.

### 12.1 Pareto e Ishikawa

![Distribución de defectos por módulo](figuras/pareto.png)

Acceso concentra 7 de 22 hallazgos. El Pareto conserva los módulos y severidades de los issues y no fuerza una proporción 80/20. Los problemas temporales, de estados, orden de cola y permisos justifican priorizar pruebas preventivas de sincronización.

![Factores asociados a los defectos de acceso](figuras/ishikawa.png)

El Ishikawa relaciona síntomas y correcciones registrados. Las propuestas sobre prácticas preventivas son hipótesis de mejora, sin atribuir una causa personal. El análisis y los enlaces individuales están en defectos-y-causas.md. En #44 la reprueba fue inspección del código, sin un caso específico de número de consultas; se declara esa diferencia.

### 12.2 Gestión de cambios

Cada PR tiene fecha, autor, motivo e historias relacionadas en gestion-cambios.md. Los cambios clave son base funcional (#11), flujos de vehículos y acceso (#12 y #13), Excel y reglas (#14), visitantes y desconexión (#20), recuperación y QR público (#23), coherencia (#24 y #25), infraestructura (#60), pruebas y CI (#45 y #46), demostración e instalación (#63 y #64), y cierre unitario y conservación de cuentas (#65).

Los primeros siete defectos se formalizaron después de corregirse; no se usa la fecha del issue como tiempo de detección. Para mantener honestidad de las métricas no se calcula tiempo medio de reparación con esas fechas.

## 13. Trazabilidad

La matriz trazabilidad.md relaciona las catorce historias con requisito, código, caso, defecto y resultado. Los identificadores RF y RNF mantienen el backlog inicial; las ampliaciones se identifican como refinamiento y no como requisitos institucionales inventados. Los casos enlazan pruebas por nombre y el JUnit del corte.

La trazabilidad permite pasar de una necesidad, como no sobreasignar el parqueo, al servicio, a la prueba del último cupo y al resultado observado. También permite distinguir ausencia de un defecto registrado de ausencia de pruebas o de garantías absolutas.

## 14. Prueba cruzada y revisión independiente

La evaluación del producto del Grupo 2 permanece pendiente. No se recibió en esta revisión un producto identificable, acceso y acta confirmada por ambos equipos. Se prepararon ocho objetivos de prueba y un formato de registro en prueba-cruzada-pendiente.md. No se sustituye esa actividad por probar nuestra propia aplicación.

La revisión por pares de las catorce historias también necesita nombre, fecha y observaciones de otro integrante. Los materiales técnicos están preparados; falta la evidencia de participación correspondiente. Estos pendientes deben resolverse antes de presentar el trabajo como completo frente a esos criterios del curso.

## 15. Automatización

GitHub Actions repite análisis estático, configuración, migraciones, pytest con mínimo de cobertura del 90 %, Node y análisis de seguridad. Otro flujo ejecuta la suite sobre SQL Server 2022 y levanta Docker Compose. La instalación limpia prueba Python 3.12, 3.13 y 3.14 en Windows, Linux y macOS.

Los scripts start.cmd, start.ps1 y start.sh inician web y procesador, comprueban condiciones básicas y facilitan detener ambos. El flujo automatiza integración y validación; no despliega a un servidor productivo. La revisión del equipo sigue siendo necesaria para criterios que no resuelve una aserción.

## 16. Validación y límites

Se comprobó la consistencia del recorrido estudiante, Seguridad y Administración, además de permisos negativos, estados y reintentos. La prueba concurrente usa dos conexiones y una condición controlada; no es una prueba de carga. La operación sin red requiere preparación previa, página abierta al sincronizar y reloj correcto, y puede generar conflictos que deben atenderse.

El sistema no verifica matrícula ni identidad ante ULACIT y no usa lectores físicos ni cámara integrada para escanear. La disponibilidad consulta periódicamente cada cinco segundos; no se promete comunicación instantánea. Antes de una adopción institucional hacen falta validación de usuarios, políticas operativas, seguridad de despliegue, respaldos restaurables y medición con infraestructura real.

## 17. Manuales y entrega

manuales.md reúne instalación por sistema, cuentas nuevas, recorridos por rol, visitas, claves, reportes, desconexión, mantenimiento y pruebas. guion-defensa.md organiza una demostración con preparación y respuestas técnicas. Los artefactos de calidad se entregan como archivos propios para que puedan revisarse sin buscar dentro del informe.

La carpeta Grabaciones del Proyecto se reorganizó en la raíz de OneDrive y contiene las cuatro grabaciones localizadas. Faltan localizar la del 30 de septiembre y registrar las nuevas ceremonias reales. El inventario de entrega distingue material técnico disponible y evidencia externa pendiente.

## 18. Conclusiones

El prototipo reúne reserva, acceso y consulta con reglas consistentes y una instalación reproducible. La separación en modelos, servicios, consultas y vistas permitió adaptar los flujos del equipo y verificarlos mediante pruebas aisladas. La portabilidad a SQL Server y la regresión de cuentas demo muestran la utilidad de contrastar el código en más de un entorno y revisar operaciones que parecían solo de preparación.

Los resultados respaldan la versión técnica evaluada dentro del entorno académico. La entrega conserva pendientes explícitos de revisión independiente, prueba cruzada y planificación documentada. Resolver esas evidencias requiere participación y registros reales, no cambios de redacción ni porcentajes reconstruidos.

## Referencias

American Psychological Association. (2024). Paper format. APA Style. https://apastyle.apa.org/style-grammar-guidelines/paper-format

Django Software Foundation. (s. f.). Database transactions. Django documentation, versión 5.2. https://docs.djangoproject.com/en/5.2/topics/db/transactions/

Grupo 1. (2026). Gestión de parqueos ULACIT [Código fuente y registros del proyecto]. GitHub. https://github.com/Hilvvy/gestion-parqueos

OWASP Foundation. (2025). OWASP Application Security Verification Standard (versión 5.0.0). https://asvs.owasp.org/

## Anexo A. Fuentes y reproducción

Código evaluado: 32b9720, que integra el cambio probado cd0467b mediante PR #65. Corte del informe: 10 de diciembre de 2026. La documentación agregada después del corte no cambia las cifras de producto de esa versión. El formato de esta copia sigue las pautas de presentación de trabajos académicos de APA (American Psychological Association, 2024).

Repositorio: https://github.com/Hilvvy/gestion-parqueos. Backlog: issues y Project 1. Decisiones: docs/adr/. Plan, casos, métricas, defectos y trazabilidad: docs/entrega/. Resultados: evidencia/pruebas-junit.xml, cobertura.xml, rendimiento.json, pip-audit.json y resumen.json. Cada artefacto señala alcance y pendientes para que el lector distinga resultado observado de validación futura.
