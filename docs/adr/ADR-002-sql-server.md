# ADR-002: Microsoft SQL Server como motor objetivo

- **Estado:** Aceptada
- **Fecha:** 2026-12-07
- **Relacionado con:** TT-01, TT-02, RNF-06, HU-02

## Contexto

La propuesta inicial definió Microsoft SQL Server como motor de base de datos, por ser la plataforma con la que trabaja la infraestructura institucional. Para avanzar rápido, los primeros incrementos se construyeron sobre SQLite, lo que dejó dos riesgos documentados en el informe:

- Diferencias de comportamiento entre motores, sobre todo en bloqueos y concurrencia.
- La ausencia de un entorno reproducible con el motor real.

## Decisión

**Microsoft SQL Server 2022 es el motor objetivo** del sistema, y **SQLite se mantiene como opción de desarrollo rápido**. El motor se elige con la variable `PARKING_DB_ENGINE` (`sqlite` o `sqlserver`), sin cambios en el código de la aplicación.

- La conexión a SQL Server usa `mssql-django` 1.8 con el controlador ODBC 18 (`requirements-sqlserver.txt`).
- `docker compose up --build` levanta SQL Server 2022, la aplicación y el procesador de ausencias.
- El workflow **SQL Server y Docker** ejecuta toda la suite contra un SQL Server 2022 real en cada push y pull request, incluida la prueba concurrente del último cupo.

## Alternativas consideradas

| Alternativa | Motivo para descartarla |
| --- | --- |
| Solo SQLite | No representa el motor institucional; el riesgo de diferencias quedaría sin verificar |
| Solo SQL Server | Obliga a cada integrante a instalar SQL Server o Docker incluso para cambios pequeños |
| PostgreSQL | Buen soporte en Django, pero se aleja del motor definido en la propuesta y en la infraestructura institucional |

## Consecuencias

**Positivas**
- La concurrencia del último cupo se verifica en el motor real: la transacción bloquea la fila del parqueo (`UPDATE` más `select_for_update`), mecanismo que SQL Server respeta igual que SQLite con `BEGIN IMMEDIATE`.
- Cualquier integrante reproduce el entorno completo con un comando.
- Las restricciones condicionales del modelo (placa activa única, cédula única cuando existe) se traducen a índices filtrados de SQL Server.

**Negativas y mitigación**
- Dos motores que mantener: el CI ejecuta la suite en ambos, de modo que una diferencia se detecta en el pull request que la introduce.
- SQL Server compara texto sin distinguir mayúsculas por defecto: el sistema ya normaliza placas a mayúsculas y correos a minúsculas antes de guardarlos.
- La imagen de SQL Server requiere aceptar su licencia y una contraseña robusta, definida en `.env`.
