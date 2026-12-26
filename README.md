# Erdős Problem #1203 — resultado parcial

Resultado parcial, auditado adversarialmente, sobre el [problema abierto #1203 de Erdős](https://erdosproblems.com/1203) ([Er80, p.107]):

> Sea ω(n) el número de divisores primos distintos de n. Sea F(n) = sup<sub>k≥2</sub> ω(n+k)·loglog(k)/log(k). Demostrar que F(n) → ∞ cuando n → ∞.

Se sabe que F(n) ≥ 1−o(1) (acotación trivial). Este trabajo no resuelve la conjetura general, pero prueba:

1. **F(n) ≥ 1.384013 para TODO n** (incondicional, vía ventana-de-múltiplo con M = P₉ = 223092870, el 9º primorial).
2. **liminf F(n) ≥ 1.525683** (vía el teorema de Størmer, 1897).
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
- **Revisión de consistencia final (ronda 2, un tercer subagente independiente):** confirmó que las 6 correcciones no introdujeron errores nuevos ni inconsistencias, y volvió a ejecutar los scripts numéricos de forma independiente.
- **Verificación humana:** Rafael Antonio Roa Hernández revisó el proceso, las fuentes citadas y el veredicto final antes de la publicación y el envío.

Ningún paso de la cadena de revisión conoció el veredicto de un paso anterior antes de completar su propio análisis.

## Autor

Rafael Antonio Roa Hernández (rafaroah@me.com)
