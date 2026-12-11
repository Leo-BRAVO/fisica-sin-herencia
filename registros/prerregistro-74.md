# PRERREGISTRO 74 — PRIMER CONTACTO CON UN JUEZ QUE NO ESCRIBÍ: ERBench, y espero perder

**Firmado el 11 de diciembre de 2026, ANTES de escribir una línea de `codigo/erbench.py` y ANTES de
mirar una sola expresión del conjunto de datos.**
**Bloque 17 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**
**Orden del director del 11-dic-2026, paso 5. Los bloques 13 y 14 quedan en moratoria.**

---

## 1. QUÉ ES ERBENCH, VERIFICADO EN LA FUENTE PRIMARIA

**ERBench: A Benchmark and Testsuite for Equation Discovery Algorithms** — Kahlmeyer, Voigt, Habeck
y Giesen, **FSU Jena**, arXiv **2606.09276**.

- **Conjunto público de desarrollo:**
  `https://huggingface.co/datasets/EquationDiscovery/Equation_Recovery_Benchmark` — **10 000**
  fórmulas verdaderas con sus dominios de muestreo, en `train.csv`, más el **código de evaluación**
  en `src/`. Descargado. Público, sin verja.
- **Conjunto de competición: 1 000 fórmulas, y el paper dice que son deliberadamente secretas.** Se
  piden con un *request ID* de un solo uso. **NO LO VOY A PEDIR: eso es el envío, y lo autoriza el
  director.**
- **Métricas que define el código:** `recovery` (equivalencia: la diferencia o el cociente con la
  verdad se reduce a una constante), `jaccard_index` y `tree_edit_distance`.
- **El listón, de su Tabla 3:** **PySR recupera 0.29 ± 0.04**, con Jaccard 0.49 ± 0.02 y TED
  13.4 ± 0.7. **Nuestra cifra de memoria era correcta y ahora está verificada contra el paper.**

### Lo que el montaje NO es, y hay que decirlo antes de medir
> **1. NO ES UN EXAMEN CIEGO.** El conjunto de desarrollo es **visible**: puedo leer las 10 000
> expresiones verdaderas. Un examen ciego es el conjunto secreto, y ése no se toca. **Lo que esto es:
> el primer contacto con un baremo que yo no escribí.** Nada de lo que salga aquí acredita ceguera.
>
> **2. ERBENCH NO TRAE UNIDADES.** Sus variables son `d` variables reales con dominios de muestreo,
> sin dimensiones físicas. **Así que la puerta dimensional del bloque 3b NO PUEDE AYUDAR:** su
> aporte entero era generar el diccionario desde los exponentes de unidades, y aquí no hay
> exponentes que leer. **El motor va desnudo de su mejor pieza.**
>
> **3. LA TAREA ES REGRESIÓN ESTÁTICA**, `y = f(x) + ε`, no dinámica. El motor de Diego nació para
> recuperar ecuaciones diferenciales desde trayectorias; aquí hay que adaptarlo, y la adaptación es
> mía y se declara.

---

## 2. EL MONTAJE

- **El evaluador de ERBench NO SE MODIFICA.** Se usan sus `generate_dataset`, `run_training`,
  `evaluate_results` y `create_metrics_dict` tal cual. **Lo único que escribo es el envoltorio de
  Diego**, que es lo que su propio arnés exige: un objeto con `.fit(X, y)` y `.model()` que devuelva
  una expresión de `sympy`.
- **La línea base es PySR con el envoltorio de ELLOS** (`regressors.PySR`), no uno mío. Si lo
  envolviera yo, cualquier diferencia podría venir del envoltorio.
- **Mismo presupuesto de tiempo para los dos brazos**, declarado abajo.
- **La muestra: 300 tareas**, fijada por orden del director. Sorteadas de las 10 000 con
  `numpy.random.default_rng(10111)` **antes de mirar ninguna expresión**, con sus identificadores
  escritos y sellados en `resultados/p74-erbench/muestra-300.json`:
  **`sha256 = b398cceebf48198a788b02d4d05abc68413a6fa7c644d98ac769241e357e9737`**.
  Reparto: SynEq 164, OEIS 108, Eponymous 7, SRDS 6, Livermore 5, PHYBench 4, Densities 2,
  Feynman 2, Keijzer 1, Strogatz 1. **Cada tarea genera 3 problemas**, así que son **900 problemas**.
  *(La primera versión de este prerregistro decía 60; el director fijó 300 antes de correr nada.)*
