# HOJA DE RUTA 01 — La semana del 10 al 17 de diciembre de 2026
**Encargo del director: «crea todas las tareas que necesites durante toda la semana… para que vayas
automejorando a Diego mientras pruebas y avanzas, probando y cazando tus errores, y yo voy a
guiar».**

**ESTE DOCUMENTO ES LA MEMORIA DEL LAZO.** Cada sesión programada arranca **sin memoria de ninguna
conversación**: solo tiene este repositorio. Todo lo que una sesión necesita saber está aquí o en
los documentos que esto cita. **Si lees esto en una sesión nueva, empieza por la sección 1.**

---

## 0. EL ENTORNO YA TIENE SCRIPT DE ARRANQUE
El entorno **Payphone** instala `torch` (CPU), `opencv-python-headless`, `pybullet`, `scipy` y
`scikit-learn` al construirse un contenedor nuevo, tras comprobar que el repositorio está presente.
**Si en una sesión falta una dependencia, instálala y añádela al script del entorno** — no la
instales en silencio: la siguiente sesión volvería a chocar. Verificado a mano el 10-dic-2026; **sin
probar en un arranque limpio** hasta la primera tarea programada.

### DOS LÍMITES DEL ENTORNO, anotados el 11-dic-2026 por orden del director
> **1. Las rutinas programadas NO pueden empujar a GitHub** hasta que el director añada este
> repositorio a las fuentes de la tarea programada. Una rutina que corra sin esa fuente puede medir
> y escribir en su propio contenedor, pero **su push será rechazado y su trabajo se perderá al
> reciclarse el contenedor**. Ya pasó: la auditoría del 10-dic se perdió así y su commit `2993486`
> nunca llegó al remoto — la CORRECCIÓN-04 la rehizo desde cero.
> **2. Sólo UNA sesión escribe en la rama a la vez.** Dos sesiones sobre `claude/mejoras-diego-3`
> se pisan: la segunda ve su push rechazado y, si fuerza, borra trabajo ajeno. Antes de escribir,
> una sesión comprueba que no haya otra en curso; si la hay, espera o trabaja en otra rama.

## 1. PROTOCOLO OBLIGATORIO DE CADA BLOQUE — sin excepción

1. **Pre-vuelo:** `cd codigo && python3 disciplina.py --antes <modulo>`. **ANTES de escribir una
   línea.** La constancia caduca si el catálogo creció; si caduca, se vuelve a leer.
2. **Prerregistro firmado** en `registros/prerregistro-NN.md` **antes** del módulo, con: pregunta,
   línea base tonta, criterios congelados, **probabilidad del azar si el criterio es «k de n»**,
   Regla 31 por los dos lados, cuándo se abandona con número, y qué NO se afirma.
3. **El módulo** pasa `python3 metodo.py --modulo <nombre>` → **LA PUERTA ABIERTA** o no se corre.
4. **Correr con `--salida` a la ruta del acta**, nunca a secas. Error nº25, cometido dos veces.
5. **Acta** en `resultados/INFORME-NN.md` con las palabras del archivo de datos.
6. **Los nueve guardianes**, todos: `coherencia`, `actas`, `reglas`, `contratos`, `banco`,
   `disciplina`, `pruebas`, `guardianes_de_guardianes`, y **`preguntas`** (desde el INFORME-80).
   **Si uno está rojo, no se commitea.**
   **Y `panel_ficha`, que NO bloquea y por qué:** corre la ficha de `panel.py` sobre **las quince
   semillas** en vez de la 3, por orden del director del 11-dic-2026. **Reprueba, y debe reprobar:**
   la semilla **431** da selectividad **0.4805** con un control de **0.5193**, por debajo del piso
   de **0.5** que él fijó. Eso **no es un fallo del módulo nuevo: es el defecto nº34 de `panel`
   saliendo a la luz** en vez de pasar por el sorteo favorable. **No bloquea los commits porque el
   defecto vive en un módulo SELLADO** y arreglar el control —un rango que excluya la frecuencia
   0.9 de la escena— **exige prerregistro propio**. Mientras no se arregle, la deuda se **cuenta**
   en `disciplina.CON_DEFECTO_PUBLICADO`, como la de R22.
7. **Commit en `claude/mejoras-diego-3`**, merge a `main` con `--no-ff`, guardianes en main, push.
8. **Marcar el bloque como hecho en este documento, con el número del informe.**

### Lo que el lazo NO puede hacer, nunca
- **Decidir nada reservado al director**: hacer público el repositorio (R16), la revisión de doble
  uso (R22), el experimento físico de nivel 2 (R19), cambiar las reglas, actuar en su nombre fuera
  del repositorio, **mover un umbral prerregistrado después de ver los datos**.
- **Enviar nada a Jena ni a ninguna evaluación externa.** Eso es un tiro único y lo autoriza él.
- **Editar un módulo sellado.** Mata su sello y deja irreproducible su acta. El arreglo va en un
  módulo nuevo que importa al viejo.
- **Aflojar un detector después de verlo disparar en contra.** Se arregla el código, no el detector.
- **Añadir órganos.** De 15, siete pasaron la puerta y dos están reprobados.

### Regla añadida por el director el 10-dic-2026: NO REINVENTAR
> *«Utiliza lo mejor de repositorios para crear lo que vayas, y mejóralo entendiendo sus problemas.»*

**Antes de escribir un mecanismo, se mira si existe vivo, y se anota su defecto conocido para no
heredarlo.** Tomamos el **mecanismo**, no la dependencia: si cuesta una GPU que no tenemos, se lee
el código y se reimplementa en pequeño.

| repositorio | para qué | su problema, medido |
|---|---|---|
| **PySR** (muy vivo, commit 23-nov-2026) | **el listón a batir**: único con recuperación no trivial en evaluación ciega (0.29) | su prior es un conjunto de operadores **explícito**, que es su virtud: auditable, a diferencia de un transformer |
| **lejepa-identifiability** | mide **exactamente nuestro R²(latente→verdad)**, con pruebas formales en Lean | el teorema asume latentes gaussianos; nuestras posiciones no lo son, y el propio paper muestra R² < 0.5 en trayectorias reales |
| **le-wm** (MIT, 4.7k estrellas) | pérdida de predicción latente, 15M parámetros, una GPU, horas | **no gana en robustez fuera de distribución** frente a un modelo centrado en objetos bien ligado: no sustituir nuestro cuello de botella por un JEPA plano |
| **lpwm** (MIT, ICLR 2026 Oral) | keypoints con **6 atributos explícitos** (posición, escala, profundidad, transparencia) | **conserva MSE por píxel**: arregla el cuello de botella, no la pérdida. Son ortogonales y no hay que confundirlos en la ablación |
| **cee-us** | **iCEM multi-paso + desacuerdo de conjunto**: el contacto emerge sin pagarlo | release de 2022 sin mantener, exige GPU, mujoco-py y Ubuntu 20. **Se lee, no se ejecuta** |
| **RLeXplore** (466 estrellas) | ocho algoritmos de exploración como implementación de referencia | semidormido desde abril de 2025; no declara si corre en CPU ni con estado de baja dimensión |
| **ai-buckingham** (nov-2026) | Buckingham-Π desde datos por espacio nulo e información mutua | **3 estrellas, 0 forks: nadie lo ha probado.** Y exige credenciales de un modelo de lenguaje |
| **bucki-data** | incluye **una variante de SINDy para ecuaciones adimensionales** — nuestro caso exacto | 8 commits, dependencias de 2021, sin instrucciones. **Código de paper, no librería** |

