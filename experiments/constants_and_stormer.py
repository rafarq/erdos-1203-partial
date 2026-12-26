#!/usr/bin/env python3
"""
(1) c* = sup_m omega(m) * g(m),  g(m)=loglog m/log m.
    Since the smallest m with omega(m)=r is the primorial P_r, and g decreases,
    sup_m omega(m) g(m) = max_r r*g(P_r).  Compute it exactly.

(2) Stormer-type refinement: for n large, among the first two multiples of P_j
    after n (cofactors q, q+1 consecutive), at least one cofactor is NOT
    p_j-smooth (Stormer: finitely many consecutive p_j-smooth pairs), giving an
    extra prime, so omega >= j+1 at some k <= 2P_j.  Lower bound on liminf F:
        sup_j (j+1) * g(2 P_j + 15).
    (This is a liminf statement -- needs n large.)

(3) Large-deviation rate Q(delta)=delta*log delta - delta + 1 (exceptional set
    for Theorem 2, almost-all result).
"""
import math
from sympy import prime

def g_of_log(L):  # g as function of L=log m
    return math.log(L) / L

def main():
    # (1) c*
    best = (0.0, None, None)
    logP = 0.0
    table = []
    for r in range(1, 60):
        logP += math.log(int(prime(r)))
        cr = r * g_of_log(logP)
        table.append((r, cr, logP))
        if cr > best[0]:
            best = (cr, r, logP)
    print("(1) c* = sup_m omega(m) loglog m/log m  (smallest m with omega=r is P_r):")
    print(f"    MAX = {best[0]:.6f} at r={best[1]}  (P_{best[1]}, log P = {best[2]:.4f}, P ~ {math.exp(min(best[2],700)):.4e})")
    # all-n safe value with +15 window shift
    r9 = best[1]; logP9 = best[2]
    P9 = 1
    for r in range(1, r9+1): P9 *= int(prime(r))
    L_shift = math.log(P9 + 15)
    val_alln = r9 * g_of_log(L_shift)
    print(f"    all-n guaranteed (window [16,15+P_r]): F(n) >= {r9}*g(P_{r9}+15) = {val_alln:.6f} for ALL n>=1")
    print(f"    P_{r9} = {P9}")

    # (2) Stormer refinement
    print()
    print("(2) Stormer refinement  sup_j (j+1) g(2 P_j + 15)  (liminf, n large):")
    bestS = (0.0, None)
    logP = 0.0
    Pcum = 1
    for j in range(1, 40):
        pj = int(prime(j)); logP += math.log(pj); Pcum *= pj
        L2 = math.log(2*Pcum + 15)
        val = (j+1) * g_of_log(L2)
        if val > bestS[0]: bestS = (val, j)
        if j <= 12:
            print(f"    j={j:2d} P_j={Pcum:>10} (j+1)g(2P_j+15) = {val:.6f}")
    print(f"    MAX (Stormer liminf bound) = {bestS[0]:.6f} at j={bestS[1]}")
    print(f"    vs plain c* = {best[0]:.6f}")

    # Generalized Stormer: among first T multiples, cofactors q,...,q+T-1; want one
    # with >= s prime factors > p_j.  For s extra primes guaranteed we'd need T
    # consecutive ints not all "p_j-smooth times <=s-1 large primes" -- only bounded
    # gains provable. Show the trade-off sup_j (j+s) g((s+1) P_j) for small s.
    print()
    print("(2b) hypothetical (j+s)g((s+1)P_j+15) for s=1..4 (NOT all rigorous for s>=2):")
    for s in range(1, 5):
        bb=(0,None); logP=0; Pc=1
        for j in range(1,40):
            pj=int(prime(j)); logP+=math.log(pj); Pc*=pj
            val=(j+s)*g_of_log(math.log((s+1)*Pc+15))
            if val>bb[0]: bb=(val,j)
        print(f"    s={s}: max {bb[0]:.4f} at j={bb[1]}")

    # (3) Q(delta)
    print()
    print("(3) Large-deviation rate Q(delta)=delta log delta - delta + 1:")
    for d in [0.1,0.2,0.3,0.5,0.7,0.9]:
        Q = d*math.log(d)-d+1
        print(f"    delta={d}: Q={Q:.4f}  (exceptional set <= x (log x)^(-{Q:.3f}+o(1)))")

if __name__ == "__main__":
    main()