- **El motor de Diego, adaptado:** biblioteca de monomios de grado ≤ **3** en las variables de
  entrada, y sobre ella **la misma regla de decisión de `sindy4`** —la Presencia de Coeficiente por
  bootstrap, el piso de peso, y que gane a la línea base tonta fuera de muestra—. `sindy4` **no se
  edita**: se importan sus piezas, como en los bloques 3b y 4.
- **Presupuesto de tiempo: la configuración POR DEFECTO de los autores**, que es con la que se
  midió el 0.29 del paper. **Medido en el sondeo: PySR cuesta 6.8 s por problema de media** (5.6
  mediana, 9.4 máximo), así que las 900 son **≈ 1 h 47 min**; Diego cuesta **0.008 s** y la
  evaluación **0.30 s** por problema. *(La primera versión congelaba 20 s por tarea; se sustituye
  por la configuración por defecto, que es más dura para Diego y comparable con el paper.)*
- **Presupuesto antiguo, retirado: 20 segundos por tarea y por brazo.** PySR se configura con
  `timeout_in_seconds=20`; el motor de Diego se corta al mismo tiempo. **Veinte segundos es poco
  para PySR y lo digo: su 0.29 del paper se midió con la configuración por defecto de sus autores,
  no con veinte segundos.** Por eso el 0.29 **no es** el listón de esta corrida; el listón es **PySR
  con el mismo presupuesto que Diego**, medido aquí.
- **Semillas y ruido:** los que `generate_dataset` produce con semilla **10111**, con sus valores por
  defecto de `noise_prob` y `alphas`. No se tocan.

---

## 3. LA PREDICCIÓN, ESCRITA ANTES DE CORRER: **ESPERO PERDER, Y POR MUCHO**

Y no es modestia: es aritmética.

1. **Una biblioteca de monomios no puede expresar `sin`, `exp`, `log` ni `sqrt`.** El conjunto de
   ERBench está lleno de ellas —sus propias colecciones incluyen densidades, Feynman, OEIS,
   Strogatz—. **En toda tarea cuya verdad no sea polinómica, el motor de Diego no puede acertar
   nunca.** PySR tiene esos operadores en su lista por defecto.
2. **La puerta dimensional, que es lo único realmente nuestro, está fuera de juego** por falta de
   unidades.
3. **El motor fue diseñado para dinámica**, no para regresión estática.

**Predicción numérica congelada: la tasa de recuperación de Diego sobre las 60 tareas será ≤ 0.10, y
la de PySR con el mismo presupuesto será mayor que la de Diego.**

---

## 3bis. LAS CONDICIONES DEL DIRECTOR, Y LO QUE FALTA PARA PEDIRLE EL OK

**ERBench NO SE CORRE hasta que el director dé el OK.** Sus condiciones, literales, están copiadas
en `registros/FIRMAS-02-DICIEMBRE.md`. Estado de cada una:

| condición | estado |
|---|---|
| cerrar los pasos que faltan del plan de correcciones | **falta el paso 6**: la zancada del bloque 16, que acota lo publicable del bloque 5 |
| congelar una versión de Diego y no cambiarla después | **pendiente**: se congela el commit y las huellas de los sellos antes de correr |
| escribir, antes de correr, cuánto le tiene que ganar a PySR para seguir | **PENDIENTE DE SU ELECCIÓN** — las dos opciones y mi recomendación, abajo |
| estimar tiempo de cómputo y uso de sesión | **HECHO**: `resultados/p74-erbench/estimacion-de-coste.json` |
| proponer una muestra al azar de 300 y fijarla antes de correr | **HECHO y sellada** con su sha256 |

