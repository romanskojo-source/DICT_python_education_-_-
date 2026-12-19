import random


def play_game():
    words = ['python', 'java', 'javascript', 'php']
    word = random.choice(words)
    display = list("-" * len(word))
    guessed = set()
    attempts = 8

    while attempts > 0:
        print()
        print("".join(display))
        letter = input("Input a letter: > ")
        if len(letter) != 1:
            print("You should input a single letter")
            continue
        if not ("a" <= letter <= "z"):
            print("Please enter a lowercase English letter")
            continue
        if letter in guessed:
            print("You've already guessed this letter")
            continue

        guessed.add(letter)

        if letter in word:
            for i, ch in enumerate(word):
                if ch == letter:
                    display[i] = letter
            if "-" not in display:
                print()
                print("".join(display))
                print(f"You guessed the word {word}!")
                print("You survived!")
                return
        else:
            print("That letter doesn't appear in the word")
            attempts -= 1

    print("You lost!")


print("HANGMAN")
while True:
    action = input('Type "play" to play the game, "exit" to quit: > ')
    if action == "play":
        play_game()
    elif action == "exit":
        break