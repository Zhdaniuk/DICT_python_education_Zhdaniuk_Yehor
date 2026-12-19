import random

LEVEL_DESCRIPTIONS = {
    "1": "simple operations with numbers 2-9",
    "2": "integral squares of 11-29",
}

while True:
    print("Which level do you want? Enter a number:")
    print(f"1 - {LEVEL_DESCRIPTIONS['1']}")
    print(f"2 - {LEVEL_DESCRIPTIONS['2']}")
    level = input()
    if level in LEVEL_DESCRIPTIONS:
        break
    print("Incorrect format.")

score = 0

for _ in range(5):
    if level == "1":
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        print(f"{a} {op} {b}")
        if op == "+":
            correct = a + b
        elif op == "-":
            correct = a - b
        else:
            correct = a * b
    else:
        num = random.randint(11, 29)
        print(num)
        correct = num ** 2

    while True:
        try:
            answer = int(input())
            break
        except ValueError:
            print("Incorrect format.")

    if answer == correct:
        print("Right!")
        score += 1
    else:
        print("Wrong!")

save = input(f"Your mark is {score}/5. Would you like to save the result? Enter yes or no.\n")
if save in ("yes", "YES", "y", "Yes"):
    name = input("What is your name?\n")
    with open("results.txt", "a", encoding="utf-8") as file:
        file.write(f"{name}: {score}/5 in level {level} ({LEVEL_DESCRIPTIONS[level]}).\n")
    print('The results are saved in "results.txt".')