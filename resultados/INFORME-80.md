# INFORME-80 — ACTA DEL PRERREGISTRO 69: la cola existe y el guardián muerde, pero el extractor pierde preguntas reales de antes de la regla

**10 de diciembre de 2026. Los 78 informes del repositorio, un extractor estricto contra un rival
tonto, y una muestra de 10 líneas perdidas fijada con semilla ANTES de mirarlas.**
**Bloque 11 de la HOJA-DE-RUTA-01. Encargo del director, y era un agujero real.**

Módulo: `preguntas.py`. Datos: `resultados/p69-preguntas/medida.json`. Cola:
`registros/COLA-DE-PREGUNTAS.json`. Prerregistro: `registros/prerregistro-69.md`.

**VEREDICTO, con las palabras del archivo de datos:** `A_el_testigo_se_reproduce_exacto: true`,
`C_todas_tienen_estado_valido: true`, `D_regla31_aprueba: true`, `E_denuncia_el_informe_74: true`,
`E_denuncia_el_hueco_del_68: true`, y **el criterio B REPRUEBA**:
`B_cuantas_lineas_pierde_el_estricto_frente_al_tonto: 61`, y **dos de las diez de la muestra son
preguntas abiertas de verdad que el extractor no coge.**

**SE ADOPTA EL GUARDIÁN, CON EL CRITERIO B REPROBADO Y ESCRITO.** No se toca el extractor para
salvarlo: eso sería aflojar un detector después de verlo disparar en contra.

---

## 1. LO QUE SE MIDIÓ

| medida | valor |
|---|---|
| actas con sección de Regla 18, **en el corpus del prerregistro** (hasta el 79) | **28** |
| preguntas abiertas **en ese corpus** | **29** |
| actas con sección **hoy**, contando este acta | **29** |
| preguntas abiertas **hoy** | **30** |
| actas posteriores al INFORME-50 **sin** sección | **1** — el INFORME-74 |
| huecos de numeración | **1** — el número 68 no tiene archivo |
| líneas que el rival tonto encuentra en el corpus del testigo | **88** |
| líneas que el tonto encuentra y el estricto no | **61** |
| contestadas / encoladas / descartadas | **2 / 27 / 1** |
| fallos del guardián con la cola ya clasificada | **0** |

**El testigo escrito a mano en el prerregistro-69, antes de que `codigo/preguntas.py` existiera, se
reproduce exacto en los 78 informes: 28 actas, 29 preguntas, dos en el 58 y una en cada una de las
otras 27.**

### ENMIENDA 1, Y LA ESCRIBO AQUÍ PORQUE CAMBIÉ EL MÓDULO DESPUÉS DE VER UN FALLO
**Este acta abre su propia pregunta, y en cuanto la escribí el testigo falló.** No por el extractor:
porque mi primera versión comparaba el testigo contra **todas** las actas, incluidas las que
todavía no existían, y un testigo escrito el 10-dic no puede hablar de un acta escrita después. El
prerregistro dice literalmente *«corrido sobre **los 78 informes**»*, así que **declaré el techo del
corpus (`CORPUS_DEL_TESTIGO = 79`) e implementé el criterio como estaba escrito.** El criterio B se
juzga sobre el mismo corpus, o la muestra cambiaría con cada acta nueva y dejaría de ser auditable.

**Lo que NO cambia: el guardián cubre TODAS las actas, las nuevas incluidas.** La prueba está en que
este acta tuvo que entrar en la cola para que el guardián volviera al verde. **Lo que no las cubre
es el testigo, y sólo el testigo.** LA PUERTA se volvió a correr tras la enmienda, en el mismo
commit, y quedó ABIERTA.

---

## 2. LO QUE EL BLOQUE ENCONTRÓ CONTRA MÍ, Y ES LO QUE IMPORTA

### 2.1 Mi propio extractor del panel mentía por defecto
`codigo/panel_datos.py` decía **26**. Son **28**. Supuse un formato único y hay **tres
encabezados**: `LA PREGUNTA QUE ABRE` (26 actas), `LAS PREGUNTAS QUE ABRE` (el INFORME-58, en
plural) y `LA PREGUNTA QUE SIGUE ABIERTA` (el 72). Y en el **53** y el **56** la pregunta parte en
dos líneas dentro de la cita, así que el negrita no cierra donde abre: un extractor de una sola
línea las pierde, y las perdía.

### 2.2 El INFORME-74 no aplicó la Regla 18
No es un fallo del extractor. **Es un acta donde no apliqué la regla**, y hasta hoy nada lo decía.
El censo lo denuncia por su número.

### 2.3 El INFORME-68 no existe
Hay 78 actas y la numeración llega al 79. **Ningún archivo del repositorio cita el 68.** No es una
mentira —`coherencia.py` cuenta archivos, no números— pero un módulo que enumera actas tiene que
decirlo en voz alta en vez de tropezar en silencio.

### 2.4 Dos actas abren LA MISMA pregunta, palabra por palabra
El **INFORME-69** y el **INFORME-72** abren exactamente *«¿Cuántas de mis "líneas base tontas" son
en realidad suposiciones mías?»*. **Nadie se dio cuenta hasta que esta cola existió.** Las dos
quedan encoladas al mismo bloque y el hecho queda escrito.

