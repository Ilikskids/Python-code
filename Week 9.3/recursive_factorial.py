import sys

# Complete the following
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

# Add to the following code to prevent errors for:
# 1. No command line argument provided
# 2. Argument value less than 1
def main():
    if len(sys.argv) < 2:
        print("Incorrect argument - need a single argument with a value of 0 or more.")
        return
    
    try:
        n = int(sys.argv[1])
    except ValueError:
        print("Incorrect argument - need a single argument with a value of 0 or more.")
        return
    
    if n < 0:
        print("Incorrect argument - need a single argument with a value of 0 or more.")
        return

    print(factorial(n))

if __name__ == "__main__":
    main()