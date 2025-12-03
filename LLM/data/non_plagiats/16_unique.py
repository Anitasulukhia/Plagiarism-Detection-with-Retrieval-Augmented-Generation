import random

def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5)+1, 2):
        if n % i == 0:
            return False
    return True

def next_prime(n):
    candidate = n + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate

def main():
    num = random.randint(10, 100)
    print(f"Random number: {num}")
    print(f"Is {num} prime? {is_prime(num)}")
    print(f"Next prime after {num}: {next_prime(num)}")

if __name__ == "__main__":
    main()