"""Module 8: Pattern Printing - Lesson 1: Basic patterns
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 58. Star triangle
def star_triangle(n):
    return ["*" * i for i in range(1, n + 1)]
check(star_triangle(3), ["*", "**", "***"])

# 59. Star pyramid
def pyramid(n):
    return [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]
check(pyramid(3), ["  *", " ***", "*****"])

# 60. Number triangle
def number_triangle(n):
    return ["".join(str(j) for j in range(1, i + 1)) for i in range(1, n + 1)]
check(number_triangle(3), ["1", "12", "123"])

# 61. Trapezium: here, rows of 3, 5 and 7 stars, centred
def trapezium(n):
    return [" " * (n - i) + "*" * (n + 2 * (i - 1)) for i in range(1, n + 1)]
check(trapezium(3), ["  ***", " *****", "*******"])


print("All checks passed")
