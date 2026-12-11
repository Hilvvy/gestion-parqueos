# Manuales de Gestión de Parqueos ULACIT

Versión de código: 32b9720. Fecha: 10 de diciembre de 2026.

## 1. Instalación y arranque

Para la demostración local se necesita Git, Python 3.12, 3.13 o 3.14 y un navegador actualizado. SQLite viene con Python; no hace falta Docker ni instalar SQL Server para esta modalidad. La alternativa Docker reproduce el motor SQL Server 2022 que también se valida en CI. No se requiere API Gateway ni Redis.

### Windows

Abrir PowerShell en una carpeta de trabajo. Instalar Python y Git desde sus sitios oficiales si todavía no están disponibles. Comprobar py --version y git --version.

```
git clone https://github.com/Hilvvy/gestion-parqueos.git
cd gestion-parqueos
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py seed_demo
.\start.cmd
```

Al cargar la demo se solicita una contraseña para las cuentas nuevas. Elegir al menos ocho caracteres y evitar claves comunes, solo numéricas o parecidas al usuario. No se publica aquí una contraseña del equipo. Si la clave no pasa la validación, la carga se revierte y se puede repetir sin borrar la base.

Abrir http://127.0.0.1:8000. Para volver a iniciar, entrar a la carpeta del repositorio y ejecutar .\start.cmd. El comando aplica migraciones e inicia web y procesador de ausencias. Detener con Ctrl+C. Si el puerto está ocupado, usar .\start.cmd -Port 8001 y abrir ese puerto.

### macOS o Linux

Con Git y Python compatible instalados:

```
git clone https://github.com/Hilvvy/gestion-parqueos.git
cd gestion-parqueos
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo
./start.sh
```

Comprobar que python3 sea 3.12 o superior. Si hace falta, crear el entorno con python3.12. Para otro puerto: ./start.sh 8001.

### Docker y SQL Server

Usar Docker Desktop o Docker Engine con Compose v2 en un equipo con recursos y almacenamiento disponibles. Desde la raíz, copiar .env.example a .env y configurar MSSQL_SA_PASSWORD con una clave robusta. No subir .env al repositorio.

```
docker compose up --build
docker compose exec web python manage.py seed_demo
```

Abrir http://localhost:8000. Compose levanta base, web y procesador; espera al motor y aplica migraciones. docker compose down detiene los servicios conservando el volumen. Evitar la opción --volumes si se quieren conservar los datos. Una instalación con SQL Server externo requiere ODBC Driver 18 y requirements-sqlserver.txt; las variables PARKING_DB_* se detallan en README.md.

## 2. Cuentas de demostración

Las cuentas nuevas ingresan con estos correos. En una base existente, seed_demo conserva el correo y la clave previos; el resumen del comando muestra el correo real.

| Correo demo | Perfil y propósito |
| --- | --- |
| estudiante.demo@ulacit.ed.cr | Estudiante: vehículos, clases y reservas propias |
| andres.demo@ulacit.ed.cr | Segundo estudiante: motocicleta dentro para demostrar salida |
| seguridad.demo@ulacit.ed.cr | Seguridad: tres parqueos asignados |
| administracion.demo@ulacit.ed.cr | Administración: configuración y reportes |
| temporal.demo@ulacit.ed.cr | Cuenta nueva que exige cambiar la contraseña al ingresar |
| exalumno.demo@ulacit.ed.cr | Cuenta nueva desactivada, para demostrar rechazo y reactivación |

Todos los datos son sintéticos. Los alias no prueban identidad institucional ni envían correos. El correo del estudiante de la instalación anterior de Steven se conserva si ya existía. Para recuperar una clave olvidada de estudiante o Seguridad se usa Administración; una cuenta administrativa cambia su propia clave desde Mi perfil.

## 3. Uso por estudiante

### Ingresar y preparar datos

1. Escribir correo @ulacit.ed.cr y contraseña. El identificador corto no permite ingresar. Si la clave es temporal, cambiarla antes de continuar.
2. Revisar Mi perfil. Los datos personales y el rol no son intercambiables; editar perfil no convierte a un estudiante en administrador.
3. En Vehículos, registrar placa, tipo y marca; modelo y año según corresponda. No se admite otra placa activa igual. Retirar un vehículo conserva su historial y se bloquea si tiene reservas pendientes.
4. En Materias, registrar nombre, día, horas, primera fecha y semanas (1 a 16). El sistema genera clases semanales. Las materias del estudiante son autodeclaradas, sin conexión con la matrícula de ULACIT.

### Reservar y cancelar

1. Seleccionar un vehículo propio activo y una franja contenida en una clase activa.
2. El inicio debe ser futuro y estar como máximo a 48 horas de la solicitud. El instante exacto de 48 horas se admite. El motivo de la visita no elimina la regla de clase en una reserva regular.
3. Elegir parqueo o Asignación recomendada. La confirmación comprueba cupo y traslapes de la placa, incluso entre parqueos.
4. Consultar código y QR. El QR es un comprobante informativo; Seguridad realiza la validación de acceso.
5. Para cancelar, hacerlo antes del inicio. Una reserva iniciada, dentro, vencida o finalizada no ofrece esa operación.

Si no hay cupo, cambiar la franja o consultar otro parqueo. Si una clase ya caducó, extender materias o volver a preparar datos demo. La sesión de demostración facilita ensayar el mismo día, pero también caduca.

## 4. Uso por Seguridad

### Ingreso y salida

