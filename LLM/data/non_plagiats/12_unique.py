import random

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[random.randint(0, len(arr) - 1)]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def main():
    size = 10
    arr = [random.randint(1, 100) for _ in range(size)]
    print("Original array:")
    print(arr)
    sorted_arr = quick_sort(arr)
    print("Sorted array:")
    print(sorted_arr)

if __name__ == "__main__":
    main()