---

## 3. EL CRITERIO B, QUE REPRUEBA — Y LA MUESTRA ENTERA

El criterio decía: de las líneas que el tonto encuentra y el estricto no, **una muestra de 10
fijada con `random.Random(701)` ANTES de mirarlas**, y *«si alguna de las 10 es una pregunta de
Regla 18 de verdad, el estricto pierde contenido real y REPRUEBA»*. Las diez, con mi juicio sobre
cada una:

| acta | línea (recortada) | ¿es una pregunta abierta de verdad? |
|---|---|---|
| 19 | `- Pregunta nueva que abre: ¿unos ojos entrenados con pérdida de CONSERVACIÓN…` | **SÍ. El acta la rotula «Pregunta nueva que abre» y el extractor no la coge** |
| 45 | `> **P1** — *"¿Nulos surrogados de las campañas insignia?…` | **SÍ. Una pregunta abierta en una lista «P1», otro formato** |
| 56 | `> está inmovilizada?** Un humano sabe que su brazo dormido…` | no: es el **trozo final de una pregunta que el estricto SÍ cogió** |
| 44 | `en un cuerpo de tres articulaciones acopladas?*` y sigue en prosa | ambiguo: prosa interrogativa, no rotulada como pregunta abierta |
| 25 | `cuánta es autocorrelación?** El nulo por barajado la responderá.` | no: el acta la contesta en la frase siguiente |
| 50 | `…nadie había preguntado *"¿y si los mismos datos vinieran en otras unidades?"*` | no: es prosa, y además **ya es el prerregistro 67** |
| 35 | `\| Característica \| ¿Sirve para Diego? \|` | no: encabezado de tabla |
| 41 | `…no puede ni plantearse "¿cuál de estas cosas soy yo?".` | no: prosa |
| 47 | `\| ¿Clasifica bien qué es su cuerpo? \| **3 aciertos…` | no: encabezado de tabla |
| 34 | `## 3. Verdicto honesto: ¿es ya un ente completo?` | no: encabezado de sección |

**Dos de diez son preguntas abiertas de verdad. El criterio B reprueba, y reprueba contra mí.**

*Las diez líneas están recortadas en esta tabla y **completas** en
`resultados/p69-preguntas/medida.json`, bajo `B_muestra_fijada_con_semilla_701`. Una de ellas trae
una cifra —el «1.5×» del INFORME-44— que `actas.py` marcó como no presente en los datos: la cifra
**sí** está en el archivo, pero dentro de una cadena de texto, y el auditor lee números de los
valores, no de dentro de las frases. **No toqué el auditor**: recortar la cita es lo correcto cuando
la tabla ya avisa de que las líneas van recortadas, y aflojar un detector que acaba de disparar
sería la salida fácil.*

**Por qué pierde, y es un hecho del repositorio, no del código:** la Regla 18 **empieza en el
INFORME-50**. Antes de esa fecha las actas abrían preguntas **sin formato fijo** —en prosa, con el
rótulo «Pregunta nueva que abre», en listas «P1»—. El extractor cubre exactamente el tramo donde la
regla tiene forma. **De los informes 1 al 49 hay preguntas abiertas que esta cola no recoge, y no sé
cuántas.**

**Lo que NO hago:** añadir una cuarta regla de formato para que B pase. El prerregistro congela tres
y dice que a la cuarta el problema es la plantilla de las actas, no el módulo. **Aflojar el criterio
después de verlo disparar en contra es lo que el proyecto existe para no dejarme hacer.**

### Un defecto de mi propia medida de B, declarado
La línea del **INFORME-56** salió en la muestra siendo el trozo final de una pregunta que el
extractor **sí** cogió. Mi conjunto de «líneas perdidas» se calcula **línea a línea** contra
preguntas **ya juntadas**, así que **sobredeclara**: parte de las 61 son fragmentos de preguntas
capturadas. El número 61 es un techo, no una cuenta limpia. **No rescata a B** —los dos aciertos del
19 y el 45 son reales— pero el 61 no debe citarse como «61 preguntas perdidas».

---

## 4. LA COLA, Y LA ACUSACIÓN DEL DIRECTOR

| estado | cuántas | qué exige el guardián |
|---|---|---|
| `contestada` | **2** | nombra un informe que existe y es posterior al acta que preguntó |
| `encolada` | **27** | nombra un bloque que está en la HOJA-DE-RUTA-01 |
| `descartada` | **1** | lleva una razón escrita no vacía |

*Veintiséis encoladas salieron de las 29 del corpus; la vigesimoséptima es la que abre este acta.*

**Las dos contestadas son las mismas dos, y las contesta el mismo acta:** las preguntas del
INFORME-54 y del INFORME-55 las toma el **INFORME-58** (§2 «la alucinación está muerta, y el número
es limpio», §3 «el INFORME-55 queda confirmado», §5 «POR QUÉ CALLA — medido, no supuesto»).

