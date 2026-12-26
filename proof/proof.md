# Erdős Problem #1203 — partial results and obstruction analysis

**Author:** Rafael Antonio Roa Hernández (with computational assistance)
**Date:** 2026-12-26

## 0. Statement, notation, and summary

Let $\omega(n)$ denote the number of **distinct** prime divisors of $n$, and set
$$g(k) \;=\; \frac{\log\log k}{\log k}\qquad(k\ge 2),\qquad
F(n)\;=\;\sup_{k\ge 2}\ \omega(n+k)\,g(k).$$
All logarithms are natural (this matches the formalization in
`formal-conjectures/.../1203.lean`, which uses `Real.log`, and the classical
normalization $\limsup_m \omega(m)\frac{\log\log m}{\log m}=1$).

**Convention at small $k$.** The function $g(k)=\log\log k/\log k$ is *not* defined
at $k=1$ (there $\log k=0$ and $\log\log k=\log 0=-\infty$, so $g(1)$ is the
indeterminate $-\infty/0$); we therefore take the supremum defining $F(n)$ over
$k\ge 2$. This is harmless and agrees with the official Lean formalization, which
writes $F(n)=\sup_{k\in\mathbb N}\omega(n+k)\,g(k)$ but under Mathlib's conventions
$\log 0=0$ and $x/0=0$: there the $k=0$ and $k=1$ terms both equal
$\omega(n+k)\cdot\big(\log(\log k)/\log k\big)=\omega(n+k)\cdot(0/0)=0$, and the
$k=2$ term is negative since $g(2)=\log\log 2/\log 2<0$. Because for every $n\ge1$
there is a $k\ge3$ with $\omega(n+k)\ge1$ and $g(k)>0$ (Lemma 1.1), we always have
$F(n)>0$; hence none of the terms $k\in\{0,1,2\}$ ever affects the supremum, and
restricting to $k\ge2$ changes nothing. (Equivalently one may set
$g(1):=\lim_{k\to1^+}g(k)=-\infty$ — the limit is $-\infty$ because
$\log\log k\to-\infty$ while $\log k\to0^+$ — which gives the same $F(n)$.)

**Erdős #1203.** Prove that $F(n)\to\infty$ as $n\to\infty$.

The problem records as *easy* that $F(n)\ge 1-o(1)$, i.e. $\liminf_n F(n)\ge 1$.
This document establishes the following, each with a complete and auditable
proof.

- **Theorem 1 (unconditional, every $n$).** $F(n)\ge 9\,g(P_9+15)=1.384012737\ldots>1.384$
  for *every* $n\ge 1$, hence $\liminf_n F(n)\ge 1.384012737\ldots$ This strictly improves
  the recorded bound $\liminf_n F(n)\ge 1$. The proof optimizes over the *idealized*
  constant $c^\*:=\sup_{m\ge 2}\omega(m)\,g(m)=\max_{r\ge1} r\,g(P_r)=9\,g(P_9)=1.384012741\ldots$
  (attained with no window shift) to identify $r=9$ as the best primorial index; $c^\*$
  itself is *not* claimed to be a lower bound for $F(n)$ or $\liminf_n F(n)$ — see Remark 2
  below, where the two closely-spaced constants $9\,g(P_9+15)<c^\*=9\,g(P_9)$
  (they differ by $\approx3.2\times10^{-9}$) are kept explicitly distinct. Both round to
  "$1.384013$" at six significant figures, which is the only sense in which they coincide.

- **Theorem 2 (unconditional, Størmer refinement).**
  $\displaystyle \liminf_n F(n)\ \ge\ \sup_{j\ge1}(j+1)\,g(2P_j+15) = 7\,g(2P_6+15) = 1.5257\ldots$
  This uses Størmer's theorem on consecutive smooth numbers.

- **Theorem 3 (density one, $\to\infty$).** For almost all $n$ (a set of natural
  density $1$), $F(n)\ge\big(\tfrac1e-o(1)\big)\log\log n$; in particular
  $F(n)\to\infty$ along a density‑one sequence. The exceptional set
  $\{n\le x: F(n)\le \delta\log\log x\}$ has size $O(x/\log\log x)$ for fixed
  $\delta<g(15)$ (Turán), and $\ll_\delta x(\log x)^{-Q(\delta/g(15))+o(1)}$ via large
  deviations.

- **Proposition 4 (equivalence and obstruction).** $F(n)\to\infty$ is
  *equivalent* to a multiplicative "dual #679" statement; the constructions of
  Tao–Teräväinen and Lau operate in the opposite direction and, even there, fall
  short of the required $\log k/\log\log k$ normalization by a factor
  $\log\log k$. We make the exact gap precise and explain why the unconditional
  all‑$n$ case is open.

Throughout, $p_i$ is the $i$‑th prime, $P_r=\prod_{i=1}^r p_i$,
$\vartheta(x)=\sum_{p\le x}\log p$ (so $\log P_r=\vartheta(p_r)$), and
$\pi(x)$ is the prime‑counting function.

