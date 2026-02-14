from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible

from re import compile
from typing import Pattern

from hotel_reservation.utilities.enumerables import ErrorType


@deconstructible
class Validator:
    def __init__(self):
        self.__pattern: Pattern[str] = compile(r"^(?!BG)(?!GB)(?!NK)(?!KN)(?!TN)(?!NT)(?!ZZ)(?:[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z])(?:\s*\d\s*){6}([A-D]|\s)$")


    def __call__(self, value: str) -> tuple[True, None]:
        if self.__pattern.match(value):
            return (True, None)
        else:
            raise ValidationError(f"{ErrorType.SLIGHTLY_IMPORTANT.value}: Your entered NINO is invalid, Please check the NINO and try again")
