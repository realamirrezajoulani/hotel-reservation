from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible

from hotel_reservation.utilities.enumerables import ErrorType


with open("./user_management/utilities/city_names.txt", "r") as f:
    CITY_NAMES: set[str] = set(f.read().splitlines())


@deconstructible
class Validator:
    def __call__(self, value: str) -> tuple[True, None]:
        if value.lower() not in CITY_NAMES:
            raise ValidationError(f"{ErrorType.SLIGHTLY_IMPORTANT.value}: Your city name isn't valid, Please check the name and try again")
        
        return (True, None)
