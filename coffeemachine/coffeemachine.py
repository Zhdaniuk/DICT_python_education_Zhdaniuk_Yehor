class CoffeeMachine:
    RECIPES = {
        "1": (250, 0, 16, 4),
        "2": (350, 75, 20, 7),
        "3": (200, 100, 12, 6),
    }

    def __init__(self):
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550
        self.state = "main"
        print("Write action (buy, fill, take, remaining, exit):")

    def handle_input(self, user_input):
        if self.state == "main":
            if user_input == "buy":
                self.state = "buy"
                print("\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:")
            elif user_input == "fill":
                self.state = "fill_water"
                print("\nWrite how many ml of water do you want to add:")
            elif user_input == "take":
                print(f"\nI gave you {self.money}\n")
                self.money = 0
                print("Write action (buy, fill, take, remaining, exit):")
            elif user_input == "remaining":
                self.print_state()
                print("Write action (buy, fill, take, remaining, exit):")
            elif user_input == "exit":
                self.state = "exit"
        elif self.state == "buy":
            if user_input != "back" and user_input in self.RECIPES:
                self.make_coffee(user_input)
            self.state = "main"
            print("\nWrite action (buy, fill, take, remaining, exit):")
        elif self.state == "fill_water":
            self.water += int(user_input)
            self.state = "fill_milk"
            print("Write how many ml of milk do you want to add:")
        elif self.state == "fill_milk":
            self.milk += int(user_input)
            self.state = "fill_beans"
            print("Write how many grams of coffee beans do you want to add:")
        elif self.state == "fill_beans":
            self.beans += int(user_input)
            self.state = "fill_cups"
            print("Write how many disposable cups of coffee do you want to add:")
        elif self.state == "fill_cups":
            self.cups += int(user_input)
            self.state = "main"
            print("\nWrite action (buy, fill, take, remaining, exit):")

    def make_coffee(self, choice):
        req_water, req_milk, req_beans, price = self.RECIPES[choice]
        if self.water < req_water:
            print("Sorry, not enough water!")
        elif self.milk < req_milk:
            print("Sorry, not enough milk!")
        elif self.beans < req_beans:
            print("Sorry, not enough coffee beans!")
        elif self.cups < 1:
            print("Sorry, not enough disposable cups!")
        else:
            print("I have enough resources, making you a coffee!")
            self.water -= req_water
            self.milk -= req_milk
            self.beans -= req_beans
            self.cups -= 1
            self.money += price

    def print_state(self):
        print("\nThe coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money\n")


machine = CoffeeMachine()
while machine.state != "exit":
    machine.handle_input(input())