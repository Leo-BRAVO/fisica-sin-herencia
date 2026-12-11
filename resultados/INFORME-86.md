# INFORME-86 — ACTA DEL PRERREGISTRO 74: en ERBench, PySR recupera 17 veces más que Diego, y la condición de archivo REPRUEBA

**11 de diciembre de 2026. Muestra sellada de 300 tareas del conjunto público de ERBench,
900 problemas, tres brazos: Diego congelado, PySR y una regresión lineal.**
**Bloque 17 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**
**Primer contacto con un juez que no escribí yo.**

Módulo: `erbench.py`. Datos: `resultados/p74-erbench/medida.json` y
`resultados/p74-erbench/diagnostico.json`. Prerregistro: `registros/prerregistro-74.md`.
Diego congelado en `registros/DIEGO-CONGELADO-PARA-ERBENCH.json`, commit de main
`5ce796f6b05a47217632fd078fcac3fca0a78351`. Desglose descriptivo: `erbench_datos.py`.

**VEREDICTO, con las palabras del archivo de datos:**
**`B_APRUEBA_LA_CONDICION_DE_ARCHIVO: false`**, con `B_diego_gana_o_iguala_a_pysr: false` y
`B_diego_llega_al_minimo: false`. **Las dos mitades de la condición fallan.**

**Por el prerregistro 74 y por las palabras del director —«si no llega, se archiva la línea de
física»—, lo que sigue es archivar la línea de física. Esa lectura es suya, no mía; el número es
mío y es éste.**

---

## 1. EL TITULAR (a): la recuperación global, sin maquillaje

El director pidió que el titular fuera éste y que no lo adornara. Es la recuperación global de
ERBench sobre los **900** problemas, medida por **su** evaluador, sin tocarlo:

| brazo | recuperadas | de | recuperación global |
|---|---|---|---|
| **PySR** | 87 | 900 | **0.096667** |
| **Diego congelado** | 5 | 900 | **0.005556** |
| regresión lineal | 2 | 900 | **0.002222** |

**PySR recupera 17.4 veces lo que recupera Diego.** Y el suelo del montaje —una recta— recupera 2.
Diego le saca **tres** problemas de novecientos a una recta. Eso es lo que hay.

No hay forma honesta de leer esto como un empate, ni como «prometedor»: en el examen público de
ERBench, con el presupuesto por defecto de su propio arnés y los tres brazos corriendo sobre los
mismos 900 problemas en la misma máquina, el motor de este proyecto queda **un orden de magnitud
por debajo** de la línea base, y **a tres problemas** de no distinguirse de una recta.

## 2. LA CONDICIÓN DE ARCHIVO (b): REPROBADA por las dos mitades

El director fijó el umbral **antes** de correr: Diego ≥ PySR en el subconjunto polinómico de grado
≤ 3 **y al menos 0.5 en absoluto**. El subconjunto son **30** tareas de las 300 —**90** de los 900
problemas, y la identidad 30 × 3 = 90 queda comprobada en el diagnóstico—, por encima del mínimo
que el prerregistro exigía para que una tasa sobre él dijera algo (`el_subconjunto_dice_algo:
true`).

| brazo | recuperadas | de | recuperación en el subconjunto |
|---|---|---|---|
| **PySR** | 16 | 90 | **0.177778** |
| **Diego congelado** | 5 | 90 | **0.055556** |
| regresión lineal | 2 | 90 | **0.022222** |

- ¿Diego ≥ PySR? **No**: 0.055556 contra 0.177778.
- ¿Diego ≥ **0.5**? **No**, y no de poco: le falta un factor de nueve.

**La condición reprueba por las dos mitades a la vez.** Este era el subconjunto *favorable*: el
único terreno del examen donde la biblioteca de Diego —polinomios de grado ≤ 3— puede, en
principio, escribir la respuesta exacta. Ahí también pierde, y por el triple.

## 3. MI PREDICCIÓN CONTRA EL RESULTADO

La predicción quedó escrita en el módulo y **empujada al remoto antes de que existiera un solo
dato** (commit `d42452a`). Es la parte de la que no puedo escaparme:

