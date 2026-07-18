# Assignment 3: Understanding Algorithm Efficiency and Scalability

**Name:** Jahnavi Dammannagari  
**Course:** MSCS-532 Algorithms and Data Structures  
**Date:** July 2026

---

# Introduction

The purpose of this assignment is to study the efficiency and scalability of two important data structures and algorithms: Randomized Quicksort and Hash Tables using Chaining. Both theoretical analysis and experimental evaluation were performed to understand how these algorithms behave under different input conditions and how implementation choices affect performance.

---

# Part 1: Randomized Quicksort

## Algorithm Description

Quicksort is a divide-and-conquer sorting algorithm. The algorithm selects a pivot element, partitions the array into elements smaller and larger than the pivot, and recursively sorts the resulting subarrays.

In Randomized Quicksort, the pivot is selected uniformly at random from the current subarray. Random pivot selection helps avoid consistently poor partitions that may occur with deterministic pivot choices.

The implementation also uses three-way partitioning to efficiently handle duplicate elements by dividing the array into:

- Elements smaller than the pivot
- Elements equal to the pivot
- Elements greater than the pivot

This significantly improves performance when many repeated elements exist.

---

## Handling Edge Cases

The implementation correctly handles several edge cases:

- Empty arrays
- Single-element arrays
- Already sorted arrays
- Reverse-sorted arrays
- Arrays containing repeated elements

---

which simplifies to: E[X]=O(n\log n)

Thus, the expected running time of Randomized Quicksort is: O(n\log n)

The worst-case running time remains:

O(n^2)

although the probability of repeatedly selecting poor pivots is very low.

The expected recursion depth is:

O(\log n)

while the worst-case recursion depth is:

O(n)

---

# Empirical Comparison

## Benchmark Results

| Input Size | Distribution | Randomized QS (sec) | Deterministic QS (sec) |
|------------|--------------|---------------------|------------------------|
| 100 | Repeated | 0.000011 | 0.000018 |
| 500 | Random | 0.000186 | 0.000118 |
| 500 | Sorted | 0.000193 | 0.001127 |
| 500 | Reverse | 0.000202 | 0.001873 |
| 500 | Repeated | 0.000047 | 0.000172 |
| 1000 | Random | 0.000475 | 0.000265 |
| 1000 | Sorted | Recursion Safe | RecursionError |
| 1000 | Reverse | Recursion Safe | RecursionError |
| 1000 | Repeated | 0.000093 | 0.000547 |
| 2000 | Random | 0.000869 | 0.000630 |
| 2000 | Sorted | Recursion Safe | RecursionError |
| 2000 | Reverse | Recursion Safe | RecursionError |
| 2000 | Repeated | 0.000182 | 0.001948 |

---

# Discussion of Results

The experimental results were generally consistent with the theoretical analysis. For random inputs, both algorithms performed well and deterministic Quicksort was slightly faster for some input sizes. This is mainly because Randomized Quicksort introduces additional overhead due to random pivot generation and three-way partitioning.

A significant difference was observed for sorted and reverse-sorted inputs. Deterministic Quicksort became much slower and eventually produced a RecursionError for larger inputs. Since the first element is always selected as the pivot, sorted data repeatedly generates extremely unbalanced partitions. This behavior approaches the worst-case complexity of       O(n^2).

Randomized Quicksort handled these cases much better because pivot selection is independent of the original order of the data. The running times increased gradually with increasing input sizes, which is more consistent with the expected \(O(n\log n)\) behavior.

Arrays containing repeated elements also demonstrated the advantages of Randomized Quicksort. Three-way partitioning grouped duplicate elements together and prevented unnecessary recursive calls. Consequently, Randomized Quicksort performed significantly better than deterministic Quicksort for duplicate-heavy datasets.

Some discrepancies between theoretical and empirical results are expected. Factors such as Python interpreter overhead, operating system scheduling, and random pivot selection can influence actual execution times, especially for smaller datasets.

---

# Part 2: Hashing with Chaining

## Algorithm Description

A hash table stores key-value pairs by computing a bucket index using a hash function.

Collisions occur when multiple keys map to the same bucket. Chaining resolves collisions by storing colliding entries inside linked buckets (lists).

The implementation supports:

- Insert
- Search
- Delete
- Dynamic resizing

A universal-style hash function was used:

h(k)=((ak+b)\bmod p)\bmod m

where:

a and b are randomly selected constants
p is a large prime number
m is the number of buckets

---

# Load Factor Analysis

The load factor is defined as:

alpha=frac{n}{m}


where:

n = number of stored elements
m = number of buckets

Expected chain length is approximately: alpha


---

# Expected Running Times

| Operation | Expected Time |
|------------|---------------|
| Insert | O(1) |
| Search | O(1+\alpha) |
| Delete | O(1+\alpha) |
| Worst Case | O(n) |

As the load factor increases, chains become longer, resulting in slower operations.

---

# Maintaining Efficiency

To maintain good performance, the implementation dynamically resizes the hash table whenever the load factor exceeds 0.75.

Dynamic resizing:

1. Creates a larger bucket array.
2. Rehashes all existing elements.
3. Reduces future collisions.

Although resizing requires O(n) time, it occurs infrequently, making insertion operations O(1) amortized.

---

# Conclusion

This assignment demonstrated the importance of algorithm selection and implementation choices.

Randomized Quicksort showed stable performance across various input distributions and avoided the severe degradation observed in deterministic Quicksort.

Hash tables with chaining provided efficient expected performance while maintaining low collision rates through universal hashing and dynamic resizing.

Overall, both theoretical and experimental analyses confirmed that careful algorithm design significantly improves scalability and reliability.