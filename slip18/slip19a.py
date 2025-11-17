Hangman is a classic word-guessing game. The user should guess the word correctly byentering alphabets of the user choice. The Program will get input as single alphabet from the user and it will matchmaking with the alphabets in the original word

import random

def choose_word():
    # List of possible words for the game
    words = ['python', 'hangman', 'programming', 'challenge', 'development']
    return random.choice(words)

def display_hangman(attempts):
    stages = [
        '''
           ------
           |    |
           |    O
           |   /|\\
           |   / \\
           |
        ''',
        '''
           ------
           |    |
           |    O
           |   /|\\
           |   /
           |
        ''',
        '''
           ------
           |    |
           |    O
           |   /|
           |
           |
        ''',
        '''
           ------
           |    |
           |    O
           |    |
           |
           |
        ''',
        '''
           ------
           |    |
           |    O
           |
           |
           |
        ''',
        '''
           ------
           |    |
           |
           |
           |
           |
        ''',
    ]
    return stages[attempts]

def main():
    word = choose_word()
    guessed_word = ['_'] * len(word)
    attempts = 6
    guessed_letters = set()

    print("Welcome to Hangman!")
    
    while attempts > 0 and '_' in guessed_word:
        print(display_hangman(attempts))
        print('Current word:', ' '.join(guessed_word))
        print(f'Guessed letters: {", ".join(sorted(guessed_letters))}')
        
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet.")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue
        
        guessed_letters.add(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
            for index, letter in enumerate(word):
                if letter == guess:
                    guessed_word[index] = guess
        else:
            attempts -= 1
            print(f"Sorry, '{guess}' is not in the word. You have {attempts} attempts left.")
    
    if '_' not in guessed_word:
        print("Congratulations! You've guessed the word:", word)
    else:
        print(display_hangman(attempts))
        print("You've run out of attempts! The word was:", word)

if __name__ == "__main__":
    main()

