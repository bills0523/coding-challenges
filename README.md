# Number Guessing Games

A collection of two interactive number guessing games implemented in Python.

## Games Included

### 1. Computer Guesses Number (`computer_guesses_number.py`)
The user thinks of a number between 1 and 100, and the computer tries to guess it using binary search logic. The computer will ask if its guess is too high, too low, or correct, and efficiently narrow down the range to find the number.

### 2. Guess Number Game (`guess_number_game.py`)
The computer randomly picks a number between 1 and 100, and the user tries to guess it. The program provides feedback (too high, too low, or correct) until the user guesses the right number.

## Features

- Interactive command-line interface
- Input validation and error handling
- Trial counting for both games
- Multiple rounds support for computer guessing game
- Clear instructions and user feedback

## Installation

1. Clone the repository:
```bash
git clone https://github.com/bills0523/coding-challenges.git
cd coding-challenges/number_guess
```

2. Run the games:
```bash
# Computer guesses your number
python computer_guesses_number.py

# You guess the computer's number
python guess_number_game.py
```

## Requirements

- Python 3.6 or higher
- No external dependencies required

## How to Play

### Computer Guesses Number
1. Run `python computer_guesses_number.py`
2. Think of a number between 1 and 100
3. Press Enter when ready
4. Respond to computer's guesses with 'h' (too high), 'l' (too low), or 'c' (correct)
5. The computer uses binary search to efficiently find your number

### Guess Number Game
1. Run `python guess_number_game.py`
2. Enter your guess when prompted
3. Use the feedback (too high/too low) to narrow down your next guess
4. Keep guessing until you find the correct number

## Game Rules

- Numbers are between 1 and 100 (inclusive)
- Invalid inputs are handled gracefully
- Trial counts track your performance
- Both games support multiple rounds

## Example Output

### Computer Guesses Number
```
Welcome to the Computer Guesses Number Game!
Think of a number between 1 and 100.
I'll try to guess it by asking you if my guess is too high or too low.

Trial 1: Is your number 50?
Your response (h/l/c): h
Got it! I'll search between 1 and 49 next.

Trial 2: Is your number 25?
Your response (h/l/c): l
Got it! I'll search between 26 and 49 next.

Trial 3: Is your number 37?
Your response (h/l/c): c

Excellent! I guessed your number 37 in 3 trials!
```

### Guess Number Game
```
Welcome to the Guess a Number Game!
I'm thinking of a number between 1 and 100.
Try to guess it!

Enter your guess (1-100): 50
Too high!
Enter your guess (1-100): 25
Too low!
Enter your guess (1-100): 37
Correct!

Congratulations! You guessed the number in 3 trials!
The secret number was 37.
```

## Contributing

Contributions are welcome! Please read the main repository's Contributing Guidelines for details.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created by Bill Shang
