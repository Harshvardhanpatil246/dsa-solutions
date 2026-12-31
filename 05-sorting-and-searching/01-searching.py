"""Module 5: Sorting and Searching - Lesson 1: Searching
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 167. Linear search
def linear_search(arr, target):
    for i, x in enumerate(arr):
        if x == target:
            return i
    return -1
check((linear_search([5, 3, 8], 8), linear_search([5], 1)), (2, -1))

# 168. Binary search
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
check((binary_search([1, 3, 5, 7, 9], 7), binary_search([1, 3], 2)), (3, -1))

# 169. First and last position of a value
def first_last(arr, target):
    def border(value):
        low, high = 0, len(arr)
        while low < high:
            mid = (low + high) // 2
            if arr[mid] < value:
                low = mid + 1
            else:
                high = mid
        return low
    start = border(target)
    if start == len(arr) or arr[start] != target:
        return [-1, -1]
    return [start, border(target + 1) - 1]
check(first_last([5, 7, 7, 8, 8, 10], 8), [3, 4])

# 170. Search in a rotated sorted array
def search_rotated(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[low] <= arr[mid]:
            if arr[low] <= target < arr[mid]:
                high = mid - 1
            else:
                low = mid + 1
        elif arr[mid] < target <= arr[high]:
            low = mid + 1
        else:
            high = mid - 1
    return -1
check(search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4)


print("All checks passed")
