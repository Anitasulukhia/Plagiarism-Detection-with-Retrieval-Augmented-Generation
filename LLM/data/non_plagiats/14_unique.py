import random

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def generate_n_primes(n):
    primes = []
    num = 2
    while len(primes) < n:
        if is_prime(num):
            primes.append(num)
        num += 1
    return primes

def main():
    n = random.randint(5, 20)
    print(f"Generating first {n} prime numbers:")
    primes = generate_n_primes(n)
    print(primes)

if __name__ == "__main__":
    main()