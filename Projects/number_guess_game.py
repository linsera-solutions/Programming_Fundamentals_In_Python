
import random

# Generate a random number
secret_number = random.randint(1, 20)

# Initialize attempts counter
attempts = 0

print("Welcome to Number Guessing Game!")
print("I have selected a number between 1 and 20.")

# Game loop
while True:

    guess = int(input("Enter your guess: "))

    # Count attempts
    attempts += 1

    if guess < secret_number:
        print("Too Low! Try a higher number.")

    elif guess > secret_number:
        print("Too High! Try a lower number.")

    else:
        print("Congratulations! You guessed the correct number.")
        break

# Display attempts
print("Total attempts:", attempts)
print("Game Over!")
