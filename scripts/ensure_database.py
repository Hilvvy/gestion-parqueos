"""Crea la base de datos de SQL Server configurada si todavía no existe.

SQL Server no crea la base al conectarse, a diferencia de SQLite. Este script se usa
en el arranque de Docker Compose y en la prueba de concurrencia sobre SQL Server.

Uso:
    python scripts/ensure_database.py            # crea la base si no existe
    python scripts/ensure_database.py --recreate # la elimina y la vuelve a crear
"""

import argparse
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")


def _connection_string(config):
    options = config.get("OPTIONS", {})
    parts = [
        f"DRIVER={{{options.get('driver', 'ODBC Driver 18 for SQL Server')}}}",
        f"SERVER={config['HOST']},{config.get('PORT') or 1433}",
        f"UID={config['USER']}",
        f"PWD={config['PASSWORD']}",
        "DATABASE=master",
    ]
    if options.get("extra_params"):
        parts.append(options["extra_params"])
    return ";".join(parts)


def _quote(name):
    return "[" + name.replace("]", "]]") + "]"


def ensure_database(name=None, recreate=False, wait_seconds=120):
    """Crea la base `name` (o la configurada) y devuelve su nombre."""
    import pyodbc
    from django.conf import settings

    config = settings.DATABASES["default"]
    if config["ENGINE"] != "mssql":
        raise RuntimeError("ensure_database solo aplica cuando PARKING_DB_ENGINE=sqlserver.")
    name = name or config["NAME"]
    deadline = time.monotonic() + wait_seconds
    while True:
        try:
            connection = pyodbc.connect(_connection_string(config), autocommit=True, timeout=5)
            break
        except pyodbc.Error as error:
            if time.monotonic() > deadline:
                raise RuntimeError(f"SQL Server no respondió en {wait_seconds} s: {error}")
            time.sleep(2)
    with connection:
        cursor = connection.cursor()
        exists = cursor.execute("SELECT DB_ID(?)", name).fetchone()[0] is not None
        if exists and recreate:
            cursor.execute(f"ALTER DATABASE {_quote(name)} SET SINGLE_USER WITH ROLLBACK IMMEDIATE")
            cursor.execute(f"DROP DATABASE {_quote(name)}")
            exists = False
        if not exists:
            cursor.execute(f"CREATE DATABASE {_quote(name)}")
    return name


def main():
    import django

    django.setup()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--recreate", action="store_true", help="eliminar y recrear la base")
    args = parser.parse_args()
    name = ensure_database(recreate=args.recreate)
    print(f"Base de datos lista: {name}")


if __name__ == "__main__":
    main()
