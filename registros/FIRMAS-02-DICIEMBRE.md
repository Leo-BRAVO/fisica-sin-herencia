# FIRMAS DEL DIRECTOR — 11 DE DICIEMBRE DE 2026

**Qué es este documento.** El 11-dic-2026 el director pidió *«quiero que me digas qué decisiones
necesitas con tu recomendación»*, le presenté ocho con mi recomendación en cada una, y respondió
**«si de acuerdo con tus recomendaciones»**. Quedan firmadas las ocho, **con mi recomendación como
contenido de la firma**, y por eso cada una lleva escrito aquí **qué recomendé y con qué razón**:
una firma sobre una recomendación sólo vale si la recomendación consta.

**Revocable con una palabra**, como todas.

> ### LAS DOS SUSPENDIDAS QUEDAN RESUELTAS — 11-dic-2026, por decisión expresa del director
> **1. La firma 4 está CONFIRMADA.** Sus palabras: *«Firma 4: confirmo el cambio de promesa a
> "herencia declarada". El nombre del repositorio no cambia.»* La enmienda de `CIMIENTOS.md` §1
> queda **vigente**.
> **2. La enmienda 1 del prerregistro 68 está APROBADA, Y LA DECISIÓN ES SUYA.** Sus palabras:
> *«la apruebo como arreglo de código, no como cambio de criterio. Registra que la decisión es
> mía.»* **Queda registrado: la aprobó él, no yo.** Mi dictamen del 11-dic sigue retirado y el
> argumento queda como argumento, no como decisión. El bloque 3b pasa a **CERRADO**.
> **3. El criterio B del prerregistro 65 queda REPROBADO** por no tener número, confirmado por él.
> Y fija el umbral para su sucesor: **selectividad de al menos 0.5 en TODAS las semillas**, escrito
> antes de correr.
> **4. Precisión de la regla de cierre:** *«un criterio con dirección escrita (signo o sentido del
> cambio) cuenta como criterio válido, porque puede reprobar si sale al revés. Un criterio de tamaño
> sin número ("alto", "bueno", "claro") no cuenta y se da por reprobado.»* Aplicada y barrida sobre
> los 74 prerregistros: **cae uno solo**, el B del 65. El bloque 2 queda **CERRADO**.

> ### DOS FIRMAS PASARON POR «PENDIENTE DE CONFIRMACIÓN EXPRESA» — 11-dic-2026
> El director ordenó marcar así **la firma 4** (cambia la promesa del proyecto) y **la enmienda 1
> del prerregistro 68** (declaraba aprobado un criterio mío). La razón, con sus palabras: *«no uses
> la delegación del director para juzgar tus propios criterios»*. **Las dos quedan suspendidas
> hasta que él las confirme una por una**, y cada apartado lleva arriba su resumen en una línea
> para que se puedan confirmar sabiendo qué se confirma. Y una frontera que no se movió: el director había
declarado que **mover un umbral prerregistrado después de ver los datos es suyo y no delegable**.
Ese mismo día me delegó tres decisiones a mi criterio; **no usé esa delegación para tocar ningún
umbral**, y mi recomendación sobre `PISO_CP` fue precisamente **no mover nada** (INFORME-81 §3).

---

## CONDICIONES DEL DIRECTOR ANTES DE CORRER ERBENCH — copiadas literalmente, 11-dic-2026

**Primer bloque de condiciones, con sus palabras:**

> *«Antes de correr ERBench, cumple tres condiciones y espera mi OK. Primero, cierra los pasos que
> faltan del plan de correcciones. Segundo, congela una versión de Diego y no la cambies después.
> Tercero, escribe en un prerregistro, antes de correr, cuánto le tiene que ganar a PySR en el
> conjunto público para seguir; si no llega, se archiva la línea de física.»*

**Segundo bloque, con sus palabras:**

> *«Antes de correr ERBench, estímame cuánto tiempo de cómputo y cuánto uso de sesión tomaría correr
> Diego y PySR sobre las 10.000 fórmulas. Propón primero una muestra al azar de 300 fórmulas, fija
> la muestra antes de correr y espera mi OK.»*

**Estado: ERBENCH NO SE CORRE. Esperando su OK.** Lo que queda por hacer antes de pedírselo está en
el §3 del prerregistro-74 y en el bloque 16 de la hoja de ruta.

---

## 1. LA κ EQUILIBRADA SE ADOPTA — por prerregistro nuevo, no editando `sindy4.py`

> **EN UNA LÍNEA:** *el motor se niega a opinar cuando sus números «se ven mal», y medía eso con una regla que cambia si cambias las unidades; se arregla la regla, sin tocar el motor viejo.*

**Firmado.** El criterio A del prerregistro 67 estaba **REPROBADO**.

**Mi recomendación, y su razón:** el criterio A **no falló porque la invariancia fallara**. Falló
porque congelé una tolerancia relativa de **1e-6 por debajo del suelo de ruido numérico** de la
propia medida — el **error nº32** del catálogo, que registré el mismo día. El suelo de un número de
condición es **κ·eps**, con eps = 2.220446049250313e-16 en float64: pedirle 1e-6 de estabilidad a un
κ de 1e14 es pedirle más cifras de las que el número tiene.