### EL UMBRAL QUEDA FIJADO POR EL DIRECTOR — **(b)**, el 11-dic-2026
> Sus palabras: *«Voy con tu recomendación: apruebo el umbral (b). Diego ≥ PySR en el subconjunto
> polinómico de grado ≤ 3 y al menos 0,50 en absoluto.»*
>
> **CONDICIÓN DE ARCHIVO, congelada:** sobre el subconjunto de la muestra de 300 cuyos objetivos
> **son polinomios de grado ≤ 3** en sus variables —el único donde la biblioteca de Diego puede
> expresar la respuesta—, Diego debe **recuperar al menos tantas tareas como PySR** y **al menos el
> 0.50 de ese subconjunto**. **Si no llega, se archiva la línea de física.**
>
> **TITULAR, por orden suya:** la **recuperación global** contra PySR sobre las 300, **sin
> maquillaje**, se reporta como resultado principal aunque sea una derrota.
>
> **EL ÍNDICE DE JACCARD NO SE REPORTA**, por orden suya y porque el código del juez se rompe al
> calcularlo.

### MI PREDICCIÓN, ESCRITA ANTES DE CORRER Y ANTES DE QUE EXISTA UN SOLO DATO
**Se compara con el resultado en el acta, acierte o falle.**

| | predicción |
|---|---|
| **(a) recuperación global de Diego** | **0.00 – 0.05** |
| **(a) recuperación global de PySR** | **0.20 – 0.35** (el paper da 0.29 ± 0.04 con esta misma configuración) |
| **(a) quién gana el titular** | **PySR, y por mucho** |
| **cuántas de las 300 son polinómicas de grado ≤ 3** | **entre 15 y 60** (5 % a 20 %) |
| **(b) recuperación de Diego en el subconjunto** | **0.40 – 0.80** |
| **(b) recuperación de PySR en el subconjunto** | **0.60 – 0.95** — PySR recupera polinomios con facilidad |
| **(b) ¿aprueba la condición de archivo?** | **NO LO SÉ, y es la apuesta de verdad.** Diego ≥ PySR en el subconjunto es genuinamente incierto: allí la biblioteca contiene la verdad exacta, pero PySR también los encuentra bien |

**Y una cosa que puede invalidar (b) sin que nadie falle:** si el subconjunto polinómico sale **muy
pequeño** —menos de 15 tareas— una tasa sobre él no distingue casi nada y lo diré en el acta en vez
de citarla como si fuera una medida.

### LA RECOMENDACIÓN QUE EL DIRECTOR ACEPTÓ — queda como registro de qué se firmó
**(a) Recuperación global:** Diego ≥ PySR sobre las 300.
**Le digo antes de que lo fije: esto archiva la línea de física casi con certeza.** Una biblioteca de
monomios de grado 3 **no puede expresar** `sin`, `exp`, `log` ni `sqrt`, y la muestra está llena de
ellas. **Predicción escrita antes de correr: Diego 0.00–0.05 contra PySR 0.25–0.30.**

**(b) Recuperación en el subconjunto donde Diego PUEDE expresar la respuesta** —objetivos
polinómicos de grado ≤ 3—: Diego ≥ PySR **y al menos 0.50 en absoluto**.

**Mi recomendación: (b) como condición de archivo, reportando (a) como titular sin maquillaje.**
Razón: (b) prueba la **regla de selección**, que es lo que el proyecto afirma; (a) prueba si una
biblioteca de monomios compite con un buscador general en un conjunto no polinómico, y la respuesta
a eso ya la sé sin correr nada. **Pero el que decide es él, y con (a) se archiva.**

### DOS DEFECTOS DEL JUEZ, encontrados y NO arreglados
1. **`benchmark.py` no corre con NumPy 2:** usa `np.row_stack`, retirado. **Un solo símbolo**, y era
   un alias documentado de `vstack`. Se restaura **en mi código, nunca en el suyo**, y sus huellas
   quedan verificadas antes y después.
