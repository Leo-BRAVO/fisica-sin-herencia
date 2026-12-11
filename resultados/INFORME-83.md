# INFORME-83 — ACTA DEL PRERREGISTRO 72: la guarda de hoy está demostrablemente mal, y lo que el barrido NO puede decir es que la equilibrada sea mejor que subir el tope

**11 de diciembre de 2026. Dos sistemas × seis unidades de tiempo × quince semillas frescas × tres
guardas, más 225 corridas de señal casi constante. Semillas 853…947.**
**Bloque 12 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**
**Lo autorizó la firma 5 del director del 11-dic-2026.**

Módulo: `equilibrio.py`. Datos: `resultados/p72-equilibrio/medida.json`. Prerregistro:
`registros/prerregistro-72.md`.

**VEREDICTO, con las palabras del archivo de datos:** `A_aprueba: true`, `B1_aprueba: true`,
`C_aprueba: true`, `E_aprueba: true` — y **`B2_aprueba: false`**, **`D_aprueba: false`** con
`D_corridas_en_que_discrepan_equilibrada_y_tonta: 0`.

**EL CRITERIO D REPRUEBA EXACTAMENTE COMO ESCRIBÍ QUE PODÍA REPROBAR, Y REPRUEBA EL APOYO EMPÍRICO
DE MI PROPIA RECOMENDACIÓN.**

---

## 1. EL BARRIDO ENTERO

Semillas de 15 que recuperan **exacto** el soporte verdadero, y entre paréntesis cuántas aborta la
guarda antes de opinar:

| sistema | guarda | β=1 | β=10 | β=100 | β=300 | β=1000 | β=10000 |
|---|---|---|---|---|---|---|---|
| `oscilador` | **actual** | 7 (0) | 7 (0) | 7 (0) | 7 (0) | **0 (15)** | **0 (15)** |
| `oscilador` | tonta | 7 (0) | 7 (0) | 7 (0) | 7 (0) | 7 (0) | 7 (0) |
| `oscilador` | **equilibrada** | 7 (0) | 7 (0) | 7 (0) | 7 (0) | 7 (0) | 7 (0) |
| `caida_con_roce` | **actual** | 0 (**15**) | 0 (**15**) | 0 (**15**) | 0 (**15**) | 0 (**15**) | 0 (**15**) |
| `caida_con_roce` | tonta | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| `caida_con_roce` | **equilibrada** | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |

**Y las alucinaciones sobre señal casi constante, donde no hay ley que hallar: CERO de 75 para las
tres guardas.** El control negativo lo pasan todas.

---

## 2. LO QUE QUEDA PROBADO SIN DISCUSIÓN: LA GUARDA DE HOY ESTÁ MAL

La guarda actual —κ **cruda** contra 1e6— hace dos cosas que no debería hacer ninguna:

1. **Tira 15 de 15 semillas del `oscilador` a partir de β=1000**, sobre un sistema que a β=1 maneja
   perfectamente. **La física es la misma; lo único que cambió es la unidad de tiempo.** Esto
   replica el INFORME-78 con semillas nuevas: allí los aciertos por β fueron `[7,7,7,7,0,0]`, aquí
   exactamente los mismos.
2. **Aborta `caida_con_roce` en las 90 corridas**, los seis β incluidos, por un factor de 1.46 sobre
   el tope.

**La equilibrada no pierde una sola semilla en ninguno de los seis β** (`A_aprueba: true`, con
tolerancia cero declarada) **y aborta cero veces donde la actual abortaba todo** (`B1_aprueba: true`,
`P(X ≥ 15 | 15, 0.5) = 3.0517578125e-05`).

---

## 3. LO QUE EL CRITERIO D DICE, Y ES CONTRA MÍ

**En las 255 corridas medidas —2 sistemas × 6 β × 15 semillas, más 75 de señal plana— la guarda
equilibrada y la línea base tonta NO discrepan NI UNA VEZ.** `D_corridas_en_que_discrepan: 0`.

El prerregistro escribió, **antes de correr**, qué significaría ese cero:

> *«Si el conteo es CERO, se declara en el acta que los datos NO justifican preferir la guarda
> equilibrada a subir el tope, aunque tenga mejor argumento teórico.»*

**Lo declaro:** sobre lo medido aquí, **subir el tope a 1e16 y no entender nada del problema funciona
exactamente igual que equilibrar.** Las dos arreglan el defecto de la actual, y el barrido **no
puede distinguirlas**. El criterio E —que el veredicto no cambie con las unidades— **tampoco las
distingue**, y eso ya estaba escrito en el prerregistro para no venderlo como ventaja: un tope de
1e16 no se activa casi nunca.

---

## 4. EL RESCATE NO SE REPLICA — y corrige al bloque 4

`B2_aprueba: false`. El criterio pedía que la equilibrada recuperase **≥ 1 de 15** en
`caida_con_roce` donde la actual recupera 0. **Recupera 0 de 15.**

**El bloque 4 midió 2 de 15 con las semillas 709…811 y aquí, con las semillas 853…947, sale 0.** Es
decir: **aquel 2 de 15 estaba dentro del ruido y no replica.** Lo escribo porque fue un número que
yo mismo cité como «el tope era UNA causa, no LA causa» — y sigue siendo cierto que el tope no era
la causa, pero **ahora es más fuerte: quitar el tope no rescata nada medible en ese sistema.**