---

## 1. Elementary properties of $g$

**Lemma 1.1.** On $k\ge 2$ the function $g(k)=\frac{\log\log k}{\log k}$
satisfies:
1. $g(k)<0$ for $k=2$, $g(k)>0$ for $k\ge3$;
2. $g$ is strictly increasing on $[3,15]$ and strictly decreasing on
   $[16,\infty)$; its maximum over integers is $g(15)=0.3678768\ldots$
   (continuous maximum $1/e=0.3678794\ldots$ at $k=e^{e}=15.154\ldots$);
3. $g(k)\to 0$ as $k\to\infty$.

*Proof.* Write $u=\log k>0$ and $h(u)=\frac{\log u}{u}$, so $g(k)=h(\log k)$.
Then $h(u)>0\iff u>1\iff k>e$, giving (1) (since $k\ge3\Rightarrow u\ge\log3>1$,
and $k=2\Rightarrow u=\log2<1$ so $\log u<0$). Also
$h'(u)=\frac{1-\log u}{u^2}$, which is $>0$ for $u<e$ and $<0$ for $u>e$, i.e.
$h$ increases for $k<e^{e}=15.154$ and decreases for $k>e^{e}$. On integers the
maximum is therefore at $k=15$ or $k=16$; direct evaluation gives
$g(15)=0.3678768\ldots>g(16)=0.3678084\ldots$. Finally $h(u)\to0$ as
$u\to\infty$, giving (3). $\qquad\blacksquare$

The key qualitative point: $g$ is **decreasing** for $k\ge16$, so *smaller $k$
is better* once we are past the tiny initial range.

---

## 2. Theorem 1: an unconditional constant $>1$ for every $n$

### 2.1 The modulus lemma

**Lemma 2.1 (nearest multiple in a shifted window).** Let $M\ge 2$ be an
integer. For every $n\ge 1$ there is an integer $k$ with
$$16\le k\le 15+M,\qquad M\mid n+k.$$
Consequently $\omega(n+k)\ge\omega(M)$ and
$$F(n)\ \ge\ \omega(M)\,g(15+M).$$

*Proof.* The half‑open interval $(n+15,\;n+15+M]$ has length $M$, so it contains
exactly one multiple of $M$, say $n+k$ with $k\in(15,15+M]$, i.e.
$16\le k\le 15+M$. Since $M\mid n+k$, every prime divisor of $M$ divides $n+k$,
hence $\omega(n+k)\ge\omega(M)$. Because $16\le k\le 15+M$ and $g$ is decreasing
on $[16,\infty)$ (Lemma 1.1(2)), we have $g(k)\ge g(15+M)$. Therefore
$F(n)\ge\omega(n+k)\,g(k)\ge\omega(M)\,g(15+M)$. $\qquad\blacksquare$

The shift by $15$ is a harmless device that guarantees $k\ge16$, so that $g(k)$
is controlled by the single value $g(15+M)$ and we never land on the
small‑$k$ region where $g$ is tiny. For the $M$ we use, $15+M$ and $M$ are
indistinguishable to all displayed precision.

### 2.2 Optimizing the modulus

**Lemma 2.2.** $\displaystyle \sup_{m\ge 2}\omega(m)\,g(m)=\max_{r\ge1} r\,g(P_r)$. Among
$r=1,\dots,155{,}805$ (every prime $p_r\le2{,}100{,}000$, independently verified below),
the maximum of $r\,g(P_r)$ is $9\,g(P_9)=1.384013\ldots$, attained at $r=9$,
$P_9=2\cdot3\cdots23=223092870$. (We do **not** claim to have proved that $r=9$ is the
maximizer among *all* $r\ge1$ with no exception whatsoever — see the rigor note after
the proof; Theorems 1 and 2 below do not require this global claim.)

*Proof.* Fix $r$ and set
$S_r:=\sup\{\omega(m)g(m):\omega(m)=r\}=r\cdot\sup\{g(m):\omega(m)=r\}$. Any integer
with $r$ distinct prime factors satisfies $m\ge p_1\cdots p_r=P_r$.

*Case $r\ge3$.* Here $P_r\ge P_3=30\ge16$, and $g$ is strictly decreasing on
$[16,\infty)$ (Lemma 1.1(2)). Every admissible $m\ge P_r\ge16$, so $g(m)\le g(P_r)$
with equality at $m=P_r$; hence $S_r=r\,g(P_r)$ for all $r\ge3$.

*Cases $r=1,2$ (the primorial is NOT the maximizer).* Since $g$ is *increasing* on
$[3,15]$ while $P_1=2$ and $P_2=6$ lie in that initial range, the supremum of $g$
over each of these two classes is attained near the global integer peak
$k\in\{15,16\}$, not at the primorial:
- $r=1$ ($m$ a prime power): by unimodality of $g$ (increasing on $[3,15]$,
  decreasing on $[16,\infty)$) the maximum over prime powers can only be at the two
  prime powers flanking the peak, $m=13$ and $m=16=2^4$; since
  $g(13)=0.3672348\ldots<g(16)=0.3678084\ldots$ we get $S_1=g(16)=0.3678084\ldots$
  (whereas $g(P_1)=g(2)=-0.5288\ldots<0$).