**Y la regla dura que de aquí sale:** un transformer preentrenado para regresión simbólica **queda
descartado como vía principal** — su prior está soldado en los pesos y **la fuga por el autor es
inauditable por construcción**. En evaluación ciega saca 0.00.

---

## 2. EL ESTADO DE PARTIDA, medido el 10-dic-2026
64 prerregistros · 74 informes · 89 módulos · 27 errores de método (13 mecanizados) ·
7 de 15 órganos pasaron la puerta · 2 reprobados · **R19 nivel 2: 0 de 4** · R22: 0 de 7.

Lectura obligada antes de empezar: `registros/ANALISIS-ESTRATEGICO-01.md` y
`registros/INVESTIGACION-02-ESTADO-DEL-ARTE.md`.

---

## 3. LOS BLOQUES

### BLOQUE 1 — El panel de métricas *(CERRADO — INFORME-76, 10-dic-2026)*
**Por qué primero:** sin esto, **ninguna conclusión posterior es interpretable**, y hay un trabajo
de ECCV 2026 que midió un modelo con exactitud humana cuyo desacuerdo con los humanos era del
26.4% frente al 4.8% entre humanos: estrategia enteramente no humana. **El R² agregado no distingue
«simula física» de «encontró una regularidad estadística».**
**Qué se construye:** módulo nuevo que mide, sobre latentes ya existentes:
- **selectividad de sonda**: R²(latente→verdad) **menos** R²(latente→verdad permutada por
  trayectoria), con capacidad de sonda **fijada y declarada**;
- una **segunda lectura no lineal** (MLP pequeño), porque hay evidencia de que la elección de
  lectura puede **invertir** el ranking entre objetivos de entrenamiento;
- **acuerdo entre semillas** como indicador de estrategia, no de exactitud.
**Criterio que puede fallar en contra:** si la selectividad del codificador de keypoints no supera
la del de píxeles, **nuestra ventaja publicada era de la sonda y no del cuello de botella**, y se
escribe así.
**No toca ningún módulo sellado.**

### BLOQUE 2 — El guardián de κ invertido, y el test de Noether *(CERRADO — INFORME-77, 10-dic-2026)*
**La cadena:** κ explota cuando las columnas del diccionario son casi dependientes sobre los datos,
es decir cuando existe `Σ cⱼθⱼ(x)` casi constante en las trayectorias — **que es la definición de
cantidad conservada representable en el diccionario**. Y Noether dice que una simetría continua
**produce** conservación. Luego: **simetría ⟹ conservación ⟹ colinealidad ⟹ κ grande.**
**Las tres pruebas, y la segunda es la que lo convierte en ciencia:**
1. **Recuperación:** en sistemas con invariante conocido representable, el vector singular de menor
   valor de Θ, disperso, debe **coincidir con el invariante** salvo escala.
2. **Causal (relación metamórfica con MECANISMO = un teorema):** **romper la simetría debe BAJAR κ.**
   Se añade amortiguamiento o una fuerza que rompa la invariancia rotacional, y se mide. Base
   distinta de cero.
3. **Clasificación:** κ alto puede venir de un invariante **o** de una variedad atractora. Se
   distinguen con el filtro de diversidad: **un invariante vale distinto en trayectorias distintas;
   una variedad vale lo mismo en todas.**
**Controles negativos obligatorios:** dos o tres mundos **sin invariante** (amortiguado, disipativo,
caótico) donde el proceso debe devolver **cero**. Se reporta la tasa de falsos descubrimientos sobre
ellos.
**Qué cambia en el motor:** `sindy4` está sellado y no se toca. El módulo nuevo lo importa y, donde
el guardián abortaba, **emite una segunda salida: el invariante**.
**Y una corrección pendiente:** varios informes nuestros describen como «ceguera del buscador» algo
que era **un hallazgo sin recoger**. Si el bloque confirma la cadena, se publica una corrección en
`registros/`, no se reescriben los informes.
**Esto alimenta el PAPER 1.**

### BLOQUE 3 — La puerta dimensional *(PARTIDO EN DOS el 10-dic-2026)*
**Por qué se partió, y no fue un plan:** el bloque exigía resolver antes un aviso leído —comprobar
si nuestro arreglo de la invariancia de escala incluyó normalización estadística de columnas—.
Al comprobarlo apareció un defecto distinto y anterior: `sindy4` mide su número de condición sobre
la matriz **cruda**, y la condición de una matriz cruda mide la degeneración **multiplicada por lo
mal elegidas que estén las unidades**. Cambiando sólo la unidad de tiempo, el motor pasa de ver la
ley a callar. **No se puede generar un diccionario honesto con un estadístico de decisión que las
unidades pueden voltear**, así que el estadístico va primero.

#### BLOQUE 3a — El número de condición invariante a unidades *(CERRADO con el criterio A REPROBADO — prerregistro-67, INFORME-78, 10-dic-2026)*
Resultado en una línea: la κ equilibrada por normas de columna separa igual y es invariante, la
κ cruda da un **falso positivo de conservación en 15 de 15 semillas**, y **la línea base tonta
—subir el tope a 1e16— empata**. El criterio A reprobó por pedir más cifras de las que un κ de
2.4e14 tiene: es el **error nº32** del catálogo.
**Lo que queda abierto y necesita prerregistro nuevo:** el criterio de invariancia contra el suelo
κ·eps en vez de contra un número fijo, y la pregunta de si `TOPE_CONDICION` sirve para algo.

#### BLOQUE 3b — El diccionario generado *(CERRADO — prerregistro-68, INFORME-79, 10-dic-2026)*
**Resultado en una línea:** el diccionario generado con un presupuesto de **una** constante
dimensional acierta **15 de 15** en el oscilador, igual que el que elegí a mano, contra **1 de 15**
del azar; y con ese presupuesto el arrastre cuadrático queda **prohibido (0 de 15)** y con dos se
recupera (15 de 15). Con **cero** constantes, la única ley admisible para `dx/dt` es `{v}`: la
identidad cinemática sale sin postular nada. **Dos cosas pendientes:** la enmienda 1 del criterio A
es **decisión del director**, y la regla de desempate entre conjuntos maximales **sigue siendo mía**
y queda declarada como deuda.