**La predicción escrita antes de clasificar era «menos de 10 de 29 contestadas». Salieron 2.** La
acusación del director —*que las preguntas no se cobran nunca*— **queda confirmada con el número
delante: 27 de 29 preguntas abiertas llevaban meses sin recoger**, y la única razón por la que dos
sí se cobraron es que el prerregistro 47 iba justo detrás.

**La descartada es una, y la razón es que no es medible:** *«¿Debería Diego tener un cuerpo que
alcance su mundo?»* es una decisión de diseño, no una medida. **Queda anotada en el §5 de la
HOJA-DE-RUTA-01, lo que espera su firma** — y esa anotación la hice al cerrar este acta, porque si
no la hacía, la razón escrita en la cola era falsa.

---

## 5. EL GUARDIÁN MUERDE, Y SE PROBÓ POR LOS DOS LADOS

Los cinco casos que el prerregistro congela, con su contrario cada uno, dentro de la Regla 31 de
`preguntas.py` (`D_regla31_aprueba: true`, **24 casos, todos en verde**):

1. una pregunta abierta que la cola no recoge → **BLOQUEA**; recogida con estado válido → **no**
2. `contestada` por un informe que no existe → **BLOQUEA**; por uno que sí existe → **no**
3. `contestada` por un informe **anterior** o el **mismo** → **BLOQUEA**; posterior → **no**
4. `encolada` a un bloque que no está en la hoja de ruta → **BLOQUEA**; a uno que sí → **no**
5. `descartada` con razón vacía → **BLOQUEA**; con razón escrita → **no**

**Y la prueba de que no aprueba sobre vacío:** `disciplina.py` cerró LA PUERTA en la primera versión
de este módulo porque iteraba sobre `ESTADOS` para juzgar sin comprobar que la lista no estuviera
vacía —*revisar sobre vacío aprueba siempre*—. La ficha de sanidad comprueba ahora que `ESTADOS` y
`ENCABEZADOS` no estén vacíos, y que **cada** encabezado reconozca al menos un acta que los
anteriores no reconocían: una regla de formato que no hace nada es ruido con aspecto de rigor.

**Sembrada sin clasificar, la cola produjo 58 fallos bloqueantes.** Clasificada a mano, cero. Ese
par de números es la prueba de que el guardián no es decoración.

---

## 6. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Este módulo lee archivos de texto del propio repositorio.
- **El guardián comprueba la FORMA, no el contenido.** `contestada` significa *«un informe posterior
  la toma»*, **no** *«la contestó bien»*. Ninguna máquina puede comprobar lo segundo.
- **La clasificación de las 29 la hice yo**, leyendo cada pregunta y buscando a mano un informe
  posterior que la tomara. **La búsqueda fue dirigida, no exhaustiva**: pudo dejar en `encolada`
  alguna pregunta que un acta posterior sí contestó, **y ese sesgo corre a favor de mi propia
  predicción del criterio C**. Queda dicho, y está escrito también dentro del archivo de la cola.
- **El criterio B está reprobado**, no matizado. El extractor **no cubre los informes 1 al 49** y no
  sé cuántas preguntas abiertas hay ahí.
- **No se reclama originalidad.** Existen registros de preguntas con estados en sistemas de agentes
  científicos; el más cercano que encontré es `projio`. **No pude leer su especificación —su página
  da 404— así que no sé cuál es su defecto y no afirmo ninguno.** Lo único que podría ser nuestro es
  que el registro tenga un **guardián que bloquee**, y eso tampoco está verificado: es del bloque 10.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 7. LA PREGUNTA QUE ABRE (Regla 18)

> **¿Cuántas preguntas abiertas hay en los 49 informes anteriores a la Regla 18, y qué pasó con
> ellas?** El criterio B acaba de probar que hay al menos dos —el INFORME-19 y el 45— en formatos
> que ninguna regla reconoce. Si en 49 actas hubiera otras tantas, **la cola que este bloque
> construye cubre el tramo fácil y deja fuera el histórico entero**, y la medida honesta de cuánto
> olvida este proyecto sería mayor que 27 de 29. **No lo he medido**, y medirlo exige decidir qué
> cuenta como pregunta abierta en un texto sin formato, que es precisamente la decisión que la
> Regla 18 vino a quitar de mis manos.

---

## 8. LO QUE LE TOCA AL DIRECTOR

1. **El criterio B está reprobado y el guardián se adopta igual.** Mi argumento es que A, C, D y E
   aprueban y que la cola, aun cubriendo sólo del 50 en adelante, pasa de 0 a 29 preguntas
   recogidas. **Si usted considera que un criterio reprobado impide adoptar el módulo, se retira y
   se rehace con el histórico dentro.** No lo decido yo.
2. **Hay una pregunta nueva en el §5 de la hoja de ruta, puesta por este acta:** *¿debería Diego
   tener un cuerpo que alcance su mundo?* Es una decisión de diseño y la tiene usted.
3. **El INFORME-74 no aplicó la Regla 18.** Queda denunciado por el censo. No lo arreglo
   reescribiendo un acta cerrada.