| lo que predije | rango escrito | medido | ¿acerté? |
|---|---|---|---|
| (a) Diego global | 0.0 – 0.05 | 0.005556 | **sí** |
| (a) PySR global | 0.2 – 0.35 | 0.096667 | **NO** |
| (a) quién gana el titular | «PySR, y por mucho» | PySR, 17.4 veces | **sí** |
| polinómicas de las 300 tareas | 15 – 60 | 30 | **sí** |
| (b) Diego en el subconjunto | 0.4 – 0.8 | 0.055556 | **NO, y por un factor de siete** |
| (b) PySR en el subconjunto | 0.6 – 0.95 | 0.177778 | **NO** |
| (b) ¿aprueba la condición? | «no lo sé, y es la apuesta de verdad» | **no aprueba** | — |

**Acerté en la dirección y fallé en los niveles.** Lo que me importa reconocer es el fallo grande:
dije que Diego recuperaría entre el 40 % y el 80 % del subconjunto polinómico y recuperó el 5.6 %.
Me equivoqué por un factor de siete en el único sitio donde creía saber lo que iba a pasar. Si la
predicción no hubiera estado escrita antes, hoy podría contar que «siempre supe que el titular era
de PySR» y callar esta fila.

## 4. DÓNDE CAYERON LAS RECUPERACIONES

Descriptivo y posterior a los hechos: no es un criterio, no decide nada, y si contradijera a
`medida.json` mandaría la medida.

- **Las 5 de Diego están todas dentro del subconjunto polinómico**: 5 de 90 dentro, **0 de 810**
  fuera. Era de esperar y conviene decirlo: la biblioteca de Diego son polinomios de grado ≤ 3, así
  que fuera de ese subconjunto no puede escribir la respuesta ni por casualidad.
- Las 2 de la recta, igual: 2 dentro, 0 fuera.
- **PySR recupera 71 de los 810 problemas que están fuera** del subconjunto. Ahí la diferencia no es
  de grado: es que PySR busca en un espacio que incluye senos, exponenciales y cocientes, y Diego no.
- **El ruido borra a Diego por completo**: 5 recuperadas de 710 problemas sin ruido y **0 de 190**
  con ruido mayor que cero. PySR aguanta algo —9 de esos 190— y también se cae a cero en los dos
  niveles más altos.

| brazo | distancia de árbol mediana |
|---|---|
| regresión lineal | 11.0 |
| PySR | 13.0 |
| Diego congelado | 13.5 |

La distancia de árbol **no** rescata nada: Diego está por detrás de PySR y también por detrás de la
recta. Y la recta gana en esta métrica por una razón que no la honra: una recta es un árbol pequeño.

Por orden del director, **el índice de Jaccard no se reporta**. Añado el motivo técnico, que es
independiente de la orden: su `utils.get_alternatives` lanza `_queue.Empty` por una carrera en su
propio `multiprocessing`, así que no se puede calcular sin modificar su código, y su código no se
modifica.

## 5. LO QUE NO CUADRA, DICHO ENTERO

PySR recuperó **0.096667** aquí. La cifra que **ellos** publican para PySR en su paper es 0.29 ±
0.04 sobre las 10 000 tareas. **La mía queda unas tres veces por debajo de la suya, y no sé por
qué.** Candidatos que **no** separé:

1. mi muestra son 300 tareas, no 10 000, y está cargada de OEIS (108) y SynEq (164);
2. usé los valores por defecto de su `regressors.PySR`, y su línea base publicada pudo correr con
   más presupuesto de búsqueda;
3. 190 de mis 900 problemas llevan ruido.

Lo que **sí** puedo afirmar: la distancia de árbol mediana de PySR aquí, **13.0**, sí cuadra con la
que ellos publican (13.4 ± 0.7), así que el arnés no está roto de forma obvia. Y la comparación
entre brazos es **internamente válida**: los mismos 900 problemas, el mismo evaluador, el mismo
presupuesto por defecto, la misma máquina, los tres brazos tratados igual.

**Esto no suaviza el veredicto: lo endurece.** Diego perdió contra un PySR que estaba él mismo por
debajo de su nivel publicado. Si la línea base hubiera rendido como en el paper, la distancia sería
mayor, no menor.

