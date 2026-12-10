"""TT-08: extraer el identificador del QR no registra ni autoriza el ingreso."""

from uuid import UUID

import pytest

from parking.validators import reservation_code

CODE = "45a99c47-220a-43fb-a9b4-a30314f3b789"


@pytest.mark.parametrize(
    "value",
    [
        CODE,
        CODE.upper(),
        CODE.replace("-", ""),
        "{" + CODE + "}",
        " " + CODE + "\n",
        "/confirmacion/" + CODE + "/",
        "https://localhost/confirmacion/" + CODE + "/",
        "http://127.0.0.1:8000/confirmacion/" + CODE + "/",
        "https://ejemplo.com/confirmacion/" + CODE + "/?origen=qr#estado",
        "confirmacion/" + CODE,
    ],
)
def test_extracts_uuid_without_opening_the_address(value):
    assert reservation_code(value) == UUID(CODE)


@pytest.mark.parametrize(
    "value",
    [
        "",
        "no-es-un-codigo",
        "123",
        "https://localhost/",
        "/confirmacion/",
        "/confirmacion/no-valido/",
        "/reservas/" + CODE,
        "/confirmacion/" + CODE + "/extra/",
        "ftp://localhost/confirmacion/" + CODE,
        "javascript:confirmacion/" + CODE,
    ],
)
def test_rejects_invalid_codes_and_paths(value):
    with pytest.raises(ValueError):
        reservation_code(value)
