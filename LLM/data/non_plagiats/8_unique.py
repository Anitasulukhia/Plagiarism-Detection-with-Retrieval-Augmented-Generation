import random

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

def main():
    # Generate a random list of integers
    nums = [random.randint(1, 100) for _ in range(15)]
    print("Original list:")
    print(nums)
    sorted_nums = quicksort(nums)
    print("Sorted list:")
    print(sorted_nums)

if __name__ == "__main__":
    main()