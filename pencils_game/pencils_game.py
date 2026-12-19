import random

while True:
  raw = input("How many pencils would you like to use:\n")
  if not raw.isdigit():
    print("The number of pencils should be numeric")
    continue
  pencils = int(raw)
  if pencils == 0:
    print("The number of pencils should be positive")
    continue
  break

players = ("John", "Jack")
while True:
  current_player = input(
      f"Who will be the first ({players[0]}, {players[1]}):\n"
  )
  if current_player in players:
    break
  print(f"Choose between '{players[0]}' and '{players[1]}'")

while pencils > 0:
  print("|" * pencils)
  if current_player == "Jack":
    print("Jack's turn:")
    if pencils == 1:
      taken = 1
    elif pencils % 4 == 0:
      taken = 3
    elif pencils % 4 == 3:
      taken = 2
    elif pencils % 4 == 2:
      taken = 1
    else:
      taken = random.randint(1, 3)
    print(taken)
  else:
    print("John's turn!")
    while True:
      move = input()
      if move not in ("1", "2", "3"):
        print("Possible values: '1', '2' or '3'")
        continue
      taken = int(move)
      if taken > pencils:
        print("Too many pencils were taken")
        continue
      break

  pencils -= taken
  current_player = "Jack" if current_player == "John" else "John"

print(f"{current_player} won!")