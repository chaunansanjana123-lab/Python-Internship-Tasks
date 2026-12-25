import random
import string

print("=== Password Generator ===")
length = int(input("Password kitna lamba chahiye? (jaise 12): "))

letters = string.ascii_letters
numbers = string.digits
symbols = "!@#$%^&*"

all_chars = letters + numbers + symbols
password = ""

for i in range(length):
    password = password + random.choice(all_chars)

print("Tumhara Password hai:", password)