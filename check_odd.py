"""Verify the all-odd support bound for Erdős Problem 307. Run with Python 3.8+."""

from fractions import Fraction
from math import isqrt, prod


# Bit i selects the i-th compulsory odd prime in increasing order, starting at i=0.
MASK = int(
    "b7360ff53e4b6b9d30a3b2d0377cb13597206a9b49eb05e0fdbc8f63242b323f"
    "5acb26e4d76ee9ce39fef0dffc4618d2346c5cb61a8c818aa27c86e2961477aa0"
    "8d9acc4ccfa4401f085a6f267a88c45e",
    16,
)


def legendre(a, prime):
    """Evaluate the Legendre symbol by the binary Jacobi algorithm."""
    n = prime
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == 3 and n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier without Python's -O option.")

    primes = [
        p for p in range(3, 16001, 2)
        if all(p % d for d in range(3, isqrt(p) + 1, 2))
    ]
    h1411 = sum((Fraction(1, p) for p in primes[:1411]), Fraction(0))
    h1413 = h1411 + Fraction(1, primes[1411]) + Fraction(1, primes[1412])
    assert h1411 < 2
    cap = int(1 / (2 - h1411))
    assert cap == 15592 < 16000

    # After omitting p, the largest possible sum of 1412 terms is H_1413 - 1/p.
    compulsory = [p for p in primes[:1413] if h1413 - Fraction(1, p) < 2]
    compulsory_set = set(compulsory)
    optional = [p for p in primes if p <= cap and p not in compulsory_set]
    assert compulsory == primes[:1174] and compulsory[-1] == 9479
    assert (len(optional), optional[0], optional[-1]) == (643, 9491, 15583)
    assert MASK >> len(compulsory) == 0
    rows = [q for i, q in enumerate(compulsory) if (MASK >> i) & 1]
    assert len(rows) == 326

    fixed_product = prod(compulsory)
    fixed_sign = prod(legendre(fixed_product // q, q) for q in rows)
    assert fixed_sign == -1
    for p in optional:
        assert prod(legendre(p, q) for q in rows) == 1, p

    print(f"Largest possible prime at size 1412: {cap} (integer upper bound)")
    print(f"Compulsory primes: {len(compulsory)}; optional primes: {len(optional)}")
    print(f"Certificate rows: {len(rows)}; fixed sign: -1; every optional sign: +1")
    print("Size 1412 is impossible. Even total size then gives the bound 1414.")


if __name__ == "__main__":
    main()
