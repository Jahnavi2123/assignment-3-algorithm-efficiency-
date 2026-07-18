import random
from typing import List


def randomized_quicksort(values: List[int]) -> List[int]:
    arr = values.copy()

    if len(arr) <= 1:
        return arr

    _quicksort(arr, 0, len(arr) - 1)
    return arr


def _quicksort(arr, low, high):
    while low < high:

        pivot_index = random.randint(low, high)
        pivot = arr[pivot_index]

        less = low
        current = low
        greater = high

        while current <= greater:

            if arr[current] < pivot:
                arr[less], arr[current] = (
                    arr[current],
                    arr[less],
                )
                less += 1
                current += 1

            elif arr[current] > pivot:
                arr[current], arr[greater] = (
                    arr[greater],
                    arr[current],
                )
                greater -= 1

            else:
                current += 1

        if less - low < high - greater:
            _quicksort(arr, low, less - 1)
            low = greater + 1
        else:
            _quicksort(arr, greater + 1, high)
            high = less - 1


if __name__ == "__main__":
    arr = [5, 2, 8, 1, 4, 2, 7]

    print("Original:", arr)
    print("Sorted:", randomized_quicksort(arr))