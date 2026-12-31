"""Module 4: Hashing - Lesson 2: Dictionary problems
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 155. Frequency of each array element
def frequency(arr):
    count = {}
    for x in arr:
        count[x] = count.get(x, 0) + 1
    return count
check(frequency([1, 2, 2, 3, 2]), {1: 1, 2: 3, 3: 1})

# 156. Find all duplicates
def duplicates(arr):
    seen, out = set(), []
    for x in arr:
        if x in seen and x not in out:
            out.append(x)
        seen.add(x)
    return out
check(duplicates([4, 3, 2, 4, 3, 4]), [4, 3])

# 157. Count pairs with a given sum
def count_pairs(arr, target):
    seen, total = {}, 0
    for x in arr:
        total += seen.get(target - x, 0)
        seen[x] = seen.get(x, 0) + 1
    return total
check(count_pairs([1, 5, 7, -1, 5], 6), 3)

# 158. Group anagrams
def group_anagrams(words):
    groups = {}
    for w in words:
        groups.setdefault("".join(sorted(w)), []).append(w)
    return list(groups.values())
check(group_anagrams(["eat", "tea", "tan", "ate", "nat"]), [["eat", "tea", "ate"], ["tan", "nat"]])

# 159. Sort elements by frequency
def by_frequency(arr):
    count = {}
    for x in arr:
        count[x] = count.get(x, 0) + 1
    return sorted(arr, key=lambda x: (-count[x], x))
check(by_frequency([2, 3, 2, 4, 5, 2, 3]), [2, 2, 2, 3, 3, 4, 5])

# 160. Merge two dictionaries, adding values of common keys
def merge_add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, 0) + value
    return out
check(merge_add({"x": 1, "y": 2}, {"y": 3, "z": 4}), {"x": 1, "y": 5, "z": 4})

# 161. Key with the highest value
def top_key(data):
    return max(data, key=data.get)
check(top_key({"asha": 72, "ravi": 91, "neha": 85}), "ravi")

# 162. Invert a dictionary
def invert(data):
    out = {}
    for key, value in data.items():
        out.setdefault(value, []).append(key)
    return out
check(invert({"a": 1, "b": 2, "c": 1}), {1: ["a", "c"], 2: ["b"]})

# 163. Sort a dictionary by value
def sort_by_value(data):
    return dict(sorted(data.items(), key=lambda item: item[1]))
check(list(sort_by_value({"a": 3, "b": 1, "c": 2})), ["b", "c", "a"])

# 164. Longest consecutive sequence
def longest_consecutive(arr):
    values, best = set(arr), 0
    for x in values:
        if x - 1 not in values:
            end = x
            while end + 1 in values:
                end += 1
            best = max(best, end - x + 1)
    return best
check(longest_consecutive([100, 4, 200, 1, 3, 2]), 4)

# 165. Check whether two strings are isomorphic
def isomorphic(a, b):
    if len(a) != len(b):
        return False
    pairs = set(zip(a, b))
    return len(pairs) == len(set(a)) == len(set(b))
check((isomorphic("egg", "add"), isomorphic("foo", "bar")), (True, False))

# 166. Is one array a subset of another?
def is_subset(a, b):
    return set(b) <= set(a)
check((is_subset([1, 2, 3, 4], [2, 4]), is_subset([1, 2], [3])), (True, False))


print("All checks passed")
