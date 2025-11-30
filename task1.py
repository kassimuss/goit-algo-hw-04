import random
import time
import argparse
from typing import List


def insertion_sort(arr: List[int]) -> List[int]:
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr: List[int]) -> List[int]:
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    i = j = 0
    result = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def timsort(arr: List[int]) -> List[int]:
    return sorted(arr)


def generate_data(size: int, kind: str) -> List[int]:
    if kind == "random":
        return [random.randint(0, size) for _ in range(size)]
    if kind == "sorted":
        return list(range(size))
    if kind == "reversed":
        return list(range(size, 0, -1))
    if kind == "few_unique":
        return [random.choice([0, 1, 2, 3, 4]) for _ in range(size)]
    raise ValueError


def measure(func, data, repeats=5) -> float:
    total = 0.0
    for _ in range(repeats):
        arr = data[:]
        start = time.perf_counter()
        func(arr)
        total += time.perf_counter() - start
    return total / repeats


def run_benchmark():
    algorithms = [
        ("Insertion sort", insertion_sort),
        ("Merge sort", merge_sort),
        ("Timsort", timsort),
    ]

    sizes = [100, 1000, 5000, 10000]
    kinds = ["random", "sorted", "reversed", "few_unique"]

    for kind in kinds:
        print(f"\n=== {kind} ===")
        for size in sizes:
            print(f"\nSize: {size}")
            data = generate_data(size, kind)

            for name, func in algorithms:
                if name == "Insertion sort" and size > 5000 and kind in ("random", "reversed"):
                    print(f"{name}: skipped")
                    continue

                t = measure(func, data, repeats=5)
                print(f"{name}: {t:.6f} s")


def merge_k_lists(lists: List[List[int]]) -> List[int]:
    indices = [0] * len(lists)
    result = []
    while True:
        min_val = None
        min_idx = -1

        for i, lst in enumerate(lists):
            j = indices[i]
            if j < len(lst):
                v = lst[j]
                if min_val is None or v < min_val:
                    min_val = v
                    min_idx = i

        if min_idx == -1:
            break

        result.append(min_val)
        indices[min_idx] += 1

    return result


def run_merge_k_lists_example():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged = merge_k_lists(lists)
    print("Відсортований список:", merged)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--merge", action="store_true")
    args = parser.parse_args()

    if args.merge:
        run_merge_k_lists_example()
    else:
        run_benchmark()


if __name__ == "__main__":
    main()
