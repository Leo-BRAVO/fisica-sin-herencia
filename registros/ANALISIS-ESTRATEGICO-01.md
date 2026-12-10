# ANÁLISIS ESTRATÉGICO 01 — El sistema inmunológico sin cuerpo, y la fuga por el autor
**10 de diciembre de 2026. Encargado por el director: «un análisis detallado sobre todo este
proyecto… buscar el problema que hay por detrás que nadie se está dando cuenta».**
**Va en `registros/` y no en `resultados/`: es un diagnóstico, no un resultado medido.**

---

## 0. LOS NÚMEROS, medidos hoy en `main`

| | |
|---|---|
| prerregistros firmados | **64** |
| informes publicados | **74** |
| módulos de código | **89** |
| errores de método del autor, catalogados | **27** (37 incidentes reales, **13** mecanizados) |
| órganos del genoma que pasaron LA PUERTA | **7 de 15** |
| órganos **REPROBADOS** (no pendientes) | **2** — `atencion`, `incertidumbre` |
| **nodos con experimento físico propio (R19 nivel 2)** | **0 de 4** |
| nodos con réplica independiente (R19 nivel 3) | 0 de 4 |
| nodos con revisión de doble uso escrita (R22) | 0 de 7 |
| prerregistros con criterio de conteo que el azar pasaría | 9 (deuda contada) |

---

## 1. HALLAZGO PRIMERO — hemos construido un sistema inmunológico y casi ningún cuerpo

**Los ocho últimos informes —68 al 75— son hallazgos reales y todos son sobre NOSOTROS:**

| informe | qué encontró | ¿sobre el mundo? |
|---|---|---|
| 70 | un sello muerto dos días en un órgano en uso | no |
| 71 | un criterio de conteo que el azar pasaba el 18.75% | no |
| 72 | mi «línea base tonta» era mi propia suposición favorable | no |
| 73 | el censo de órganos miraba la mitad de las vías de uso | no |
| 74 | la curiosidad sola no busca el contacto | **del agente, no del mundo** |
| 75 | el buscador de invariantes generalizado fabrica invariantes | no |

**Y no es casualidad, es estructural:**

> **Con cero experimentos de nivel 2, el proyecto no tiene forma de equivocarse sobre el mundo —
> solo sobre sí mismo.** El único lazo de retroalimentación cerrado es el de los guardianes. El
> sistema detecta, con precisión creciente, **la única clase de error que puede detectar: la
> nuestra.**

Eso explica el patrón que el director notó —«siempre seguimos encontrando nuevos errores»— y lo
explica sin culpar al método: **el método es lo único que estamos tocando.**

**Matiz justo:** el nivel 2 es una decisión **reservada al director** (R19). Que esté en 0 no es
solo deuda nuestra.

---

## 2. HALLAZGO SEGUNDO, Y ES EL CENTRAL — la herencia entra por el AUTOR

**Aceptado por el director el 10-dic-2026.**

La Regla 27 vigila el canal de datos: ninguna palabra humana de física, ningún veredicto del
comparador, entra en lo que Diego observa o recibe. Eso funciona y está probado por los dos lados.

**Pero cada decisión de arquitectura la escribió un modelo de lenguaje entrenado sobre toda la
física humana.**

> **La Regla 27 no puede vigilar al diseñador. Y el diseñador ha leído todos los libros.**

**El caso que lo delata, con nombre y fecha:** en `sindy4.py` y en `invariantes.py` el diccionario
de candidatos es polinómico de orden bajo —`x, v, x², xv, v²`—. **Esa base se eligió porque el
autor sabe que la ley del oscilador es cuadrática.** No es una decisión arquitectónica neutra: es
la respuesta, metida en la forma del instrumento.

**Y hay un segundo caso, en el mismo mes:** el INFORME-75 **rechazó** un prior hamiltoniano
llamándolo física humana —con razón— **mientras usaba sin pestañear una base cuadrática**, que es
física humana igual. **La incoherencia es del autor y estaba firmada.**

**Tercer caso, más fino:** en el prerregistro 61 el autor escribió «espero que C falle». Esa
expectativa venía de saber física. **El quórum adversarial protege contra amañar el resultado; no
protege contra diseñar sabiendo la respuesta.**

---

## 3. CONSECUENCIA — «sin herencia» no es una meta alcanzable, es una meta incoherente

**No existe arquitectura con sesgo inductivo cero.** Un aprendiz sin sesgo no generaliza; eso es un
teorema, no una opinión. Cada pieza del proyecto afirma algo sobre el mundo:

| pieza | qué afirma, sin decirlo |
|---|---|
| diccionario polinómico | «las leyes son polinomios de orden bajo» |
| softmax espacial | «el mundo tiene objetos con posición» |
| recompensa = error de predicción | «de lo que se trata es de predecir» |
| caja del `ALCANCE` | «el espacio es euclídeo y tridimensional» |
| forma débil de SINDy | «las leyes son ecuaciones diferenciales» |

