"""Module 2: Arrays - Lesson 1: Basic operations
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 105. Find the largest element
def largest_element(arr):
    best = arr[0]
    for x in arr:
        if x > best:
            best = x
    return best
check(largest_element([7, 2, 9, 4]), 9)

# 106. Find the smallest element
def smallest_element(arr):
    best = arr[0]
    for x in arr:
        if x < best:
            best = x
    return best
check(smallest_element([7, 2, 9, 4]), 2)

# 107. Find the second-largest element
def second_largest(arr):
    first = second = float("-inf")
    for x in arr:
        if x > first:
            first, second = x, first
        elif first > x > second:
            second = x
    return None if second == float("-inf") else second
check((second_largest([10, 5, 20, 20, 8]), second_largest([4, 4])), (10, None))

# 108. Reverse an array
def reverse_array(arr):
    i, j = 0, len(arr) - 1
    while i < j:
        arr[i], arr[j] = arr[j], arr[i]
        i, j = i + 1, j - 1
    return arr
check(reverse_array([1, 2, 3, 4, 5]), [5, 4, 3, 2, 1])

# 109. Check whether an array is sorted
def is_sorted(arr):
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            return False
    return True
check((is_sorted([1, 2, 2, 5]), is_sorted([1, 3, 2])), (True, False))

# 110. Remove duplicates from a sorted array
def remove_duplicates(arr):
    if not arr:
        return []
    slow = 0
    for fast in range(1, len(arr)):
        if arr[fast] != arr[slow]:
            slow += 1
            arr[slow] = arr[fast]
    return arr[:slow + 1]
check(remove_duplicates([1, 1, 2, 2, 3]), [1, 2, 3])

# 111. Move all zeros to the end
def move_zeros(arr):
    slow = 0
    for fast in range(len(arr)):
        if arr[fast] != 0:
            arr[slow], arr[fast] = arr[fast], arr[slow]
            slow += 1
    return arr
check(move_zeros([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0])

# 112. Left rotate an array by one position
def rotate_left_one(arr):
    if arr:
        first = arr[0]
        for i in range(len(arr) - 1):
            arr[i] = arr[i + 1]
        arr[-1] = first
    return arr
check(rotate_left_one([1, 2, 3, 4]), [2, 3, 4, 1])

# 113. Rotate an array by K positions (to the right)
def rotate_by_k(arr, k):
    if not arr:
        return arr
    k %= len(arr)
    return arr[len(arr) - k:] + arr[:len(arr) - k]
check(rotate_by_k([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3])

# 114. Find the missing number in an array
def missing_number(arr, n):
    return n * (n + 1) // 2 - sum(arr)
check(missing_number([1, 2, 4, 5], 5), 3)


print("All checks passed")
