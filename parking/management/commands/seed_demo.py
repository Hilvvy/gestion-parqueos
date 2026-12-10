"""Carga un entorno de demostración completo sin borrar datos existentes.

Crea cuentas para cada rol, parqueos, vehículos, horarios de clases realistas y un
historial de dos semanas generado con las mismas reglas de negocio de la aplicación,
de modo que la auditoría, los reportes y los indicadores muestren datos coherentes.
Prepara además la jornada de la presentación: un vehículo dentro del parqueo y una
sesión de demostración que permite reservar y validar ingresos en vivo.
"""

from datetime import datetime, time, timedelta
from getpass import getpass
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from parking.models import (
    ClassSchedule,
    ParkingLot,
    ParkingPolicy,
    Reservation,
    SecurityAssignment,
    UserProfile,
    Vehicle,
)
from parking.passwords import PasswordService
from parking.permissions import configure_roles
from parking.services import ReservationService

LOTS = [("Parqueo Norte", 12), ("Parqueo Central", 8), ("Parqueo Sur", 15)]

ACCOUNTS = {
    # usuario: (correo, nombre, apellidos, rol)
    "estudiante": ("estudiante.demo@ulacit.ed.cr", "Daniela", "Vargas Solís", "student"),
    "estudiante2": ("andres.demo@ulacit.ed.cr", "Andrés", "Mora Jiménez", "student"),
    "oficial": ("seguridad.demo@ulacit.ed.cr", "Marco", "Rojas Castro", "security"),
    "administrador": ("administracion.demo@ulacit.ed.cr", "Laura", "Campos Ruiz", "admin"),
    "temporal": ("temporal.demo@ulacit.ed.cr", "Sofía", "Chaves León", "student"),
    "exalumno": ("exalumno.demo@ulacit.ed.cr", "Pablo", "Navarro Ruiz", "student"),
}

# Horario semanal: (día de la semana 0=lunes, curso, hora inicio, hora fin)
WEEKLY = {
    "estudiante": [
        (0, "Pruebas de Aseguramiento de la Calidad", time(18), time(21)),
        (2, "Pruebas de Aseguramiento de la Calidad", time(18), time(21)),
        (1, "Programación Paralela y Distribuida", time(18), time(21)),
        (3, "Programación Paralela y Distribuida", time(18), time(21)),
        (5, "Ingeniería de Requerimientos", time(8), time(12)),
    ],
    "estudiante2": [
        (0, "Bases de Datos", time(13), time(16)),
        (2, "Bases de Datos", time(13), time(16)),
        (4, "Diseño y Arquitectura de Software", time(13), time(17)),
    ],
}
DEMO_SESSION = "Sesión de demostración (presentación)"
HISTORY_DAYS = 14
FUTURE_DAYS = 21


def _aware(day, hour):
    return timezone.make_aware(datetime.combine(day, hour))


def _at(moment):
    """Fija la hora del sistema para ejecutar una operación en el pasado."""
    return patch("django.utils.timezone.now", return_value=moment)


