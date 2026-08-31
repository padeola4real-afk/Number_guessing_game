def get_guess():

    while True:
        user_input = input("guess a number ")
        print()

        try:
            valid_input = int(user_input)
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
