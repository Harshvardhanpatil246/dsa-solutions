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