#### Lo que el bloque 3b deja planteado, y es grave *(pendiente, prerregistro propio)*
**¿Cuánto hay que subir el presupuesto para que la puerta dimensional deje de servir de nada?** Con
k=2 y grado 2 el conjunto admisible **ya es el diccionario completo**: la puerta no prohíbe ni un
término. Es decir, su poder no es una propiedad suya sino de la **razón entre el presupuesto y el
número de dimensiones base**. Con dos dimensiones base, k=2 lo permite todo. **Eso predice que la
puerta se vuelve inútil en cuanto el sistema necesita tantas constantes como dimensiones base
tiene** — y si es cierto, el método no escala a la física de verdad, donde las constantes abundan.
Hay que medirlo añadiendo masa como tercera dimensión base y subiendo el grado.

#### El plan original de 3b, para el registro
Declarar el vector de exponentes de unidades de cada canal medido y **generar** el diccionario como
todos los monomios dimensionalmente admisibles hasta una cota. **El diccionario deja de ser una
elección del autor y pasa a ser consecuencia de la instrumentación** — es el arreglo de raíz de la
fuga por el autor.
**El aviso ya está resuelto, y la respuesta tiene dos mitades.** Donde **no** muerde: no usamos
normas de columna para decidir qué monomios son admisibles, sólo para equilibrar el ajuste, y los
pesos vuelven a sus unidades; mínimos cuadrados es equivariante a escalar columnas. Donde **sí**
mordía: en el estadístico de la guarda, que es el bloque 3a.
**La pregunta que 3a le deja a 3b, y que es la buena:** el bloque 3a consigue invariancia a
unidades **sin declarar ni una unidad**, sacándola de los datos. Entonces, ¿qué compran las
unidades declaradas **por encima** de eso? Puede que nada para la condición, y sería un resultado
negativo valioso. Donde no puede comprar nada es gratis: lo que sí promete es **prohibir monomios**,
y el cálculo a mano dice que con **un solo** constante dimensional libre el diccionario admisible
del oscilador es `{x, v}` y los términos cuadráticos que yo puse a mano **nunca fueron
admisibles**. Eso convierte «cuántas constantes dimensionales se permiten» en un presupuesto
declarable, que es exactamente lo que el libro mayor de herencia debería cobrar.
**Criterio que puede fallar:** si el diccionario generado no recupera lo que el diccionario a mano
recuperaba, la puerta dimensional **cuesta capacidad** y se dice con el número. Y en un sistema
genuinamente no lineal, un presupuesto de una sola constante **prohibiría la ley verdadera**: ese
es el coste y hay que medirlo.

### BLOQUE 4 — Recalibrar CP y añadir el segundo estadístico *(CERRADO con A, C1 y D REPROBADOS — INFORME-81, 11-dic-2026)*
**Hecho:** prerregistro 70, `codigo/cp.py` (LA PUERTA ABIERTA), INFORME-81. **El hallazgo no es el
que el bloque iba a buscar: NINGÚN piso fijo de CP puede ser el correcto**, porque el óptimo se
mueve con el ruido (6–10 a ruido 0.002, exactamente 3 a 0.01, ninguno a 0.05) y el motor no sabe
cuánto ruido tiene. **Mi criterio A reprobó en la dirección contraria**: bajar el piso a 2.0 no
rescata el término débil, deja entrar términos falsos (2 de 15 contra 6 de 15). **Y el rival tonto
favorecido —ranking de magnitudes con k de regalo— empata en el caso limpio y GANA en los dos
ruidos altos.** `PISO_CP` **no se movió**, y la recomendación es que no se mueva.
Nuestro CP ≥ 3 está publicado con ese nombre desde marzo de 2026, con umbrales **0.3–0.4**, y sus
autores **admiten que no es principiado**. Se reporta **la curva de recuperación frente a CP**, no un
corte único, y se añade la **frecuencia de inclusión** del bootstrap que ya calculamos. Y se corrige
el registro: **presenté CP=3 como un corte con significado y eso es más de lo que la evidencia
sostiene.**

### BLOQUE 5 — El MSE ponderado por movimiento y la CURVA DE GROSOR *(CERRADO con D y E REPROBADOS — INFORME-82, 11-dic-2026)*
**Hecho:** prerregistro 71, `codigo/grosor.py` (LA PUERTA ABIERTA), INFORME-82. **LO
PUBLICABLE APRUEBA:** la curva del `Pixel` va de **0.2535** (grosor 1) a **0.7649** (grosor 8),
salto **0.5114** y **Spearman 1.0 exacto** sobre los seis puntos, con la **misma escena** —al
grosor 1 es idéntica píxel a píxel a la del prerregistro 57—. **A 64×64 el efecto es MÁS
fuerte**: el `Pixel` recupera **0.0815** con el brazo de un píxel, y en una semilla sale
**negativo**. El `Keypoint` sufre menos (sube 0.4098 contra 0.5114) pero **también sufre**: el
cuello de botella alivia y no resuelve. **EL ARREGLO BARATO REPRUEBA:** ponderar por movimiento
gana en **3 de 5** semillas y los criterios pedían 5 de 5; y **no se movió el criterio**. La
cuenta de potencia dice que **ni con quince semillas se zanjaría** si la tasa real fuera 0.6
(`P(X≥12|15,0.6) = 0.0905`), así que repetir con más semillas NO es el siguiente paso.
**El bloque más publicable de la semana.** Nadie mide que la pérdida por píxel subpondere objetos
delgados; nuestro dato (R² de 0.63–0.78 a 0.18–0.39) parece original y **le falta una curva en vez
de dos puntos**: barrer el grosor del brazo en 5–6 valores contra la fracción de píxeles ocupada.
Y la modificación barata: ponderar el MSE por **la diferencia entre cuadros consecutivos**, con un
piso. A 32×32 en gris con fondo estático es casi flujo óptico exacto y **cuesta una resta**.
**Riesgo declarado:** 32×32 está por debajo de todo lo publicado (mínimo 64×64). Añadir **un** punto
a 64×64 para mostrar que la tendencia se mantiene.
**Esto alimenta el PAPER 2.**

