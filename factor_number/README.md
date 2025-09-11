# Factor Number Program

A Python program that finds all factors of a given number and provides additional factor-related information including prime factorization, prime checking, and factor counting.

## Features

- **Find All Factors**: Efficiently finds all factors of a given number
- **Prime Checking**: Determines if a number is prime
- **Prime Factorization**: Finds the prime factorization of a number
- **Factor Counting**: Counts the total number of factors
- **Interactive Interface**: User-friendly command-line interface
- **Input Validation**: Robust error handling and input validation

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd factor-number-program
```

2. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

## Usage

Run the program:
```bash
python factor_number.py
```

The program will prompt you to enter a number. You can:
- Enter any positive integer greater than 1
- Type 'quit', 'exit', or 'q' to exit the program

### Example Output

```
==================================================
           FACTOR NUMBER PROGRAM
==================================================

Enter a number to find its factors (or 'quit' to exit): 24
Factors of 24: [1, 2, 3, 4, 6, 8, 12, 24]

Enter a number to find its factors (or 'quit' to exit): 17
Factors of 17: [1, 17]
17 is a prime number!
```

## Functions

### `find_factors(number)`
Returns a sorted list of all factors of the given number.

### `is_prime(number)`
Checks if a number is prime.

### `find_prime_factors(number)`
Returns a dictionary with prime factors as keys and their powers as values.

### `count_factors(number)`
Returns the total number of factors of a number.

## Algorithm Details

- **Factor Finding**: Uses an efficient algorithm that only checks up to the square root of the number
- **Prime Checking**: Implements trial division with optimizations for even numbers
- **Prime Factorization**: Uses trial division to find prime factors and their powers
- **Factor Counting**: Uses the mathematical property that the number of factors equals the product of (power + 1) for each prime factor

## Requirements

- Python 3.6 or higher
- No external dependencies required

## License

This project is open source and available under the MIT License.