2. **El índice de Jaccard se rompe, y es defecto suyo:** `utils.get_alternatives` da a cada
   simplificación de `sympy` **8.3 ms** y llama a `p.terminate()` **antes** de mirar `p.exitcode`; un
   hijo terminado por señal tiene código −15, que no es `None`, así que no entra en la rama de
   «expiró» y `q.get(block=False)` lanza `_queue.Empty`. **No se arregla.**
   **Consecuencia: el Jaccard NO se reporta.** `recovery` —la titular— y `ted` sí corren.

## 4. LOS CRITERIOS, CONGELADOS

### A — CONTROL POSITIVO: el envoltorio funciona
Entre las 60 tareas, **sobre las que resulten ser polinómicas de grado ≤ 3** —cuántas sean se mide
después, no se elige— el motor de Diego recupera **al menos la mitad**.
**Si falla incluso ahí, la adaptación está rota y toda la comparación no mide nada.** Es el criterio
que puede invalidar el bloque entero.

### B — LA MEDIDA HONESTA: Diego contra PySR, mismo presupuesto
Se reportan las tres métricas de ERBench para los dos brazos. **Sin umbral de aprobado: esto es una
medición, no una prueba que Diego pueda pasar.** Lo que se congela es **qué se reporta** y que
**ninguno de los dos números se omita**, salga como salga.

### C — LA PREDICCIÓN SE CUMPLE O NO
**Aprueba si la recuperación de Diego es ≤ 0.10 y la de PySR es mayor.** Si Diego sacara más de 0.10,
**mi modelo de por qué iba a perder estaba mal** y hay que entender por qué antes de celebrar nada.
**Y si Diego le ganara a PySR, lo primero que hago es buscar el error en mi propio envoltorio**, no
escribir un acta triunfal: un motor de monomios ganando a PySR en un conjunto no polinómico es más
probable que sea un fallo de medición que un hallazgo.

### D — LA LÍNEA BASE TONTA, que aquí es obligatoria
**Regresión lineal**, el `LinReg` de **ellos**. Si Diego no le gana a una recta, su maquinaria de
bootstrap no compra nada sobre este conjunto. Se reporta.

### E — EL EVALUADOR NO SE TOCA
Una comprobación mecanizada: el `sha256` de `src/metrics.py` y `src/benchmark.py` tal como se
descargaron queda escrito en el archivo de datos, y el módulo **vuelve a comprobarlo al correr**. Si
cambiaran, la corrida no vale. **Es la única forma de demostrar que no toqué al juez.**

---

## 5. CUÁNDO SE ABANDONA, CON NÚMERO

**Si el criterio A falla** —menos de la mitad de las tareas polinómicas recuperadas— el bloque se
declara **sin conclusión sobre Diego**: lo medido sería mi envoltorio y no su motor.
**Y si entre las 60 tareas no hay NINGUNA polinómica de grado ≤ 3**, el criterio A no se puede
evaluar y el bloque se declara **sin control positivo**, lo que también es un resultado: significa
que el conjunto está tan lejos de lo que Diego sabe hacer que no hay ni un caso de prueba.

---

## 6. LO QUE NO SE AFIRMA

- **Nada sobre el universo.** Un conjunto de fórmulas de otros, con datos sintéticos.
- **NO ES UN EXAMEN CIEGO** y ningún resultado de aquí acredita ceguera.
- **No se afirma que el 0.29 del paper sea el listón de esta corrida.** Aquél se midió con la
  configuración por defecto de sus autores. Aquí el listón es **PySR con veinte segundos**.
- **No se afirma que la derrota de Diego mida su techo.** Mide su techo **sin unidades y sobre
  regresión estática con una biblioteca de monomios**, que es casi el peor caso imaginable para él.
- **Sesenta tareas son pocas.** Una tasa sobre 60 tiene un intervalo ancho y no se citará sin él.
- **No se pide, ni se pedirá en este bloque, ningún identificador del conjunto de competición.**
- **Nodos con experimento físico propio: 0 de 4.**

---

## 7. FIRMA

Constancia de lectura previa dejada con `python3 disciplina.py --antes erbench` el 11-dic-2026, con
el catálogo en **34 errores**. El módulo pasará `python3 metodo.py --modulo erbench` o no se corre.
**El código de ERBench no se modifica, y su huella queda escrita.**
