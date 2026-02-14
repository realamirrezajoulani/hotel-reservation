from django.core.exceptions import ValidationError
from dateutil.relativedelta import relativedelta
from django.utils.deconstruct import deconstructible

from datetime import datetime, timezone, date

from hotel_reservation.utilities.enumerables import ErrorType
from hotel_reservation.validators.general import _validate_general_date


@deconstructible
class Validator:

    def __call__(self, value: date) -> tuple[True, None]:
        __first_validation_result: tuple[bool, datetime] = _validate_general_date(str(value))
        
        __input_datetime_stamp: float = __first_validation_result[1].timestamp()
        
        __utc_now: datetime = datetime.now(timezone.utc)

        __two_day_later_stamp: float = (__utc_now + relativedelta(days=+2)).timestamp()
        __two_month_later_stamp: float = (__utc_now + relativedelta(months=+2)).timestamp()

        if not (__two_day_later_stamp <= __input_datetime_stamp <= __two_month_later_stamp):
            raise ValidationError(f"{ErrorType.SLIGHTLY_IMPORTANT.value}: Your check out date must be between one month later and two month later")
        
        return (True, None)
        