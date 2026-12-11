# PRERREGISTRO 73 — ¿EXISTE EL INVARIANTE O LO USA EL PREDICTOR? La brecha de uso, con ablación y nulo emparejado en norma

**Firmado el 11 de diciembre de 2026, ANTES de escribir una línea de `codigo/usa.py`.**
**Bloque 6 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**

---

## 1. LA PREGUNTA, Y EL ESTUDIO QUE RESUCITA

El INFORME-75 preguntó *«¿existe un invariante en el latente?»* y **quedó descartado por su propio
nulo**: el nulo por barajado encontró invariantes en **4 de 15** semillas, así que el buscador los
fabricaba. Aquel acta dejó escrito que **lo demostrado no era que no hubiera invariante, sino que
esa forma de buscarlo no servía.**

**La investigación 02 señala por qué la pregunta estaba mal planteada:** en 12 modelos el invariante
es decodificable con R² = 1.00 y **en la mitad es causalmente inerte**; la **decodificabilidad no
predice nada**, y la **brecha de uso** predice la exactitud fuera de distribución con r = +0.97.

**La pregunta correcta no es si la dirección existe: es si el predictor la USA.** Y eso se mide
**interviniendo**: se sobrescribe esa dirección en las activaciones y se mira si la predicción
empeora, **contra un nulo de dirección aleatoria emparejada en norma**.

---

## 2. EL MONTAJE

- **El mundo:** `simetria.mundo("oscilador", semilla)` — **cinco trayectorias** del oscilador **sin
  amortiguamiento**, de `simetria.py`, que está **SELLADO y no se edita**. Su invariante verdadero
  está declarado allí mismo como **verdad del simulador para juzgar desde fuera**: `x² + v²`.
- **El predictor:** una red de dos capas ocultas, `2 → h → h → 2`, que predice **el estado
  siguiente** a partir del actual. Con `h = 16` son unos 600 parámetros y con `h = 32` unos 2 400:
  **muy por debajo de los 100 000 que el bloque fija, y corre en CPU**.
- **Doce modelos: dos anchuras (16, 32) × seis semillas** (953, 967, 971, 977, 983, 991). La más
  alta usada antes es 947. **Dos anchuras y no una, para que la variación no sea sólo de
  inicialización.**
- **Juicio fuera de muestra**, 70% para ajustar y 30% para medir, como el resto de la casa.
- **El predictor NO recibe el invariante, ni la ecuación, ni ninguna pérdida propia.** Se entrena
  sólo con el error de predicción del estado siguiente. La Regla 31 lo comprueba leyendo el código.

### Las tres medidas, definidas antes de verlas
1. **DECODIFICABILIDAD.** Regresión **lineal** de las activaciones de la segunda capa oculta al
   invariante verdadero `x² + v²`, **fuera de muestra**. Su R² es la decodificabilidad. Lineal a
   propósito: si hiciera falta una red para sacar el invariante, no está representado como una
   dirección.
2. **ABLACIÓN DE LA DIRECCIÓN DE LA SONDA.** Se toma el vector de pesos de la sonda, se normaliza a
   `ŵ`, y en las activaciones se **sustituye su componente por la media**:
   `a' = a − ((a·ŵ) − media(a·ŵ))·ŵ`. Se mide cuánto sube el error de predicción.
3. **EL NULO EMPAREJADO EN NORMA.** Lo mismo con **veinte direcciones aleatorias unitarias**
   (semilla 10007), promediando. **Unitarias las dos, así que la norma está emparejada por
   construcción** y la Regla 31 lo comprueba.

**BRECHA DE USO** = (daño de ablar la sonda − daño medio de ablar al azar) / error base. Adimensional.

### Fuera de distribución, y por qué esta elección es exacta
**El oscilador sin amortiguamiento es LINEAL**, así que **escalar una trayectoria por 2 da otra
trayectoria verdadera del mismo sistema**, con energía cuatro veces mayor y fuera del rango de
entrenamiento. **No hay que integrar nada nuevo ni escribir física nueva**, y la Regla 31 lo
comprueba: el residuo en diferencias finitas de `2X` tiene que ser exactamente el doble del de `X`.

---

## 3. LOS CRITERIOS, CONGELADOS