1. Abrir Control de acceso y buscar placa, UUID completo o dirección de confirmación del QR.
2. Revisar parqueo, estado y franja. Solo se opera en parqueos asignados. Antes del inicio o después de la tolerancia se rechaza el ingreso.
3. Registrar Ingreso. La ocupación física cambia al validar, no al crear una reserva futura.
4. Al retirarse el vehículo, buscarlo y registrar Salida. No se puede registrar una hora de salida anterior al ingreso.
5. Consultar las alertas de llegadas y reservas dentro de tolerancia. Los datos se consultan cada cinco segundos con red disponible.

Para un ingreso excepcional, usar la opción propia, indicar placa, parqueo, justificación y salida prevista dentro de 24 horas. Se verifica capacidad y queda separado para reportes. No usar excepciones para omitir una falta de cupo.

### Operación temporal sin conexión

1. Con sesión y red, abrir Movimientos del dispositivo y preparar la copia de citas de los parqueos asignados. Usar localhost, 127.0.0.1 o HTTPS.
2. Mantener correcto el reloj del equipo. La consola guarda hasta 500 citas activas en IndexedDB.
3. Sin red, registrar ingreso o salida de una cita disponible. La operación queda pendiente de validación del servidor.
4. Al volver la conexión, mantener la página abierta. Sincroniza automáticamente y también permite reintentar; conserva UUID y hora capturada.
5. Sincronizar dentro de 24 horas. Revisar cada conflicto visible: el servidor vuelve a comprobar cuenta, permisos, estado, tiempo y cupo.

La cola pertenece a la cuenta que capturó los movimientos. Si la sesión venció, ingresar con esa misma cuenta. El cierre de sesión elimina la copia de citas y conserva sus pendientes. El modo sin red no crea visitas ni excepciones nuevas. El almacenamiento del navegador no tiene cifrado adicional; usar un dispositivo controlado por Seguridad. No interpretar una fila pendiente como ingreso ya aceptado.

## 5. Uso por Administración

### Usuarios, parqueos y reglamento

En Administración, crear o buscar usuarios, definir rol y completar datos. Para Seguridad, indicar jornada y parqueos asignados. Editar datos conserva la contraseña. Desactivar corta el acceso y conserva historial; no se permite desactivar la cuenta propia. Un administrador ordinario no modifica superusuarios.

El restablecimiento operativo solo aplica a estudiantes y Seguridad. Introducir y confirmar una clave temporal válida y diferente de la actual. Las sesiones anteriores se invalidan y la cuenta debe cambiarla al ingresar. Entregar esa clave por un canal acordado por el equipo, sin escribirla en reportes ni capturas.

En Parqueos, crear o editar nombre, capacidad y estado. Se rechaza una reducción o desactivación que contradiga reservas comprometidas o vehículos dentro. En Reglamento, establecer tolerancia mínima de un minuto; las reservas existentes conservan el plazo asignado al crearse.

### Visitas y reportes

Crear Cita de visitante con nombre, placa, parqueo y franja futura hasta 48 horas antes. No requiere cuenta ni clase del visitante. Compartir su confirmación según el procedimiento del equipo. Consultar el enlace no registra ingreso.

En Reportes, aplicar placa, fechas, estado y tipo según la consulta. Exportar CSV o Excel conserva los mismos filtros. El Excel usa fechas nativas de Costa Rica y protege textos similares a fórmulas. En Indicadores, elegir mes; una consulta sin datos muestra ceros. En Auditoría, revisar eventos, cuenta responsable y parqueo. Los indicadores de la demo provienen de datos sintéticos.

## 6. Mantenimiento y problemas frecuentes

Antes de actualizar, detener servidor y procesador y respaldar la base. En SQLite, con los procesos detenidos, copiar db.sqlite3 a una ubicación de respaldo. Para SQL Server, usar un respaldo del motor y comprobar restauración; copiar un volumen mientras el motor escribe no sustituye ese respaldo.

Actualizar con git pull --ff-only, instalar requirements-dev.txt y ejecutar manage.py migrate antes de reiniciar. No borrar la base para resolver una clave o una migración. No ejecutar seed_demo en una instalación institucional: es una utilidad para la presentación académica.

| Problema | Acción |
| --- | --- |
| Puerto ocupado | Detener el servidor anterior o usar otro puerto |
| Correo o clave rechazados | Revisar correo real conservado y contraseña inicial; si está desactivada, revisar con Administración |
| No hay clase válida | Registrar o extender la materia; la demo es temporal |
| Cita vencida sin ingreso | Crear una nueva reserva válida; revisar tolerancia y procesador |
| El QR no abre desde el teléfono | Generarlo desde un host alcanzable por el teléfono y configurado en DJANGO_ALLOWED_HOSTS |
| Datos locales pendientes | Volver con la misma cuenta, abrir la consola y revisar sincronización y conflictos |
| Error al guardar datos demo | Corregir el dato o clave indicado y repetir; la carga es transaccional |

## 7. Ejecutar las pruebas

No es necesario levantar el servidor demo ni Docker para la suite SQLite. Las pruebas crean bases aisladas. Desde la carpeta del repositorio, en Windows:

```
.\.venv\Scripts\python -m pytest -q
node --test scripts/offline-sync.test.cjs
.\.venv\Scripts\python -m ruff check .
.\.venv\Scripts\python -m ruff format --check .
```

Para solo las pruebas unitarias nuevas:

```
python -m pytest -q parking/tests/test_capacity_unit.py parking/tests/test_booking_rules_unit.py parking/tests/test_validators_unit.py parking/tests/test_reservation_code_unit.py
```

Este grupo contiene 71 casos sin base de datos. Para cobertura y evidencia, seguir plan-pruebas.md. Node solo se necesita para las pruebas JavaScript, no para ejecutar la aplicación. GitHub Actions ejecuta además SQL Server y Docker en un entorno independiente.
