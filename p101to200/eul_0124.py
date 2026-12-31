"""
Project Euler Problem 124
=========================

The radical of n, rad(n), is the product of distinct prime factors of n.
For example, 504 = 2^3 * 3^2 * 7, so rad(504) = 2 * 3 * 7 = 42.

If we calculate rad(n) for 1 n 10, then sort them on rad(n), and sorting
on n if the radical values are equal, we get:

                         Unsorted       Sorted
                         n  rad(n)   n  rad(n) k
                         1    1      1    1    1
                         2    2      2    2    2
                         3    3      4    2    3
                         4    2      8    2    4
                         5    5      3    3    5
                         6    6      9    3    6
                         7    7      5    5    7
                         8    2      6    6    8
                         9    3      7    7    9
                         10   10     10   10   10

Let E(k) be the kth element in the sorted n column; for example, E(4) = 8
and E(6) = 9.

If rad(n) is sorted for 1 n 100000, find E(10000).
"""
from local_helpers import prime_sieve  # pylint: disable=E0611

def solve():
    """ solve problem 124 """
    rad_list = [1]*100001
    primes = prime_sieve(100000)
    for p in primes:
        # multiply pth entry by p, then 2pth entry, etc
        ptr = p
        while ptr < 100000:
            rad_list[ptr] *= p
            ptr += p
    sorted_rads = sorted(rad_list)
    r = sorted_rads[10000]

    # find first appearance of this rad
    first_index = sorted_rads.index(r)
    target_index = 10000 - first_index

    matches = [n for n,rad in enumerate(rad_list) if rad==r]
    return matches[target_index]



if __name__ == "__main__":
    print(solve())
