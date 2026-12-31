"""Short list: the questions most likely to be asked. Each answer is a short, complete function.
Run this file: no error means every answer passed its test.
"""

# ---------- Numbers ----------

# 1. Even or odd
#> You get one whole number and must say whether it is even or odd. An even number divides by 2 with nothing left over (4, 10, 0). Think about the remainder operator %: n % 2 is 0 for even numbers and 1 for odd ones. Example: 7 % 2 = 1, so 7 is Odd.
def even_or_odd(n):
    return "Even" if n % 2 == 0 else "Odd"
assert even_or_odd(7) == "Odd"

# 2. Swap two numbers without a third variable
#> Exchange the values of a and b without a third variable. The trick is arithmetic: store the total in a, then subtract to recover each original value. After a = a + b, you can get the old a back from a - b, and the old b from a - b again. Example: a=5, b=8 gives a=13, then b=13-8=5, then a=13-5=8. Python also allows a, b = b, a, and in an interview you may mention it.
def swap(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b              # Python shortcut: a, b = b, a
assert swap(5, 8) == (8, 5)

# 3. Leap year
#> Decide whether a year has 366 days. The rule has two parts: divisible by 4 is a leap year, but a century year (1900, 2100) is not, unless it is divisible by 400 (2000, 2400). So the test is: (divisible by 4 and not by 100) or divisible by 400. Example: 1900 fails, 2000 passes, 2024 passes.
def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
assert not is_leap(1900) and is_leap(2000) and is_leap(2024)

# 4. Reverse a number
#> Turn 1234 into 4321 using only arithmetic. Peel the last digit off with n % 10, add it to the end of the answer by doing rev * 10 + digit, then drop it from n with n // 10. Repeat until n is 0. Example: rev goes 0, 4, 43, 432, 4321.
def reverse_number(n):
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return rev
assert reverse_number(1234) == 4321

# 5. Palindrome number
#> A palindrome number reads the same both ways, like 121. Reuse question 4: reverse the number and compare it with the original. Example: 121 reversed is 121, equal, so True; 123 reversed is 321, so False.
def is_palindrome_number(n):
    return n == reverse_number(n)
assert is_palindrome_number(121) and not is_palindrome_number(123)

# 6. Sum of digits, then repeat until one digit is left
#> Add up the digits of a number, then keep doing it until one digit is left. Take the last digit with n % 10 and remove it with n // 10, adding each to a total. Example: 9875 gives 9+8+7+5 = 29, then 2+9 = 11, then 1+1 = 2, so the single digit is 2.
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
def single_digit(n):
    while n > 9:
        n = digit_sum(n)
    return n
assert digit_sum(9875) == 29 and single_digit(9875) == 2

# 7. Armstrong number
#> An Armstrong number equals the sum of its digits, each raised to the power of the number of digits. First count the digits, then raise each digit to that power and add them. Example: 153 has 3 digits, and 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153, so it is Armstrong.
def is_armstrong(n):
    power = len(str(n))
    total = 0
    for ch in str(n):
        total += int(ch) ** power
    return total == n
assert is_armstrong(153) and not is_armstrong(154)

# 8. Prime number
#> A prime has exactly two divisors, 1 and itself (2, 3, 5, 7, 11...). Numbers below 2 are not prime. You only need to test divisors up to the square root of n, because any larger divisor pairs with a smaller one. Loop i from 2 while i * i <= n, and if n % i == 0 it is not prime. Example: 29 has no divisor up to 5, so it is prime.
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
assert is_prime(29) and is_prime(2) and not is_prime(1) and not is_prime(49)

# 9. HCF and LCM
#> HCF is the largest number that divides both numbers; LCM is the smallest number both divide into. Euclid's method finds HCF: replace (a, b) with (b, a % b) until b is 0, and the answer is a. Then LCM = a * b // HCF. Example: HCF(48, 18) = 6, so LCM = 48 * 18 / 6 = 144.
def hcf(a, b):
    while b:
        a, b = b, a % b
    return a
def lcm(a, b):
    return a * b // hcf(a, b)
assert hcf(48, 18) == 6 and lcm(48, 18) == 144

# 10. Fibonacci: first N terms, and the Nth term by recursion
#> Fibonacci starts 0, 1 and every next term is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13. The loop version keeps two variables a and b and moves them forward. The recursive version says fib(n) = fib(n-1) + fib(n-2), with fib(0)=0 and fib(1)=1. Interviewers often ask why the recursive one is slow: it recomputes the same values again and again.
def fibonacci(n):
    out, a, b = [], 0, 1
    for _ in range(n):
        out.append(a)
        a, b = b, a + b
    return out
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13] and fib(7) == 13

