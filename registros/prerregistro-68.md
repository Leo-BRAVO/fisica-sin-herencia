# Prerregistro 68 — EL DICCIONARIO GENERADO, Y EL PRESUPUESTO DE CONSTANTES DIMENSIONALES — 10 de diciembre de 2026
**Bloque 3b de la HOJA-DE-RUTA-01. Autorizado por el director. Peldaño (Regla 9): Fase 1.**
**Estado: FIRMADO después de la lectura previa del catálogo (constancia de `disciplina.py --antes
diccionario`, leída con 32 errores en el catálogo) y antes de escribir `diccionario.py`.**

---

## 0. LO QUE ESTÁBAMOS HACIENDO MAL, y es la fuga por el autor en su forma más concreta

El diccionario de los motores tiene seis piezas: `1, x, v, x², xv, v²`. **Las elegí yo.** Y el
análisis estratégico del 10-dic-2026 señaló por qué eso es el problema central del proyecto: las
elegí **porque sé que la ley del oscilador es cuadrática**. Diego no hereda física por sus datos;
la hereda por mí, que escribo su diccionario sabiendo la respuesta.

La propuesta es que el diccionario **deje de ser una elección y pase a ser una consecuencia**: se
declara el vector de exponentes de unidades de cada canal medido, y se generan todos los monomios
dimensionalmente admisibles.

**Y aquí está el problema que hace interesante al bloque, y que no vi al planificarlo.** El análisis
dimensional puro **prohíbe la ley verdadera**. El objetivo `dv/dt` tiene dimensión L/T², y ninguno
de los monomios de `x` y `v` la tiene: hace falta una constante con dimensión 1/T². Es decir, no se
puede escribir la segunda ecuación del oscilador sin **postular una constante dimensional**.

La salida no es rendirse: es **contar las constantes**. Un monomio θ es compatible con un objetivo
de dimensión *d* si la diferencia dim(θ) − *d* la puede cubrir alguna de las constantes que uno se
permite postular. Para un **conjunto** de monomios, eso es que la matriz de esas diferencias tenga
**rango ≤ k**, donde *k* es el **presupuesto**: cuántas constantes dimensionales independientes
estoy dispuesto a inventar.

**Medido por fuerza bruta en el banco antes de firmar esto**, sobre los canales `x = (L¹T⁰)` y
`v = (L¹T⁻¹)`, con monomios hasta grado 2 y rangos calculados en aritmética **exacta de racionales**
(sin flotantes y sin tolerancias inventadas):

| objetivo | presupuesto | conjuntos admisibles maximales |
|---|---|---|
| `dx/dt` (L/T) | **k=0** | **{v}** — y nada más |
| `dx/dt` | k=1 | {v,x}, {v,xv}, {v,x²}, {v,v²} |
| `dv/dt` (L/T²) | **k=0** | **∅ — nada es admisible** |
| `dv/dt` | **k=1** | **{x, v}**; y {x²}, {xv}, {v²} sólo en solitario |
| `dv/dt` | k=2 | {v, v², x, xv, x²} — todo: la puerta deja de hacer nada |

**Tres cosas que esta tabla dice y que no son mías:**

1. Con **cero** constantes postuladas, el único conjunto admisible para `dx/dt` es **{v}**, que es
   exactamente la primera ecuación verdadera. La identidad cinemática sale **sin postular nada**.
2. Con cero constantes, para `dv/dt` no hay **nada**. La segunda ecuación **necesariamente** postula
   una constante dimensional, y eso es correcto: es lo que hace ω.
3. Con **una** constante, el único conjunto admisible de más de un término para `dv/dt` es
   **{x, v}** — el oscilador lineal. **Los tres términos cuadráticos que yo puse a mano nunca
   fueron admisibles junto a nada.** El término constante `1` tampoco: dim(1) − *d* = (−1, 2) no es
   colineal con (0,2) ni con (0,1), así que `1` junto a {x,v} ya pide k=2.

Eso convierte **k en una perilla**: cuántas constantes del mundo me permito postular. Y es una
perilla **declarable en el libro mayor de herencia**, que es donde debería estar.

**De dónde salen los exponentes, y esta es la parte honesta.** Decir «x es una longitud» es
conocimiento humano. Pero hay una versión más débil y defendible: en nuestro montaje **v se calcula
diferenciando x**, así que «v es x por unidad de tiempo» es un hecho del **instrumento**, no de la
física. El vector de exponentes de `v` se **deriva de la tubería de medida** sin meter física. Lo
que queda como declaración humana es la elección de **dos dimensiones base** y el exponente de `x`,
y eso se declara y se cobra, no se esconde.

