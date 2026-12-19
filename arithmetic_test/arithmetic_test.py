import random

LEVELS = {
    "1": "simple operations with numbers 2-9",
    "2": "integral squares of 11-29",
}

while True:
    print("Which level do you want? Enter a number:")
    print(f"1 - {LEVELS['1']}")
    print(f"2 - {LEVELS['2']}")
    level = input("> ")
    if level in LEVELS:
        break
    print("Incorrect format.")

score = 0

for _ in range(5):
    if level == "1":
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        if op == "+":
            expected = a + b
        elif op == "-":
            expected = a - b
        else:
            expected = a * b
        task = f"{a} {op} {b}"
    else:
        num = random.randint(11, 29)
        expected = num * num
        task = str(num)

    print(task)
    while True:
        try:
            answer = int(input("> "))
            break
        except ValueError:
            print("Incorrect format.")

    if answer == expected:
        print("Right!")
        score += 1
    else:
        print("Wrong!")

print(f"Your mark is {score}/5. Would you like to save the result? Enter yes or no.")
save_choice = input("> ")
if save_choice in ("yes", "YES", "y", "Yes"):
    name = input("What is your name?\n> ")
    with open("results.txt", "a", encoding="utf-8") as file:
        file.write(f"{name}: {score}/5 in level {level} ({LEVELS[level]}).\n")
    print('The results are saved in "results.txt".')