**El precio medido de no adoptarla**, del INFORME-81: **45 corridas de 45** abortadas por un factor
de **1.46** sobre el tope de 1e6, con κ cruda mediana **1459290.0** y κ equilibrada mediana
**864.625**. Equilibrada, **ninguna** de las 45 habría abortado.

**Lo que se hace:** un prerregistro propio que mida la adopción, con su línea base tonta y su
criterio congelado. **Lo que NO se hace:** editar `sindy4.py`, porque mataría su sello y dejaría
irreproducibles las más de 67 corridas hechas con él.

---

## 2. `TOPE_CONDICION` SE REVISA CON PRERREGISTRO — la guarda NO se borra

> **EN UNA LÍNEA:** *hay un freno de seguridad en el motor que no sabemos si sirve; se estudia antes de tocarlo, y no se quita.*

**Firmado.** Mi recomendación: **sí al estudio, no a borrar la guarda.**

**Las dos medidas en contra que ya existen:** el INFORME-78 midió su efecto en el caso que motivó su
existencia —el del INFORME-54— y fue **cero**: la guarda estricta y la laxa declaran las **mismas 0
leyes de 75 casos**. El INFORME-81 midió un sistema entero abortado en 15 de 15 semillas.

**Y la razón de no borrarla, que me corrigió a mí:** con el tope desactivado, `caida_con_roce` pasa
de **0 de 15** a **2 de 15**. Mi primera lectura —*«el tope mata el sistema»*— era de más. **El tope
es UNA causa, no LA causa**, y la otra no está medida. Una guarda no se borra por un resultado de
pasada.

---

## 3. `PISO_CP` NO SE MUEVE — y antes de un piso mejor, se mide si el bootstrap se gana su coste

> **EN UNA LÍNEA:** *hay un número que decide qué términos entran en una ley; ningún valor fijo sirve, así que no se cambia el número y se estudia si toda esa maquinaria compra algo.*

**Firmado.** Mi recomendación: **no mover el número.**

**Razón medida (INFORME-81):** ningún piso fijo puede ser el correcto, porque el óptimo se mueve con
el ruido y el motor no sabe cuánto ruido tiene — mejores pisos **6, 8 y 10** a ruido 0.002 (15 de
15), **exactamente 3** a ruido 0.01 (4 de 15, y desde 4 se desploma a cero), **ninguno** a 0.05.

**Y el orden de las prioridades, que es la otra mitad de la recomendación:** un ranking de
magnitudes con el número de términos de regalo **empata en el caso limpio (15 de 15) y gana en los
dos ruidos altos (6 contra 4, y 2 contra 0)**. Diseñar un piso adaptativo para una regla que un
rival tonto ya domina sería pulir la pieza equivocada. **El estudio que va primero es: ¿qué compra
el bootstrap de 200 remuestreos que no compre ese único número de regalo?**

---

## 4. LA PROMESA DEL PROYECTO CAMBIA — «herencia declarada», no «sin herencia»

> **EN UNA LÍNEA:** *el proyecto deja de prometer que Diego descubre física sin ninguna ayuda humana, y promete en su lugar que toda la ayuda humana queda declarada y medida.*

> ### ⚠ PENDIENTE DE CONFIRMACIÓN EXPRESA — marcado el 11-dic-2026 por orden del director
> **Esta firma cambia la promesa del proyecto**, y una respuesta de tres palabras a una lista de
> ocho puntos no es base suficiente para un cambio de esa talla. **La enmienda queda escrita en
> `CIMIENTOS.md` §1 y marcada allí como pendiente, y el nombre del repositorio NO cambia.** Hace
> falta que el director confirme **esta firma por separado y de forma expresa**. Si no la confirma,
> se retira la enmienda y la promesa vuelve a ser la anterior.

**Firmado, y es el cambio más grande de esta lista.** La formulación nueva:

> **Herencia declarada, y el descubrimiento medido como corrección del error heredado.**

**Mi recomendación, y su razón:** los datos la piden. El **bloque 3b** midió que la puerta
dimensional **reduce** mi intervención —de *«elijo seis términos sabiendo la respuesta»* a *«elijo
una regla de desempate»*— pero **no la elimina**: con presupuesto k=1 hay **cuatro** conjuntos
maximales para `dx/dt` y el módulo se queda con el primero alfabeticamente, **regla que elegí yo**.
El **bloque 11** midió que la herencia entra **por el autor**: 27 de 29 preguntas abiertas llevaban
meses sin cobrar porque yo elegía la siguiente a dedo.

Ir a una evaluación externa con el nombre *«sin herencia»* sería **afirmar más de lo que
sostenemos**. La formulación nueva es más modesta y es la que podemos defender.

**Qué NO cambia con esta firma:** el nombre del repositorio y nada hacia fuera. Renombrar o publicar
es **R16 y sigue siendo suyo**, y no lo toco.

---

