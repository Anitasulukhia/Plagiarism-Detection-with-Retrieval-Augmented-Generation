import math

def prime_factors(n):
    factors = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            factors.append(i)
            n //= i
    if n > 2:
        factors.append(n)
    return factors

def main():
    num = int(input("Enter a positive integer to factor: "))
    if num < 2:
        print("Number must be greater than 1.")
    else:
        factors = prime_factors(num)
        print(f"Prime factors of {num}: {factors}")

if __name__ == "__main__":
    main()