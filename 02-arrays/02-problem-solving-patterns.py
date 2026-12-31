"""Module 2: Arrays - Lesson 2: Problem-solving patterns
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 115. Two Sum
def two_sum(arr, target):
    seen = {}
    for i, x in enumerate(arr):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []
check(two_sum([2, 7, 11, 15], 9), [0, 1])

# 116. Best Time to Buy and Sell Stock
def max_profit(prices):
    low, best = float("inf"), 0
    for p in prices:
        low = min(low, p)
        best = max(best, p - low)
    return best
check(max_profit([7, 1, 5, 3, 6, 4]), 5)

# 117. Maximum Subarray Sum (Kadane's Algorithm)
def max_subarray(arr):
    best = current = arr[0]
    for x in arr[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best
check(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)

# 118. Majority Element
def majority(arr):
    value, votes = None, 0
    for x in arr:
        if votes == 0:
            value = x
        votes += 1 if x == value else -1
    return value
check(majority([2, 2, 1, 1, 1, 2, 2]), 2)

# 119. Find the element that appears once
def appears_once(arr):
    result = 0
    for x in arr:
        result ^= x
    return result
check(appears_once([4, 1, 2, 1, 2]), 4)

# 120. Union of two sorted arrays
def union(a, b):
    return sorted(set(a) | set(b))
check(union([1, 2, 2, 3], [2, 4]), [1, 2, 3, 4])

# 121. Intersection of two arrays
def intersection(a, b):
    return sorted(set(a) & set(b))
check(intersection([1, 2, 2, 3], [2, 3, 5]), [2, 3])

# 122. Rearrange array elements by sign
def rearrange(arr):
    pos = [x for x in arr if x >= 0]
    neg = [x for x in arr if x < 0]
    out = []
    for p, n in zip(pos, neg):
        out += [p, n]
    return out
check(rearrange([3, 1, -2, -5, 2, -4]), [3, -2, 1, -5, 2, -4])

# 123. Sort array of 0s, 1s, 2s (Dutch National Flag)
def sort_012(arr):
    low, mid, high = 0, 0, len(arr) - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low, mid = low + 1, mid + 1
        elif arr[mid] == 2:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
        else:
            mid += 1
    return arr
check(sort_012([2, 0, 2, 1, 1, 0]), [0, 0, 1, 1, 2, 2])

# 124. Longest subarray with sum K
def longest_sum_k(arr, k):
    first, total, best = {0: -1}, 0, 0
    for i, x in enumerate(arr):
        total += x
        if total - k in first:
            best = max(best, i - first[total - k])
        first.setdefault(total, i)
    return best
check(longest_sum_k([10, 5, 2, 7, 1, 9], 15), 4)

# 125. Maximum consecutive ones
def max_ones(arr):
    best = run = 0
    for x in arr:
        run = run + 1 if x == 1 else 0
        best = max(best, run)
    return best
check(max_ones([1, 1, 0, 1, 1, 1]), 3)

# 126. Find the duplicate number
def find_duplicate(arr):
    seen = set()
    for x in arr:
        if x in seen:
            return x
        seen.add(x)
    return None
check(find_duplicate([1, 3, 4, 2, 2]), 2)

# 127. Merge two sorted arrays
def merge_sorted(a, b):
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out + a[i:] + b[j:]
check(merge_sorted([1, 4, 6], [2, 3, 7]), [1, 2, 3, 4, 6, 7])


print("All checks passed")
