#!/usr/bin/env python3
"""
Guess a Number Game
The program randomly picks a number from 1 to 100.
The user inputs guesses and receives feedback until they guess correctly.
"""

import random

def main():
    print("Welcome to the Guess a Number Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("Try to guess it!\n")
    
    # Generate random number between 1 and 100
    secret_number = random.randint(1, 100)
    
    # Initialize trial counter
    trials = 0
    
    while True:
        try:
            # Get user input
            guess = int(input("Enter your guess (1-100): "))
            trials += 1
            
            # Validate input range
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                trials -= 1  # Don't count invalid attempts
                continue
            
            # Compare guess with secret number
            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print("Correct!")
                break
                
        except ValueError:
            print("Please enter a valid number.")
            trials -= 1  # Don't count invalid attempts
            continue
    
    # Display results
    print(f"\nCongratulations! You guessed the number in {trials} trial{'s' if trials != 1 else ''}!")
    print(f"The secret number was {secret_number}.")

if __name__ == "__main__":
    main()
