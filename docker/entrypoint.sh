#!/bin/sh
# Prepara la base de datos antes de iniciar el proceso indicado en CMD.
set -e

if [ "${PARKING_DB_ENGINE:-sqlite}" = "sqlserver" ]; then
    python scripts/ensure_database.py
fi

if [ "${PARKING_RUN_MIGRATIONS:-1}" = "1" ]; then
    python manage.py migrate --noinput
fi

exec "$@"
