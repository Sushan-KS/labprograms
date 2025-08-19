import random

# pick a random secret number between 1 and 100
secret = random.randint(1, 100)

attempts = 0
guess = None

print("🎯 Welcome to the Number Guessing Game!")
print("I have chosen a number between 1 and 100. Try to guess it!")

while guess != secret:
    guess = int(input("Enter your guess: "))
    attempts += 1
    
    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
    else:
        print(f"✅ Correct! The number was {secret}.")
        print(f"You guessed it in {attempts} attempts.")
