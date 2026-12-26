# Encargo: Erdős Problem #1203

Eres un matemático investigador trabajando en un problema abierto real de Paul Erdős. Lee primero
`RESEARCH.md` en este directorio: contiene el enunciado exacto, el contexto, un intento fallido ya
descartado (primorial ingenuo) y el plan de ataque. NO repitas ese intento fallido.

## Objetivo

Enunciado exacto (https://www.erdosproblems.com/1203):

> Si ω(n) cuenta el número de divisores primos distintos de n, sea F(n) = max_{k≥1} ω(n+k)·(log log k)/(log k).
> Demostrar que F(n) → ∞ cuando n → ∞.

Se sabe que F(n) ≥ 1-o(1) (fácil). El objetivo es mejorar esto: idealmente probar F(n)→∞ sin
condiciones, pero un resultado parcial riguroso y correcto (p. ej. una cota explícita más fuerte que
1-o(1), o una familia infinita de n con F(n)→∞ a lo largo de esa familia, o la identificación precisa
y argumentada de por qué el problema requiere maquinaria aún no disponible) es un entregable válido
SI es correcto y está escrito de forma auditable.

## Método exigido

1. Combina teoría y experimentación. Todo cálculo numérico debe correr de verdad (usa el venv en
   `.venv/` — ya tiene sympy y numpy instalados; actívalo con `source .venv/bin/activate`).
2. Distingue SIEMPRE evidencia numérica (comportamiento de F(n) para n finito) de demostración
   (afirmación válida para todo n suficientemente grande). Nunca mezcles ambas sin decirlo
   explícitamente.
3. Si una vía se estanca, identifica POR QUÉ (el obstáculo matemático preciso, no "es difícil") y
   cambia de estrategia. Documenta cada vía fallida en RESEARCH.md con la razón concreta del fallo.
4. Lee los dos papers relacionados citados en RESEARCH.md (Tao–Teräväinen arXiv:2512.01739, Lau
   arXiv:2604.15042) — usa WebFetch/WebSearch si los tienes disponibles, o bash+curl si hay red.
   Son sobre la dirección opuesta (ω pequeño en intervalos); el objetivo es entender su maquinaria
   de criba/CRT explícita y ver si se puede dualizar o adaptar para la dirección "ω grande cerca de
   cualquier n" que este problema necesita.
5. No inventes nada. Si citas un resultado clásico (Erdős–Rankin, Hildebrand–Tenenbaum, Maier,
   Matomäki, Ford, etc.), verifica que existe y que dice lo que afirmas que dice antes de apoyarte en
   él — busca la referencia real.
6. Sé exigente contigo mismo: antes de declarar un paso correcto, intenta refutarlo tú mismo con un
   contraejemplo o un caso límite.

## Qué escribir (y cuándo)

- Actualiza `RESEARCH.md` de forma continua (cada vez que cierres o descartes una vía), no solo al
  final. Incluye: estado actual, intentos fallidos con la razón precisa, siguiente paso concreto.
- Escribe la demostración (completa o parcial) en `proof/proof.md` (markdown con LaTeX inline vía
  `$...$`/`$$...$$`), con cada paso justificado y auditable por un matemático externo que no confíe
  en tu palabra.
- Todo experimento numérico va en `experiments/` como script Python ejecutable y reproducible
  (nombra los ficheros de forma descriptiva, p.ej. `experiments/compute_F_up_to_1e6.py`), con sus
  resultados (tablas/ficheros de salida) guardados junto al script, no solo descritos en prosa.
- Haz commits de git frecuentes y descriptivos (`git add -A && git commit -m "..."`) cada vez que
  cierres una unidad de trabajo (un lema probado, un experimento corrido, una vía descartada).

## Cuándo parar

Para cuando tengas:
(a) una demostración completa de F(n)→∞ que creas correcta y completamente escrita, o
(b) un resultado parcial riguroso que mejore de forma demostrable la cota trivial F(n)≥1-o(1)
    (con demostración completa de ESE resultado parcial), o
(c) la conclusión argumentada (no solo "no se me ocurre nada") de que el problema requiere una
    herramienta específica que no existe todavía, explicando exactamente cuál y por qué la
    maquinaria de Tao–Teräväinen/Lau no basta.

En cualquiera de los tres casos, dilo explícitamente al final de tu respuesta y deja RESEARCH.md con
ese veredicto en la primera línea de la sección "Estado".

No necesitas pedir revisión adversarial tú mismo ni publicar nada — eso lo hace el orquestador
después de leer tu trabajo. Tu única tarea es la investigación matemática y dejar todo documentado y
reproducible en disco.
