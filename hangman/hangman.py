import random
import string


def play_game():
  words = ["python", "java", "javascript", "php"]
  word = random.choice(words)
  display = ["-"] * len(word)
  guessed_letters = set()
  lives = 8

  while lives > 0 and "-" in display:
    print()
    print("".join(display))
    letter = input("Input a letter: ")

    if len(letter) != 1:
      print("You should input a single letter")
      continue
    if letter not in string.ascii_lowercase:
      print("Please enter a lowercase English letter")
      continue
    if letter in guessed_letters:
      print("You've already guessed this letter")
      continue

    guessed_letters.add(letter)

    if letter in word:
      for i, ch in enumerate(word):
        if ch == letter:
          display[i] = letter
    else:
      print("That letter doesn't appear in the word")
      lives -= 1

  print()
  if "-" not in display:
    print(f"You guessed the word {word}!")
    print("You survived!")
  else:
    print("You lost!")


print("HANGMAN")
while True:
  choice = input('Type "play" to play the game, "exit" to quit: ')
  if choice == "play":
    play_game()
  elif choice == "exit":
    break