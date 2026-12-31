"""Module 6: Matrix - Lesson 1: Matrix basics
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 177. Sum of each row and column
def row_col_sums(m):
    return [sum(row) for row in m], [sum(col) for col in zip(*m)]
check(row_col_sums([[1, 2], [3, 4]]), ([3, 7], [4, 6]))

# 178. Transpose a matrix
def transpose(m):
    return [list(col) for col in zip(*m)]
check(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])

# 179. Rotate a square matrix by 90 degrees clockwise
def rotate_90(m):
    return [list(col) for col in zip(*m[::-1])]
check(rotate_90([[1, 2], [3, 4]]), [[3, 1], [4, 2]])

# 180. Add two matrices
def add_matrix(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]
check(add_matrix([[1, 2]], [[3, 4]]), [[4, 6]])

# 181. Multiply two matrices
def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]
check(multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]), [[19, 22], [43, 50]])

# 182. Diagonal sum
def diagonal_sum(m):
    n = len(m)
    total = sum(m[i][i] + m[i][n - 1 - i] for i in range(n))
    return total - m[n // 2][n // 2] if n % 2 else total
check(diagonal_sum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 25)

# 183. Spiral order
def spiral(m):
    out = []
    while m:
        out += m[0]
        m = [list(col) for col in zip(*m[1:])][::-1]
    return out
check(spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4, 5])

# 184. Search in a sorted matrix
def search_matrix(m, target):
    i, j = 0, len(m[0]) - 1
    while i < len(m) and j >= 0:
        if m[i][j] == target:
            return True
        if m[i][j] > target:
            j -= 1
        else:
            i += 1
    return False
check((search_matrix([[1, 4], [2, 5]], 2), search_matrix([[1, 4], [2, 5]], 3)), (True, False))


print("All checks passed")
