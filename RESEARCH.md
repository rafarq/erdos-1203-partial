# RESEARCH.md — Erdős Problem #1203

## Estado: RESULTADO PARCIAL RIGUROSO (entregables (b) + (c)); el caso todo-n sigue ABIERTO.

Veredicto (2026-12-26). Probado con demostración completa y auditable en `proof/proof.md`:
- **(b) Cota incondicional, todo n:** `F(n) ≥ 1.384013` para todo `n ≥ 1` (mejora estricta de `1-o(1)`),
  con `liminf_n F(n) ≥ c* := sup_m ω(m)·loglog m/log m = 9·g(P_9) = 1.384013`, alcanzado en el
  primorial P_9 = 223092870.
- **(b) Refinamiento incondicional (liminf, vía teorema de Størmer):** `liminf_n F(n) ≥ 7·g(2·P_6) = 1.5257`.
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

## Referencias
- Problema: https://www.erdosproblems.com/1203
- Erdős [Er80] p.107 (fuente original citada por erdosproblems.com)
- Relacionados: https://www.erdosproblems.com/248, /679, /890
- Tao–Teräväinen, arXiv:2512.01739
- Lau, arXiv:2604.15042
- Catálogo de intentos de la comunidad (para evitar duplicar): https://erdosproblemaday.com/progress
- Política de envío del sitio: https://erdosproblemaday.com/submit (anuncio de Terence Tao sobre cambios al sitio: https://terrytao.wordpress.com/2026/10/06/changes-to-the-erdos-problems-web-site/)

## Repositorio
- Local: `/home/rafaelroa/MineriaMatematica` (git inicializado, sin remoto aún).
- Público: pendiente de crear (`gh repo create`) una vez haya un resultado — completo o parcial — que supere revisión adversarial.

## Envío
- Pendiente. Se enviará por https://erdosproblemaday.com/submit firmado como Rafael Antonio Roa Hernández (rafaroah@me.com) solo cuando el resultado supere la revisión adversarial sin objeciones abiertas.
