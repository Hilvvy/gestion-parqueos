#!/usr/bin/env bash
# Inicia el servidor web y el procesador de ausencias en macOS o Linux.
# Uso: ./start.sh [puerto]
set -euo pipefail
cd "$(dirname "$0")"
PORT="${1:-8000}"
PYTHON=".venv/bin/python"

if [ ! -x "$PYTHON" ]; then
    echo "No se encontró el entorno virtual (.venv). Ejecuta primero:"
    echo "  python3 -m venv .venv"
    echo "  .venv/bin/python -m pip install -r requirements-dev.txt"
    exit 1
fi

# Aplica migraciones pendientes; no hace nada si la base ya está al día.
"$PYTHON" manage.py migrate --noinput

"$PYTHON" manage.py process_no_shows --watch &
WORKER=$!
trap 'kill "$WORKER" 2>/dev/null || true' EXIT INT TERM
echo "Procesador de ausencias iniciado. Abre http://127.0.0.1:${PORT} (Ctrl+C para detener)."
"$PYTHON" manage.py runserver "127.0.0.1:${PORT}"
