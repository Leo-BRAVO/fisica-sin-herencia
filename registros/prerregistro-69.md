# PRERREGISTRO 69 — LA REGLA 18 SE COBRA A MÁQUINA, O NO ES UNA REGLA

**Firmado el 10 de diciembre de 2026, ANTES de escribir una línea de `codigo/preguntas.py`.**
**Bloque 11 de la HOJA-DE-RUTA-01. Encargo del director. Peldaño (Regla 9): Fase 1.**
**Y es un agujero que él vio y yo no:**

> *«deberíamos agregar un proceso que al momento de responder la pregunta sigues y te haces nuevas
> preguntas de la hipótesis y sigues preguntando, probando y mejorando a Diego».*

---

## 1. LA PREGUNTA

La Regla 18 obliga a cada acta a abrir una pregunta. **Veintiocho actas la abren. Ninguna se cobra
nunca.** Yo elegía la siguiente a dedo, sin registro y sin que nada pudiera reprocharme el olvido.

**La pregunta de este estudio:** ¿se puede extraer a máquina la pregunta de Regla 18 de cada acta, y
exigir a máquina que cada una esté en uno de tres estados —**contestada**, **encolada**,
**descartada con razón escrita**—, **sin inventar preguntas donde no las hay**?

Lo que se construye es un **guardián**, no un adorno: tiene que poder bloquear contra mí.

---

## 2. LO QUE YA ESTÁ MEDIDO ANTES DE FIRMAR, Y POR QUÉ LO DIGO

**Esto no es una predicción a ciegas y no lo voy a vender como tal.** Hoy, antes de firmar, corrí un
guion de usar y tirar sobre los 78 informes para saber qué formatos existen. **Lo que encontré está
abajo, y es el testigo contra el que el módulo se juzga.** Un testigo escrito a mano antes de que el
módulo exista sigue siendo una prueba honesta —el módulo no puede ajustarse a lo que no ha visto—
pero **es una prueba de especificación, no un descubrimiento**, y confundir las dos cosas sería
exactamente el error nº4.

**Lo que el reconocimiento ya reveló, y es un fallo mío:**

- **Mi propio extractor del panel (`codigo/panel_datos.py`) miente por defecto: dice 26.** Se pierde
  cuatro actas porque supuse un formato único y no lo hay.
- El encabezado tiene **tres variantes**: `LA PREGUNTA QUE ABRE` (24 actas),
  `LAS PREGUNTAS QUE ABRE` (el INFORME-58, en plural), `LA PREGUNTA QUE SIGUE ABIERTA` (el 72).
- En el **53** y el **56** la pregunta parte en dos líneas dentro de la cita, así que el negrita no
  cierra en la línea donde abre. Un extractor de una sola línea las pierde.
- El **INFORME-74 no tiene sección de Regla 18.** No es un fallo del extractor: es un acta donde no
  apliqué la regla. **Es una violación real, mía, y el censo tiene que denunciarla.**
- **El INFORME-68 no existe.** Hay 78 actas y la numeración llega al 79. Ningún archivo del
  repositorio lo cita, así que no es una mentira —`coherencia` cuenta archivos, no números— pero un
  módulo que enumere actas tiene que decirlo en voz alta en vez de tropezar en silencio.

### EL TESTIGO, escrito a mano aquí y ahora

**Actas con sección de Regla 18: 28. Preguntas en total: 29.**

```
50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 69 70 71 72 73 75 76 77 78 79
```

**Todas con UNA pregunta, excepto el INFORME-58, que abre DOS.**
De los números 50 al 79 faltan exactamente dos: **el 68 (no hay archivo)** y **el 74 (hay archivo y
no hay sección)**. De los informes 1 al 49, **ninguno** tiene sección: la Regla 18 empieza en el 50.

---

## 3. LA LÍNEA BASE TONTA

**El extractor tonto: toda línea de un acta que contenga un signo «?».** No mira encabezados, no
reconoce secciones, no junta líneas. Es lo que haría cualquiera con un `grep`.

Existe para una cosa: **si el estricto no encuentra nada que el tonto no encuentre, reconocer la
sección no aporta y el módulo no se justifica.**

---

## 4. LOS CRITERIOS, CONGELADOS

### A — EL TESTIGO SE REPRODUCE EXACTO
El extractor estricto, corrido sobre **los 78 informes**, tiene que devolver **exactamente** la
lista de 28 actas del §2 y **exactamente 29 preguntas**, con **dos** en el 58 y **una** en cada una
de las otras 27. **Una sola discrepancia en cualquiera de los 78 informes reprueba el criterio.**

