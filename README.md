# crack-128-big-numbers-fast

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/akibaratakusei520-source/crack-128-big-numbers-fast/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/akibaratakusei520-source/crack-128-big-numbers-fast/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast Python factorer for up to 128 integers below 2^62: primorial-gcd
chunks strip small factors in bulk, deterministic Miller-Rabin (the
7-base set for < 2^64) recognises primes, perfect square/cube
shortcuts handle prime powers, and Brent's Pollard rho with batched
gcd splits the remaining hard composites. Duplicates are cached.
All four public examples pass in about 0.11 s each locally.

## Run it

```sh
python3 -P -s main.py
```

Reads the single file in `/input` and writes prime factors, one line
per integer in non-decreasing order, to the matching file in `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
