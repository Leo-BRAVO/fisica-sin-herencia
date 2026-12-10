# INVESTIGACIÓN 02 — EL ESTADO DEL ARTE, ACOPLADO A LO NUESTRO
**10 de diciembre de 2026. Cinco frentes de investigación, encargados por el director: «toda una
investigación detallada… lo acoplas a lo que nosotros tenemos y vamos viendo qué modificaciones
realizamos sobre Diego».**
**Va en `registros/`: es investigación y diagnóstico, no un resultado medido.**

---

## 0. AVISO QUE VALE PARA TODO EL DOCUMENTO
El conocimiento del autor llega a **mayo de 2026**. Hoy es **diciembre**. **Nada de lo que sigue se
escribió de memoria**: los cinco frentes buscaron en la web, marcaron qué es posterior a mayo de
2026, y distinguieron **lo leído** de **lo visto solo en un resumen de búsqueda**.

Y hay cuatro cosas que **no se pudieron verificar** y quedan declaradas como tales:
- un artículo de julio de 2026 sobre protocolos de evolución de hipótesis **no se pudo leer** (PDF
  ilegible). **Es el único riesgo de que el libro mayor ya exista**;
- un artículo de PNAS sobre exploración humana **bloquea el acceso automático**; sus cifras vienen
  de resúmenes;
- varias rondas de financiación y puntuaciones de benchmarks vienen de **fuentes secundarias**;
- muchos números clave de papers de 2026 **solo existen en figuras**, no en tablas.

---

## 1. LO QUE RESULTÓ **NO** SER NUESTRO
Esto va primero porque es lo que corrige el análisis estratégico de esta mañana, donde fui
optimista a nuestro favor — el error nº21 del catálogo, cometido en una conversación de estrategia.

| lo que creíamos nuestro | lo que es realmente |
|---|---|
| «la fuga por el autor» como problema sin nombre | **«spoilers»**, octubre de 2026: filtrar las decisiones libres de diseño del autor. **Con métrica**: margen = necesidad − revelación |
| el «crédito neto del descubrimiento» | **Chollet, 2019**: destreza normalizada por *priors + experiencia*. Nuestra idea, siete años antes |
| «cero herencia es incoherente» | **Position paper de NeurIPS 2026**: ningún algoritmo supera la inducción universal salvo codificando bits extra sobre los datos. Y eso **nos da la unidad** |
| el examen ciego del autor | **Septiembre de 2026**, un investigador solo: seis familias canónicas frente a «retorcidas», interfaz idéntica, nombres neutrales, semillas emparejadas |
| el catálogo de errores del agente | **MAST**: 14 modos de fallo, 1 642 trazas anotadas, acuerdo 0.88 |
| el daño deliberado que prueba que el detector suena | **AgentChaos, ASE 2026**: inyecta fallos **y verifica que se dispararon**, descartando las corridas donde no |
| la constancia que caduca | **Agosto de 2026**: coeficiente de perecibilidad por recuerdo |
| nuestro corte CP ≥ 3 | **Marzo de 2026**, mismo nombre —«Coefficient Presence»—, umbrales **0.3–0.4**, y sus autores **admiten que no es principiado** |

**Consecuencia de método: dejamos de inventar y empezamos a citar e instanciar.** Casi todo lo
anterior es de 2026, varias cosas de hace semanas. No estábamos atrasados: estábamos trabajando en
paralelo y sin mirar.

---

## 2. LO QUE SÍ PARECE SER NUESTRO
Tres cosas, y conviene no inflarlas.

1. **La degradación del codificador de píxeles con objetos DELGADOS.** El investigador buscó por
   cuatro formulaciones distintas y **no encontró ningún trabajo que lo mida**. Nuestro dato —R² de
   0.63–0.78 a 0.18–0.39 al adelgazar el brazo, con el cuello de botella espacial aguantando— **es
   el hallazgo más publicable que tenemos**, y le falta una curva en vez de dos puntos.
2. **El resultado medido sobre el guardián que me corrige**: la mitad mecanizada bloquea; la mitad
   que solo recuerda **no impidió repetir un error veinte minutos después de escribirlo**. Tiene
   respaldo independiente de tres fuentes de 2026. **Lo publicable es el resultado, no el armazón.**
3. **El ensamblaje del libro mayor.** La pieza conceptual (Chollet), la unidad (bits), la cota
   teórica, la mecánica de medición y la forma de ficha **existen todas por separado, y cuatro de
   las cinco son de 2026**. Nadie las ha juntado. Con la salvedad del artículo que no se pudo leer.

---

## 3. LAS MODIFICACIONES A DIEGO, en orden de valor sobre esfuerzo

### Primero: lo que no cuesta nada y protege todo lo demás

