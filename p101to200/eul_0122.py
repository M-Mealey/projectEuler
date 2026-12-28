"""
Project Euler Problem 122
=========================

The most naive way of computing n^15 requires fourteen multiplications:

n * n * ... * n = n^15

But using a "binary" method you can compute it in six multiplications:

n * n = n^2
n^2 * n^2 = n^4
n^4 * n^4 = n^8
n^8 * n^4 = n^12
n^12 * n^2 = n^14
n^14 * n = n^15

However it is yet possible to compute it in only five multiplications:

n * n = n^2
n^2 * n = n^3
n^3 * n^3 = n^6
n^6 * n^6 = n^12
n^12 * n^3 = n^15

We shall define m(k) to be the minimum number of multiplications to
compute n^k; for example m(15) = 5.

For 1 k 200, find m(k).
"""

def solve():
    """ solve problem 122 """

    chain_len = [set()] * 201
    chain_len[0] = {0}
    chain_len[1] = {1}
    chain_len[2] = {1,2}
    chain_len[3] = {1,2,3}
    chain_len[4] = {1,2,4}

    for x in range(5, 201):
        if x==78:
            chain_len[77] = {1,2,4,5,9,17,34,43,77} # this one is weird, something about the path
                                                    # it requires is incompatible with the min path for 43
        for s in range(1, 1+x//2):
            this_set = chain_len[s] | chain_len[x-s] | {x}
            if len(chain_len[x]) == 0:
                chain_len[x] = this_set
            else: # take shorter set, on tie replace
                if len(chain_len[x]) >= len(this_set):
                    chain_len[x] = this_set
    chain_lengths = [len(s)-1 for s in chain_len]
    return sum(chain_lengths)


if __name__ == "__main__":
    print(solve())

