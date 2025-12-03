import random

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def nth_fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a

def factorial(n):
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

if __name__ == "__main__":
    n = random.randint(5, 20)
    print(f"Randomly chosen n: {n}")
    print(f"{n}th Fibonacci number: {nth_fibonacci(n)}")
    print(f"Factorial of {n}: {factorial(n)}")
    print(f"Is {n} a prime number? {'Yes' if is_prime(n) else 'No'}")