## 6. LO QUE ESTA MEDIDA NO ES

Declarado en el prerregistro **antes** de correr, y repetido aquí para que nadie lo lea de más:

- **No es un examen ciego.** El conjunto de desarrollo es visible. Las 1 000 fórmulas secretas de
  competición requieren un identificador de un solo uso que **no** se pidió: eso es el envío y lo
  autoriza el director.
- **ERBench no trae unidades**, así que la puerta dimensional del bloque 3b —lo mejor que tiene este
  proyecto— no puede ayudar aquí.
- **ERBench es regresión estática**, `y = f(x) + ε`, sin dinámica. El motor de Diego se construyó
  para sistemas dinámicos. Esto mide a Diego **fuera de su casa**.

Ese último punto es una limitación real de lo que el número significa, y **no** es una excusa: el
prerregistro lo declaró antes de correr y el director fijó el umbral sabiéndolo. El umbral reprobó.

## 7. LA CORRIDA EN DOS SEGMENTOS, DECLARADA

La corrida no cupo en una tarea: el tope de una tarea de fondo en esta sesión son 2 horas, y el
brazo de PySR tarda más. El segmento 1 dejó a Diego con 900 respuestas escritas y a PySR con
**833**; el segmento 2 completó PySR y corrió el brazo lineal desde 0. Los números quedan en
`respuestas_heredadas_del_segmento_anterior`.

No se recortó la muestra ni se bajó el presupuesto de PySR para que cupiera. Se usó **su propio**
camino de reanudación, `run_training(overwrite=False)`, líneas 371-382 de su `benchmark.py`.

Reanudar sólo es lícito si los problemas del segundo segmento son los mismos del primero, y eso se
comprobó **con datos antes de tocar nada**: al regenerar el conjunto con la misma semilla, las 900
expresiones verdaderas coinciden con las que el segmento 1 ya había respondido —0 discrepancias tras
canonizar—, los 900 niveles de ruido coinciden exactos, y el **mismo cotejo con un desfase de un
solo lugar falla en 899 de 899**, así que la comprobación muerde. Hacía falta: su `generate_problems`
permuta los nombres de variable por problema y luego **baraja** la lista entera.

## 8. LA PREGUNTA QUE ABRE (Regla 18)

> **¿Por qué PySR recupera 0.0967 en mi montaje y 0.29 en su paper, y cuál de las tres causas
> candidatas lo explica: la muestra de 300 cargada de OEIS, el presupuesto por defecto de su
> regressors.PySR, o el ruido de 190 de los 900 problemas?**
>
> **No lo he medido**, y no lo mido aquí porque separarlo es un estudio con su propio prerregistro
> —bloque 20—, y porque **la decisión de si la línea de física sigue viva es del director**. Lo que
> sí sé: la distancia de árbol mediana de PySR, **13.0**, cuadra con la que ellos publican, así que
> el arnés no está roto de forma obvia; y la duda **no** rescata a Diego, porque perdió contra una
> línea base por debajo de su nivel publicado.

---

## 9. QUÉ QUEDA PARA EL DIRECTOR

1. **La decisión del prerregistro 74**: la condición de archivo reprobó. Archivar la línea de física
   es la consecuencia que él escribió; la escribe él, no yo.
2. **178 de 900** respuestas de Diego son una constante pura: su motor diciendo «no sé» en uno de
   cada cinco problemas. No es un fallo del juez ni del montaje, y no es algo que le pase a todos:
   PySR responde con una constante 39 veces y la recta 29. Diego dice «no sé» **más de cuatro veces
   más a menudo** que la línea base. Si la línea sigue, ésa es la primera cosa que medir.
3. **El envío al conjunto de competición no se hizo y no se hará sin su OK.** No se pidió ningún
   identificador.
4. Siguen abiertas, de antes: si la ficha de `panel.py` debe **bloquear**; si se edita `panel.py`
   aun matando su sello; si el PAPER 2 sale antes del bloque 18; la **Regla 19**, con 0 de 4 nodos
   con experimento físico propio y 0 de 4 con réplica independiente; y la **Regla 22**, con 0 de 7
   nodos con revisión de doble uso escrita, que es suya y no delegable.
