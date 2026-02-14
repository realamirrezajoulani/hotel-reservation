from hotel_reservation.utilities.value_generator.general import _generate_short_id


def generate_room_id() -> str:
    return _generate_short_id(4)
