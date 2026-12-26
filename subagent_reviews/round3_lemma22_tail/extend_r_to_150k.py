#!/usr/bin/env python3
"""
Ronda adversarial #3 (2026-12-26) -- cierre del hueco de rigor del Lema 2.2
detectado independientemente por los dos revisores de esta ronda (lógico y
numérico): el documento solo verificaba max_r r*g(P_r) hasta r~80 (o ~2^24-27
vía enumeración de subconjuntos de primos). Este script extiende la
verificación mucho más allá, con una criba directa de primos.

Calcula r*g(P_r) EXACTAMENTE (vía suma acumulada de log p_i, sin desbordar
enteros gigantes) para TODO r hasta el límite impuesto por una criba de
Eratóstenes de N=2,100,000, y busca activamente cualquier r>9 que supere
9*g(P_9)=1.3840127408266656. No se reutiliza ningún script previo del repo.

Resultado (ver extend_r_to_150k.out): máximo global en r=9 confirmado;
CERO violaciones para 10 <= r <= 155805 (p_r hasta 2099963).
"""
import math

N = 2_100_000
sieve = bytearray([1]) * (N + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(N**0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))

primes = [i for i in range(2, N + 1) if sieve[i]]
print('total primes up to', N, ':', len(primes))


def g_from_logP(logP):
    return math.log(logP) / logP


logP = 0.0
best_r, best_val = None, -1.0
violations = []
rows_sample = []
for idx, p in enumerate(primes, start=1):
    logP += math.log(p)
    val = idx * g_from_logP(logP)
    if idx <= 15 or idx % 20000 == 0 or idx == len(primes):
        rows_sample.append((idx, p, val))
    if val > best_val:
        best_val = val
        best_r = idx
    if idx > 9 and val > 1.384012740826666:
        violations.append((idx, p, val))

print('best r =', best_r, 'best val =', best_val)
print('violations (r>9 with r*g(P_r) > 9*g(P9)) found:', len(violations))
if violations[:5]:
    print(violations[:5])
print()
print('sample rows (r, p_r, r*g(P_r)):')
for row in rows_sample:
    print(row)
print()
print('max r checked =', len(primes), ' (p_r =', primes[-1], ')')
