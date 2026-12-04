"""Count both kinds of labelled paths using only the Python standard library.

Run with python check_paths.py. No network access or data files are needed.
"""

from functools import lru_cache
from math import comb, exp, log, pi


def counts_by_differences(n):
    """Use binomial inversion to remove unused time slots, with exact integers."""
    if n < 1:
        raise ValueError("n must be positive")

    def occupied_total(values):
        # At level k the first entry counts schedules using all k labelled slots.
        count = 0
        while values:
            count += values[0]
            values = [b - a for a, b in zip(values, values[1:])]
        return count

    full = occupied_total([comb(t, n) ** n for t in range(n * n + 1)])
    interior = occupied_total([
        sum(comb(t, j) for j in range(n)) ** n
        for t in range(n * (n - 1) + 1)
    ])
    return full, 1 + (2**n - 2) * interior


def counts_by_moves(n):
    """Independently follow every possible first move from each small state."""
    if n < 1:
        raise ValueError("n must be positive")

    @lru_cache(maxsize=None)
    def visit(state):
        if not any(state):
            return 1, 1
        active = [i for i, x in enumerate(state) if x > 0]
        full = first = 0
        for mask in range(1, 1 << len(active)):
            child = list(state)
            for bit, i in enumerate(active):
                if mask & (1 << bit):
                    child[i] -= 1
            # Symmetry lets us reuse a state. Each choice of labels still counts.
            a, b = visit(tuple(sorted(child)))
            full += a
            first += b
        return full, 1 if state[0] == 0 else first

    return visit((n,) * n)


def ratios(n, full, first):
    """Divide each exact count by the corresponding leading expression."""
    lam = log(2)
    log_a = (
        log(pi) / 2 - log(lam) - 1 / 12 - lam**2 / 24
        + (n*n - n/2 + 1) * log(n)
        - n * log(2) - n/2 * log(pi) - n*n * log(lam)
    )
    log_b = (
        log(2) + log(2*pi) / 2 - log(lam) + 5 / 12 - lam**2 / 24
        + (n*n - 3*n/2 + 1) * log(n)
        - n/2 * log(pi) - n * (n-1) * log(lam)
    )
    return exp(log(full) - log_a), exp(log(first) - log_b)


def main():
    print("n  all zero  first zero")
    for n in range(1, 6):
        values = counts_by_differences(n)
        if values != counts_by_moves(n):
            raise ArithmeticError(f"Counting methods disagree at n={n}")
        print(n, *values)
    if counts_by_differences(3) != (16081, 5419):
        raise ArithmeticError("The n=3 example failed")
    print("The two exact methods agree for n=1 through 5.")
    print("n  A / leading term  B / leading term")
    for n in (4, 8, 12, 16, 20, 24):
        ra, rb = ratios(n, *counts_by_differences(n))
        print(f"{n:2}  {ra:.8f}        {rb:.8f}")


if __name__ == "__main__":
    main()
