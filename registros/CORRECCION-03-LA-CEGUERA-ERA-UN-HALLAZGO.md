# CORRECCIÓN 03 — La «ceguera del buscador» era un hallazgo sin recoger
**10 de diciembre de 2026. Corrige la interpretación del INFORME-69.**
**Va en `registros/` y no en `resultados/`: es una corrección, no un resultado.**

---

## 1. LO QUE SE PUBLICÓ
El INFORME-69 midió el número de condición de la matriz de la librería en dos sistemas y escribió:

> *«la existencia de una cantidad conservada es lo que CIEGA al buscador de ecuaciones»*

con κ = **7.3e14** en el sistema con invariante frente a **56.1** en el que no lo tenía.

## 2. LO QUE ES VERDAD
**Los números son correctos. La palabra «ceguera» no.**

El prerregistro 66 midió que la dirección casi-nula de esa matriz —la que hace explotar κ y dispara
nuestro guardián— **es la cantidad conservada**, recuperada con **coseno 1.0000** en 5 de 5 semillas
y con desviación relativa fuera de muestra de **0.00000000**.

> **Cada vez que `sindy4` abortó por condición, tiró a la basura el vector que llevaba el invariante
> dentro.** Lo que llamamos ceguera era **un hallazgo que no recogimos.**

## 3. POR QUÉ FALLÓ LA INTERPRETACIÓN, y el fallo es de lectura, no de medida
Mirábamos κ como **un síntoma de que la matriz no sirve**, que es verdad y está bien justificado:
con float64, por encima de 1e6 quedan menos de diez cifras buenas. **El guardián es correcto.**

Lo que no vimos es que **la causa de ese síntoma es informativa**: las columnas son casi dependientes
**porque existe una combinación de ellas que se queda constante**, y eso es la definición de cantidad
conservada representable en el diccionario. Por Noether, una simetría continua la produce.

**Medimos el síntoma y no preguntamos por la causa.**

## 4. QUÉ SE HIZO
1. **`simetria.py`** (prerregistro 66, INFORME-77): donde el guardián aborta, **emite el
   invariante**. No edita `sindy4`, que está sellado: lo importa.
2. **`TOPE_CONDICION` se queda en 1e6.** El guardián no se toca. **Lo que cambia es qué se hace
   cuando salta.**
3. El INFORME-69 **no se reescribe**. Midió lo que dice haber medido.

## 5. LO QUE ESTO **NO** CAMBIA
- **El veredicto del INFORME-69 sigue en pie.** Aquel estudio concluía que el segundo motor es
  estructuralmente complementario al primero, y esta corrección lo refuerza en vez de tumbarlo: el
  primero se calla **porque** hay un invariante que el segundo puede encontrar.
- **No dice que `sindy4` esté mal.** Dice que su guardián **informaba de menos**.
- **Nada del universo.** Los mundos del prerregistro 66 son simuladores escritos por el autor.

## 6. LA DEUDA QUE ABRE
> **`sindy4` lleva meses corriendo con el tope en 1e6. Cada vez que saltó, tiró un vector.** Los
> registros guardan el κ de algunas corridas pero **no el vector**. Recuperarlos exige volver a
> correr esos estudios, y **no está hecho.**
