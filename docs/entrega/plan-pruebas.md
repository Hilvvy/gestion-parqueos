# Plan de pruebas

Versión evaluada: cd0467b. Fecha: 10 de diciembre de 2026. Objetivo: comprobar reserva, capacidad, acceso, privacidad y recuperación sin alterar datos demo.

## Alcance y entorno

Pruebas Python 3.12.4 y Django 5.2.19 sobre bases SQLite temporales; ocho pruebas Node de orden y sincronización; recorrido en Chrome instalado. GitHub Actions añade SQL Server 2022, Docker Compose y nueve instalaciones limpias (tres sistemas por tres versiones Python). Los resultados de CI se consultan en la ejecución del commit indicado, no se deducen de una ejecución anterior.

## Niveles y datos

La base incluye 71 casos unitarios sin base de datos en los cuatro archivos nuevos de capacidad, ventana, validadores y códigos. La suite también contiene otras pruebas unitarias, integración HTTP y ORM, migraciones y concurrencia. No se presenta todo pytest como prueba unitaria ni se asignan porcentajes teóricos como resultados medidos. Chrome verifica la interacción y la persistencia local que una prueba de servicio no cubre.

Los escenarios crean sus propios usuarios, clases, vehículos y parqueos. El reloj se fija para evaluar límites; la prueba del último cupo usa conexiones separadas. Los datos de seed_demo son sintéticos y no representan matrícula, identidad ni demanda reales.

## Ejecución

Desde la raíz del repositorio, con requirements-dev.txt instalado:

```
python -m pytest -q --cov=parking --cov=config --cov-fail-under=90 --junitxml=reportes/pruebas-junit.xml
node --test scripts/offline-sync.test.cjs
python -m ruff check .
python -m ruff format --check .
python manage.py check
python manage.py makemigrations --check --dry-run
python scripts/benchmark_access.py
```

Para el recorrido de navegador: instalar requirements-browser.txt y ejecutar python scripts/check_offline_browser.py con Chrome disponible. No requiere iniciar la aplicación demo: crea base y servidor temporales.

## Entrada y salida

Entrada: dependencias instaladas, migraciones coherentes y datos aislados. Salida técnica: cero fallos, cobertura de aplicación al menos 90 %, Ruff y Django correctos, análisis de seguridad aprobado y CI del cambio en verde. Una historia además requiere criterios documentados y revisión del equipo; la ejecución automática no sustituye la aceptación institucional ni la revisión independiente.

Los fallos se registran con pasos, esperado, obtenido, entorno, severidad, responsable y evidencia. La corrección debe aportar una reprueba; el cierre administrativo se distingue de la ejecución real.

## Resultados

270 pruebas Python y ocho Node aprobadas. Cobertura de líneas de aplicación: 93.26 %. Bandit: dos observaciones bajas, ninguna media o alta; pip-audit de requirements.txt: sin vulnerabilidades conocidas en el corte. La cobertura incluye configuración y migraciones y excluye parking/tests/*. No equivale a cobertura de todos los requisitos ni a una certificación de seguridad.

## Defensa de las pruebas nuevas

TT-06 fija timezone.now con patch para que los resultados no dependan de la hora de ejecución. Inicio exactamente a 48 horas es válido; el siguiente microsegundo es inválido. La regla limita inicio, no duración: el horario académico y capacidad se validan por separado.

TT-07 compara el dominio completo después de normalizar el correo. endswith sin separar el dominio podría admitir dominios similares. Las placas se normalizan a mayúsculas y aceptan de 3 a 12 letras, números o guiones; el prototipo no certifica una placa ante un registro oficial.

TT-08 acepta UUID o ruta de confirmación HTTP/HTTPS. Extrae el identificador sin abrir la URL. Un enlace de otro dominio con la ruta correcta también puede aportar un UUID: es una decisión del extractor, no autorización. Mejora propuesta: rechazar dominios no configurados para evitar confusión al pegar enlaces; requiere especificación y pruebas antes de cambiar compatibilidad. El servidor siempre verifica sesión, parqueo, estado y tiempo para registrar ingreso.
