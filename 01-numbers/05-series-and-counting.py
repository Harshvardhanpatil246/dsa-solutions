"""Module 1: Numbers - Lesson 5: Series and counting
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# helper from question 26
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# 41. Fibonacci: first N terms, and the Nth term by recursion
def fibonacci(n):
    out, a, b = [], 0, 1
    for _ in range(n):
        out.append(a)
        a, b = b, a + b
    return out
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
check(fibonacci(8), [0, 1, 1, 2, 3, 5, 8, 13])
check(fib(7), 13)

# 42. Factorial: loop (factorial, question 26) and recursion
def factorial_rec(n):
    return 1 if n <= 1 else n * factorial_rec(n - 1)
check((factorial(5), factorial_rec(5), factorial(0)), (120, 120, 1))

# 43. Power without ** or pow()
def power(a, b):
    result = 1
    for _ in range(b):
        result *= a
    return result
check(power(2, 10), 1024)

# 44. Ways to seat N people in R seats (nPr)
def npr(n, r):
    return factorial(n) // factorial(n - r)
check(npr(5, 3), 60)

# 45. Handshakes among N people
def handshakes(n):
    return n * (n - 1) // 2
check(handshakes(10), 45)

# 46. Seat N people round a table, two of them always together
def round_table(n):
    return 2 * factorial(n - 2)
check(round_table(4), 4)

# 47. Nth row of Pascal's triangle
def pascal_row(n):
    row = [1]
    for _ in range(n - 1):
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    return row
check(pascal_row(5), [1, 4, 6, 4, 1])

# 48. Mixed series 1, 1, 2, 3, 4, 9, 8, 27, ... : Nth term
def mixed_series(n):
    if n % 2:
        return 2 ** (n // 2)
    return 3 ** (n // 2 - 1)
check([mixed_series(i) for i in range(1, 9)], [1, 1, 2, 3, 4, 9, 8, 27])


print("All checks passed")