El prerregistro ya declaraba que **B2 no tiene valor estadístico** —«al menos 1 de 15» lo pasa casi
cualquier cosa bajo p=0.5, `P(X ≥ 1 | 15, 0.5) = 0.9999694824`— y estaba ahí para que la réplica
constase. **Constó, y salió en contra.**

---

## 5. ENMIENDA 1 — DÓNDE SÍ SE DISTINGUEN, MEDIDO DESPUÉS Y DECLARADO COMO TAL

**Medido después de ver que D salió cero. NO es un criterio y NO rescata ninguno: el apoyo empírico
del barrido para preferir la equilibrada sigue siendo nulo.** Lo que esto mide es si la diferencia
existe **en principio**, sobre tres matrices **construidas a mano** —no son datos de Diego y no
afirman nada sobre él— que separan las tres situaciones que una guarda de condición debe distinguir.

| caso | κ cruda | κ equilibrada | **actual** | **tonta** | **equilibrada** |
|---|---|---|---|---|---|
| **A** columna repetida (degeneración exacta) | 1.52349e+16 | 1.59176e+16 | caza | **caza** | caza |
| **B** colinealidad real, columnas ya bien escaladas | 1.83833e+08 | 1.83833e+08 | caza | **NO caza** | **caza** |
| **C** sólo un cambio de unidades, columnas independientes | 1.11613e+12 | 1.18674 | **caza (falso positivo)** | NO caza | NO caza |

**Las tres filas dicen tres cosas distintas:**

- **El caso B es el que importa, y es el que el barrido nunca produjo.** Con las columnas **ya bien
  escaladas** no hay nada que equilibrar, así que κ cruda y κ equilibrada coinciden (1.83833e+08) —
  y **la tonta no la caza, porque 1.8e8 está muy por debajo de su tope de 1e16**. Una colinealidad
  real pasaría desapercibida.
- **El caso C es el defecto de la actual, en su forma más pura:** un cambio de unidades sin ninguna
  degeneración, y la actual lo aborta. Las otras dos, correctamente, no.
- **El caso A las pasa todas**, y la tonta la caza **por un factor de 1.52** sobre su tope. Es decir:
  **la tonta acierta el caso A por un margen que depende de la precisión del float, no de ningún
  principio.** Si la degeneración fuera algo menos extrema, caería en el caso B y la perdería.

> **La conclusión honesta, y es más fina que «adoptemos la equilibrada»:** de las tres guardas, **la
> equilibrada es la única que acierta los tres casos**. Pero eso está medido sobre matrices que
> **construí yo para separarlos**, no sobre corridas del proyecto — y **en 255 corridas del proyecto
> la tonta hizo exactamente lo mismo.**

---

## 6. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Dos simuladores con su ley escrita por mí, más tres matrices que
  construí a mano.
- **No se afirma que los datos justifiquen preferir la equilibrada a subir el tope.** `D` reprueba y
  eso es el resultado, no un matiz.
- **No se afirma que la equilibrada rescate `caida_con_roce`.** Recupera 0 de 15, y el 2 de 15 del
  bloque 4 **no replica**.
- **El criterio A no puede probar que no haya efectos secundarios en sistemas que no medimos.** Son
  dos sistemas.
- **La ENMIENDA 1 no es evidencia del barrido.** Es un argumento de principio con números, sobre
  casos que elegí **sabiendo lo que quería separar**. Es exactamente la clase de construcción que
  este proyecto obliga a declarar, y queda declarada.
- **No se reclama originalidad.** Equilibrar por normas de columna antes de mirar el número de
  condición es un lugar común del álgebra numérica. Lo único propio sería haber medido el precio de
  no hacerlo en un buscador de leyes, y **verificarlo es del bloque 10**.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 7. LA PREGUNTA QUE ABRE (Regla 18)

> **¿Hay en el repositorio alguna corrida real que caiga en el caso B?** La ENMIENDA 1 muestra que
> la guarda tonta pierde una colinealidad real con las columnas bien escaladas, y que la equilibrada
> la caza. Pero **en 255 corridas de este proyecto no apareció ni un caso así**, y si no aparece
> nunca, la diferencia entre las dos candidatas es teórica y la decisión debería tomarse por
> simplicidad y no por desempeño. **Lo que haría falta medir:** el κ equilibrado de **todas** las
> matrices de diseño que el proyecto ha construido, buscando cuántas caen entre 1e6 y 1e16 **con
> las columnas ya escaladas**. Es mecánico y **no lo he hecho.**

---

## 8. LO QUE LE TOCA AL DIRECTOR

1. **Su firma 5 autorizó adoptar la κ equilibrada, y este acta le da el resultado completo: la
   guarda de hoy está demostrablemente mal, la equilibrada la arregla, y los datos NO la distinguen
   de subir el tope.** La decisión de adoptarla pasa a ser **por argumento y no por medida**, y el
   argumento está en el cuadro del §5: es la única de las tres que acierta los tres casos. **Si
   usted prefiere la opción simple —subir el tope— los datos la respaldan igual de bien.** No lo
   decido yo, y no he cambiado nada en `sindy4.py`.
2. **El 2 de 15 del bloque 4 no replica.** Si alguna conclusión suya dependía de él, deja de
   sostenerse.
