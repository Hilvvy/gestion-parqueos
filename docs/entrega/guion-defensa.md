# Guion de defensa y demostración

Duración sugerida: 12 a 15 minutos, ajustable al tiempo del docente. Roles de exposición por acordar; esta guía no acredita una presentación realizada.

## Preparación

El mismo día, respaldar la base demo y ejecutar seed_demo para renovar horarios. Comprobar inicio de sesión de los tres roles y acceso a los reportes. Conservar una pestaña de estudiante y otro perfil o ventana privada para Seguridad; evitar cerrar sesión a mitad de una cola pendiente. Abrir el último CI y los artefactos locales como respaldo. No depender del QR de localhost desde un teléfono.

## Recorrido

| Minutos | Mostrar | Qué explicar |
| --- | --- | --- |
| 0 a 2 | Problema y alcance | Centralizar reserva, ingreso y ocupación; prototipo académico sin integración institucional |
| 2 a 4 | Arquitectura y backlog | Monolito Django; capas y OOP; catorce historias y tres tareas técnicas |
| 4 a 7 | Estudiante | Vehículo, clase, reserva, QR y cancelación; rechazo fuera de clase o más de 48 horas |
| 7 a 9 | Seguridad | Salida del vehículo demo que está dentro; reserva vigente, ingreso, salida y ocupación |
| 9 a 11 | Administración | Usuario, clave temporal, visita, reporte filtrado y Excel |
| 11 a 13 | Calidad | Pruebas unitarias, concurrencia, CI, cobertura, Pareto y trazabilidad |
| 13 a 15 | Límites y preguntas | Horarios autodeclarados, prueba cruzada pendiente y validación institucional futura |

## Respuestas técnicas breves

El monolito reduce la infraestructura y permite una transacción para reserva y auditoría. OOP se usa en entidades y servicios; las funciones puras de validación y capacidad facilitan probar reglas aisladas. No se agregan clases o herencia sin una responsabilidad concreta.

La capacidad no es contar todas las reservas del día: se calcula el máximo simultáneo en intervalos y se protege la asignación del último espacio en una transacción. Dos conexiones concurrentes no deben confirmar dos veces ese último cupo.

La prueba de 48 horas fija el reloj con patch para ser repetible. Se acepta el límite exacto y se rechaza el primer instante posterior. La hora final depende además de clase y capacidad.

El correo compara el dominio exacto ulacit.ed.cr; un parecido visual o sufijo no demuestra dominio institucional. Tampoco se valida matrícula real ni SSO.

El lector de QR extrae UUID o URL y nunca abre el enlace. La confirmación pública contiene datos mínimos y no autoriza el ingreso. El servidor exige rol, parqueo, estado y ventana válidos.

Una operación sin red es provisional: conserva cuenta, UUID y hora, y puede ser rechazada al volver la conexión. La idempotencia evita duplicar el efecto cuando se pierde una respuesta y se reintenta.

La cobertura de líneas no equivale a calidad total. Se acompaña con criterios, casos de error, pruebas de concurrencia, navegador y revisión del equipo. Los tiempos medidos corresponden al cliente local de Django, no a una persona en la entrada de ULACIT.
