from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator
from phonenumber_field.modelfields import PhoneNumberField

from uuid import uuid8

from user_management.utilities.enumerables import UserRole
from hotel_reservation.validators import birth_date_validator
from hotel_reservation.validators import city_names_validator
from hotel_reservation.validators import national_identification_number_validator


# Create your models here.
class CustomUser(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    role = models.CharField(choices=UserRole, db_index=True, blank=False, null=False)

    REQUIRED_FIELDS = ("role",)


class CommonPersonalInformation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    first_name = models.CharField(
        max_length=20, blank=False, null=False, 
        validators=[MinLengthValidator(2, "First name at least must has 2 characters")]
    )

    last_name = models.CharField(
        max_length=20, blank=False, null=False,
        validators=[MinLengthValidator(3, "Last name at least must has 3 characters")]
    )

    birth_date = models.DateField(
        validators=[birth_date_validator.Validator(18, 99)],
        blank=False, null=False,
    )
    
    birth_city = models.CharField(
        validators=[city_names_validator.Validator()],
        blank=False, null=False,
    )

    identity_card_number = models.CharField(
        max_length=88,
        validators=[
            MinLengthValidator(3, "identity card number at least must has 9 characters"),
            national_identification_number_validator.Validator()
        ],
        blank=False, 
        null=False
    )

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)


    class Meta:
        indexes = [
            models.Index(fields=['identity_card_number']),
            models.Index(fields=['birth_city'])
        ]


class UserPersonalInformation(models.Model):
    custom_user_id = models.OneToOneField(CustomUser, models.CASCADE, primary_key=True)

    common_personal_information_id = models.ForeignKey(CommonPersonalInformation, models.CASCADE, blank=False, null=False)

    phone_number = PhoneNumberField(blank=False, null=False)

    email_address = models.EmailField(blank=False, null=True)

    verified = models.BooleanField(blank=False, null=False, editable=False)

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)


    class Meta:
        indexes = [
            models.Index(fields=['verified', 'phone_number']),
        ]


class CompanionInformation(models.Model):
    from reservation.models import Reserve

    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    common_personal_information_id = models.ForeignKey(CommonPersonalInformation, on_delete=models.CASCADE, blank=False, null=False)
    reserve_id = models.ForeignKey(Reserve, on_delete=models.CASCADE, blank=False, null=False)

    verified = models.BooleanField(blank=False, null=False, editable=False)

    class Meta:
        indexes = [
            models.Index(fields=['verified']),
        ]

        constraints = [
            models.UniqueConstraint(
                fields=["common_personal_information_id", "reserve_id"],
                name="unique_common_personal_information_reserve"
            )
        ]
