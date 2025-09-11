#!/usr/bin/env python3
"""
Factor Number Program
Finds all factors of a given number and provides additional factor-related information.
"""

def find_factors(number):
    """
    Find all factors of a given number.
    
    Args:
        number (int): The number to find factors for
        
    Returns:
        list: A list of all factors of the number
    """
    if number == 0:
        return []
    
    factors = []
    # Only check up to the square root for efficiency
    for i in range(1, int(number**0.5) + 1):
        if number % i == 0:
            factors.append(i)
            # Add the corresponding factor (avoid duplicates for perfect squares)
            if i != number // i:
                factors.append(number // i)
    
    return sorted(factors)

def is_prime(number):
    """
    Check if a number is prime.
    
    Args:
        number (int): The number to check
        
    Returns:
        bool: True if the number is prime, False otherwise
    """
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    
    for i in range(3, int(number**0.5) + 1, 2):
        if number % i == 0:
            return False
    return True

def find_prime_factors(number):
    """
    Find the prime factorization of a number.
    
    Args:
        number (int): The number to factorize
        
    Returns:
        dict: Dictionary with prime factors as keys and their powers as values
    """
    if number < 2:
        return {}
    
    prime_factors = {}
    temp = number
    
    # Check for factor 2
    while temp % 2 == 0:
        prime_factors[2] = prime_factors.get(2, 0) + 1
        temp //= 2
    
    # Check for odd factors
    i = 3
    while i * i <= temp:
        while temp % i == 0:
            prime_factors[i] = prime_factors.get(i, 0) + 1
            temp //= i
        i += 2
    
    # If temp is still greater than 1, it's a prime factor
    if temp > 1:
        prime_factors[temp] = prime_factors.get(temp, 0) + 1
    
    return prime_factors

def count_factors(number):
    """
    Count the total number of factors of a number.
    
    Args:
        number (int): The number to count factors for
        
    Returns:
        int: The total number of factors
    """
    if number == 0:
        return 0
    
    prime_factors = find_prime_factors(abs(number))
    count = 1
    for power in prime_factors.values():
        count *= (power + 1)
    
    return count

def main():
    """Main function to run the factor number program."""
    print("=" * 50)
    print("           FACTOR NUMBER PROGRAM")
    print("=" * 50)
    
    while True:
        try:
            # Get input from user
            user_input = input("\nEnter a number to find its factors (or 'quit' to exit): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            number = int(user_input)
            
            # Validation: only accept numbers > 1
            if number <= 1:
                print("❌ Error: Please enter a number greater than 1.")
                continue
            
            # Find and display factors
            factors = find_factors(number)
            print(f"Factors of {number}: {factors}")
            
            # Check if number is prime
            if is_prime(number):
                print(f"✅ {number} is a prime number!")
            
        except ValueError:
            print("❌ Error: Please enter a valid integer number.")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    main()
