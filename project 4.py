import random

while True:
    input("Press Enter to roll the dice...")
    print("You got:", random.randint(1, 6))

    choice = input("Roll again? (y/n): ").lower()
    if choice != 'y':
        break