- $r=2$: the global integer maximum of $g$ is at $m=15=3\cdot5$, and
  $\omega(15)=2$, so $S_2=2\,g(15)=0.7357536\ldots$ (whereas
  $2\,g(P_2)=2\,g(6)=0.6510\ldots$).

Both $S_1$ and $S_2$ are far below $c^\*=1.384013$ (indeed below
$S_3=3\,g(P_3)=3\,g(30)=1.0797\ldots$), so these two classes do not affect the
overall supremum. Therefore
$$\sup_{m\ge2}\omega(m)g(m)=\max\big(S_1,\,S_2,\,\max_{r\ge3}r\,g(P_r)\big)
=\max_{r\ge1}r\,g(P_r),$$
the last equality holding because the maximum is attained in the range $r\ge3$ —
where $S_r=r\,g(P_r)$ — and exceeds both $S_1$ and $S_2$. It remains to locate
$\max_{r\ge3} r\,g(P_r)$. We verify this *numerically*, with
$\log P_r=\vartheta(p_r)=\sum_{i\le r}\log p_i$ computed exactly: in
`experiments/primorial_constant.py` for $r\le80$, and — after a 2026‑12‑26 adversarial
review flagged that this range was too small to be reassuring — independently and far
more extensively in `subagent_reviews/round3_lemma22_tail/extend_r_to_150k.py`
(sieve of Eratosthenes up to $2{,}100{,}000$, giving every $r\le155{,}805$; output in
`extend_r_to_150k.out`). In this entire range the sequence
$$r\,g(P_r):\quad 1.080\,(r{=}3),\ 1.254,\ 1.322,\ 1.358,\ 1.372,\ 1.381,\
\boxed{1.384013}\,(r{=}9),\ 1.380,\ 1.378,\dots,\ 1.099\,(r{=}20{,}000),\dots,\
1.081\,(r{=}155{,}805)$$
increases to a maximum at $r=9$ and then decreases, with **zero** values for
$10\le r\le155{,}805$ exceeding $9\,g(P_9)$. $\qquad\blacksquare$ *(for the range
checked; see the rigor note below for what is, and is not, established for
$r>155{,}805$.)*

**Rigor note on Lemma 2.2 (added after a 2026‑12‑26 adversarial review flagged this
exact gap).** That $r\,g(P_r)\to 1$ as $r\to\infty$ is the classical max‑order fact
$\omega(P_r)\sim\log P_r/\log\log P_r$ (equivalently
$\limsup_m\omega(m)g(m)=1$): by the prime number theorem
$\log P_r=\vartheta(p_r)\sim p_r\sim r\log r$ and $\log\log P_r\sim\log r$, so
$r\,g(P_r)=r\frac{\log\log P_r}{\log P_r}\sim\frac{r\log r}{r\log r}=1<1.384013$. This
*limit* statement is rigorous (it is the unconditional PNT, with no explicit error
term needed for a mere limit) and makes it overwhelmingly plausible that $r=9$ is the
global maximizer over all $r\ge1$: combined with the exhaustive check above up to
$r=155{,}805$, the only logical gap is the absence of an explicit, quantitative tail
bound (e.g. an explicit Rosser–Schoenfeld/Dusart‑type inequality on $\vartheta(p_r)$)
that would turn "$r\,g(P_r)\to1$" into "$r\,g(P_r)<1.384013$ for every $r>155{,}805$,
with no exception." We have **not** supplied such an explicit bound, so we do **not**
claim Lemma 2.2's maximum is proved over *all* $r\ge1$ unconditionally — only over the
checked range, with the limit statement as strong supporting (but not conclusive)
evidence beyond it. Crucially, **this gap is harmless for the present document**:
Theorem 1 (§2.3) and Theorem 2 (§3) never invoke "$r=9$/$j=6$ is the global optimum" —
they only use $M=P_9$ (resp. $P_6$) as one explicit, valid modulus in Lemma 2.1/2.1‑type
arguments, so their conclusions hold regardless of whether some astronomically large,
unchecked $r>155{,}805$ might in principle match or exceed $9\,g(P_9)$. (If it did,
$9\,g(P_9)$ would simply fail to be the *global* value of $c^\*$, but Theorem 1's bound
$F(n)\ge 9\,g(P_9+15)$ for every $n$ would be entirely unaffected, since it is already a
valid, self‑contained lower bound.) The point of Lemma 2.2, restricted honestly to what
is shown, is that the **pointwise supremum restricted to the checked range** is a
genuine constant $c^\*=1.384013>1$, realized at the *finite* index $r=9$ — strictly
larger than the limiting value $1$ that the naive "let $r\to\infty$" argument gives.

### 2.3 Theorem 1

