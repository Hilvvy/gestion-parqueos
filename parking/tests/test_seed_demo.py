"""El comando seed_demo deja una demostración completa y repetible."""

from io import StringIO

import pytest
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import Client

from parking.models import AuditEvent, ClassSchedule, Reservation, UserProfile

PASSWORD = "Demo.Parqueos.2026"


def seed():
    output = StringIO()
    call_command("seed_demo", password=PASSWORD, stdout=output)
    return output.getvalue()


@pytest.mark.django_db
def test_demo_covers_every_reservation_state_and_kind():
    output = seed()
    statuses = set(Reservation.objects.values_list("status", flat=True))
    assert statuses == set(Reservation.Status.values)
    kinds = set(Reservation.objects.values_list("kind", flat=True))
    assert kinds == set(Reservation.Kind.values)
    assert Reservation.objects.filter(status=Reservation.Status.INSIDE).exists()
    assert AuditEvent.objects.count() > Reservation.objects.count()
    assert "estudiante.demo@ulacit.ed.cr" in output


@pytest.mark.django_db
def test_demo_schedule_is_realistic_and_allows_live_reservations():
    seed()
    student = get_user_model().objects.get(username="estudiante")
    courses = set(ClassSchedule.objects.filter(user=student).values_list("course", flat=True))
    assert "Pruebas de Aseguramiento de la Calidad" in courses
    assert any("demostración" in course for course in courses)


@pytest.mark.django_db
def test_demo_accounts_can_sign_in_with_their_roles():
    seed()
    for email in (
        "estudiante.demo@ulacit.ed.cr",
        "seguridad.demo@ulacit.ed.cr",
        "administracion.demo@ulacit.ed.cr",
    ):
        client = Client()
        response = client.post("/login/", {"username": email, "password": PASSWORD})
        assert response.status_code == 302, email
        assert client.get("/").status_code == 200
    blocked = Client().post(
        "/login/", {"username": "exalumno.demo@ulacit.ed.cr", "password": PASSWORD}
    )
    assert blocked.status_code == 200
    temporal = get_user_model().objects.get(username="temporal")
    assert UserProfile.objects.get(user=temporal).must_change_password


@pytest.mark.django_db
def test_running_twice_does_not_duplicate_data():
    seed()
    counts = (
        get_user_model().objects.count(),
        Reservation.objects.count(),
        ClassSchedule.objects.count(),
    )
    seed()
    assert counts == (
        get_user_model().objects.count(),
        Reservation.objects.count(),
        ClassSchedule.objects.count(),
    )


@pytest.mark.django_db
def test_existing_special_accounts_keep_password_email_and_active_state():
    users = get_user_model()
    for name in ("temporal", "exalumno"):
        users.objects.create_user(
            name, email=f"{name}.anterior@ulacit.ed.cr", password="Anterior#2026"
        )
    output = seed()
    for name in ("temporal", "exalumno"):
        user = users.objects.get(username=name)
        assert user.check_password("Anterior#2026")
        assert user.is_active
        assert not UserProfile.objects.get(user=user).must_change_password
        assert user.email in output


@pytest.mark.django_db
def test_invalid_demo_password_leaves_database_unchanged():
    from django.core.management.base import CommandError

    from parking.models import ParkingLot

    with pytest.raises(CommandError):
        call_command("seed_demo", password="12345678", stdout=StringIO())
    assert not get_user_model().objects.exists()
    assert not ParkingLot.objects.exists()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "moment",
    ["2026-12-13 23:30", "2026-12-14 06:00", "2026-12-16 12:00", "2026-12-18 21:30"],
    ids=["domingo-noche", "lunes-temprano", "miercoles-mediodia", "viernes-noche"],
)
def test_demo_can_be_prepared_at_any_time_of_the_week(moment):
    from datetime import datetime
    from unittest.mock import patch

    from django.utils import timezone

    now = timezone.make_aware(datetime.strptime(moment, "%Y-%m-%d %H:%M"))
    with patch("django.utils.timezone.now", return_value=now):
        seed()
        live = ClassSchedule.objects.filter(
            course__icontains="demostración", starts_at__lte=now, ends_at__gt=now
        )
        assert live.count() == 2
    assert Reservation.objects.filter(status=Reservation.Status.INSIDE).exists()
    assert Reservation.objects.filter(
        kind=Reservation.Kind.VISITOR, status=Reservation.Status.CONFIRMED
    ).exists()