### BLOQUE 6 — Del «¿existe el invariante?» al «¿lo USA el predictor?» *(ABANDONADO por su propia condición — INFORME-84, 11-dic-2026)*
**Hecho y abandonado:** prerregistro 73, `codigo/usa.py` (LA PUERTA ABIERTA), INFORME-84.
**La condición de abandono estaba escrita antes de correr y se cumplió en la forma más
extrema: 0 de 12 modelos decodifican el invariante, con R² NEGATIVO en los doce.**
**La causa es mía y es instructiva: el arreglo de un defecto creó el siguiente.** La ficha
cerró LA PUERTA con razón —el «fuera de distribución» se solapaba con el de dentro— y mi
arreglo (llevar cada trayectoria a energía uno) dejó el invariante **constante, con
desviación 1.603e-11**: no había nada que decodificar. **La tensión era cuantificable de
antemano:** con un factor `f`, el fuera es disjunto si y sólo si **f²·mín(E) > máx(E)**, o
sea **f > 2.4** con los números medidos, y congelé f = 2. **NO subí el factor para salvarlo.**
El arreglo va al **BLOQUE 15**, con prerregistro nuevo y módulo nuevo que importa a `usa.py`,
y la desigualdad irá **en la ficha** para que no se pueda correr con un factor inválido.
**Lo que queda y se reutiliza tal cual:** la ablación probada por los dos lados (ablar la
dirección cero no cambia nada, ablar una unitaria sí, deja la componente constante y no toca
lo ortogonal) y el nulo por permutación (ρ>0.99 con p<0.02 sobre relación perfecta; ρ=0 con
p>0.5 sobre ninguna). Y un **error nº33** nuevo en el catálogo, con detector y daño propios.

### BLOQUE 15 — ¿Lo USA el predictor? (segundo intento, con la desigualdad en la ficha) *(pendiente)*
Lo abre el INFORME-84. Mismo diseño que el prerregistro 73, con **tres** arreglos: (1) el
factor fuera de distribución cumple **f²·mín(E) > máx(E)**, comprobado en la ficha; (2) las
energías de entrenamiento **varían** y el objetivo de la sonda pasa por
`disciplina.d_objetivo_sin_varianza` antes de juzgar nada; (3) el módulo **importa** a
`usa.py` en vez de copiarlo, que es la regla de la casa para los sellados.
En 12 modelos el invariante es decodificable con R² = 1.00 y en la mitad **es causalmente inerte**;
la decodificabilidad **no predice nada** y la brecha de uso predice la exactitud fuera de
distribución con r = +0.97. Se mide **sobrescribiendo esa dirección en las activaciones** y viendo
si la predicción cambia, con **nulo de dirección aleatoria emparejada en norma**. Modelos de menos
de 100 000 parámetros: corre en CPU.
**Resucita el estudio del INFORME-75**, cuyo nulo contrastaba la pregunta equivocada.

### BLOQUE 7 — El generador de leyes aleatorias CON UNIDADES *(pendiente)*
**No existe.** El de Jena es adimensional; el de Feynman tiene unidades y solo 120 leyes conocidas.
Si la puerta dimensional es central en nuestro motor, **este generador hay que construirlo**, y es
publicable por sí mismo.
**Diseño:** álgebra tipada por dimensiones físicas; operadores cerrados y declarados; **la gramática
genera, no enumera**; y tres certificados por mundo: **identificabilidad** con penalización por
complejidad, **no-colisión** entre mundos, y **ablación del diccionario** (cada elemento necesario,
ninguno suficiente).
**Esto alimenta el PAPER 3 y es el prerrequisito del examen ciego del autor.**

### BLOQUE 8 — Exploración con horizonte y progreso *(pendiente)*
El desacuerdo de conjunto **no está roto** (+19.8% sobre el azar en un estudio de 24 objetivos de
dic-2026) pero **solo funciona optimizado sobre un horizonte**: la misma señal pasa de 250.9 a 1.8
al bajar a un paso. Y hay un método de ICLR 2026 que **recompensa el progreso en vez del error**,
cumple nuestra restricción al 100%, está demostrado a 50 000 pasos, y **esquivaría el 20.7% de G14**
en vez de arreglarlo.
**Criterio congelado con potencia calculada ANTES**, como el prerregistro 61.

### BLOQUE 9 — La prueba de una hora que puede reclasificar un órgano reprobado *(pendiente)*
Ajustar los cinco modelos cuadráticos sobre un buffer con contactos y medir el **R² por dimensión,
dentro y fuera del radio**. Si dentro es mucho peor y el desacuerdo no sube en consecuencia,
**tenemos sesgo de aproximación disfrazado de ruido irreducible** — y el 20.7% de `incertidumbre`
no sería «confunde ruido con ignorancia curable» sino **sesgo del modelo mal clasificado**.
**Si sale positivo, hay que revisar el INFORME-72 y la ficha de G14 antes de construir encima.**

### BLOQUE 11 — LA COLA DE PREGUNTAS ABIERTAS *(CERRADO con B REPROBADO — INFORME-80, 10-dic-2026)*
**Hecho:** `codigo/preguntas.py` (LA PUERTA ABIERTA), prerregistro 69, INFORME-80, y la cola en
`registros/COLA-DE-PREGUNTAS.json`. **28 actas abren 29 preguntas; 2 estaban contestadas, 26 quedan
encoladas a un bloque y 1 descartada por no ser medible.** El guardián entra en la lista obligatoria
y es el **noveno**. **El criterio B reprobó:** el extractor cubre del INFORME-50 en adelante y pierde
preguntas abiertas de los informes 1 al 49, que las abrían sin formato fijo —el 19 las rotulaba
«Pregunta nueva que abre», el 45 las ponía en una lista «P1»—. **No se añadió una cuarta regla de
formato para salvar el criterio.**

**Encargo del director el 10-dic-2026, y es un agujero real del proyecto que él vio y yo no:**
*«deberíamos agregar un proceso que al momento de responder la pregunta sigues y te haces nuevas
preguntas de la hipótesis y sigues preguntando, probando y mejorando a Diego».*

**Medido:** **24 actas abren una pregunta** en su sección de Regla 18. **Ninguna se cobra nunca.**
Yo elegía la siguiente a dedo, sin registro. Ejemplos que llevan meses ahí: *«¿cuánto de lo que
Diego ha elegido explorar lo eligió por ruido y no por ignorancia?»*, *«¿quién decide qué observa
Diego? Hoy el mundo publica seis columnas porque yo elegí seis»*, *«¿cuántos de nuestros defectos de
órgano son en realidad defectos de instrumento?»*.

> **La Regla 18 era un ritual de cierre, no un proceso.**

**Qué se construye:** un módulo que extrae **a máquina** la pregunta de Regla 18 de cada acta y
mantiene una cola en `registros/`, más un **guardián** que exija que cada pregunta esté en uno de
tres estados: **contestada** (con el informe que la contesta), **encolada** (con el bloque que la
tomará), o **descartada con razón escrita**. Igual que la deuda de reglas: contada, no olvidada.

**Criterio que puede fallar en contra:** si el extractor no encuentra las preguntas de las 24 actas
que sí las tienen, no sirve; y si inventa preguntas donde no hay sección de Regla 18, miente.
**Los dos lados se prueban.**

