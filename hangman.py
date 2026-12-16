
import random

words = ["apple", "mango", "tiger", "grape", "chair"]

word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_guesses:

    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("Congratulations! You won!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter only.")

    elif guess in guessed_letters:
        print("You already guessed this letter.")

    else:
        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")
            print("Remaining chances:", max_guesses - wrong_guesses)

if wrong_guesses == max_guesses:
    print("\nGame Over!")
    print("The correct word was:", word)
