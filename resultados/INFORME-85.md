# INFORME-85 — ACTA DEL PRERREGISTRO 75: la penalización por delgadez NO es de la zancada, y quitar el submuestreo empeora las cosas

**11 de diciembre de 2026. Tres zancadas × dos grosores × cinco semillas frescas × dos
arquitecturas, más un brazo ensanchado a la misma capacidad. Semillas 997…1021.**
**Bloque 16 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**
**Lo abre el INFORME-82 y lo ordenó el director: va antes de llamar publicable al bloque 5.**

Módulo: `zancada.py`. Datos: `resultados/p75-zancada/medida.json`. Prerregistro:
`registros/prerregistro-75.md`.

**VEREDICTO, con las palabras del archivo de datos:** `A_aprueba: true` con
`"diferencia": 0.0` en las dos arquitecturas, `E_se_reportan_las_tres_zancadas: true` — y
**`B_aprueba: false`**, **`C_aprueba: false`**, **`D_aprueba: false`**, los tres **en la dirección
contraria a mi sospecha**.

**LA PREGUNTA DEL INFORME-82 QUEDA CONTESTADA: la penalización por delgadez NO es de la zancada.**
Y aparece un aviso nuevo que nadie había pedido.

---

## 1. EL CONTROL POSITIVO, QUE ES EL QUE MANDA

El criterio A exigía que con zancada **(2,2)** mi arquitectura reparametrizada diera **el mismo R²**
que `grosor.py`, con la misma semilla y la misma escena, a **1e-12**:

| arquitectura | mío | de `grosor.py` | diferencia |
|---|---|---|---|
| `pixel_mse` | **0.3247** | **0.3247** | **0.0** |
| `keypoint_softmax` | **0.7885** | **0.7885** | **0.0** |

**Diferencia cero exacta.** Con zancada (2,2) soy el bloque 5, pieza por pieza. Sin esto, todo lo
que sigue mediría mi código nuevo y no la zancada.

---

## 2. LA REJILLA ENTERA — las tres zancadas, los dos grosores, las dos arquitecturas

R² medio sobre las cinco semillas. **La pérdida no se mueve: MSE plano en todas las celdas.**

| arquitectura | zancada | mapa | parámetros | grosor 1 | grosor 8 | **brecha** |
|---|---|---|---|---|---|---|
| `Pixel` | **(2,2)** | N/4 | 48 089 | **0.2954** | 0.7528 | **0.4573** |
| `Pixel` | (2,1) | N/2 | 148 953 | 0.2090 | 0.7487 | 0.5397 |
| `Pixel` | **(1,1)** | N | 566 633 | **−0.1481** | 0.5905 | **0.7386** |
| `Keypoint` | **(2,2)** | N/4 | 19 155 | **0.5390** | 0.8415 | **0.3025** |
| `Keypoint` | (2,1) | N/2 | — | 0.5525 | 0.8449 | 0.2923 |
| `Keypoint` | **(1,1)** | N | — | **0.6383** | 0.8621 | **0.2237** |

---

## 3. LOS TRES CRITERIOS QUE REPRUEBAN, Y REPRUEBAN AL REVÉS

### B — la brecha no se encoge: **CRECE**
El criterio pedía que la brecha de grosor con zancada (1,1) fuera **al menos 0.10 menor** que con
(2,2). **Salió 0.2812 MAYOR**: `B_encogimiento_de_22_a_11: -0.2812`.

### C — el caso delgado no mejora: **empeora, y hasta ser negativo**
El criterio pedía `(1,1) > (2,1) > (2,2)` al grosor 1. Salió **al contrario**: 0.2954 → 0.2090 →
**−0.1481**. Un R² negativo es **peor que predecir la media**: con el mapa sin submuestrear, el
codificador denso **deja de ver el brazo fino del todo**.

### D — y la capacidad no explica lo que la zancada hace
El brazo tonto —zancada (2,2) **ensanchada** a canales (80, 160), **496 409** parámetros frente a los
566 633 de (1,1)— saca al grosor 1 un **0.3605**, es decir **0.5086 por encima** de (1,1).
El criterio pedía que (1,1) superase al ensanchado por 0.10; **lo pierde por medio punto**.

---

## 4. LO QUE ESTO CONTESTA, Y ES LO QUE EL BLOQUE EXISTÍA PARA CONTESTAR

> **La penalización por delgadez que midió el bloque 5 NO viene del submuestreo de la convolución.**
> Quitar el submuestreo al codificador denso **lo empeora**: el caso delgado cae de 0.2954 a −0.1481
> y la brecha crece de 0.4573 a 0.7386.

**Y el límite de esta conclusión estaba escrito en el prerregistro antes de correr, así que lo
sostengo tal cual:**

> *«Un resultado negativo en B **no prueba** que la penalización sea de la pérdida: prueba que **no
> es de la zancada**, que es menos.»*