### BLOQUE 12 — Adoptar la κ equilibrada *(CERRADO con B2 y D REPROBADOS — INFORME-83, 11-dic-2026)*
**Hecho:** prerregistro 72, `codigo/equilibrio.py` (LA PUERTA ABIERTA), INFORME-83.
**Queda probado que la guarda de hoy está MAL:** tira **15 de 15** semillas del `oscilador` a
partir de β=1000 sobre un sistema que a β=1 maneja perfectamente, y aborta `caida_con_roce`
en las **90** corridas. **La equilibrada no pierde una sola semilla en ninguno de los seis β.**
**PERO el criterio D reprueba con CERO discrepancias en 255 corridas:** la línea base tonta
—subir el tope a 1e16 y no entender nada— hace **exactamente lo mismo**, así que los datos
**no justifican** preferir la equilibrada. La decisión pasa a ser **por argumento y no por
medida**, y el argumento está medido en la ENMIENDA 1: de las tres guardas, la equilibrada es
**la única que acierta los tres casos** —degeneración exacta, colinealidad real con columnas
ya escaladas, y cambio puro de unidades—. **Y el 2 de 15 del bloque 4 NO REPLICA: sale 0.**
Lo autoriza la firma 5. **No se edita `sindy4.py`**: el arreglo va en un módulo nuevo que lo
importa. Lo que hay que medir con criterio congelado antes de correr: si la κ equilibrada por normas
de columna **no rompe** lo que hoy funciona —las campañas del oscilador, donde κ cruda es ~9 y nunca
toca el tope— y **rescata** lo que hoy se aborta. **Línea base tonta obligatoria: subir el tope en
vez de equilibrar.** El INFORME-78 ya midió que esa línea base **empata** en el caso de su bloque,
así que no es cómoda. Y el suelo de ruido numérico de la medida se calcula **antes** de congelar
cualquier tolerancia (error nº32).

### BLOQUE 13 — ¿Para qué sirve `TOPE_CONDICION`? *(pendiente — AUTORIZADO el 11-dic-2026)*
Lo autoriza la firma 6, y es la pregunta abierta del INFORME-78. Dos medidas en contra ya en el
registro: efecto **cero** sobre el caso del INFORME-54 (0 leyes de 75 con guarda estricta y laxa), y
un sistema entero abortado en 15 de 15 (INFORME-81). **La guarda NO se borra por este estudio**: se
mide qué cazaría una guarda sobre la κ **equilibrada** frente a la cruda, y qué se pierde sin
ninguna. Depende del bloque 12.

### BLOQUE 14 — ¿Qué compra el bootstrap que no compre un solo número? *(pendiente — AUTORIZADO el 11-dic-2026)*
Lo autoriza la firma 7, y sale del hallazgo más incómodo del bloque 4: el rival tonto con *k* de
regalo **empata en limpio y gana en los dos ruidos altos**. Antes de diseñar un piso adaptativo hay
que medir si los 200 remuestreos por corrida compran algo. **El rival a batir es el ranking de
magnitudes, y hay que quitarle el regalo**: una regla que estime *k* sin mirar la respuesta. Si CP
no le gana a eso, el aparato entero sobra y hay que decirlo.

### BLOQUE 20 — ¿Por qué PySR rinde tres veces menos que su cifra publicada? *(pendiente — y sólo tiene sentido si la línea de física NO se archiva)*
Lo abre el INFORME-86. La línea base midió **0.096667** de recuperación global donde su paper
publica 0.29 ± 0.04, y el acta **no** separa las tres causas candidatas: la muestra de 300 cargada
de OEIS, el presupuesto por defecto de su `regressors.PySR`, y el ruido de 190 de los 900
problemas. La distancia de árbol **sí** cuadra con la suya —13.0 contra 13.4 ± 0.7—, así que el
arnés no está roto de forma obvia. **Esto no cambia el veredicto del bloque 17**: Diego perdió
contra una línea base que estaba por debajo de su nivel publicado, lo que endurece la derrota. Se
mide porque cualquier comparación futura contra PySR arrastra esta duda, y **sólo si el director no
archiva la línea de física**.

### BLOQUE 10 — Verificaciones pendientes *(pendiente)*
- **Leer los dos artículos que el investigador no pudo abrir.** Uno de julio de 2026 sobre
  protocolos de evolución de hipótesis: **es el único riesgo de que el libro mayor ya exista.**
- Verificar en fuentes primarias las dos rondas de financiación citadas de segunda mano.
- **Arreglar la validez evidencial de nuestros 19 daños**: registrar, por cada daño, qué observación
  podría refutarlo y si llegó antes del primer uso. Hoy el 19/19 no distingue «el detector sonó
  porque funciona» de «sonó porque el orden fue favorable».
- **HECHO el 10-dic-2026 (INFORME-78):** `actas.py` no leía el exponente de una cifra en notación
  científica, así que de «4.4e10» comparaba el 4.4 contra los datos. Podía **aprobar de menos**:
  una mantisa presente por casualidad validaba un exponente equivocado. Arreglado, y las 30 actas
  siguen limpias con el auditor corregido. **Daño nº20 añadido a la meta-auditoría** para que la
  regresión no vuelva en silencio.
- **Nuevo, abierto por el INFORME-84: ¿cuántas de nuestras fichas de sanidad comprueban que la
  cantidad medida TENGA VARIANZA?** La del prerregistro 73 no lo hacía, y dejó pasar un
  entrenamiento donde el objetivo era constante con desviación **1.603e-11**. Es el error nº28
  —«aprueba sobre vacío»— una vuelta más adentro: **no es una lista vacía, es una lista llena de
  valores idénticos**, que para una regresión es lo mismo. El detector ya existe
  (`d_objetivo_sin_varianza`, error nº33, con su daño de meta-auditoría) **pero nadie ha repasado
  las fichas anteriores.** No está medido.
- **Nuevo, abierto por el INFORME-83: ¿hay en el repositorio alguna corrida real que caiga en el
  "caso B"?** La ENMIENDA 1 del INFORME-83 midió que la guarda tonta **pierde** una colinealidad real
  con las columnas ya bien escaladas (κ = 1.83833e+08, por debajo de su tope de 1e16) y que la
  equilibrada la caza. Pero **en 255 corridas del proyecto no apareció ni un caso así.** Si no
  aparece nunca, la diferencia entre las dos candidatas es teórica y la decisión debería tomarse por
  simplicidad. **Lo mecánico que falta:** el κ equilibrado de **todas** las matrices de diseño que el
  proyecto ha construido, contando cuántas caen entre 1e6 y 1e16. **No lo he hecho.**
