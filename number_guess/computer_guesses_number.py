#!/usr/bin/env python3
"""
Computer Guesses Number Game
The user thinks of a number between 1 and 100.
The computer tries to guess it using binary search logic.
"""

def play_game():
    """Play a single round of the guessing game."""
    print("Think of a number between 1 and 100.")
    print("I'll try to guess it by asking you if my guess is too high or too low.")
    print("Press Enter when you're ready to start...")
    input()
    
    # Initialize range and trial counter
    low = 1
    high = 100
    trials = 0
    
    print("\nLet's start! I'll make my guesses and you tell me if I'm too high or too low.")
    print("Type 'h' for too high, 'l' for too low, or 'c' for correct.\n")
    
    while low <= high:
        # Calculate the middle of the current range (binary search)
        guess = (low + high) // 2
        trials += 1
        
        print(f"Trial {trials}: Is your number {guess}?")
        
        while True:
            response = input("Your response (h/l/c): ").lower().strip()
            
            if response == 'h':
                # If too high, search in the lower half
                high = guess - 1
                if low <= high:
                    print(f"Got it! I'll search between {low} and {high} next.\n")
                else:
                    print("Invalid! Please restart the game with a number in your head!")
                    return
                break
            elif response == 'l':
                # If too low, search in the upper half
                low = guess + 1
                if low <= high:
                    print(f"Got it! I'll search between {low} and {high} next.\n")
                else:
                    print("Invalid! Please restart the game with a number in your head!")
                    return
                break
            elif response == 'c':
                print(f"\nExcellent! I guessed your number {guess} in {trials} trial{'s' if trials != 1 else ''}!")
                print(f"Using binary search, I can always find any number between 1-100 in at most 7 guesses!")
                return
            else:
                print("Please enter 'h' for too high, 'l' for too low, or 'c' for correct.")
                continue
    
    # This should never happen with proper binary search, but just in case
    print(f"\nHmm, I couldn't find your number. This might be an error in my logic.")
    print(f"I made {trials} attempts and searched the range {low} to {high}.")

def main():
    print("Welcome to the Computer Guesses Number Game!")
    print("I'll keep playing until you get tired!")
    
    while True:
        print("\n" + "="*50)
        print("NEW GAME")
        print("="*50)
        play_game()
        
        # Ask if user wants to play again
        while True:
            play_again = input("\nDo you want to play again? (y/n): ").lower().strip()
            if play_again in ['y', 'yes']:
                break
            elif play_again in ['n', 'no']:
                print("\nThanks for playing! Goodbye!")
                return
            else:
                print("Please enter 'y' for yes or 'n' for no.")

if __name__ == "__main__":
    main()
