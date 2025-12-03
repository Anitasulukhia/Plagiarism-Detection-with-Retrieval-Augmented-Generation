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

def random_prime(limit):
    while True:
        num = random.randint(2, limit)
        if is_prime(num):
            return num

if __name__ == "__main__":
    n = 10
    print(f"{n}th Fibonacci number:", nth_fibonacci(n))
    print(f"Factorial of {n}:", factorial(n))
    print("Random prime under 100:", random_prime(100))