### A — CONTROL POSITIVO: la dirección existe
La sonda decodifica el invariante con **R² ≥ 0.9** en al menos **10 de 12** modelos.
`P(X ≥ 10 | 12, p=0.5) = 0.019287109375`.
**Si no se decodifica, no hay dirección que sobrescribir y el estudio no puede empezar.**

### B — LA ABLACIÓN DE LA SONDA DAÑA MÁS QUE EL AZAR
En al menos **10 de 12** modelos, ablar la dirección de la sonda sube el error **más** que el
promedio de las veinte direcciones aleatorias. `P = 0.019287109375`.
**Puede fallar:** si ablar cualquier dirección daña igual, la dirección de la sonda no tiene nada
especial y la «brecha de uso» no mide uso.

### C — «DECODIFICABLE PERO INERTE» SE REPLICA
Al menos **1 de 12** modelos tiene **R² de la sonda ≥ 0.9** y **brecha de uso ≤ 0.05**.
**Si no hay ninguno, la afirmación central de la investigación 02 no se replica en nuestro
montaje**, y eso hay que escribirlo. **Umbral 0.05 congelado antes de mirar.**

### D — LA BRECHA PREDICE EL FUERA DE DISTRIBUCIÓN Y LA DECODIFICABILIDAD NO
Sobre los doce modelos, correlación de **Spearman** con la degradación fuera de distribución:
- **D1:** `ρ(brecha de uso, degradación OOD) ≥ 0.6`.
- **D2:** `|ρ(R² de la sonda, degradación OOD)| < ρ(brecha de uso, degradación OOD)`.
**Y el nulo se calcula, no se supone:** se permutan las etiquetas **10 000 veces** con semilla
declarada y se escribe la fracción de permutaciones que alcanzan la ρ observada. **Con doce puntos
una ρ grande por casualidad es perfectamente posible, y el número lo dirá.**
**La investigación 02 reporta r = +0.97. No espero replicar eso con doce modelos nuestros, y si sale
tan alto hay que desconfiar antes de celebrar.**

### E — LA LÍNEA BASE TONTA: el error DENTRO de distribución
Predecir la degradación OOD con el **error dentro** de distribución. Criterio:
`ρ(brecha de uso, OOD) > ρ(error dentro, OOD)`.
**Si el error dentro ya lo predice igual o mejor, la brecha de uso no aporta nada** y todo el
aparato de ablación sobra. **Ésta es la que puede dejar el bloque sin contenido.**

---

## 4. CUÁNDO SE ABANDONA, CON NÚMERO

**Si el criterio A falla** —menos de 10 de 12 modelos con R² ≥ 0.9— el estudio se para: sin
dirección decodificable no hay nada que ablar, y los criterios B a E medirían ruido. **Diez, no
nueve.**

---

## 5. LO QUE NO SE AFIRMA

- **Nada sobre el universo.** Un simulador lineal cuya ley escribí yo.
- **EL SISTEMA ES LINEAL, Y ESO LIMITA LA LECTURA.** Un predictor de un paso sobre un sistema lineal
  **no necesita representar la energía** para acertar. Así que **una brecha de uso pequeña es
  esperable**, y lo que el estudio mide no es «el predictor debería usar el invariante», sino **si
  la brecha, grande o pequeña, predice la degradación fuera de distribución.** Confundir las dos
  cosas sería el error nº4.
- **No se afirma que la ablación por la media sea la intervención correcta.** Es una de varias, y la
  única que se mide aquí.
- **Doce modelos son pocos para una correlación**, y por eso D lleva su nulo por permutación con el
  número escrito.
- **No se afirma nada sobre los latentes del INFORME-75.** Aquello se descartó por su nulo y sigue
  descartado: este bloque no lo rescata, **hace otra pregunta**.
- **No se reclama originalidad.** La ablación direccional con nulo emparejado en norma está
  publicada y es de donde sale este diseño; la propia investigación 02 la cita. **Lo único que este
  bloque puede reclamar es haberla aplicado a nuestro montaje, y verificarlo es del bloque 10.**
- **Nodos con experimento físico propio: 0 de 4.**

---

## 6. FIRMA

Constancia de lectura previa dejada con `python3 disciplina.py --antes usa` el 11-dic-2026, con el
catálogo en **32 errores**. El módulo pasará `python3 metodo.py --modulo usa` o no se corre.
**`simetria.py` no se toca.**
