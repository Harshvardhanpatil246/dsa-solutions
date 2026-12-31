"""Module 3: Strings - Lesson 1: Reverse, count and compare
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 62. Reverse a string without slicing or reversed()
def reverse_string(s):
    out = ""
    for ch in s:
        out = ch + out
    return out               # shortcut: s[::-1]
check(reverse_string("hello"), "olleh")

# 63. Palindrome string (ignore spaces, punctuation and case)
def is_palindrome(s):
    s = "".join(ch.lower() for ch in s if ch.isalnum())
    return s == reverse_string(s)
check((is_palindrome("Madam"), is_palindrome("hello")), (True, False))

# 64. Count vowels, consonants, digits and spaces
def count_types(s):
    vowels = consonants = digits = spaces = 0
    for ch in s.lower():
        if ch in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1
        elif ch.isdigit():
            digits += 1
        elif ch == " ":
            spaces += 1
    return vowels, consonants, digits, spaces
check(count_types("Room 12"), (2, 2, 2, 1))

# 65. Count words, even with extra spaces
def count_words(s):
    return len(s.split())
check(count_words("  I  like   Python "), 3)

# 66. Count how often one word appears
def count_word(s, word):
    count = 0
    for w in s.lower().split():
        if w == word.lower():
            count += 1
    return count
check(count_word("the cat and the dog", "the"), 2)

# 71. Remove duplicate characters
def remove_dup_chars(s):
    out = ""
    for ch in s:
        if ch not in out:
            out += ch
    return out
check(remove_dup_chars("programming"), "progamin")

# 72. Remove duplicate words
def remove_dup_words(s):
    out = []
    for w in s.split():
        if w not in out:
            out.append(w)
    return " ".join(out)
check(remove_dup_words("this is is a a test"), "this is a test")

# 74. Longest word
def longest_word(s):
    best = ""
    for w in s.split():
        if len(w) > len(best):
            best = w
    return best
check(longest_word("I enjoy learning Python"), "learning")

# 75. Reverse the word order, and reverse each word
def reverse_order(s):
    return " ".join(s.split()[::-1])
def reverse_each(s):
    return " ".join(reverse_string(w) for w in s.split())
check((reverse_order("I love code"), reverse_each("I love code")), ("code love I", "I evol edoc"))


print("All checks passed")
