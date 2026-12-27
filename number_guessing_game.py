import random

keep_playing = True

def get_valid_guess():

    while True:
                
        try:
            guess = input("What is the secret number? ")
            guess = int(guess)

            

            if guess < 0:
                print("Guess out of range")

            elif guess > 99:
                print("Guess out of range")

            else:
                return guess

        except ValueError:
            print("Invalid input")
            print()
            print("Enter a valid number")


while keep_playing:

    score = 0

    secret_number = random.randint(0, 99)
    #print(secret_number)
    

    attempts = 0

    while attempts < 10:

        print(f"Attempts {attempts + 1} of 10.")

        guess = get_valid_guess()
        attempts += 1

        difference = abs(secret_number - guess)


        if difference <= 5 and guess != secret_number:
            print("Very Close!")

        elif difference <= 15 and guess != secret_number:
            print("Getting close!")

        elif difference <= 30 and guess != secret_number:
            print("Getting Warmer")

        elif difference <= 99 and guess != secret_number:
            print("Far away!")

        if guess > secret_number:
            print("Too High")

        elif guess < secret_number:
            print("Too Low")
            print()

        elif guess == secret_number:
            print(f"{guess} is the correct number")
            score = 100 - ((attempts - 1) * 10)
            print(f"Score: {score} points")
            break
        print()
    

        if guess != secret_number and attempts >= 10:
            print("No more attempts! Game Over")
        print()

        
    user_decision = input("Do you wish to keep play? Yes or No? ").lower()
    print()

    while user_decision != "yes" and user_decision != "no":
            print("Invalid input, try again!")
            print()
            
            user_decision = input("Do you wish to keep play? Yes or No? ").lower()

    if user_decision == "no":
        print("Goodbye!")
        keep_playing = False

    
        
