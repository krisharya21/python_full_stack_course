# number guessing game using loops and random module in python ->
'''
import random
num = 1

print("Welcome to the number guessing game. we have a number that needs to be guessed. you have 10 attempts.")
print("The secret number is between 1 and 50")
secret_number = random.randint(1, 50) # generate a random number between 1 and 50
attempts = 10
is_guess_correct = False

while num <= 10:
    print(f"You have {attempts} attempts left.")
    user_number = int(input("Enter your guess: "))
    if user_number == secret_number:
        print("Congrats! your guess is correct!")
        is_guess_correct = True
        break
    else:
        if user_number < secret_number:
            higher_or_lower = "higher"
        else:
            higher_or_lower = "lower"
    print(f"Your guess is wrong! Try {higher_or_lower} number")

    num += 1
    attempts -= 1

if not is_guess_correct:
    print("Bad luck! you have exhausted all your attempts and couldn't guess the number.")
print(f"The secret number was {secret_number}. Game over!!")
'''