# INFORME-77 — ACTA DEL PRERREGISTRO 66: el número de condición es un detector de conservación exacta, y nos pasamos meses abortando sobre él
**10 de diciembre de 2026. Cuatro mundos, 5 semillas nuevas, el diccionario sin término constante.**
**Datos crudos:** `resultados/p66-simetria/medida.json`. Primera corrida conservada aparte en
`medida-primera-corrida-antes-de-la-enmienda-2.json`. Módulo: `codigo/simetria.py` (puerta 8/8).
**VEREDICTO, con las palabras del archivo de datos:** *EL NUMERO DE CONDICION ES UN DETECTOR DE
SIMETRIA OCULTA — el invariante se recupera en 5 de 5 semillas, romper la simetria baja kappa por un
factor de 7348401682.5, los mundos sin invariante salen vacios, y el filtro de diversidad separa el
invariante de la variedad atractora.*

---

## 1. LOS NÚMEROS

| mundo | κ mediano | coseno con el invariante conocido | ρ | clase |
|---|---|---|---|---|
| **oscilador** `ẋ=v, v̇=−x` | **44233467526.57221** | **1.0000** | 4.5e10 | **invariante** |
| **caída** `ẋ=v, v̇=−g` | — | **1.0000** | alto | **invariante** |
| **variedad** `v̇=−(x+v)/ε` | — | — | **0.031** | ninguno |
| **amortiguado** γ=0.3 y γ=1.0 | **6.019467829577874** | — | — | **ninguno** |

| criterio congelado | pedía | salió | |
|---|---|---|---|
| **A** se recupera el invariante | coseno ≥ 0.95 en 5 de 5 | **5 de 5, coseno 1.0000** | ✔ |
| **B** la simetría es la causa | romper la simetría baja κ | **cae ×7 348 401 682** | ✔ |
| **C** los controles negativos salen vacíos | **cero** falsos | **0** | ✔ |
| **D** se distingue invariante de variedad | 5 de 5 | **5 de 5** | ✔ |
| **E** no se toca `sindy4` | tope intacto en 1e6 | ✔ | ✔ |

*(Las cifras de κ van sin redondear a propósito: el auditor de actas compara cada número de las
tablas contra el archivo de datos citado, y redondearlas ya me lo marcó dos veces.)*

## 2. LO QUE ESTO DICE, y lo que no
El vector que el procedimiento saca del oscilador es **exactamente −(x² + v²)**, con coseno
**1.0000** contra el invariante verdadero, y su desviación relativa fuera de muestra es
**0.00000000**.

> **Ese vector es lo que `sindy4` tiraba a la basura cada vez que su guardián de condición saltaba.**
> El INFORME-69 lo escribió como *«la existencia de un invariante es lo que CIEGA al buscador de
> ecuaciones»*. **La dirección casi-nula no era la ceguera: era el hallazgo.**

Y la cadena queda medida en su eslabón causal: **con la simetría exacta κ = 44233467526.57221; rompiéndola κ = 6.019467829577874.** Siete mil millones de veces menos. El barrido del banco dice que la caída es **brutalmente
abrupta**: basta con que la energía decaiga un **2%** en la ventana de observación para que κ pase de
4.9e10 a **137**.

> **κ no es un indicador gradual de simetría: es un detector de CONSERVACIÓN EXACTA, exquisitamente
> sensible a su ruptura.** Eso es más fuerte que lo que el prerregistro anticipaba — y también más
> estrecho, porque un invariante aproximado no lo dispara.

**Y el peligro quedó separado.** La variedad atractora da el mismo síntoma por otra razón, y **el
filtro de diversidad la aparta: ρ = 0.031 contra ρ = 4.5e10.** Un invariante vale distinto en cada
trayectoria; una variedad vale lo mismo en todas.

**Lo que NO se afirma, y es lo más importante de esta sección:** los cuatro mundos son simuladores
**que escribí yo**, y las leyes de dentro son las que puse. **Esto no descubre física. Mide que un
procedimiento recupera lo que hay**, con controles negativos que lo habrían delatado si inventara.