Quedan sin medir el tamaño del núcleo, el relleno y la profundidad. **La afirmación del bloque 5 no
necesita el «en esta arquitectura» por culpa de la zancada** — y sigue necesitando que alguien mida
las otras tres antes de llamarla una propiedad de la pérdida por píxel.

---

## 5. LA ASIMETRÍA ENTRE LAS DOS ARQUITECTURAS, que no estaba en ningún criterio

**Para el softmax espacial, el submuestreo SÍ cuesta, y en la dirección que yo esperaba:**
su brecha baja de **0.3025** a **0.2237** al quitar el submuestreo, y su caso delgado sube de 0.5390
a 0.6383. **Pero el encogimiento es 0.0788, por debajo del 0.10 que congelé**, así que no llega al
umbral ni para él.

**Para el cuello de botella denso, el submuestreo AYUDA.** Y tiene sentido mecánico: con el mapa sin
submuestrear, su capa lineal pasa de 48 089 a **566 633** parámetros sobre 600 cuadros y 25 épocas.
**Eso no es un cambio limpio de zancada: cambia la capacidad por un factor de 11.8 y el problema de
optimización con ella.** La prueba está en los datos: **la semilla 1013 da −1.2783** al grosor 1 y
0.0852 al grosor 8, es decir **una corrida que se rompe**, no un modelo que ve peor.

**Así que el brazo (1,1) del `Pixel` está confundido con la capacidad y lo digo:** lo que mide con
limpieza es que **quitar el submuestreo no rescata el caso delgado**, no cuánto exactamente lo
empeora.

---

## 6. EL AVISO NUEVO, que el criterio D destapó sin buscarlo

**La capacidad encoge la brecha de grosor, y más fiablemente que la zancada.** Con zancada (2,2) y
canales ensanchados:

| | grosor 1 | grosor 8 | brecha |
|---|---|---|---|
| `Pixel` (2,2) de siempre | 0.2954 | 0.7528 | 0.4573 |
| `Pixel` (2,2) **ensanchado** | **0.3605** | 0.7639 | **0.4034** |
| `Keypoint` (2,2) de siempre | 0.5390 | 0.8415 | 0.3025 |
| `Keypoint` (2,2) **ensanchado** | **0.7505** | 0.8086 | — |

**El softmax espacial ensanchado saca 0.7505 al grosor 1: el mejor número de todo el estudio en el
caso delgado**, y lo consigue **sin tocar la zancada**.

> **Eso es un aviso para el PAPER 2 que nadie había pedido: la curva de grosor del bloque 5 es
> sensible a la capacidad del codificador.** La curva se midió con una sola capacidad. No la
> invalida —la monotonía y el salto de 0.5114 están medidos— pero **una curva de grosor publicada sin
> declarar la capacidad admite la réplica «es que su modelo era pequeño», y esa réplica ahora tiene
> un número a favor.**

---

## 7. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Escenas sintéticas que dibujo yo.
- **No se afirma que la penalización sea de la pérdida.** Se afirma que **no es de la zancada**.
  Núcleo, relleno y profundidad siguen sin medir.
- **El brazo (1,1) del `Pixel` está confundido con la capacidad y la optimización**, y una de sus
  cinco semillas se rompe. No se cita como medida limpia de la zancada.
- **Dos grosores no son una curva.** Son los extremos de la del bloque 5.
- **Cinco semillas son pocas**, y con una corrida rota entre ellas la media de (1,1) es frágil.
- **El criterio D no prueba que la capacidad explique la curva del bloque 5.** Prueba que **mueve**
  el caso delgado, lo bastante para que haya que declararla.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 8. LA PREGUNTA QUE ABRE (Regla 18)

> **¿Cuánta de la «curva de grosor» es una curva de capacidad?** El brazo ensanchado subió el caso
> delgado del softmax espacial de 0.5390 a **0.7505** sin tocar la zancada ni la pérdida — un salto
> de **0.2115**, mayor que todo lo que mueve el submuestreo. **La curva del bloque 5 se midió con una
> sola capacidad**, así que no sé si su forma sobrevive al barrer la capacidad, y mientras no lo sepa
> la figura del PAPER 2 no puede presentarse como una propiedad de la pérdida sin declarar el tamaño
> del modelo. **No lo he medido**, y medirlo es un barrido de dos dimensiones —grosor × capacidad—
> con su propio prerregistro.

---

## 9. LO QUE LE TOCA AL DIRECTOR

1. **La condición 1 que usted puso queda cumplida: el paso 6 del plan está cerrado.** La pregunta
   del INFORME-82 está contestada y **la respuesta libera al bloque 5 de la sospecha de la
   zancada.**
2. **Pero aparece un aviso que cambia qué puede prometer el PAPER 2:** la curva es sensible a la
   capacidad, y eso no estaba declarado. **Si el paper sale antes de barrer la capacidad, tiene que
   decir con qué tamaño de modelo se midió** — y es su decisión si sale así o espera.
