# INFORME 79 — ACTA DEL PRERREGISTRO 68: el diccionario se genera sin que yo elija nada, y el presupuesto de constantes tiene un precio exacto

**Bloque 3b de la HOJA-DE-RUTA-01. Prerregistro 68, firmado el 10-dic-2026 antes de escribir
`diccionario.py`. Datos: `resultados/p68-diccionario/medida.json`. Fecha del acta: 10 de diciembre
de 2026.**

**VEREDICTO, con las palabras del archivo de datos:** *EL DICCIONARIO SE GENERA SIN QUE YO ELIJA
NADA Y NO CUESTA CAPACIDAD — el generado con un presupuesto de una constante acierta 15/15 en el
oscilador contra 15/15 del diccionario que elegí a mano y 1/15 del azar; y con el presupuesto en uno
el arrastre cuadrático queda prohibido (0/15) y con dos se recupera (15/15).*

---

## VEREDICTO

**Los cinco criterios aprueban.** Y uno de ellos sólo aprueba tras una enmienda que publico con las
dos versiones y que **dejo como decisión del director**, porque tiene la forma de una
racionalización: ver la sección 5.

| criterio | resultado |
|---|---|
| A — el generador reproduce el cálculo exacto del banco | aprueba *(ver enmienda 1)* |
| B — el generado no cuesta capacidad en el oscilador | aprueba: **15 contra 15** |
| C — la puerta no es un diccionario pequeño cualquiera | aprueba: **15 contra 1** |
| D — el presupuesto cuesta en el arrastre cuadrático | aprueba: **0 con k=1, 15 con k=2** |
| E — el nulo calla | aprueba: **0 y 0** |

---

## 1. LO QUE ESTÁBAMOS HACIENDO MAL, y es la fuga por el autor en su forma más concreta

El diccionario de los motores tiene seis piezas: `1, x, v, x², xv, v²`. **Las elegí yo, y las elegí
porque sé que la ley del oscilador es cuadrática.** Diego no hereda física por sus datos: la hereda
por mí, que escribo su diccionario sabiendo la respuesta. Eso es lo que el análisis estratégico de
hoy señaló como el problema central del proyecto.

La puerta dimensional lo sustituye por un cálculo. Se declara el vector de exponentes de unidades de
cada canal y se generan los monomios admisibles. **Pero el análisis dimensional puro prohíbe la ley
verdadera:** `dv/dt` tiene dimensión L/T² y ningún monomio de `x` y `v` la tiene. Hace falta
postular una constante.

La salida no es rendirse: es **contarlas**. Un conjunto de monomios es admisible con **presupuesto
k** si la matriz de las diferencias dim(θ) − dim(objetivo) tiene **rango ≤ k**. Eso convierte *k*
—cuántas constantes dimensionales me permito postular— en una **perilla declarable**.

**Lo que la puerta genera, calculado en aritmética exacta de racionales y sin tocar los datos:**

| objetivo | presupuesto | conjuntos admisibles maximales |
|---|---|---|
| `dx/dt` | k=0 | `[['v']]` — y nada más |
| `dv/dt` | k=0 | `[]` — **nada es admisible** |
| `dv/dt` | k=1 | `[['x','v'], ['v2'], ['x2'], ['xv']]` |
| `dv/dt` | k=2 | `[['x','v','x2','xv','v2']]` — todo: la puerta deja de hacer nada |

**Tres cosas que esta tabla dice y que no son mías:**

1. Con **cero** constantes postuladas, el único conjunto admisible para `dx/dt` es `{v}`, que es
   exactamente la primera ecuación verdadera. **La identidad cinemática sale sin postular nada.**
2. Con cero constantes, para `dv/dt` no hay **nada**. La segunda ecuación **necesariamente** postula
   una constante dimensional, y eso es correcto: es lo que hace ω.
3. Con **una** constante, el único conjunto de más de un término para `dv/dt` es `{x, v}` — el
   oscilador lineal. **Los tres términos cuadráticos que yo puse a mano nunca fueron admisibles
   junto a nada.** El término constante `1` tampoco: junto a `{x,v}` ya pide k=2.

**De dónde salen los exponentes, y es la parte que hay que mirar con desconfianza.** Decir «x es una
longitud» es conocimiento humano. Pero en nuestro montaje **v se calcula diferenciando x**, así que
«v es x por unidad de tiempo» es un hecho del **instrumento**, no de la física: el vector de
exponentes de `v` se deriva de la tubería de medida. Lo que queda como declaración humana es la
elección de dos dimensiones base y el exponente de `x`.

---

