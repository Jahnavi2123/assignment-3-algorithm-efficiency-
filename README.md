# Assignment 3: Algorithm Efficiency and Scalability

This project compares Randomized Quicksort with Deterministic
Quicksort and implements a hash table using chaining.

## Files

- `randomized_quicksort.py` contains Randomized Quicksort.
- `deterministic_quicksort.py` contains Quicksort using the first pivot.
- `hash_table_chaining.py` contains the chained hash table.
- `benchmark.py` compares the running times of both sorting algorithms.
- `report.md` contains the theoretical analysis and discussion.

# Summary of Findings

1. Randomized Quicksort demonstrated stable performance across different input distributions.

2. Deterministic Quicksort performed well on random arrays but degraded significantly for sorted and reverse-sorted inputs.

3. Deterministic Quicksort eventually produced `RecursionError` for large sorted inputs because of extremely unbalanced partitions.

4. Three-way partitioning allowed Randomized Quicksort to efficiently handle arrays containing many repeated elements.

5. Hash tables with chaining achieved expected constant-time performance while maintaining a low load factor through dynamic resizing.

## Requirements

- Python 3.8 or newer
- No external packages are required

## Run the sorting examples

```bash
python randomized_quicksort.py