# 11. Factorial: loop and recursion
#> n factorial (n!) is 1 x 2 x ... x n, so 5! = 120, and 0! is defined as 1. The loop multiplies a result by each number from 2 to n. The recursive form uses n! = n x (n-1)! and stops when n is 1 or less (the base case). Example: 5! = 5 x 4 x 3 x 2 x 1.
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
def factorial_rec(n):
    return 1 if n <= 1 else n * factorial_rec(n - 1)
assert factorial(5) == factorial_rec(5) == 120 and factorial(0) == 1

# 12. Decimal to binary, and back
#> To convert decimal to binary, divide by 2 again and again and collect the remainders; they read bottom to top. For the reverse, go through the bits left to right and do value = value * 2 + bit. Example: 10 gives remainders 0, 1, 0, 1 so the binary is 1010, and 1010 back gives 10.
def to_binary(n):
    if n == 0:
        return "0"
    out = ""
    while n > 0:
        out = str(n % 2) + out
        n //= 2
    return out
def to_decimal(bits):
    value = 0
    for ch in bits:
        value = value * 2 + int(ch)
    return value
assert to_binary(10) == "1010" and to_decimal("1010") == 10
assert to_binary(726) == "1011010110"

# 13. Star triangle
#> Print N rows of stars where row i has i stars. A for loop over the rows with a string multiplication ('*' * i) does it. Example for N=3: *, **, ***. Pattern questions are about the relationship between the row number and what is printed in it.
def star_triangle(n):
    return ["*" * i for i in range(1, n + 1)]
assert star_triangle(3) == ["*", "**", "***"]

# 14. Pascal's triangle
#> Each number in Pascal's triangle is the sum of the two numbers above it, and every row starts and ends with 1. Build each row from the previous one: add neighbours, then put a 1 on each end. Example: after [1, 2, 1] the next row is [1, 3, 3, 1].
def pascal(n):
    rows, row = [], [1]
    for _ in range(n):
        rows.append(row)
        middle = []
        for i in range(len(row) - 1):
            middle.append(row[i] + row[i + 1])
        row = [1] + middle + [1]
    return rows
assert pascal(4) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]

# ---------- Strings ----------

# 15. Reverse a string
#> Return the text backwards. Take each character in turn and put it in FRONT of what you have built so far. Example: 'hello' gives h, eh, leh, lleh, olleh. The slice s[::-1] does the same, but interviewers often ask for the loop.
def reverse_string(s):
    out = ""
    for ch in s:
        out = ch + out
    return out               # shortcut: s[::-1]
assert reverse_string("hello") == "olleh"

# 16. Palindrome string
#> A palindrome string reads the same forwards and backwards (madam, level). Make it lowercase so 'Madam' counts, reverse it, and compare. Example: 'Madam' becomes 'madam', whose reverse is 'madam', so True.
def is_palindrome(s):
    s = s.lower()
    return s == reverse_string(s)
assert is_palindrome("Madam") and not is_palindrome("hello")

# 17. Count vowels and consonants
#> Count how many letters are vowels (a, e, i, o, u) and how many are consonants (the other letters). Go through each character in lowercase, and for letters only, test whether it is in 'aeiou'. Ignore spaces and digits. Example: 'Python code' has 3 vowels and 7 consonants.
def vowels_consonants(s):
    vowels = consonants = 0
    for ch in s.lower():
        if ch in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1
    return vowels, consonants
assert vowels_consonants("Python code") == (3, 7)

# 18. Count the words
#> Count the words in a sentence even when there are extra spaces. split() with no argument cuts on any amount of whitespace and drops empty pieces, so len(s.split()) is the answer. Example: '  I  like   Python ' has 3 words.
def count_words(s):
    return len(s.split())
assert count_words("  I  like   Python ") == 3

