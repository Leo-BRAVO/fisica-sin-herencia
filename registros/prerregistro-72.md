# PRERREGISTRO 72 — ADOPTAR LA κ EQUILIBRADA: ¿rompe lo que funciona, rescata lo que se aborta, y la distingue algo de subir el tope?

**Firmado el 11 de diciembre de 2026, ANTES de escribir una línea de `codigo/equilibrio.py`.**
**Bloque 12 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**
**Lo autoriza la firma 5 del director del 11-dic-2026 (`registros/FIRMAS-02-DICIEMBRE.md`).**

---

## 1. LA PREGUNTA, Y POR QUÉ ESTE BLOQUE VA ANTES DE LOS DEMÁS

El bloque 3a (INFORME-78) midió que **el número de condición crudo no es invariante a unidades**: en
el mundo amortiguado, cambiar la unidad de tiempo lo lleva de 2.06 a 165431792.5, y a partir de
β = 1000 la guarda de `sindy4` aborta corridas que a β = 1 pasaban. El bloque 4 (INFORME-81) midió
**el precio en un caso concreto**: `caida_con_roce` abortada en **15 de 15** semillas por un factor
de **1.46** sobre el tope de 1e6, con κ cruda mediana **1459290.0** y κ equilibrada mediana
**864.625**. **Equilibrada, ninguna de las 45 corridas habría abortado.**

**Por eso este bloque va antes del 6 al 10:** cada bloque que corra sin el arreglo paga el mismo
precio, y ese precio ya está medido.

**Las cuatro preguntas:**
1. ¿Adoptar la guarda equilibrada **rompe** lo que hoy funciona?
2. ¿**Rescata** lo que hoy se aborta?
3. ¿Sigue **callando** donde no hay nada que hallar?
4. **¿La distingue algo de la línea base tonta —subir el tope y no tocar nada más—?**

**La cuarta es la que puede reprobar la recomendación que yo mismo firmé**, y por eso está aquí.

---

## 2. EL MONTAJE

- **`sindy4.py` NO se edita** y **`unidades.py` NO se edita**: los dos están sellados y editarlos
  dejaría irreproducibles sus actas. De `unidades` se **importan** `equilibrar`, `kappa`,
  `kappa_de_diseno`, `reunidades`, `TOPE`, `TOPE_TONTO`, `AMPLITUDES` y `BETAS`.
- **Las tres guardas, iguales que en el prerregistro 67:**
  - **ACTUAL** — κ **cruda** contra 1e6. La de hoy.
  - **TONTA** — κ **cruda** contra 1e16. **La línea base tonta: subir el tope y no tocar nada más.**
  - **EQUILIBRADA** — κ **equilibrada por normas de columna** contra 1e6. La propuesta. Se aplica
    **desde fuera**: si pasa, se llama al motor con el tope en infinito para que su propia guarda no
    vuelva a decidir.
- **Lo único que se reescribe son las tres líneas del despacho de guarda**, porque
  `unidades.ve_la_ley` devuelve un booleano sobre **la ley del oscilador** y este bloque necesita
  **el soporte** de dos sistemas distintos. **Control positivo obligatorio:** en el `oscilador`, mi
  envoltorio y `unidades.ve_la_ley` deben coincidir en **las 15 semillas × 3 guardas = 45
  corridas**. Si no coinciden, el envoltorio cambia algo y el bloque no vale.
- **Dos sistemas**, los del bloque 4, de `escala.py` (sellado):
  - `oscilador` — **el que hoy funciona**, con κ cruda ~9. Aquí la guarda no debería activarse
    nunca: es el caso de **no romper**.
  - `caida_con_roce` — **el que hoy se aborta**, κ cruda 1.46e6. Es el caso de **rescatar**.
- **Verdad para JUZGAR, nunca para buscar:** `oscilador` → `dx/dt = {v}`, `dv/dt = {x, v}`;
  `caida_con_roce` → `dx/dt = {v}`, `dv/dt = {1, v}`. Las dos **dentro** del diccionario de seis
  piezas, así que ninguna guarda puede fallar por una razón ajena (error nº4).
- **Recuperación exacta:** el soporte declarado es **igual** al verdadero en las dos ecuaciones.
  Callar cuenta como fallo. Es la misma medida dura del bloque 4.
- **Barrido de unidades:** los seis β de `unidades` — 1, 10, 100, 300, 1000, 10000.
- **Semillas, quince frescas:** 853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937,
  941, 947. La más alta usada antes es 839.
- **El control negativo:** la señal casi constante del INFORME-54, con las cinco amplitudes de
  `unidades.AMPLITUDES`. **No hay ley que hallar, así que cualquier ley declarada es una
  alucinación.**

---

## 3. LOS CRITERIOS, CONGELADOS