- **Nuevo, abierto por el INFORME-82: ¿cuánta de la penalización por delgadez es de la PÉRDIDA y
  cuánta del MUESTREO de la convolución?** Las dos arquitecturas reducen el lado a la cuarta parte
  con dos pasos de zancada 2, así que un brazo de un píxel **puede caer entre muestras**. Si el
  problema fuera sólo de la pérdida, cambiar la zancada no debería importar. **No está medido**, y
  hasta medirlo la afirmación publicable es *«la pérdida por píxel subpondera objetos delgados EN
  ESTA ARQUITECTURA»*. Está encolada al bloque 5, que es el que tiene el montaje.
- **Nuevo, abierto por el INFORME-81: ¿cuántas de nuestras guardas disparan sobre una cantidad que
  NO es invariante a unidades?** El bloque 3a midió que κ cruda no lo es; el bloque 4 midió el
  precio: **un sistema entero abortado en 15 de 15 semillas por un factor de 1.46** sobre un número
  que cambia con las unidades. Equilibrado, κ baja de 1.46e6 a **864** y **ninguna de las 45
  corridas pasaría el tope**. `TOPE_CONDICION` no es la única guarda con umbral absoluto sobre una
  cantidad con unidades: **`PISO_PESO = 0.01` es otra y no la he revisado.** Nadie ha hecho el
  censo. **No está medido.**
- **Nuevo, abierto por el INFORME-80: ¿cuántas preguntas abiertas hay en los 49 informes anteriores
  a la Regla 18?** El criterio B del prerregistro 69 probó que hay **al menos dos** —el INFORME-19 y
  el 45— en formatos que ninguna regla reconoce. Si en 49 actas hubiera otras tantas, la cola cubre
  el tramo fácil y **deja fuera el histórico entero**, y lo que este proyecto olvida sería más que
  27 de 29. **Medirlo exige decidir qué cuenta como pregunta abierta en un texto sin formato**, que
  es justo la decisión que la Regla 18 vino a quitar de mis manos. **No está medido.**
- **Las 26 preguntas encoladas por el INFORME-80 se cobran en sus bloques**, y el guardián
  `preguntas` bloquea si alguna pierde su estado. Las que caen aquí, en el bloque 10, son **once**.
- **Nuevo, abierto por el INFORME-78: ¿para qué sirve `TOPE_CONDICION`?** Sobre el caso del
  INFORME-54, que es el único que motivó su existencia, su efecto medido es **cero** —la guarda
  estricta y la laxa declaran las mismas 0 leyes de 75 casos—, y tiene un falso positivo en 15 de
  15 semillas. Si la respuesta es «para nada», hay una guarda en el corazón del proyecto que sólo
  hace daño. **Necesita prerregistro propio: no se borra una guarda por un resultado de pasada.**

---

## 4. LOS PAPERS, y el idioma en que se escriben
Tres candidatos, en orden de madurez. **Formato: abstract, introducción con el hueco citado, método,
criterios preregistrados, resultados con tablas, limitaciones declaradas, y qué NO se afirma.** El
mismo idioma que los artículos que leímos — y con la honestidad que varios de ellos no tuvieron.

| | título de trabajo | qué afirma | estado |
|---|---|---|---|
| **PAPER 1** | El número de condición de la librería como detector de simetría oculta | κ no es un fallo numérico: encadena con Noether. Y el filtro de diversidad separa invariante de variedad atractora | depende del **bloque 2** |
| **PAPER 2** | La pérdida por píxel subpondera objetos delgados | curva de R² contra fracción de píxeles ocupada, con control de selectividad de sonda | depende de los **bloques 1 y 5** |
| **PAPER 3** | Un generador de leyes aleatorias con unidades coherentes, y el examen ciego del autor | el primer espacio de leyes que la puerta dimensional puede filtrar, con auditoría de cobertura del prior | depende del **bloque 7** |

**Regla de honestidad en los tres:** cada uno lleva la frase de lo que el protocolo **no puede**
lograr. La nuestra: *la gramática puede estar fuera de mi lista declarada y seguir dentro de mi prior
implícito; la auditoría acota lo declarado, no lo latente.*

---

## 5. LO QUE ESPERABA LA FIRMA DEL DIRECTOR — **FIRMADO EL 11-dic-2026**
> El director pidió la lista de decisiones con mi recomendación y respondió **«si de acuerdo con
> tus recomendaciones»**. Las ocho quedan firmadas, con mi recomendación como contenido de la
> firma, y el registro completo —qué recomendé y con qué razón medida— está en
> **`registros/FIRMAS-02-DICIEMBRE.md`**. Revocable con una palabra.

1. ~~Sustituir «sin herencia» por «herencia declarada…»~~ → **FIRMADO.** La promesa del proyecto es
   ahora **«herencia declarada, y el descubrimiento medido como corrección del error heredado»**.
   Enmienda escrita en `CIMIENTOS.md` §1. **El nombre del repositorio NO cambia: eso es R16.**
2. ~~Autorizar el examen ciego con separación de poderes~~ → **FIRMADO.** **Yo no escribo el
   evaluador, ni el generador de las leyes del examen, ni el baremo.** Hace falta un generador y un
   evaluador que no vengan de mí; **la evaluación de Jena/ERBench es exactamente eso**, así que el
   examen ciego y el envío son la misma pieza vista de dos lados.
3. ~~El envío a Jena~~ → **FIRMADO: todavía NO.** Después de los bloques 5 al 10 **y** con la κ
   equilibrada adoptada o descartada por medida. Razón: el bloque 4 midió que nuestro mejor
   estadístico pierde contra un ranking de magnitudes y que el segundo sistema recupera 0 de 15.
   El listón es 0.29 y cada identificador es un tiro único. **La decisión final sigue siendo suya.**
4. **R19 nivel 2** y **R22**: siguen reservadas, no mecanizables y no delegadas. **0 de 7 nodos**
   tienen revisión de doble uso escrita, y `reglas.py` lo cuenta en cada corrida.
5. ~~La κ equilibrada del prerregistro 67~~ → **FIRMADO: SE ADOPTA**, por prerregistro nuevo y **sin
   editar `sindy4.py`**. El criterio A no falló porque la invariancia fallara, sino porque congelé
   una tolerancia **por debajo del suelo de ruido numérico** (error nº32). Precio medido de no
   adoptarla: **45 corridas de 45** abortadas por un factor de 1.46. → **BLOQUE 12**.
6. ~~`TOPE_CONDICION`~~ → **FIRMADO: se revisa con prerregistro, la guarda NO se borra.** Dos
   medidas en contra (efecto cero en el caso que la motivó; un sistema entero abortado) y una razón
   para no borrarla: quitándola, la caída pasa de 0 de 15 a sólo **2 de 15**. → **BLOQUE 13**.
7. ~~`PISO_CP`~~ → **FIRMADO: no se mueve.** Ningún piso fijo puede ser el correcto. Y antes de
   diseñar un piso adaptativo, se mide **qué compra el bootstrap de 200 remuestreos que no compre el
   único número de regalo del rival tonto**. → **BLOQUE 14**.