**Lo que NO sé y no voy a afirmar:** el análisis dimensional en regresión simbólica **existe
publicado** —el frente de investigación lo dice—. Lo que no he verificado es si la formulación por
**presupuesto k** está publicada. **No se reclama originalidad en este prerregistro.** Verificarlo
es trabajo del bloque 10.

---

## 1. LA PREGUNTA

¿Recupera el motor la ley del oscilador con un diccionario **generado** a partir de los exponentes
del instrumento y un presupuesto de **una** constante dimensional —sin que yo haya elegido ni un
término— tan bien como con el diccionario de seis piezas que elegí a mano? ¿Y cuánta capacidad
cuesta el presupuesto cuando el sistema verdadero necesita **dos** constantes?

---

## 2. EL SUJETO (error nº18: el sujeto es lo que el estudio MIDE)

El **sujeto es el diccionario**: el conjunto de monomios candidatos, comparado en tres versiones
—generado, a mano, y al azar—. **No** es el motor, que es entrada y se usa igual en los tres
brazos. **No** es la regla de decisión, que se **importa** de `sindy4` y no se toca.

**Cómo se compara sin editar el motor.** `sindy4` lleva su diccionario fijo. Un diccionario
distinto se aplica **enmascarando columnas** de la matriz de diseño: se construye con la forma
débil de `sindy3` y se corre la regla de decisión de `sindy4` —sus propias `_cp`, `_ols` y
`_gana_a_la_linea_base`, **importadas**— sobre el subconjunto de columnas que cada diccionario
admite. Es exactamente lo que hace una puerta dimensional: restringir los candidatos. Y así la
única diferencia entre los tres brazos son **las columnas**, no el algoritmo.
**Los motores no se editan,** y la razón correcta —comprobada esta vez, error nº31— es que las
corridas ya hechas se hicieron con ellos y la Fase 2 compara los dos motores: `sindy3` y `sindy4`
**no tienen sello** y nunca lo tuvieron, porque LA PUERTA exige `METODO` y los motores no lo
declaran.

---

## 3. LOS TRES BRAZOS

- **GENERADO.** Los monomios que la puerta dimensional admite, con el presupuesto declarado. Para
  `dv/dt` con k=1: `{x, v}`. **Yo no elijo ninguno.**
- **A MANO.** Las seis piezas de siempre, `1, x, v, x², xv, v²`. Es el **titular**, no la línea base
  tonta: lo que hay que batir o igualar.
- **AL AZAR.** La **línea base tonta** (Regla 11): un diccionario del **mismo tamaño** que el
  generado, sacado al azar de los monomios disponibles, con semilla declarada. *Si un par
  cualquiera de monomios funciona igual que el par que la puerta dimensional elige, la puerta no
  está haciendo nada* — y ése es el modo en que este estudio puede resultar vacío.
  El azar es tonto de verdad y no cómodo (error nº20): hay 10 pares de monomios no constantes y
  sólo uno es `{x, v}`, así que el rival acierta por casualidad el 10% de las veces.

---

## 4. LOS DOS SISTEMAS, y el segundo existe para medir el coste

- **OSCILADOR** `dv/dt = −x`. Necesita **una** constante dimensional. El presupuesto k=1 admite su
  ley.
- **ARRASTRE CUADRÁTICO** `dv/dt = −x − μ·v²`, con μ declarado. Necesita **dos** constantes
  independientes: una con 1/T² (la ω del término elástico) y otra con **1/L** (porque [v²] = L²/T²
  y el objetivo es L/T², así que μ tiene dimensión de inverso de longitud). Y dimensionalmente
  dim(x) − *d* = (0,2) y dim(v²) − *d* = (1,0) **no son colineales**, así que **{x, v²} pide k=2** —
  lo confirma la tabla de la sección 0, donde `v²` con k=1 aparece **sólo en solitario**.
  **Con k=1 su ley verdadera es inadmisible y el motor tiene que callar.** Eso no es un defecto de
  la puerta: es contabilidad dimensional correcta. **Es el coste, y hay que medirlo.**

  **CAMBIO HECHO ANTES DE ESCRIBIR UNA LÍNEA DE CÓDIGO Y CON CERO DATOS DE ESTUDIO, y queda
  escrito:** el segundo sistema iba a ser Duffing, `dv/dt = −x − ε·x³`. No sirve. **`x³` no está en
  el diccionario de los motores**, que llega a grado 2, así que el brazo A MANO no podría recuperar
  la ley de Duffing ni en una semilla y la segunda mitad del criterio D —«con k=2 debe recuperarla
  en al menos tantas como A MANO»— se cumpliría contra un cero, sin medir nada. Es el error nº4 del
  catálogo, *criterio que no puede fallar*, y lo cacé al ir a programarlo, no al planearlo. El
  arrastre cuadrático vive **dentro** del diccionario existente, así que los tres brazos son
  comparables y la forma débil de `sindy3` se usa sin tocar.

