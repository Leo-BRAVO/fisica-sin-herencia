# INFORME-81 — ACTA DEL PRERREGISTRO 70: ningún piso fijo de CP puede ser el correcto, y el rival tonto nos gana

**11 de diciembre de 2026. Dos sistemas × tres niveles de ruido × once pisos de CP × quince
semillas frescas, más dos brazos rivales. Semillas 709…811.**
**Bloque 4 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**

Módulo: `cp.py`. Datos: `resultados/p70-cp/medida.json`. Prerregistro:
`registros/prerregistro-70.md`.

**VEREDICTO, con las palabras del archivo de datos:** `A_aprueba: false`,
`B1_la_curva_no_es_plana: true`, `B2_cp3_es_maximo_unico_en_los_seis: false`, `C1_aprueba: false`,
`C2_aprueba: true` con `C2_corridas_en_que_discrepa_de_cp3: 34`, `D_aprueba: false`,
`E_aprueba: true`.

**TRES DE SIETE SUBCRITERIOS REPRUEBAN, UNO DE ELLOS MI PREDICCIÓN PRINCIPAL Y EN LA DIRECCIÓN
CONTRARIA. Y el hallazgo que queda no es el que el bloque iba a buscar: es peor.**

---

## 1. LA CURVA, QUE ES EL ENTREGABLE

Semillas de 15 que recuperan **exacto** el soporte verdadero (ni un término de más ni uno de menos;
callar cuenta como fallo):

| `oscilador` | 0.5 | 1 | 1.5 | 2 | 2.5 | **3** | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ruido 0.002 | 2 | 2 | 2 | 2 | 5 | **6** | 8 | 14 | 15 | 15 | 15 |
| ruido 0.01 | 0 | 0 | 1 | 3 | 2 | **4** | 0 | 0 | 0 | 0 | 0 |
| ruido 0.05 | 0 | 0 | 0 | 0 | 0 | **0** | 0 | 0 | 0 | 0 | 0 |

| `caida_con_roce` | los once pisos, los tres ruidos |
|---|---|
| recuperación exacta | **0 de 15 en las 33 celdas** |

---

## 2. EL CRITERIO A REPRUEBA, Y REPRUEBA AL REVÉS DE LO QUE PREDIJE

Predije, apoyándome en el INFORME-58 —que midió el amortiguamiento **verdadero** del oscilador con
CP 2.5, justo por debajo del piso—, que bajar el piso a **2.0** recuperaría **más** que 3.0 por al
menos 4 de 15 semillas.

**Salió al contrario: `A_margen_de_piso2_sobre_piso3_en_oscilador_facil: -4`.** El piso 2.0 recupera
**2 de 15** y el 3.0 recupera **6 de 15**.

**Mi diagnóstico estaba incompleto y la dirección era la equivocada.** Bajar el piso no rescata el
término débil: **deja entrar términos falsos**. El fallo típico del oscilador a piso bajo es
`dx/dt = {v, x}` — una `x` espuria metida en la identidad cinemática, que no tiene nada que
descubrir. **El problema de CP=3 no es que sea demasiado estricto: es que es demasiado permisivo.**
Subiendo a 6, 8 o 10 la recuperación es **15 de 15**.

---

## 3. EL HALLAZGO QUE NO IBA A BUSCAR: NINGÚN PISO FIJO PUEDE SER EL CORRECTO

El bloque preguntaba *«¿es 3 el piso correcto?»*. **La respuesta medida es que la pregunta está mal
hecha.**

- A ruido **0.002** los mejores pisos son **6, 8 y 10**, con 15 de 15.
- A ruido **0.01** el mejor es **exactamente 3**, con 4 de 15 — y **a partir de 4 se desploma a cero**.
- A ruido **0.05** ningún piso recupera nada.

**El óptimo se mueve con el ruido, y el motor no sabe cuánto ruido tiene.** Subir el piso a 6 para
ganar el caso limpio **destruiría el caso de ruido medio**, que es el único donde 3 es el máximo
único (`B2_maximos_por_sistema_y_ruido`: `mejores: ['3']` sólo en `oscilador` a 0.01).

**Luego el defecto no es el valor 3. El defecto es que el piso sea FIJO.** Eso es una afirmación más
fuerte que la de la investigación 02 —*«sus autores admiten que no es principiado»*— y la sostienen
nuestros propios números.

