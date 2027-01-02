# 1. Even or odd
def even_odd(n):
    if n% 2 == 0:
        return "even"
    else:
        return "odd"


# 2. Positive, negative or zero
def positive_negative(n):
    if n>0:
        return "positive"
    elif n<0:
        return "negative"
    else:
        return "Zero"


# 4. Leap year
def leap_year(n):
    if n<0:
        return "not a leap year"
    return (n%400 == 0) or (n%4 == 0 and n%100 != 0)


# 5. Swap two numbers without a third variable
def swap(a,b):
    a,b = b,a
    return a,b


# 6. Sum of 1 to N
def sum_1to_n(n):
    total_sum = 0
    for i in range(1, n+1):
        total_sum = total_sum+i
    return total_sum


# 7. Sum of numbers from m to n divisible by both 3 and 5
def sum_div_3_and_5(m, n):
    total = 0
    for i in range(m, n+1):
        if (i%3 ==0) and (i%5==0):
            total = total + i
    return total


# 9. Print 1 to 100 without a for loop
def sum_1to100():
    i=1
    out=[]
    while i <=100:
        out.append(i)
        i+=1
    return out


# 10. Multiplication table in a list
def table(n):
    table = []
    for i in range(1, 11):
        mul = i * n
        table.append(mul)
    return table


# 11. Simple calculator
def calculator(a, op, b):
    if op == "+":
        return a+b
    if op =="*":
        return a*b
    if op=="-":
        return a-b
    if op=="/":
        return a/b if b!=0 else "cannot divide by zero"
    else:
        return "invalid operator"


# 3. Largest of three numbers
# (fixed: >= so equal numbers work)
def largest(a,b,c):
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


# 13. Days in a given month
def leap_year(n):
    return (n%400 == 0) or (n%4==0 and n%100!=0)

def days_of_month(month, year):
    if month == 2:
        return 29 if (leap_year(year)) else 28
    if month in (4, 6, 9, 11):
        return 30
    else:
        return 31


# 1004. Reverse a number
# Note: works for positive numbers. For negative numbers add n = abs(n) after the sign line.
def reverse_no(n):
    sign = -1 if n<0 else 1
    rev = 0
    while n>0:
        rev = rev*10 + n%10
        n= n//10
    return rev * sign


# 1005. Palindrome number
def reverse_no(n):
    sign = -1 if n<0 else 1
    rev = 0
    while n>0:
        rev = rev*10 + n%10
        n= n//10
    return rev * sign

def palindrome(n):
    if n == reverse_no(n):
        return True
    else:
        return False



# 1006. Sum of digits, then repeat until one digit is left
def sum_digits(n):
    total = 0
    while n>0:
        last_digit = n%10
        n = n // 10
        total = total + last_digit
    return total
def check(n):
    while n>9:
        n = sum_digits(n)
    return n




# 1007. Armstrong number
def armstrong(n):
    original = n
    square = len(str(n))
    total = 0
    while n>0:
        num = n%10
        total += (num ** square)
        n = n // 10
    return original==total

# second way: loop over the digits as text
def armstrongg(n):
    k = len(str(n))
    total=0
    for i in str(n):
        total += (int(i) ** k)
    return n == total



# 1009. HCF and LCM
def hcf(a,b):
    for i in range(1, min(a,b) + 1):
        if a%i==0 and b%i==0:
            hcf = i
    return hcf

def lcm(a,b):
    lcm = max(a,b)
    while True:
        if lcm%a==0 and lcm%b==0:
            break
        lcm+=1
    return lcm



# 1010. Fibonacci: first N terms, and the Nth term by recursion
# 1) print the series
def fibonachi(n):
    a = 0
    b = 1
    for i in range(n):
        print(a , end=" ")
        next_sum = a+b
        a=b
        b=next_sum
    return a

# 2) Nth term with a loop
def fib_loop(n):
    a=0
    b=1
    for _ in range(n):
        next_sum = a+b
        a=b
        b=next_sum
    return a

# 3) Nth term by recursion
def fib(n):
    return n if n<2 else fib(n-1) + fib(n-2)



# 1011. Factorial: loop and recursion
# 1) loop
def factorial(n):
    result=1
    for i in range(1, n+1):
        result *= i
    return result

# 2) recursion
def recursion_fatorial(n):
    if n==0 or n==1:
        return 1
    return n * recursion_fatorial(n-1)



# 1012. Decimal to binary, and back
def decimal_to_binary(n):
    if n==0:
        return "0"
    result = ""
    while n>0:
        reminder = n%2
        result = str(reminder) + result
        n = n//2
    return result

def binary_to_decimal(bits):
    value = 0
    for bit in bits:
        value  = value * 2 + int(bit)
    return value



# 1013. Star triangle
def triangle(n):
    for space in range(1,n+1):
        for star in range(0, space):
            print("*", end="")
        print()
