from datetime import timedelta, timezone
from django.db import models
from django.core.validators import MinLengthValidator
from django.core.exceptions import ValidationError
from django.utils import timezone as d_timezone
from django.db import transaction

from uuid import uuid8
from datetime import datetime

from hotel_reservation.validators import city_names_validator
from hotel_reservation.validators import star_rating_validator
from hotel_reservation.validators import room_bedrooms_count_validator
from hotel_reservation.validators import room_floor_validator
from hotel_reservation.validators import room_price_per_night_validator
from hotel_reservation.validators import room_size_validator
from hotel_reservation.validators import in_clean_forecast_time_validator
from hotel_reservation.utilities.value_generator.hotel_letter_generator import generate_letter
from hotel_reservation.utilities.value_generator.room_id_generator import generate_room_id
from hotel_reservation.utilities.enumerables import ErrorType, RoomStatus
from user_management.models import CustomUser


# Create your models here.
class Hotel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    city = models.CharField(
        validators=[city_names_validator.Validator()],
        blank=False, null=False,
    )

    address = models.CharField(
        max_length=255,
        validators=[
            MinLengthValidator(32, "Address at least must has 32 characters")
        ],
        blank=False, null=False,
    )

    star_rating = models.FloatField(
        validators=[
            star_rating_validator.Validator(5.0, 1.0)
        ],
        blank=False, null=False,
    )

    description = models.CharField(
        max_length=511,
        validators=[
            MinLengthValidator(16, "Description at least must has 16 characters")
        ],
        blank=False, null=True,
    )

    hotel_letter = models.CharField(
        default=generate_letter,
        unique=True,
        editable=False,
        blank=False, null=False,
    )

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)


    indexes = [
        models.Index(fields=['city']),
        models.Index(fields=['star_rating'])
    ]


class RoomType(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    title = models.CharField(
        max_length=32,
        validators=[
            MinLengthValidator(4)
        ],
        unique=True,
        blank=False,
        null=False,
    )

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)


    indexes = [
        models.Index(fields=['title']),
    ]


class Attribute(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    title = models.CharField(
        max_length=64,
        validators=[
            MinLengthValidator(4)
        ],
        unique=True,
        blank=False,
        null=False,
    )

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)


    indexes = [
        models.Index(fields=['title']),
    ]


class Room(models.Model):
    id = models.CharField(primary_key=True, default=generate_room_id, editable=False)

    hotel_id = models.ForeignKey(Hotel, on_delete=models.CASCADE, blank=False, null=False)

    room_type_id = models.ForeignKey(RoomType, on_delete=models.CASCADE, blank=False, null=False)

    size = models.PositiveSmallIntegerField(
        validators=[
            room_size_validator.Validator(200, 20)
        ],
        blank=False, null=False,
    )

    floor = models.PositiveSmallIntegerField(
        validators=[
            room_floor_validator.Validator(30, 1)
        ],
        blank=False, null=False,
    )

    bedrooms_count = models.PositiveSmallIntegerField(
        validators=[
            room_bedrooms_count_validator.Validator(5, 1)
        ],
        blank=False, null=False,
    )

    price_per_night = models.FloatField(
        validators=[
            room_price_per_night_validator.Validator(500000.0, 10.0)
        ],
        blank=False, null=False,
    )

    status = models.CharField(max_length=20, choices=RoomStatus, blank=False, null=False)

    description = models.CharField(
        max_length=255,
        validators=[
            MinLengthValidator(16)
        ],
        blank=False, null=True
    )

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)


    indexes = [
        models.Index(fields=['status', 'price_per_night']),
    ]


class RoomAttribute(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    room_id = models.ForeignKey(Room, on_delete=models.CASCADE, blank=False, null=False)
    attribute_id = models.ForeignKey(Attribute, on_delete=models.CASCADE, blank=False, null=False)

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["room_id", "attribute_id"],
                name="unique_room_attribute"
            )
        ]


class PreparingRoom(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    room_id = models.ForeignKey(Room, on_delete=models.CASCADE, blank=False, null=False)

    custom_user_id = models.ForeignKey(CustomUser, models.CASCADE, blank=False, null=False)

    in_clean_forecast_time = models.PositiveSmallIntegerField(
        default=15,
        validators=[
            in_clean_forecast_time_validator.Validator(180, 5)
        ],
        blank=False,
        null=False,
    )

    start_cleaning_datetime = models.DateTimeField(default=d_timezone.now, editable=False, blank=False, null=False)

    end_cleaning_datetime = models.DateTimeField(
        blank=False, null=True,
    )

    created_at = models.DateTimeField(editable=False, auto_now_add=True, blank=False, null=False)

    updated_at = models.DateTimeField(editable=False, auto_now=True, blank=False, null=False)

    indexes = [
        models.Index(fields=['start_cleaning_datetime']),
    ]


    def clean(self):
        super().clean()

        __end: datetime = self.end_cleaning_datetime
        if __end is None:
            return

        __start: datetime = self.start_cleaning_datetime

        if __start.tzinfo is None:
            __start = __start.replace(tzinfo=timezone.utc)
        else:
            __start = __start.astimezone(timezone.utc)

        if __end.tzinfo is None:
            __end = __end.replace(tzinfo=timezone.utc)
        else:
            __end = __end.astimezone(timezone.utc)

        __delta = __end - __start
        if not (timedelta(minutes=5) <= __delta <= timedelta(minutes=180)):
            raise ValidationError({
                "end_cleaning_datetime": f"{ErrorType.SLIGHTLY_IMPORTANT.value}: datetime must be 5 and 180 minutes after start cleaning datetime"
            })
    

    def save(self, *args, **kwargs):
        from hotel_management.models import Room

        with transaction.atomic():
            is_create = self._state.adding

            room = Room.objects.select_for_update().get(pk=self.room_id_id)

            if is_create:
                room.status = RoomStatus.IN_CLEAN.value
                room.save(update_fields=["status"])

            else:
                orig = self.__class__.objects.select_for_update().get(pk=self.pk)

                if orig.end_cleaning_datetime is None and self.end_cleaning_datetime is not None:
                    room.status = RoomStatus.AVAILABLE.value
                    room.save(update_fields=["status"])

            return super().save(*args, **kwargs)

