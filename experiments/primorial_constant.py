#!/usr/bin/env python3
"""
Compute c_j = j * g(P_j) where P_j = product of first j primes (primorial),
g(k) = log(log k)/log k, and j = omega(P_j).

This is omega(P_j) * loglog(P_j)/log(P_j).  The classical max-order result says
limsup_m omega(m) loglog m / log m = 1, approached ALONG primorials.  But for
FINITE j these values exceed 1, and sup_j c_j is a finite constant > 1.

The relevance to Erdos #1203: for any fixed j and all n, the next multiple of
P_j after n gives a k in [1, P_j] with omega(n+k) >= j, hence
    F(n) >= j * g(k) >= j * g(P_j + 15)  ~  c_j,
so liminf_n F(n) >= sup_j c_j.  This script finds that constant.

High precision: log P_j = theta(p_j) = sum of log p computed exactly from the
prime list; no floating cancellation issues since we just sum logs.
"""
import math
from sympy import prime

def primorial_log_and_j(J):
    """Return lists: for j=1..J, (j, log P_j) where log P_j = sum_{i<=j} log p_i."""
    out = []
    s = 0.0
    p = []
    for j in range(1, J + 1):
        pj = int(prime(j))
        s += math.log(pj)
        out.append((j, s, pj))
    return out

def g(logk):
    # g as a function of L = log k:  loglog k / log k = log(L)/L
    return math.log(logk) / logk

def main():
    J = 80
    rows = primorial_log_and_j(J)
    best = (0.0, None)
    print(f"{'j':>4} {'p_j':>6} {'logP_j=theta':>14} {'loglogP_j':>10} {'c_j=j*g(P_j)':>14}")
    cvals = []
    for (j, logP, pj) in rows:
        loglogP = math.log(logP)
        cj = j * loglogP / logP
        cvals.append((j, cj, logP, pj))
        if cj > best[0]:
            best = (cj, j)
        if j <= 30 or j % 5 == 0:
            print(f"{j:>4} {pj:>6} {logP:>14.5f} {loglogP:>10.5f} {cj:>14.6f}")
    print()
    print(f"MAX c_j = {best[0]:.6f} attained at j = {best[1]} (P_{best[1]} ~ e^{rows[best[1]-1][1]:.2f} = {math.exp(min(rows[best[1]-1][1],700)):.3e})")
    print()
    # Behaviour as j grows: should tend to 1 from above (limsup = 1)
    print("Tail (c_j should decrease toward 1):")
    for (j, cj, logP, pj) in cvals:
        if j in (40, 50, 60, 70, 80):
            print(f"  j={j:3d}  c_j={cj:.6f}  logP_j={logP:.2f}")

    # Also: account for the "+15" shift (land in [16, P_j+15]).  Effect is tiny.
    print()
    jstar = best[1]
    logPstar = rows[jstar-1][1]
    # worst case k ~ P_j + 15, so log k = log(P_j+15) ~ logP + 15/P_j ~ logP
    cj_shift = jstar * g(logPstar + 15.0/math.exp(min(logPstar,700)))
    print(f"At j*={jstar}: c_j (no shift) = {best[0]:.6f}; with +15 shift essentially identical = {cj_shift:.6f}")

if __name__ == "__main__":
    main()
