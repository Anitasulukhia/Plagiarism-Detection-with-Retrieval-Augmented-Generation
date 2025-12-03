import random

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[0]
        less = [x for x in arr[1:] if x <= pivot]
        greater = [x for x in arr[1:] if x > pivot]
        return quicksort(less) + [pivot] + quicksort(greater)

def main():
    size = 10
    arr = [random.randint(1, 100) for _ in range(size)]
    print("Unsorted array:", arr)
    sorted_arr = quicksort(arr)
    print("Sorted array:", sorted_arr)

if __name__ == "__main__":
    main()