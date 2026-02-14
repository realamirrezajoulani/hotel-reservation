from django.core.exceptions import ValidationError
from dateutil.relativedelta import relativedelta
from django.utils.deconstruct import deconstructible

from datetime import datetime, timezone

from hotel_reservation.utilities.enumerables import ErrorType
from hotel_reservation.validators.general import _validate_general_date


@deconstructible
class Validator:
    def __init__(self, minimum_age: int, maximum_age: int):
        self.__minimum_age = minimum_age
        self.__maximum_age = maximum_age
    

    def __call__(self, value: str) -> tuple[True, None]:
        __first_validation_result: tuple[bool, datetime] = _validate_general_date(value)
        
        __input_datetime_stamp: float = __first_validation_result[1].timestamp()

        __utc_now = datetime.now(timezone.utc)
        __earliest_valid_birth_date_stamp: float = (__utc_now - relativedelta(years=self.__minimum_age)).timestamp()
        __latest_valid_birth_date_stamp: float = (__utc_now - relativedelta(years=self.__maximum_age)).timestamp()

        if not __latest_valid_birth_date_stamp <= (__input_datetime_stamp) <= __earliest_valid_birth_date_stamp:
            raise ValidationError(f"{ErrorType.SLIGHTLY_IMPORTANT.value}: Your age is not between {__earliest_valid_birth_date_stamp} and {__latest_valid_birth_date_stamp}")
        
        return (True, None)
    

    def __eq__(self, other: Validator):
        if not isinstance(other, self.__class__):
            return NotImplemented
        
        return (
            self.__minimum_age == other.__minimum_age and 
            self.__maximum_age == other.__maximum_age
        )
        
