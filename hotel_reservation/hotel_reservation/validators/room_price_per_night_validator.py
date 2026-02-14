from django.utils.deconstruct import deconstructible
from django.core.exceptions import ValidationError

from hotel_reservation.validators.general import _validate_general_float
from hotel_reservation.utilities.enumerables import ErrorType


@deconstructible
class Validator:
    def __init__(self, less_or_equal_than: float, greater_or_equal_than: float):
        self.__less_or_equal_than = less_or_equal_than
        self.__greater_or_equal_than = greater_or_equal_than
    

    def __call__(self, value: float) -> tuple[True, None]:
        __is_valid: tuple[bool, None] = _validate_general_float(value, self.__less_or_equal_than, self.__greater_or_equal_than)

        if not __is_valid[0]:
            raise ValidationError(f"{ErrorType.SLIGHTLY_IMPORTANT.value}: The room price per night must be between {self.__less_or_equal_than} and {self.__greater_or_equal_than}")
        
        return (True, None)


    def __eq__(self, other: Validator):
        if not isinstance(other, self.__class__):
            return NotImplemented
        
        return (
            self.__less_or_equal_than == other.__less_or_equal_than and
            self.__greater_or_equal_than == other.__greater_or_equal_than
        )
