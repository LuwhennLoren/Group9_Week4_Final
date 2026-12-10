"""Create a small, repeatable local demo: three accounts and the campus parking layout."""

from django.contrib.auth import get_user_model, password_validation
from django.core.management.base import BaseCommand

from accounts.constants import COURSES
from parking.layout import apply_layout
from parking.models import ParkingArea, ParkingSettings, ParkingSpace, Vehicle

User = get_user_model()


class Command(BaseCommand):
    help = "Create three local demo accounts and the parking map."

    def handle(self, *args, **options):
        ParkingSettings.load()
        apply_layout(ParkingArea, ParkingSpace)

        accounts = (
            {
                "email": "ramon.delacruz.cpms@gmail.com",
                "password": "Ramon-Admin2026!",
                "full_name": "Ramon Dela Cruz",
                "role": User.Role.ADMIN,
                "id_number": "ADM-0001",
                "department": "Campus Administration",
                "year_level": "",
                "vehicle": None,
                "is_admin": True,
            },
            {
                "email": "maria.consolacion.cpms@gmail.com",
                "password": "Maria-Parking2026!",
                "full_name": "Maria Consolacion",
                "role": User.Role.STUDENT,
                "id_number": "2021-00123",
                "department": COURSES[3],
                "year_level": User.YearLevel.FIRST,
                "vehicle": {
                    "plate_number": "123 ABC",
                    "vehicle_type": Vehicle.VehicleType.MOTORCYCLE,
                    "color": "Blue",
                    "brand_model": "Honda Click 125",
                },
                "is_admin": False,
            },
            {
                "email": "elena.villanueva.cpms@gmail.com",
                "password": "Elena-Faculty2026!",
                "full_name": "Elena Villanueva",
                "role": User.Role.FACULTY,
                "id_number": "FAC-0457",
                "department": "College of Engineering",
                "year_level": "",
                "vehicle": {
                    "plate_number": "NBK 4521",
                    "vehicle_type": Vehicle.VehicleType.CAR,
                    "color": "Silver",
                    "brand_model": "Toyota Vios",
                },
                "is_admin": False,
            },
        )

        for data in accounts:
            user, _ = User.objects.get_or_create(
                email=data["email"],
                defaults={
                    "full_name": data["full_name"],
                    "role": data["role"],
                    "id_number": data["id_number"],
                    "department": data["department"],
                    "year_level": data["year_level"],
                },
            )
            user.full_name = data["full_name"]
            user.role = data["role"]
            user.id_number = data["id_number"]
            user.department = data["department"]
            user.year_level = data["year_level"]
            user.account_status = User.AccountStatus.APPROVED
            user.is_staff = data["is_admin"]
            user.is_superuser = data["is_admin"]
            password_validation.validate_password(data["password"], user)
            user.set_password(data["password"])
            user.save()

            vehicle = data["vehicle"]
            if vehicle:
                Vehicle.objects.update_or_create(
                    plate_number=vehicle["plate_number"],
                    defaults={
                        "owner": user,
                        "owner_name": "",
                        "category": data["role"],
                        "vehicle_type": vehicle["vehicle_type"],
                        "color": vehicle["color"],
                        "brand_model": vehicle["brand_model"],
                        "is_active": True,
                    },
                )

        self.stdout.write(self.style.SUCCESS("Local demo accounts and parking layout are ready."))