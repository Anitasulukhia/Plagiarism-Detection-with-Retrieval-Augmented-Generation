import random

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def nth_fibonacci(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a

def factorial(n):
    res = 1
    for i in range(2, n+1): res *= i
    return res

if __name__ == "__main__":
    n = random.randint(5, 15)
    print(f"{n}th fibonacci: {nth_fibonacci(n)}")
    print(f"{n}! = {factorial(n)}")
    prime_check = random.randint(20, 100)
    print(f"Is {prime_check} a prime number? {is_prime(prime_check)}")