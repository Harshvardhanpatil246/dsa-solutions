"""Module 1: Numbers - Lesson 3: Special numbers
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# helper from question 43
def power(a, b):
    result = 1
    for _ in range(b):
        result *= a
    return result


# helper from question 15
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


# 24. Armstrong number, and all of them in a range
def is_armstrong(n):
    power = len(str(n))
    return n == sum(int(ch) ** power for ch in str(n))
check((is_armstrong(153), is_armstrong(154)), (True, False))
check([n for n in range(100, 1000) if is_armstrong(n)], [153, 370, 371, 407])

# 25. Perfect number
def proper_divisor_sum(n):
    return sum(i for i in range(1, n // 2 + 1) if n % i == 0)
def is_perfect(n):
    return n > 1 and proper_divisor_sum(n) == n
check((is_perfect(28), is_perfect(12)), (True, False))

# 26. Strong number
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
def is_strong(n):
    return n == sum(factorial(int(ch)) for ch in str(n))
check(is_strong(145), True)

# 27. Harshad number
def is_harshad(n):
    return n % digit_sum(n) == 0
check((is_harshad(18), is_harshad(19)), (True, False))

# 28. Automorphic number
def is_automorphic(n):
    return str(n * n).endswith(str(n))
check((is_automorphic(25), is_automorphic(7)), (True, False))

# 29. Abundant number
def is_abundant(n):
    return proper_divisor_sum(n) > n
check((is_abundant(12), is_abundant(8)), (True, False))

# 30. Friendly pair: divisor sum (including the number) / number is equal
def is_friendly(a, b):
    sum_a = proper_divisor_sum(a) + a
    sum_b = proper_divisor_sum(b) + b
    return sum_a * b == sum_b * a
check(is_friendly(6, 28), True)

# 31. Perfect square
def is_square(n):
    i = 0
    while i * i < n:
        i += 1
    return i * i == n
check((is_square(49), is_square(50)), (True, False))


print("All checks passed")
