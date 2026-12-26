#!/usr/bin/env python3
"""
Numerical study of F(n) = max_{k>=1} omega(n+k) * loglog(k)/log(k).

Rigorous lower bound computed:
    F_K(n) = max_{3<=k<=K} omega(n+k) * g(k),   g(k)=log(log k)/log k,
with F_K(n) <= F(n).  (k=1,2 give g<=0, excluded; k=1,2 convention in the
problem gives nonpositive/junk terms, so they never attain the max.)

(A) generic-band minimum and mean of F_K.
(B) growth of F_K with n.
(C) where the argmax k sits.
(D) STRUCTURED WORST CASE: n = t * P_j (multiple of primorial).  The theorem
    claims F(n) >= j*g(P_j) via the next multiple of P_j.  We verify directly
    with K >= P_j for small j, computing the TRUE min over these worst n.
"""
import numpy as np
import math, sys, collections
from sympy import prime

def omega_sieve(N):
    omega = np.zeros(N + 1, dtype=np.int16)
    is_comp = np.zeros(N + 1, dtype=bool)
    for p in range(2, N + 1):
        if not is_comp[p]:
            omega[p::p] += 1
            if p * p <= N:
                is_comp[p * p::p] = True
    return omega

def gk_array(K):
    g = np.zeros(K + 1, dtype=np.float64)
    ks = np.arange(3, K + 1, dtype=np.float64)
    lk = np.log(ks)
    g[3:K + 1] = np.log(lk) / lk
    return g

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3_000_000
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 30_000
    print(f"# sieving omega up to N={N} ...", flush=True)
    omega = omega_sieve(N)
    g = gk_array(min(K, N))
    gfull = g
    print(f"# done. K={K}", flush=True)

    def F_K(n, Kloc=K):
        seg = omega[n + 3: n + Kloc + 1].astype(np.float64) * gfull[3:Kloc + 1]
        i = int(np.argmax(seg)); return float(seg[i]), i + 3

    # primorials <= K
    pj_le_K = []; P = 1; j = 0
    while True:
        j += 1; P *= int(prime(j))
        if P > K: break
        pj_le_K.append((j, P))
    best_cj = max((jj*math.log(math.log(PP))/math.log(PP) for jj,PP in pj_le_K), default=float('nan'))
    print(f"# primorials P_j<=K: {[(jj,PP) for jj,PP in pj_le_K]}; best guaranteed c_j within K = {best_cj:.4f}")

    # ---- (A) min and mean over generic band ----
    lo = N // 3
    hi = min(lo + 300_000, N - K - 1)
    fmin = 1e9; nmin = -1; kmin = -1; fsum = 0.0; cnt = 0
    for n in range(lo, hi):
        val, kk = F_K(n)
        fsum += val; cnt += 1
        if val < fmin: fmin = val; nmin = n; kmin = kk
    print(f"[A] band n in [{lo},{hi}): min F_K={fmin:.5f} at n={nmin}(k={kmin}); mean={fsum/cnt:.5f}")

    # ---- (C) argmax location ----
    buckets = collections.Counter()
    for n in range(lo, lo + 30000):
        _, kk = F_K(n)
        b = ('k<=15' if kk<=15 else '16-100' if kk<=100 else '101-1e3' if kk<=1000
             else '1e3-1e4' if kk<=10000 else '>1e4')
        buckets[b]+=1
    print(f"[C] argmax-k over 30000 n: {dict(buckets)}")

    # ---- (B) growth ----
    print("[B] growth:")
    for nn in [1000,5000,20000,100000,500000,1000000,2000000]:
        if nn+K<N:
            val,kk=F_K(nn); print(f"    n={nn:>9}: F_K={val:.4f}(k={kk}) loglogn={math.log(math.log(nn)):.4f}")

    # ---- (D) structured worst case, K>=P_j, own g array ----
    print("[D] structured worst case near multiples of P_j (claim: F(n) >= c_j = j*g(P_j)):")
    P = 1
    for j in range(1, 8):
        P *= int(prime(j))
        cj = j*math.log(math.log(P))/math.log(P) if P>math.e else float('nan')
        Kloc = 2*P + 50
        n_need = 3*P + Kloc + 10
        if n_need >= N:
            print(f"    j={j} P_j={P}: skipped (need N>~{n_need}, have {N})")
            continue
        gloc = gk_array(Kloc)
        def FKloc(n):
            seg = omega[n+3:n+Kloc+1].astype(np.float64)*gloc[3:Kloc+1]
            i=int(np.argmax(seg)); return float(seg[i]), i+3
        worst=1e9; wn=-1; wk=-1; tried=0
        # n ≡ 1 mod P_j  => least k with P_j|n+k is k*=P_j-1 (the genuine worst case).
        # Also scan n ≡ r for small r to be safe.
        for t in range(2, 5):
            for r in range(0, 6):
                nn = t*P + r
                if nn+Kloc>=N or nn<1: continue
                val,kk = FKloc(nn); tried+=1
                if val<worst: worst=val; wn=nn; wk=kk
        status = "OK  F>=c_j" if worst>=cj-1e-6 else "**BELOW c_j**"
        print(f"    j={j} P_j={P:>8} c_j={cj:.4f}: min F_K over {tried} n (n=tP_j+r) = {worst:.4f} (n={wn},k={wk})  {status}")

if __name__ == "__main__":
    main()
