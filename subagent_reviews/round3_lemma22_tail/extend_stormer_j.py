#!/usr/bin/env python3
"""
Ronda adversarial #3 (2026-12-26) -- extiende la comprobacion numerica de la
Teorema 2 (refinamiento de Stormer) en proof.md, que originalmente solo
chequeaba j=1..40 en experiments/constants_and_stormer.py. Calcula
(j+1)*g(2*P_j+15) exactamente para todo j hasta el limite de una criba de
Eratostenes de N=2,100,000 primos (j hasta 155,805) y busca activamente
cualquier j>6 que supere 7*g(2*P_6+15)=1.5256625699267747.

Resultado (ver extend_stormer_j.out): maximo global en j=6 confirmado;
CERO violaciones para 7 <= j <= 155805.

Nota: P_j se mantiene como entero Python de precision arbitraria (crece hasta
~900,000 digitos decimales para j~155,805); esto es mas lento que trabajar
solo con log P_j, pero evita cualquier duda sobre redondeo en el argumento
2*P_j+15 de g().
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


def g(k):
    return math.log(math.log(k)) / math.log(k)


best_j, best_val = None, -1.0
violations = []
rows_sample = []
Pj = 1
for j, p in enumerate(primes, start=1):
    Pj *= p
    arg = 2 * Pj + 15
    val = (j + 1) * g(arg)
    if j <= 10 or j % 20000 == 0 or j == len(primes):
        rows_sample.append((j, p, val))
    if val > best_val:
        best_val = val
        best_j = j
    if j > 6 and val > 1.5256625699267747:
        violations.append((j, p, val))

print('best j =', best_j, 'best val =', best_val)
print('violations (j>6 exceeding 7*g(2P6+15)):', len(violations))
print()
for row in rows_sample:
    print(row)
