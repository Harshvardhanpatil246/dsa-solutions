"""Module 3: Strings - Lesson 2: Change and search
Run this file: no error means every check passed.
"""

def check(got, expected):
    assert got == expected, f"got {got!r}, expected {expected!r}"


# 76. Toggle case using character codes
def toggle_case(s):
    out = ""
    for ch in s:
        if "a" <= ch <= "z":
            out += chr(ord(ch) - 32)
        elif "A" <= ch <= "Z":
            out += chr(ord(ch) + 32)
        else:
            out += ch
    return out                # shortcut: s.swapcase()
check(toggle_case("PyThon"), "pYtHON")

# 77. Capitalise the first and last letter of each word
def cap_ends(s):
    out = []
    for w in s.split():
        if len(w) == 1:
            out.append(w.upper())
        else:
            out.append(w[0].upper() + w[1:-1] + w[-1].upper())
    return " ".join(out)
check(cap_ends("take a break"), "TakE A BreaK")

# 78. Remove vowels
def remove_vowels(s):
    return "".join(ch for ch in s if ch.lower() not in "aeiou")
check(remove_vowels("education"), "dctn")

# 79. Remove spaces; keep letters only
def remove_spaces(s):
    return "".join(ch for ch in s if ch != " ")
def letters_only(s):
    return "".join(ch for ch in s if ch.isalpha())
check((remove_spaces("a b c"), letters_only("a1b@2c")), ("abc", "abc"))

# 80. Digits in a string: print and count them, and add the whole numbers
def digits_in(s):
    found = "".join(ch for ch in s if ch.isdigit())
    return found, len(found)
def sum_numbers(s):
    total, current = 0, 0
    for ch in s:
        if ch.isdigit():
            current = current * 10 + int(ch)
        else:
            total += current
            current = 0
    return total + current
check((digits_in("a12b3"), sum_numbers("a12b3")), (("123", 3), 15))

# 81. ASCII value; next letter
def next_letters(s):
    out = ""
    for ch in s:
        out += "a" if ch == "z" else chr(ord(ch) + 1)
    return out
check((ord("A"), next_letters("xyz")), (65, "yza"))

# 82. Length without len()
def length(s):
    count = 0
    for _ in s:
        count += 1
    return count
check(length("hello"), 5)

# 83. Sort the characters
def sort_chars(s):
    chars = list(s)
    for i in range(len(chars)):
        for j in range(len(chars) - 1 - i):
            if chars[j] > chars[j + 1]:
                chars[j], chars[j + 1] = chars[j + 1], chars[j]
    return "".join(chars)     # shortcut: "".join(sorted(s))
check(sort_chars("python"), "hnopty")

# 84. Find a substring and its position
def find(s, part):
    for i in range(len(s) - len(part) + 1):
        if s[i:i + len(part)] == part:
            return i
    return -1                 # shortcut: s.find(part)
check((find("programming", "gram"), find("code", "x")), (3, -1))

# 85. Replace one word with another
def replace_word(s, old, new):
    return " ".join(new if w == old else w for w in s.split())
check(replace_word("I like tea", "tea", "milk"), "I like milk")

# 86. Remove from the first string the characters found in the second
def remove_common(a, b):
    return "".join(ch for ch in a if ch not in b)
check(remove_common("computer", "cat"), "ompuer")

# 87. Compress a string
def compress(s):
    out, i = "", 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out += s[i] + str(j - i)
        i = j
    return out
check(compress("aabbcc"), "a2b2c2")
check(compress("aaab"), "a3b1")

# 88. Move every # to the front
def move_hash(s):
    hashes = rest = ""
    for ch in s:
        if ch == "#":
            hashes += ch
        else:
            rest += ch
    return hashes + rest
check(move_hash("Move#Hash#to#Front"), "###MoveHashtoFront")

# 89. Is one string a rotation of another?
def is_rotation(a, b):
    return len(a) == len(b) and b in a + a
check((is_rotation("abcd", "cdab"), is_rotation("abcd", "acbd")), (True, False))

# 90. Caesar cipher (letters and digits both shift)
def caesar(s, k):
    out = ""
    for ch in s:
        if ch.islower():
            out += chr((ord(ch) - 97 + k) % 26 + 97)
        elif ch.isupper():
            out += chr((ord(ch) - 65 + k) % 26 + 65)
        elif ch.isdigit():
            out += str((int(ch) + k) % 10)
        else:
            out += ch
    return out
check(caesar("xyz 89", 3), "abc 12")

# 91. Longest common prefix
def common_prefix(words):
    prefix = words[0]
    for w in words[1:]:
        while not w.startswith(prefix):
            prefix = prefix[:-1]
    return prefix
check(common_prefix(["flower", "flow", "flight"]), "fl")

# 93. Merge two strings alternately
def merge_alternate(a, b):
    out = ""
    for i in range(max(len(a), len(b))):
        out += a[i:i + 1] + b[i:i + 1]
    return out
check(merge_alternate("abc", "pqrst"), "apbqcrst")

# 94. All permutations of a string
def permutations(s):
    if len(s) <= 1:
        return [s]
    out = []
    for i in range(len(s)):
        for rest in permutations(s[:i] + s[i + 1:]):
            out.append(s[i] + rest)
    return out
check(permutations("abc"), ["abc", "acb", "bac", "bca", "cab", "cba"])


print("All checks passed")
