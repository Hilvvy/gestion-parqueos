"""TT-06: límites de anticipación sin acceder a la base de datos."""

from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import pytest
from django.core.exceptions import ValidationError

from parking.booking_rules import validate_booking_window

NOW = datetime(2026, 12, 10, 12, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "start,end,valid",
    [
        (timedelta(microseconds=1), timedelta(hours=1), True),
        (timedelta(hours=1), timedelta(hours=2), True),
        (timedelta(hours=24), timedelta(hours=25), True),
        (timedelta(hours=47, minutes=59), timedelta(hours=49), True),
        (timedelta(hours=48), timedelta(hours=49), True),
        (timedelta(hours=48), timedelta(hours=72), True),
        (timedelta(hours=48, microseconds=1), timedelta(hours=49), False),
        (timedelta(hours=49), timedelta(hours=50), False),
        (timedelta(), timedelta(hours=1), False),
        (timedelta(microseconds=-1), timedelta(hours=1), False),
        (timedelta(hours=1), timedelta(hours=1), False),
        (timedelta(hours=2), timedelta(hours=1), False),
    ],
    ids=[
        "futuro-minimo",
        "una-hora",
        "un-dia",
        "antes-del-limite",
        "48-exactas",
        "fin-despues-48",
        "exceso-minimo",
        "49-horas",
        "inicio-ahora",
        "pasado",
        "duracion-cero",
        "fin-anterior",
    ],
)
def test_booking_window(start, end, valid):
    with patch("parking.booking_rules.timezone.now", return_value=NOW):
        if valid:
            assert validate_booking_window(NOW + start, NOW + end) is None
        else:
            with pytest.raises(ValidationError):
                validate_booking_window(NOW + start, NOW + end)
