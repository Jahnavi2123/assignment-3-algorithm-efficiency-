from typing import List


def deterministic_quicksort(values: List[int]) -> List[int]:
    arr = values.copy()

    if len(arr) <= 1:
        return arr

    _quicksort(arr, 0, len(arr) - 1)
    return arr


def _quicksort(arr, low, high):
    if low >= high:
        return

    pivot_index = _partition(arr, low, high)

    _quicksort(arr, low, pivot_index - 1)
    _quicksort(arr, pivot_index + 1, high)


def _partition(arr, low, high):

    pivot = arr[low]
    left = low + 1

    for i in range(low + 1, high + 1):

        if arr[i] < pivot:
            arr[left], arr[i] = arr[i], arr[left]
            left += 1

    pivot_index = left - 1

    arr[low], arr[pivot_index] = (
        arr[pivot_index],
        arr[low],
    )

    return pivot_index


if __name__ == "__main__":
    arr = [5, 2, 8, 1, 4]

    print("Original:", arr)
    print("Sorted:", deterministic_quicksort(arr))