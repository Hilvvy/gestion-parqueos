"""TT-07: placas y dominio institucional sin base de datos."""

import pytest
from django.core.exceptions import ValidationError

from parking.validators import institutional_email, normalize_plate


@pytest.mark.parametrize(
    "value,expected",
    [
        ("abc123", "ABC123"),
        (" ABC-123 ", "ABC-123"),
        ("123", "123"),
        ("ABC", "ABC"),
        ("ABCDEFGHIJKL", "ABCDEFGHIJKL"),
    ],
)
def test_plate_normalizes_valid_syntax(value, expected):
    assert normalize_plate(value) == expected


@pytest.mark.parametrize(
    "value", ["", "AB", "ABCDEFGHIJKLM", "ABC 123", "ABC_123", "ÁBC123", "ABC/123"]
)
def test_plate_rejects_invalid_syntax(value):
    with pytest.raises(ValidationError):
        normalize_plate(value)


@pytest.mark.parametrize(
    "value,expected",
    [
        ("schinchillad502@ulacit.ed.cr", "schinchillad502@ulacit.ed.cr"),
        ("  ESTUDIANTE@ULACIT.ED.CR ", "estudiante@ulacit.ed.cr"),
        ("a.b+prueba@ulacit.ed.cr", "a.b+prueba@ulacit.ed.cr"),
    ],
)
def test_institutional_email_normalizes(value, expected):
    assert institutional_email(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "",
        "sin-arroba",
        "@ulacit.ed.cr",
        "a@@ulacit.ed.cr",
        "a@gmail.com",
        "a@sub.ulacit.ed.cr",
        "a@ulacit.ed.cr.ejemplo.com",
        "a@falsaulacit.ed.cr",
    ],
)
def test_institutional_email_rejects_other_domains_and_invalid_addresses(value):
    with pytest.raises(ValidationError):
        institutional_email(value)
