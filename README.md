# Erdős Problem #1203 — resultado parcial

Resultado parcial, auditado adversarialmente, sobre el [problema abierto #1203 de Erdős](https://erdosproblems.com/1203) ([Er80, p.107]):

> Sea ω(n) el número de divisores primos distintos de n. Sea F(n) = sup<sub>k≥2</sub> ω(n+k)·loglog(k)/log(k). Demostrar que F(n) → ∞ cuando n → ∞.

Se sabe que F(n) ≥ 1−o(1) (acotación trivial). Este trabajo no resuelve la conjetura general, pero prueba:

1. **F(n) ≥ 1.384013 para TODO n** (incondicional, vía ventana-de-múltiplo con M = P₉ = 223092870, el 9º primorial).
2. **liminf F(n) ≥ 1.525663** (vía el teorema de Størmer, 1897).
3. **F(n) → ∞ para casi todo n** (densidad 1), vía el teorema de Turán/Hardy–Ramanujan sobre el orden normal de ω.
4. Una caracterización exacta de por qué el método elemental (CRT/primoriales) satura en una constante y no puede dar F(n)→∞ para todo n, y de por qué la maquinaria reciente de Tao–Teräväinen (arXiv:2512.01739) y Lau (arXiv:2604.15042) tampoco cierra la brecha (normalización y dirección opuestas).

La demostración completa está en [`proof/proof.md`](proof/proof.md). El estado de la investigación, los criterios de selección del problema y el registro de intentos descartados están en [`RESEARCH.md`](RESEARCH.md). Los cálculos numéricos citados son reproducibles con los scripts en [`experiments/`](experiments/) (Python 3, `sympy`+`numpy`; ver salidas `.out` junto a cada script).

## Transparencia sobre el uso de IA

Este resultado se produjo con agentes de IA bajo supervisión humana, de la siguiente forma:

- **Investigación matemática, redacción de la prueba y cálculos:** Claude Code (`claude-opus-5-6`/`claude-opus-4-8`, esfuerzo alto), orquestado de forma autónoma a partir de un encargo (`brief_1203.md`) sobre el enunciado exacto tomado de erdosproblems.com.
- **Revisión adversarial independiente (ronda 1, dos subagentes en paralelo, sin conocer el veredicto del orquestador):**
  - Un subagente (Claude Sonnet 5) revisó la lógica completa del documento, los cuantificadores del teorema de Størmer, la equivalencia de la Proposición 4.1 y verificó externamente (vía web) todas las citas (erdosproblems.com, arXiv, el repo Lean `formal-conjectures`).
  - Otro subagente (Claude Sonnet 5), de forma independiente del anterior y escribiendo su propio código desde cero, re-verificó numéricamente todas las constantes y ejecutó una búsqueda adversarial por fuerza bruta (barrido exhaustivo de ~2×10⁷ enteros) intentando refutar la optimalidad del primorial P₉; no encontró ningún contraejemplo y produjo además una prueba elemental adicional de esa optimalidad.
- **Correcciones:** ambas revisiones no encontraron errores que invalidasen los teoremas, pero sí 6 huecos de rigor genuinos (manejo de k=1 en la definición de F(n), una fórmula con un desfase de +15 omitido, un paso de Cauchy–Schwarz no desarrollado, una cota con un error de ~10⁻⁶, dos casos base sin calcular explícitamente, y una cita no verificable que se retiró por precaución en vez de mantenerse). Claude Code aplicó las 6 correcciones.
- **Revisión adversarial independiente (ronda 2, dos subagentes en paralelo, sin conocer el veredicto del orquestador ni el de la ronda 1), tras la corrección anterior:**
  - Un subagente (Claude Sonnet 5) repitió desde cero la revisión lógico-textual punto por punto (convención de k pequeño vs. la formalización Lean, Lema 2.1, Lema 2.2, teorema de Størmer, Cauchy–Schwarz, Proposición 4.1) y re-verificó externamente, palabra por palabra contra el HTML real del paper, la cita del *Remark 1.2* de Tao–Teräväinen sobre Erdős #679.
  - Otro subagente (Claude Sonnet 5), escribiendo de nuevo todo su código desde cero sin reutilizar `experiments/`, repitió la verificación numérica de las constantes y una búsqueda exhaustiva de contraejemplos (criba sobre 6×10⁷ enteros y enumeración completa de los 2²⁴ subconjuntos de los primeros 24 primos) a la optimalidad de P₉, y calculó F(n) exactamente por factorización para comprobar la cota del Teorema 1.
  - Resultado de la ronda 2 (artefactos reproducibles en [`subagent_reviews/`](subagent_reviews/)): sin errores aritméticos ni lógicos; sí detectó un hueco real de precisión en el enunciado del Teorema 1, que etiquetaba como "c\* = 9·g(P₉) = 1.384013" un valor que la demostración en realidad no alcanza (la prueba sólo da 9·g(P₉+15), una constante distinta y ligeramente menor, que difiere de c\* en ≈3.2×10⁻⁹; ambas redondean igual a simple vista). Se corrigió en `proof/proof.md` (Teorema 1 y Remark 2), distinguiendo explícitamente ambas constantes y retirando la afirmación no probada. También se corrigió una errata numérica en este README (liminf de Størmer: 1.525683 → 1.525663).
- **Revisión adversarial independiente (ronda 3, dos subagentes en paralelo, sin conocer el veredicto del orquestador ni el de las rondas 1–2), tras la corrección anterior:**
  - Un subagente (Claude Sonnet 5) repitió desde cero la revisión lógico-textual completa de los 10 puntos críticos del documento (convención de k, Lema 1.1, Lema 2.1/2.2, Teoremas 1–3, Proposición 4.1, citas externas) contra las fuentes primarias reales (erdosproblems.com, erdosproblemaday.com, el repo Lean `formal-conjectures`, el HTML real de arXiv:2512.01739v2 y el abstract de arXiv:2604.15042).
  - Otro subagente (Claude Sonnet 5), escribiendo de nuevo todo su código desde cero, ejecutó una criba sobre 3×10⁸ enteros, una enumeración exhaustiva de los 2²⁷−1 subconjuntos de los primeros 27 primos, y una verificación por factorización exacta en 115 muestras de n (hasta 10¹⁵), buscando contraejemplos a cada afirmación numérica.
  - Resultado de la ronda 3 (artefactos en [`subagent_reviews/round3_lemma22_tail/`](subagent_reviews/round3_lemma22_tail/)): **cero contraejemplos** en ambas búsquedas independientes; sí se detectó, de forma coincidente e independiente por ambos subagentes, un hueco de rigor genuino: el Lema 2.2 (y, de forma análoga, el Teorema 2) afirmaba con "∎" que el máximo de `r·g(P_r)` sobre *todo* r≥1 era exactamente 9·g(P₉), cuando el documento solo lo verificaba numéricamente para r finito, sin una cota analítica de cola. Se corrigió reformulando ambos enunciados para no reclamar más de lo probado (afirmación restringida al rango comprobado, extendido ahora a r/j ≤ 155.805 con dos scripts nuevos), añadiendo una nota de rigor explícita, y dejando constancia de que los Teoremas 1 y 2 nunca dependieron de esa optimalidad global para ser válidos.
- **Verificación humana:** ninguna. El autor encargó el trabajo y autorizó su publicación, pero no ha revisado la demostración, las fuentes ni las revisiones de los agentes.

Ningún paso de la cadena de revisión conoció el veredicto de un paso anterior antes de completar su propio análisis.

## Trabajo relacionado

Al cierre de este trabajo existe ya un envío independiente sobre el mismo problema en erdosproblemaday.com (Eduardo Villalobos Requena, 2026-12-21), que prueba —con otro método, verificado en Lean/CI— $F(n)\ge 1$ incondicional, divergencia en densidad uno, y una reducción condicional a una hipótesis de intervalo corto. No hay solapamiento problemático: esos resultados son estrictamente más débiles en la cota incondicional ($F(n)\ge 1$ frente a $F(n)\ge 1.384$ aquí) y no incluyen ni el refinamiento de Størmer ($\ge 1.5257$) ni el análisis explícito de por qué Tao–Teräväinen/Lau no cierran la brecha — se mencionan aquí por transparencia y prioridad, no porque afecten la validez de ninguno de los dos trabajos.

## Autor

Rafael Antonio Roa Hernández (rafaroah@me.com)
