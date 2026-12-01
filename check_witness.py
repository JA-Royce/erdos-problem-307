"""Verify the unbounded-tail obstruction for missing-139 core 36793."""

from math import isqrt, prod


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier without Python's -O option.")

    core = {p for p in range(2, 282) if is_prime(p)}
    core.difference_update({139, 227})
    core.update({283, 349})
    assert len(core) == 60 and all(is_prime(p) for p in core)

    modulus = 73516709237
    assert is_prime(modulus)
    core_product = prod(core)
    derivative = sum(core_product // p for p in core)
    assert (derivative - 2 * core_product) % modulus == 0
    residue = core_product % modulus
    assert residue == 59679423089
    assert pow(residue, (modulus - 1) // 2, modulus) == modulus - 1

    print(f"Core 36793: {len(core)} primes, M mod {modulus} = {residue}.")
    print("For every integer y, M + (F(M) - 2M)y is a quadratic nonresidue")
    print("modulo this prime. No tail can complete this particular core.")


if __name__ == "__main__":
    main()
