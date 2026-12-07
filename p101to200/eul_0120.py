"""
Project Euler Problem 120
=========================

Let r be the remainder when (a1)^n + (a+1)^n is divided by a^2.

For example, if a = 7 and n = 3, then r = 42: 6^3 + 8^3 = 728 42 mod 49.
And as n varies, so too will r, but for a = 7 it turns out that r[max] =
42.

For 3 <= a <= 1000, find SUM(r[max]).
"""

def find_rmax(a):
    """ calculates and returns rmax for given a """
    return -1

def solve():
    """ solve problem 120 """
    total = 0
    for x in range(3,1001):
        total += find_rmax(x)
    return total

if __name__ == "__main__":
    print(solve())