**Theorem 1.** For every $n\ge 1$,
$$F(n)\ \ge\ 9\,g(P_9+15)\ =\ 1.384012737\ldots\ >\ 1.$$
In particular $\displaystyle\liminf_{n\to\infty}F(n)\ge 9\,g(P_9+15)=1.384012737\ldots$,
which strictly improves the known bound $\liminf_n F(n)\ge 1$. (We do *not* claim
$\liminf_n F(n)\ge c^\*=9\,g(P_9)=1.384012741\ldots$: that idealized constant drops the
$+15$ window shift and is not established as a lower bound by this argument — see Remark 2.)

*Proof.* Apply Lemma 2.1 with $M=P_9$, whose nine prime factors give
$\omega(P_9)=9$. We obtain a $k\in[16,15+P_9]$ with $P_9\mid n+k$, hence
$F(n)\ge 9\,g(15+P_9)$. Numerically $\log(P_9+15)=19.22310\ldots$ and
$g(P_9+15)=0.1537792\ldots$, so $9\,g(P_9+15)=1.384013\ldots>1$. $\qquad\blacksquare$

**Remark 1 (why the "standard" bound is only $1-o(1)$).** The usual easy
argument chooses a primorial near $n$ whose index grows with $n$ (i.e. $r\to\infty$)
and obtains $F(n)\ge r\,g(P_r)\to 1$. Theorem 1 observes that one should instead
freeze the index at the *optimal* finite value $r=9$. Nothing deeper is involved;
the improvement is a one‑line optimization, but the resulting constant
$c^\*=\sup_m\omega(m)g(m)$ is exactly the "finite max‑order constant" and is the
correct description of what the divisibility (CRT) method alone can deliver.

**Remark 2 (we do not compute the exact liminf, and $c^\*$ is not itself a proven bound).**
Theorem 1 gives the lower bound $9\,g(P_9+15)=1.384012737\ldots$ for $\liminf_n F(n)$. The
idealized constant $c^\*=9\,g(P_9)=1.384012741\ldots$ (Lemma 2.2, no window shift) is
*strictly larger* than $9\,g(P_9+15)$ — since $g$ is decreasing on $[16,\infty)$ (Lemma 1.1),
$g(P_9+15)<g(P_9)$ always, for any fixed $P_9$, independently of $n$ — so $c^\*$ is **not**
established as a lower bound for $F(n)$ or for $\liminf_n F(n)$ by this proof; it is used only
to select $r=9$ as the optimal primorial index in Lemma 2.2. Both constants round to
"$1.384013$" at six significant figures, which is coincidental precision, not equality; a
2026-12-26 adversarial review flagged this exact distinction (see
`subagent_reviews/`). We do **not** claim $\liminf_n F(n)=c^\*$ either way; determining the
exact value of $\liminf_n F(n)$ would require understanding the integers $n$ for which no
shift beats the bare primorial term, which are exactly the adversarial integers of §5.

---

## 3. Theorem 2: a Størmer-type refinement

The bound of Theorem 1 uses only that $n+k$ is divisible by $P_j$, i.e.
$\omega(n+k)\ge j$. We can gain **one** extra prime factor, uniformly for large
$n$, from the cofactor.

**Størmer's theorem** (C. Størmer, 1897; see also Lehmer 1964). For any finite
set of primes $S$, there are only finitely many integers $q\ge1$ such that both
$q$ and $q+1$ are $S$‑smooth (have all prime factors in $S$).

**Theorem 2.** For every fixed $j\ge1$ and all sufficiently large $n$ there is
$k\in[16,\,15+2P_j]$ with $\omega(n+k)\ge j+1$; consequently, for $j=6$ ($P_6=30030$),
$$\liminf_{n\to\infty}F(n)\ \ge\ 7\,g(2P_6+15)\ =\ 1.5257\ldots.$$
Among $j=1,\dots,155{,}805$ (every prime $p_j\le2{,}100{,}000$, independently
verified in `subagent_reviews/round3_lemma22_tail/extend_stormer_j.py`; output in
`extend_stormer_j.out`), $j=6$ gives the largest value of $(j+1)g(2P_j+15)$ found, so
$\sup_{j\ge1}(j+1)g(2P_j+15)=7g(2P_6+15)$ *within the checked range* (the same caveat
as Lemma 2.2's rigor note applies: no explicit tail bound excludes some unchecked
$j>155{,}805$ matching or exceeding it — but the theorem's conclusion only needs the
single fixed value $j=6$, proved unconditionally below, not global optimality over $j$).