**Ninguna de esas cinco se puede quitar sin que el proyecto deje de funcionar.** Así que el
problema no se arregla siendo más estricto.

### La sustitución que sí es coherente: HERENCIA DECLARADA Y PRESUPUESTADA

1. **Un libro mayor de la herencia.** Cada sesgo inductivo, escrito, con qué afirma sobre el mundo
   y cuánto cuesta en conocimiento regalado.
2. **Crédito neto.** Lo que Diego descubra se acredita **descontando lo que le dimos**. Un
   oscilador hallado con un diccionario que ya contiene `x²` no es un descubrimiento: es una
   confirmación.
3. **Presupuesto.** Ningún sesgo nuevo sin declararlo en el libro mayor, igual que hoy ningún
   módulo pasa sin ficha.

---

## 4. LA PRUEBA QUE NUNCA NOS HEMOS HECHO — el examen ciego del autor

**Protocolo:**

1. El autor diseña el motor, el diccionario y los criterios. **Todo, sin ver nada.**
2. **Después**, un script con semilla quemada sortea de qué familia de leyes es el mundo, de un
   espacio lo bastante amplio como para que el prior del autor **no lo cubra**.
3. Se mide en qué fracción del espacio el motor encuentra la ley.

**Lectura:**
- Si encuentra leyes **en todo el espacio**, la herencia no estaba haciendo el trabajo.
- Si solo las encuentra en **las familias que el autor habría esperado**, la herencia lo hacía
  todo — y lo que llamábamos descubrimiento era reconocimiento.

**Es medible, es barato, y decide si lo que tenemos vale.** Es la primera cosa que debe correr
después de la investigación.

---

## 5. HALLAZGO TERCERO — la mitad del guardián que me corrige no funciona

**Medido, y es incómodo:** el 17-ago-2026 el autor cometió el error nº25 **dos veces en veinte
minutos** — la segunda, veinte minutos **después** de escribirlo en el catálogo. Lo cazó el
guardián mecanizado, no el catálogo.

> **De 27 errores, 13 están mecanizados y 14 solo se «recuerdan». La parte mecanizada funciona. La
> parte que solo recuerda no impidió una sola repetición documentada.**

**Consecuencia de diseño:** leer la lista sirve mucho menos de lo que parece. Lo que funciona es el
**detector que bloquea**. Cualquier cosa que construyamos sobre esta idea —en el proyecto o como
producto— debe ser detector, no recordatorio.

---

## 6. HALLAZGO CUARTO — el cuello de botella no es el número de órganos

El director propone **«miles de sistemas interconectados, un cuerpo»**. El objetivo se comparte.
El número de hoy dice por dónde empezar:

> **De 15 órganos, 7 pasaron la puerta y 2 están REPROBADOS. Ocho no tienen ficha de sanidad.**
> Y hay 89 módulos.

**Miles de sistemas sin medir no son una mente: son una cosa más grande sin medir.** La regla que
se propone es un **presupuesto de órganos**: ningún órgano nuevo hasta que los existentes midan.
Sin eso, en seis meses habrá 300 módulos y el mismo cero en nivel 2.

---

## 7. LO QUE ESTE ANÁLISIS **NO** DICE
- **No retira ningún informe.** Los 74 midieron lo que dicen haber medido.
- **No dice que la Regla 27 esté mal.** Dice que es **incompleta**: vigila el canal de datos y no
  el canal del autor. El canal que vigila, lo vigila bien.
- **No dice que los guardianes sobren.** Son lo mejor que tiene el proyecto, y su mitad mecanizada
  está probada con 19 daños.
- **No dice que haya que empezar de cero.** Dice qué se conserva y con qué condición.
- **Nada del universo.** Este documento no contiene ni una afirmación física.

---

## 8. LO QUE QUEDA RESERVADO AL DIRECTOR
Sin cambios, y con uno nuevo:
- hacer público el repositorio (R16), la revisión de doble uso (R22), el experimento físico de
  nivel 2 (R19), cambiar las reglas, actuar en su nombre fuera del repositorio, y mover un umbral
  prerregistrado después de ver los datos;
- **nuevo:** aceptar o rechazar el libro mayor de la herencia como sustituto de «sin herencia».
  Cambia la promesa del proyecto y por tanto es suyo. **El 10-dic-2026 aceptó la fuga por el autor
  como problema central; el sustituto está propuesto y pendiente de su firma.**

---

## 9. LO QUE SE HA LANZADO HOY
Cinco frentes de investigación en paralelo, cada uno con nuestros fallos concretos en el encargo:
descubrimiento de ecuaciones; representaciones para física desde píxeles; motivación intrínseca y
exploración; **sesgo declarado y evaluación ciega**; y memoria, aprendizaje continuo y auditoría de
agentes.

**Advertencia que vale para todo lo que venga:** el conocimiento del autor llega a **mayo de 2026**
y hoy es **diciembre**. Siete meses. Nada sobre el estado del arte actual se escribirá de memoria.
