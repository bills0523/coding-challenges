#!/usr/bin/env python3
"""
Rock Paper Scissors Game

A simple command-line game where the user plays against the computer.
Features multiple rounds, score tracking, and a user-friendly interface.

Author: [Bill Shang]
Version: 1.0.0
License: MIT
"""

import random
from typing import Literal, Tuple

def get_user_choice() -> Literal['rock', 'paper', 'scissors']:
    """
    Get and validate user input for rock, paper, or scissors.
    
    Returns:
        Literal['rock', 'paper', 'scissors']: The user's validated choice
        
    Note:
        This function will continue prompting until a valid input is provided.
    """
    while True:
        user_input = input("Enter your choice (rock, paper, or scissors): ").lower().strip()
        if user_input in ['rock', 'paper', 'scissors']:
            return user_input
        else:
            print("Invalid input! Please enter 'rock', 'paper', or 'scissors'.")

def get_computer_choice() -> Literal['rock', 'paper', 'scissors']:
    """
    Generate random computer choice.
    
    Returns:
        Literal['rock', 'paper', 'scissors']: Randomly selected choice for the computer
    """
    random_num = random.randint(1, 3)
    choice_map = {1: 'rock', 2: 'paper', 3: 'scissors'}
    return choice_map[random_num]

def determine_winner(user_choice: Literal['rock', 'paper', 'scissors'], 
                    computer_choice: Literal['rock', 'paper', 'scissors']) -> Literal['user', 'computer', 'tie']:
    """
    Determine the winner based on game rules.
    
    Game Rules:
    - Rock beats Scissors
    - Paper beats Rock
    - Scissors beats Paper
    - Same choice results in a tie
    
    Args:
        user_choice: The user's choice
        computer_choice: The computer's choice
        
    Returns:
        Literal['user', 'computer', 'tie']: The winner of the round
    """
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        return "user"
    else:
        return "computer"

def display_result(user_choice: Literal['rock', 'paper', 'scissors'], 
                  computer_choice: Literal['rock', 'paper', 'scissors'], 
                  winner: Literal['user', 'computer', 'tie']) -> None:
    """
    Display the game result in a user-friendly format.
    
    Args:
        user_choice: The user's choice
        computer_choice: The computer's choice
        winner: The winner of the round
    """
    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    
    if winner == "tie":
        print("It's a tie!")
    elif winner == "user":
        print("Congratulations! You win!")
    else:
        print("Computer wins! Better luck next time.")

def play_round() -> Literal['user', 'computer', 'tie']:
    """
    Play a single round of the game.
    
    Returns:
        Literal['user', 'computer', 'tie']: The winner of the round
    """
    # Get user choice
    user_choice = get_user_choice()
    
    # Get computer choice
    computer_choice = get_computer_choice()
    
    # Determine winner
    winner = determine_winner(user_choice, computer_choice)
    
    # Display result
    display_result(user_choice, computer_choice, winner)
    
    return winner

def display_scoreboard(user_wins: int, computer_wins: int, ties: int) -> None:
    """
    Display the current scoreboard.
    
    Args:
        user_wins: Number of rounds won by the user
        computer_wins: Number of rounds won by the computer
        ties: Number of tied rounds
    """
    print("\n" + "=" * 30)
    print("SCOREBOARD")
    print("=" * 30)
    print(f"Your wins: {user_wins}")
    print(f"Computer wins: {computer_wins}")
    print(f"Ties: {ties}")
    print(f"Total rounds: {user_wins + computer_wins + ties}")
    print("=" * 30)

def ask_play_again() -> bool:
    """
    Ask if the user wants to play another round.
    
    Returns:
        bool: True if user wants to play again, False otherwise
    """
    while True:
        play_again = input("\nDo you want to play again? (y/n): ").lower().strip()
        if play_again in ['y', 'yes']:
            return True
        elif play_again in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")

def main() -> None:
    """
    Main game function with multiple rounds and scoreboard.
    
    This function orchestrates the entire game flow including:
    - Welcome message
    - Score tracking
    - Game rounds
    - Final results
    """
    print("Welcome to Rock Paper Scissors!")
    print("=" * 30)
    
    # Initialize scoreboard
    user_wins: int = 0
    computer_wins: int = 0
    ties: int = 0
    
    while True:
        # Play a round
        winner = play_round()
        
        # Update scoreboard
        if winner == "user":
            user_wins += 1
        elif winner == "computer":
            computer_wins += 1
        else:
            ties += 1
        
        # Display current scoreboard
        display_scoreboard(user_wins, computer_wins, ties)
        
        # Ask if user wants to play again
        if not ask_play_again():
            break
    
    # Final scoreboard
    print("\n" + "=" * 40)
    print("FINAL SCOREBOARD")
    print("=" * 40)
    display_scoreboard(user_wins, computer_wins, ties)
    
    # Determine overall winner
    if user_wins > computer_wins:
        print("🎉 Congratulations! You are the overall winner!")
    elif computer_wins > user_wins:
        print("😔 Computer is the overall winner. Better luck next time!")
    else:
        print("🤝 It's a tie overall! Great game!")
    
    print("Thanks for playing Rock Paper Scissors!")

if __name__ == "__main__":
    main()