**M1 — Arreglar el panel de métricas antes de tocar una línea de modelo.** *(1–2 días, solo análisis)*
- **Selectividad de sonda**: reportar R²(latente→verdad) **menos** R²(latente→verdad permutada), con
  capacidad de sonda fijada. Sin esto, cualquiera puede alegar que la sonda memoriza.
- **Una segunda lectura no lineal**: hay evidencia de 2026 de que la elección de lectura puede
  **invertir** el ranking entre objetivos de entrenamiento. Sin ella, «la pérdida nueva no mejoró el
  R²» no concluye nada.
- **La advertencia que vale para todo el proyecto**: un trabajo de ECCV 2026 midió un modelo con
  exactitud humana (73.2% contra 74.2%) cuyo **desacuerdo con los humanos era del 26.4% frente al
  4.8% entre humanos**: estrategias enteramente no humanas. **La exactitud agregada —y nuestro R²—
  no distingue «simula física» de «encontró una regularidad estadística».**

**M2 — Invertir el guardián del número de condición.** *(bajo esfuerzo)*
Hoy, con κ = 7e14, nuestro guardián en 1e6 **aborta**. La literatura dice que esa dirección
casi-nula **es la ley de conservación**: hay una línea que formula el descubrimiento de invariantes
como «encontrar un vector disperso en el espacio nulo de la matriz de librería».

> **Estábamos abortando en el momento exacto en que el sistema nos entregaba el invariante gratis.**

El fallo pasa a ser **una segunda salida del motor**: la ecuación y lo que se conserva.

**M3 — La puerta dimensional.** *(bajo esfuerzo, valor altísimo)*
Declarar las unidades de cada canal medido y **generar** el diccionario como todos los monomios
dimensionalmente admisibles. **El diccionario deja de ser mi elección y pasa a ser consecuencia de
la instrumentación.** Cifra publicada de cuánto poda: **71.3%** de los candidatos, antes de ajustar
nada.
**Aviso de la propia literatura:** adimensionalizar con unidades físicas mejora; **normalizar
columnas estadísticamente puede destruir la selección por magnitud** (hay un caso con 0% de éxito).
Son operaciones distintas y nuestro arreglo de la invariancia de escala hay que revisarlo.

**M4 — Ponderar el MSE por movimiento local.** *(horas, CPU pura)*
La diferencia entre cuadros consecutivos, con un piso. A 32×32 en gris con fondo estático es casi
flujo óptico exacto y **cuesta una resta**. El brazo fino en movimiento recibe peso alto; la textura
estática deja de ser rentable. Respaldo desde 2022: el flujo óptico como objetivo bate a la
reconstrucción RGB para descubrir objetos. **No sustituirlo del todo**: hay un trabajo que avisa de
no usar movimiento solo.

**M5 — Recalibrar CP y añadir un segundo estadístico.** *(bajo esfuerzo)*
Reportar **la curva de recuperación frente a CP**, no un corte único en 3. Y añadir la frecuencia de
inclusión tipo bootstrap, que ya calculamos: **un solo estadístico no separa «coeficiente pequeño
pero estable» de «grande e inestable»**.

### Segundo: lo que cambia la pregunta

**M6 — Del «¿existe el invariante?» al «¿lo USA el predictor?»** *(3–5 días, CPU)*
Un trabajo de julio de 2026: en 12 modelos el invariante es **linealmente decodificable con R² =
1.00** y en la mitad **es causalmente inerte** — esos seis fallan fuera de distribución. La
decodificabilidad **no predice nada**; la brecha entre «usa el invariante» y «usa el siguiente
estado» **predice la exactitud fuera de distribución con r = +0.97**.

Y el protocolo que resucita nuestro estudio muerto (marzo de 2026): objetivo como **cociente** —que
penaliza estructuralmente la constante trivial, que es lo que nuestro buscador fabricaba—, filtro de
diversidad, puerta de constancia, y sobre todo **controles negativos: sistemas sin invariante donde
el proceso debe devolver cero**. Coste: 45 segundos por sistema.

> **Y el diagnóstico de por qué murió nuestro estudio:** nuestro nulo contrastaba «¿hay alguna
> dependencia entre columnas?», no «¿este invariante es real?».

**M7 — Exploración: del argmax de un paso al horizonte.** *(1–2 días)*
Noviembre de 2026: el desacuerdo de conjunto **rastrea cuánto se mueve la cosa, no si la dinámica
cambió** — un suelo resbaladizo duplica el error real y el desacuerdo *baja* un 25%. **Nuestro
argmax elegía mano grande, no contacto.**
Y la corrección a lo que creímos: **la señal no está rota.** En un estudio de 24 objetivos
intrínsecos de diciembre de 2026, el desacuerdo de conjunto da **+19.8% sobre el azar** — pero como
recompensa optimizada **sobre un horizonte**. La misma señal física pasa de **250.9 a 1.8** al
cambiar de multi-paso a un paso.
Existe el precedente exacto de **contacto emergente sin recompensa de contacto** (NeurIPS 2022, con
código): misma señal, pero con planificación multi-paso y modelo factorizado por objeto.
Y hay un método de ICLR 2026 que **recompensa el progreso en vez del error**, cumple nuestra
restricción al 100%, está demostrado a 50 000 pasos —nuestro régimen— y **esquivaría el 20.7% de G14
en vez de tener que arreglarlo**: el ruido irreducible da error alto constante, luego progreso cero.