## 2. EL RESULTADO: el generado iguala al elegido a mano, y el azar no se acerca

Quince semillas frescas (607…691, la más alta usada antes era 601). Los tres brazos corren sobre
**la misma trayectoria** de cada semilla —declarado en `comparten_datos`— porque es la única forma
de atribuir una diferencia al diccionario y no a los datos.

| brazo | diccionario de `dv/dt` | aciertos en el oscilador |
|---|---|---|
| **GENERADO, k=1** | `['x','v']` — *yo no elegí ninguno* | **15 de 15** |
| A MANO | `['x','v','x2','xv','v2']` — *los elegí yo* | 15 de 15 |
| AL AZAR | dos monomios al azar, mismo tamaño | **1 de 15** |

**El diccionario generado recupera la ley en las quince semillas, exactamente igual que el que elegí
sabiendo la respuesta, y el rival al azar acierta una.** El brazo generado gana al azar en 14 de las
15 semillas.

**El rival al azar no se evalúa contra media moneda, y eso importa.** Hay diez pares de monomios no
constantes y sólo uno es `{x, v}`, así que su probabilidad de acertar por casualidad es
**0.1** — esperaría 1.5 aciertos de 15, y sacó 1. Los dos umbrales del criterio C se derivan de ese
nulo y no los elegí yo:

| umbral congelado | P bajo el nulo correcto (n=15, p=0.1) |
|---|---|
| el generado debe llegar a 10 de 15 | **1.8662024800000012e-07** |
| el azar no debe pasar de 4 de 15 | **0.012720483641251007** |

El primero es **un conteo que ningún sorteo alcanza**: el generado llegó a 15. El criterio de
conteo de los demás brazos usa 14 de 15 con P(X ≥ 14 | 15, p=0.5) = **0.00048828125**, calculada
antes de correr.

**Y el nulo calla:** sobre ruido puro, **0 de 15**; sobre la trayectoria barajada, **0 de 15**. Hacía
falta comprobarlo, porque un diccionario de dos columnas es más fácil de ajustar a cualquier cosa
que uno de cinco.

---

## 3. EL PRECIO DEL PRESUPUESTO, medido

El segundo sistema existe sólo para medir el coste: un oscilador con **arrastre cuadrático**,
`dv/dt = −x − μ·v²` con μ = **0.3**. Necesita **dos** constantes independientes: una con 1/T² para
el término elástico y otra con **1/L** para el arrastre, porque [v²] = L²/T² y el objetivo es L/T².
Dimensionalmente `{x, v²}` pide k=2 — y la tabla de la sección 1 lo confirma: con k=1, `v²` aparece
**sólo en solitario**.

| brazo | aciertos en el arrastre cuadrático |
|---|---|
| GENERADO con **k=1** | **0 de 15** — su ley verdadera es inadmisible |
| GENERADO con **k=2** | **15 de 15** |
| A MANO | 15 de 15 |
| AL AZAR | 0 de 15 |

**Con un presupuesto de una constante, el motor no puede ni expresar la ley del arrastre, y calla en
las quince semillas. Subiendo el presupuesto a dos, la recupera en las quince.** Eso **no es un
defecto de la puerta: es contabilidad dimensional correcta.** No se puede escribir esa ley sin
postular dos constantes independientes, y la puerta se niega a dejarte fingir que no lo haces.

**Y eso es lo que convierte a k en algo más que un parámetro.** El precio de la honestidad
dimensional es exactamente el conjunto de leyes que quedan fuera, y la puerta lo cobra por
adelantado y por escrito, en vez de dejar que el diccionario lo pague en silencio con términos que
el autor metió porque sabía la respuesta.

---

## 4. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Dos simuladores que escribí yo. Los nodos con experimento físico
  propio siguen en **0 de 4** (Regla 19 nivel 2, reservada al director).
- **No se afirma originalidad.** El análisis dimensional en regresión simbólica **está publicado**.
  Lo que **no he verificado** es si la formulación por **presupuesto de constantes** lo está. Si lo
  está, esto es una reimplementación, y decirlo entonces no será una concesión sino el hecho.
  Verificarlo es trabajo del bloque 10 y **no se reclama nada hasta que esté verificado**.
- **No se afirma que esto elimine la fuga por el autor.** Elimina **una** elección mía —los términos
  del diccionario— y la sustituye por otras dos que siguen siendo mías: las dimensiones base y el
  presupuesto. La diferencia es que ahora están **declaradas y contadas**. Eso es **menos** herencia,
  no cero herencia, y la enmienda 2 nombra una tercera que no vi al planificarlo.
