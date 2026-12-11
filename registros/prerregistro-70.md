# PRERREGISTRO 70 — CP=3 NO ES UN CORTE CON SIGNIFICADO, Y HAY UN SEGUNDO ESTADÍSTICO QUE YA PAGAMOS

**Firmado el 11 de diciembre de 2026, ANTES de escribir una línea de `codigo/cp.py`.**
**Bloque 4 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**

---

## 1. LA PREGUNTA, Y EL ERROR MÍO QUE LA ABRE

`sindy4.py` decide qué términos entran en una ley con la **Presencia de Coeficiente**,
`CP = |μ(ξ)| / σ(ξ)` sobre los 200 remuestreos del bootstrap, y un piso congelado en **3.0**.

**El prerregistro 47 §2.1 lo escribió así:** *«un peso solo entra si está a **tres desviaciones o
más de cero**»*. **Esa frase es más de lo que la evidencia sostiene, y el error es mío.** «Tres
desviaciones» invoca una distribución de muestreo con un nulo conocido —la regla de las tres sigmas
de una normal— y el cociente entre la media y la desviación de un bootstrap **no es ese
estadístico**: no tiene distribución nula conocida, no es una t, y su valor crece con cualquier cosa
que reduzca la dispersión entre remuestreos, incluida la degeneración. El piso 3.0 es una
convención, y la investigación 02 encontró que **el trabajo que propone el nombre usa umbrales de
0.3–0.4 y sus autores admiten que no es principiado**.

**Y ya tenemos un dato propio en contra:** el INFORME-58 midió que en el oscilador amortiguado
**el término de amortiguamiento VERDADERO tiene CP 2.5, justo por debajo del piso**. El piso de 3.0
tira un término real. Ese acta ya dijo *«no se afirma que el piso de CP de 3.0 sea correcto»*, pero
nadie midió la curva.

**Las tres preguntas de este estudio:**
1. ¿Cómo es la **curva de recuperación exacta frente al piso de CP**, y hay un nivel mejor que 3?
2. ¿Aporta algo la **frecuencia de inclusión** del bootstrap —que ya calculamos y tiramos— o es una
   copia de CP?
3. ¿Le gana cualquiera de los dos estadísticos a una **línea base tonta y favorecida**?

---

## 2. EL MONTAJE

- **Sistemas:** los dos de `escala.py`, que está **sellado** y no se edita: `oscilador`
  (`dv/dt = −0.9x − 0.05v`, término débil real) y `caida_con_roce` (`dv/dt = 1.0 − 0.35v`, con
  término constante). Sus leyes verdaderas están **dentro** del diccionario de seis piezas, así que
  ninguna regla puede fracasar por una razón ajena a este estudio (error nº4).
- **Verdad para JUZGAR, nunca para buscar:** `oscilador` → `dx/dt = {v}`, `dv/dt = {x, v}`;
  `caida_con_roce` → `dx/dt = {v}`, `dv/dt = {1, v}`.
- **Semillas, quince frescas:** 709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797,
  809, 811. La más alta usada antes en este repositorio es 701 (prerregistro-69).
- **Tres niveles de ruido relativo:** **0.002** (el de la casa), **0.01** y **0.05**.
- **Rejilla de CP, once niveles:** 0.5, 1.0, 1.5, 2.0, 2.5, **3.0**, 4.0, 5.0, 6.0, 8.0, 10.0.
- **`sindy4.py` NO se edita.** No hace falta: su `descubrir` ya acepta `piso_cp` como argumento, así
  que la curva se mide **sobre el motor de verdad**, no sobre una copia mía.
- **Recuperación exacta** = el soporte declarado es **igual** al verdadero en las **dos** ecuaciones.
  Ni un término de más ni uno de menos. Callar cuenta como fallo.

### El segundo estadístico, definido antes de verlo
**Frecuencia de inclusión** = la fracción de los 200 remuestreos en que `|peso| ≥ PISO_PESO`. Sale
del **mismo** bootstrap que CP, así que **no cuesta ni un cálculo más**: hoy se computa y se tira.
**No es circular**: no mira CP. Umbral congelado: **0.8**.

### La línea base tonta, y está FAVORECIDA a propósito
**Quedarse con los *k* términos de mayor magnitud absoluta, con *k* = el número de términos de la
ley verdadera, dado de regalo.** Es tonta porque no mira consistencia ninguna, y **favorecida**
porque se le dice cuántos términos buscar, que es justo lo que los dos estadísticos tienen que
averiguar solos. Si aun así empata, los estadísticos no compran nada.

---

## 3. LOS CRITERIOS, CONGELADOS

