#!/usr/bin/env python3
"""
Support for Theorem 2 (density-one, F(n) -> infinity for almost all n).

Key fact used: for any fixed shift k0>=3, omega(n+k0) has normal order loglog n
(Hardy-Ramanujan / Turan).  Then  F(n) >= g(k0) * omega(n+k0), and with
k0 = 15 (g is maximized there, g(15)~1/e~0.368),
    F(n) >= (1/e - o(1)) loglog n  for almost all n.

This script checks numerically, over dyadic ranges, that:
  - mean and median of omega(n+15) track loglog n,
  - the fraction of n with omega(n+15) < (1/2) loglog n (the Turan exceptional
    set) shrinks,
  - hence g(15)*omega(n+15) (a lower bound for F(n)) grows like loglog n for
    typical n.
"""
import numpy as np, math

def omega_sieve(N):
    omega = np.zeros(N + 1, dtype=np.int16)
    is_comp = np.zeros(N + 1, dtype=bool)
    for p in range(2, N + 1):
        if not is_comp[p]:
            omega[p::p] += 1
            if p * p <= N:
                is_comp[p * p::p] = True
    return omega

def main():
    N = 60_000_000
    k0 = 15
    g15 = math.log(math.log(k0)) / math.log(k0)
    print(f"# g(15) = {g15:.5f} (~1/e = {1/math.e:.5f})")
    print(f"# sieving to {N} ...", flush=True)
    omega = omega_sieve(N)
    print("# done\n")
    print(f"{'range ~2^a':>12} {'loglog n':>9} {'mean w':>8} {'med w':>6} "
          f"{'frac w<.5ll':>11} {'frac w<.9ll':>11} {'g15*mean w':>11}")
    a = 10
    while True:
        lo = 1 << a
        if lo + 15 >= N: break
        hi = min(lo + 2_000_000, N - 16)
        w = omega[lo + k0: hi + k0].astype(np.float64)
        ll = math.log(math.log(lo))
        mean = w.mean(); med = float(np.median(w))
        f5 = float((w < 0.5 * ll).mean())
        f9 = float((w < 0.9 * ll).mean())
        print(f"{'2^'+str(a):>12} {ll:>9.4f} {mean:>8.4f} {med:>6.0f} "
              f"{f5:>11.4f} {f9:>11.4f} {g15*mean:>11.4f}")
        a += 2
    print()
    print("Interpretation: mean omega(n+15) ~ loglog n (Hardy-Ramanujan), the")
    print("fraction below (1/2)loglog n (Turan exceptional set) shrinks, so for")
    print("density-one n, F(n) >= g(15)*omega(n+15) ~ (1/e) loglog n -> infinity.")

if __name__ == "__main__":
    main()
