"""Module 1: Numbers - Lesson 2: Working with digits
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 14. Count the digits
def count_digits(n):
    n = abs(n)
    if n == 0:
        return 1
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count
check((count_digits(5072), count_digits(0)), (4, 1))

# 15. Sum of digits
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
check(digit_sum(1234), 10)

# 16. Reverse a number (keep the sign)
def reverse_number(n):
    negative, n, rev = n < 0, abs(n), 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return -rev if negative else rev
check((reverse_number(1230), reverse_number(-45)), (321, -54))

# 17. Palindrome number
def is_palindrome_number(n):
    return n >= 0 and n == reverse_number(n)
check((is_palindrome_number(121), is_palindrome_number(123)), (True, False))

# 18. Add the digits until one digit is left.
#     TCS version: add up the digits of N, R times over, then reduce to one digit.
def single_digit(n):
    while n > 9:
        n = digit_sum(n)
    return n
def repeated_digit_sum(n, r):
    return single_digit(digit_sum(n) * r)
check(single_digit(9875), 2)
check((repeated_digit_sum(99, 3), repeated_digit_sum(99, 0)), (9, 0))

# 19. Product of digits
def digit_product(n):
    product = 1
    for ch in str(n):
        product *= int(ch)
    return product
check(digit_product(234), 24)

# 20. Sum of odd digits minus sum of even digits
def odd_minus_even(n):
    odd = even = 0
    for ch in str(n):
        d = int(ch)
        if d % 2:
            odd += d
        else:
            even += d
    return odd - even
check(odd_minus_even(4593), 13)

# 21. Count how often one digit appears
def count_digit(n, digit):
    count = 0
    for ch in str(n):
        if ch == str(digit):
            count += 1
    return count
check(count_digit(122325, 2), 3)

# 22. Largest and smallest digit
def max_min_digit(n):
    big, small = 0, 9
    for ch in str(n):
        d = int(ch)
        big = d if d > big else big
        small = d if d < small else small
    return big, small
check(max_min_digit(4827), (8, 2))

# 23. Replace every 0 with 1
def zeros_to_ones(n):
    return int(str(n).replace("0", "1"))
check(zeros_to_ones(10203), 11213)


print("All checks passed")
