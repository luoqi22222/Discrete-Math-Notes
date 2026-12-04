"""Small exact checks for the six notes. Run with Python 3.9 or later."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt


def require(test, case):
    if not test:
        raise ArithmeticError(f"Check failed: {case}")


def rounding():
    fib = [0, 1]
    for _ in range(99):
        fib.append(fib[-2] + fib[-1])
    # A shift is a + b*phi. The tested values have integral 2*a,
    # so flooring the signed square root first preserves the final floor.
    for a, b, first_failure in [(2, -1, None), (Fraction(1, 2), 0, None),
                                (0, 0, 3), (4, -2, 4)]:
        for n in range(3, 101):
            k = fib[n-1] + b
            if k < 0:  # At index 3 for the upper endpoint, k = -1.
                radical_floor = -isqrt(5*k*k) - 1
            else:
                radical_floor = isqrt(5*k*k)
            value = (2*a + k + radical_floor) // 2
            if value != fib[n]:
                require(n == first_failure, (a, b, n))
                break
        else:
            require(first_failure is None, (a, b))
    print("1  Fibonacci rounding: two valid shifts and two boundary failures.")


def tiling():
    terms = [1, 6, 17, 34, 57, 85, 118]
    for _ in range(7, 1001):
        terms.append(2*terms[-1] - terms[-2] + terms[-5] - 2*terms[-6] + terms[-7])
    for n, value in enumerate(terms):
        require(value == 1 + 14*n*(n+1)//5, ("tiling", n))
    print("2  Tiling: recurrence and floor formula agree for n = 0..1000.")


def prime_factors(n):
    factors = []
    for d in range(2, isqrt(n) + 1):
        while n % d == 0:
            factors.append(d)
            n //= d
    if n > 1:
        factors.append(n)
    return factors


def partitions():
    for n in range(1, 1001):
        divisors = [d for d in range(1, n+1) if n % d == 0]
        # A run of length l has first part (n - l*(l-1)/2)/l.
        lengths = [l for l in range(1, isqrt(2*n)+1)
                   if n >= l*(l+1)//2 and (n - l*(l-1)//2) % l == 0]
        diff = sum(divisors) - sum(lengths)
        by_divisors = sum(min(d, 2*n//d) for d in divisors if d % 2)
        require(sum(lengths) == by_divisors, ("run lengths", n))
        factors = prime_factors(n)
        classified = n % 2 == 1 and (len(factors) == 1 or
                      (len(factors) == 2 and factors[1] < 2*factors[0]))
        observed = n % 2 == 1 and sum(n % l == 0 for l in lengths) == len(divisors)-1
        require((diff == n-2) == classified == observed, ("partitions", n))
    print("3  Partitions: classification and odd A082664 terms agree for n = 1..1000.")


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            result[i+j] += u*v
    return result


def matrices():
    # Independently count columns by their weight and exact set of used rows.
    limit = 40
    for k in range(1, 5):
        masks = range(1 << k)
        sizes = [bin(mask).count("1") for mask in masks]
        counts = [[0] * len(masks) for _ in range(limit+1)]
        counts[0][0] = 1
        for n in range(1, limit+1):
            for weight in range(1, n+1):
                for mask in range(1, 1 << k):
                    ways = comb(weight-1, sizes[mask]-1)
                    for prev, value in enumerate(counts[n-weight]):
                        counts[n][mask | prev] += value * ways
        terms = [row[-1] for row in counts]
        denominator = [1]
        for j in range(1, k+1):
            denominator = multiply(denominator, [1] + [
                2*(-1)**l * comb(j, l) for l in range(1, j+1)])
        order = k*(k+1)//2
        residuals = multiply(denominator, terms)
        require(len(denominator)-1 == order, ("degree", k))
        require(not any(residuals[order+1:limit+1]), ("recurrence", k))
    print("4  Matrices: direct counts satisfy the recurrence for k = 1..4, n <= 40.")


def fractions():
    for n in range(2, 501):
        factors = prime_factors(n) + prime_factors(n+4)
        predicted = n % 4 != 1 or any(p % 4 == 3 for p in factors)
        # By symmetry take x <= y. Then 4/n <= 2/x + 1/x^2 <= 3/x.
        found = False
        for x in range(n//4+1, 3*n//4+1):
            y, rem = divmod(n*(x+1), 4*x-n)
            if rem == 0 and y >= x:
                found = True
                require(Fraction(4, n) == Fraction(1, x) + Fraction(1, y)
                        + Fraction(1, x*y), ("solution", n))
                break
        require(found == predicted, ("Egyptian fractions", n))
    require(sum(Fraction(1, d) for d in (4, 26, 52)) == Fraction(4, 13), "n=13")
    print("5  Unit fractions with z=xy: classification agrees for n = 2..500.")


def powerset(items):
    return [frozenset(c) for r in range(len(items)+1) for c in combinations(items, r)]


def closed(family):
    return all(a | b in family for a, b in product(family, repeat=2))


def families():
    for family in powerset(powerset("abc")):
        if closed(family):
            for member in family:
                if len(member) in (1, 2):
                    freq = max(sum(a in s for s in family) for a in member)
                    require(2*freq >= len(family), ("small set", family, member))
    p, q = frozenset("abc"), frozenset("xyzw")
    family = {frozenset(), p} | {q | s for s in powerset(p)}
    for x, a in zip("xyz", "abc"):
        outer = q - {x}
        family.update([outer, outer | {a}, outer | p])
    require(len(family) == 19 and closed(family), "19-set family")
    require([sum(a in s for s in family) for a in "abcw"] == [9, 9, 9, 17], "frequencies")
    print("6  Union closure: all families on three points and the 19-set example checked.")


if __name__ == "__main__":
    for check in (rounding, tiling, partitions, matrices, fractions, families):
        check()
