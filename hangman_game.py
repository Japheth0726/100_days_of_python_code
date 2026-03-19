import random
from hangman_art import stages, logo
from hangman_wordlist import word_list

lives = 6
chosen_word = random.choice(word_list)
print(logo)
word_length = len(chosen_word)
print(chosen_word)
placeholder = ""

for position in range(word_length):
    placeholder += "_"
print("The word to be guessed: " + placeholder)

game_over = False
correct_letters = []

while not game_over:
    print(f"You have {lives}/6 left")
    guess = input("Guess a letter: ")
    display = ""
    
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print(display)
    
    if guess not in chosen_word:
        lives -= 1
        print(f"{guess} is not in the list. You lose a life")
        if lives == 0:
            game_over = True
            print(f"You have ran out of lives. The word was {chosen_word}. You lose")
    if "_" not in display:
        game_over = True
        print("Congratulations. You win. The word is " + display)
    print(stages[lives])