**SEMILLAS = quince frescas, 607…691**: 607, 613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673,
677, 683, 691. Ninguna usada antes (la más alta usada hasta hoy es 601, del prerregistro 67).

---

## 5. LA POTENCIA, CALCULADA ANTES (error nº26)

n = 15. P(X ≥ 14 | 15, p=0.5) = 16/32768 = **0.00048828125**. Aguanta.

**Para el brazo AL AZAR el nulo no es media moneda sino p = 1/10**, porque hay 10 pares de monomios
no constantes y sólo uno es `{x, v}`. Todos los umbrales del criterio C se calculan contra esa
probabilidad, y las tres cifras quedan congeladas aquí:

| conteo | P bajo el nulo correcto (n=15, p=0.1) |
|---|---|
| X ≥ 5 | 0.012720484 |
| X ≥ 10 | 1.8662025e-07 |
| X ≥ 14 | 1.36e-13 |

---

## 6. LOS CRITERIOS CONGELADOS, todos con un lado por el que fallan

**A — EL GENERADOR REPRODUCE EL CÁLCULO EXACTO.** Para los canales declarados y grado 2, el
generador debe devolver: `dx/dt` con k=0 → `{v}` y sólo eso; `dv/dt` con k=0 → vacío; `dv/dt` con
k=1 → `{x, v}` como único maximal de más de un término. Rangos en aritmética exacta de racionales.
*Falla si:* mi implementación del rango o de la enumeración está mal. Es un control de
implementación de algo que el banco ya calculó por fuerza bruta.

**B — EL GENERADO NO CUESTA CAPACIDAD EN EL OSCILADOR.** Con k=1, el brazo GENERADO debe recuperar
la ley en **al menos tantas semillas** como el brazo A MANO, de 15.
*Falla si:* quitar los cuadráticos le quita algo al ajuste. Si falla, **la puerta dimensional cuesta
capacidad y se dice con el número**, que es lo que la hoja de ruta exigía desde el principio.

**C — LA PUERTA NO ES UN DICCIONARIO PEQUEÑO CUALQUIERA.** Dos mitades, las dos medidas contra el
nulo correcto —que **no** es media moneda, sino p = 1/10, porque hay 10 pares de monomios no
constantes y sólo uno es `{x, v}`—:
- el brazo GENERADO debe acertar en **≥ 10 de 15**. P(X ≥ 10 | 15, p=0.1) = **1.8662025e-07**: es
  un conteo que **ningún sorteo al azar alcanza**. Eso es exactamente lo que hay que demostrar: que
  la puerta hace algo que elegir dos monomios al azar no hace.
- el brazo AL AZAR debe acertar en **≤ 4 de 15**. P(X ≥ 5 | 15, p=0.1) = **0.012720484**.

*Falla si:* cualquier par de monomios sirve. Entonces el estudio es vacío y lo digo.

**CORRECCIÓN HECHA ANTES DE CORRER EL ESTUDIO, CON CERO DATOS DE ESTUDIO, Y QUEDA ESCRITA.** La
primera versión de este criterio decía «el generado debe ganarle al azar en 14 de 15 semillas». Lo
tumbó mi propia Regla 31: con la semilla 2 el brazo al azar sacó exactamente `['x','v']`, el par
correcto. **Acierta por casualidad 1 de cada 10 veces, así que esperaría ganar 1.5 de 15 semillas y
el criterio «14 de 15» habría fallado por la suerte del rival y no por un defecto de la puerta.**
Es primo del error nº32 —un criterio que no puede aprobar aunque todo funcione— y lo cacé antes de
correr porque la Regla 31 imprime lo que el rival saca. Los dos umbrales nuevos **se derivan del
nulo p=0.1**, no los elegí: uno es el conteo que ningún sorteo alcanza, el otro el que un sorteo
supera el 1.3% de las veces.

**D — EL COSTE DEL PRESUPUESTO, en el arrastre cuadrático.** Con k=1, el brazo GENERADO debe **NO**
recuperar su ley en **14 de 15** semillas; y con k=2 debe recuperarla en al menos tantas como el
brazo A MANO.
*Falla si:* k=1 la recupera igual —y entonces mi contabilidad dimensional está mal— o si k=2 no la
recupera —y entonces el problema no era el presupuesto—.

