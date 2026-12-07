# ADR-003: Una aplicación Django con módulos por dominio

- **Estado:** Aceptada
- **Fecha:** 2026-12-07
- **Relacionado con:** TT-01 (criterio "estructura base con una app por dominio")
- **Modifica:** el criterio de aceptación original de TT-01

## Contexto

TT-01 pedía una estructura base con una app de Django por dominio. Durante los incrementos el código creció dentro de la app `parking`, pero organizado por responsabilidad: reservas y acceso, administración, identidad y claves, consultas y reportes, y modo sin conexión. Al cierre, el modelo tiene diez entidades estrechamente relacionadas (la reserva enlaza usuario, vehículo, parqueo, política y auditoría) y la suite supera las 180 pruebas.

Separar ahora el código en varias apps exigiría mover modelos entre apps. En Django eso implica migraciones de estado y de tablas sobre datos existentes, cambiar las referencias de todas las relaciones y actualizar cientos de importaciones en el código y las pruebas.

## Decisión

Mantener **una sola app de dominio (`parking`)** con **módulos separados por dominio y por capa**, y documentar esa organización como la estructura oficial:

| Dominio | Módulos |
| --- | --- |
| Reservas y capacidad | `services.py`, `booking_rules.py`, `capacity.py` |
| Control de acceso y modo sin conexión | `access_views.py`, `offline.py`, `confirmation.py` |
| Identidad, roles y claves | `authentication.py`, `permissions.py`, `passwords.py`, `password_views.py`, `middleware.py` |
| Administración y académico | `administration.py`, `management_views.py`, `subject_views.py` |
| Consultas y reportes | `queries.py`, `excel_reports.py` |
| Validación compartida | `validators.py`, `forms.py` |

El criterio de TT-01 se considera cumplido mediante esta organización por dominio dentro del monolito, en lugar de apps separadas.

## Alternativas consideradas

| Alternativa | Motivo para descartarla |
| --- | --- |
| Dividir en apps (`reservas`, `acceso`, `identidad`, `reportes`) | Alto riesgo cerca de la entrega: migraciones que mueven tablas con datos y cambios masivos de importaciones, sin beneficio funcional para el usuario |
| Mantener la app sin documentar la estructura | Dejaría el criterio de TT-01 abierto y sin justificación |

## Consecuencias

**Positivas**
- No se arriesgan los datos ni las migraciones existentes en la etapa final.
- La estructura por dominio queda explícita y verificable en el código.

**Negativas y mitigación**
- Los límites entre dominios dependen de la disciplina del equipo y no de la separación física en apps. Se mitiga con la regla de dependencias por capas descrita en la [arquitectura](../arquitectura.md).
- Si el sistema crece, cada dominio puede convertirse en su propia app siguiendo la tabla anterior como guía de migración.
