"""Module 4: Hashing - Lesson 1: Counting with a dictionary
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 67. Count each character
def char_count(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    return count
check(char_count("hello"), {"h": 1, "e": 1, "l": 2, "o": 1})

# 68. Count each word
def word_count(s):
    count = {}
    for w in s.split():
        count[w] = count.get(w, 0) + 1
    return count
check(word_count("red blue red"), {"red": 2, "blue": 1})

# 69. Most frequent character
def most_frequent(s):
    count = char_count(s)
    best = s[0]
    for ch in s:
        if count[ch] > count[best]:
            best = ch
    return best
check(most_frequent("banana"), "a")

# 70. First character that does not repeat
def first_unique(s):
    count = char_count(s)
    for ch in s:
        if count[ch] == 1:
            return ch
    return -1
check((first_unique("swiss"), first_unique("aabb")), ("w", -1))

# 73. Anagram
def is_anagram(a, b):
    return char_count(a) == char_count(b)
check((is_anagram("listen", "silent"), is_anagram("rat", "car")), (True, False))

# 92. Can the letters be rearranged into a palindrome?
def can_be_palindrome(s):
    odd = sum(1 for c in char_count(s).values() if c % 2)
    return odd <= 1
check((can_be_palindrome("civic"[::-1]), can_be_palindrome("ivicc"), can_be_palindrome("hello")), (True, True, False))


print("All checks passed")
