"""Module 5: Sorting and Searching - Lesson 2: Sorting
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 171. Bubble sort
def bubble_sort(arr):
    for end in range(len(arr) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return arr
check(bubble_sort([5, 2, 4, 1]), [1, 2, 4, 5])

# 172. Selection sort
def selection_sort(arr):
    for i in range(len(arr)):
        small = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[small]:
                small = j
        arr[i], arr[small] = arr[small], arr[i]
    return arr
check(selection_sort([5, 2, 4, 1]), [1, 2, 4, 5])

# 173. Insertion sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        value, j = arr[i], i - 1
        while j >= 0 and arr[j] > value:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = value
    return arr
check(insertion_sort([5, 2, 4, 1]), [1, 2, 4, 5])

# 174. Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    a, b = merge_sort(arr[:mid]), merge_sort(arr[mid:])
    out = []
    while a and b:
        out.append(a.pop(0) if a[0] <= b[0] else b.pop(0))
    return out + a + b
check(merge_sort([5, 2, 4, 1, 3]), [1, 2, 3, 4, 5])

# 175. Quick sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    same = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + same + quick_sort(right)
check(quick_sort([5, 2, 4, 1, 2]), [1, 2, 2, 4, 5])

# 176. Kth largest element
def kth_largest(arr, k):
    return sorted(arr, reverse=True)[k - 1]
check(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)


print("All checks passed")
