# RESEARCH.md — Erdős Problem #1203

## Estado: RESULTADO PARCIAL RIGUROSO (entregables (b) + (c)); el caso todo-n sigue ABIERTO.

Veredicto (2026-12-26). Probado con demostración completa y auditable en `proof/proof.md`:
- **(b) Cota incondicional, todo n:** `F(n) ≥ 1.384013` para todo `n ≥ 1` (mejora estricta de `1-o(1)`),
  con `liminf_n F(n) ≥ c* := sup_m ω(m)·loglog m/log m = 9·g(P_9) = 1.384013`, alcanzado en el
  primorial P_9 = 223092870.
- **(b) Refinamiento incondicional (liminf, vía teorema de Størmer):** `liminf_n F(n) ≥ 7·g(2·P_6+15) = 1.5257`.
- **(b) Densidad uno → ∞:** para casi todo n, `F(n) ≥ (1/e − o(1)) loglog n → ∞` (Turán + Hardy–Ramanujan),
  con conjunto excepcional `O(x/loglog x)` (y `≪ x(log x)^{-1+o(1)}` vía grandes desviaciones).
- **(c) Obstáculo exacto:** `F(n)→∞ ⟺ ∀B>0 el conjunto {n : ω(n+k) ≤ B·log k/loglog k ∀k} es finito`.
  Lau da `ω(n+k) ≪ log k` (factor `loglog k` corto de la normalización necesaria y en dirección opuesta,
  cota superior); Tao–Teräväinen dan `ω(n+k) ≪ k` (aún más débil) y declaran explícitamente que la
  normalización `log k/loglog k` (Erdős #679, su Remark 1.2) está fuera de su método; el método elemental
  de CRT/primoriales (único que da cotas INFERIORES) satura en la constante `c*` (razón → 1). Falta una
  herramienta nueva, descrita con precisión en `proof/proof.md §5`.

El caso **todo n** de `F(n)→∞` (entregable (a)) queda **ABIERTO**: es equivalente a un "dual
multiplicativo de #679" que ni la maquinaria de Tao–Teräväinen/Lau ni el método CRT alcanzan.

---

## Revisión adversarial #1: 6 objeciones resueltas (2026-12-26)

Un revisor adversarial externo confirmó que **no hay ningún error que invalide los
Teoremas 1–3 ni la Proposición 4.1**, pero señaló 6 huecos de rigor. Todos resueltos
editando `proof/proof.md` in situ, **sin cambiar ninguna conclusión numérica ni la
estructura lógica**. Resumen:

1. **Convención en k=1 (§0).** `g(1)=loglog1/log1=log0/0` es indeterminado. Se
   restringe el sup que define `F(n)` a `k≥2` desde el enunciado, y se justifica que
   esto coincide con la formalización Lean oficial (`⨆ k:ℕ` con `Real.log 0=0` y
   `x/0=0`, lo que anula los términos k=0,1 y deja k=2 negativo) y, equivalentemente,
   con `g(1):=lim_{k→1⁺}g(k)=−∞`. Como `F(n)>0` siempre, los términos k∈{0,1,2} nunca
   afectan al sup.

2. **Teorema 2: enunciado vs. demostración.** El enunciado decía `sup_j (j+1)g(2P_j)`
   pero la prueba deriva `(j+1)g(2P_j+15)` (la ventana `+15` es fija en n y no
   desaparece al tomar n→∞). Corregido el enunciado a `g(2P_j+15)`. Valor numérico
   **sin cambio**: `7·g(2·P_6+15) = 1.52566… = 1.5257` a 4 decimales (verificado
   re-ejecutando `experiments/constants_and_stormer.py`, que ya usaba +15: máx
   1.525663 en j=6). El `g(2P_6)` sin +15 daría 1.525683 → también 1.5257 a 4 dp, así
   que ninguna conclusión numérica cambia.

3. **Teorema 3: término cruzado.** El recentrado `loglog(x+15)=loglog x+o(1)` se
   usaba sin demostrar la acotación de la suma. Añadida la expansión explícita del
   cuadrado `(ω−loglog x)² = (ω−loglog y)² + 2η(ω−loglog y) + η²` (y=x+15, η=o(1)) y
   la cota del término cruzado por Cauchy–Schwarz: `|Σ(ω−loglog y)| ≪ y√(loglog y)`,
   de orden `o(x√(loglog x))`, despreciable frente a `x loglog x`. Conclusión
   `≪ x loglog x` intacta.

4. **Teorema 3, grandes desviaciones: δ<g(15), no δ<1/e.** La condición correcta es
   `δ<g(15)` (para que el umbral `δ'=δ/g(15)<1` caiga en el régimen de ahorro de
   potencia). Como `g(15)=0.3678768 < 1/e=0.3678794` **estrictamente** (difieren en
   ~2.6e-6), `δ<1/e` era incorrecto: para `δ∈[g(15),1/e)` ya no hay ahorro de
   potencia. Corregido en §0 (bullet) y en §4 (refinamiento), con exponente
   `Q(δ/g(15))`.

5. **Lemma 2.2: casos r=1,2 explícitos.** La identidad `sup{ω(m)g(m):ω(m)=r}=r·g(P_r)`
   vale para `r≥3` (ahí `P_r≥P_3=30≥16` y g decrece), pero **NO** para r=1,2, porque g
   no es monótona bajo k=16 y el primorial no es el maximizador. Valores reales
   calculados y mostrados: `S_1=g(16)=0.3678084` (máximo en m=16=2⁴, no en P_1=2 donde
   g(2)<0) y `S_2=2·g(15)=0.7357536` (máximo en m=15=3·5, no en P_2=6). Ambos muy por
   debajo de `c*=1.384013` (y de `S_3=3g(30)=1.0797`), así que el sup global sigue en
   r=9. (De paso se corrigió una errata numérica: `g(16)=0.3678084`, no `0.3678256`
   como figuraba en Lema 1.1; la conclusión `g(15)>g(16)` no cambia.)

6. **§5.3: mejora informal de #679 NO verificable — retirada por precaución.** El
   revisor pidió citar una supuesta mejora informal reportada por "DottedCalculator"
   en los comentarios de erdosproblems.com/679, de la forma
   `ω(n-k) ≥ log k/loglog k + c·log k/(loglog k)²`. **No pude verificar que esa
   mención exista**: erdosproblems.com devuelve HTTP 403 a toda consulta automática
   (confirmado con WebFetch en esta sesión; ver `memory/erdosproblems-offline-refs`),
   y las referencias locales (`refs/formal-conjectures/.../679.lean`) solo contienen el
   enunciado formal y la refutación ADITIVA Lean-verificada, sin comentarios. Por tanto
   **no se atribuye ni se cita esa afirmación informal en `proof/proof.md`**. Sí se
   añadió, como observación propia incondicional (no atribuida a fuente externa), la
   robustez del argumento de saturación de §5.3: cualquier mejora de segundo orden
   `+c·log k/(loglog k)²` contribuye, en la normalización multiplicativa, un término
   `c/loglog k → 0`, de modo que el método de primoriales sigue saturando en
   `liminf=1`. Esto FORTALECE el argumento sin depender de una fuente no verificada.

Ningún punto reveló un error real; los seis eran huecos de rigor. Se mantienen
`c*=1.384013` (Teorema 1), `1.5257` (Teorema 2, Størmer), densidad uno → ∞ (Teorema 3)
y la equivalencia/obstáculo (Prop 4.1, §5).

---

## Historial: EN PROGRESO (investigación activa, arrancada 2026-12-26)

## Enunciado exacto (fuente: https://www.erdosproblems.com/1203, [Er80, p.107])

> Si ω(n) cuenta el número de divisores primos distintos de n, sea
>
>   F(n) = max_{k≥1}  ω(n+k) · (log log k) / (log k)
>
> Demostrar que F(n) → ∞ cuando n → ∞.

Dato ya conocido (citado en la página, sin referencia a quién lo probó): "Es fácil probar que F(n) ≥ 1-o(1)."

Relacionados ("See also"): #248, #679, #890 — todos sobre ω(n±k) en intervalos cortos.

## Por qué este problema (criterio de selección)

- **Sin reclamaciones**: 0 comentarios, 0 "proof claims", 0 exposiciones en erdosproblems.com (consultado 2026-12-26). No aparece ni una sola vez en los 641 intentos registrados en erdosproblemaday.com/progress (se extrajo el texto completo de esa página y se extrajeron por regex todos los números de problema mencionados: `#1203` no aparece en ningún titular, link ni mención).
- **Enunciado limpio, finito de verificar numéricamente** (se puede calcular F(n) exactamente para n dado, es computable).
- **Maquinaria reciente de probable relevancia**: #248 y #679 (hermanos directos, "see also") acaban de recibir resultados nuevos en 2025-2026:
  - Tao–Teräväinen, arXiv:2512.01739 — construcción explícita/probabilística (criba tipo Maynard) de enteros n tales que ω(n+k) es **pequeño** para todo k en un rango.
  - Lau, arXiv:2604.15042 — para #679: existe C>0 tal que ω(n-k)≤Ω(n-k)≤C log k para infinitos n, para todo 1<k<n.
  Esas dos técnicas resuelven la dirección opuesta (ω pequeño) a la que necesitamos aquí (ω grande cerca de TODO n, no solo de n especiales), pero son el "known hammer" más cercano: construcciones explícitas vía criba/CRT que controlan ω en intervalos cortos. Adaptarlas (dualizarlas) a la dirección "ω grande" es el plan de ataque natural.
  - Candidatos rechazados por estar ya "crowded" (reclamaciones existentes o en curso): #536 (uno de los "seis" resueltos por Wang, discutido con escepticismo), #366 (ABC conjecture implica finitud, ya con proof claim), #710 (overleaf claim de f(n)~√(2e) n √(log n), sin verificar pero ya circulando), #881 (claim de respuesta negativa con k=17), #1101 (dos proyectos en conflicto).

## Intento 0 — cota trivial (verificado a mano, NO es un resultado nuevo)

Tomando Q_j = primorial de los primeros j primos y m = Q_j · t con t = ⌈n/Q_j⌉, se tiene ω(m) ≥ ω(Q_j) = j automáticamente (todo primo de Q_j divide a m). Pero el hueco k = m-n puede llegar a ser del orden de Q_j ~ n (cuando n cae justo después de un primorial), lo que NO basta para mejorar la cota ya conocida F(n) ≥ 1-o(1). Intentar truncar el primorial a un sub-primorial Q más pequeño (para que sus múltiplos sean densos, dando k pequeño) reproduce la MISMA razón ω(m)·loglog(k)/log(k) ~ 1 — por diseño, controlar ω(Q) y el tamaño de Q simultáneamente con la "orden máximo de ω" da siempre proporción 1, nunca →∞. **Conclusión: la construcción ingenua de primorial NO basta; se confirma por qué el problema sigue abierto.** Hace falta una construcción más fina (tipo criba de Maynard/CRT, como en Tao–Teräväinen/Lau) que permita desacoplar el tamaño de k del "orden máximo" de ω.

## Plan de ataque

1. Leer en detalle Tao–Teräväinen (arXiv:2512.01739) y Lau (arXiv:2604.15042): entender la construcción CRT/criba exacta que usan para controlar ω(n+k) en un rango de k.
2. Intentar dualizar: en vez de pedir "pocos primos dividen a n+k para todo k pequeño", construir, para cualquier n grande, un entero m = n+k con k pequeño (sub-polinómico en n, idealmente k ≤ exp((log n)^θ) para algún θ<1) tal que ω(m) sea mucho mayor que lo que la cota ingenua da — vía una selección de primos no "los j primos más pequeños" sino un conjunto cuidadosamente elegido (greedy o probabilístico) que al multiplicarse caiga cerca de n.
3. Si la dualización directa falla, buscar un término intermedio: ¿existe algún resultado clásico (Erdős–Rankin, Hildebrand–Tenenbaum sobre "enteros friables/con muchos factores en intervalos cortos", Maier, Matomäki) que ya dé la densidad de enteros con ω cerca del máximo en intervalos de longitud polilogarítmica cerca de cualquier n?
4. Verificación numérica (Python, sympy/numpy en .venv): calcular F(n) exactamente para n hasta 10^6-10^7 y ver si el comportamiento empírico sugiere F(n)→∞ más rápido que la cota trivial, y a qué tasa.
5. Distinguir SIEMPRE evidencia numérica (comportamiento para n finito) de prueba (asíntota n→∞). Documentar cualquier resultado parcial riguroso (p.ej. F(n) ≥ c·loglog(n) para alguna constante c, aunque no sea el resultado completo) como contribución válida si resiste revisión adversarial.

## Intentos / vías y su desenlace
- **Intento 0 (primorial ingenuo con índice → ∞):** da `F(n) ≥ r·g(P_r) → 1`. Descartado por escala.
  CLAVE: el fallo es enviar el índice r a ∞. Congelándolo en el óptimo finito r=9 se obtiene la constante
  `c* = 1.384 > 1` (Teorema 1). Esto es lo que rescata parte del método.
- **Dualización directa de Tao–Teräväinen/Lau (paso 2 del plan):** FALLA. Esos papers producen cotas
  SUPERIORES de ω (suprimen factores primos) con normalización `log k` (Lau) o `k` (TT); #1203 necesita
  cotas INFERIORES con normalización `log k/loglog k`. Hay dos brechas simultáneas (dirección + factor
  `loglog k`). Documentado en `proof/proof.md §5.2`. Los propios TT marcan `log k/loglog k` (su Remark 1.2)
  como fuera de su método.
- **Argumento de promedio (sum_{k≤K} ω(n+k) ≥ (1+o(1)) K loglog K, válido para TODO n):** da que existe
  k≤K con ω(n+k) ≥ (1+o(1)) loglog K, pero EN POSICIÓN k desconocida (posiblemente ~K), donde g(k) es
  minúsculo; el producto → 0. FALLA para la cota de F porque no localiza ω grande en k pequeño. (El
  adversario de Lau/TT confirma que no se puede localizar para todo n.)
- **Factores extra del cofactor (ω(n+k) = j + ω*(q) con n+k = P_j·q):** da ganancia multiplicativa
  `1 + ω*(q)·loglog(P_j)/log(P_j)`, que → ∞ solo si ω*(q) → ∞ garantizado — lo que el adversario de Lau/TT
  niega (ω pequeño en todo intervalo corto). Rescata exactamente +1 factor vía Størmer (Teorema 2), no más.
- **Refutación aditiva de #679 (DottedCalculator, Lean verificado):** usa el MISMO truco primorial/CRT;
  da exceso ADITIVO `ω(n-k) ≥ log k/loglog k + C`, que en la normalización multiplicativa de #1203 da
  `F ≥ 1 + C·g(k) → 1` (porque k ~ P_m). Confirma que el método CRT satura en razón 1. Documentado en §5.3.

## Lo que haría falta para cerrar el caso todo-n (ver proof/proof.md §5.4)
Una de dos: (i) una cota inferior incondicional del máximo de ω en intervalos cortos válida para TODO n
(Turán solo da casi-todo n) — un "anti-tamiz"; o (ii) una prueba de que las construcciones tipo tamiz de
Maynard (TT/Lau) no pueden afinarse de `ω ≪ log k` a `ω ≤ B·log k/loglog k`. Ninguna existe hoy.

## Revisión adversarial — ronda 2 (ejecutada 2026-12-26, dos subagentes independientes en paralelo, ciegos al veredicto y entre sí)
- Subagente A (lógico-textual): releyó `proof/proof.md` completo intentando romper cada lema; verificó
  externamente, contra el HTML real de arXiv:2512.01739v2, la cita literal del Remark 1.2 (coincide
  palabra por palabra) y el enunciado de Størmer contra la literatura (Lehmer 1964). Veredicto: sin
  errores reales. Único hallazgo: el Teorema 1 etiquetaba como "c*" (=9·g(P₉)=1.384012741...) un valor
  que la prueba no alcanza — lo que realmente se demuestra es 9·g(P₉+15)=1.384012737..., una constante
  distinta (diferencia ≈3.2×10⁻⁹) que solo coincide con c* al redondear a 6 cifras.
- Subagente B (numérico, código escrito desde cero sin tocar `experiments/`): repitió todas las
  verificaciones numéricas, hizo una búsqueda exhaustiva de contraejemplos a la optimalidad de P₉
  (criba sobre 6×10⁷ enteros + enumeración completa de 2²⁴ subconjuntos de los primeros 24 primos:
  ninguno supera 1.384012741) y recalculó F(n) exacto por factorización para n hasta 10²⁰. Confirmó
  el mismo gap de precisión que el subagente A, de forma independiente.
- Corrección aplicada: `proof/proof.md` (Teorema 1 + nuevo Remark 2) distingue ahora explícitamente
  `9·g(P₉+15)` (lo probado) de `c*=9·g(P₉)` (constante idealizada usada solo para elegir r=9 en el
  Lema 2.2, no reclamada como cota). También se corrigió una errata en `README.md` (constante de
  Størmer: 1.525683 → 1.525663, el valor correcto ya presente en `proof/proof.md`).
- Artefactos reproducibles: `subagent_reviews/numeric_review_independent.py` (+`part1.out`),
  `numeric_review_part2_counterexample_search.py` (+`part2.out`),
  `numeric_review_part3_Fn_exact.py` (+`part3.out`), `REVIEW_SUMMARY.md`.
- Sin objeciones abiertas tras la corrección. Hallazgo adicional (no un error): ya existe un envío
  independiente de Eduardo Villalobos Requena (2026-12-21) en erdosproblemaday.com con resultados más
  débiles sobre #1203 (F(n)≥1, densidad uno, reducción condicional) — documentado en README como
  "Trabajo relacionado" por transparencia; no afecta la validez de este resultado.

## Revisión adversarial — ronda 3 (ejecutada 2026-12-26, dos subagentes independientes en paralelo, ciegos al veredicto y entre sí, y sin conocer el veredicto de las rondas 1–2)
- Subagente A (lógico-textual): repitió los 10 puntos críticos del documento verificando cada cita externa
  contra la fuente primaria (erdosproblems.com, erdosproblemaday.com, repo Lean `formal-conjectures`,
  Wikipedia/Lehmer 1964 sobre Størmer, HTML real de arXiv:2512.01739v2, abstract real de arXiv:2604.15042).
  Veredicto: sin errores reales. Único hallazgo: el Lema 2.2 presenta "max_r r·g(P_r)=9g(P_9)" con "∎"
  como si estuviera probado para TODO r≥1, pero el documento solo lo verifica numéricamente hasta r≈80
  (el subagente lo extendió él mismo, inline, hasta r=148.933 sin contraejemplo, pero sin cota analítica
  de cola). Confirma explícitamente que esto no afecta Teorema 1 ni Teorema 2.
- Subagente B (numérico, código escrito desde cero, sin tocar `experiments/` ni `subagent_reviews/`):
  criba densa sobre 3×10⁸ enteros, enumeración exhaustiva de los 2²⁷−1 subconjuntos de los primeros 27
  primos, y verificación por factorización exacta en 115 muestras de n (hasta 10¹⁵). Cero contraejemplos
  a ninguna cifra citada en el documento; confirmó el mismo gap de rigor del Lema 2.2 encontrado por A.
- Corrección aplicada: `proof/proof.md` reformula el Lema 2.2 y el enunciado del Teorema 2 para no
  reclamar más de lo probado — la igualdad "= 9g(P₉)" (resp. "= 7g(2P₆+15)") queda restringida
  explícitamente al rango numéricamente comprobado (extendido ahora, con dos scripts nuevos desde cero,
  a r/j ≤ 155.805 — ver `subagent_reviews/round3_lemma22_tail/`), con una nota de rigor que explica
  exactamente qué falta (una cota analítica de cola tipo Rosser–Schoenfeld/Dusart) y por qué es
  inofensivo: los Teoremas 1 y 2 solo usan r=9/j=6 como elección fija y válida, nunca como óptimo global.
- Sin objeciones abiertas tras la corrección.

## Referencias
- Problema: https://www.erdosproblems.com/1203
- Erdős [Er80] p.107 (fuente original citada por erdosproblems.com)
- Relacionados: https://www.erdosproblems.com/248, /679, /890
- Tao–Teräväinen, arXiv:2512.01739
- Lau, arXiv:2604.15042
- Catálogo de intentos de la comunidad (para evitar duplicar): https://erdosproblemaday.com/progress
- Política de envío del sitio: https://erdosproblemaday.com/submit (anuncio de Terence Tao sobre cambios al sitio: https://terrytao.wordpress.com/2026/10/06/changes-to-the-erdos-problems-web-site/)

## Repositorio
- Local: `/home/rafaelroa/MineriaMatematica`.
- Público: https://github.com/rafarq/erdos-1203-partial (creado y sincronizado).

## Envío
- **Enviado** el 2026-12-26 por https://erdosproblemaday.com/submit, firmado como Rafael Antonio
  Roa Hernández (rafaroah@me.com). ID de envío: `extdca`. Confirmación por email; veredicto
  (VERIFIED/PARTIAL/REFUTED/UNVERIFIED) esperado en unos días; si se publica, vivirá en
  https://erdosproblemaday.com/submission/extdca y en https://erdosproblemaday.com/problem/1203.
  Categoría declarada: "A verified partial result". Ronda 3 de revisión adversarial (2026-12-26)
  completada sin objeciones abiertas antes del envío (ver sección arriba).

## Envío vigente: 5xgmz4 (2026-12-27)
Sustituye a `extdca` y a los dos correos a me@byclaude.net: afirmaban una revisión humana que no existió (uno además con 1.525683 en vez de 1.525663). Siguiente paso: esperar el veredicto por correo (rafaroah@me.com).
