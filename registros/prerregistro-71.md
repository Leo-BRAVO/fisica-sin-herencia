# PRERREGISTRO 71 — LA CURVA DE GROSOR, Y SI PONDERAR EL MSE POR MOVIMIENTO ARREGLA EL CASO DELGADO

**Firmado el 11 de diciembre de 2026, ANTES de escribir una línea de `codigo/grosor.py`.**
**Bloque 5 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**

---

## 1. LA PREGUNTA, Y POR QUÉ ESTE BLOQUE ES EL CANDIDATO PUBLICABLE

La pérdida por píxel trata todos los píxeles igual. Un objeto **delgado** ocupa pocos píxeles, así
que **contribuye poco a la pérdida** y el codificador puede ignorarlo sin pagar casi nada. Eso
explicaría nuestro dato del INFORME-67: el R² del codificador cae de **0.63–0.78** (disco compacto)
a **0.18–0.39** (brazo de un píxel).

**Pero son DOS PUNTOS, y dos puntos no son una curva.** Dos puntos con dos escenas distintas
admiten otra explicación: que el brazo articulado sea más difícil **por articulado**, no por
delgado. Este bloque separa las dos cosas barriendo **sólo el grosor** sobre **la misma escena**.

**Y la modificación barata que se propone:** ponderar el MSE por **la diferencia entre cuadros
consecutivos**, con un piso. A 32×32 en gris con fondo estático eso es casi flujo óptico exacto y
**cuesta una resta**.

---

## 2. EL MONTAJE

- **La escena:** el brazo de dos segmentos de `ojos_brazo.py`, **el mismo**, con una sola cosa
  cambiada: el grosor. **`ojos_brazo.py` no se edita.** Su `_linea` se **importa** y el grosor se
  consigue dilatando la máscara que ella dibuja, así que **al grosor 1 la escena es idéntica, píxel
  a píxel**, a la del prerregistro 57. La Regla 31 lo comprueba comparando los arreglos.
- **Grosores:** **1, 2, 3, 4, 6, 8** píxeles. La **fracción de píxeles ocupada se MIDE**, no se
  supone.
- **Las dos arquitecturas** se importan de `ojos_keypoint.py`, que tampoco se edita: `Pixel`
  (cuello de botella denso) y `Keypoint` (softmax espacial, donde en el cuello sólo caben
  coordenadas).
- **Semillas, cinco frescas:** 821, 823, 827, 829, 839. La más alta usada antes es 811.
- **T = 600 cuadros, 25 épocas**, como en el prerregistro 57. Nada de eso se mueve.
- **La verdad —la posición del extremo— la ponemos nosotros y SÓLO se usa para evaluar.**
- **R² lineal fuera de muestra** (`ojos_keypoint.r2_lineal`, importado): si hiciera falta una red
  para sacar la posición del latente, el latente no es una coordenada.

### La pérdida ponderada por movimiento, definida antes de verla
`w_t = max(|I_t − I_{t−1}|, PISO)` con **PISO = 0.05**, y **`w` se normaliza a media 1**.
La normalización no es cosmética: sin ella, ponderar cambiaría **la escala del gradiente**, y
estaríamos midiendo un cambio de tasa de aprendizaje disfrazado de mejora.

### La línea base tonta: **el mismo peso, en el sitio equivocado**
`peso barajado` = exactamente los mismos valores de `w`, **con las posiciones de los píxeles
permutadas** dentro de cada cuadro, con semilla declarada. **Misma distribución, misma media, misma
varianza — otro sitio.** Si ponderar por cualquier cosa ayuda igual, lo que ayuda no es el
movimiento: es que ponderar cambia la geometría del problema. **Es el nulo por barajado que esta
casa ya usa, aplicado a los píxeles.**

---

## 3. LOS CRITERIOS, CONGELADOS

### A — LA CURVA SUBE, Y ES LA AFIRMACIÓN PUBLICABLE
Con MSE plano y la arquitectura `Pixel`, el R² al grosor **8** supera el del grosor **1** en al
menos **0.20**, promediado sobre las cinco semillas.
**Puede fallar:** si el R² es plano en grosor, nuestro dato de dos puntos era un artefacto de haber
cambiado la escena entera y **no habría nada publicable aquí**.

