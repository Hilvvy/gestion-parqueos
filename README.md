# Gestión de parqueos ULACIT

Monolito Django para reservar espacios dentro del horario de clases, registrar ingresos y salidas y consultar la ocupación de tres parqueos. Integra vehículos, perfiles ampliados, materias semanales, confirmaciones con QR local, recomendación de parqueo, alertas de seguridad, cuenta regresiva, indicadores mensuales, administración propia, reportes y auditoría. La interfaz usa una barra lateral Material/Metro morada; en móvil se abre con el botón Menú. El login permanece sin barra de navegación.

La [entrega académica](docs/entrega/README.md) reúne informe, manuales, casos de prueba, trazabilidad, métricas, defectos y guion de defensa. Documenta el código `32b9720`: 270 pruebas Python, ocho JavaScript y 93,26 % de cobertura de líneas de aplicación, excluyendo el código de las pruebas. La conformidad general del equipo se documenta en la constancia de revisión. Los pendientes de prueba cruzada y evidencia de Sprints permanecen identificados.

## Requisitos y ejecución

Python 3.12, 3.13 o 3.14, Git y un navegador. La base predeterminada es SQLite, que no requiere instalar nada adicional. Para trabajar con Microsoft SQL Server, el motor objetivo, consulta [Docker Compose y SQL Server](#docker-compose-y-sql-server). El workflow **Instalación limpia** repite estos pasos en Windows, macOS y Linux con las tres versiones de Python en cada cambio.

### Windows 10 u 11

**1. Instalar los requisitos (solo la primera vez).** Abre PowerShell y ejecuta:

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
```

Si `winget` no está disponible, descarga Git desde https://git-scm.com/download/win y Python desde https://www.python.org/downloads/windows/; en el instalador de Python marca **Add python.exe to PATH**. Después **cierra y vuelve a abrir PowerShell** y comprueba que ambos responden:

```powershell
git --version
py --version
```

**2. Descargar e instalar el proyecto.**

```powershell
cd $HOME\Documents
git clone https://github.com/Hilvvy/gestion-parqueos.git
cd gestion-parqueos
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py seed_demo --password "Parqueo#Demo26"
```

Si instalaste otra versión compatible, reemplaza `py -3.12` por `py -3.13` o `py -3.14`.

**3. Iniciar la aplicación.**

```powershell
.\start.cmd
```

Para las siguientes sesiones basta con `cd $HOME\Documents\gestion-parqueos` y `.\start.cmd`. Los mismos comandos funcionan en el Símbolo del sistema (CMD), salvo `cd $HOME\Documents`, que allí se escribe `cd %USERPROFILE%\Documents`.

### macOS

**1. Instalar los requisitos (solo la primera vez).** Git viene con las herramientas de línea de comandos de Xcode (`xcode-select --install`). macOS incluye un Python 3.9 que no es compatible; instala una versión soportada con [Homebrew](https://brew.sh) (`brew install python@3.12`) o desde https://www.python.org/downloads/macos/ y comprueba con `python3 --version` que sea 3.12 o superior.

**2. Descargar, instalar e iniciar.** En la Terminal:

```bash
cd ~
git clone https://github.com/Hilvvy/gestion-parqueos.git
cd gestion-parqueos
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo --password 'Parqueo#Demo26'
./start.sh
```

Si `python3 --version` muestra una versión anterior a 3.12, crea el entorno con `python3.12 -m venv .venv`. Para las siguientes sesiones basta con `cd ~/gestion-parqueos` y `./start.sh`.

### Linux

Instala Git y Python 3.12 o superior con el gestor de paquetes de la distribución (por ejemplo `sudo apt install git python3 python3-venv` en Ubuntu 24.04) y sigue los mismos comandos de macOS.

### Contraseña de las cuentas demo

`seed_demo` asigna la contraseña indicada a todas las cuentas que crea, incluida la clave temporal de `temporal.demo@ulacit.ed.cr`. Debe cumplir los validadores de Django: al menos 8 caracteres, no ser solo números, no ser una contraseña común y no parecerse a partes de los correos demo (`estudiante`, `andres`, `seguridad`, `administracion`, `temporal`, `exalumno`, `demo` o `ulacit`). Por eso `Ulacit2026!` se rechaza y `Parqueo#Demo26` funciona. Si omites `--password`, el comando la solicita; al escribirla no se muestra ningún carácter en pantalla.

Abre http://127.0.0.1:8000. `start.cmd` (Windows) y `start.sh` (macOS y Linux) aplican las migraciones pendientes, inician el servidor web y el procesador de ausencias, y detienen el procesador al cerrar el servidor con Ctrl+C. Para usar otro puerto: `.\start.cmd -Port 8001` o `./start.sh 8001`.

### Solución de problemas de instalación

| Síntoma | Solución |
| --- | --- |
| `git` o `py` no se reconocen (Windows) | Instala los requisitos del paso 1 y cierra y vuelve a abrir PowerShell para que tome el nuevo PATH |
| `python` no se reconoce o abre Microsoft Store (Windows) | Usa `py -3.12 -m venv .venv`, o instala Python desde python.org marcando "Add python.exe to PATH" |
| `seed_demo` termina con "La contraseña es demasiado similar..." u otro `ValidationError` | Elige una contraseña según [Contraseña de las cuentas demo](#contraseña-de-las-cuentas-demo) y repite `seed_demo`; si falla, la transacción revierte los cambios. No borres tu base de datos. |
| `.\start.ps1` no se puede cargar porque la ejecución de scripts está deshabilitada | Usa `.\start.cmd`, que ejecuta el script sin cambiar la política del equipo |
| "No se encontró el entorno virtual (.venv)" | Ejecuta los pasos de `venv` y `pip install` desde la carpeta del proyecto |
| "El puerto 8000 ya está en uso" | Cierra el otro servidor o inicia en otro puerto (`-Port 8001` o `./start.sh 8001`) |
| `no such table` al abrir una página | Ejecuta `manage.py migrate`; `start.cmd` y `start.sh` ya lo hacen al iniciar |
| El ingreso rechaza la clave de las cuentas demo | `seed_demo` solo define la clave al crear cada cuenta; usa la que indicaste la primera vez |
| `docker compose up` falla con `/bin/sh^M` | Vuelve a clonar el repositorio: `.gitattributes` fija los saltos de línea de los scripts |

También puedes usar dos terminales dentro del proyecto (en macOS o Linux reemplaza `.\.venv\Scripts\python` por `.venv/bin/python`):

```powershell
# Terminal 1
.\.venv\Scripts\python manage.py runserver

# Terminal 2: necesario para vencer citas aunque nadie abra el sitio
.\.venv\Scripts\python manage.py process_no_shows --watch
```

`process_no_shows` sin `--watch` ejecuta una sola pasada, útil también desde un programador de tareas. El procesador revisa cada 15 segundos. La entrada valida el plazo en el servidor, incluso cuando el procesador está detenido.

## Docker Compose y SQL Server

Con Docker Desktop (o Docker Engine con Compose v2) el sistema completo se levanta con un solo comando: SQL Server 2022, la aplicación y el procesador de ausencias.

```powershell
copy .env.example .env      # define MSSQL_SA_PASSWORD con una clave robusta
docker compose up --build
```

Abre http://localhost:8000. El arranque espera a que SQL Server esté disponible, crea la base `gestion_parqueos` si no existe y aplica las migraciones. Para cargar las cuentas demo:

```powershell
docker compose exec web python manage.py seed_demo
```

`docker compose down` detiene los servicios y conserva los datos en el volumen `mssql-data`; `docker compose down --volumes` también los elimina.

Para usar SQL Server sin Docker se instala el [controlador ODBC 18](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server) y las dependencias de `requirements-sqlserver.txt`, y se definen las variables de entorno:

| Variable | Valor predeterminado | Uso |
| --- | --- | --- |
| `PARKING_DB_ENGINE` | `sqlite` | `sqlserver` activa Microsoft SQL Server |
| `PARKING_DB_HOST` / `PARKING_DB_PORT` | `localhost` / `1433` | Servidor |
| `PARKING_DB_NAME` | `gestion_parqueos` | Base de datos (`scripts/ensure_database.py` la crea) |
| `PARKING_DB_USER` / `PARKING_DB_PASSWORD` | `sa` / vacío | Credenciales |
| `PARKING_DB_DRIVER` | `ODBC Driver 18 for SQL Server` | Controlador ODBC |
| `PARKING_DB_EXTRA_PARAMS` | `TrustServerCertificate=yes` | Parámetros adicionales de conexión |

El workflow **SQL Server y Docker** ejecuta en cada push y pull request la suite completa contra un SQL Server 2022 real, incluida la prueba concurrente del último cupo, y comprueba que `docker compose up` deja la aplicación respondiendo.

## Cuentas y datos de demostración

`seed_demo` solicita una contraseña para las cuentas nuevas (o la recibe con `--password`) y nunca cambia las contraseñas existentes. No borra datos y puede ejecutarse varias veces sin duplicar nada. Todas las cuentas ingresan con su correo:

| Usuario | Correo | Para demostrar |
| --- | --- | --- |
| estudiante | estudiante.demo@ulacit.ed.cr | Vehículo DEMO123, horario semanal realista, historial de reservas y una reserva confirmada para su próxima clase (QR y cancelación) |
| estudiante2 | andres.demo@ulacit.ed.cr | Motocicleta MOT456 dentro del Parqueo Norte: salida en vivo y ocupación física |
| oficial | seguridad.demo@ulacit.ed.cr | Seguridad con los tres parqueos asignados: ingresos, salidas, ingresos excepcionales y modo sin conexión |
| administrador | administracion.demo@ulacit.ed.cr | Superusuario de Administración: usuarios, parqueos, reglamento, visitas, reportes, indicadores y auditoría |
| temporal | temporal.demo@ulacit.ed.cr | Clave temporal: al ingresar obliga a cambiarla |
| exalumno | exalumno.demo@ulacit.ed.cr | Cuenta desactivada: no puede ingresar y se puede reactivar desde Administración |

El comando también genera, con las mismas reglas de negocio de la aplicación:

- **Horarios de clases realistas** para tres semanas hacia adelante y dos hacia atrás. Por ejemplo, el estudiante principal tiene Pruebas de Aseguramiento de la Calidad lunes y miércoles de 18:00 a 21:00; una reserva fuera de esos bloques se rechaza.
- **Una sesión de demostración** que cubre desde tres horas antes hasta catorce horas después de ejecutar el comando, para reservar y validar ingresos en vivo a cualquier hora de la presentación.
- **Historial de dos semanas** con reservas finalizadas, canceladas y vencidas, una visita y un ingreso excepcional, de modo que reportes, indicadores y auditoría muestren datos.
- **Una visita autorizada** para el día siguiente.

Para presentar, ejecuta `seed_demo` el mismo día, unas horas antes, sobre una base nueva o la del entorno demo. Si ya existía la cuenta `estudiante` con otro correo, el comando lo conserva. El comando está destinado al entorno académico local, no al aprovisionamiento de usuarios de una institución.

Repite `seed_demo` para extender los horarios demo cuando caduquen. También puedes registrar materias semanales en **Materias**, o hacerlo para otro usuario desde **Administración → Usuarios → Materias**. Se generan de 1 a 16 semanas de clases, conservando fecha y hora precisas para validar las reservas. Los horarios registrados por el propio estudiante se muestran como **Autodeclarados**; son datos del prototipo, no una integración ni verificación institucional.

El acceso exige correo institucional **@ulacit.ed.cr**; ya no acepta el identificador corto de usuario. Las cuentas nuevas usan los correos de la tabla anterior; las existentes conservan su correo. Si existe un correo duplicado en datos anteriores, el acceso por ese correo se rechaza y Administración debe corregirlo. Las pantallas propias exigen el dominio exacto y evitan correos duplicados. El ejemplo del estudiante corresponde a Steven Chinchilla Delgado; no se inventa el sufijo institucional de otras personas. Los correos de seguridad/administración son alias ficticios del entorno demo y no prueban identidad ni conectan con el SSO de ULACIT.

Administración permite crear/editar usuarios, definir rol, cédula, nacimiento, carrera, jornada/horario del oficial y parqueos asignados, y activar/desactivar cuentas conservando el historial. Una cuenta desactivada pierde acceso a sus sesiones. Las contraseñas iniciales se validan con Django; editar datos no cambia la contraseña. Nadie puede desactivar su propia cuenta. Los administradores ordinarios no pueden modificar superusuarios. Para crear un superusuario adicional sigue disponible `python manage.py createsuperuser`.

## Recorrido de demostración

1. Entrar como estudiante y revisar Vehículos; registrar o retirar uno sin perder su historial.
2. Registrar una materia semanal si hace falta, reservar con un vehículo propio dentro de una de sus clases y dejar Parqueo en **Asignación recomendada**. Consultar el código y QR de confirmación y la cuenta regresiva de la próxima visita.
3. Intentar otra reserva con la misma placa y franja para comprobar el rechazo, o cancelar antes del inicio.
4. Para demostrar ingreso, reservar desde el próximo minuto y esperar. Entrar como oficial en otro navegador, buscar la placa o pegar el código completo, registrar ingreso y luego salida.
5. Revisar la ocupación física: se actualiza cada cinco segundos sin recarga. Las reservas futuras no se cuentan como vehículos dentro.
6. Entrar como administrador a Reportes, filtrar por placa, fechas y estado y exportar exactamente ese conjunto a CSV o Excel (.xlsx). El Excel incluye fechas nativas de Costa Rica, tabla filtrable, encabezados fijos y datos de texto protegidos frente a fórmulas. En **Indicadores** elegir el mes y consultar totales, cancelaciones, parqueo más solicitado, hora de mayor demanda y estados. Revisar Auditoría para ver los eventos y sus responsables.
7. En **Administración** crear/editar un usuario u oficial, asignarle parqueos y probar activar/desactivar. En Parqueos cambiar capacidad/estado; no se permiten cambios que dejen sin cupo las reservas comprometidas o los vehículos dentro. En Reglamento cambiar la tolerancia para las reservas nuevas.
8. En Control de acceso consultar las alertas de llegadas dentro de los próximos 30 minutos y las citas pendientes dentro de su tolerancia. Se actualizan cada cinco segundos y solo incluyen los parqueos autorizados.

El QR contiene una dirección de confirmación con el UUID opaco de la reserva y se genera localmente con Segno, sin enviar datos a servicios externos. Al abrirla se muestran estado, parqueo, horario y placa parcial; no nombre, correo, cédula ni datos del visitante. Seguridad puede pegar la dirección o el UUID original en la consola, también en Movimientos del dispositivo. No incluye un lector de cámara dentro del navegador. Consultar la confirmación no registra el ingreso: la operación requiere autenticación y asignación al parqueo.

Para abrir el QR desde un teléfono, accede a la app con la IP o dominio que ese teléfono pueda alcanzar antes de generar el QR. Configura ese host en `DJANGO_ALLOWED_HOSTS`; un QR generado desde `127.0.0.1` apunta al mismo dispositivo que lo escanea.

## Contraseñas y recuperación administrativa

En **Administración → Usuarios → Restablecer clave**, Administración puede asignar y confirmar una clave temporal a estudiantes o Seguridad. Se aplican los validadores de contraseña de Django. El cambio invalida las sesiones previas y exige sustituir la clave temporal antes de usar las demás pantallas o API. La persona debe conocer su clave temporal para cambiarla; Administración la comunica directamente, no se envía correo automático ni se registra la clave en auditoría.

En **Mi perfil → Cambiar contraseña**, cualquier cuenta puede cambiar su propia clave con la actual y confirmar la nueva. La sesión actual continúa y las demás quedan invalidadas. Las cuentas administrativas no se restablecen mediante el flujo destinado a estudiantes y Seguridad. No se modificaron los correos ni contraseñas demo existentes al incorporar estos flujos.

[La comparación con la v4](docs/comparacion-demo-v4.md) detalla qué se integró y cómo se verificó.

[La revisión funcional](docs/revision-funcional.md) registra correcciones de horarios, cola local, sesiones y recorridos completos de navegador. La tolerancia configurable exige al menos un minuto.

## Reglas acordadas para este incremento

- Tres parqueos iniciales. Administración permite crear, editar o desactivar parqueos; las reservas y la disponibilidad solo usan los activos. No se elimina el historial.
- Reservas futuras con **máximo 48 horas de anticipación al inicio**, contenidas en uno de los horarios activos del usuario. Se puede indicar curso, trámite/cita o evento como motivo; todos conservan esa validación. El límite se valida en formulario, recomendación y servicio transaccional; el inicio exactamente a 48 horas se acepta. No se impone un mínimo de anticipación ni las duraciones fijas de la demo.
- Solo se permite reservar con un vehículo activo propio. Las placas se normalizan y no puede haber dos vehículos activos con la misma placa.
- Se puede retirar un vehículo y registrar un reemplazo, incluso del mismo tipo. No se impone un máximo por tipo. Se impide el retiro cuando tiene reservas pendientes o permanece dentro.
- Se puede cancelar antes del inicio, sin exigir una hora de anticipación.
- La tolerancia de llegada es configurable en **Administración → Reglamento**; su valor inicial demo es 15 minutos. Cada reserva conserva el plazo establecido al crearla. Cambiar la política afecta las reservas nuevas.
- Una cita sin ingreso pasa a Vencida al superar ese plazo o alcanzar su hora final. Su QR deja de emitirse y el código ya no permite ingreso. La inasistencia queda en auditoría y puede filtrarse en reportes.
- Un ingreso anticipado, vencido, duplicado, de otro parqueo o con cupo físico agotado se rechaza. Un vehículo que excede su hora prevista sigue ocupando espacio hasta registrar su salida.
- El grupo Seguridad opera sus parqueos asignados. Administración con permiso `parking.manage_operations` y los superusuarios pueden operar todos los parqueos activos. `is_staff` por sí solo no concede ese acceso.
- Reportes requiere `parking.view_operational_report`; Auditoría requiere `parking.view_auditevent`. El grupo Administración recibe ambos permisos y `parking.manage_operations` para las pantallas propias. Seguridad no puede concederse ese permiso ni cambiar roles.

## Calidad

```powershell
.\.venv\Scripts\python -m pytest -q
.\.venv\Scripts\ruff check .
.\.venv\Scripts\ruff format --check .
.\.venv\Scripts\python manage.py check
.\.venv\Scripts\python manage.py makemigrations --check --dry-run

# Cobertura y seguridad (mismos criterios que el pipeline)
.\.venv\Scripts\python -m pytest -q --cov=parking --cov=config --cov-fail-under=90
.\.venv\Scripts\pip-audit -r requirements.txt
.\.venv\Scripts\bandit -r parking config -x parking/tests,parking/migrations --severity-level medium
```

### Pipeline de integración continua

El workflow **Calidad** se activa en cada push y pull request y se organiza en tres trabajos:

| Trabajo | Controles | Criterio de aprobación |
| --- | --- | --- |
| Análisis estático y configuración | Ruff (estilo y formato), `manage.py check`, migraciones pendientes | Sin hallazgos ni cambios de modelo sin migración |
| Pruebas y cobertura | pytest con cobertura y pruebas Node de sincronización sin conexión | Toda la suite aprueba y la cobertura de líneas es de al menos 90 % |
| Análisis de seguridad | pip-audit sobre las dependencias de ejecución y Bandit sobre el código | Sin vulnerabilidades conocidas ni hallazgos de severidad media o alta |

Los dos últimos trabajos dependen del primero y se ejecutan en paralelo. Cada ejecución publica los artefactos `reportes-pruebas` (JUnit, cobertura XML y HTML) y `reportes-seguridad` (JSON de pip-audit y Bandit) durante 30 días, y muestra el porcentaje de cobertura en el resumen de la ejecución. Bandit reporta dos hallazgos de severidad baja que corresponden al valor local por defecto de `SECRET_KEY`, que la configuración rechaza cuando `DEBUG` está desactivado, y a la ruta `/clave/` del cambio de contraseña; quedan visibles en el reporte y no bloquean la integración. El despliegue no se automatiza en el alcance académico.

La suite incluye pruebas de correo institucional, límite de 48 horas y exportación Excel, además de las pruebas de los flujos principales. GitHub Actions ejecuta los mismos controles en push y pull request. Las pruebas usan bases aisladas de los datos demo. Se incluyen reglas de horarios y capacidad, propiedad de vehículos, permisos, QR privado y cancelado, tolerancia y ausencia idempotente, historial/CSV, auditoría, migración de registros antiguos y dos solicitudes simultáneas por el último espacio, tanto con parqueo explícito como con asignación recomendada. También se prueban administración, perfiles ampliados, materias recurrentes, alertas, indicadores por mes local y el recorrido funcional completo.

La prueba concurrente usa dos conexiones en un proceso aislado: debe confirmar una sola solicitud y rechazar la otra por capacidad. En SQLite usa un archivo temporal y `BEGIN IMMEDIATE`; en SQL Server usa una base dedicada que se recrea en cada ejecución, y el bloqueo de la fila del parqueo serializa las asignaciones. No equivale a una prueba de carga.

## Organización

- `config/`: configuración y rutas del monolito.
- `parking/models.py`: entidades y restricciones de integridad.
- `parking/services.py`: reglas y transiciones de reservas y vehículos, con auditoría en la misma transacción.
- `parking/queries.py`: ocupación, recomendación, alertas, historial e indicadores.
- `parking/capacity.py`: cálculo compartido del máximo simultáneo por intervalos.
- `parking/administration.py`: servicios de perfiles, usuarios, parqueos y materias.
- `parking/management_views.py` y `subject_views.py`: pantallas administrativas y académicas.
- `parking/authentication.py`: acceso por correo institucional mediante el backend de Django.
- `parking/booking_rules.py`: límite común de anticipación de 48 horas.
- `parking/excel_reports.py`: exportación XLSX nativa filtrada y con formato.
- `parking/permissions.py`: roles y asignaciones de seguridad.
- `parking/forms.py` y `views.py`: validación de entradas y coordinación HTTP.
- `templates/` y `static/`: interfaz HTML/CSS/JavaScript adaptable.
- `parking/management/commands/`: semilla y procesador de ausencias.
- `parking/tests/`: pruebas unitarias, de integración, migración y concurrencia.

Se conserva una sola app de dominio con módulos separados por dominio y por capa, según el [ADR-003](docs/adr/ADR-003-organizacion-por-dominio.md); la [arquitectura](docs/arquitectura.md) incluye los diagramas de contexto y de módulos. Las funciones de la demo `ParqueoU_Demo_v3/ParqueoU_Demo_v1` del equipo se usaron como referencia funcional para vehículos, perfiles, confirmación, reportes, auditoría y orientación de próxima reserva. La integración utiliza los modelos, servicios y mecanismos de seguridad de Django.

## Actualizar una instalación existente

Respalda `db.sqlite3`, instala las dependencias y ejecuta `migrate`. La migración conserva las reservas, asigna un UUID diferente a cada una y establece su plazo de llegada inicial. Las reservas antiguas conservan su placa como dato histórico; no se les inventa un propietario de vehículo. Las reservas nuevas sí requieren un vehículo registrado. No se fabrican eventos de auditoría para operaciones anteriores a esta integración.

Vuelve a ejecutar `seed_demo` en el entorno demo para agregar roles, asignaciones, cuenta administrativa y vehículo inicial. Los usuarios que solo tenían `is_staff` deben recibir grupo y parqueos explícitamente para operar la consola. Reinicia el servidor y el procesador. Después de actualizar el backend de acceso, vuelve a iniciar sesión con el correo institucional. seed_demo cambia los antiguos correos demo @parqueos.example a los indicados arriba sin modificar contraseñas; otros correos anteriores deben actualizarse desde Administración.

## Paridad con la demo del equipo

[La matriz de paridad](docs/paridad-demo.md) enumera las funciones trasladadas y las reglas que se adaptaron al proyecto acordado. Incluye todos los flujos funcionales de la demo recibida; no convierte los pendientes originales del backlog en funcionalidades terminadas.

## Estado frente al backlog y límites

| Elemento | Incremento disponible | Pendiente |
| --- | --- | --- |
| TT-01 | Monolito, migraciones, README, CI, pruebas, Docker Compose y SQL Server 2022 validado en CI | Ninguno; la estructura por dominio se resolvió en el ADR-003 |
| TT-02 | [Arquitectura](docs/arquitectura.md) con diagramas de contexto y módulos, y [ADR-001 a ADR-003](docs/adr/) | Ninguno |
| HU-01 | Horario de clases, vehículo sin traslapes, QR local y cancelación | Revisión de aceptación del equipo |
| HU-02 | Capacidad por intervalo y prueba concurrente del último cupo | Carga y validación al migrar de motor |
| HU-03 | Visitantes autorizados por administración, placa/franja y código/QR compartible | Revisión de aceptación del equipo |
| HU-04 | Placa/código, permisos, tolerancia, cupo, auditoría e ingreso excepcional justificado; medición local <10 s | Validación en infraestructura institucional |
| HU-05 | Ocupación física, actualización cada cinco segundos y hora de consulta | Medición de rendimiento institucional |
| HU-06 | Tolerancia configurable, procesador periódico, estado Vencida, QR inválido y auditoría | Revisión de aceptación y operación del procesador en despliegue |
| HU-07 | Historial filtrado, permisos, CSV/Excel y medición local <5 s | Validación en infraestructura institucional |
| HU-08 | Consola local, cola persistente, sincronización automática, UUID único y conflictos visibles | Prueba de aceptación con los dispositivos del equipo |
| HU-09 | Administración propia de usuarios, roles, asignaciones y activación | Revisión de aceptación del equipo |
| HU-10 | Exportación XLSX filtrada, fechas nativas y texto protegido frente a fórmulas | Revisión de aceptación del equipo |
| HU-11 | Inicio futuro hasta 48 horas; borde exacto y exceso mínimo probados | Revisión de aceptación del equipo |
| HU-12 | Correo institucional con dominio exacto y rechazo de identificador corto | Integración institucional fuera del alcance |
| HU-13 | Clave temporal, revocación de sesiones y cambio obligatorio | Revisión de aceptación del equipo |
| HU-14 | Confirmación pública con estado y datos mínimos | Prueba del QR desde un host alcanzable por el dispositivo |
| TT-03 | Sidebar Material/Metro por permisos y menú móvil | Revisión visual del equipo |

No incluye integración con horarios institucionales, hardware de acceso ni despliegue productivo. [Las mediciones locales](docs/validacion-acceso.md) documentan su alcance; no garantizan tiempos en otra infraestructura. Las reservas, los parqueos, las materias recurrentes, los vehículos y los eventos son de solo lectura en el admin de Django; las operaciones normales se realizan en las pantallas propias con sus servicios y auditoría.

## Visitantes, excepciones y desconexión

En **Control de acceso**, Administración puede crear una **Cita de visitante** con nombre, placa, parqueo y franja (inicio hasta 48 horas antes, sin exigir clases). La confirmación muestra el código y QR que el funcionario puede compartir; el visitante no necesita una cuenta. Seguridad valida el código desde su consola autenticada. El QR no concede acceso a los datos privados de la aplicación.

**Ingreso excepcional** requiere un oficial asignado, justificación y salida prevista dentro de 24 horas. Comprueba cupo físico, reservas concurrentes y placa duplicada. El historial y los archivos CSV/Excel incluyen tipo y justificación; el filtro Tipo separa estos ingresos.

Para preparar el modo sin conexión, abre **Control de acceso → Movimientos del dispositivo** con sesión de Seguridad y red disponible. Usa `localhost`, `127.0.0.1` o HTTPS: el navegador necesita service workers e IndexedDB. Conserva localmente hasta 500 citas activas asignadas y la cola de movimientos; no descarga todo el historial. Abre este modo antes de desconectar. También se abre como respaldo al visitar `/acceso/` sin red.

Sin red, los registros son **pendientes de validación**. Se guardan en IndexedDB antes de confirmarlo en pantalla, sobreviven a recargas y se envían en orden al recuperar la conexión (o cada 15 segundos con la página abierta). Conservan hora capturada y UUID; el servidor registra además recepción, resultado y oficial autenticado. Sincroniza dentro de 24 horas y mantén correcto el reloj del dispositivo. Los permisos, cupos y estados se revisan de nuevo; un conflicto queda visible y no se convierte silenciosamente en un ingreso aceptado. Si venció la sesión, vuelve a entrar con la misma cuenta. La sincronización requiere la aplicación abierta.

La cola se separa por cuenta. Cerrar sesión borra la copia de las citas de la consola, conserva los movimientos pendientes para esa cuenta y no los envía con otra identidad. Es almacenamiento local del navegador, sin cifrado adicional: usa un dispositivo controlado por Seguridad. El botón de borrado retira únicamente eventos ya sincronizados; conserva conflictos para revisión del oficial. El modo sin red no crea visitantes ni ingresos excepcionales nuevos.

Pruebas adicionales (bases temporales, no modifican la demo):

```powershell
node --test scripts/offline-sync.test.cjs
.\.venv\Scripts\python scripts/benchmark_access.py
# Opcional: Chrome instalado y dependencias de prueba del navegador
.\.venv\Scripts\python -m pip install -r requirements-browser.txt
.\.venv\Scripts\python scripts/check_offline_browser.py
```

Variables opcionales: `DJANGO_DEBUG`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `PARKING_DATABASE_PATH`. `.env.example` documenta las opciones, pero no se carga automáticamente. `runserver` y la clave predeterminada son para desarrollo local.

Referencias: [transacciones SQLite en Django 5.2](https://docs.djangoproject.com/en/5.2/ref/databases/#transactions-behavior) y [Segno](https://pypi.org/project/segno/).
