#Part 1 - Big O Classifications

# Function A
# One operation is O(1). Accessing the first element of a list by index takes constant time regardless of the size of the list.

# Function B
# This function is O(n) because it iterates through the entire list once to count how many times the target appears. The time taken grows linearly with the size of the input list.

# Function C
# This function is O(n²) because it uses two nested loops to generate all possible pairs of elements from the list. The number of pairs grows quadratically as the size of the input list increases.

# Function D
# This function is O(log n) because it repeatedly divides the input n by 2 until n is reduced to 1 or less. The number of iterations grows logarithmically with the size of n.

# Function E
# The overall time complexity of this function is O(n log n) because the sorting operation (Line 2) dominates the time complexity. The sum operation (Line 1) is O(n) and accessing the first element (Line 3) is O(1), but O(n log n) is the highest order term, so it determines the overall complexity.


import random
import time


# --------------------------------------------------
# O(n²) Solution - Nested Loops
# --------------------------------------------------
def count_pairs_quadratic(data, target):
    count = 0

    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] + data[j] == target:
                count += 1

    return count


# --------------------------------------------------
# O(n) Solution - Dictionary
# --------------------------------------------------
def count_pairs_linear(data, target):
    count = 0
    seen = {}

    for num in data:
        complement = target - num

        if complement in seen:
            count += seen[complement]

        seen[num] = seen.get(num, 0) + 1

    return count


# --------------------------------------------------
# Benchmark Function
# --------------------------------------------------
def benchmark(func, data, target):
    start = time.perf_counter()
    result = func(data, target)
    end = time.perf_counter()

    return result, end - start


# --------------------------------------------------
# Main Benchmark
# --------------------------------------------------
if __name__ == "__main__":

    sizes = [1000, 5000, 10000]
    target = 100

    print("PAIR COUNTING BENCHMARK")
    print("=" * 60)

    for size in sizes:

        data = [random.randint(1, 100) for _ in range(size)]

        print(f"\nList Size: {size}")

        # O(n²)
        result_quad, time_quad = benchmark(
            count_pairs_quadratic,
            data,
            target
        )

        # O(n)
        result_linear, time_linear = benchmark(
            count_pairs_linear,
            data,
            target
        )

        print(
            f"O(n²) Nested Loops: "
            f"Pairs={result_quad:,} "
            f"Time={time_quad:.6f} sec"
        )

        print(
            f"O(n) Dictionary:   "
            f"Pairs={result_linear:,} "
            f"Time={time_linear:.6f} sec"
        )