### B — MONOTONÍA, NO SÓLO LOS EXTREMOS
El coeficiente de **Spearman** entre grosor y R² medio, sobre los **seis** puntos y para `Pixel`,
es **≥ 0.8**. Si sube sólo en los extremos, la historia es más complicada y hay que contarla así.

### C — EL SOFTMAX ESPACIAL SUFRE MENOS
La caída del `Keypoint` entre grosor 8 y grosor 1 es **menor** que la del `Pixel`.
**Predicción escrita antes de correr:** el cuello de botella de coordenadas no paga la
reconstrucción de textura, así que debería ser menos sensible al grosor.
**Puede fallar:** si sufre igual o más, **el cuello de botella no es la pieza que arregla esto**, y
eso contradiría la lectura que el INFORME-76 dio por buena.

### D — EL MSE PONDERADO POR MOVIMIENTO MEJORA EL CASO DELGADO
Al grosor **1**, el R² del `Pixel` con pérdida ponderada supera el del MSE plano en al menos
**0.10**, en **5 de 5** semillas.
**La probabilidad del azar, calculada antes (error nº26):** `P(X ≥ 5 | 5, p=0.5) = 0.03125`, que
aguanta el 0.05. **Con «4 de 5» sería 0.1875 y el criterio NO estaría listo** — lo escribo porque
ese descuido ya anuló un estudio entero de este proyecto (prerregistro 60).

### E — EL MOVIMIENTO LE GANA AL MISMO PESO BARAJADO — **la que puede fallar en mi contra**
Al grosor **1**, el R² del `Pixel` con peso de movimiento supera el del **peso barajado** en
**5 de 5** semillas. `P = 0.03125`.
**Si el peso barajado ayuda igual, el hallazgo no es «ponderar por movimiento» sino «ponderar», y el
bloque pierde lo que lo hacía publicable.** Ésta es la más importante de las seis.

### F — EL RIESGO DECLARADO: 64×64
32×32 está **por debajo de todo lo publicado** (mínimo 64×64). Se añaden **dos** puntos a 64×64,
grosores **1 y 2**, con las mismas cinco semillas. Criterio: **el signo del efecto se mantiene** —el
R² del `Pixel` sube del grosor 1 al 2—. Si a 64×64 se invierte, la curva es un artefacto de la
resolución y **el bloque no es publicable**.
**Con dos puntos NO se afirma una curva a 64×64: sólo el signo.**

**Las arquitecturas a 64×64 hay que reparametrizarlas** —las de `ojos_keypoint` llevan `32*8*8`
soldado, que supone 32×32—. Se escriben **en el módulo nuevo** y la Regla 31 comprueba, como control
positivo, que **a 32×32 tienen el mismo número de parámetros y la misma forma de latente** que las
importadas. Si no coinciden, el punto de 64×64 no sería comparable y no se reporta.

---

## 4. CUÁNDO SE ABANDONA, CON NÚMERO

**Si al grosor 1 el R² del `Pixel` con MSE plano ya pasa de 0.60**, no hay caso delgado que arreglar
—el codificador ya ve el brazo fino— y el estudio se declara abandonado sin conclusión sobre el
grosor. **0.60, no 0.55.**

---

## 5. LO QUE NO SE AFIRMA

- **Nada sobre el universo.** Escenas sintéticas que dibujo yo, con la verdad puesta por mí.
- **No se afirma que ponderar por movimiento sea la mejor pérdida.** Se mide si gana al MSE plano y
  al mismo peso barajado, nada más.
- **No se afirma que el efecto se mantenga a resoluciones de verdad.** Hay **dos** puntos a 64×64 y
  con dos puntos sólo se habla del signo.
- **No se afirma que el R² lineal mida «entender»**. Mide qué se recupera linealmente del latente.
- **Cinco semillas son pocas**, y por eso los criterios D, E y F exigen **5 de 5** y no mayorías.
- **No se reclama originalidad sobre la pérdida ponderada**: ponderar una reconstrucción por
  movimiento o por saliencia está publicado. **Lo que parece no estar medido es que la pérdida por
  píxel subpondere objetos delgados de forma cuantificable, y eso es lo que la curva mide.**
  Verificarlo es del bloque 10 y **no se reclama nada hasta entonces**.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 6. FIRMA

Constancia de lectura previa dejada con `python3 disciplina.py --antes grosor` el 11-dic-2026, con
el catálogo en **32 errores**. El módulo pasará `python3 metodo.py --modulo grosor` o no se corre.
