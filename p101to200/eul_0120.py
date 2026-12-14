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
    # all terms except last in binomial expansion are divisible by n,
    # so only last term matters
    # for even n, last term is 2, so we can skip those
    # for odd n, last term is 2*n*a
    # @TODO: show the work?
    r_max = 1
    for n in range(3, 10000, 2):
        r = 2*n*a % a**2
        r_max = max(r, r_max)
        if r_max == a**2 - 1:
            break
    return r_max

def solve():
    """ solve problem 120 """
    total = 0
    for x in range(3,1001):
        total += find_rmax(x)
    return total

if __name__ == "__main__":
    print(solve())