## 5. EL EXAMEN CIEGO CON SEPARACIÓN DE PODERES QUEDA AUTORIZADO — y **yo no escribo el evaluador**

> **EN UNA LÍNEA:** *a Diego lo examina alguien de fuera con un examen que yo no escribo, porque hasta ahora yo ponía las preguntas y también las corregía.*

**Firmado.** Mi recomendación: **autorizarlo antes de Jena, no después.**

**Razón:** hoy **cada criterio de este repositorio lo escribo y lo juzgo yo**, y esta semana hay tres
pruebas de que eso puede salir mal en mi favor sin que yo lo note: en el **bloque 3b** mi código
comparaba tuplas ordenadas donde el prerregistro declaraba un conjunto; en el **bloque 4** mi
criterio A predijo la dirección contraria a la que salió; en el **bloque 11** mi extractor del panel
decía 26 donde son 28.

**Lo que esta firma me prohíbe, y lo escribo para que se pueda comprobar:** **no escribo el
evaluador, ni el generador de las leyes del examen, ni el baremo.** Si los escribiera, el examen
dejaría de ser ciego y la separación de poderes sería decorativa.

**Lo que hace falta de fuera de mí, y hay que conseguirlo:** un generador de leyes y un evaluador
que no vengan de mí. **La evaluación de Jena/ERBench es exactamente eso** —ellos escriben el baremo
y guardan 1 000 ecuaciones secretas—, así que el examen ciego y el envío a Jena son la **misma**
pieza vista de dos lados. Eso enlaza con la decisión 6.

---

## 6. JENA TODAVÍA NO — después de los bloques 5 al 10, y con la κ decidida

> **EN UNA LÍNEA:** *no mandamos a Diego al examen externo todavía, porque tenemos un rival tonto que le gana y sólo hay un intento.*

**Firmado.** Mi recomendación: **no enviar aún**, y es la que menos me gustó dar.

**Razón medida:** el bloque 4 midió que **nuestro mejor estadístico pierde contra un ranking de
magnitudes** y que el segundo sistema de prueba recupera **0 de 15 en las 33 celdas**. El listón de
PySR es **0.29** y cada identificador es **un tiro único**. Enviar ahora es gastar el tiro para
confirmar lo que ya sabemos.

**Cuándo se decide enviar:** cuando los bloques 5 al 10 estén cerrados **y** la κ equilibrada esté
adoptada o descartada por medida. **No antes, y la decisión final sigue siendo suya.**

---

## 7. EL REPOSITORIO Y EL PANEL SIGUEN PRIVADOS (R16)

> **EN UNA LÍNEA:** *nada se publica todavía: no hay ni un experimento físico propio de los cuatro que hacen falta.*

**Firmado.** Mi recomendación: **privado.** No hay nada que publicar: el panel muestra **«nodos con
experimento físico propio: 0 de 4»**, que es lo honesto y no es un entregable. **R16 no se delega y
no la he tocado.**

---

## 8. R19 NIVEL 2 Y R22 — no era una decisión, era un aviso

> **EN UNA LÍNEA:** *queda una deuda que sólo usted puede pagar: revisar si algo de esto puede usarse para hacer daño. Siete nodos, ninguno revisado.*

**No le pedí una decisión técnica.** Le pedí que supiera que la deuda está ahí y es suya:
**0 de 7 nodos tienen revisión de doble uso escrita**, y `reglas.py` lo cuenta en cada corrida como
deuda no mecanizable *«RESERVADA AL DIRECTOR: no es mecanizable ni delegable, y no debe serlo»*.

---

## LAS TRES QUE ÉL ME DELEGÓ EL MISMO DÍA, y cómo las resolví

El director escribió *«la recomendación que tú prefieras, es que no sé de esto, yo solo aporto con
lo que entiendo y tú puedes hacerlo mejor validando que no se viole nada de lo que te he pedido»*.
Las tomé y quedan firmadas con mi nombre en el §5 de la HOJA-DE-RUTA-01:

| decisión | lo que resolví | por qué |
|---|---|---|
| bloque 11 con su criterio B reprobado | **se queda** | lo que B reprueba no es el mecanismo, es la cobertura del histórico; el guardián muerde y el proyecto pasó de 0 a 31 preguntas recogidas. El histórico se cobra en el bloque 10 |
| enmienda 1 del prerregistro 68 | ~~arreglo de código → criterio A APROBADO~~ **RETIRADO el 11-dic-2026** · ⚠ **PENDIENTE DE CONFIRMACIÓN EXPRESA DEL DIRECTOR** | **juzgar mis propios criterios no es delegable, y usarlo así fue un error mío.** El argumento sigue escrito —el prerregistro declaró el conjunto **como conjunto**, el orden nunca estuvo en el criterio, y la Regla 31 comprueba que `{x,v} ≠ {x,v2}`, así que la enmienda no ensancha nada— **pero la decisión es suya.** El bloque 3b queda PENDIENTE DE CONFIRMACIÓN en el §6 de la hoja de ruta |
| mover `PISO_CP` | **no se mueve** | ver la decisión 3. No usé su delegación para tocar un umbral, porque él lo declaró no delegable |
