import random
import statistics
import time

from randomized_quicksort import randomized_quicksort
from deterministic_quicksort import deterministic_quicksort


random.seed(42)


def benchmark(function, arr, trials=5):
    times = []

    for _ in range(trials):
        data = arr.copy()

        start = time.perf_counter()
        result = function(data)
        end = time.perf_counter()

        if result != sorted(arr):
            raise ValueError("Sorting algorithm returned incorrect output.")

        times.append(end - start)

    return statistics.median(times)


def generate_data(n):
    return {
        "Random": [
            random.randint(0, n)
            for _ in range(n)
        ],
        "Sorted": list(range(n)),
        "Reverse": list(range(n, 0, -1)),
        "Repeated": [
            random.randint(1, 10)
            for _ in range(n)
        ],
    }


def format_time(value):
    if value is None:
        return "RecursionError"
    return f"{value:.6f}"


def main():
    sizes = [100, 500, 1000, 2000]

    print(
        f"{'Size':<10}"
        f"{'Type':<15}"
        f"{'Randomized':<18}"
        f"{'Deterministic'}"
    )

    for size in sizes:
        datasets = generate_data(size)

        for data_type, arr in datasets.items():
            randomized_time = benchmark(
                randomized_quicksort,
                arr,
            )

            try:
                deterministic_time = benchmark(
                    deterministic_quicksort,
                    arr,
                )
            except RecursionError:
                deterministic_time = None

            print(
                f"{size:<10}"
                f"{data_type:<15}"
                f"{format_time(randomized_time):<18}"
                f"{format_time(deterministic_time)}"
            )


if __name__ == "__main__":
    main()