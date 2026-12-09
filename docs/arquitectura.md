# Arquitectura del sistema de gestión de parqueos

El sistema es un **monolito modular en Django**: se despliega como una sola aplicación, pero separa la presentación, las reglas de negocio, las consultas, los permisos y la persistencia en módulos con responsabilidades definidas. Las decisiones que justifican esta forma están en los registros de decisiones de arquitectura ([ADR](adr/)).

## Diagrama de contexto

Muestra quién usa el sistema y con qué elementos externos se relaciona.

```mermaid
flowchart LR
    estudiante([Estudiante / personal])
    seguridad([Oficial de seguridad])
    admin([Administración])
    visitante([Visitante])

    subgraph sistema [Sistema de gestión de parqueos ULACIT]
        web[Aplicación web Django]
        procesador[Procesador de ausencias]
    end

    db[(Base de datos<br/>SQL Server 2022 o SQLite)]
    navegador[Consola sin conexión<br/>IndexedDB del navegador]

    estudiante -- reserva, vehículos, materias, QR --> web
    seguridad -- valida ingresos y salidas --> web
    seguridad -- registra movimientos sin red --> navegador
    navegador -- sincroniza la cola --> web
    admin -- usuarios, parqueos, reglamento, reportes --> web
    visitante -- confirma su QR sin datos personales --> web
    web --> db
    procesador -- vence reservas sin ingreso --> db
```

Fuera del alcance del prototipo quedan la integración con el sistema académico, la identidad institucional real y el hardware de acceso (barreras, cámaras o sensores).

## Diagrama de módulos

Muestra cómo se organiza el código dentro del monolito y el sentido de las dependencias.

```mermaid
flowchart TB
    subgraph presentacion [Presentación]
        templates[templates/ y static/<br/>HTML, CSS, JavaScript, service worker]
        vistas[views.py · access_views.py<br/>management_views.py · subject_views.py<br/>password_views.py · confirmation.py]
        formularios[forms.py]
    end

    subgraph aplicacion [Reglas de negocio]
        servicios[services.py<br/>reservas, vehículos, ingresos y salidas]
        administracion[administration.py<br/>perfiles, usuarios, parqueos, materias]
        claves[passwords.py]
        offline[offline.py<br/>conciliación de la cola sin conexión]
        reglas[booking_rules.py · capacity.py · validators.py]
    end

    subgraph consultas [Consultas y reportes]
        queries[queries.py<br/>ocupación, recomendación, historial, indicadores]
        excel[excel_reports.py]
    end

    subgraph transversal [Seguridad transversal]
        permisos[permissions.py]
        autenticacion[authentication.py]
        middleware[middleware.py]
    end

    subgraph persistencia [Persistencia]
        modelos[models.py<br/>restricciones de integridad]
        migraciones[migrations/]
    end

    comandos[management/commands<br/>seed_demo · process_no_shows]

    templates --> vistas
    vistas --> formularios
    vistas --> servicios
    vistas --> administracion
    vistas --> claves
    vistas --> offline
    vistas --> queries
    vistas --> excel
    vistas --> permisos
    formularios --> reglas
    formularios --> modelos
    servicios --> reglas
    servicios --> modelos
    servicios --> permisos
    administracion --> reglas
    administracion --> modelos
    administracion --> permisos
    claves --> administracion
    claves --> modelos
    offline --> servicios
    offline --> permisos
    queries --> reglas
    queries --> modelos
    queries --> permisos
    comandos --> servicios
    comandos --> modelos
    middleware --> modelos
    autenticacion --> reglas
    modelos --> migraciones
```

## Responsabilidades por capa

| Capa | Módulos | Responsabilidad | Regla de dependencia |
| --- | --- | --- | --- |
| Presentación | `views.py`, `*_views.py`, `forms.py`, `templates/`, `static/` | Recibir solicitudes, validar entradas y mostrar resultados | No contiene reglas de negocio; delega en servicios |
| Reglas de negocio | `services.py`, `administration.py`, `passwords.py`, `offline.py`, `booking_rules.py`, `capacity.py`, `validators.py` | Transiciones de estado, validaciones y auditoría dentro de la misma transacción | No conoce HTTP ni plantillas |
| Consultas | `queries.py`, `excel_reports.py` | Lecturas agregadas, ocupación, historial, indicadores y exportaciones | Solo lectura |
| Seguridad | `permissions.py`, `authentication.py`, `middleware.py` | Roles, asignación de parqueos, acceso por correo institucional y cambio obligatorio de clave | Se aplica antes de las reglas de negocio |
| Persistencia | `models.py`, `migrations/` | Entidades y restricciones de integridad (capacidad positiva, intervalos válidos, placa activa única) | La base protege las reglas aunque falle una validación superior |

## Entidades principales

`ParkingLot`, `ParkingPolicy`, `SecurityAssignment`, `UserProfile`, `Subject`, `ClassSchedule`, `Vehicle`, `Reservation`, `OfflineMovement` y `AuditEvent`. La reserva concentra el ciclo de vida: confirmada, dentro del parqueo, completada, cancelada o vencida.

## Concurrencia

La asignación del último espacio se serializa por parqueo: la transacción incrementa la revisión de la fila del parqueo y la bloquea con `select_for_update` antes de contar los cupos. En SQLite se suma `BEGIN IMMEDIATE`. La prueba `test_concurrency.py` lanza dos solicitudes simultáneas por el último espacio y exige que solo una se confirme, tanto en SQLite como en SQL Server.

## Despliegue

| Entorno | Base de datos | Cómo se levanta |
| --- | --- | --- |
| Desarrollo rápido | SQLite | `manage.py runserver` y `process_no_shows --watch` (o `start.ps1`) |
| Entorno reproducible | SQL Server 2022 | `docker compose up --build` |
| Integración continua | SQLite y SQL Server 2022 | Workflows `Calidad` y `SQL Server y Docker` |

## Decisiones registradas

- [ADR-001: Monolito modular con Django](adr/ADR-001-monolito-modular-django.md)
- [ADR-002: Microsoft SQL Server como motor objetivo](adr/ADR-002-sql-server.md)
- [ADR-003: Una aplicación Django con módulos por dominio](adr/ADR-003-organizacion-por-dominio.md)
