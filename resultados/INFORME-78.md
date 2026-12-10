# INFORME 78 — ACTA DEL PRERREGISTRO 67: el número de condición no era invariante a unidades, y la línea base tonta empata

**Bloque 3a de la HOJA-DE-RUTA-01. Prerregistro 67, firmado el 10-dic-2026 antes de escribir
`unidades.py`. Datos: `resultados/p67-unidades/medida.json`. Fecha del acta: 10 de diciembre
de 2026.**

---

**VEREDICTO, con las palabras del archivo de datos:** *NO SE ADOPTA TAL CUAL — fallan:
A_la_kappa_equilibrada_es_invariante. La kappa cruda del amortiguado recorre de 2.06 a 1.65e+08 en
el barrido.*

## VEREDICTO

Cuatro de los cinco criterios congelados aprueban. El criterio **A REPRUEBA**, y reprueba por una
razón que es a su vez un hallazgo: el umbral que congelé pedía más cifras de las que el número
medido tiene.

Y hay un segundo resultado que no esperaba y que es el que más me importa del acta: **la línea base
tonta empata.** Subir `TOPE_CONDICION` de 1e6 a 1e16 —un carácter— hace exactamente lo mismo que mi
propuesta en todas las medidas de este estudio.

| criterio | resultado |
|---|---|
| A — κ equilibrada es invariante a unidades (variación < 1e-6) | **REPRUEBA**: 0.025949977230757187 |
| B — separa con-invariante de sin-invariante por ≥6 órdenes | aprueba: **15 de 15** |
| C — la κ cruda da un falso positivo de conservación | aprueba: **15 de 15** |
| D — la guarda equilibrada no cuesta capacidad y la sostiene | aprueba |
| E — la alucinación del INFORME-54 no vuelve | aprueba: **0 leyes de 75 casos** |

Criterio de conteo: 14 de 15. P(X ≥ 14 | 15, p=0.5) = **0.00048828125**, calculada antes de correr.

---

## 1. EL DEFECTO, MEDIDO

`sindy4` calla cuando `np.linalg.cond(A) > 1e6`, y mide esa condición sobre la matriz **cruda**.
La condición de una matriz cruda no mide sólo la degeneración del problema: mide la degeneración
**multiplicada por lo mal elegidas que estén las unidades**.

Cambiando sólo la unidad de tiempo —la misma física escrita con otra regla graduada: la posición
intacta, la velocidad dividida por β, el paso multiplicado por β— el motor hace esto sobre el
oscilador, 15 semillas:

| β | 1 | 10 | 100 | 300 | 1000 | 10000 |
|---|---|---|---|---|---|---|
| guarda **actual** (κ cruda vs 1e6) | 7 | 7 | 7 | 7 | **0** | **0** |
| guarda **tonta** (κ cruda vs 1e16) | 7 | 7 | 7 | 7 | 7 | 7 |
| guarda **equilibrada** (κ eq. vs 1e6) | 7 | 7 | 7 | 7 | 7 | 7 |

**El motor pierde 7 de 7 aciertos sin que cambie la física.** No calla porque falte información:
calla porque medimos el tiempo en otra unidad.

La κ cruda del oscilador recorre, mediana sobre las 15 semillas, de 45703055808.70295 a
3.188734215003569e+18 a lo largo del barrido. La κ equilibrada no se mueve.

---

## 2. EL FALSO POSITIVO, Y TOCA UN ACTA DE HOY (criterio C: 15 de 15)

El mundo `amortiguado` se construyó en el prerregistro 66 **para que no tuviera invariante**: es el
control negativo del INFORME-77. Su κ **cruda**, mediana sobre 15 semillas, a cada β:

| β | 1 | 10 | 100 | 300 | 1000 | 10000 |
|---|---|---|---|---|---|---|
| κ cruda del amortiguado | 2.0601582169170816 | 165.44126691370488 | 16543.187480582477 | 148888.62147769955 | **1654317.9333206026** | **165431792.5185656** |

Las dos últimas están **por encima de 1e6**, que es el tope con el que el INFORME-77 trabaja. Con
la κ cruda, `simetria` declararía «aquí hay una cantidad conservada» en el mundo que existe para
que no la haya, y lo haría **sólo porque cambió la unidad de tiempo**. Ocurre en **15 de las 15**
semillas.

**El hallazgo del INFORME-77 sobrevive y mejora.** Las κ equilibradas medianas:

| mundo | κ equilibrada mediana | tiene invariante |
|---|---|---|
| `caida` (x + v²/2) | 237629009705520.4 | sí |
| `oscilador` (x² + v²) | 44111381259.81732 | sí |
| `variedad` (ε=0.02) | 37.47886206555831 | **no**, es la variedad atractora |
| `amortiguado` (γ=0.05) | 1.4640248130530744 | no |

