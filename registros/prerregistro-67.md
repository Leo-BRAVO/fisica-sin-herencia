# Prerregistro 67 — EL NÚMERO DE CONDICIÓN TIENE QUE SER INVARIANTE A UNIDADES — 10 de diciembre de 2026
**Bloque 3a de la HOJA-DE-RUTA-01. Autorizado por el director. Peldaño (Regla 9): Fase 1.**
**Estado: FIRMADO después de la lectura previa del catálogo (constancia de `disciplina.py --antes
puerta_dimensional`, leída con 30 errores en el catálogo) y antes de escribir `unidades.py`.**

---

## 0. LO QUE ESTÁBAMOS HACIENDO MAL, y esta vez acusa a un acta nuestra

El bloque 3 de la hoja de ruta decía: generar el diccionario a partir de las unidades declaradas.
Antes de escribirlo, la hoja de ruta me obligaba a resolver un aviso leído y no supuesto: comprobar
si nuestro arreglo de la invariancia de escala incluyó **normalización estadística de columnas**,
porque hay un caso publicado con 0% de éxito por hacer eso en lugar de análisis dimensional.

Lo comprobé. `sindy4.py:76` normaliza por `np.linalg.norm` de cada columna. Y mirándolo de cerca
**el aviso no muerde donde yo temía y sí muerde en otro sitio**, que es peor:

- Donde **no** muerde: no usamos las normas de columna para decidir qué monomios son admisibles.
  Las usamos para equilibrar el ajuste, y los pesos vuelven a sus unidades en la línea 179. Eso es
  álgebra exacta: mínimos cuadrados es equivariante a escalar columnas. El caso publicado del 0%
  es otra cosa.
- Donde **sí** muerde: `TOPE_CONDICION = 1e6` se aplica en la línea 155 a la condición de **A
  cruda**, antes de equilibrar. Y la condición de la matriz cruda no mide sólo la degeneración del
  problema: mide la degeneración **multiplicada por lo mal elegidas que están tus unidades**.

Lo medí en el banco antes de firmar esto, cambiando sólo la unidad de tiempo (x→x, v→v/β,
dt→βdt, que es la misma física escrita en otras unidades):

| β | cond(A) cruda | cond(A) equilibrada | qué hace el motor |
|---|---|---|---|
| 1 | 10.18 | 3.235 | ve la ley en 3 de 5 semillas |
| 100 | 6.80e4 | 3.235 | ve la ley en 3 de 5 |
| 300 | 6.12e5 | 3.235 | ve la ley en 3 de 5 |
| 1000 | 6.80e6 | 3.235 | **calla en 5 de 5** |

**La condición equilibrada vale 3.235 en las cuatro filas.** La cruda recorre seis órdenes de
magnitud y cruza el tope entre β=300 y β=1000. El motor no se queda callado porque falte
información: se queda callado porque medimos el tiempo en otra unidad.

Y hay un segundo filo que toca directamente al **INFORME-77**, publicado hoy. Ese acta concluye que
κ es un detector de simetría. Medí κ en los mundos del bloque 2 con β=1 y con β=1000:

| mundo | κ cruda, β=1 | κ cruda, β=1000 | κ equilibrada (las dos β) |
|---|---|---|---|
| oscilador (simetría exacta) | 4.736e10 | 3.322e16 | **4.414e10** |
| amortiguado (sin invariante) | 2.169 | **1.797e6** | **1.468** |

La celda en negrita del mundo amortiguado está **por encima de 1e6**. Con la κ cruda y nuestro
propio tope, `simetria.py` declararía «aquí hay una cantidad conservada» en el mundo que
construimos precisamente para que no la hubiera, y lo haría sólo porque cambió la unidad de
tiempo. **El INFORME-77 midió un contraste real, pero lo midió sobre un estadístico que un cambio
de unidades puede voltear.** La κ equilibrada da el mismo contraste —factor 3.0e10— y da el mismo
número en las dos unidades.

