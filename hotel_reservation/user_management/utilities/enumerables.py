from django.db.models import TextChoices
from django.utils.translation import gettext_lazy as _


class UserRole(TextChoices):
    GUEST = "guest", _("Guest")
    ROOM_CLEANER = "room_cleaner", _("Room cleaner")
    RECEPTIONIST = "receptionist", _("Receptionist")
    CHIEF_EXECUTIVE_OFFICER = "chief_executive_officer", _("CEO (Chief executive officer)")

