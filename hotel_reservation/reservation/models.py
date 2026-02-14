from django.db import models
from django.utils import timezone
from django.db import transaction
from django.db.models import Sum

from uuid import uuid8

from hotel_reservation.validators import cart_total_price_validator, cart_discount_price_validator, cart_final_price_validator, check_in_date_validator, check_out_date_validator, payment_price_validator, discount_precentage_validator, discount_expired_date_validator, reserve_total_price_validator
from hotel_reservation.utilities.enumerables import CartStatus, PaymentMethod
from hotel_reservation.utilities.value_generator.discount_id_generator import generate_discount_id
from user_management.models import CustomUser
from hotel_management.models import Room
from hotel_reservation.utilities.enumerables import RoomStatus, ReserveStatus, ErrorType


# Create your models here.
class Cart(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    custom_user_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE, blank=False, null=False)

    total_price = models.FloatField(
        default=0.0,
        validators=[
            cart_total_price_validator.Validator(180000000.0, 10.0)
        ],
        editable=False,
        blank=False, null=False,
    )

    discount_price = models.FloatField(
        default=0.0,
        validators=[
            cart_discount_price_validator.Validator(162000000.0, 1.0)
        ],
        editable=False,
        blank=False, null=False,
    )

    final_price = models.FloatField(
        default=0.0,
        validators=[
            cart_final_price_validator.Validator(180000000.0, 1.0)
        ],
        editable=False,
        blank=False, null=False,
    )

    status = models.CharField(choices=CartStatus, blank=False, null=False)


    class Meta:
        indexes = [
            models.Index(fields=['status', 'final_price']),
        ]


class Reserve(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    room_id = models.ForeignKey(Room, on_delete=models.CASCADE, blank=False, null=False)

    cart_id = models.ForeignKey(Cart, on_delete=models.CASCADE, blank=False, null=False)

    check_in_date = models.DateField(
        validators=[
            check_in_date_validator.Validator()
        ],
        blank=False, null=False,
    )

    check_out_date = models.DateField(
        validators=[
            check_out_date_validator.Validator()
        ],
        blank=False, null=False,
    )

    total_price = models.FloatField(
        validators=[
            reserve_total_price_validator.Validator(30000000.0, 10.0)
        ],
        editable=False,
        blank=False, null=False,
    )

    status = models.CharField(choices=ReserveStatus, blank=False, null=False)


    class Meta:
        indexes = [
            models.Index(fields=['check_out_date']),
            models.Index(fields=['total_price']),
        ]
    

    def save(self, *args, **kwargs):
        from hotel_management.models import Room

        with transaction.atomic():

            room = Room.objects.select_for_update().get(pk=self.room_id_id)

            days_count = (self.check_out_date - self.check_in_date).days
            if days_count <= 0:
                raise ValueError("check_out_date must be after check_in_date")

            self.total_price = room.price_per_night * days_count

            if self.status not in (
                ReserveStatus.EXPIRED.value,
                ReserveStatus.ARCHIVED.value,
            ):
                room.status = RoomStatus.RESERVED.value
                room.save(update_fields=["status"])

            is_create = self._state.adding

            super().save(*args, **kwargs)

            if is_create:
                cart = self.cart_id
                cart.total_price += self.total_price
                cart.save(update_fields=["total_price"])
    

class Discount(models.Model):
    code = models.CharField(primary_key=True, default=generate_discount_id, editable=False)

    precentage = models.PositiveSmallIntegerField(
        validators=[
            discount_precentage_validator.Validator(90, 1)
        ],
        blank=False, null=False,
    )

    expired_date = models.DateField(
        validators=[
            discount_expired_date_validator.Validator()
        ],
        blank=False, null=False,
    )

    expire_status = models.BooleanField(editable=False, blank=False, null=False)


    class Meta:
        indexes = [
            models.Index(fields=['precentage']),
            models.Index(fields=['expired_date']),
        ]


class Payment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid8, editable=False)

    reserve_id = models.ForeignKey(Reserve, on_delete=models.CASCADE, blank=False, null=False)

    method = models.CharField(choices=PaymentMethod, blank=False, null=False)

    price = models.FloatField(
        validators=[
            payment_price_validator.Validator(180000000.0, 1.0)
        ],
        blank=False, null=False,
    )

    datetime = models.DateTimeField(default=timezone.now, editable=False, blank=False, null=False)

    did_approve = models.BooleanField(blank=False, null=False)


    class Meta:
        indexes = [
            models.Index(fields=['method']),
            models.Index(fields=['datetime']),
        ]
    


    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.did_approve:
            return

        with transaction.atomic():

            reserve = Reserve.objects.exclude(
                status__in=[ReserveStatus.ARCHIVED, ReserveStatus.EXPIRED]
            ).filter(id=self.reserve_id).first()

            if not reserve:
                return

            full_sum = Payment.objects.filter(
                reserve_id=self.reserve_id,
                did_approve=True
            ).aggregate(total=Sum("price"))["total"] or 0

            if full_sum >= reserve.total_price:
                reserve.status = ReserveStatus.FULL_PAYMENT
            else:
                reserve.status = ReserveStatus.PREPAYMENT

            reserve.save(update_fields=["status"])

