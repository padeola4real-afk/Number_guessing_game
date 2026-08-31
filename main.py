from random import randint
from utils import get_guess, show_feedback, calculate_score

def main():
    print("welcome to Number guessing game")

    choice_lower = ""    
    while choice_lower != "n":

        play_range, max_attempts, score_multiplier = select_difficulty() 

        result = play_round(play_range, max_attempts)

        print(show_summary(result, score_multiplier))
        print()

        choice_lower = input("would you like to play again? (y/n) \n").lower()

    print("See you soon")





def select_difficulty():

    print("1. Easy\n2. Medium\n3. Hard")
    print()
    
    while True:

        user_input = input("Enter choosing difficulty ")
        print()

        try:
            user_input = int(user_input)

        except ValueError:
            print("Invalid input -- Try again")
            print()
            continue

        if user_input in (1, 2, 3):
            break

        print("Invalid Input\nTry Again")
        print()

        

    match user_input:
        case 1:
            return (50, 10, 100)

        case 2:
            
            return (100, 7, 150)

        case 3:
        
            return (200, 5, 200)




def play_round(play_range, max_attempts):

    attempt_used = 0
    won = False 
    secret_number = randint(1, play_range)

    print(f"I am thinking of a number between 1 to {play_range}\n")

    while attempt_used < max_attempts and not won:

        guessed_number = get_guess()
        attempt_used += 1

        if guessed_number == secret_number:
            won = True
        
        show_feedback(secret_number, guessed_number, attempt_used, max_attempts)
       
    return {
        "max_attempts" : max_attempts,
        "attempt_used" : attempt_used,
        "won" : won,
        "secret_number" : secret_number
    } 





def show_summary(result, score_multiplier):

    max_attempts = result["max_attempts"]
    attempt_used = result["attempt_used"]

    if result["won"]:

        score = calculate_score(attempt_used, max_attempts, score_multiplier)
        return f"Congratulation! You win! \nYour score: {score} points"
    
    else:
        score = 0
        return f"All attempts used! TRY AGAIN\nSecret Number is {result['secret_number']}\nYour score: {score} points"



    

if __name__ == "__main__":
    main()


  


