from random import randint

EASY_LEVEL_TURN = 10
HARD_LEVEL_TURN = 5

def check_answer(user_guess, actual_answer, turns):
    if user_guess > actual_answer:
        print("Your selected number is larger than the answer.")
        return turns -1
    elif user_guess < actual_answer:
        print("Your selected number is smaller than the answer.")
        return turns -1
    else:
        print(f"You got it right. The answer was {actual_answer}.")
        
def set_difficulty():
    level = input("Select difficulty. Type 'easy' or 'hard': ").lower()
    if level == 'easy':
        return EASY_LEVEL_TURN
    else:
        return HARD_LEVEL_TURN
    
def game():
    print("Welcome to the Guessing Game!")
    print("I am thinking of a number between 1 and 100")
    answer = randint(1, 100)
    print(f"Psst, The number I am thinking is {answer}")
    
    turns = set_difficulty()
    guess = 0
    while guess != answer:
        print(f"You have {turns} remaining.")
        guess = int(input("Enter a number between 1 and 100: "))
        turns = check_answer(guess, answer, turns)
        if turns == 0:
            print("You have ran out of guesses")
            return
        
game()