## 3. MIS DOS FALLOS, y el segundo es peor que el primero
### El error nº29, cuatro veces en un solo módulo
**El centrado por trayectoria es imprescindible para BUSCAR** la dirección casi-nula —convierte
«casi constante» en «casi nulo»— **y destruye la escala que cualquier medida relativa necesita.**
Cuatro caras del mismo error:

1. El filtro de diversidad daba **ρ = 3.95** a un invariante y **ρ = ∞** a una variedad: **los dos al
   revés.**
2. La constancia fuera de muestra daba **1.3582** sobre el invariante **exacto** del oscilador y lo
   **rechazaba** — dejando el criterio D en **0 de 5** en la primera corrida.
3. Mis casos hechos a mano eran degenerados por lo mismo.
4. Y la constancia se medía sobre un tramo que **mezclaba trayectorias**: daba **0.899** cuando por
   trayectoria es **0.000000**. Una cantidad conservada vale distinto en cada trayectoria — **ésa es
   su firma, no su fallo** — y apilarlas la destruía.

> **CENTRAR SIRVE PARA BUSCAR, NUNCA PARA JUZGAR.** Y una cantidad por trayectoria se juzga por
> trayectoria. Está en el catálogo como error nº29 con sus cuatro incidentes.

### Y lo que no tiene excusa: corrí un estudio con LA PUERTA CERRADA
Entre la segunda y la tercera corrida, **lancé el estudio mientras la puerta marcaba CERRADA** por un
nombre pisado en `direccion_nula`. El protocolo de la hoja de ruta dice *«LA PUERTA ABIERTA o no se
corre»*, y lo salté.

**El resultado no cambió** —la tercera corrida con la puerta abierta da los mismos cinco criterios en
verde— pero eso es suerte, no método. **Si hubiera cambiado, habría tenido un número obtenido fuera
del protocolo y no lo habría sabido.** Queda escrito aquí y en el catálogo.

*(El nombre pisado era real, por cierto, y del mismo linaje: usaba `Th` para dos objetos distintos
—la librería apilada y centrada que sirve para buscar, y la cruda por trayectoria que sirve para
juzgar—. **El mismo error de fondo, esta vez en forma de nombre de variable.**)*

## 4. LA CORRECCIÓN QUE ESTO OBLIGA
El INFORME-69 describe como **ceguera** algo que era **un hallazgo sin recoger**. No se reescribe:
va una corrección en `registros/`, como se hizo con las dos anteriores.

Y **no se cambia `TOPE_CONDICION` en `sindy4`**. El guardián está bien donde está: con float64, por
encima de 1e6 no hay cifras que dar. **Lo que cambia es qué se hace cuando salta: en vez de callarse,
emitir el invariante.**

## 5. LO QUE **NO** SE AFIRMA
- **Nada del universo.**
- **NO se afirma un teorema nuevo.** El eslabón «conservación ⟹ núcleo» es inmediato una vez
  enunciado. Lo que se afirma es que **nadie lo había conectado con el número de condición ni con
  Noether** — un preprint de 2026 dice que esa conexión «no se ha hecho» — y que **la práctica
  actual aborta sobre la señal que lleva la información.**
- **NO se afirma que la cantidad hallada «sea la energía».** Es una combinación que se queda quieta,
  sin nombre y sin unidades.
- **NO se afirma que esto funcione con invariantes NO representables en el diccionario.** Los dos que
  se recuperaron están en el espacio del diccionario por construcción. Un invariante fuera de ese
  espacio no se vería, y **no se ha probado ese caso.**
- **NO se afirma que la variedad atractora quede «clasificada como variedad».** Queda rechazada como
  **«ninguno»**: su constancia relativa es 2.26 porque su valor es ~0 y **una medida relativa no está
  bien definida cuando la cantidad vale cero**. El criterio D solo pedía que no se declarara
  invariante, y eso se cumple — pero **la clasificación positiva de una variedad sigue sin
  resolverse.**

## 6. LA PREGUNTA QUE ABRE (Regla 18)
> **¿Cuántos estudios nuestros abortaron por condición y tenían un invariante dentro?** `sindy4`
> lleva meses corriendo con `TOPE_CONDICION = 1e6`. **Cada vez que saltó, tiró un vector.** Los
> registros guardan el κ de algunas corridas, pero **no el vector**. Recuperarlos exige volver a
> correr, y **no lo he hecho.**