### A — NO ROMPE LO QUE FUNCIONA, **con tolerancia cero**
En `oscilador`, y **en cada uno de los seis β**, la guarda equilibrada recupera **al menos tantas**
semillas como la actual. **Si pierde una sola, no se adopta tal cual.**
**Predicción:** empate exacto, porque allí κ cruda ~9 y ninguna de las dos guardas debería
activarse. **Puede fallar:** si equilibrar cambia algo donde no debería, hay un efecto secundario
que no entiendo y hay que entenderlo antes de adoptar nada.

### B — RESCATA LO QUE SE ABORTA, en dos mitades
- **B1, el efecto de la guarda:** en `caida_con_roce` a β = 1, la **actual** aborta en **15 de 15** y
  la **equilibrada** en **0 de 15**. `P(X ≥ 15 | 15, p=0.5) = 3.0517578125e-05`.
- **B2, el efecto en el resultado:** la equilibrada recupera **≥ 1 de 15** donde la actual recupera
  **0**. **Y lo digo claro: B2 no tiene valor estadístico** —«al menos una de quince» lo pasa casi
  cualquier cosa bajo p = 0.5— y **es una réplica**: el bloque 4 ya midió 2 de 15 con otras
  semillas. Está aquí para que la réplica conste, no como prueba.

### C — CONTROL NEGATIVO: SIGUE CALLANDO DONDE NO HAY NADA
Sobre la señal casi constante, la equilibrada declara **cero** leyes en las **15 × 5 = 75**
corridas. **Si declara una sola, NO SE ADOPTA:** una guarda que deja hablar sobre ruido plano es
peor que la que teníamos. `P(X ≥ 75 | 75, 0.5)` es astronómicamente pequeño, pero lo que importa
aquí **no es la probabilidad: es que un solo fallo basta.**

### D — ¿LA DISTINGUE ALGO DE SUBIR EL TOPE? — **la que puede reprobar mi propia recomendación**
Se cuentan las corridas en que la **equilibrada** y la **tonta** dan **veredictos distintos**, sobre
los dos sistemas × seis β × quince semillas, **más** las 75 de señal plana.

**Si el conteo es CERO, se declara en el acta que los datos NO justifican preferir la guarda
equilibrada a subir el tope**, y la adopción queda sin apoyo empírico aunque tenga mejor argumento
teórico. **El INFORME-78 ya midió que empatan en su barrido** —aciertos por β: tonta
`[7,7,7,7,7,7]`, equilibrada `[7,7,7,7,7,7]`— así que **esperar un cero es lo razonable y sería un
resultado en contra de lo que recomendé.**

### E — LA INVARIANCIA, que es la razón de ser — **y NO distingue a las dos candidatas**
Bajo el barrido de β, el número de semillas que recuperan debe ser **el mismo en los seis β** para
la equilibrada, en los dos sistemas. La **actual** ya se sabe que falla esto (INFORME-78:
`[7,7,7,7,0,0]`).
**Y lo escribo para no vender humo: la tonta también pasa E**, porque un tope de 1e16 no se activa
casi nunca. **E demuestra que la actual está mal, no que la equilibrada sea mejor que la tonta.**

---

## 4. CUÁNDO SE ABANDONA, CON NÚMERO

**Si en `oscilador` la equilibrada pierde una sola semilla respecto a la actual, en cualquiera de
los seis β**, el estudio se para y **la adopción se declara no justificada**. Una, no dos.

---

## 5. LO QUE NO SE AFIRMA

- **Nada sobre el universo.** Dos simuladores con su ley escrita por mí.
- **No se afirma que la guarda equilibrada sea la correcta**, sólo si rompe, rescata, calla, y si
  algo la distingue de subir el tope.
- **No se afirma que el rescate de `caida_con_roce` sea grande.** El bloque 4 midió que, quitado el
  tope, ese sistema pasa de 0 a **2 de 15**: **el tope era UNA causa, no LA causa**, y la otra sigue
  sin medir.
- **El criterio A no puede probar que no haya efectos secundarios en sistemas que no medimos.** Son
  dos sistemas.
- **No se reclama originalidad.** Equilibrar una matriz por normas de columna antes de mirar su
  número de condición es un lugar común del álgebra numérica. **Lo único propio sería haber medido
  el precio de no hacerlo en un buscador de leyes, y verificarlo es del bloque 10.**
- **Nodos con experimento físico propio: 0 de 4.**

---

## 6. FIRMA

Constancia de lectura previa dejada con `python3 disciplina.py --antes equilibrio` el 11-dic-2026,
con el catálogo en **32 errores**. El módulo pasará `python3 metodo.py --modulo equilibrio` o no se
corre. **`sindy4.py` y `unidades.py` no se tocan.**