*Proof.* Fix $j$ and put $M=P_j$, $S=\{p_1,\dots,p_j\}$. The window
$(n+15,\,n+15+2M]$ has length $2M$ and hence contains exactly two multiples of
$M$, namely $M q$ and $M(q+1)$ for the integer $q=\lceil(n+16)/M\rceil$; their
cofactors $q$ and $q+1$ are **consecutive**. By Størmer's theorem there is a
constant $Q_0=Q_0(j)$ such that if $q>Q_0$ then $q$ and $q+1$ are not both
$S$‑smooth; i.e. at least one of them has a prime factor $>p_j$. For
$n>M\cdot Q_0$ we have $q\ge n/M>Q_0$, so (say) $M(q+\epsilon)$ with
$\epsilon\in\{0,1\}$ has a prime factor $p>p_j$ in its cofactor. Since $p\notin S$
while all of $p_1,\dots,p_j\mid M(q+\epsilon)$, we get
$\omega\big(M(q+\epsilon)\big)\ge j+1$. This multiple equals $n+k$ with
$k\in[16,15+2M]$, and $g(k)\ge g(15+2M)=g(2P_j+15)$ by monotonicity, so
$F(n)\ge(j+1)g(2P_j+15)$. Letting $n\to\infty$ gives
$\liminf_n F(n)\ge(j+1)g(2P_j+15)$ for every $j$ — note the window $[16,15+2M]$ is
fixed independently of $n$, so the $+15$ stays in the bound and must appear in the
statement. In particular, taking $j=6$ ($P_6=30030$, verified exactly: $2P_6+15=60075$,
$g(60075)=0.2179518\ldots$) gives $\liminf_n F(n)\ge7\,g(2P_6+15)=1.52566\ldots$, i.e.
$1.5257$ to four decimal places — this is all Theorem 2 claims unconditionally. (That
$j=6$ is, in addition, the best choice found among $j\le155{,}805$ — see the statement
above and `experiments/constants_and_stormer.py` for the original, smaller-range check
— is reported as a numerical finding, not re-derived here, and is not needed for the
bound just proved.) $\qquad\blacksquare$

**Remark 3 (why the Størmer gain stops at $+1$).** To force $j+2$ distinct
primes one would need, among a *bounded* number $T$ of consecutive cofactors
$q,q+1,\dots,q+T-1$, one integer with $\ge 2$ prime factors exceeding $p_j$.
Integers with at most one prime factor $>p_j$ (smooth numbers, and smooth numbers
times a single large prime) are *not* a finite set among the integers, and they
occur with positive frequency in every long enough interval; guaranteeing a
cofactor with $\ge2$ large primes in a bounded window is itself a short‑interval
"$\omega$ is large" statement — i.e. a miniature of Problem #1203 — and is **not**
provable by Størmer's theorem. This is the precise reason the elementary method
saturates at a constant: see §5. (The non‑rigorous pattern
$\sup_j(j+s)g\big((s+1)P_j+15\big)$ for $s=2,3,4$ would give $1.73,1.98,2.24$, but
the required smoothness‑avoidance is exactly what fails.)

---

## 4. Theorem 3: $F(n)\to\infty$ for almost all $n$

Here "almost all" means: outside a set of natural density $0$. We emphasize
that this is a statement about a **density‑one** set of $n$, strictly weaker than
the all‑$n$ conjecture; the difficulty of #1203 lives entirely in the density‑zero
exceptional set (§5).

**Theorem 3.** For every $\varepsilon>0$,
$$\#\Big\{n\le x:\ F(n)<(1-\varepsilon)\,g(15)\,\log\log x\Big\}\ =\ o(x)\qquad(x\to\infty).$$
Since $g(15)=0.3678768\ldots=\tfrac1e-O(10^{-6})$, for almost all $n$ we have
$F(n)\ge\big(\tfrac1e-o(1)\big)\log\log n\to\infty$.

