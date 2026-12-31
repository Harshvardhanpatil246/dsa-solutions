"""Module 8: Pattern Printing - Lesson 2: Star patterns
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 135. Inverted star triangle
def inverted(n):
    return ["*" * i for i in range(n, 0, -1)]
check(inverted(3), ["***", "**", "*"])

# 136. Right-aligned triangle
def right_aligned(n):
    return [" " * (n - i) + "*" * i for i in range(1, n + 1)]
check(right_aligned(3), ["  *", " **", "***"])

# 137. Inverted pyramid
def inverted_pyramid(n):
    return [" " * (n - i) + "*" * (2 * i - 1) for i in range(n, 0, -1)]
check(inverted_pyramid(3), ["*****",
                            " ***",
                            "  *"])

# 138. Diamond
def diamond(n):
    rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
    return [" " * (n - i) + "*" * (2 * i - 1) for i in rows]
check(diamond(3), ["  *",
                   " ***",
                   "*****",
                   " ***",
                   "  *"])

# 139. Hollow square
def hollow_square(n):
    return ["*" * n if i in (0, n - 1) else "*" + " " * (n - 2) + "*" for i in range(n)]
check(hollow_square(4), ["****",
                         "*  *",
                         "*  *",
                         "****"])

# 140. Hollow pyramid
def hollow_pyramid(n):
    out = []
    for i in range(1, n + 1):
        width = 2 * i - 1
        row = "*" * width if i in (1, n) else "*" + " " * (width - 2) + "*"
        out.append(" " * (n - i) + row)
    return out
check(hollow_pyramid(4), ["   *",
                          "  * *",
                          " *   *",
                          "*******"])

# 141. Butterfly
def butterfly(n):
    rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
    return ["*" * i + " " * (2 * (n - i)) + "*" * i for i in rows]
check(butterfly(3), ["*    *",
                     "**  **",
                     "******",
                     "**  **",
                     "*    *"])

# 142. Hourglass
def hourglass(n):
    rows = list(range(n, 0, -1)) + list(range(2, n + 1))
    return [" " * (n - i) + "*" * (2 * i - 1) for i in rows]
check(hourglass(3), ["*****",
                     " ***",
                     "  *",
                     " ***",
                     "*****"])

# 143. Rhombus
def rhombus(n):
    return [" " * (n - i) + "*" * n for i in range(1, n + 1)]
check(rhombus(3), ["  ***", " ***", "***"])

# 144. X pattern
def x_pattern(n):
    return ["".join("*" if j in (i, n - 1 - i) else " " for j in range(n)).rstrip() for i in range(n)]
check(x_pattern(5), ["*   *",
                     " * *",
                     "  *",
                     " * *",
                     "*   *"])


print("All checks passed")
