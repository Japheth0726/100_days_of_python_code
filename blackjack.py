import random

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)
    
def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(u_score, c_score):
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "Opponent has a blackjack. You lose"
    elif u_score == 0:
        return "You have a Blackjack. You Win"
    elif u_score > 21:
        return "You went over 21, You lose"
    elif c_score > 21:
        return "Opponent went over 21, You win."
    elif u_score > c_score:
        return "You win"
    else:
        return "You lose"

def play_game():
    user_cards = []
    computer_cards = []
    computer_score = -1
    user_score = -1
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())


    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"User's cards: {user_cards}, current score: {user_score}")
        print(f"computer's first card: {computer_cards[0]}, current score: {computer_score}")
        if computer_score == 0 or user_score == 0 or user_score > 21:
            is_game_over =True
        else:
            should_deal = input("Do you wish to draw another card? Type 'y' or 'n': ").lower()
            if should_deal == 'y':
                user_cards.append(deal_card())
            else:
                is_game_over = True
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))
while input("Do you wish to play a game of Blackjack? Type 'y' or 'n': ").lower() == 'y':
    print("\n" * 5)
    play_game()