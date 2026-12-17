"""
Project Euler Problem 121
=========================

A bag contains one red disc and one blue disc. In a game of chance a
player takes a disc at random and its colour is noted. After each turn the
disc is returned to the bag, an extra red disc is added, and another disc
is taken at random.

The player pays $1 to play and wins if they have taken more blue discs
than red discs at the end of the game.

If the game is played for four turns, the probability of a player winning
is exactly 11/120, and so the maximum prize fund the banker should
allocate for winning in this game would be $10 before they would expect
to incur a loss. Note that any payout will be a whole number of ~~pounds~~ dollars :)
and also includes the original $1 paid to play the game, so in the example
given the player actually wins $9.

Find the maximum prize fund that should be allocated to a single game in
which fifteen turns are played.
"""
import itertools
import math

def solve():
    """ solve problem 121 """
    # 1 = blue, 0 = red, find every possible result of draws
    rounds = 15
    p = 0
    draws = list(itertools.product((1,0), repeat = rounds))
    blues_needed = int(rounds//2) + 1
    good_draws = [d for d in draws if sum(d) >= blues_needed]
    blue_probs = [1/n for n in range(2,rounds+2)]
    for g in good_draws:
        draw_probs = ([a*b for a, b in zip(g, blue_probs) if a==1] +
                      [(1 - a) * (1 - b) for a, b in zip(g, blue_probs) if a==0])
        p += math.prod(draw_probs)

    # if p is prob of winning, then max safe prize fund is floor of 1/p
    return math.floor(1/p)

if __name__ == "__main__":
    print(solve())