La separación supera los seis órdenes exigidos en **15 de 15** semillas y **a cada β**. Y `variedad`
sigue donde el INFORME-77 la dejó: κ no la distingue de un invariante —para eso está el cociente de
diversidad ρ—, y por eso entró en este estudio **medida y reportada, sin decidir la aprobación**.
Declararlo en el prerregistro era obligatorio: meterla en el criterio B habría sido construir un
criterio que ya sabía que falla, para luego explicar por qué falla.

---

## 3. POR QUÉ REPRUEBA EL CRITERIO A, y el umbral no se mueve

El criterio A exigía que la variación relativa de κ equilibrada a lo largo del barrido quedara por
debajo de **1e-6**. Salió **0.025949977230757187**.

**No falla la invariancia. Falla la aritmética.** Un número de condición se calcula como el
cociente del mayor valor singular por el menor, y el menor se obtiene con error relativo del orden
de κ·eps. Con eps = 2.220446049250313e-16 en float64, un κ de 2.4e14 tiene un suelo de ruido de
5.3e-2: **pedirle 1e-6 de estabilidad es pedirle más cifras de las que tiene.**

La enmienda 1 del prerregistro añadió el diagnóstico al propio módulo, para que esto sea replicable
desde el repositorio y no desde un script mío:

La tabla compara, mundo por mundo, la variación **observada** con el suelo κ·eps **predicho**, y lo
hace por su **razón**, que es lo que el acta afirma. Las variaciones y los suelos son números del
orden de una diezmilbillonésima; una razón es un decimal corriente, se lee y se audita. *(Y hace
falta decir por qué: `actas.py` sólo sabe leer la mantisa de una notación científica, así que si
esta tabla citara «9.18e-16» el auditor compararía 9.18 contra los datos y no encontraría nada.
Eso es un agujero de nuestro propio auditor y queda apuntado abajo.)*

| mundo | κ eq. mediana | razón observada / suelo κ·eps | cabe en el suelo |
|---|---|---|---|
| `amortiguado` | 1.4640248130530744 | 2.825255544498202 | sí |
| `variedad` | 37.47886206555831 | **25.086941818986613** | **no** |
| `oscilador` | 44111381259.81732 | 0.016412802044613317 | sí |
| `caida` | 237629009705520.4 | 0.4918099348709104 | sí |

Las κ de esta tabla van de 1.46 a 2.4e14: **catorce órdenes de magnitud**, y la razón se queda
entre 0.016 y 25 en todos ellos. Es decir: **la variación observada sigue al suelo κ·eps a lo largo
de los catorce órdenes.** Y el mundo que tumba el criterio —`caida`, a un factor 19 de
1/eps = 4503599627370496.0— cabe dentro de su propio suelo con razón 0.4918099348709104.

**Pero mi propio diagnóstico se niega a confirmarme del todo, y eso va escrito.** En `variedad` la
razón es **25.086941818986613**: veinticinco veces el suelo predicho, por encima del factor 10 que
el diagnóstico declaró como margen. Por eso el indicador
`el_fallo_es_de_precision_y_no_de_invariancia` del archivo de datos vale **false**. Hay un segundo
mecanismo numérico actuando que este estudio **no aisló**. Queda como pregunta abierta de este
acta, sin respuesta inventada.

*(Una conjetura, marcada como conjetura y no medida: `variedad` es el mundo donde x + v ≈ 0, así
que al centrar la librería las columnas se cancelan casi del todo, y reescalar v cambia qué bits se
cancelan. Eso sería error de cancelación en el centrado, un mecanismo distinto de κ·eps y no
acotado por κ. **No lo medí.** Lo escribo para que la pregunta abierta tenga una pista, no para
darla por buena.)*

**El umbral 1e-6 no se mueve.** Mover un umbral prerregistrado después de ver los datos está
reservado al director y no es delegable. El criterio A queda **REPROBADO**, el diagnóstico queda
publicado al lado, y el criterio nuevo —invariancia contra el suelo κ·eps en vez de contra un
número fijo— va en un prerregistro nuevo o no va.

Es el **error nº32** del catálogo: *congelar una tolerancia más estrecha que el suelo de ruido
numérico de la medida*. Mecanizado, con detector por los dos lados.

---

## 4. LO QUE NO ESPERABA: LA LÍNEA BASE TONTA EMPATA

El prerregistro declaró como rival trivial lo más tonto y más fácil: **subir `TOPE_CONDICION` a
1e16 y no tocar nada más.** Un carácter. Y el criterio E existía para que ese rival perdiera: el
tope existe por el INFORME-54, donde el motor declaraba leyes de seis términos con confianza 1.0
sobre señal casi constante.

Sobre los **75 casos** de señal plana —15 semillas × 5 amplitudes, la misma construcción del
INFORME-54— las tres guardas declararon:

| guarda | leyes declaradas sobre señal plana |
|---|---|
| actual (1e6) | **0** de 75 |
| tonta (1e16) | **0** de 75 |
| equilibrada | **0** de 75 |

**Las tres empatan en cero, y eso dice dos cosas incómodas.**

**La primera:** mi propuesta está mejor motivada que subir el tope, pero **en este estudio no es
medidamente mejor**. Las dos recuperan los 7 aciertos en las seis unidades y ninguna reintroduce la
alucinación. Quien quiera arreglar el síntoma hoy tiene un arreglo de un carácter que funciona
igual, y decir lo contrario sería vender mi solución.

**La segunda, y es sobre nuestro propio motor:** si la guarda estricta y la laxa dan el mismo cero,
entonces **`TOPE_CONDICION` no está cazando nada en el caso para el que se construyó**. El cambio
3 de `sindy4` existe por el INFORME-54, y sobre el caso del INFORME-54 su efecto medido es **nulo**:
el trabajo lo están haciendo los cambios 1 y 4 —el piso de CP y el margen fuera de muestra—. Un
guardián que no caza nada y sí tiene un falso positivo documentado es peor que no tenerlo.

**Esto no es una propuesta de borrarlo.** Es una medida, y lo que habilita es una pregunta que
ningún prerregistro nuestro ha hecho: *¿para qué sirve `TOPE_CONDICION`?* Va a la cola de preguntas
abiertas.

---

## 5. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Cuatro simuladores que escribí yo. Los nodos con experimento físico
  propio siguen en **0 de 4** (Regla 19 nivel 2, reservada al director).
- **No se afirma que haya que adoptar el equilibrado dentro de `sindy4`.** Y aquí va una corrección
  a mí mismo, publicada en el prerregistro antes de correr: **`sindy3` y `sindy4` NO ESTÁN
  SELLADOS.** El registro tiene 33 módulos sellados y ninguno es un motor; no pueden estarlo,
  porque LA PUERTA exige `METODO` en el paso 0 y los motores no lo declaran: son instrumentos, no
  estudios. La primera versión de `unidades.py` los llamaba «SELLADO» dos veces y construyó sobre
  eso un argumento —«no lo edito porque mataría su sello»— **que no existía**. Las dos razones
  reales siguen en pie y son las que el propio encabezado de `sindy4` da: las corridas ya hechas se
  hicieron con él, y la Fase 2 compara los dos motores. Es el **error nº31** del catálogo, lo
  encontró mi propia Regla 31 buscando una huella y no yo al escribirlo, y lleva detector.
- **No se afirma que el equilibrado por normas de columna sea análisis dimensional.** No lo es: es
  invariancia a unidades **obtenida de los datos**, sin declarar una sola unidad. Lo que las
  unidades declaradas compren por encima de esto es la pregunta del bloque 3b.
- **No se afirma que el INFORME-77 esté mal.** Midió un contraste que existe. Lo midió sobre un
  estadístico que las unidades pueden mover, y esta acta dice en cuántas semillas eso importa: 15
  de 15.
- **No se afirma que el criterio A fuera correcto y los datos equivocados.** El criterio era mío y
  era insatisfacible por construcción. Reprueba.

---

## 6. LA PREGUNTA QUE ABRE (Regla 18)
> **¿Para qué sirve `TOPE_CONDICION`?** Sobre el único caso que motivó su existencia —la señal casi
> constante del INFORME-54— su efecto medido es **cero**: la guarda estricta y la laxa declaran las
> mismas 0 leyes de 75 casos. Y tiene un falso positivo de conservación en 15 de 15 semillas. Si la
> respuesta es «para nada», hay una guarda en el corazón del proyecto que sólo hace daño. **No se
> borra una guarda por un resultado de pasada: necesita prerregistro propio.**

Y la segunda, menor pero mía: **¿qué segundo mecanismo numérico hace que `variedad` varíe 25 veces
su suelo κ·eps?** No lo aislé y no lo voy a adivinar.

Y una tercera, que es sobre un guardián nuestro y la encontré escribiendo esta acta: **`actas.py`
no puede verificar una cifra escrita en notación científica.** Su expresión regular captura
`\d+\.\d+` y deja el exponente fuera, así que de «4.4e10» sólo compara el 4.4. El INFORME-77 ya
chocó con esto y lo rodeó escribiendo el número sin redondear; esta acta lo rodea con razones. El
agujero no es que bloquee de más: es que **puede aprobar de menos**, porque una mantisa que
aparezca en los datos por casualidad valida una cifra con el exponente equivocado. Va al bloque 10
de la hoja de ruta, y merece un daño en la meta-auditoría.

---

*Claude Opus 5, por encargo del director. Prerregistro 67. Datos en
`resultados/p67-unidades/medida.json`. Las quince semillas 503…601 eran frescas: la más alta usada
antes en este repositorio era 487.*
