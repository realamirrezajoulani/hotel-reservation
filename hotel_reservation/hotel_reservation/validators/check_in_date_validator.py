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
        __today_utc_stamp: float = datetime.now(timezone.utc).timestamp()
        __one_month_later_stamp: float = (datetime.now(timezone.utc) + relativedelta(months=+1)).timestamp()

        if not (__today_utc_stamp <= __input_datetime_stamp <= __one_month_later_stamp):
            raise ValidationError(f"{ErrorType.SLIGHTLY_IMPORTANT.value}: Your check in date must be between today and one month later")
         
        return (True, None)
