"""Module 1: Numbers - Lesson 4: Primes and factors
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 32. Prime number
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
check([is_prime(1), is_prime(2), is_prime(29), is_prime(49)], [False, True, True, False])

# 33. Primes in a range
def primes_between(a, b):
    return [n for n in range(a, b + 1) if is_prime(n)]
check(primes_between(10, 30), [11, 13, 17, 19, 23, 29])

# 34. All factors, and their sum
def factors(n):
    return [i for i in range(1, n + 1) if n % i == 0]
check((factors(12), sum(factors(12))), ([1, 2, 3, 4, 6, 12], 28))

# 35. Prime factors
def prime_factors(n):
    out, i = [], 2
    while n > 1:
        while n % i == 0:
            out.append(i)
            n //= i
        i += 1
    return out
check(prime_factors(60), [2, 2, 3, 5])

# 36. HCF (GCD)
def hcf(a, b):
    while b:
        a, b = b, a % b
    return a
check(hcf(48, 18), 6)

# 37. LCM of two, then three numbers
def lcm(a, b):
    return a * b // hcf(a, b)
check((lcm(4, 6), lcm(lcm(4, 6), 10)), (12, 60))

# 38. Can a number be written as the sum of two primes?
def two_primes(n):
    for i in range(2, n // 2 + 1):
        if is_prime(i) and is_prime(n - i):
            return i, n - i
    return None
check((two_primes(34), two_primes(11)), ((3, 31), None))

# 39. Add two fractions
def add_fractions(a, b, c, d):
    top, bottom = a * d + c * b, b * d
    g = hcf(top, bottom)
    return f"{top // g}/{bottom // g}"
check(add_fractions(1, 2, 1, 3), "5/6")
check(add_fractions(1, 4, 1, 4), "1/2")

# 40. How many numbers from 1 to N have exactly X divisors
def count_with_divisors(n, x):
    return sum(1 for i in range(1, n + 1) if len(factors(i)) == x)
check(count_with_divisors(10, 2), 4)


print("All checks passed")
