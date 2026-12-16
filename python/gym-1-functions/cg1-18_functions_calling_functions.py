# Functions calling functions  (Gym 1: Functions in two languages)
# Task cg1-18 · write · solved 2026-12-16 · hints used: 0

def is_even(n):
    return n % 2 == 0

def square(n):
    return n * n

def square_if_even(n):
    if(is_even(n)== True):
        return square(n)
    else: return n
