import bisect
import math
import os
from itertools import compress

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
MR_BASES = (2, 3, 5, 7, 11, 13, 17)  # deterministic for n < 3.4e14, covers all n <= 1e12


def base_primes(limit):
    """Primes <= limit: odd-only bytearray sieve, compress extraction."""
    if limit < 2:
        return []
    if limit == 2:
        return [2]
    n = limit >> 1  # index i stands for value 2i+1
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = 0
    for i in range(1, (math.isqrt(limit) >> 1) + 1):
        if sieve[i]:
            p = 2 * i + 1
            start = (p * p) >> 1
            sieve[start::p] = bytearray((n - start) // p + 1)
    return [2] + list(compress(range(3, limit + 1, 2), sieve[1:]))


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in MR_BASES:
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


def seg_count(lo, hi, primes):
    """bytearray over [lo, hi], 1 = prime candidate; composites marked out."""
    seg = bytearray(b'\x01') * (hi - lo + 1)
    if lo == 1:
        seg[0] = 0
    k = bisect.bisect_right(primes, hi - lo + 1)
    for p in primes[:k]:
        pp = p * p
        if pp > hi:
            break
        start = pp if pp >= lo else -(-lo // p) * p
        if start <= hi:
            seg[start - lo::p] = b'\x00' * ((hi - start) // p + 1)
    for p in primes[k:]:
        pp = p * p
        if pp > hi:
            break
        start = pp if pp >= lo else -(-lo // p) * p
        if start <= hi:
            seg[start - lo] = 0  # p exceeds the width: at most one multiple here
    return seg


def main():
    din = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    dout = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(din)[0][:-3]
    tok = open(f'{din}/{name}.in', 'rb').read().split()
    ranges = [(int(tok[i]), int(tok[i + 1])) for i in range(0, len(tok), 2)]
    n = len(ranges)
    x = math.isqrt(max(b for _, b in ranges))
    # pi(x) estimate, x/(ln x - 1): guides routing only, never correctness
    pi = x // max(2, int(math.log(x)) - 1) if x > 50 else x
    out = [0] * n
    mr_idx = []
    seg_idx = []
    for i, (a, b) in enumerate(ranges):
        if b < 1000 or (b - a + 1) * 8 < pi:
            mr_idx.append(i)
        else:
            seg_idx.append(i)
    primes = base_primes(x) if seg_idx else []
    for i in mr_idx:
        a, b = ranges[i]
        out[i] = (1 if a <= 2 <= b else 0) + sum(1 for k in range(a | 1, b + 1, 2) if is_prime(k))
    if seg_idx:
        # sieve close ranges as one merged span (one base-prime loop each group)
        seg_idx.sort(key=lambda i: ranges[i][0])
        groups = []
        cur = [seg_idx[0]]
        hi_max = ranges[cur[0]][1]
        for i in seg_idx[1:]:
            a, b = ranges[i]
            if a - hi_max - 1 <= 4_000_000 and b - ranges[cur[0]][0] <= 40_000_000:
                cur.append(i)
                if b > hi_max:
                    hi_max = b
            else:
                groups.append(cur)
                cur = [i]
                hi_max = b
        groups.append(cur)
        for g in groups:
            lo = ranges[g[0]][0]
            hi = max(ranges[i][1] for i in g)
            seg = seg_count(lo, hi, primes)
            for i in g:
                a, b = ranges[i]
                out[i] = seg[a - lo:b - lo + 1].count(1)
    with open(f'{dout}/{name}.out', 'w') as f:
        f.write('\n'.join(map(str, out)) + '\n')


main()