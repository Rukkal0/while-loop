import random
secret_number = random.randint(1, 10)
attempts = 0
while True:
    guess = int(input("Guess a number between 1 and 10: "))
    attempts += 1
    if guess < secret_number:
        print("Guess higher")
    elif guess > secret_number:
        print("Guess lower")
    else:
        print(f"Correct! You guessed the number in {attempts} attempts.")
        break
