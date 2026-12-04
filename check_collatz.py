"""Finite checks for the Collatz notes. Run with Python 3.8+ (standard library)."""

from math import comb


def ordinary(x):
    return 3 * x + 1 if x % 2 else x // 2


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit(start, steps, rule=step):
    values = [start]
    for _ in range(steps):
        values.append(rule(values[-1]))
    return values


def require(condition, *context):
    if not condition:
        raise ArithmeticError(context)


def check_parity():
    for start in range(1, 10):
        require(1 in orbit(start, 20), "small start", start)
    for length in range(1, 13):
        words = set()
        counts = [0] * (length + 1)
        for start in range(1, 2**length + 1):
            path = orbit(start, length)
            word = tuple(x % 2 for x in path[:-1])
            words.add(word)
            odd = sum(word)
            counts[odd] += 1
            if start >= 10 and min(path) == start:
                require(5 * odd > 3 * length, "odd-step bound", start, length)
        require(len(words) == 2**length, "parity bijection", length)
        require(counts == [comb(length, s) for s in range(length + 1)],
                "parity distribution", length)


def check_meetings():
    require(orbit(31, 5) == [31, 47, 71, 107, 161, 242], "31")
    for k in range(1000):
        first = orbit(8 * k + 3, 5, ordinary)
        require(first == [8*k+3, 24*k+10, 12*k+5, 36*k+16, 18*k+8, 9*k+4],
                "class modulo 9", k)
        second = orbit(16 * k + 3, 5, ordinary)
        require(second == [16*k+3, 48*k+10, 24*k+5, 72*k+16, 36*k+8, 18*k+4],
                "class modulo 16", k)
        require(second[-1] == ordinary(6 * k + 1) and min(second[1:]) > second[0],
                "meeting before descent", k)


def predecessors(y):
    yield 2 * y
    if y % 3 == 2:
        yield (2 * y - 1) // 3


def check_windows():
    for length in range(1, 13):
        a, b = 2**length, 3**length
        # Inverting a+b modulo ab enforces both congruences for q.
        least_q = pow(a + b, -1, a * b)
        for offset in range(3):
            q = least_q + offset * a * b
            n = a * q - 1
            require(n % b == 0 and (b*q - 1) % a == 0, "CRT", length, q)
            path = orbit(n, 2 * length)
            require(path[-1] == (b*q - 1) // a < n, "descent", length, q)
            # Reverse every possible meeting point in the first L steps.
            frontier = set(path[:length + 1])
            for depth in range(length + 1):
                require(min(frontier) >= n, "early meeting", length, q, depth)
                if depth < length:
                    frontier = {x for y in frontier for x in predecessors(y)}
            # For small L, independently enumerate every smaller start.
            if length <= 3:
                prefix = set(path[:length + 1])
                for smaller in range(1, n):
                    require(prefix.isdisjoint(orbit(smaller, length)),
                            "direct intersection", length, n, smaller)
    require(orbit(99, 4) == [99, 149, 224, 112, 56], "99")


def check_suffixes():
    for width in range(1, 9):
        for a in range(1, 2**width + 1):
            path = orbit(a, width)
            b = path[-1]
            odd = sum(x % 2 for x in path[:-1])
            modulus = 3**odd
            # Find two distinct powers of 2 in the required residue class.
            period = 2 * 3**(odd - 1) if odd else 1
            exponent = (b - 1).bit_length()
            for _ in range(period):
                if (2**exponent - b) % modulus == 0:
                    break
                exponent += 1
            else:
                raise ArithmeticError(("missing power", width, a))
            for e in (exponent, exponent + period):
                t, remainder = divmod(2**e - b, modulus)
                x = a + 2**width * t
                require(remainder == 0 and t >= 0 and x % (2**width) == a % (2**width),
                        "suffix", width, a)
                require(orbit(x, width)[-1] == 2**e, "power of 2", width, a)
    require(orbit(151, 3) == [151, 227, 341, 512], "151")


if __name__ == "__main__":
    check_parity()
    check_meetings()
    check_windows()
    check_suffixes()
    print("Collatz examples passed: parity lengths 1-12, k = 0-999, "
          "36 meeting windows and all 510 binary suffixes of lengths 1-8.")
