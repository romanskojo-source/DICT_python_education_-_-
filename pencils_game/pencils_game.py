import random

print("How many pencils would you like to use:")
while True:
    raw = input("> ")
    if not raw.isdigit():
        print("The number of pencils should be numeric")
        continue
    pencils = int(raw)
    if pencils == 0:
        print("The number of pencils should be positive")
        continue
    break

print("Who will be the first (John, Jack):")
while True:
    current = input("> ")
    if current in ("John", "Jack"):
        break
    print("Choose between 'John' and 'Jack'")

while pencils > 0:
    print("|" * pencils)
    if current == "Jack":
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
            move = input("> ")
            if move not in ("1", "2", "3"):
                print("Possible values: '1', '2' or '3'")
                continue
            taken = int(move)
            if taken > pencils:
                print("Too many pencils were taken")
                continue
            break
    pencils -= taken
    current = "Jack" if current == "John" else "John"

print(f"{current} won!")