**M8 — Pérdida de predicción latente, manteniendo el cuello de botella de keypoints.** *(1–2 semanas, GPU pequeña)*
Hay un **teorema de noviembre de 2026** que dice que alineamiento más un regularizador de
gaussianidad **recupera linealmente los latentes verdaderos** — que es exactamente lo que nuestro R²
mide — con código y pruebas formales. Y evidencia controlada: con encoder congelado y sonda idéntica,
el de reconstrucción de píxel completó **1 de 180** episodios perturbados frente a **83** del de
predicción latente.
Convergencia de finales de noviembre: object-centric **sin reconstrucción** da 92.9% frente al 79.8%
del equivalente plano. **Es la combinación de nuestro codificador (B) con esta pérdida.**
**Tres advertencias que hay que asumir**: el teorema asume latentes gaussianos y nuestras posiciones
casi seguro no lo son (el propio paper muestra R² < 0.5 en trayectorias reales); la identificabilidad
en alta dimensión necesita lotes grandes; y hay un trabajo que reporta que la señal del regularizador
se debilita cuando el embedding colapsa.

### Lo que NO se hace, y por qué

**No se impone estructura hamiltoniana.** La razón es la Regla 27 y no depende de ningún resultado:
una pérdida hamiltoniana le dice a Diego que el mundo conserva algo. Eso ya está escrito en el
INFORME-75 y sigue en pie.

**No se añaden órganos.** De 15, siete pasaron la puerta y dos están reprobados. **Miles de sistemas
sin medir no son una mente.** Presupuesto: ningún órgano nuevo hasta que los existentes midan.

---

## 4. EL EXAMEN CIEGO DEL AUTOR, con los precedentes que le faltaban
Lo propuse esta mañana como idea. Ahora tiene forma ejecutable y cada pieza tiene antecedente.

**Fase 0 — Declarar antes de escribir.** El **libro mayor de sesgos**, como ficha estructurada con
validador, una línea por sesgo: qué afirma sobre el mundo, su **coste en bits**, su **coste en datos
equivalentes** (hay un estimador que permite escribir «esta base vale N observaciones»), y su
**clase**: *amplio* (simplicidad, consistencia dimensional) frente a *estructural* (lleva la
respuesta dentro).
> **Regla dura: ningún sesgo estructural puede referirse a la familia de la ley que se va a sortear.
> La base cuadrática, como está hoy, no pasa.**

**Fase 1 — El espacio de mundos es una GRAMÁTICA, no una lista.** Éste es el error de los dos
benchmarks de referencia: uno tiene 108 leyes mutadas **por tres expertos a mano**; el otro, 414
entornos escritos por un estudio de juegos. **Curado a mano garantiza que está dentro del prior del
autor.** Y la crítica central que se les hace —«el supuesto de que los priors están estrictamente
limitados no está verificado»— es exactamente la que nos harán.
Con tres certificados obligatorios por mundo: **identificabilidad** con penalización por complejidad
(la familia canónica está anidada en la retorcida: sin corregirlo, ni el éxito ni el fallo son
interpretables); **no-colisión** entre mundos; y **certificado de ablación del diccionario** — cada
elemento necesario, ninguno suficiente.

**Fase 1-bis — La ceguera se MIDE, no se afirma.** Antes del sorteo yo deposito una **distribución
predictiva** sobre el espacio: lista de los mil más probables más la masa asignada. Después del
sorteo se computa **la sorpresa del mundo sorteado bajo mi propia predicción**.
> **Una corrida cuenta como ciega solo si la sorpresa supera un umbral congelado y el mundo no está
> en mi lista.** Si está, la corrida se reporta como **no ciega** y no se acredita.

**Fase 2 — Separación de poderes, y no es una elegancia.** El investigador de septiembre escribió el
generador **y** el evaluador, y su propia auditoría encontró **un invariante no intencionado en su
generador**, que invalidó una familia entera. Más: hay un trabajo de EMNLP 2026 que mide que un
benchmark construido por un modelo **favorece a ese modelo**, y que **los controles de diversidad no
lo arreglan**.
> **Quien escribe el motor no escribe el evaluador, y no es de la misma familia de modelo.**

