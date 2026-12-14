import math
import os
from itertools import compress

SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def base_primes(limit):
    if limit < 2:
        return []
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytearray((limit - p * p) // p + 1)
    return list(compress(range(limit + 1), sieve))


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def count_range(a, b, primes):
    if a == b:
        return 1 if is_prime(a) else 0
    seg = bytearray(b'\x01' * (b - a + 1))
    if a == 1:
        seg[0] = 0
    for p in primes:
        if p * p > b:
            break
        start = p * p
        if start < a:
            start = -(-a // p) * p
        if start <= b:
            seg[start - a::p] = b'\x00' * ((b - start) // p + 1)
    return seg.count(1)


def main():
    din = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    dout = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(din)[0][:-3]
    tok = open(f'{din}/{name}.in', 'rb').read().split()
    ranges = [(int(tok[i]), int(tok[i + 1])) for i in range(0, len(tok), 2)]
    primes = base_primes(math.isqrt(max(b for _, b in ranges))) if any(a != b for a, b in ranges) else []
    out = [count_range(a, b, primes) for a, b in ranges]
    with open(f'{dout}/{name}.out', 'w') as f:
        f.write('\n'.join(map(str, out)) + '\n')


main()