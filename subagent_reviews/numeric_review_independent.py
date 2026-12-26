#!/usr/bin/env python3
"""
Revision adversarial independiente y NUMERICA de proof/proof.md (Erdos #1203).

Escrito desde cero por el revisor (no reutiliza experiments/*.py del repo).
Verifica de forma independiente las afirmaciones numericas de las
secciones 0, 2, 3 y 4 del documento, e incluye una busqueda adversarial
de contraejemplos a la optimalidad de P_9 = 223092870.

Uso:
    source .venv/bin/activate
    python subagent_reviews/numeric_review_independent.py
"""
import math
import time
import numpy as np

t_start = time.time()

def g(k):
    """g(k) = log(log k)/log k, natural logs, k>=2 (and we also handle k>e via branch)."""
    return math.log(math.log(k)) / math.log(k)

def hr(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)

# -----------------------------------------------------------------------
# TASK 1: g(k) for k = 2..30
# -----------------------------------------------------------------------
hr("TASK 1: g(k) = loglog(k)/log(k) for k=2..30")

gvals = {}
for k in range(2, 31):
    gvals[k] = g(k)
    print(f"k={k:3d}  g(k) = {gvals[k]: .10f}")

neg_ks = [k for k in range(2, 31) if gvals[k] < 0]
print("\nk in [2,30] with g(k) < 0:", neg_ks)
assert neg_ks == [2], "FAIL: g(k)<0 should hold ONLY for k=2"
print("CONFIRMED: g(k) < 0 only at k=2 (for k in [2,30]).")

pos_rest = all(gvals[k] > 0 for k in range(3, 31))
print("g(k) > 0 for all k in [3,30]:", pos_rest)
assert pos_rest

inc_3_15 = all(gvals[k + 1] > gvals[k] for k in range(3, 15))
dec_16_30 = all(gvals[k + 1] < gvals[k] for k in range(16, 30))
print("g strictly increasing on integers [3,15]:", inc_3_15)
print("g strictly decreasing on integers [16,30]:", dec_16_30)
assert inc_3_15 and dec_16_30

argmax_int = max(range(2, 31), key=lambda k: gvals[k])
print(f"\nInteger argmax of g on [2,30] is k = {argmax_int}")
assert argmax_int == 15

print(f"g(15)  = {gvals[15]:.10f}")
print(f"g(16)  = {gvals[16]:.10f}")
print(f"1/e    = {1/math.e:.10f}")
print(f"g(15) < g(16)? {gvals[15] < gvals[16]}  (should be FALSE -> g(15) is the max)")
print(f"g(15) < 1/e strictly? {gvals[15] < 1/math.e}")
print(f"1/e - g(15) = {1/math.e - gvals[15]:.3e}  (doc claims ~2.6e-6)")

# compare to doc's stated values
doc_g15 = 0.3678768
doc_g16 = 0.3678084
print(f"\nDoc states g(15)~{doc_g15}, g(16)~{doc_g16}")
print(f"Computed  g(15)={gvals[15]:.7f}, g(16)={gvals[16]:.7f}")
assert abs(gvals[15] - doc_g15) < 1e-6
assert abs(gvals[16] - doc_g16) < 1e-6
print("CONFIRMED: numeric values of g(15), g(16) match the document to displayed precision.")

# -----------------------------------------------------------------------
# TASK 2: r*g(P_r) for r=1..20, and the S_1/S_2 exceptions
# -----------------------------------------------------------------------
hr("TASK 2: r*g(P_r) for r=1..20 (P_r = r-th primorial)")

def sieve_primes(n):
    """Simple numpy sieve of Eratosthenes, returns array of primes <= n."""
    is_p = np.ones(n + 1, dtype=bool)
    is_p[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i:: i] = False
    return np.nonzero(is_p)[0]

primes_small = sieve_primes(200)  # first ~46 primes, far more than 25 needed
primes_list = primes_small.tolist()
print("First 25 primes:", primes_list[:25])

# P_r via exact big-int product (Python ints are arbitrary precision)
P = [1]
for p in primes_list[:25]:
    P.append(P[-1] * p)
# also log P_r via sum of logs (more robust for huge r, cross-check)
logP = [0.0]
for p in primes_list[:25]:
    logP.append(logP[-1] + math.log(p))

def g_from_log(L):
    """g(m) given log(m)=L directly (avoids forming huge ints)."""
    return math.log(L) / L

rg_direct = {}
rg_logsum = {}
for r in range(1, 21):
    rg_direct[r] = r * g(P[r])
    rg_logsum[r] = r * g_from_log(logP[r])
    agree = abs(rg_direct[r] - rg_logsum[r]) < 1e-9
    print(f"r={r:2d}  P_r={P[r]:<30d}  r*g(P_r)={rg_direct[r]:.6f}  "
          f"(logsum cross-check {rg_logsum[r]:.6f}, agree={agree})")
    assert agree

best_r = max(rg_direct, key=rg_direct.get)
print(f"\nGlobal max over r=1..20 at r = {best_r}, value = {rg_direct[best_r]:.6f}")
print(f"P_9 = {P[9]}")
assert best_r == 9
assert P[9] == 223092870
assert abs(rg_direct[9] - 1.384013) < 1e-5
print("CONFIRMED: max is at r=9, P_9=223092870, 9*g(P_9) = %.6f (doc: 1.384013...)" % rg_direct[9])

