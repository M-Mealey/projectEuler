"""
Project Euler Problem 123
=========================

Let p[n] be the nth prime: 2, 3, 5, 7, 11, ..., and let r be the remainder
when (p[n]1)^n + (p[n]+1)^n is divided by p[n]^2.

For example, when n = 3, p[3] = 5, and 4^3 + 6^3 = 280 5 mod 25.

The least value of n for which the remainder first exceeds 10^9 is 7037.

Find the least value of n for which the remainder first exceeds 10^10.
"""
from local_helpers import prime_sieve  # pylint: disable=E0611


def solve():
    """ solve problem 123 """
    primes = prime_sieve(1000000)

    # after binomial expansion, expression simplifies to r=2 for even n
    # and r = 2n*p_n mod p_n**2 for odd n
    def get_remainder(n):
        if n%2==0:
            return 2
        p_n = primes[n - 1]
        return 2*n*p_n % p_n**2

    for i in range(7037, 100000, 2):
        if get_remainder(i) > 9_999_999_999:
            return i
    return -1

if __name__ == "__main__":
    print(solve())
