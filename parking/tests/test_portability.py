"""Restricciones de integridad que deben comportarse igual en SQLite y en SQL Server."""

from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.utils import timezone

from parking.models import ParkingLot, Reservation, UserProfile, Vehicle


def _user(name):
    return get_user_model().objects.create_user(name)


@pytest.mark.django_db
def test_several_profiles_can_leave_national_id_empty():
    """La restricción solo aplica a cédulas no vacías (índice filtrado)."""
    for name in ("sin-cedula-1", "sin-cedula-2", "sin-cedula-3"):
        UserProfile.objects.create(user=_user(name), national_id="")
    assert UserProfile.objects.filter(national_id="").count() == 3


@pytest.mark.django_db
def test_duplicate_non_empty_national_id_is_rejected():
    UserProfile.objects.create(user=_user("primera"), national_id="1-1234-5678")
    with pytest.raises(IntegrityError), transaction.atomic():
        UserProfile.objects.create(user=_user("segunda"), national_id="1-1234-5678")


@pytest.mark.django_db
def test_active_plate_is_unique_but_inactive_history_is_kept():
    owner = _user("propietario")
    Vehicle.objects.create(owner=owner, plate="ABC123", kind=Vehicle.Kind.CAR, active=False)
    Vehicle.objects.create(owner=owner, plate="ABC123", kind=Vehicle.Kind.CAR, active=True)
    with pytest.raises(IntegrityError), transaction.atomic():
        Vehicle.objects.create(owner=owner, plate="ABC123", kind=Vehicle.Kind.CAR, active=True)


@pytest.mark.django_db
def test_database_rejects_reservation_that_ends_before_it_starts():
    start = timezone.now() + timedelta(days=1)
    lot = ParkingLot.objects.create(name="Portabilidad", capacity=1)
    with pytest.raises(IntegrityError), transaction.atomic():
        Reservation.objects.create(
            user=_user("intervalo"),
            parking_lot=lot,
            plate="XYZ789",
            starts_at=start,
            ends_at=start - timedelta(hours=1),
        )
