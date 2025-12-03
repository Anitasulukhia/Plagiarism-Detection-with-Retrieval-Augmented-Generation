import random

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[random.randint(0, len(arr) - 1)]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + mid + quicksort(right)

if __name__ == "__main__":
    size = 15
    arr = [random.randint(0, 99) for _ in range(size)]
    print("Original array:")
    print(arr)
    sorted_arr = quicksort(arr)
    print("Sorted array:")
    print(sorted_arr)