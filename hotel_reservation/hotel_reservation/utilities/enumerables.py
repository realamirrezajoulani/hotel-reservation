from enum import StrEnum

from django.db.models import TextChoices


class ErrorType(StrEnum):
    ELEMENTARY = "elementary"
    SLIGHTLY_IMPORTANT = "slightly important"
    URGENT = "urgent"


class RoomStatus(TextChoices):
    AVAILABLE = "available", "Available"
    IN_CLEAN = "in_clean", "In clean"
    RESERVED = "reserved", "Reserved"
    NON_AVAILABLE = "non_available", "Non available"


class CartStatus(TextChoices):
    CREATED = "created", "Created"
    IN_PAYMENT = "in_payment", "In payment"
    FULL_PAYMENT = "full_payment", "Full payment"
    ARCHIVED = "archived", "Archived"


class ReserveStatus(TextChoices):
    CREATED = "created", "Created"
    PREPAYMENT = "prepayment", "Prepayment"
    FULL_PAYMENT = "full_payment", "Full payment"
    EXPIRED = "expired", "Expired"
    ARCHIVED = "archived", "Archived"


class PaymentMethod(TextChoices):
    ONLINE = "online", "Online"
    E_WALLET = "e-wallet", "Electronic wallet"
    BANK_TRANSFER = "bank_transfer", "Bank transfer"
    CASH = "cash", "Cash"
    OTHER = "other", "Other"
