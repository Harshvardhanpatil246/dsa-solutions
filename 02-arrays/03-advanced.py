"""Module 2: Arrays - Lesson 3: Advanced
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 128. Product of Array Except Self
def product_except_self(arr):
    out, left = [], 1
    for x in arr:
        out.append(left)
        left *= x
    right = 1
    for i in range(len(arr) - 1, -1, -1):
        out[i] *= right
        right *= arr[i]
    return out
check(product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])

# 129. Leaders in an array
def leaders(arr):
    out, best = [], float("-inf")
    for x in reversed(arr):
        if x > best:
            out.append(x)
            best = x
    return out[::-1]
check(leaders([16, 17, 4, 3, 5, 2]), [17, 5, 2])

# 130. Trapping Rain Water
def trap(height):
    i, j, left, right, water = 0, len(height) - 1, 0, 0, 0
    while i < j:
        if height[i] < height[j]:
            left = max(left, height[i])
            water += left - height[i]
            i += 1
        else:
            right = max(right, height[j])
            water += right - height[j]
            j -= 1
    return water
check(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)

# 131. Container With Most Water
def max_area(height):
    i, j, best = 0, len(height) - 1, 0
    while i < j:
        best = max(best, (j - i) * min(height[i], height[j]))
        if height[i] < height[j]:
            i += 1
        else:
            j -= 1
    return best
check(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)

# 132. 3Sum
def three_sum(arr):
    arr, out = sorted(arr), []
    for i in range(len(arr)):
        if i and arr[i] == arr[i - 1]:
            continue
        left, right = i + 1, len(arr) - 1
        while left < right:
            total = arr[i] + arr[left] + arr[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                out.append([arr[i], arr[left], arr[right]])
                left += 1
                while left < right and arr[left] == arr[left - 1]:
                    left += 1
    return out
check(three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])

# 133. Subarray Sum Equals K
def count_sum_k(arr, k):
    seen, total, count = {0: 1}, 0, 0
    for x in arr:
        total += x
        count += seen.get(total - k, 0)
        seen[total] = seen.get(total, 0) + 1
    return count
check(count_sum_k([1, 1, 1], 2), 2)

# 134. Merge Overlapping Intervals
def merge_intervals(items):
    out = []
    for start, end in sorted(items):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out
check(merge_intervals([[1, 3], [8, 10], [2, 6]]), [[1, 6], [8, 10]])


print("All checks passed")