class Command(BaseCommand):
    help = (
        "Carga cuentas, horarios, historial y una jornada lista para la presentación, "
        "sin borrar datos existentes."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--password", help="Contraseña para las cuentas nuevas (mínimo 8 caracteres)."
        )
        parser.add_argument(
            "--sin-historial",
            action="store_true",
            help="Crea cuentas y horarios, pero no el historial de reservas.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        password = options["password"] or getpass("Contraseña para las cuentas nuevas: ")
        if len(password) < 8:
            raise CommandError("Usa al menos 8 caracteres.")
        self.now = timezone.now()
        self.today = timezone.localdate()
        with transaction.atomic():
            self.lots = self._lots()
            self.users = self._accounts(password)
            self.vehicles = self._vehicles()
            self._schedules()
        history = "omitido"
        if not options["sin_historial"]:
            history = self._history() or "ya existía"
        today = self._presentation_day()
        self._special_accounts(password)
        ReservationService.expire_no_shows()
        self._summary(history, today)

    # Datos base -------------------------------------------------------------

    def _lots(self):
        lots = []
        for name, capacity in LOTS:
            lot, _ = ParkingLot.objects.get_or_create(name=name, defaults={"capacity": capacity})
            lots.append(lot)
        ParkingPolicy.objects.get_or_create(pk=1)
        return lots

    def _accounts(self, password):
        security, administrators = configure_roles()
        users = {}
        self.created_users = set()
        for username, (email, first, last, role) in ACCOUNTS.items():
            user, created = get_user_model().objects.get_or_create(
                username=username,
                defaults={"is_staff": role == "admin", "is_superuser": role == "admin"},
            )
            if created:
                try:
                    validate_password(password, user)
                except ValidationError as error:
                    raise CommandError(" ".join(error.messages)) from error
                self.created_users.add(username)
                user.set_password(password)
                user.first_name, user.last_name = first, last
            if not user.email or user.email.endswith("@parqueos.example"):
                user.email = email
            user.save()
            profile, _ = UserProfile.objects.get_or_create(user=user)
            if role == "student" and not profile.career:
                profile.career = "Ingeniería Informática"
            if role == "security" and not profile.shift:
                profile.shift = UserProfile.Shift.MIXED
                profile.work_start, profile.work_end = time(7), time(22)
            profile.save()
            if role == "security":
                user.groups.add(security)
                for lot in self.lots:
                    SecurityAssignment.objects.get_or_create(officer=user, parking_lot=lot)
            elif role == "admin":
                user.groups.add(administrators)
            users[username] = user
        return users

    def _vehicles(self):
        data = {
            "estudiante": ("DEMO123", Vehicle.Kind.CAR, "Toyota", "Corolla", 2019),
            "estudiante2": ("MOT456", Vehicle.Kind.MOTORCYCLE, "Honda", "CB190R", 2022),
            "temporal": ("BCD789", Vehicle.Kind.CAR, "Hyundai", "Accent", 2017),
        }
        vehicles = {}
        for username, (plate, kind, brand, model, year) in data.items():
            owner = self.users[username]
            vehicle = Vehicle.objects.filter(owner=owner, active=True).first()
            if vehicle is None and not Vehicle.objects.filter(plate=plate, active=True).exists():
                vehicle = Vehicle.objects.create(
                    owner=owner, plate=plate, kind=kind, brand=brand, model=model, year=year
                )
            vehicles[username] = vehicle
        return vehicles

    def _schedules(self):
        first = self.today - timedelta(days=HISTORY_DAYS)
        for offset in range(HISTORY_DAYS + FUTURE_DAYS + 1):
            day = first + timedelta(days=offset)
            for username, classes in WEEKLY.items():
                for weekday, course, start, end in classes:
                    if day.weekday() == weekday:
                        ClassSchedule.objects.get_or_create(
                            user=self.users[username],
                            course=course,
                            starts_at=_aware(day, start),
                            ends_at=_aware(day, end),
                        )
        # Sesión amplia para reservar y validar en vivo durante la presentación.
        start = self.now.replace(minute=0, second=0, microsecond=0) - timedelta(hours=3)
        for username in ("estudiante", "estudiante2"):
            covered = ClassSchedule.objects.filter(
                user=self.users[username],
                course=DEMO_SESSION,
                starts_at__lte=self.now,
                ends_at__gte=self.now + timedelta(hours=10),
            ).exists()
            if not covered:
                ClassSchedule.objects.create(
                    user=self.users[username],
                    course=DEMO_SESSION,
                    starts_at=start,
                    ends_at=start + timedelta(hours=17),
                )

    # Historial --------------------------------------------------------------

    @transaction.atomic
    def _history(self):
        demo = [self.users["estudiante"], self.users["estudiante2"]]
        if Reservation.objects.filter(user__in=demo).exists() or not all(
            self.vehicles[user.username] for user in demo
        ):
            return 0
        officer, admin = self.users["oficial"], self.users["administrador"]
        plan = []
        first = self.today - timedelta(days=HISTORY_DAYS)
        for offset in range(HISTORY_DAYS):
            day = first + timedelta(days=offset)
            for index, username in enumerate(("estudiante", "estudiante2")):
                for weekday, _course, start, end in WEEKLY[username]:
                    if day.weekday() != weekday:
                        continue
                    starts_at = _aware(day, start)
                    ends_at = _aware(day, end)
                    number = len(plan)
                    outcome = "completed"
                    if number % 7 == 3:
                        outcome = "cancelled"
                    elif number % 7 == 5:
                        outcome = "expired"
                    lot = self.lots[(offset + index) % len(self.lots)]
                    plan.append((starts_at, ends_at, username, lot, outcome))
        plan.sort(key=lambda item: item[0])
        created = 0
        for starts_at, ends_at, username, lot, outcome in plan:
            user = self.users[username]
            with _at(starts_at - timedelta(hours=5)):
                reservation = ReservationService.reserve(
                    user=user,
                    parking_lot=lot,
                    vehicle=self.vehicles[username],
                    starts_at=starts_at,
                    ends_at=ends_at,
                )
            created += 1
            if outcome == "cancelled":
                with _at(starts_at - timedelta(hours=2)):
                    ReservationService.cancel(reservation_id=reservation.pk, user=user)
            elif outcome == "expired":
                with _at(reservation.entry_deadline + timedelta(minutes=1)):
                    ReservationService.expire_no_shows()
            else:
                with _at(starts_at + timedelta(minutes=7)):
                    ReservationService.check_in(reservation_id=reservation.pk, officer=officer)
                with _at(ends_at - timedelta(minutes=10)):
                    ReservationService.check_out(reservation_id=reservation.pk, officer=officer)
        # Una visita autorizada y un ingreso excepcional, ambos ya finalizados.
        visit_day = self.today - timedelta(days=3)
        visit_start, visit_end = _aware(visit_day, time(10)), _aware(visit_day, time(11, 30))
        with _at(visit_start - timedelta(days=1)):
            visit = ReservationService.reserve(
                user=admin,
                parking_lot=self.lots[1],
                vehicle=None,
                starts_at=visit_start,
                ends_at=visit_end,
                guest_name="Ing. Carlos Vargas (proveedor)",
                guest_plate="VIS101",
            )
        with _at(visit_start + timedelta(minutes=5)):
            ReservationService.check_in(reservation_id=visit.pk, officer=officer)
        with _at(visit_end - timedelta(minutes=5)):
            ReservationService.check_out(reservation_id=visit.pk, officer=officer)
        exception_at = _aware(self.today - timedelta(days=2), time(9))
        with _at(exception_at):
            exceptional = ReservationService.admit_exception(
                officer=officer,
                parking_lot=self.lots[2],
                plate="EXC777",
                reason="Mantenimiento eléctrico programado por la universidad",
                ends_at=exception_at + timedelta(hours=3),
            )
        with _at(exception_at + timedelta(hours=2)):
            ReservationService.check_out(reservation_id=exceptional.pk, officer=officer)
        return created + 2

    # Jornada de la presentación ---------------------------------------------

    def _presentation_day(self):
        officer, admin = self.users["oficial"], self.users["administrador"]
        prepared = []
        inside = Reservation.objects.filter(
            user=self.users["estudiante2"], status=Reservation.Status.INSIDE
        ).exists()
        if not inside and self.vehicles["estudiante2"]:
            starts_at = self.now.replace(second=0, microsecond=0) - timedelta(minutes=50)
            ends_at = starts_at + timedelta(hours=4)
            with _at(starts_at - timedelta(minutes=20)):
                reservation = ReservationService.reserve(
                    user=self.users["estudiante2"],
                    parking_lot=self.lots[0],
                    vehicle=self.vehicles["estudiante2"],
                    starts_at=starts_at,
                    ends_at=ends_at,
                )
            with _at(starts_at + timedelta(minutes=5)):
                ReservationService.check_in(reservation_id=reservation.pk, officer=officer)
            prepared.append("vehículo MOT456 dentro del Parqueo Norte")
        # Próxima clase del estudiante principal, para mostrar el QR y la cancelación.
        upcoming = (
            ClassSchedule.objects.filter(
                user=self.users["estudiante"],
                starts_at__gt=self.now + timedelta(hours=1),
                starts_at__lte=self.now + timedelta(hours=47),
            )
            .exclude(course=DEMO_SESSION)
            .order_by("starts_at")
            .first()
        )
        has_future = Reservation.objects.filter(
            user=self.users["estudiante"],
            status=Reservation.Status.CONFIRMED,
            starts_at__gt=self.now,
        ).exists()
        if upcoming and not has_future and self.vehicles["estudiante"]:
            ReservationService.reserve(
                user=self.users["estudiante"],
                parking_lot=self.lots[1],
                vehicle=self.vehicles["estudiante"],
                starts_at=upcoming.starts_at,
                ends_at=upcoming.ends_at,
            )
            prepared.append(f"reserva confirmada para {upcoming.course}")
        visit_start = (self.now + timedelta(days=1)).replace(
            hour=9, minute=0, second=0, microsecond=0
        )
        if not Reservation.objects.filter(
            kind=Reservation.Kind.VISITOR, status=Reservation.Status.CONFIRMED
        ).exists():
            ReservationService.reserve(
                user=admin,
                parking_lot=self.lots[2],
                vehicle=None,
                starts_at=visit_start,
                ends_at=visit_start + timedelta(hours=2),
                guest_name="Dra. Ana Quesada (charla invitada)",
                guest_plate="VIS202",
            )
            prepared.append("visita autorizada para mañana")
        return prepared

    def _special_accounts(self, password):
        temporal = self.users["temporal"]
        if "temporal" in self.created_users:
            # La clave temporal debe diferir de la actual: se anula antes del restablecimiento.
            temporal.set_unusable_password()
            temporal.save(update_fields=["password"])
            PasswordService.reset(
                actor=self.users["administrador"],
                user_id=temporal.pk,
                temporary_password=password,
            )
        exalumno = self.users["exalumno"]
        if "exalumno" in self.created_users:
            exalumno.is_active = False
            exalumno.save(update_fields=["is_active"])

    def _summary(self, history, today):
        self.stdout.write(self.style.SUCCESS("Demo lista. Cuentas (ingresar con el correo):"))
        roles = {
            "estudiante": "Estudiante principal",
            "estudiante2": "Estudiante con vehículo dentro",
            "oficial": "Seguridad (3 parqueos)",
            "administrador": "Administración",
            "temporal": "Debe cambiar la clave al ingresar",
            "exalumno": "Cuenta desactivada",
        }
        for username, label in roles.items():
            self.stdout.write(f"  {self.users[username].email:<36} {label}")
        self.stdout.write(f"Historial: {history} reservas.")
        if today:
            self.stdout.write("Jornada preparada: " + "; ".join(today) + ".")
        self.stdout.write("Las contraseñas existentes no se modifican.")