**Y por eso NO muevo `PISO_CP` en `sindy4.py`.** No sólo porque mover un umbral prerregistrado
después de ver datos esté reservado al director: **porque los datos dicen que mover el número no
arregla nada.** Editar `sindy4.py` además mataría su sello y dejaría irreproducibles las más de 67
corridas hechas con él. Lo que los datos apoyan —un piso que **no** sea un número fijo, elegido por
un procedimiento declarado que no mire la respuesta— **es un estudio con su propio prerregistro**,
no una edición.

---

## 4. LO QUE MÁS DUELE: EL RIVAL TONTO Y FAVORECIDO NOS GANA

El rival no mira consistencia ninguna: **se queda con los *k* términos de mayor magnitud absoluta**,
con *k* **regalado** de la ley verdadera. Es tonto, y está favorecido a propósito, porque sabe
cuántos términos buscar — que es justo lo que los dos estadísticos tienen que averiguar solos.

| `oscilador` | mejor piso de CP | frecuencia de inclusión (0.8) | **tonto favorecido** |
|---|---|---|---|
| ruido 0.002 | 15 | 9 | **15** |
| ruido 0.01 | 4 | 0 | **6** |
| ruido 0.05 | 0 | 0 | **2** |

**El tonto empata en el caso limpio y gana en los dos niveles de ruido altos: 6 contra 4, y 2 contra
0.** `D_aprueba: false` — el criterio exigía que el mejor estadístico sacara ≥ 12 de 15 y el tonto
≤ 3 al ruido duro; al ruido 0.05 **el mejor estadístico saca 0 y el tonto saca 2**.

**Lo que esto NO dice:** que el ranking de magnitudes sea mejor que CP en el problema real. No lo es,
porque **el regalo es el problema entero**: nadie le dice al motor cuántos términos tiene la ley.
**Lo que sí dice, y hay que decirlo:** todo el aparato de bootstrap —200 remuestreos por corrida—
no compra, en lo medido aquí, nada que el regalo de un solo número no comprara más barato. **Afinar
el piso de CP es pulir una regla que un ranking de magnitudes ya domina en cuanto se le da ese
número.**

---

## 5. EL SEGUNDO ESTADÍSTICO: NO ES UNA COPIA, Y ES PEOR

La frecuencia de inclusión —fracción de los 200 remuestreos en que `|peso| ≥ PISO_PESO`, del
**mismo** bootstrap que CP, así que **no cuesta un cálculo más**— con umbral 0.8:

- **`C1_aprueba: false`**: saca **9 de 15** en el oscilador limpio, por debajo del umbral de 12
  congelado antes. (`P(X ≥ 12 | 15, 0.5) = 0.017578125`.)
- **`C2_aprueba: true`**: **discrepa del soporte de CP=3 en 34 de las 90 corridas.** No es una copia
  de CP: mide otra cosa. Pero mide otra cosa **peor**.
- Ejemplo de discrepancia (semilla 751, ruido 0.002): CP=3 declara `dx/dt = {v, x}` —con la `x`
  espuria— y la frecuencia declara `dx/dt = {v}`, que es **lo correcto**. En otras discrepa al
  revés. No hay un patrón que la salve.

---

## 6. ENMIENDA 1 Y ENMIENDA 2 — MEDIDAS DESPUÉS DE CORRER, Y ME CORRIGEN A MÍ

**Las dos se añadieron al módulo después de ver los datos, y se dice. NO entran en ningún criterio y
NO rescatan ninguno de los tres reprobados.** Se añadieron **al módulo** y no a un guion de usar y
tirar para que el diagnóstico sea reproducible desde el repositorio, y **LA PUERTA se volvió a
correr en el mismo commit** (lo que exige el error nº24).

**Por qué los quince ceros de `caida_con_roce`.** La ENMIENDA 1 localizó la muerte: **las guardas
previas**, en 15 de 15 semillas. La ENMIENDA 2 midió cuál:

| `caida_con_roce` | κ **cruda**, mediana | κ **equilibrada**, mediana | crudas sobre el tope 1e6 | equilibradas sobre el tope |
|---|---|---|---|---|
| ruido 0.002 | **1459290.0** | 864.625 | **15 de 15** | 0 de 15 |
| ruido 0.01 | 1311860.0 | 403.1 | **15 de 15** | 0 de 15 |
| ruido 0.05 | 652604.0 | 188.537 | 2 de 15 | 0 de 15 |

| `oscilador` | κ cruda, mediana | κ equilibrada, mediana | sobre el tope |
|---|---|---|---|
| ruido 0.002 | 9.37394 | 3.71247 | 0 de 15 |

