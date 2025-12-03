import random

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

def nth_prime(n):
    count = 0
    i = 2
    while True:
        if is_prime(i):
            count += 1
            if count == n:
                return i
        i += 1

def main():
    n = random.randint(1, 50)
    prime = nth_prime(n)
    print(f"The {n}th prime number is {prime}")

if __name__ == "__main__":
    main()