# 19. Count each character
#> Count how many times each character appears and store it in a dictionary (key = character, value = count). For each character use count.get(ch, 0) + 1, which starts a new character at 0. Example: 'hello' gives h:1, e:1, l:2, o:1. This counting idea is the base of many string problems.
def char_count(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    return count
assert char_count("hello") == {"h": 1, "e": 1, "l": 2, "o": 1}

# 20. First character that does not repeat
#> Find the first character that appears only once. Count every character first (question 19), then go through the text again in order and return the first one whose count is 1. Example: in 'swiss' s appears 3 times, w once, so the answer is 'w'. Return -1 if every character repeats.
def first_unique(s):
    count = char_count(s)
    for ch in s:
        if count[ch] == 1:
            return ch
    return -1
assert first_unique("swiss") == "w" and first_unique("aabb") == -1

# 21. Remove duplicates: characters, then words
#> Remove repeated characters, or repeated words, but keep the first occurrence and the original order. Build a new result and only add an item if it is not already in it. Example: 'hello' gives 'helo', and 'this is is a test' gives 'this is a test'.
def remove_dup_chars(s):
    out = ""
    for ch in s:
        if ch not in out:
            out += ch
    return out
def remove_dup_words(s):
    out = []
    for w in s.split():
        if w not in out:
            out.append(w)
    return " ".join(out)
assert remove_dup_chars("hello") == "helo"
assert remove_dup_words("this is is a test") == "this is a test"

# 22. Anagram
#> Two words are anagrams when they use exactly the same letters the same number of times (listen and silent). Count the characters of both words and compare the two counts. Example: listen and silent give identical counts, so True; rat and car do not.
def is_anagram(a, b):
    return char_count(a) == char_count(b)
assert is_anagram("listen", "silent") and not is_anagram("rat", "car")

# 23. Reverse the word order
#> Reverse the order of the words, not the letters. Split the sentence into a list of words, reverse the list, and join it with spaces. Example: 'I love code' becomes 'code love I'.
def reverse_words(s):
    return " ".join(s.split()[::-1])
assert reverse_words("I love code") == "code love I"

# ---------- More questions likely to be asked ----------

# 24. FizzBuzz
#> For each number from 1 to N: print "FizzBuzz" if it divides by both 3 and 5, "Fizz" if only by 3, "Buzz" if only by 5, otherwise the number itself. The order of the checks matters: test 15 (both) FIRST, or numbers like 15 will be caught by the Fizz test. Example: 1, 2, Fizz, 4, Buzz, Fizz ... 14, FizzBuzz. It is a very common warm-up question.
def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out
assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"] and fizzbuzz(15)[-1] == "FizzBuzz"

# 25. Second largest in a list
#> Find the second biggest value without sorting the whole list. Keep two variables, first and second, and go through the list once. A number bigger than first pushes the old first down to second. A number between the two (and not equal to first) replaces second. Example: in 10, 5, 20, 20, 8 the largest is 20 (counted once), so the answer is 10. Return None if there is no second value.
def second_largest(arr):
    first = second = None
    for x in arr:
        if first is None or x > first:
            first, second = x, first
        elif x != first and (second is None or x > second):
            second = x
    return second
assert second_largest([10, 5, 20, 20, 8]) == 10 and second_largest([4, 4]) is None
assert second_largest([-5, -1, -9]) == -5

# 26. Two Sum
#> Find two positions in the list whose values add up to the target. The slow way tries every pair. The fast way remembers each value you have seen in a dictionary (value -> position): for each number x, check whether target - x is already in the dictionary. Example: 2, 7, 11, 15 with target 9: when you reach 7, the number 2 (9 - 7) is already stored, so the answer is positions 0 and 1. This runs in one pass.
def two_sum(arr, target):
    seen = {}
    for i, x in enumerate(arr):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []
assert two_sum([2, 7, 11, 15], 9) == [0, 1] and two_sum([1, 2], 10) == []

# 27. Move all zeros to the end
#> Move every 0 to the end while keeping the other numbers in their original order, inside the same list. Keep a pointer "slow" to the next place a non-zero should go. Whenever you meet a non-zero value, swap it into that place and move the pointer forward. Example: 0, 1, 0, 3, 12 becomes 1, 3, 12, 0, 0.
def move_zeros(arr):
    slow = 0
    for fast in range(len(arr)):
        if arr[fast] != 0:
            arr[slow], arr[fast] = arr[fast], arr[slow]
            slow += 1
    return arr
assert move_zeros([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0] and move_zeros([0, 0]) == [0, 0]

# 28. Missing number from 1 to N
#> A list should hold every number from 1 to N, but one is missing. The numbers 1 to N add up to N * (N + 1) / 2. Subtract the sum of the list from that and what remains is the missing number. Example: for 1, 2, 4, 5 with N = 5 the full total is 15, the list adds to 12, so 3 is missing.
def missing_number(arr, n):
    return n * (n + 1) // 2 - sum(arr)
assert missing_number([1, 2, 4, 5], 5) == 3

# 29. Maximum subarray sum (Kadane)
#> Find the contiguous part of the list with the biggest sum. Walk through the list keeping the best sum of a part ending at the current number. At each number you have two choices: extend the previous part, or start fresh from here (best when the previous part sum is negative). Keep the biggest value seen. Example: in -2, 1, -3, 4, -1, 2, 1, -5, 4 the best part is 4, -1, 2, 1 with sum 6.
def max_subarray(arr):
    best = current = arr[0]
    for x in arr[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best
assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6 and max_subarray([-3, -1, -2]) == -1

# 30. Linear search and binary search
#> Linear search checks the elements one by one and works on any list (O(n)). Binary search needs a SORTED list: look at the middle, and if the target is smaller throw away the right half, otherwise the left half, and repeat (O(log n)). Return the position or -1. Example: searching 7 in 1, 3, 5, 7, 9 looks at 5, then at 7, and finds it at position 3.
def linear_search(arr, target):
    for i, x in enumerate(arr):
        if x == target:
            return i
    return -1
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
assert linear_search([5, 3, 8], 8) == 2 and binary_search([1, 3, 5, 7, 9], 7) == 3
assert binary_search([1, 3], 2) == -1 and binary_search([], 1) == -1

# 31. Bubble sort
#> Sort a list by repeatedly comparing neighbours and swapping them when they are in the wrong order. After each pass the biggest remaining value has "bubbled" to the end, so each pass can stop one place earlier. If a pass makes no swap, the list is already sorted and you can stop. It takes O(n^2) time in the worst case, which is the usual follow-up question. Example: 5, 2, 4, 1 gives 1, 2, 4, 5.
def bubble_sort(arr):
    for end in range(len(arr) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return arr
assert bubble_sort([5, 2, 4, 1]) == [1, 2, 4, 5] and bubble_sort([]) == []

# 32. Merge two sorted lists
#> Combine two sorted lists into one sorted list. Keep a pointer in each list, repeatedly take the smaller front value, and move that pointer. When one list runs out, add everything left in the other. Example: 1, 4, 6 and 2, 3, 7 give 1, 2, 3, 4, 6, 7. This is the merge step of merge sort.
def merge_sorted(a, b):
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out + a[i:] + b[j:]
assert merge_sorted([1, 4, 6], [2, 3, 7]) == [1, 2, 3, 4, 6, 7] and merge_sorted([], [1]) == [1]

# 33. Frequency of each element
#> Count how many times each value appears in a list and return a dictionary. Same idea as counting characters: for each value use count.get(x, 0) + 1. Example: 1, 2, 2, 3, 2 gives 1:1, 2:3, 3:1. This is the base of problems like "find the duplicate", "most frequent element" and "majority element".
def frequency(arr):
    count = {}
    for x in arr:
        count[x] = count.get(x, 0) + 1
    return count
assert frequency([1, 2, 2, 3, 2]) == {1: 1, 2: 3, 3: 1} and frequency([]) == {}

# 34. Find the duplicate elements
#> List the values that appear more than once. Walk through the list with a set of values already seen. If a value is already in the set, it is a duplicate (add it to the answer once). Example: 4, 3, 2, 4, 3, 4 gives 4 and 3. Looking up a value in a set is fast, so one pass is enough.
def duplicates(arr):
    seen, out = set(), []
    for x in arr:
        if x in seen and x not in out:
            out.append(x)
        seen.add(x)
    return out
assert duplicates([4, 3, 2, 4, 3, 4]) == [4, 3] and duplicates([1, 2]) == []

# 35. Balanced brackets
#> Check that every opening bracket ( [ { is closed by the matching one in the right order. Use a stack (last in, first out): push each opening bracket; for a closing bracket, the top of the stack must be its partner, otherwise it is not balanced. At the end the stack must be empty. Example: "{[()]}" is balanced, "([)]" is not, "((" is not (unclosed).
def is_balanced(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
assert is_balanced("{[()]}") and not is_balanced("([)]") and not is_balanced("((") and is_balanced("")

# 36. Reverse a linked list
#> A linked list is a chain of nodes, each holding data and a link to the next node. To reverse it, walk along the chain and turn each link backwards. Keep three things: prev (the part already reversed), the current node, and nxt (saved before you change the link, so you do not lose the rest). Example: 1 -> 2 -> 3 becomes 3 -> 2 -> 1. It takes one pass and no extra list.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
def reverse_list(head):
    prev = None
    while head:
        nxt = head.next
        head.next = prev
        prev = head
        head = nxt
    return prev
def to_list(head):
    out = []
    while head:
        out.append(head.data)
        head = head.next
    return out
first = Node(1); first.next = Node(2); first.next.next = Node(3)
assert to_list(reverse_list(first)) == [3, 2, 1] and reverse_list(None) is None

# 37. Longest common prefix
#> Given several words, find the longest beginning they all share. Take the first word as the prefix, and for each other word cut the prefix shorter one letter at a time until the word starts with it. Example: flower, flow, flight share "fl". If they share nothing, the answer is an empty string.
def common_prefix(words):
    prefix = words[0]
    for w in words[1:]:
        while not w.startswith(prefix):
            prefix = prefix[:-1]
    return prefix
assert common_prefix(["flower", "flow", "flight"]) == "fl" and common_prefix(["a", "b"]) == ""


print("All checks passed")
