import os
import random

name = input("Enter your name: > ")
print(f"Hello, {name}")

rating = 0
if os.path.exists("rating.txt"):
    with open("rating.txt", "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) == 2 and parts[0] == name:
                rating = int(parts[1])
                break

raw_options = input("> ").strip()
if raw_options:
    options = [opt.strip() for opt in raw_options.split(",") if opt.strip()]
else:
    options = ["rock", "paper", "scissors"]

print("Okay, let's start")

while True:
    user_choice = input("> ")
    if user_choice == "!exit":
        print("Bye!")
        break
    if user_choice == "!rating":
        print(f"Your rating: {rating}")
        continue
    if user_choice not in options:
        print("Invalid input")
        continue

    comp_choice = random.choice(options)
    if user_choice == comp_choice:
        print(f"There is a draw ({comp_choice})")
        rating += 50
        continue

    idx = options.index(user_choice)
    rotated = options[idx + 1:] + options[:idx]
    stronger = rotated[:len(rotated) // 2]

    if comp_choice in stronger:
        print(f"Sorry, but the computer chose {comp_choice}")
    else:
        print(f"Well done. The computer chose {comp_choice} and failed")
        rating += 100