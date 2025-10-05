import random

secret_number = random.randint(1, 100)

print("Welcome to Guess the Number Game!")
print("Think of a number between 1 and 100.")

guess = ""

while guess != secret_number:
    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("Congratulations! You guessed it right!")

    elif guess > secret_number:
        if guess - secret_number <= 2:
            print("Very close! But a little high.")
        else:
            print("Too high! Try again.")

    elif guess < secret_number:
        if secret_number - guess <= 2:
            print("Very close! But a little low.")
        else:
            print("Too low! Try again.")

print("Game Over!")