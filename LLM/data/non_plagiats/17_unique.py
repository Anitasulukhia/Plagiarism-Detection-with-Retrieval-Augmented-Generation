import random

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def next_prime(n):
    while True:
        n += 1
        if is_prime(n):
            return n

def rand_prime_sequence(length, start=2):
    primes = []
    current = start - 1
    for _ in range(length):
        current = next_prime(current)
        primes.append(current)
    return primes

if __name__ == "__main__":
    seq_len = random.randint(5, 10)
    start_num = random.randint(2, 50)
    primes = rand_prime_sequence(seq_len, start_num)
    print(f"Prime sequence of length {seq_len}, starting at least from {start_num}:")
    print(primes)