"""Module 7: Recursion - Lesson 1: Recursion basics
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 185. Print numbers from 1 to N
def numbers_up_to(n):
    return [] if n == 0 else numbers_up_to(n - 1) + [n]
check(numbers_up_to(4), [1, 2, 3, 4])

# 186. Sum of an array
def array_sum(arr):
    return 0 if not arr else arr[0] + array_sum(arr[1:])
check(array_sum([1, 2, 3]), 6)

# 187. Reverse a string
def reverse_text(s):
    return s if len(s) <= 1 else reverse_text(s[1:]) + s[0]
check(reverse_text("code"), "edoc")

# 188. Fast power
def fast_power(a, b):
    if b == 0:
        return 1
    half = fast_power(a, b // 2)
    return half * half * (a if b % 2 else 1)
check(fast_power(2, 10), 1024)

# 189. All subsets
def subsets(arr):
    if not arr:
        return [[]]
    rest = subsets(arr[1:])
    return rest + [[arr[0]] + s for s in rest]
check(subsets([1, 2]), [[], [2], [1], [1, 2]])

# 190. Tower of Hanoi
def hanoi(n, a="A", b="B", c="C"):
    if n == 0:
        return []
    return hanoi(n - 1, a, c, b) + [(a, c)] + hanoi(n - 1, b, a, c)
check((len(hanoi(3)), hanoi(1)), (7, [("A", "C")]))

# 191. Balanced brackets of N pairs
def brackets(n, opened=0, closed=0, text=""):
    if len(text) == 2 * n:
        return [text]
    out = []
    if opened < n:
        out += brackets(n, opened + 1, closed, text + "(")
    if closed < opened:
        out += brackets(n, opened, closed + 1, text + ")")
    return out
check(brackets(2), ["(())", "()()"])

# 192. Ways to climb N stairs (1 or 2 steps)
def stairs(n, memo={}):
    if n <= 1:
        return 1
    if n not in memo:
        memo[n] = stairs(n - 1) + stairs(n - 2)
    return memo[n]
check((stairs(4), stairs(30)), (5, 1346269))


print("All checks passed")
