from django.core.exceptions import ValidationError
from dateutil.relativedelta import relativedelta
from django.utils.deconstruct import deconstructible

from datetime import datetime, timezone

from hotel_reservation.utilities.enumerables import ErrorType
from hotel_reservation.validators.general import _validate_general_date


@deconstructible
class Validator:

    def __call__(self, value: str) -> tuple[True, None]:
        __first_validation_result: tuple[bool, datetime] = _validate_general_date(value)
        
        __input_datetime_stamp: float = __first_validation_result[1].timestamp()
        
        __utc_now: datetime = datetime.now(timezone.utc)

        __one_day_later_stamp: float = (__utc_now + relativedelta(days=+1)).timestamp()
        __one_year_later_stamp: float = (__utc_now + relativedelta(years=+1)).timestamp()

        if not (__one_day_later_stamp <= __input_datetime_stamp <= __one_year_later_stamp):
            raise ValidationError(f"{ErrorType.SLIGHTLY_IMPORTANT.value}: Your check out date must be between one day later and one year later")
         
        return (True, None)
        