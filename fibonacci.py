# Fibonacci Series

def fibonacci(n):
    a, b = 0, 1

    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b


if __name__ == "__main__":
    try:
        terms = int(input("Enter the number of terms: "))

        if terms <= 0:
            print("Please enter a positive number.")
        else:
            print("Fibonacci series:")
            fibonacci(terms)
            print()
    except ValueError:
        print("Please enter a valid whole number.")
