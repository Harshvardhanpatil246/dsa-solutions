"""Module 1: Numbers - Lesson 6: Number systems and bits
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


DIGITS = "0123456789ABCDEF"
# 49 and 51. Decimal to binary, octal, hexadecimal
def from_decimal(n, base):
    if n == 0:
        return "0"
    out = ""
    while n > 0:
        out = DIGITS[n % base] + out
        n //= base
    return out
check(from_decimal(10, 2), "1010")
check((from_decimal(255, 8), from_decimal(255, 16)), ("377", "FF"))

# 50 and 52. Binary, octal, hexadecimal to decimal
def to_decimal(text, base):
    value = 0
    for ch in text.upper():
        value = value * base + DIGITS.index(ch)
    return value
check(to_decimal("1010", 2), 10)
check((to_decimal("377", 8), to_decimal("1B0", 16)), (255, 432))

# 53. Binary to octal, and octal to binary (go through decimal)
check(from_decimal(to_decimal("101110", 2), 8), "56")
check(from_decimal(to_decimal("56", 8), 2), "101110")

# 54. Toggle every bit
def toggle_bits(n):
    flipped = "".join("1" if ch == "0" else "0" for ch in from_decimal(n, 2))
    return to_decimal(flipped, 2)
check(toggle_bits(10), 5)

# 55. Count the 1s in binary
def count_ones(n):
    count = 0
    while n > 0:
        n = n & (n - 1)     # removes the last 1
        count += 1
    return count
check(count_ones(13), 3)

# 56. Number to words (0 to 9999)
ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen "
        "fourteen fifteen sixteen seventeen eighteen nineteen").split()
TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def to_words(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000:
        size, name = 100, " hundred"
    else:
        size, name = 1000, " thousand"
    rest = n % size
    return to_words(n // size) + name + ("" if rest == 0 else " " + to_words(rest))
check(to_words(345), "three hundred forty five")
check(to_words(9012), "nine thousand twelve")

# 57. Roman numeral to number
def roman(text):
    value = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i in range(len(text)):
        if i + 1 < len(text) and value[text[i]] < value[text[i + 1]]:
            total -= value[text[i]]
        else:
            total += value[text[i]]
    return total
check(roman("XIV"), 14)
check(roman("MCMXCIV"), 1994)


print("All checks passed")
