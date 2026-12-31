"""Module 1: Numbers - Lesson 8: Story questions
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# helper from question 4
def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or y % 400 == 0


# helper from question 13
def days_in_month(month, year):
    if month == 2:
        return 29 if is_leap(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31


# 95. Sundays in the first n days of a month that starts on a given weekday
def count_sundays(start, n):
    days = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
    first_sunday = 7 - days.index(start)       # day number of the first Sunday
    return 0 if n < first_sunday else 1 + (n - first_sunday) // 7
check((count_sundays("mon", 13), count_sundays("sun", 30)), (1, 5))

# 96. Odd-even traffic fine
def total_fine(last_digits, date, fine):
    return sum(fine for d in last_digits if d % 2 != date % 2)
check(total_fine([5, 2, 3, 7], 12, 200), 600)

# 97. Price slabs. Example: 5% off from 1000, 10% off from 5000, 15% off from 10000
def final_price(amount):
    if amount >= 10000:
        off = 15
    elif amount >= 5000:
        off = 10
    elif amount >= 1000:
        off = 5
    else:
        off = 0
    return f"{amount * (100 - off) / 100:.2f}"
check((final_price(6000), final_price(999)), ("5400.00", "999.00"))

# 98. Two-wheelers and four-wheelers from total vehicles V and wheels W
def vehicles(v, w):
    if w % 2 or w < 2 * v or w > 4 * v:
        return "INVALID INPUT"
    four = (w - 2 * v) // 2
    return v - four, four
check(vehicles(200, 540), (130, 70))

# 101. Count numbers from n1 to n2 with no repeated digit
def no_repeats(n1, n2):
    return sum(1 for n in range(n1, n2 + 1) if len(set(str(n))) == len(str(n)))
check(no_repeats(11, 15), 4)

# 102. Weekday from a date, without the datetime module
def weekday(d, m, y):
    days = 0
    for year in range(1, y):
        days += 366 if is_leap(year) else 365
    for month in range(1, m):
        days += days_in_month(month, y)
    days += d
    return ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][days % 7]
import datetime
for test in [(15, 8, 1947), (29, 2, 2024), (31, 12, 2026)]:
    check(weekday(*test), datetime.date(test[2], test[1], test[0]).strftime("%A"))

# 103. Count borrows when subtracting b from a (a >= b)
def count_borrows(a, b):
    count = borrow = 0
    while b > 0 or borrow:
        if a % 10 - borrow < b % 10:
            count += 1
            borrow = 1
        else:
            borrow = 0
        a //= 10
        b //= 10
    return count
check((count_borrows(754, 658), count_borrows(1000, 1)), (2, 3))

# 104. Numbers from 0 to N whose neighbouring digits differ by exactly 1
def stepping(n):
    out = []
    for i in range(n + 1):
        s = str(i)
        if all(abs(int(s[k]) - int(s[k + 1])) == 1 for k in range(len(s) - 1)):
            out.append(i)
    return out
check(stepping(25), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 21, 23])


print("All checks passed")
