"""Exact tests of the finite occupation-sector identities (standard library)."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod, factorial


def counts(word, d):
    histogram = Counter(word)
    return tuple(histogram[i] for i in range(d))


def check(lam, channel, n):
    d = len(lam)
    letters = range(d)
    bath = list(product(letters, repeat=n - 1))
    sector = Counter(counts((i,) + v, d) for i in letters for v in bath)
    for t in sector:
        assert sector[t] == factorial(n) // prod(factorial(k) for k in t)
    result = 0
    for y in bath:
        wy = prod(sum(lam[j] * channel[a][j] for j in letters) for a in y)
        c, conditional = defaultdict(F), defaultdict(F)
        for v in bath:
            likelihood = prod(channel[a][j] for a, j in zip(y, v))
            posterior = likelihood * prod(lam[j] for j in v) / wy
            for i in letters:
                t = counts((i,) + v, d)
                c[t, i] += likelihood
                conditional[t, i] += posterior
        for t, dim in sector.items():
            pt = dim * prod(w ** k for w, k in zip(lam, t))
            for i in letters:
                assert pt * c[t, i] / (dim * wy) == lam[i] * conditional[t, i]
                if len(set(p for row in channel for p in row)) == 1:
                    assert c[t, i] / wy == F(dim * t[i], n)
                result += 1
    return result


if __name__ == "__main__":
    total = 0
    for n in range(2, 6):
        for channel in [((F(1, 2), F(1, 2)),) * 2,
                        ((F(9, 25), F(16, 25)), (F(16, 25), F(9, 25))),
                        ((F(1), F(0)), (F(0), F(1)))]:
            total += check((F(2, 3), F(1, 3)), channel, n)
    total += check((F(1, 2), F(1, 3), F(1, 6)), ((F(1, 3),) * 3,) * 3, 4)
    print(f"Verified {total} exact sector, outcome and letter identities.")
