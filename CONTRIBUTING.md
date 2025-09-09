# Contributing to Rock Paper Scissors Game

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion for improvement:

1. Check if the issue already exists in the [Issues](https://github.com/yourusername/rock-paper-scissors/issues) section
2. Create a new issue with a clear, descriptive title
3. Provide detailed information about the problem or suggestion
4. Include steps to reproduce if it's a bug

### Making Changes

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/rock-paper-scissors.git
   cd rock-paper-scissors
   ```
3. **Create a new branch** for your feature or fix:
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```
4. **Make your changes** following the coding standards below
5. **Test your changes** to ensure they work correctly
6. **Commit your changes** with a clear commit message:
   ```bash
   git add .
   git commit -m "Add: brief description of your changes"
   ```
7. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
8. **Create a Pull Request** on GitHub

## Coding Standards

### Python Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose
- Use type hints where appropriate

### Code Formatting

- Use 4 spaces for indentation (no tabs)
- Limit lines to 79 characters
- Use blank lines to separate logical sections
- Add comments for complex logic

### Example Code Style

```python
def example_function(param1: str, param2: int) -> bool:
    """
    Brief description of what the function does.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter
        
    Returns:
        Description of return value
    """
    # Implementation here
    return True
```

## Testing

Before submitting your changes:

1. **Test the game** runs without errors
2. **Test edge cases** (invalid input, empty input, etc.)
3. **Test all game functions** work as expected
4. **Verify the scoreboard** updates correctly

### Running Tests

```bash
# Run the main game to test functionality
python rock_paper_scissors.py

# Test different inputs:
# - Valid inputs: rock, paper, scissors
# - Invalid inputs: invalid, 123, empty string
# - Case variations: ROCK, Paper, SCISSORS
```

## Pull Request Guidelines

### Before Submitting

- [ ] Code follows the project's coding standards
- [ ] All functions have proper docstrings
- [ ] Code is tested and working
- [ ] No unnecessary files are included
- [ ] Commit messages are clear and descriptive

### Pull Request Template

When creating a pull request, please include:

1. **Description**: What changes were made and why
2. **Type**: Bug fix, new feature, documentation, etc.
3. **Testing**: How the changes were tested
4. **Screenshots**: If applicable, show the changes in action

### Example PR Description

```markdown
## Description
Added input validation for empty strings and improved error messages.

## Type
- [x] Bug fix
- [ ] New feature
- [ ] Documentation update

## Testing
- Tested with empty input
- Tested with various invalid inputs
- Verified error messages are user-friendly

## Screenshots
[If applicable, add screenshots here]
```

## Development Setup

### Prerequisites

- Python 3.6 or higher
- Git

### Setup Steps

1. Fork and clone the repository
2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install any development dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Ideas for Contributions

### New Features
- Add a GUI version using tkinter
- Implement different difficulty levels
- Add tournament mode
- Create a web version
- Add sound effects
- Save high scores to file

### Improvements
- Better error handling
- More detailed statistics
- Customizable game rules
- Multiplayer support
- Better UI/UX

### Documentation
- Improve README with more examples
- Add code comments
- Create video tutorials
- Add API documentation

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please be respectful and considerate in all interactions.

### Expected Behavior

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Be patient with newcomers

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or inflammatory comments
- Spam or off-topic discussions
- Personal attacks

## Questions?

If you have any questions about contributing, feel free to:

- Open an issue with the "question" label
- Contact the maintainers directly
- Check existing issues and discussions

Thank you for contributing to make this project better! 🎉
