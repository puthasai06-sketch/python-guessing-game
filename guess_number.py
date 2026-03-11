import random

print("Welcome to the Number Guessing Game")

number = random.randint(1, 10)

while True:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess == number:
        print("Correct! You guessed the number.")
        break
    elif guess < number:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")