### B — EL ESTRICTO NO PIERDE PREGUNTAS REALES
Se toma el conjunto de líneas que **el tonto encuentra y el estricto no**. De ahí se extrae una
**muestra de 10, elegida con `random.Random(701)` ANTES de mirarlas**, y las 10 se escriben en el
archivo de datos para que el director pueda revisarlas. **Si alguna de las 10 es una pregunta de
Regla 18 de verdad, el estricto pierde contenido real y REPRUEBA.**
*Esta es la que puede fallar en mi contra, y por eso la muestra se fija con semilla antes de verla.*

### C — LOS TRES ESTADOS, Y LA ACUSACIÓN DEL DIRECTOR
Las 29 preguntas quedan en una cola en `registros/COLA-DE-PREGUNTAS.json`. Cada una, **sin
excepción**, en uno de tres estados:

| estado | qué exige el guardián |
|---|---|
| `contestada` | nombra un informe que **existe** y es **posterior** al acta que preguntó |
| `encolada` | nombra un bloque que **está** en la HOJA-DE-RUTA-01 |
| `descartada` | lleva una razón escrita **no vacía** |

**La predicción, escrita antes de clasificar ninguna: menos de 10 de las 29 están contestadas.** La
acusación del director es que las preguntas no se cobran nunca. **Si salieran más de 20 contestadas,
la acusación era falsa y este bloque sobraba.**

### D — EL GUARDIÁN FALLA EN CONTRA, LOS DOS LADOS (Regla 31)
Cinco casos, y los cinco tienen que dar lo esperado:

1. una pregunta extraída que **no está** en la cola → **BLOQUEA**
2. `contestada` apuntando a un informe que **no existe** → **BLOQUEA**
3. `contestada` apuntando a un informe **anterior** al acta que preguntó → **BLOQUEA**
4. `encolada` apuntando a un bloque que **no está** en la hoja de ruta → **BLOQUEA**
5. una cola completa y bien formada → **NO bloquea**

### E — LA VIOLACIÓN Y EL HUECO SE DENUNCIAN
El censo tiene que señalar, por su nombre, **el INFORME-74** (acta posterior al 50 sin sección) y
**el hueco del 68** (número sin archivo). **Si calla cualquiera de los dos, reprueba.**

---

## 5. LA PROBABILIDAD DEL AZAR (error nº26)

**Ninguno de los cinco criterios es de la forma «k de n», así que no hay probabilidad binomial que
calcular — y lo escribo precisamente porque el error nº26 existe y callar aquí sería el atajo.**

El criterio A es una coincidencia exacta contra un testigo de 78 filas escrito a mano. No tiene nulo
bien definido: no hay un «extractor al azar» que sea un rival honesto, porque cualquier extractor
que devuelva algo devuelve basura y cualquiera que devuelva nada falla trivialmente. **Por eso A es
una prueba de especificación y no se le atribuye mérito estadístico.** El peso de la prueba lo
cargan **B** —que puede fallar en mi contra— y **D**, que exige que el guardián bloquee.

---

## 6. CUÁNDO SE ABANDONA, CON NÚMERO

**Si el extractor estricto no reproduce el testigo y arreglarlo exige más de TRES reglas de formato
nuevas** (encabezados alternativos, formas de cita, maneras de marcar el negrita), **entonces el
problema no es el extractor: es que la Regla 18 no tiene formato fijo.** En ese caso lo que hay que
arreglar es **la plantilla de las actas**, no el módulo, y este estudio se declara abandonado con
esa conclusión escrita. **Tres, no cuatro.**

---

## 7. LO QUE NO SE AFIRMA

- **Nada sobre el universo.** Este módulo lee archivos de texto del propio repositorio.
- **El guardián comprueba la FORMA, no el contenido.** `contestada` significa *«un informe posterior
  la toma»*, **no** *«la contestó bien»*. Ninguna máquina puede comprobar lo segundo, y decir que sí
  sería la mentira central de todo este proyecto.
- **La clasificación en los tres estados la hago yo.** El guardián me obliga a que cada pregunta
  tenga estado y a que el estado esté bien formado; **no me impide elegir mal el estado.** Eso queda
  como deuda declarada, y la rebaja —no la elimina— el que la cola quede escrita y auditable.
- **No se reclama originalidad.** Existen registros de preguntas de investigación con estados en
  sistemas de agentes científicos; el más cercano que encontré es `projio`, que guarda las preguntas
  en un YAML con estados `not_started / in_progress / blocked / refuted`. **No pude leer su
  especificación —su página da 404— así que no sé cuál es su defecto y no afirmo ninguno.** Lo único
  que podría ser nuestro es que el registro tenga un **guardián que bloquee el commit**, y **eso
  tampoco está verificado**: es del bloque 10.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 8. FIRMA

Firmado **antes** de escribir `codigo/preguntas.py`. Constancia de lectura previa dejada con
`python3 disciplina.py --antes preguntas` el 10-dic-2026, con el catálogo en **32 errores**.

El módulo pasará `python3 metodo.py --modulo preguntas` o no se corre.