### A — HAY UN PISO MEJOR QUE 3, Y ESTÁ POR DEBAJO
Sobre `oscilador` al ruido 0.002, la recuperación exacta con piso **2.0** será **estrictamente
mayor** que con piso **3.0**, por al menos **4 de 15** semillas.
**Puede fallar en mi contra:** si el término débil se pierde igualmente por el **piso de peso**
(`PISO_PESO = 0.01`), bajar CP no cambiará nada y mi diagnóstico del INFORME-58 estaba incompleto.

### B — LA CURVA TIENE FORMA, Y CP=3 NO ES EL ÚNICO MÁXIMO
Se reportan las **once** tasas por sistema y por nivel de ruido. Congelado:
- **B1:** la curva **no es plana**: hay dos niveles que difieren en **≥ 4 de 15** semillas, en al
  menos un sistema y un nivel de ruido. Si fuera plana, CP no decide nada y el piso es decorativo.
- **B2:** **CP = 3.0 no es el máximo único** en los seis pares (2 sistemas × 3 ruidos). **Si lo
  fuera en los seis, mi queja de que el piso no es principiado quedaría desmentida por los datos y
  habría que escribirlo tal cual.**

### C — EL SEGUNDO ESTADÍSTICO APORTA, Y PUEDE NO APORTAR
- **C1:** la frecuencia de inclusión con umbral 0.8 recupera exacto en **≥ 12 de 15** semillas del
  `oscilador` al ruido 0.002. **P(X ≥ 12 | 15, p=0.5) = 0.017578125.**
- **C2:** su soporte **discrepa** del de CP=3 en **al menos 1** de las **90** corridas (2 sistemas ×
  3 ruidos × 15 semillas). **Si nunca discrepa, es una copia de CP y no aporta nada**, y eso hay que
  decirlo igual.

### D — LOS ESTADÍSTICOS LE GANAN AL TONTO FAVORECIDO, O NO SIRVEN
Al ruido **0.05**, en al menos un sistema: la mejor de las dos reglas estadísticas acierta en
**≥ 12 de 15** y el tonto en **≤ 3 de 15**.
**P(X ≥ 12 | 15, 0.5) = 0.017578125** y **P(X ≤ 3 | 15, 0.5) = 0.017578125**, simétricos.
**Y lo digo claro: p = 0.5 es la convención de la casa para contar semillas, no el nulo verdadero
del brazo tonto.** No hay nulo limpio para «acertar la ley exacta por ranking de magnitud»; el tonto
es un **rival**, no una moneda, y lo que decide es la comparación, no su probabilidad.

### E — EL REGISTRO SE CORRIGE
El acta nombra **dónde** presenté CP=3 como un corte con significado —prerregistro 47 §2.1, la
frase «tres desviaciones o más de cero»— y lo corrige. **No se reescribe el prerregistro 47: está
firmado.** La parte mecanizable: una Regla 31 que exija que `cp.py` reporte **≥ 8 niveles** de CP y
que su veredicto **no** sea un corte único.

---

## 4. CUÁNDO SE ABANDONA, CON NÚMERO

**Si al ruido 0.002 ninguna de las tres reglas recupera exacto en más de 3 de 15 semillas en ningún
sistema**, el montaje no mide lo que dice medir —el motor no ve la ley ni en el caso fácil— y el
estudio se declara abandonado **sin conclusión sobre CP**. Tres, no cuatro.

---

## 5. LO QUE NO SE AFIRMA

- **Nada sobre el universo.** Dos simuladores con su ley escrita por mí.
- **No se afirma cuál es el piso correcto.** Se reporta la curva. **Mover `PISO_CP` en `sindy4.py`
  es cambiar un umbral prerregistrado después de ver datos, y eso está reservado al director.**
- **No se afirma que la frecuencia de inclusión sea mejor que CP.** Se mide si aporta y si discrepa.
- **La recuperación exacta es una medida dura y lo digo:** un término de más o de menos cuenta como
  fallo completo, así que las tasas serán bajas y **no son comparables con los R² de otros informes**.
- **No se reclama originalidad.** La selección por estabilidad con frecuencia de inclusión está
  publicada desde hace más de una década (Meinshausen y Bühlmann, selección por estabilidad), y la
  curva de recuperación frente a un umbral es lo que cualquiera haría. **Lo único que este bloque
  puede reclamar es haber medido el defecto de nuestro propio corte, y verificar si la formulación
  ya existe es del bloque 10.**
- **Nodos con experimento físico propio: 0 de 4.**

---

## 6. FIRMA

Constancia de lectura previa dejada con `python3 disciplina.py --antes cp` el 11-dic-2026, con el
catálogo en **32 errores**. El módulo pasará `python3 metodo.py --modulo cp` o no se corre.