**`TOPE_CONDICION = 1e6` abortó el sistema entero por un factor de 1.46 sobre un número que el
bloque 3a ya demostró que NO es invariante a unidades.** Equilibrado por normas de columna —el
método del INFORME-78— κ baja a **864**, y **ninguna de las 45 corridas pasaría el tope**. Nótese lo
perverso: **con MÁS ruido la κ cruda BAJA**, así que la guarda dispara en el caso limpio y perdona
el sucio.

**Y aquí es donde me corrijo a mí mismo.** Mi primera lectura fue *«el tope mata el sistema»*. **Es
de más.** Con el tope crudo desactivado —`sindy4` no se edita: su `descubrir` ya acepta
`tope_condicion`, igual que acepta `piso_cp`— la caída pasa de **0 de 15** a **2 de 15** en su mejor
piso, y a cero en los otros diez y en los dos ruidos altos. **El tope es UNA causa, no LA causa.**
El segundo sistema está fuera del alcance del motor por una razón adicional que **no he medido**.

**La dirección casi nula, medida:** sobre la matriz equilibrada de la primera semilla, el vector
singular más pequeño es `0.714·x − 0.691·xv` sobre las columnas
`['1','x','v','x2','xv','v2']`, con κ equilibrada **842.213**. Es decir: **las columnas `x` y `xv`
son casi proporcionales**, porque `v` llega a su velocidad terminal —`v` final **2.8327** contra la
teórica 2.857, con desviación **0.0166585** en la segunda mitad— y `xv ≈ 2.83·x`. **Es estructura,
no basura**, y es exactamente la lectura del INFORME-77: una dirección casi nula en la biblioteca
señala una cantidad que no varía, y el tope de condición la confunde con ruido numérico.

---

## 7. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Dos simuladores con su ley escrita por mí.
- **No se afirma cuál es el piso correcto**, y después de esto **no se afirma que exista uno**.
- **No se afirma que el ranking de magnitudes sea mejor que CP**: el regalo de *k* es el problema
  entero, y el rival lo recibe.
- **No se afirma por qué la caída no se recupera** ni quitando el tope. Está medido que el tope es
  una causa; la otra **no la he medido**.
- **Toda conclusión positiva de este bloque descansa en UN solo sistema**, el oscilador. El segundo
  dio cero en las 33 celdas, y eso limita el alcance de todo lo de arriba.
- **La recuperación exacta es una medida dura**: un término de más o de menos cuenta como fallo
  completo, así que estas tasas **no son comparables con los R² de otros informes**.
- **No se reclama originalidad.** La selección por estabilidad con frecuencia de inclusión está
  publicada desde hace más de una década, y una curva frente a un umbral es lo que haría cualquiera.
  Lo único propio aquí es haber medido el defecto de **nuestro** corte. Verificar la formulación es
  del bloque 10.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 8. LA PREGUNTA QUE ABRE (Regla 18)

> **¿Cuántas de nuestras guardas disparan sobre una cantidad que no es invariante a unidades?** El
> bloque 3a midió que κ cruda no lo es, y este bloque acaba de medir el precio en un caso concreto:
> un sistema entero abortado en 15 de 15 semillas por un factor de 1.46 sobre un número que cambia
> si cambias las unidades. **`TOPE_CONDICION` no es la única guarda del proyecto con un umbral
> absoluto sobre una cantidad con unidades** —`PISO_PESO = 0.01` es otra, y no la he revisado—.
> Nadie ha hecho el censo. **No lo he hecho**, y hasta hacerlo no sé cuántas de nuestras campañas
> pasadas murieron por aritmética y no por física.

---

## 9. LO QUE LE TOCA AL DIRECTOR

1. **`PISO_CP` no se mueve, y mi recomendación es que no se mueva**: los datos dicen que ningún
   número fijo sirve. Lo que hace falta es un estudio sobre un piso **no fijo**, con prerregistro
   propio. **La decisión de cambiar el umbral sigue siendo suya y yo no la he tocado.**
2. **`TOPE_CONDICION` ya tiene dos medidas en contra** —el INFORME-78 midió efecto **cero** en el
   caso que motivó su existencia, y este acta mide un sistema entero abortado por un artefacto de
   unidades— pero **una guarda no se borra por resultados de pasada**. Sigue necesitando su
   prerregistro, y es la pregunta abierta del INFORME-78.
3. **El prerregistro 67 criterio A sigue REPROBADO** a la espera de su decisión, y de esa decisión
   depende si adoptamos la κ equilibrada. **Este acta acaba de darle a esa decisión un precio
   medido: 45 corridas de 45 habrían sobrevivido con ella.**
