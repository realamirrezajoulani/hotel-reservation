# from re import compile

# pat = compile(r"^(?!BG)(?!GB)(?!NK)(?!KN)(?!TN)(?!NT)(?!ZZ)(?:[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z])(?:\s*\d\s*){6}([A-D]|\s)$")

# string_j = "AB123456E"

# if pat.match(string_j):
#     print("yes")
# else:
#     print("NO")

from hotel_reservation.utilities.value_generator.hotel_letter_generator import action_generate_letter

print(action_generate_letter())