import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from django.conf import settings


@pytest.mark.parametrize("automatic", [False, True])
def test_two_requests_for_last_space(tmp_path, automatic):
    root = Path(__file__).resolve().parents[2]
    env = os.environ | {
        "PARKING_DATABASE_PATH": str(tmp_path / "concurrency.sqlite3"),
        "PYTHONIOENCODING": "utf-8",
        "AUTO_ASSIGN": "1" if automatic else "0",
    }
    if settings.DATABASES["default"]["ENGINE"] == "mssql":
        # Base propia por variante para no tocar la base de pruebas de Django.
        env["PARKING_DB_NAME"] = f"concurrencia_{'automatica' if automatic else 'explicita'}"
    result = subprocess.run(
        [sys.executable, str(root / "parking/tests/concurrency_worker.py")],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    output = json.loads(result.stdout.strip().splitlines()[-1])
    assert output == {"outcomes": ["confirmed", "rejected"], "confirmed_count": 1}
