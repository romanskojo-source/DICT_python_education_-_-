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
        self.state = "action"
        self.prompt()

    def prompt(self):
        prompts = {
            "action": "\nWrite action (buy, fill, take, remaining, exit):\n",
            "buy": "\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:\n",
            "fill_water": "\nWrite how many ml of water you want to add:\n",
            "fill_milk": "Write how many ml of milk you want to add:\n",
            "fill_beans": "Write how many grams of coffee beans you want to add: ",
            "fill_cups": "Write how many disposable coffee cups you want to add: ",
        }
        if self.state in prompts:
            print(prompts[self.state], end="")

    def show_state(self):
        print("\nThe coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money")

    def process(self, user_input):
        if self.state == "action":
            if user_input == "buy":
                self.state = "buy"
            elif user_input == "fill":
                self.state = "fill_water"
            elif user_input == "take":
                print(f"\nI gave you {self.money}")
                self.money = 0
            elif user_input == "remaining":
                self.show_state()
            elif user_input == "exit":
                self.state = "exit"
                return
        elif self.state == "buy":
            if user_input != "back" and user_input in self.RECIPES:
                w, m, b, price = self.RECIPES[user_input]
                if self.water < w:
                    print("Sorry, not enough water!")
                elif self.milk < m:
                    print("Sorry, not enough milk!")
                elif self.beans < b:
                    print("Sorry, not enough coffee beans!")
                elif self.cups < 1:
                    print("Sorry, not enough disposable cups!")
                else:
                    print("I have enough resources, making you a coffee!")
                    self.water -= w
                    self.milk -= m
                    self.beans -= b
                    self.cups -= 1
                    self.money += price
            self.state = "action"
        elif self.state == "fill_water":
            self.water += int(user_input)
            self.state = "fill_milk"
        elif self.state == "fill_milk":
            self.milk += int(user_input)
            self.state = "fill_beans"
        elif self.state == "fill_beans":
            self.beans += int(user_input)
            self.state = "fill_cups"
        elif self.state == "fill_cups":
            self.cups += int(user_input)
            self.state = "action"

        self.prompt()


machine = CoffeeMachine()
while machine.state != "exit":
    machine.process(input("> "))