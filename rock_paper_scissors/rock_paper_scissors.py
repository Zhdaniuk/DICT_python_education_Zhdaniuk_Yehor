import random

user_name = input("Enter your name: ")
print(f"Hello, {user_name}")

score = 0
try:
    with open("rating.txt", "r", encoding="utf-8") as file:
        for line in file:
            parts = line.split()
            if len(parts) == 2 and parts[0] == user_name:
                score = int(parts[1])
                break
except FileNotFoundError:
    pass

raw_options = input().strip()
if raw_options:
    options = [opt.strip() for opt in raw_options.split(",")]
else:
    options = ["rock", "paper", "scissors"]

print("Okay, let's start")

while True:
    user_choice = input()
    if user_choice == "!exit":
        print("Bye!")
        break
    if user_choice == "!rating":
        print(f"Your rating: {score}")
        continue
    if user_choice not in options:
        print("Invalid input")
        continue

    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        print(f"There is a draw ({computer_choice})")
        score += 50
    else:
        idx = options.index(user_choice)
        others = options[idx + 1:] + options[:idx]
        beats_user = others[: len(others) // 2]

        if computer_choice in beats_user:
            print(f"Sorry, but the computer chose {computer_choice}")
        else:
            print(f"Well done. The computer chose {computer_choice} and failed")
            score += 100