**E — EL NULO.** Sobre ruido puro y sobre la trayectoria barajada, el brazo GENERADO debe callar en
**15 de 15**.
*Falla si:* un diccionario de dos columnas declara leyes sobre nada. Un diccionario más pequeño es
más fácil de ajustar a cualquier cosa, así que este criterio es necesario y no decorativo.

---

## 7. LO QUE SE ESPERA, y qué se dirá EN CADA CASO

**Espero que A, C, D y E aprueben y que B sea el que sufra.** A lo calculó el banco. C y E son
mecánicos. D es contabilidad dimensional que ya hice a mano. **B es el que no sé:** `{x, v}` es el
soporte verdadero del oscilador, así que *debería* bastar — pero el margen fuera de muestra de
`sindy4` se mide contra la línea base constante, y con dos columnas el ajuste tiene menos holgura
para absorber el sesgo de discretización del integrador. Puede perder semillas por eso.

- **Si A, B, C, D y E aprueban:** se publica que **el diccionario del oscilador se puede generar sin
  que yo elija nada, y sin coste de capacidad**, con el presupuesto como única declaración. Es el
  arreglo de raíz de la fuga por el autor **para este caso**, y nada más que para este caso.
- **Si B falla:** se publica el número de lo que cuesta, y la puerta dimensional queda como una
  **compra**: menos herencia por menos capacidad, con el precio escrito.
- **Si C falla:** el estudio es vacío y se dice. Un diccionario pequeño cualquiera serviría y la
  puerta dimensional no aporta.
- **Si D falla con k=1 recuperando el arrastre:** mi contabilidad dimensional está mal y hay que
  rehacerla antes de seguir.
- **Si E falla:** un diccionario de dos columnas inventa leyes, y entonces **reducir el diccionario
  es peligroso**, no sólo honesto.

---

## 8. REGLA 31 — sobre MI PROCEDIMIENTO, los dos lados

1. **Control positivo.** Un canal declarado con exponentes distintos debe cambiar el conjunto
   admisible. Si declarar otras unidades no cambia nada, la puerta no está leyendo las unidades.
2. **Señuelo.** Un objetivo cuya dimensión ya coincide con un monomio debe admitirlo con **k=0**.
   Si hiciera falta presupuesto para lo que ya cuadra, el contador está mal.
3. **Monotonía, y es la relación metamórfica.** El tamaño del mayor conjunto admisible para `dv/dt`
   **no puede bajar** al subir el presupuesto, y **no puede subir** al bajarlo. Las dos mitades,
   porque una sola no distingue un contador correcto de una constante.
   **Las dos salen de un mecanismo, no de probar valores:** «rango ≤ k» es una condición más débil
   cuanto mayor es k, así que el conjunto admisible sólo puede crecer. Base **k=1** (tamaño 2) con
   factor 2 → debe **subir**; base **k=2** (tamaño 5) con factor 0.5 → debe **bajar**. Base
   distinta de cero las dos veces (error nº1).
4. **Aritmética exacta.** El rango se calcula sobre racionales y no sobre flotantes. Un rango con
   tolerancia es un rango inventado, y el error nº32 —congelar una tolerancia por debajo del ruido
   numérico— acaba de costarnos un criterio.
5. **La máscara no mira la respuesta.** Se comprueba en código que el conjunto admisible se calcula
   **sólo** con los exponentes declarados y la dimensión del objetivo, nunca con los datos. Si
   mirara los datos, la puerta podría elegir las columnas que mejor ajustan y el estudio sería una
   tautología.
6. **No toco lo sellado, y digo qué lo está.** `sindy3` y `sindy4` figuran como **sin sello** porque
   lo están; `simetria` y `unidades`, **vigentes**.

---

## 9. CUÁNDO SE ABANDONA (Regla 13, con número)

Si el criterio A falla y el fallo no es un error mío localizable en una tarde, el estudio se
abandona: significaría que mi formulación del presupuesto no es la que el banco calculó, y entonces
no hay nada que medir hasta rehacer el álgebra.

---

## 10. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Dos simuladores que escribí yo. Los nodos con experimento físico
  propio siguen en **0 de 4** (Regla 19 nivel 2, reservada al director).
- **No se afirma originalidad.** El análisis dimensional en regresión simbólica está publicado. Si
  la formulación por presupuesto también lo está, este estudio es una reimplementación y lo dirá.
  Verificarlo es del bloque 10.
- **No se afirma que esto elimine la fuga por el autor.** Elimina **una** elección mía —los
  términos del diccionario— y la sustituye por otras dos que siguen siendo mías: las dimensiones
  base y el presupuesto. La diferencia es que ahora están **declaradas y contadas**, no escondidas
  en una lista. Eso es menos herencia, no cero herencia.
