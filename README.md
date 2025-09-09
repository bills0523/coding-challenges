# Rock Paper Scissors Game 🪨📄✂️

A simple yet engaging command-line implementation of the classic Rock Paper Scissors game in Python. Play against the computer with a built-in scoreboard and multiple rounds support.

## Features

- 🎮 **Interactive Gameplay**: Play multiple rounds against the computer
- 📊 **Score Tracking**: Built-in scoreboard to track wins, losses, and ties
- 🎯 **Input Validation**: Robust input handling with clear error messages
- 🎨 **User-Friendly Interface**: Clean, formatted output with emojis and visual separators
- 🔄 **Play Again Option**: Continue playing as many rounds as you want
- 🏆 **Final Results**: Overall winner determination at the end

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/rock-paper-scissors.git
   cd rock-paper-scissors
   ```

2. **Install dependencies** (if any):
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the game**:
   ```bash
   python rock_paper_scissors.py
   ```

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

## How to Play

1. Run the script using `python rock_paper_scissors.py`
2. Choose your move by typing: `rock`, `paper`, or `scissors`
3. The computer will randomly select its move
4. See who wins the round!
5. View the updated scoreboard
6. Choose to play again or exit

## Game Rules

- **Rock** beats **Scissors** ✂️
- **Paper** beats **Rock** 🪨  
- **Scissors** beats **Paper** 📄
- Same choice results in a **Tie** 🤝

## Example Output

```
Welcome to Rock Paper Scissors!
==============================

Enter your choice (rock, paper, or scissors): rock

You chose: rock
Computer chose: scissors
Congratulations! You win!

==============================
SCOREBOARD
==============================
Your wins: 1
Computer wins: 0
Ties: 0
Total rounds: 1
==============================

Do you want to play again? (y/n): y
```

## Project Structure

```
rock-paper-scissors/
├── rock_paper_scissors.py    # Main game file
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── CONTRIBUTING.md          # Contribution guidelines
├── LICENSE                  # MIT License
└── .gitignore              # Git ignore file
```

## Code Structure

The project is organized into well-documented functions:

- `get_user_choice()`: Handles user input validation
- `get_computer_choice()`: Generates random computer choice
- `determine_winner()`: Implements game logic
- `display_result()`: Shows round results
- `play_round()`: Manages a single game round
- `display_scoreboard()`: Shows current scores
- `ask_play_again()`: Handles continuation logic
- `main()`: Orchestrates the entire game flow

## Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Future Enhancements

- [ ] Add GUI version using tkinter
- [ ] Implement different difficulty levels
- [ ] Add tournament mode
- [ ] Save high scores to file
- [ ] Add sound effects
- [ ] Create web version

## Author

Created with ❤️ by [Your Name]

---

**Enjoy playing Rock Paper Scissors!** 🎉
