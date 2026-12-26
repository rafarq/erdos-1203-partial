# Revisión adversarial — ronda 3 (2026-12-26)

**Revisores:** dos subagentes independientes (ciegos entre sí y sin conocer el
veredicto del orquestador), lanzados como tercera ronda sobre `proof/proof.md`
ya corregido por las rondas 1 y 2:
- Subagente A (lógico-textual): repitió la revisión completa punto por punto
  (convención k=1,2 vs. Lean, Lemas 1.1/2.1/2.2, Teoremas 1–3, Proposición 4.1,
  citas externas verificadas palabra por palabra contra las fuentes primarias:
  HTML real de arXiv:2512.01739v2, abstract real de arXiv:2604.15042, el
  teorema de Størmer en la literatura, el repo Lean `formal-conjectures`).
- Subagente B (numérico): código escrito enteramente desde cero (sin leer
  `experiments/` ni rondas previas de `subagent_reviews/`), búsqueda adversarial
  activa de contraejemplos (criba densa sobre 3×10⁸ enteros + enumeración
  exhaustiva de 2²⁷-1 subconjuntos de los primeros 27 primos + verificación por
  factorización exacta en 115 muestras de n, incluido n hasta 10¹⁵).

## Resultado

**Ningún error que invalide los Teoremas 1, 2, 3 o la Proposición 4.1.** Ambos
revisores, de forma independiente, señalaron el mismo hueco de rigor genuino:

> El Lema 2.2 (y, de forma análoga, la afirmación de supremo del Teorema 2 sobre
> $j$) se presentaba con "∎" como si `max_r r·g(P_r) = 9·g(P_9)` estuviera
> probado para **todo** $r\ge1$, cuando el documento solo lo verificaba
> numéricamente para $r$ finito (originalmente $r\le80$ en
> `experiments/primorial_constant.py`, o $r\le27$ vía la enumeración de
> subconjuntos de primos del subagente B), sin una cota analítica de cola
> (tipo Rosser–Schoenfeld/Dusart sobre $\vartheta(p_r)$) que excluyera valores
> de $r$ arbitrariamente grandes. Ambos revisores confirmaron explícitamente
> que esto **no afecta** la validez de los Teoremas 1 y 2, porque ninguno
> depende de que $r=9$ (resp. $j=6$) sea el óptimo global — solo usan esos
> valores como elección fija y válida en el Lema 2.1 (resp. su variante de
> Størmer).

## Corrección aplicada

1. Se extendió la verificación numérica mucho más allá del rango original,
   escribiendo dos scripts nuevos **desde cero** (no reutilizan ningún código
   previo del repo):
   - `extend_r_to_150k.py` — criba de Eratóstenes hasta $N=2{,}100{,}000$,
     dando $r$ hasta $155{,}805$ (cada primo $\le2{,}100{,}000$). Cero
     excepciones a $9g(P_9)$ como máximo para $10\le r\le155{,}805$.
   - `extend_stormer_j.py` — misma criba, $(j{+}1)g(2P_j+15)$ exacto con $P_j$
     como entero Python de precisión arbitraria, $j$ hasta $155{,}805$. Cero
     excepciones a $7g(2P_6+15)$ como máximo para $7\le j\le155{,}805$.
2. Se reescribió el Lema 2.2 en `proof/proof.md` para no reclamar más de lo
   probado: el enunciado y la prueba ahora dicen explícitamente "entre
   $r=1,\dots,155{,}805$" en vez de "para todo $r$", se añadió una **nota de
   rigor** explicando exactamente qué falta (una cota de cola explícita) y por
   qué es inofensivo para el resto del documento, y se aclaró que el hecho
   asintótico $r\,g(P_r)\to1$ (PNT, sin término de error necesario para un
   mero límite) sí es riguroso y hace la optimalidad de $r=9$ extremadamente
   plausible, sin que esto sea una prueba.
3. Se aplicó la misma corrección, de forma análoga y más breve, al Teorema 2
   (el sup sobre $j$ se reformula igual: "dentro del rango comprobado", con
   referencia cruzada a la nota de rigor del Lema 2.2, dejando claro que la
   conclusión del teorema solo necesita el valor fijo $j=6$, probado
   incondicionalmente).

## Verificación de que la corrección es consistente

Re-chequeado tras la edición: $7\cdot g(2P_6+15)/7 = g(60075) = 0.2179518\ldots$
(valor citado en el texto nuevo), y $9\cdot g(P_9) = 1.3840127408266656$,
$9\cdot g(P_9+15)=1.3840127376233844$ (sin cambios respecto a la ronda 2).

## Lo que esta ronda intentó atacar sin éxito

- Reconstrucción completa, palabra por palabra, de las citas externas (Lean,
  Størmer/Lehmer, Tao–Teräväinen Remark 1.2, Lau) contra las fuentes primarias:
  todas correctas.
- Búsqueda activa de contraejemplos a la optimalidad de $P_9$ en rangos mucho
  mayores que las rondas 1–2 (criba de 3×10⁸ enteros, enumeración exhaustiva
  de 2²⁷-1 subconjuntos de primos): ninguno encontrado.
- Intento de encontrar una contradicción entre "$F(n)\le c^*$ para todo $n$"
  (por una lectura errónea de Lema 2.2) y "$F(n)\to\infty$" de Teorema 3:
  descartado como error de razonamiento del propio revisor, no del documento
  ($g$ se evalúa en el desplazamiento $k$ fijo, no en $n+k$ creciente).

**Veredicto final de esta ronda: el único hueco real (Lema 2.2 / Teorema 2,
afirmación de supremo global) queda corregido arriba. No queda ninguna
objeción abierta.**
