"""Module 8: Pattern Printing - Lesson 3: Number and letter patterns
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 145. Floyd's triangle
def floyd(n):
    out, num = [], 1
    for i in range(1, n + 1):
        out.append(" ".join(str(num + j) for j in range(i)))
        num += i
    return out
check(floyd(3), ["1", "2 3", "4 5 6"])

# 146. Repeated number triangle
def repeated(n):
    return [str(i) * i for i in range(1, n + 1)]
check(repeated(3), ["1", "22", "333"])

# 147. Inverted number triangle
def inverted_numbers(n):
    return ["".join(str(j) for j in range(1, i + 1)) for i in range(n, 0, -1)]
check(inverted_numbers(3), ["123", "12", "1"])

# 148. Palindrome number pyramid
def palindrome_pyramid(n):
    out = []
    for i in range(1, n + 1):
        left = "".join(str(j) for j in range(1, i + 1))
        out.append(" " * (n - i) + left + left[-2::-1])
    return out
check(palindrome_pyramid(3), ["  1",
                              " 121",
                              "12321"])

# 149. Binary (0-1) triangle
def binary_triangle(n):
    return ["".join("1" if (i + j) % 2 == 0 else "0" for j in range(i + 1)) for i in range(n)]
check(binary_triangle(4), ["1", "01", "101", "0101"])

# 150. Pascal's triangle pattern
def pascal_triangle(n):
    out, row = [], [1]
    for i in range(n):
        out.append(" " * (n - i - 1) + " ".join(map(str, row)))
        row = [a + b for a, b in zip([0] + row, row + [0])]
    return out
check(pascal_triangle(4), ["   1",
                           "  1 1",
                           " 1 2 1",
                           "1 3 3 1"])

# 151. Alphabet triangle
def alphabet(n):
    return ["".join(chr(65 + j) for j in range(i)) for i in range(1, n + 1)]
check(alphabet(3), ["A", "AB", "ABC"])

# 152. Repeated letter triangle
def repeated_letters(n):
    return [chr(65 + i) * (i + 1) for i in range(n)]
check(repeated_letters(3), ["A", "BB", "CCC"])

# 153. Alphabet pyramid
def alphabet_pyramid(n):
    out = []
    for i in range(n):
        left = "".join(chr(65 + j) for j in range(i + 1))
        out.append(" " * (n - i - 1) + left + left[-2::-1])
    return out
check(alphabet_pyramid(3), ["  A",
                            " ABA",
                            "ABCBA"])

# 154. Concentric number square
def concentric(n):
    size = 2 * n - 1
    return ["".join(str(n - min(i, j, size - 1 - i, size - 1 - j)) for j in range(size)) for i in range(size)]
check(concentric(3), ["33333",
                      "32223",
                      "32123",
                      "32223",
                      "33333"])


print("All checks passed")
