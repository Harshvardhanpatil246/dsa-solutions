"""Module 1: Numbers - Lesson 1: Conditions and formulas
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 1. Even or odd
def even_or_odd(n):
    return "Even" if n % 2 == 0 else "Odd"
check(even_or_odd(7), "Odd")

# 2. Positive, negative or zero
def sign(n):
    if n > 0:
        return "Positive"
    if n < 0:
        return "Negative"
    return "Zero"
check(sign(-4), "Negative")

# 3. Largest of three numbers
def largest(a, b, c):
    big = a
    if b > big:
        big = b
    if c > big:
        big = c
    return big
check(largest(4, 9, 7), 9)

# 4. Leap year
def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
check([is_leap(1900), is_leap(2000), is_leap(2024)], [False, True, True])

# 5. Swap two numbers without a third variable
def swap(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b          # Python shortcut: a, b = b, a
check(swap(5, 8), (8, 5))

# 6. Sum of 1 to N
def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total         # formula: n * (n + 1) // 2
check(sum_to_n(10), 55)

# 7. Sum of numbers from m to n divisible by both 3 and 5
def sum_div_3_and_5(m, n):
    total = 0
    for i in range(m, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            total += i
    return total
check(sum_div_3_and_5(1, 50), 90)

# 8. AP: Nth term and sum. GP: sum
def ap_term(a, d, n):
    return a + (n - 1) * d
def ap_sum(a, d, n):
    return n * (2 * a + (n - 1) * d) // 2
def gp_sum(a, r, n):
    total, term = 0, a
    for _ in range(n):
        total += term
        term *= r
    return total
check((ap_term(2, 3, 5), ap_sum(2, 3, 5), gp_sum(2, 3, 4)), (14, 40, 80))

# 9. Print 1 to 100 without a for loop
def one_to(n):
    out, i = [], 1
    while i <= n:
        out.append(i)
        i += 1
    return out
check(one_to(100), list(range(1, 101)))

# 10. Multiplication table in a list
def table(n):
    return [n * i for i in range(1, 11)]
check(table(7), [7, 14, 21, 28, 35, 42, 49, 56, 63, 70])

# 11. Simple calculator
def calc(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b if b != 0 else "Cannot divide by zero"
    return "Invalid operator"
check((calc(8, "/", 2), calc(8, "/", 0)), (4.0, "Cannot divide by zero"))

# 12. Roots of a quadratic equation
def roots(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return "No real roots"
    return (-b + d ** 0.5) / (2 * a), (-b - d ** 0.5) / (2 * a)
check(roots(1, -5, 6), (3.0, 2.0))
check(roots(1, 1, 1), "No real roots")

# 13. Days in a given month
def days_in_month(month, year):
    if month == 2:
        return 29 if is_leap(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31
check(days_in_month(2, 2024), 29)


print("All checks passed")
