import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def nth_prime(num):
    count = 0
    candidate = 1
    while count < num:
        candidate += 1
        if is_prime(candidate):
            count += 1
    return candidate

if __name__ == "__main__":
    n = int(input("Find the nth prime number. Enter n: "))
    print(f"The {n}th prime number is {nth_prime(n)}")