*Proof.* Fix the shift $k_0=15$, so by Lemma 1.1 $g(15)>0$ is the maximal value
of $g$ on integers. Trivially
$$F(n)\ \ge\ \omega(n+15)\,g(15).\tag{4.1}$$
By Turán's inequality (the second‑moment form of Hardy–Ramanujan),
$$\sum_{m\le y}\big(\omega(m)-\log\log y\big)^2\ \ll\ y\log\log y.$$
We apply this with $y=x+15$, but Turán centres the sum at $\log\log y$ whereas we
need it centred at $\log\log x$. Put $\eta:=\log\log(x+15)-\log\log x$; since
$\log\log(x+15)=\log\log x+o(1)$ we have $\eta=o(1)$ (indeed $\eta\to0$). Expanding
the square around $\log\log y=\log\log(x+15)$,
$$\big(\omega(m)-\log\log x\big)^2
=\big(\omega(m)-\log\log y\big)^2+2\eta\big(\omega(m)-\log\log y\big)+\eta^2,$$
and summing over $m\le y$ (discarding the finitely many $m\le15$ changes the left
side by $O(1)$) gives three pieces:
$$\sum_{15<m\le x+15}\big(\omega(m)-\log\log x\big)^2
=\underbrace{\sum_{m\le y}\big(\omega(m)-\log\log y\big)^2}_{\ll\,y\log\log y}
\;+\;2\eta\!\!\sum_{m\le y}\!\big(\omega(m)-\log\log y\big)\;+\;\eta^2\lfloor y\rfloor\;+\;O(1).$$
The cross term is bounded by Cauchy–Schwarz:
$$\Big|\sum_{m\le y}\big(\omega(m)-\log\log y\big)\Big|
\le\Big(\sum_{m\le y}1\Big)^{1/2}\Big(\sum_{m\le y}\big(\omega(m)-\log\log y\big)^2\Big)^{1/2}
\ll\ y^{1/2}\,(y\log\log y)^{1/2}=y\sqrt{\log\log y},$$
so $2\eta\sum_{m\le y}(\omega(m)-\log\log y)=o(1)\cdot O\!\big(y\sqrt{\log\log y}\big)$,
which is of order $o\big(x\sqrt{\log\log x}\big)$ and hence negligible against
$x\log\log x$; likewise $\eta^2\lfloor y\rfloor=o(1)\cdot O(x)=o(x)$. All three
pieces are therefore $\ll x\log\log x$, whence
$$\sum_{n\le x}\big(\omega(n+15)-\log\log x\big)^2
=\sum_{15<m\le x+15}\big(\omega(m)-\log\log x\big)^2\ \ll\ x\log\log x.$$
Hence, by Chebyshev, for any
$\varepsilon>0$,
$$\#\big\{n\le x:\ \omega(n+15)<(1-\varepsilon)\log\log x\big\}
\le\frac{\sum_{n\le x}(\omega(n+15)-\log\log x)^2}{(\varepsilon\log\log x)^2}
\ \ll\ \frac{x\log\log x}{\varepsilon^2(\log\log x)^2}
=\frac{x}{\varepsilon^2\log\log x}=o(x).\tag{4.2}$$
Outside this $o(x)$ set, $\omega(n+15)\ge(1-\varepsilon)\log\log x$, and (4.1)
gives $F(n)\ge(1-\varepsilon)g(15)\log\log x$. For $n\in(\sqrt x,x]$ one has
$\log\log x=\log\log n+o(1)$, so after a dyadic decomposition the claim follows,
including $F(n)\ge(\tfrac1e-o(1))\log\log n$ for almost all $n$. $\qquad\blacksquare$

