def generate_fibonacci(n):
    # Handle edge case for zero or negative input
    if n <= 0:
        return []
    # Handle edge case for exactly one term
    if n == 1:
        return [0]
    
    # Initialize the series with the first two numbers
    fib_series = [0, 1]
    
    # Use a for loop to calculate the remaining terms up to n
    for _ in range(2, n):
        # Calculate the next number by adding the last two elements
        next_term = fib_series[-1] + fib_series[-2]
        # Append the calculated number to our list
        fib_series.append(next_term)
        
    return fib_series

# Get user input for the number of terms
try:
    num_terms = int(input("Enter the number of terms (n): "))
    result = generate_fibonacci(num_terms)
    print(f"The first {num_terms} numbers in the Fibonacci series are:")
    print(result)
except ValueError:
    print("Please enter a valid integer.")