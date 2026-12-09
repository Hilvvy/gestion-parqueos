# ADR-001: Monolito modular con Django

- **Estado:** Aceptada
- **Fecha:** 2026-12-07 (formaliza la decisión tomada durante el refinamiento del primer avance)
- **Relacionado con:** TT-01, TT-02, RNF-06

## Contexto

El primer avance del proyecto exploró una arquitectura distribuida basada en servicios, eventos y caché. Durante el refinamiento el equipo evaluó esa propuesta frente a las condiciones reales del cuatrimestre:

- Un equipo de cinco personas con disponibilidad parcial y un plazo fijo de quince semanas.
- Un dominio acotado: reservas, control de acceso, ocupación, reportes y administración de tres parqueos.
- Reglas que deben ejecutarse en una sola transacción, como asignar el último espacio sin sobrepasar la capacidad y registrar la auditoría.
- La necesidad de demostrar el producto en vivo y de reproducirlo en cualquier equipo.

## Decisión

Construir el sistema como un **monolito modular en Django 5.2 con Python 3.12**. Se despliega como una sola aplicación, pero el código se organiza en capas con responsabilidades definidas: presentación, reglas de negocio, consultas, seguridad transversal y persistencia (ver [arquitectura](../arquitectura.md)). Las reglas de negocio viven en servicios que no conocen HTTP, y las vistas solo coordinan.

## Alternativas consideradas

| Alternativa | Motivo para descartarla |
| --- | --- |
| Microservicios con eventos y caché (propuesta inicial) | Multiplica la infraestructura, el despliegue y las pruebas de integración; las transacciones entre servicios exigirían patrones como sagas, desproporcionados para el dominio |
| Backend API más un frontend SPA separado | Duplica la validación y el manejo de sesión; agrega un segundo proyecto que probar y desplegar |
| Monolito sin separación interna | Rápido al inicio, pero mezcla reglas con vistas y dificulta las pruebas unitarias |

## Consecuencias

**Positivas**
- Las reglas críticas se ejecutan en transacciones locales con auditoría incluida.
- Un solo proceso que levantar, probar y demostrar; el CI valida todo el sistema en minutos.
- Django aporta autenticación, CSRF, migraciones, administración y cliente de pruebas.

**Negativas y mitigación**
- Escala como una unidad: aceptable para tres parqueos; si creciera, los módulos por dominio permiten extraer servicios más adelante.
- Riesgo de acoplamiento entre módulos: se mitiga con la regla de dependencias por capas y con servicios como única puerta a las transiciones de estado.
