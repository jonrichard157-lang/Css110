#define variables
import random
keep_playing = "yes"

# The main game loop

while keep_playing == "yes": 
    secret_number = random.randint(1, 100)

    guess_count = 0
    guess = -1

    while guess != secret_number:
        guess = int(input("guess the number: "))
        guess_count = guess_count + 1

        if guess < secret_number:
            print("higher")
        elif guess > secret_number:
            print("lower")
        else:
            print("you guessed it!")

    print(f"you got it in {guess_count} guesses!")

    keep_playing = input("do you want to play again (yes/no)? ")
