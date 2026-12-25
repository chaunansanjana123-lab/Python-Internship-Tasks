import random

print("=== Rock Paper Scissors ===")
print("1. Rock")
print("2. Paper")
print("3. Scissors")

user = int(input("Apni choice dalo (1/2/3): "))
computer = random.randint(1, 3)

choices = {1: "Rock", 2: "Paper", 3: "Scissors"}
print("Tumne chuna:", choices[user])
print("Computer ne chuna:", choices[computer])

if user == computer:
    print("Draw ho gaya!")
elif (user == 1 and computer == 3) or (user == 2 and computer == 1) or (user == 3 and computer == 2):
    print("Tum jeet gayi! 🎉")
else:
    print("Computer jeet gaya!")