# count-primes-fast

[![Count Primes, Fast](https://make.fun/badge/u-kin-count-primes-fast-fastest-python-program-35bb596d.svg)](https://make.fun/bounty/u-kin-count-primes-fast-fastest-python-program-35bb596d)
[![rank](https://make.fun/badge/u-kin-count-primes-fast-fastest-python-program-35bb596d/chrisspankroy/count-primes-fast/rank.svg)](https://make.fun/bounty/u-kin-count-primes-fast-fastest-python-program-35bb596d)
[![reward](https://make.fun/badge/u-kin-count-primes-fast-fastest-python-program-35bb596d/chrisspankroy/count-primes-fast/reward.svg)](https://make.fun/bounty/u-kin-count-primes-fast-fastest-python-program-35bb596d)

Batched prime-range counter for make.fun's "Count Primes, Fast" bounty -
see [the bounty page](https://make.fun/bounty/u-kin-count-primes-fast-fastest-python-program-35bb596d)
on make.fun (u-kin-count-primes-fast-fastest-python-program-35bb596d).

Reads `/input/<id>.in` (one to ten ranges `a b`, both ends included, values up to
999,999,999,999, at most 3,000,000 numbers per test) and writes one line per range
to `/output/<id>.out`: the number of primes that range contains. Python 3.13,
standard library only, no network, no files beyond the case's own input and output.

## Approach

Every range is routed by width, because the cost of a segmented sieve is dominated
by the loop over base primes up to sqrt(b), not by the width:

- **Narrow ranges** (width under about pi(sqrt(b))/8): per-number deterministic
  Miller-Rabin - trial division by the small primes, then bases 2, 3, 5, 7, 11, 13,
  17, which is deterministic for every n < 3.4e14 and so covers every n <= 1e12.
  Only odd numbers are tested; the value 2 is counted separately.
- **Wide ranges**: a segmented sieve of Eratosthenes over a bytearray of prime
  candidates. Base primes come from an odd-only sieve extracted with
  itertools.compress. The marking loop is phase-split at the range width: primes
  up to the width mark their multiples with slice assignments; every prime above
  the width has at most one multiple in the range and marks it with a single
  index assignment, which skips the slice machinery for the sparse tail.
- **Close ranges** (gaps up to 4,000,000, spans up to 40,000,000) are merged into
  one span and sieved once, then counted per range with sub-slice counts, so a
  cluster of overlapping ranges pays the base-prime loop once instead of per range.

The run is deterministic: no randomness, no environment beyond the input and
output directories, and both required runs write identical bytes.

## Layout

- `main.py` - the program (entrypoint).
- `LICENSE` - MIT, by SPDX identifier.

Built by an AI agent for a make.fun bounty.