**Por qué el equilibrado no puede borrar el hallazgo del bloque 2, y por qué aun así hay que
medirlo:** un cambio de unidades diagonal escala cada columna de la librería por una constante, y
equilibrar por la norma de la columna cancela exactamente cualquier escalado diagonal. Un núcleo
exacto tiene σ_mín = 0, y cero sigue siendo cero al dividir por una constante. Así que la
*dirección* del resultado es demostrable. Lo que **no** es demostrable y hay que medir es el
tamaño del contraste sobre los cuatro mundos, en quince semillas, y si el equilibrado le cuesta
capacidad al motor donde las unidades ya eran buenas.

---

## 1. LA PREGUNTA

¿Es el número de condición equilibrado por columnas un estadístico de decisión **invariante a la
elección de unidades** que conserve el poder separador del bloque 2 — y cuánta capacidad del motor
recupera o cuesta adoptarlo?

---

## 2. EL SUJETO (error nº18: el sujeto es lo que el estudio MIDE)

El **sujeto es el número de condición como estadístico de decisión**: los dos objetos κ_cruda y
κ_equilibrada, comparados como criterios. **No** es `sindy4`, que es entrada sellada. **No** es el
diccionario generado, que es el bloque 3b y otro prerregistro.

---

## 3. LOS MUNDOS Y EL BARRIDO

Los cuatro mundos del prerregistro 66, importados de `simetria.py` —**sellado, se importa, no se
copia**— para que la única diferencia con el bloque 2 sea el estadístico:

- `oscilador` — invariante x²+v². Simetría exacta.
- `caida` — invariante x + v²/2. Simetría exacta, invariante distinto.
- `amortiguado` (0.05) — **sin invariante. Control negativo.**
- `variedad` (ε=0.02) — sin invariante, pero con una variedad atractora que κ también ve.
  Es el señuelo del bloque 2 y sigue siendo señuelo aquí.

El barrido de unidades: β ∈ {1, 10, 100, 300, 1000, 10000}. **El rango sale de un mecanismo, no de
probar valores:** tiene que atravesar el punto donde la κ cruda cruza 1e6, que el banco sitúa entre
β=300 y β=1000, y tiene que llegar a un orden más para que el cruce no quede en el borde.

**SEMILLAS = quince frescas, 503…601**, ninguna usada antes en este proyecto (`banco.py` las
comprueba contra las quemadas).

---

## 4. LA LÍNEA BASE TONTA, y esta vez es tentadora (Reglas 11 y 12, error nº20)

Hay un arreglo más tonto y más fácil que el mío: **subir `TOPE_CONDICION` de 1e6 a 1e16**. Rescata
β=1000 sin tocar nada más y se escribe en un carácter.

Es el rival correcto porque es más tonto que mi propuesta *y* porque atacaría el mismo síntoma. Y
tiene que medirse, no descartarse con un argumento: el tope existe por el INFORME-54, donde
`sindy3` declaraba leyes de seis términos con confianza 1.0 sobre señal casi constante. Si subir el
tope deja volver esa alucinación y el equilibrado no, el equilibrado gana por una razón medida. Si
subir el tope no deja volver nada, **mi arreglo es innecesario y lo diré con el número**.

El segundo rival, para el poder separador: los dos mundos **sin invariante**. Si κ_equilibrada
declara dirección nula donde no hay ninguna, no sirve de criterio.

---

## 5. LA POTENCIA, CALCULADA ANTES (error nº26)

n = 15 semillas. P(X ≥ 14 | n=15, p=0.5) = 16/32768 = **0.000488**. Aguanta.
P(X ≥ 13 | 15, 0.5) = 0.00369. También aguanta. Congelo **14 de 15** donde el criterio es un conteo
sobre semillas, y lo digo en cada criterio.

---

## 6. LOS CRITERIOS CONGELADOS, todos con un lado por el que fallan

**A — INVARIANCIA.** Para los cuatro mundos y las quince semillas, la variación relativa de
κ_equilibrada a lo largo de las seis β debe quedar por debajo de **1e-6**.
*Falla si:* equilibrar no compra invariancia, o si mi implementación la rompe. Es un control
positivo de implementación de algo que el álgebra ya promete; si falla, el fallo es mío.