**Fase 3 — El sorteo.** La semilla se deposita **por digest**, no por valor; se publica un compromiso
al conjunto de mundos que no puede reabrirse a otro; la apertura queda en un registro con firmante y
testigo. **Nadie mira la ley sorteada hasta que la corrida termina.** Y el motor va al mundo, no el
mundo al motor.

**Fase 4 — Diez brazos, todos pre-especificados.** Los tres que más importan: **el mundo canónico
emparejado** (la diferencia **es** la contribución del prior, medida); **prior-only, sin datos
ninguno** (el suelo que compra el prior solo); y **la ablación de recuperación** — hay un benchmark
de física teórica donde **quitar la web y la literatura cambia la precisión solo ligeramente**, lo
que sus autores leen como memorización.
Más: baselines libres de prior, control aleatorio emparejado con la misma semilla, chequeo de
manipulación que prueba que las palancas hacen algo **antes** de medir su efecto, y una **escalera de
evidencia** que el autor de septiembre planificó y nunca ejecutó.

**Fase 5 — Cuatro celdas, nunca un número.** Pase predictivo y recuperación de mecanismo, **computados
independientemente**. En su estudio, **6 de 20 ensayos pasaron predicción sin recuperar mecanismo**.
Y el caso que lo cierra: en el mundo del arrastre, **el análisis propio del agente favorecía el
exponente correcto y eligió el canónico — y el test predictivo lo aprobó**.
> **El ajuste nunca puede ser el criterio.**

**Fase 6 — Crédito neto.** Bits que los datos aportan, menos el regalo del libro mayor, menos la
ventaja medida del prior. Reportado junto a la sorpresa, el margen de identificabilidad y la razón
datos/prior.

**Y la frase de honestidad, copiada de las dos fuentes que mejor se portaron:** *el prompt se puede
limpiar; los pesos no*. Nuestra versión: **la gramática puede estar fuera de mi lista declarada y
seguir dentro de mi prior implícito. La auditoría acota lo declarado, no lo latente.**

---

## 5. EL HALLAZGO QUE MÁS PESA, y viene de física real
Junio de 2026, cosmología. Pre-entrenaron una red con el modelo estándar y la afinaron sobre física
nueva: diez veces menos coste. **Pero algunas firmas de física nueva se parecen a cambios en un
parámetro que el modelo estándar ya usa**, y la red no podía distinguirlas.

> **El prior heredado no solo infla el crédito: puede OCULTAR el descubrimiento.** Y el mecanismo
> tiene nombre: **degeneración**.

Requisito que nos impone: **demostrar que los datos pueden distinguir la ley sorteada de la canónica
antes de interpretar nada.** Si no pueden, no hay descubrimiento ni fracaso — hay degeneración.

---

## 6. SOBRE LA TESIS DE EMPRESA
- **La premisa está validada**: encuesta de septiembre de 2026, **52%** de las empresas que corren
  evaluaciones antes de desplegar tuvieron un fallo después de pasarlas, y **solo el 17% confía en su
  evaluación automatizada**.
- **El terreno está ocupado**: más de 90 proveedores, consolidándose.
- **Hay un competidor con capital** que pivotó en junio de 2026 **de evaluación a simulación** — la
  misma intuición que nuestro daño deliberado. (Fuente secundaria, hay que verificarla.)
- **El hueco estrecho que queda**: nadie documenta **validar que tu propia evaluación detecta algo**.
- **Y un agujero en lo nuestro, con fuente de octubre de 2026**: nuestro 19/19 **no distingue «el
  detector sonó porque funciona» de «sonó porque el orden de ejecución fue favorable»**. Hay que
  registrar, por cada daño, qué observación podría refutarlo y si llegó antes del primer uso.
- **Aviso comercial**: en los criterios de compra la precisión es **tercera con 18%**, detrás de
  facilidad de integración (41%) y coste (22%). Se vende como enchufe, no como plataforma.

---

## 7. LO QUE QUEDA RESERVADO AL DIRECTOR
1. **Firmar la sustitución de «sin herencia» por «herencia declarada, y el descubrimiento medido como
   corrección del error heredado».** Cambia la promesa del proyecto. **Pendiente.**
2. **Autorizar el examen ciego del autor** con separación de poderes — lo que implica que **yo no
   escribo el evaluador**.
3. **Presentarse o no a la evaluación ciega externa** que existe desde junio de 2026, con listón
   conocido. Es el único veredicto que el autor no puede tocar, y podemos salir mal.
4. **R19 nivel 2** y **R22**, como siempre.

## 8. LO QUE **NO** AFIRMA ESTE DOCUMENTO
- **Nada del universo.**
- **No afirma que ninguna de estas modificaciones vaya a funcionar.** Son propuestas con precedente,
  no resultados. Cada una necesita su prerregistro.
- **No retira ningún informe.**
- **No da por verificado** nada de lo que la sección 0 marca como no verificable.
