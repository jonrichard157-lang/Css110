#define variables

keep_the_game = "yes"
secret_word = "bear"

#continue the game loop

while keep_the_game == "yes":

    guess = ""
    attempts = 0 
#Welcome message and hint

    print("welcome to the word puzzle game! try to guess the secret word.")
    print()
    print("your hint is:", "_" * len(secret_word)   )

    #the logic of the game
    #guess the word and check if it's correct, if not give feedback on which letters are correct and in the right position (uppercase), which letters are correct but in the wrong position (lowercase), and which letters are not in the word at all (underscore)

    while guess != secret_word:
        guess = input("guess the word: ").lower()
        attempts += 1

        if len(guess) != len(secret_word):
            print("The word should be", len(secret_word), "letters long. Try again.")
            continue

        result = ""

        for i in range(len(secret_word)):
            #when the letter is in the correct position, make it uppercase, when it's in the word but in the wrong position, make it lowercase, and when it's not in the word at all, make it an underscore
            if guess[i] == secret_word[i]:
                result += guess[i].upper()
                
#whem the letter is in the word but in the wrong position, make it lowercase
            elif guess[i] in secret_word:
                result += guess[i].lower()

#when the letter is not in the word at all, make it an underscore

            else:
                result += "_"

#finesh the game and show the result of the guess

        print("the word is:", result)

        if guess == secret_word:
            print("you guessed it!")
            print(f"you took it in {attempts} attempts.")

#keep playing the game if the user wants to play again

    keep_the_game = input("do you want to play again (yes/no)? ").lower()   
        