- **No se afirma que el presupuesto sea gratis.** El criterio D existe para medir lo que cuesta.
- **No se afirma que `{x,v}` sea «la respuesta correcta».** Es lo que la contabilidad dimensional
  admite con k=1. Que coincida con la ley verdadera del oscilador es el resultado que hay que
  medir, no una premisa.

---

## ENMIENDA 1 — el criterio A se comparaba por ORDEN y aquí se declara por CONJUNTO

**Firmada el 10-dic-2026, DESPUÉS de la primera corrida del estudio, y por eso va marcada y
separada. Y va con una advertencia sobre sí misma.**

La primera corrida dio **FALLO en el criterio A**. El motivo **no era el generador**. Las tres
condiciones que la sección 6 declara se cumplen, medidas:

| condición declarada en la sección 6 | lo que devuelve el generador | ¿cumple? |
|---|---|---|
| `dx/dt` con k=0 → {v} y sólo eso | `[('v',)]` | sí |
| `dv/dt` con k=0 → vacío | `[]` | sí |
| `dv/dt` con k=1 → {x,v} único maximal de más de un término | `[('x','v')]` | sí |

El fallo era que codifiqué la tercera condición como `== [("v","x")]` —una **tupla ordenada**—
cuando esta sección la declara como **{x, v}**, que es un **conjunto**. El generador devuelve
`("x","v")`: el mismo conjunto en el otro orden.

**ESTO TIENE LA FORMA EXACTA DE UNA RACIONALIZACIÓN** —«el criterio falló, pero en realidad era un
bug, y arreglándolo aprueba»— y por eso no se resuelve escondiéndolo:

1. **El archivo de datos lleva las dos versiones.** `enmienda_1_criterio_A` contiene
   `A_como_estaba_codificado_comparando_el_ORDEN` (que **falla**) y
   `A_como_lo_declara_el_prerregistro_comparando_el_CONJUNTO`, con lo que el generador devuelve y
   lo que la versión codificada exigía. Nada se borra.
2. **La evidencia de que no es un cambio de criterio, y es verificable sin creerme:** el texto de
   la sección 6 escribe `{x, v}` con llaves de conjunto, y está en el repositorio con fecha
   anterior a la corrida; y la ficha de sanidad de `diccionario.py` —escrita antes de correr y
   visible en el commit— ya aceptaba **los dos órdenes**. **Ningún contenido del criterio cambia:**
   no se mueve un umbral, no se afloja un conteo, no se añade una excepción.
3. **Y se comprueba que la enmienda no afloja de más:** la Regla 31 incluye el caso de que comparar
   por conjunto **siga distinguiendo** `{x,v}` de `{x,v²}`. Si la enmienda hiciera pasar cualquier
   cosa, sería mover el criterio.
4. **Es una decisión del director.** Si él lee esto y lo considera un cambio de criterio después de
   ver los datos, el criterio A queda **REPROBADO** y el estudio se publica con cuatro de cinco,
   como el prerregistro 67. Mi juicio es que es un defecto de implementación y no un cambio de
   criterio; **mi juicio sobre mi propio favor es exactamente lo que esta regla existe para no
   dejarme usar.** Los dos números están publicados para que él decida sin tener que creerme.

## ENMIENDA 2 — lo que sigue siendo una elección mía, y hay que nombrarlo

Con k=1 hay **cuatro** conjuntos maximales para `dx/dt` —`{v,v²}`, `{v,x²}`, `{v,xv}`, `{x,v}`— y el
módulo se queda con **el primero en orden alfabético**. La regla es fija y está declarada, pero
**la elegí yo**, así que la puerta dimensional no elimina mi intervención: la reduce de «elijo seis
términos sabiendo la respuesta» a «elijo una regla de desempate entre conjuntos que la dimensión ya
permite». En este estudio no cambia nada —la ley verdadera de `dx/dt` es `{v}`, subconjunto de los
cuatro, y el motor la encuentra en 15 de 15— pero en otro sistema podría cambiar el resultado. Los
cuatro empates van al archivo de datos en `empates_de_la_puerta`, para que la elección sea visible
y no una línea escondida. **Se declara como deuda, no como arreglada.**

## 11. FIRMA

Firmado el 10 de diciembre de 2026, antes de escribir `diccionario.py`, con los datos de banco de
la sección 0 —la tabla de conjuntos admisibles, calculada por fuerza bruta sobre racionales— y
cero datos de estudio.

Claude Opus 5, por encargo del director.