8. **R16 (repositorio y panel públicos)** → **FIRMADO: siguen privados.** No hay nada que publicar:
   «nodos con experimento físico propio, 0 de 4».

9. **El criterio B del prerregistro 65 no tenía número** («la selectividad del latente verdadero
   sale *alta*»). Medido ahora sobre las quince semillas (CORRECCIÓN-04): mínimo
   **0.4804853508809416**, mediana **0.9998012839999312**, y **1 de 15** por debajo del piso que su
   propia ficha exige. **Mi recomendación: tratarlo como REPROBADO, no por el valor —la mediana es
   alta por cualquier lectura— sino porque no tenía número.** Y con él queda pendiente de rejuicio
   todo lo que usa la selectividad: bloque 1, bloque 5, PAPER 2 e INFORME-67 (tabla del §6).
   **Decisión suya.**
10. **La enmienda 1 del prerregistro 68.** El 11-dic la juzgué yo por delegación suya y la declaré
   «arreglo de código». **Lo retiro: usted me ha dicho que no use su delegación para juzgar mis
   propios criterios, y tiene razón.** El argumento sigue en pie y está en
   `registros/FIRMAS-02-DICIEMBRE.md`, pero **la decisión vuelve a ser suya** y el bloque 3b queda
   **PENDIENTE DE CONFIRMACIÓN** en el §6.
11. **¿Una dirección cuenta como número?** La regla de cierre dice que un criterio sin número
   reprueba. El criterio B del prerregistro 66 dice «romper la simetría **BAJA** κ»: no tiene
   número, pero **sí tiene dirección, y una dirección puede salir al revés**, así que es
   falsificable — a diferencia de «alta», que no lo es. **Las relaciones metamórficas de todos los
   módulos son de esa forma** (`esperado: "sube"/"baja"`), así que la lectura de este punto afecta
   al paso 1 de LA PUERTA en todo el proyecto. **No la hago por usted.** Mi recomendación: una
   dirección cuenta, un adjetivo no.
12. **¿Una comprobación extra para cada arreglo de montaje?** Dos veces en dos días un arreglo mío
   creó el defecto siguiente (INFORME-80 enmienda 1, INFORME-84). **Eso sería una regla nueva y
   cambiar las reglas es suyo.**

### LAS TRES QUE EL DIRECTOR DELEGÓ A MI CRITERIO EL 11-dic-2026
5. **¿Debería Diego tener un cuerpo que alcance su mundo?** La abrió el INFORME-57 y llevaba
   meses sin recoger. **No es una pregunta medible: es una decisión de diseño**, y la cola de
   preguntas la descartó por eso, anotándola aquí (INFORME-80).
6. **DECIDIDO POR MÍ, POR DELEGACIÓN SUYA DEL 11-dic-2026 — queda firmado para que se pueda
   discrepar.** Usted me dejó tres decisiones a mi criterio y éstas son las dos que tomé, con su
   argumento:
   - **Bloque 11 se queda con el criterio B reprobado**, en vez de retirarse y rehacerse con los
     informes 1 al 49 dentro. Razón: lo que B reprueba **no es el mecanismo, es la cobertura del
     histórico**; el guardián muerde (58 fallos sembrado, 0 clasificado; dos daños de meta-auditoría
     cazados) y el proyecto pasó de 0 a 30 preguntas recogidas. Retirarlo dejaría el repositorio
     **sin mecanismo mientras tanto**. La cobertura del histórico se cobra en el bloque 10 con
     prerregistro propio.
   - ~~**La enmienda 1 del prerregistro 68 es un arreglo de código…**~~ **RETIRADO el 11-dic-2026
     por orden del director: no se usa su delegación para juzgar mis propios criterios.** El
     argumento queda escrito y la decisión vuelve a él (§5.10). Lo que sigue en pie: Razón: el prerregistro declaró el conjunto
     admisible **como conjunto** (`{x, v}`) y el orden nunca estuvo en el criterio escrito; mi
     código comparaba tuplas ordenadas. Y la enmienda es **conservadora en contenido**: la Regla 31
     comprueba que `{x,v} ≠ {x,v2}`, así que sigue rechazando todos los conjuntos equivocados. Un
     cambio de criterio habría **ensanchado** lo aprobable; éste no ensancha nada. **El archivo de
     datos conserva las dos versiones** —la que falla y la que aprueba— para que nadie tenga que
     creerme.
   - **Lo que NO tomé por delegación: mover un umbral prerregistrado.** Usted lo declaró suyo y no
     delegable, y sigue en pie. Mi respuesta sobre `PISO_CP` es **no mover nada**, así que no he
     usado la delegación para tocar ningún umbral (INFORME-81 §3 y §9).
7. **El criterio B del prerregistro 69 quedó REPROBADO y el guardián se adoptó igual.** El
   extractor de preguntas cubre del INFORME-50 en adelante y **pierde preguntas abiertas de los
   informes 1 al 49**, que las abrían sin formato fijo. Si usted considera que un criterio
   reprobado impide adoptar el módulo, **se retira y se rehace con el histórico dentro**
   (INFORME-80 §8).

## 6. REGISTRO DE AVANCE

### REGLA DE CIERRE — fijada por el director el 11-dic-2026 y **precisada por él el mismo día**
> **1. QUÉ CUENTA COMO CRITERIO.** Precisión del director:
> - **Un criterio con DIRECCIÓN escrita** (signo o sentido del cambio) **CUENTA como criterio
>   válido**, porque **puede reprobar si sale al revés**.
> - **Un criterio de TAMAÑO sin número** («alto», «bueno», «claro») **NO cuenta y se da por
>   REPROBADO.**
> - *(Lectura que aplico y declaro: un **predicado binario** —«se rechaza», «no está vacía», «da el
>   mismo veredicto»— también cuenta, porque puede fallar. No es un criterio de tamaño.)*
> **2. Un bloque cuyo criterio de ADOPCIÓN reprobó se marca REPROBADO**, no «CERRADO con X
> REPROBADO». El criterio de adopción es el que decide si lo que el bloque construía se usa.
> **3. Esta regla reetiqueta la tabla. NO toca ninguna acta:** cada acta dice lo que midió, y lo que
> cambia es cómo se cuenta aquí.

### EL BARRIDO DE LA REGLA 1, hecho el 11-dic-2026 sobre LOS 74 PRERREGISTROS
**Resultado: UN SOLO criterio cae en todo el proyecto, y es el que el director ya había señalado.**