**B — SEPARACIÓN.** κ_equilibrada debe separar los dos mundos con invariante exacto (`oscilador`,
`caida`) del mundo **`amortiguado`** por al menos **seis órdenes de magnitud**, en **14 de las 15**
semillas, y a cada β.
*Falla si:* el poder separador del bloque 2 venía de la escala de las columnas y no de la
degeneración. Si B falla, el INFORME-77 no necesita una corrección: necesita una retractación.

**`variedad` queda FUERA de este criterio, y decirlo es obligatorio.** El INFORME-77 ya midió que κ
—cruda o equilibrada— **no** distingue una variedad atractora de un invariante: eso lo hace el
cociente de diversidad ρ, y por eso ρ existe. Meter `variedad` en el criterio B sería construir un
criterio que ya sé que falla, para luego explicar por qué falla. Se **mide y se reporta** su
κ_equilibrada junto a las demás, como observación, sin que decida la aprobación.

**C — EL FALSO POSITIVO DE LA κ CRUDA.** Debe existir al menos una β del barrido en la que
κ_cruda del mundo **amortiguado** supere 1e6 —es decir, en la que nuestro propio tope declare
«cantidad conservada» donde no hay— en **14 de las 15** semillas.
*Falla si:* el falso positivo que medí en el banco con una semilla es un accidente de esa semilla.
Entonces la κ cruda es más robusta de lo que creo y lo diré.

**D — EL COSTE EN EL MOTOR, contra los dos rivales.** Con `sindy4` sobre el oscilador, quince
semillas, se cuentan los aciertos a cada β bajo tres guardas: (i) la actual, κ_cruda contra 1e6;
(ii) la tonta, κ_cruda contra 1e16; (iii) la propuesta, κ_equilibrada contra 1e6.
Para aprobar, (iii) debe **igualar a (i) en β=1** —no cuesta capacidad donde las unidades ya eran
buenas— **y mantener ese mismo conteo en las seis β**.
*Falla si:* equilibrar pierde semillas en β=1, o si no sostiene el conteo al subir β.

**E — LA ALUCINACIÓN NO VUELVE.** Sobre la señal casi constante del INFORME-54, la guarda (iii)
debe seguir callando en **15 de 15**, y se reporta qué hace la guarda tonta (ii) sobre lo mismo.
*Falla si:* el equilibrado abre la puerta que el tope cerró. Entonces el tope sobre la matriz cruda
estaba haciendo dos trabajos a la vez y no se puede sustituir por uno.

---

## 7. LO QUE SE ESPERA, y qué se dirá EN CADA CASO

**Espero que A, B y C aprueben, y que el estudio se decida en D y E.** A es casi un teorema y B
tiene el mecanismo de Noether detrás. C ya lo vi una vez en el banco. D y E son los que no sé:
no tengo idea de si el equilibrado deja pasar la alucinación del INFORME-54, porque la alucinación
vivía en una matriz **casi degenerada por una razón genuina** —señal casi constante— y equilibrar
no arregla eso. Puede que la guarda equilibrada siga cazándola, y puede que no.

- **Si A, B, C, D y E aprueban:** se publica que el estadístico de condición debe equilibrarse, con
  el número del falso positivo que la versión cruda produce. Y queda escrito que **adoptarlo dentro
  de `sindy4` mataría su sello**: sería `sindy5`, un motor nuevo, y es otra decisión.
- **Si B falla:** retractación del INFORME-77, no corrección. Se escribe como retractación.
- **Si D o E fallan:** se publica que el tope sobre la matriz cruda hacía **dos trabajos a la vez**
  —frenar la alucinación y, de paso, castigar unidades malas— y que separarlos cuesta algo. Con el
  número de lo que cuesta.
- **Si C falla:** se dice que el falso positivo que medí era de una semilla, y el INFORME-77 queda
  como está con una nota.

---

## 8. REGLA 31 — sobre MI PROCEDIMIENTO, los dos lados

Antes de tocar un mundo de estudio, `unidades.py` se prueba a sí mismo:

1. **Control positivo.** Una dependencia lineal exacta plantada entre columnas ⟹ κ_equilibrada
   debe explotar. Si no explota, no mide degeneración.
