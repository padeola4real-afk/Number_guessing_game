def get_guess(play_range):

    while True:
        user_input = input("guess the number ")
        print()

        try:
            valid_input = int(user_input)

            if valid_input < 1 or valid_input > play_range:
                print("Action Block: Choose a number within the defined range")
                print()

            else :
                return valid_input

        except ValueError:
            print("Invalid Input: Try again\n")




def show_feedback(secret_number, guess_number, attempts_used, max_attempts):

    if secret_number == guess_number:
        print(f"Attempts {attempts_used}/{max_attempts} - Your Guessed Number is: {guess_number}")
        print(f"CORRECT! you got it in {attempts_used} attempts\n")
    
    else:


        if attempts_used == max_attempts :
            if secret_number > guess_number:
                print(f"Attempts {attempts_used}/{max_attempts} - Too low!")

            else :
                print(f"Attempts {attempts_used}/{max_attempts} - Too high!")

            print("All Attempts used --- GAME OVER\n")

        elif secret_number > guess_number:
            print(f"Attempts {attempts_used}/{max_attempts} - Enter your guess: {guess_number}")
            print("Too low! Try higher\n")

        else:
            print(f"Attempts {attempts_used}/{max_attempts} - Enter your guess: {guess_number}")
            print("Too high! Try lower\n")
            
    



def calculate_score(attempt_used, max_attempts, score_multiplier):

    score = (max_attempts - attempt_used + 1) * score_multiplier
    return score


def get_hint(secret_number):

    if secret_number % 2 == 0 :
        return (f"I am thinking of an even number between 1 to ")

    else:
        return (f"I am thinking of an odd number between 1 to ")