- **No se afirma que `{x,v}` sea «la respuesta correcta».** Es lo que la contabilidad dimensional
  admite con k=1. Que coincida con la ley verdadera del oscilador es el resultado medido, no una
  premisa.
- **No se afirma que generalice.** Son dos sistemas de dos canales y grado 2. Lo que pase con más
  canales, más grado o dimensiones base distintas no lo sé.

---

## 5. ENMIENDA 1, Y LA DEJO EN MANOS DEL DIRECTOR

La primera corrida dio **FALLO en el criterio A**, y el motivo **no era el generador**. Las tres
condiciones que el prerregistro declara se cumplen: `dx/dt` con k=0 da `[['v']]`; `dv/dt` con k=0
da `[]`; `dv/dt` con k=1 da `[['x','v']]` como único maximal de más de un término. El fallo era que
codifiqué la tercera como `== [("v","x")]` —una **tupla ordenada**— cuando el prerregistro la
declara como **{x, v}**, que es un **conjunto**. El generador devuelve `("x","v")`.

**Esto tiene la forma exacta de una racionalización** —«el criterio falló, pero en realidad era un
bug, y arreglándolo aprueba»— así que no lo resuelvo escondiéndolo:

- **El archivo de datos lleva las dos versiones.** `enmienda_1_criterio_A` contiene
  `A_como_estaba_codificado_comparando_el_ORDEN` = **false** y
  `A_como_lo_declara_el_prerregistro_comparando_el_CONJUNTO` = **true**, con lo que el generador
  devuelve y lo que la versión codificada exigía. **Nada se borra.**
- **La evidencia de que no cambia el criterio, verificable sin creerme:** el texto del prerregistro
  escribe `{x, v}` con llaves de conjunto y está en el repositorio con fecha anterior a la corrida;
  y la ficha de sanidad de `diccionario.py`, escrita antes de correr, **ya aceptaba los dos
  órdenes**. No se mueve un umbral, no se afloja un conteo, no se añade una excepción.
- **Y se comprueba que no afloja de más:** la Regla 31 incluye el caso de que comparar por conjunto
  **siga distinguiendo** `{x,v}` de `{x,v²}`.
- **Es su decisión.** Si el director lo considera un cambio de criterio después de ver los datos, el
  criterio A queda **REPROBADO** y este acta se lee con cuatro de cinco, como el INFORME-78. Mi
  juicio es que es un defecto de implementación; **mi juicio sobre mi propio favor es exactamente lo
  que esta regla existe para no dejarme usar.** Los dos números están publicados para que decida sin
  tener que creerme.

## 6. ENMIENDA 2 — la elección mía que queda, nombrada como deuda

Con k=1 hay **cuatro** conjuntos maximales para `dx/dt` —`[['v','v2'], ['v','x2'], ['v','xv'],
['x','v']]`— y el módulo se queda con **el primero en orden alfabético**, que es `['v','v2']`. La
regla es fija y declarada, pero **la elegí yo**. Así que la puerta no elimina mi intervención: la
reduce de «elijo seis términos sabiendo la respuesta» a «elijo una regla de desempate entre
conjuntos que la dimensión ya permite».

En este estudio no cambió nada —la ley verdadera de `dx/dt` es `{v}`, subconjunto de los cuatro, y
el motor la encontró en 15 de 15— **pero en otro sistema podría cambiar el resultado**. Los cuatro
empates están en el archivo de datos, en `empates_de_la_puerta`, para que la elección sea visible.
**Se declara como deuda, no como arreglada.**

---

## 7. LA PREGUNTA QUE ABRE (Regla 18)
> **¿Cuánto hay que subir el presupuesto para que la puerta dimensional deje de servir de nada?**
> Con k=2 y grado 2 el conjunto admisible ya es **el diccionario completo**: la puerta no prohíbe
> ni un término. Es decir, el poder de la puerta no es una propiedad suya, sino de la **razón entre
> el presupuesto y el número de dimensiones base**. Con dos dimensiones base, k=2 ya lo permite
> todo. **Eso predice que la puerta dimensional se vuelve inútil en cuanto el sistema necesita
> tantas constantes como dimensiones base tiene** — y si eso es cierto, el método no escala a la
> física de verdad, donde las constantes abundan. Hay que medirlo con más dimensiones base (añadir
> masa) y más grado, y es un prerregistro propio.

---

*Claude Opus 5, por encargo del director. Prerregistro 68. Datos en
`resultados/p68-diccionario/medida.json`. Rangos calculados en aritmética exacta de racionales: un
rango con tolerancia es un rango inventado, y el error nº32 acaba de costarnos un criterio entero.*
