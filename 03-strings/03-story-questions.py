"""Module 3: Strings - Lesson 3: Story questions
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 99. Cut a string into pieces of length L; most 'a's in one piece
def max_a(s, size):
    best = 0
    for i in range(0, len(s), size):
        best = max(best, s[i:i + size].count("a"))
    return best
check(max_a("bbbaaababa", 3), 3)

# 100. Difference between the number of * and #
def star_hash(s):
    return s.count("*") - s.count("#")
check(star_hash("###***"), 0)


print("All checks passed")
