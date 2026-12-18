"""How long until a pattern of heads and tails first appears, and which of two patterns comes first.

Three ways to get the expected wait for one pattern on a fair coin: the overlap sum (Conway),
an exact solve of the Markov chain in fractions, and a simulation. The first two must agree exactly.
"""
import random
from fractions import Fraction


def overlaps(a, b):
    """Lengths k at which the last k flips of a equal the first k flips of b."""
    return [k for k in range(1, min(len(a), len(b)) + 1) if a[-k:] == b[:k]]


def expected_flips(pattern):
    """Expected flips of a fair coin until the pattern first appears: 2^k summed over its self-overlaps."""
    _check(pattern)
    return sum(2 ** k for k in overlaps(pattern, pattern))


def expected_flips_by_chain(pattern):
    """The same number from the chain 'how much of the pattern do I hold', solved exactly."""
    _check(pattern)
    n = len(pattern)

    def step(held, flip):
        s = pattern[:held] + flip
        while s and not pattern.startswith(s):
            s = s[1:]
        return len(s)

    # E[i] = 1 + E[step(i, H)] / 2 + E[step(i, T)] / 2 with E[n] = 0, as rows of an augmented matrix
    rows = [[Fraction(0)] * (n + 1) for _ in range(n)]
    for i in range(n):
        rows[i][i] += 1
        rows[i][n] = Fraction(1)
        for flip in "HT":
            j = step(i, flip)
            if j < n:
                rows[i][j] -= Fraction(1, 2)
    for i in range(n):
        pivot = next(r for r in range(i, n) if rows[r][i] != 0)
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for r in range(n):
            if r != i and rows[r][i] != 0:
                rows[r] = [x - rows[r][i] * y for x, y in zip(rows[r], rows[i])]
    return rows[0][n]


def odds_second_beats_first(a, b):
    """Penney's game: (ways for b, ways for a) as Conway's odds that b appears before a."""
    _check(a), _check(b)
    if a == b or a.endswith(b) or b.endswith(a):
        raise ValueError("one pattern must not end with the other")
    lead = lambda x, y: sum(2 ** (k - 1) for k in overlaps(x, y))
    return lead(a, a) - lead(a, b), lead(b, b) - lead(b, a)


def probability_second_first(a, b):
    for_b, for_a = odds_second_beats_first(a, b)
    return Fraction(for_b, for_a + for_b)


def simulate(pattern, trials=20_000, seed=0):
    rng, total = random.Random(seed), 0
    for _ in range(trials):
        recent = ""
        while not recent.endswith(pattern):
            recent = (recent + rng.choice("HT"))[-len(pattern):]
            total += 1
    return total / trials


def _check(pattern):
    if not pattern or set(pattern) - set("HT"):
        raise ValueError("a pattern is a non-empty string of H and T")


if __name__ == "__main__":
    for p in ("HT", "HH", "HHT", "HTH", "HHH"):
        print(p, expected_flips(p), expected_flips_by_chain(p), round(simulate(p), 2))
    print(probability_second_first("HHH", "THH"))     # 7/8: THH comes before HHH seven times in eight
