import random

num_friends = int(
    input("Enter the number of friends joining (including you):\n")
)

if num_friends <= 0:
  print("No one is joining for the party")
else:
  print("Enter the name of every friend (including you), each on a new line:")
  friends = {}
  for _ in range(num_friends):
    name = input()
    friends[name] = 0

  total_amount = float(input("Enter the total amount:\n"))
  lucky_choice = input(
      'Do you want to use the "Who is lucky?" feature? Write Yes/No:\n'
  )

  if lucky_choice == "Yes":
    lucky_one = random.choice(list(friends.keys()))
    print(f"{lucky_one} is the lucky one!")
    if num_friends > 1:
      share = round(total_amount / (num_friends - 1), 2)
    else:
      share = 0
    for name in friends:
      friends[name] = 0 if name == lucky_one else share
  else:
    print("No one is going to be lucky")
    share = round(total_amount / num_friends, 2)
    for name in friends:
      friends[name] = share

  print(friends)