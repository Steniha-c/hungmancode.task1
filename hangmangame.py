import random

words = ["apple", "tiger", "chair", "robot", "plant"]
word = random.choice(words)

guessed = []
attempts = 6

while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print(display)

    if display == word:
        print("You won!")
        break

    guess = input("Guess a letter: ")
    guessed.append(guess)

    if guess not in word:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)

if attempts == 0:
    print("Game over! Word was:", word)
