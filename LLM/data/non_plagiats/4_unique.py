import sys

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
    num = n+1
    while True:
        if is_prime(num):
            return num
        num += 1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python script.py <number>")
        sys.exit(1)
    num = int(sys.argv[1])
    print(f"The next prime after {num} is: {next_prime(num)}")