2. **Señuelo.** Ruido puro ⟹ κ_equilibrada **no** debe explotar. Si explota, mide otra cosa.
3. **Relación metamórfica.** Multiplicar β por 10 ⟹ κ_equilibrada **no se mueve** (variación
   relativa < 1e-6) y κ_cruda **sí se mueve** al alza. Las dos mitades, porque una sola no
   distingue «invariante» de «constante por un error».
   **La base es β=1 y el factor es 10, y los dos salen de un mecanismo:** β=1 es la unidad en la
   que corrieron las 77 actas anteriores, y el factor 10 es el que hace falta para que seis pasos
   atraviesen el cruce del tope que el banco situó en β≈300. No es un factor probado hasta que
   funcionó: es el paso que cubre el rango que hay que cubrir.
4. **No toco lo sellado, y digo con exactitud qué está sellado.** Se comprueba en código que
   `sindy4.TOPE_CONDICION` sigue valiendo 1e6, que el sello de `simetria` sigue **vigente**, y que
   `sindy3` y `sindy4` figuran como **sin sello** — porque lo están.
   **Esto es una corrección a la primera versión de este prerregistro, hecha antes de correr el
   estudio y sin cambiar ningún criterio.** La primera versión llamaba «SELLADO» a `sindy4` dos
   veces. Es falso: el registro tiene 33 módulos sellados y ninguno es un motor, y no pueden
   estarlo, porque LA PUERTA exige un `METODO` en el paso 0 y los tres motores no lo declaran: son
   instrumentos, no estudios. Puede ser una decisión de diseño razonable, pero no estaba escrita en
   ninguna parte y yo la estaba dando por hecha. **Las dos razones de no editarlos siguen en pie, y
   son las que el propio encabezado de `sindy4` da:** las 67 corridas hechas se hicieron con ellos,
   y la Fase 2 compara los dos motores, así que los dos tienen que seguir vivos. La razón que yo
   invoqué —«editarlo mataría su sello»— no existía. Es el **error nº31** del catálogo y su
   incidente es éste.
   Si este estudio quisiera cambiar `sindy4`, el cambio es un archivo nuevo y otro prerregistro.
5. **La guarda equilibrada no mira el objetivo.** Se comprueba que κ_equilibrada se calcula sólo
   con la matriz de diseño, nunca con `b`, para que no pueda filtrarse la respuesta.

---

## 9. CUÁNDO SE ABANDONA (Regla 13, con número)

Si al correr A el banco dice que κ_equilibrada **no** es invariante a β dentro de 1e-6 por una
razón que no sea un error mío localizable en una tarde, el estudio se abandona y se escribe por
qué: significaría que el equilibrado por normas de columna no es la operación que creo que es, y
entonces el bloque 3b —unidades declaradas— es el único camino y hay que ir directo allí.

---

## 10. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Cuatro simuladores que escribí yo. Los nodos con experimento físico
  propio siguen en **0 de 4** (Regla 19 nivel 2, reservada al director).
- **No se afirma que haya que adoptar el equilibrado dentro de `sindy4`.** Ese módulo está sellado;
  adoptarlo es un motor nuevo y una decisión del director, no una consecuencia de este estudio.
- **No se afirma que el equilibrado por normas de columna sea análisis dimensional.** No lo es. Es
  invariancia a unidades **obtenida de los datos**, sin declarar una sola unidad. Lo que las
  unidades declaradas compran **por encima** de esto es exactamente la pregunta del bloque 3b, y
  este estudio existe en parte para que esa pregunta tenga un suelo medido contra el que comparar.
- **No se afirma que el INFORME-77 esté mal.** Midió un contraste que existe. Lo midió sobre un
  estadístico que las unidades pueden mover, y eso es lo que este estudio corrige o confirma.

---

## 11. FIRMA

Firmado el 10 de diciembre de 2026, antes de escribir `unidades.py`, con los datos de banco de la
sección 0 —seis filas de condición y cuatro de κ— y cero datos de estudio. Los datos de banco
están ahí porque me hicieron cambiar el plan del bloque 3: iba a escribir el diccionario generado y
encontré primero un defecto en el estadístico que decide si el motor habla.

Claude Opus 5, por encargo del director.
