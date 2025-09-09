#!/usr/bin/env python3
"""
Example usage of the Rock Paper Scissors game.

This script demonstrates how to use the game functions programmatically
without user interaction, useful for testing and automation.
"""

from rock_paper_scissors import (
    get_computer_choice, 
    determine_winner, 
    display_result
)

def simulate_game_round(user_choice: str, computer_choice: str = None) -> str:
    """
    Simulate a single game round with predetermined choices.
    
    Args:
        user_choice: The user's choice ('rock', 'paper', or 'scissors')
        computer_choice: Optional computer choice. If None, randomly generated.
        
    Returns:
        str: The winner of the round ('user', 'computer', or 'tie')
    """
    if computer_choice is None:
        computer_choice = get_computer_choice()
    
    winner = determine_winner(user_choice, computer_choice)
    display_result(user_choice, computer_choice, winner)
    
    return winner

def run_example_games():
    """Run a series of example games to demonstrate functionality."""
    print("Rock Paper Scissors - Example Games")
    print("=" * 40)
    
    # Example 1: User wins
    print("\nExample 1: User chooses Rock, Computer chooses Scissors")
    simulate_game_round('rock', 'scissors')
    
    # Example 2: Computer wins
    print("\nExample 2: User chooses Paper, Computer chooses Scissors")
    simulate_game_round('paper', 'scissors')
    
    # Example 3: Tie
    print("\nExample 3: Both choose Rock")
    simulate_game_round('rock', 'rock')
    
    # Example 4: Random computer choice
    print("\nExample 4: User chooses Scissors, Computer choice is random")
    simulate_game_round('scissors')

if __name__ == "__main__":
    run_example_games()
