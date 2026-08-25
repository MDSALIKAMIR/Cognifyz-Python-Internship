def generate_fibonacci(n):
    if n <= 0:
        return "Please enter a positive integer."
    elif n == 1:
        return [0]
    
    # Initialize sequence with first two terms
    fib_sequence = [0, 1]
    
    # Generate remaining terms up to n
    for i in range(2, n):
        next_term = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_term)
        
    return fib_sequence

def main():
    print("--- Fibonacci Sequence Generator ---")
    try:
        n = int(input("Enter number of terms (n): "))
        
        result = generate_fibonacci(n)
        
        if isinstance(result, list):
            # Print numbers space-separated matching the required format
            print("Output:")
            print(*result)
        else:
            print(result)
            
    except ValueError:
        print("Invalid input! Please enter a valid integer.")

if __name__ == "__main__":
    main()