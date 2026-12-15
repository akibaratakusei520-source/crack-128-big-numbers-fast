"""Factor up to 128 integers below 2^62, fast, stdlib only.

Reads the single /input/<id>.in file (line 1: N, then N integers) and
writes prime factors, non-decreasing, one line per integer, to the
matching /output/<id>.out.

Strategy: strip small factors in bulk with gcd against primorial
chunks, recognise primes with deterministic Miller-Rabin for < 2^64,
take perfect-power shortcuts, and split what remains with Brent's
Pollard rho using batched gcd. Duplicate inputs are factored once.
"""
import os
from math import gcd, isqrt

# Deterministic Miller-Rabin bases for n < 2^64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i, ok in enumerate(sieve) if ok]


_SMALL = _primes_upto(1000)
# Primorial chunks: products of consecutive small primes, each < 2^62,
# so one gcd per chunk finds any small factor in C speed.
_CHUNKS = []
_acc = 1
for _p in _SMALL:
    if _acc > (1 << 62) // _p:
        _CHUNKS.append(_acc)
        _acc = _p
    else:
        _acc *= _p
_CHUNKS.append(_acc)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_brent(n):
    """Return a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    seed = 1
    while True:
        y = seed + 1
        c = seed * 7 + 1
        m = 256  # batch this many rho steps between gcd calls
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        seed += 1


def _split(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    root = isqrt(n)
    if root * root == n:
        _split(root, out)
        _split(root, out)
        return
    # Perfect cube shortcut (prime cubes are common edge cases).
    cube = round(n ** (1.0 / 3.0))
    for cand in (cube - 2, cube - 1, cube, cube + 1, cube + 2):
        if cand > 1 and cand * cand * cand == n:
            _split(cand, out)
            _split(cand, out)
            _split(cand, out)
            return
    d = _pollard_brent(n)
    _split(d, out)
    _split(n // d, out)


def factor(n):
    factors = []
    rest = n
    for chunk in _CHUNKS:
        if rest == 1:
            break
        g = gcd(rest, chunk)
        while g > 1:
            # g is a product of small primes (with multiplicity capped
            # by the chunk); peel them off one prime at a time.
            for p in _SMALL:
                while rest % p == 0:
                    factors.append(p)
                    rest //= p
            g = gcd(rest, chunk) if rest > 1 else 1
    if rest > 1:
        _split(rest, factors)
    factors.sort()
    return factors


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(in_dir))
    src = os.path.join(in_dir, names[0])
    with open(src, "r", encoding="utf-8") as fh:
        tokens = fh.read().split()
    count = int(tokens[0])
    numbers = [int(t) for t in tokens[1 : 1 + count]]
    cache = {}
    lines = []
    for value in numbers:
        if value not in cache:
            cache[value] = " ".join(str(p) for p in factor(value))
        lines.append(cache[value])
    os.makedirs(out_dir, exist_ok=True)
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open(os.path.join(out_dir, stem + ".out"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