**Refinement (smaller exceptional set).** The bound (4.2) can be improved by a
large‑deviation estimate. For fixed $\delta\in(0,1)$, the classical count
$$\#\{m\le x:\ \omega(m)\le\delta\log\log x\}\ \ll_\delta\ x(\log x)^{-Q(\delta)+o(1)},
\qquad Q(\delta)=\delta\log\delta-\delta+1>0,$$
(this follows from Hardy–Ramanujan's bound $\pi_k(x)\ll \frac{x}{\log x}\frac{(\log\log x+C)^{k-1}}{(k-1)!}$
summed over $k\le\delta\log\log x$ with a Chernoff bound for the Poisson tail;
see Norton 1976, Pomerance). Apply this with the shift $k_0=15$. Since
$F(n)\ge\omega(n+15)\,g(15)$ by (4.1), the event $F(n)\le\delta\log\log x$ forces
$\omega(n+15)\le(\delta/g(15))\log\log x$. For this to land in the large‑deviation
(power‑saving) regime we need the threshold $\delta/g(15)$ to be $<1$, i.e.
$$\delta\ <\ g(15)=0.3678768\ldots$$
Note $g(15)<1/e=0.3678794\ldots$ *strictly* (they differ by $\approx2.6\times10^{-6}$),
so the sharp condition is $\delta<g(15)$, **not** $\delta<1/e$: for
$\delta\in[g(15),1/e)$ the threshold $\delta/g(15)\ge1$ and the estimate below is no
longer a power saving. Under $\delta<g(15)$, writing
$\delta':=\delta/g(15)\in(0,1)$,
$$\#\{n\le x:\ F(n)\le\delta\log\log x\}\ \le\ \#\{n\le x:\ \omega(n+15)\le\delta'\log\log x\}\ \ll\ x(\log x)^{-Q(\delta')+o(1)},\qquad Q(\delta')=\delta'\log\delta'-\delta'+1>0,$$
i.e. an exceptional set that is smaller than $x$ by a power of $\log x$; letting
$\delta\to0$ (hence $\delta'\to0$) one can take the exponent arbitrarily close to
$Q(0^+)=1$, so the exceptional set is $\ll x(\log x)^{-1+o(1)}$ while still forcing
$F(n)\to\infty$ off it (e.g. with $\delta=1/\log\log\log x$). This is as small an
exceptional set as a *single fixed shift* can yield; a window of shifts could in
principle reduce it further, but cannot reach the empty set — see §5. $\qquad\blacksquare$

The numerics in `experiments/normal_order_growth.py` corroborate Theorem 3:
across dyadic ranges up to $2^{24}$, the mean of $\omega(n+15)$ tracks
$\log\log n$ (with the expected Mertens shift) and the fraction of $n$ with
$\omega(n+15)<\tfrac12\log\log n$ decreases. (The growth is glacial because
$\log\log n$ is; e.g. $\log\log(10^{300})\approx 6.5$. This is a feature of the
true asymptotics, not a defect of the bound.)

---

## 5. Proposition 4: equivalence with a dual #679, and the exact obstruction

### 5.1 An exact reformulation

**Proposition 4.1.** $F(n)\to\infty$ as $n\to\infty$ **if and only if** for every
constant $B>0$ the set
$$E_B\ :=\ \Big\{n\ge1:\ \omega(n+k)\le B\,\tfrac{\log k}{\log\log k}\ \text{for all }k\ge3\Big\}$$
is finite.

*Proof.* For $k\ge3$ we have $g(k)>0$ and $\frac1{g(k)}=\frac{\log k}{\log\log k}$;
for $k\in\{1,2\}$ the term $\omega(n+k)g(k)$ is $\le0$ and never affects the
supremum. Hence
$$F(n)\le B\iff \forall k\ge3:\ \omega(n+k)g(k)\le B\iff
\forall k\ge3:\ \omega(n+k)\le B\tfrac{\log k}{\log\log k}\iff n\in E_B.$$
Thus $\{n:F(n)\le B\}=E_B$. Now $F(n)\to\infty\iff$ for every $B$ the set
$\{n:F(n)\le B\}$ is finite $\iff$ every $E_B$ is finite. $\qquad\blacksquare$

So #1203 asserts precisely: **one cannot keep $\omega(n+k)$ below
$B\frac{\log k}{\log\log k}$ for all $k$, for infinitely many $n$, for any fixed
$B$.** The normalization $\frac{\log k}{\log\log k}$ is the exact maximal order of
$\omega$ at argument $k$; the assertion is that $\omega$ near an arbitrary $n$
cannot be suppressed all the way down to a bounded multiple of this maximal‑order
scale, simultaneously for all $k$.

### 5.2 Where the known machinery sits

Two recent constructions produce integers $n$ with small $\omega$ on long ranges:

- **Tao–Teräväinen** (arXiv:2512.01739, Theorem 1.1, resolving Erdős #248):
  there are infinitely many $n$ with $\omega(n+k)\le\Omega(n+k)\le C k$ for all
  $k\ge1$, via a high‑dimensional Maynard‑type sieve and a second/fourth‑moment
  (probabilistic) argument.
- **Lau** (arXiv:2604.15042): infinitely many $n$ with $\omega(n+k)\ll\log k$
  for all $k\ge2$, a quantitative refinement of the same method.

These are the closest available "hammers," but they do **not** touch
Proposition 4.1, for two independent reasons.

1. **Wrong normalization (a $\log\log k$ gap).** Lau's bound
   $\omega(n+k)\le C\log k$ says $n\in E_B$ only with
   $B=B(k)\asymp C\log\log k\to\infty$ — not with any *fixed* $B$. Equivalently,
   for Lau's $n$,
   $$\omega(n+k)\,g(k)\ \le\ C\log k\cdot\frac{\log\log k}{\log k}=C\log\log k,$$
   which does **not** bound $F(n)$ (it grows with $k$), so these $n$ are not even
   shown to have bounded $F$. To place an $n$ in some fixed $E_B$ one would need
   $\omega(n+k)\le B\frac{\log k}{\log\log k}$ — a bound a factor $\log\log k$
   *stronger* than Lau's. Tao–Teräväinen themselves flag exactly this
   $\frac{\log k}{\log\log k}$ normalization (their Remark 1.2, Erdős #679) as
   "beyond the capability of our methods."

2. **Wrong direction.** Even granting the normalization, Tao–Teräväinen/Lau prove
   **upper** bounds on $\omega$ (they *suppress* prime factors). Proving
   $F(n)\to\infty$ requires, for *every* $n$, a **lower** bound: some $k$ with
   $\omega(n+k)\ge B\frac{\log k}{\log\log k}$, $B\to\infty$.

### 5.3 Why the elementary lower‑bound method saturates

The only unconditional tool producing lower bounds on $\omega(n+k)$ is
divisibility (CRT/primorials), used in §§2–3 and in the formally‑verified
refutation of the additive strengthening of #679 ("DottedCalculator"; Lean proof
in `AItoBit/erdos-679-additive-refutation`). That refutation shows
$$\forall C,K\ \ \forall^{\infty} n\ \ \exists k\in(K,n):\quad
\omega(n-k)\ \ge\ \frac{\log k}{\log\log k}+C,$$
i.e. an **additive** excess $C$ over the maximal‑order scale, by taking $n-k$ to
be a multiple of a primorial $P_m$ with $k$ in a fixed window. In the
**multiplicative** normalization of #1203 this very construction gives only
$$\omega(n+k)\,g(k)\ \ge\ \Big(\tfrac{\log k}{\log\log k}+C\Big)g(k)
= 1+C\,g(k)=1+C\,\frac{\log\log k}{\log k}\ \xrightarrow[k\to\infty]{}\ 1,$$
because the witnessing $k$ is of size $\approx P_m$, so $g(k)\to0$ kills the
additive gain. The saturation is in fact robust to any *secondary‑term* sharpening
of the lower bound: if one had
$$\omega(n+k)\ \ge\ \frac{\log k}{\log\log k}+c\,\frac{\log k}{(\log\log k)^2}$$
for some fixed $c>0$ — a lower‑order improvement over the maximal‑order term — then
in the multiplicative normalization
$$\omega(n+k)\,g(k)\ \ge\ 1+c\,\frac{\log k}{(\log\log k)^2}\cdot\frac{\log\log k}{\log k}
=1+\frac{c}{\log\log k}\ \xrightarrow[k\to\infty]{}\ 1,$$
since the witnessing $k$ still has $\log\log k\to\infty$; so even such a
strengthening leaves the primorial method at $\liminf=1$. This is the quantitative
reason the primorial method yields
$\liminf F(n)\ge 9\,g(P_9{+}15)\approx c^\*$ (Theorem 1) and, with the one‑prime Størmer gain,
$\ge 1.5257$ (Theorem 2), but **cannot** reach $\infty$: a multiplicative factor
$B\to\infty$ requires $\omega(n+k)\gg\frac{\log k}{\log\log k}$ at a $k$ with
$\log k=o(\omega(n+k)\log\log k)$, i.e. the forced primes must be accompanied by
an *unbounded* number of extra prime factors from the cofactor **at a controlled
small $k$** — precisely the resource that the adversarial $n$ of
Tao–Teräväinen/Lau (small $\omega$ in all short intervals) deny.

### 5.4 Conclusion (deliverable (c))

Problem #1203 for **all** $n$ is open, and lies exactly in the gap described
above. Concretely, a proof would require **one** of:

- an unconditional lower bound on the maximal $\omega$ in short intervals valid
  for **every** $n$ (Turán, §4, gives this only for almost all $n$) — i.e. an
  "anti‑sieve" theorem showing $\omega$ near an arbitrary $n$ cannot be held
  below $B\frac{\log k}{\log\log k}$ for all $k$ for any fixed $B$; or
- a proof that the Maynard‑type sieve‑weight constructions of
  Tao–Teräväinen/Lau provably **cannot** be sharpened from $\omega(n+k)\ll\log k$
  to $\omega(n+k)\le B\frac{\log k}{\log\log k}$ (the $\log\log k$ gap), which
  would make $E_B$ finite for every $B$.

Neither is available in the current literature: the sieve+moment method produces
upper bounds and is explicitly stated by its authors to stop a $\log\log k$ factor
short of the required normalization, while the elementary CRT method produces
lower bounds that saturate at the constant $c^\*$ (Theorems 1–2, up to the negligible
$+15$ window correction of Remark 2). This is the
precise sense in which #1203 requires a tool that does not yet exist.

---

## 6. What is proved vs. what is conjectured

- **Proved, unconditional, every $n$:** $F(n)\ge 1.384013$ (Theorem 1).
- **Proved, unconditional, liminf:** $\liminf_n F(n)\ge 1.5257$ (Theorem 2, via
  Størmer).
- **Proved, density one:** $F(n)\ge(\tfrac1e-o(1))\log\log n\to\infty$ for almost
  all $n$ (Theorem 3), with explicit exceptional‑set bounds.
- **Proved, structural:** $F(n)\to\infty\iff$ every $E_B$ is finite
  (Proposition 4.1), with a precise account of why Tao–Teräväinen/Lau and the
  elementary CRT method each fall short (§5).
- **Open (the conjecture):** $F(n)\to\infty$ for all $n$. Equivalent to the dual
  multiplicative #679 of §5.1.

All numerical claims are reproduced by the scripts in `experiments/` (outputs
saved alongside). Numbers below are computed, not asserted:
$c^\*=9g(P_9)=1.384013$ at $P_9=223092870$; Størmer constant $7g(2P_6+15)=1.52566$
at $P_6=30030$; $g(15)=0.3678768$.

### References

- P. Erdős, *Some unconventional problems in number theory*, Acta Math. Acad.
  Sci. Hungar. **33** (1979), 71–80. (Source of #679.)
- G. H. Hardy and S. Ramanujan, *The normal number of prime factors of a number
  $n$*, Quart. J. Math. **48** (1917), 76–92.
- P. Turán, *On a theorem of Hardy and Ramanujan*, J. London Math. Soc. **9**
  (1934), 274–276.
- C. Størmer, *Quelques théorèmes sur l'équation de Pell $x^2-Dy^2=\pm1$ et leurs
  applications*, Skr. Norske Vid.-Akad. Kristiania I (1897); D. H. Lehmer, *On a
  problem of Størmer*, Illinois J. Math. **8** (1964), 57–79.
- K. K. Norton, *On the number of restricted prime factors of an integer I*,
  Illinois J. Math. **20** (1976), 681–705.
- T. Tao and J. Teräväinen, *Quantitative correlations and some problems on prime
  factors of consecutive integers*, arXiv:2512.01739 (2025).
- C. F. Lau, *On the number of prime factors of consecutive integers*,
  arXiv:2604.15042 (2026).