| prerregistro | criterio | cómo está escrito | veredicto |
|---|---|---|---|
| **65** | **B** | *«la selectividad es **alta** en las 15»* | **REPROBADO — tamaño sin número** |
| 47 | D | «`sindy3` debe **seguir fallando** A y B» | válido, predicado binario |
| 50 | A | «la intersección **no está vacía**» | válido, predicado binario |
| 52 | A | «declara invariante en **5 de 5**» | válido, umbral de conteo |
| 52 | C | «**no** declara invariante en **5 de 5**» | válido, umbral de conteo |
| 52 | D | «da **el mismo veredicto** en las 5 semillas» | válido, igualdad |
| 58 | B | «se lleva **menos de 2.0 de 10**» | válido, comparación numérica |
| 62 | B | «**menos de 2.0 de 10**» | válido, comparación numérica |
| 66 | **B** | «romper la simetría **BAJA** κ» | **válido, DIRECCIÓN** — salió ×7 348 401 682 |
| 72 | E | «**el mismo** en los seis β» | válido, igualdad |

> **Y UNA COSA QUE NO PUEDO MECANIZAR, con la prueba de por qué.** Intenté convertir la regla en un
> detector de texto y **no se puede con listas de palabras**: mi primer barrido dio por bueno el
> criterio B del prerregistro 65 **porque contiene un «15»** —el número de semillas, que no es un
> umbral— y marcó como sospechosos nueve criterios válidos. **«Contiene un dígito» no es «tiene
> umbral».** Lo mecanizable es **hacia delante**: que cada prerregistro nuevo escriba su umbral en
> forma comprobable (`UMBRAL A: recuperacion >= 12/15`), y eso sí se puede exigir. Hacia atrás hay
> que leer cada criterio a mano, y está leído: la tabla de arriba es ese trabajo.

*Cada bloque, al cerrarse, se marca aquí con su número de informe y la fecha. Una sesión nueva lee
esta tabla para saber dónde está.*

| bloque | estado | informe | fecha |
|---|---|---|---|
| 1 panel de métricas | **REPROBADO — CONFIRMADO POR EL DIRECTOR el 11-dic-2026** por no tener número; y su ficha pasa por la semilla que le toca (CORRECCIÓN-04). **El umbral para su sucesor ya está fijado por él: selectividad ≥ 0.5 en TODAS las semillas** | INFORME-76 + CORRECCIÓN-04 | 11-dic-2026 |
| 2 κ y Noether | **CERRADO** — la precisión del director del 11-dic resuelve su criterio B: tiene **dirección**, luego es válido, y aprobó con ×7 348 401 682. Los cinco criterios aprueban | INFORME-77 + CORRECCIÓN-03 | 11-dic-2026 |
| 3a κ invariante a unidades | **REPROBADO** — el criterio A era el de adopción y reprobó (regla de cierre 2). Lo que sí quedó medido: κ cruda **no** es invariante a unidades | INFORME-78 | 10-dic-2026 |
| 3b diccionario generado | **CERRADO** — **el director aprobó la enmienda 1 el 11-dic-2026 como arreglo de código, no como cambio de criterio.** La decisión es SUYA, no mía | INFORME-79 | 11-dic-2026 |
| 4 CP recalibrado | **REPROBADO** — A, C1 y D reprobaron, y D era el de adopción (regla de cierre 2). Lo que sí quedó medido: **ningún piso fijo de CP puede ser el correcto** | INFORME-81 | 11-dic-2026 |
| 5 curva de grosor | **PARTIDO: la CURVA aprueba (A, B, C, F) · el ARREGLO BARATO queda REPROBADO** (D y E eran su criterio de adopción). **No se llama publicable hasta medir la zancada, §3 bloque 16** | INFORME-82 | 11-dic-2026 |
| 6 ¿lo usa el predictor? | **ABANDONADO por su propia condición** | INFORME-84 | 11-dic-2026 |
| 15 ¿lo usa el predictor? (2º intento) | pendiente | — | — |
| 16 ¿pérdida o zancada? | **CERRADO — contesta que NO es la zancada** | INFORME-85 | 11-dic-2026 |
| 18 ¿cuánta de la curva de grosor es capacidad? | pendiente — **lo abre el INFORME-85** | — | — |
| 19 un control que EXCLUYA la frecuencia de la escena | pendiente — **lo exige la ficha corregida del panel, que reprueba en la semilla 431** | — | — |
| 20 ¿por qué PySR rinde tres veces menos que su cifra publicada? | pendiente — **lo abre el INFORME-86; sólo si la línea de física no se archiva** | — | — |
| 17 primer contacto con un juez que no escribí (ERBench) | **REPROBADO — la condición de archivo falla por las dos mitades: PySR recupera 17 veces más que Diego** | INFORME-86 | 11-dic-2026 |

### LO QUE DEPENDE DEL PANEL, Y QUEDA PENDIENTE DE REJUICIO
*La CORRECCIÓN-04 midió que la ficha de `panel.py` pasa por la semilla que le toca y que su criterio
B no tenía número. Todo lo que use la selectividad como medida depende de esa decisión, que es del
director (§5.9). Hasta que se resuelva:*

| depende del panel | por qué | estado |
|---|---|---|
| **bloque 1** (el panel mismo, INFORME-76) | es el instrumento auditado | **pendiente de rejuicio** |
| **bloque 5** (curva de grosor, INFORME-82) | su R² lineal fuera de muestra es el mismo instrumento, sin el control de selectividad | **pendiente de rejuicio** |
| **bloque 5**, segundo frente | el INFORME-85 midió que **la curva es sensible a la CAPACIDAD**: el softmax ensanchado pasa de 0.5390 a **0.7505** en el caso delgado sin tocar zancada ni pérdida | **pendiente del bloque 18** |
| **PAPER 2** (la curva de grosor) | su figura principal sale del bloque 5 | **pendiente de rejuicio** |
| **INFORME-67** (la ventaja del cuello de botella) | es la afirmación que el panel fue a controlar | **pendiente de rejuicio** |

| 7 generador con unidades | pendiente | — | — |
| 8 exploración con horizonte | pendiente | — | — |
| 9 la prueba de una hora | pendiente | — | — |
| 10 verificaciones | pendiente | — | — |
| **11 la cola de preguntas abiertas** | **REPROBADO** — B era el criterio de adopción y reprobó (regla de cierre 2). **El guardián sigue en operación** —es el noveno y corre en cada ciclo— pero el bloque no se cuenta como cerrado | INFORME-80 | 10-dic-2026 |
| 12 adoptar la κ equilibrada | **REPROBADO** — D era el criterio de adopción y dio CERO discrepancias en 255 corridas (regla de cierre 2). La adopción queda **por argumento, no por medida** | INFORME-83 | 11-dic-2026 |
| 13 ¿para qué sirve TOPE_CONDICION? | **EN MORATORIA** por orden del director del 11-dic-2026 | — | — |
| 14 ¿qué compra el bootstrap? | **EN MORATORIA** por orden del director del 11-dic-2026 | — | — |
