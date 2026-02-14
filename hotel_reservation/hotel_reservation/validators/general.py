from datetime import datetime
from django.core.exceptions import ValidationError

from hotel_reservation.utilities.enumerables import ErrorType


def _validate_general_date(date: str) -> tuple[True, datetime]:
    try:
        date: datetime = datetime.strptime(date, "%Y-%m-%d")
    except Exception as e:
        raise ValidationError(f"{ErrorType.ELEMENTARY.value}: {str(e)}")
        
    return (True, date)


def _validate_general_datetime(datetime: str) -> tuple[True, datetime]:
    try:
        datetime: datetime = datetime.strptime(datetime, "%Y-%m-%d %H:%M:%S")
    except Exception as e:
        raise ValidationError(f"{ErrorType.ELEMENTARY.value}: {str(e)}")

    return (True, datetime)


def _validate_general_integer(number: int, less_or_equal_than: int, greater_or_equal_than: int) -> tuple[bool, None]:
    if not (isinstance(number, int) and isinstance(less_or_equal_than, int) and isinstance(greater_or_equal_than, int)):
        raise ValidationError(f"{ErrorType.URGENT.value}: System must pass the arguments with integer type")
    
    __result: bool = less_or_equal_than >= number >= greater_or_equal_than

    return (__result, None)


def _validate_general_float(number: float, less_or_equal_than: float, greater_or_equal_than: float) -> tuple[bool, None]:
    if not (isinstance(number, float) and isinstance(less_or_equal_than, float) and isinstance(greater_or_equal_than, float)):
        raise ValidationError(f"{ErrorType.URGENT.value}: System must pass the arguments with float type")
    
    __result: bool = less_or_equal_than >= number >= greater_or_equal_than

    return (__result, None)