# monotonic decrease for r>9, and smaller for r<9 too (within r=1..20, excluding r=1,2 special case)
decreasing_after_9 = all(rg_direct[r] > rg_direct[r + 1] for r in range(9, 20))
increasing_before_9_from_3 = all(rg_direct[r] < rg_direct[r + 1] for r in range(3, 9))
print(f"\nStrictly decreasing for r=9..20: {decreasing_after_9}")
print(f"Strictly increasing for r=3..9: {increasing_before_9_from_3}")
print("Sequence r*g(P_r), r=3..14:", [round(rg_direct[r], 6) for r in range(3, 15)])
# trend towards 1 as r grows further
for r in [30, 50, 100, 200]:
    pr = [1]
    L = 0.0
    pl = sieve_primes(1300).tolist()
    for p in pl[:r]:
        L += math.log(p)
    val = r * g_from_log(L)
    print(f"  (extra) r={r}: r*g(P_r) = {val:.6f}  (should trend -> 1 from above)")

# --- S_1 and S_2: the omega=1 and omega=2 classes do NOT peak at the primorial ---
hr("TASK 2b: S_1, S_2 (max of omega(m)*g(m) restricted to omega(m)=1,2) via brute force")

def omega_trial_division(m, primes_cache):
    """Exact omega(m) via trial division (fine for m up to ~1e8)."""
    n = m
    cnt = 0
    for p in primes_cache:
        if p * p > n:
            break
        if n % p == 0:
            cnt += 1
            while n % p == 0:
                n //= p
    if n > 1:
        cnt += 1
    return cnt

# Brute force over an ample range to find sup over omega(m)=1 class (prime powers)
# and omega(m)=2 class, up to N=200000 (g is decreasing for m>=16 so any m>=16 is
# dominated by the m=16 or m=21 boundary values; this range is vastly more than enough).
N_check = 200_000
primes_for_trial = sieve_primes(500).tolist()

best_r1 = (-1e9, None)
best_r2 = (-1e9, None)
for m in range(2, N_check + 1):
    om = omega_trial_division(m, primes_for_trial)
    if om == 1:
        val = g(m)
        if val > best_r1[0]:
            best_r1 = (val, m)
    elif om == 2:
        val = 2 * g(m)
        if val > best_r2[0]:
            best_r2 = (val, m)

print(f"S_1 = max over {{m: omega(m)=1}} of g(m), searched m<=\n{N_check}: "
      f"value={best_r1[0]:.7f} at m={best_r1[1]}")
print(f"S_2 = max over {{m: omega(m)=2}} of 2*g(m), searched m<={N_check}: "
      f"value={best_r2[0]:.7f} at m={best_r2[1]}")

print(f"\nDoc claims: S_1 = g(16) = {g(16):.7f} at m=16 (NOT at P_1=2, g(2)={g(2):.4f})")
print(f"Doc claims: S_2 = 2*g(15) = {2*g(15):.7f} at m=15 (NOT at P_2=6, 2*g(6)={2*g(6):.4f})")

assert best_r1[1] == 16, f"FAIL: expected S_1 argmax at 16, got {best_r1[1]}"
assert best_r2[1] == 15, f"FAIL: expected S_2 argmax at 15, got {best_r2[1]}"
assert abs(best_r1[0] - g(16)) < 1e-9
assert abs(best_r2[0] - 2 * g(15)) < 1e-9
print("CONFIRMED: brute force independently finds argmax 16 for r=1 and 15 for r=2,")
print("confirming these two small classes are NOT maximized at the primorial P_1=2, P_2=6.")
print(f"Both S_1={best_r1[0]:.4f} and S_2={best_r2[0]:.4f} are well below c*=1.384013.")

# -----------------------------------------------------------------------
# TASK 3: sup_j (j+1)*g(2*P_j+15), j=1..15
# -----------------------------------------------------------------------
hr("TASK 3: (j+1)*g(2*P_j+15) for j=1..15 (Stormer refinement)")

jvals = {}
for j in range(1, 16):
    Pj = P[j]
    arg = 2 * Pj + 15
    jvals[j] = (j + 1) * g(arg)
    print(f"j={j:2d}  P_j={Pj:<15d}  2P_j+15={arg:<17d}  (j+1)*g(2P_j+15) = {jvals[j]:.6f}")

best_j = max(jvals, key=jvals.get)
print(f"\nGlobal max over j=1..15 at j = {best_j}, value = {jvals[best_j]:.6f}")
print(f"P_6 = {P[6]}")
assert best_j == 6
assert P[6] == 30030
assert abs(jvals[6] - 1.525663) < 1e-5 or abs(jvals[6]-1.5257) < 1e-4
print("CONFIRMED: max at j=6, P_6=30030, 7*g(2*P_6+15) = %.6f (doc: 1.525663.../1.5257)" % jvals[6])

print(f"\nTotal elapsed so far: {time.time()-t_start:.1f}s")
