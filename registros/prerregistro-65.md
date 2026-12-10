# Prerregistro 65 — EL PANEL DE MÉTRICAS: ¿nuestra ventaja era del cuello de botella o de la sonda? — 10 de diciembre de 2026
**Bloque 1 de la HOJA-DE-RUTA-01. Autorizado por el director. Peldaño (Regla 9): Fase 1.**
**Estado: FIRMADO después de la lectura previa del catálogo y antes de escribir `panel.py`.**

---

## 0. POR QUÉ ESTE BLOQUE VA PRIMERO
Porque **sin él ninguna conclusión posterior es interpretable**, y porque hay dos resultados de 2026
que apuntan directamente a nuestro instrumento de medida:

1. **ECCV 2026:** un modelo alcanzó exactitud a nivel humano en un benchmark de física —73.2% contra
   74.2%— con un **desacuerdo modelo-humano del 26.4% frente al 4.8% entre humanos**. Las tres
   arquitecturas probadas usaban **estrategias enteramente no humanas**, apoyadas en regularidades
   estadísticas de la escena y no en simulación.
   > **La exactitud agregada —y por extensión nuestro R²— no distingue «simula física» de «encontró
   > una regularidad».**
2. **EMNLP 2019, y es el control que nos falta:** una sonda sin control de capacidad llega al 97.3%
   en una tarea **y al 92.8% en una tarea de control con etiquetas aleatorias fijas**. La
   *selectividad* es la diferencia, y con capacidad controlada pasa de 4.5 a 16.6. **El dropout no
   la mejora; controlar la capacidad sí.**

**Nuestro R² lineal desnudo no tiene control.** Cualquier lector escéptico puede alegar que la sonda
memoriza, y hoy no tenemos con qué contestarle.

## 1. LA PREGUNTA, y puede salir en nuestra contra
> ¿La ventaja del cuello de botella espacial sobre el latente plano **sobrevive al control de
> selectividad**, o era de la sonda?

El INFORME-67 publicó que el codificador de keypoints aguanta donde el de píxeles se desploma
(0.6287–0.7848 contra 0.1838–0.3852 en brazos delgados). **Si la selectividad no reproduce esa
diferencia, aquella ventaja era del medidor y no del cuello de botella, y se escribe así.**

## 2. LO QUE SE MIDE
Para cada semilla y cada codificador, sobre el **mismo** latente:

| | qué | por qué |
|---|---|---|
| **R² crudo** | sonda lineal del latente a la verdad del simulador, con capacidad **declarada y fijada** | lo que publicamos hasta hoy |
| **R² de control** | la misma sonda a la **verdad permutada por trayectoria** | lo que la sonda consigue sin información real |
| **selectividad** | la **diferencia** de los dos | lo único interpretable de los tres |
| **lectura no lineal** | un MLP pequeño de capacidad declarada, con su propio control | hay evidencia de 2026 de que la lectura puede **invertir** el ranking entre objetivos de entrenamiento: sin esto, «la pérdida nueva no mejoró el R²» no concluye nada |
| **acuerdo entre semillas** | correlación de las predicciones entre semillas distintas | indicador de **estrategia**, no de exactitud. Dos modelos igual de exactos con estrategias distintas no están haciendo lo mismo |

## 3. LO QUE SE CONSTRUYE, y lo que NO se toca
- **`panel.py`**: módulo nuevo. **Importa** de `ojos_keypoint` —sellado— la escena, las dos
  arquitecturas y `entrenar`. Ni una línea de física ni de entrenamiento copiada.
- **NO se edita `ojos_keypoint.py` ni `ojos_brazo.py`.** Los dos están sellados y **los dos cargan un
  defecto publicado** (la semilla no controla la inicialización de los pesos, CORRECCIÓN-01). Ese
  defecto **se hereda** y el acta lo repetirá.
- **NO se cambia ninguna pérdida.** Este bloque solo mide.

## 4. LA LÍNEA BASE TONTA (Reglas 11 y 12)
**La verdad permutada por trayectoria.** Es el rival trivial de verdad: tiene la misma distribución
marginal y **cero información** sobre qué trayectoria es cuál. Lo que la sonda saque contra ella es
exactamente lo que saca por capacidad, no por contenido del latente.

## 5. LA POTENCIA, calculada ANTES (error nº26)
`P(X ≥ k | n, p=0.5)`: con n=5 y k=4 el azar pasa el **18.8%** de las veces — fue lo que anuló el
prerregistro 60. Con **n=15 y k=12** el azar pasa el **1.76%**.

**Se congelan 15 semillas y 12 de 15.** Semillas **nuevas**: 373, 379, 383, 389, 397, 401, 409, 419,
421, 431, 433, 439, 443, 449, 457. Ninguna quemada en el banco (101, 103, 211, 223, 251, 263) ni
usada en los prerregistros 56, 57 ni 64.

## 6. LOS CRITERIOS CONGELADOS

| | criterio | pide |
|---|---|---|
| **A** | **el control funciona** | sobre un latente de **ruido puro**, la selectividad es **≤ 0** en las 15 semillas. Si sale positiva, el instrumento la inventa y **se descarta entero** |
| **B** | **el control no mata lo que sí hay** | sobre un latente que **ES la verdad más ruido**, la selectividad es **alta** en las 15. Si no, el control borra señal real |
| **C** | **distingue memorizar de leer** | un latente que ajusta la verdad permutada tan bien como la verdad obtiene selectividad ≈ 0 |
| **D** | **la ventaja del cuello de botella sobrevive** | la selectividad del keypoint supera a la del píxel en **12 de 15 o más** (el azar: 1.76%) |
| **E** | **la lectura no lineal se reporta** | se publican las dos lecturas, lineal y no lineal, con su capacidad declarada. **Ninguna de las dos decide sola** |

## 7. LO QUE SE ESPERA, y qué se dirá EN CADA CASO
**Espero que D apruebe**, porque la diferencia publicada en el INFORME-67 es grande. **Y esa
expectativa es precisamente lo que hace que este criterio valga**: si falla, falla contra mí.

- **Si no falla D**, se escribe que la ventaja del cuello de botella **es del cuello de botella**, y
  queda medida con un control que antes no teníamos.
- **Si falla D**, se escribe que **nuestra ventaja publicada era de la sonda**, y el INFORME-67 pasa
  a necesitar una corrección en `registros/` — no se reescribe.
- **Si falla A**, se descarta el panel entero: un instrumento que inventa selectividad no puede
  juzgar ningún latente.
- **Si falla B**, el control es demasiado agresivo y borra señal real; se dice y se para.

## 8. REGLA 31 — sobre MI PROCEDIMIENTO, los dos lados
- **`SUJETO` declarado: los latentes.** Por eso la Regla 31 **no los toca**: trabaja con latentes
  **hechos a mano** — ruido puro, la verdad exacta, la verdad más ruido, y un latente memorizador.
- **Control positivo:** sobre el latente que es la verdad, la selectividad es alta.
- **Señuelo:** sobre ruido puro, no encuentra selectividad.
- **Relación metamórfica con MECANISMO:** más **ruido de medida** sobre el latente ⟹ **menos
  selectividad**, porque el ruido degrada el mapa lineal a la verdad mientras el mapa a la verdad
  permutada ya está en cero: la diferencia solo puede encogerse. **Base 0.01 y NO 0.0** —
  multiplicar cero por diez sigue siendo cero, y ese descuido ya tumbó cuatro relaciones.
- **Ningún conteo del repositorio dentro de las autopruebas**, que caducaría.

## 9. CUÁNDO SE ABANDONA (Regla 13, con número)
- **Si falla A** —selectividad positiva sobre ruido puro— **se abandona el panel entero.**
- **Si falla B** —selectividad baja sobre la verdad exacta más ruido— se abandona: el control borra
  señal real y no sirve como instrumento.
- **El criterio D no se mueve pase lo que pase.**

## 10. LO QUE **NO** SE AFIRMA
- **Nada del universo.**
- **NO se afirma que la selectividad mida «entender física».** Mide que el latente contiene
  información sobre la verdad **más allá de lo que la capacidad de la sonda explica**. Son cosas
  distintas, y la segunda es lo único que se puede medir.
- **NO se retira el INFORME-67.** Midió R² y ese dato es cierto bajo esa definición.
- **NO se corrige el defecto de semilla de los dos codificadores.** Se hereda, se declara, y
  cualquier conclusión lo arrastra.
- **El acuerdo entre semillas se publica como indicador, sin poder de veto.**

---

## ENMIENDA 1 — el control por permutación es VACUO con juicio fuera de muestra
**Firmada el 10-dic-2026, con cero datos de estudio y sí datos de la Regla 31. Los pongo aquí porque
ocultarlos sería lo mismo que no haberlos mirado.**

**Lo que la Regla 31 midió antes de correr nada:** sobre el latente que ES la verdad, el R² contra la
verdad permutada salió **−0.024**; sobre ruido puro, **−0.012**.

> **El control por permutación da cero siempre, porque la sonda se juzga FUERA DE MUESTRA.** Un
> objetivo barajado no tiene estructura temporal que predecir en el tramo no visto. Luego
> `selectividad = R² − 0 = R²`, y el control no controla nada: **sería el R² crudo con otro nombre**,
> que es exactamente lo que este módulo existe para dejar de usar solo.

**Y el caso del memorizador salió al revés de lo previsto:** con tantas columnas como filas de
ajuste, la sonda interpola el tramo de ajuste y **se desploma fuera de muestra** — R² de −285 contra
la verdad y −576 contra la permutada, dando una «selectividad» de **+291**. El juicio fuera de
muestra ya derrota la memorización pura; mi caso de prueba medía otra cosa.

### De dónde viene el error, y va al catálogo
**Importé el control de un trabajo cuyo montaje de evaluación es distinto del nuestro.** La
selectividad de Hewitt & Liang (2019) muerde porque su tarea de control tiene **etiquetas aleatorias
consistentes por tipo de palabra**: la sonda puede memorizar el mapa y generalizar a nuevas
apariciones del mismo tipo. **En una trayectoria continua no hay tipos que repetir**, así que ese
mecanismo no existe aquí. Es pariente del error nº8 —copiar el nulo de otro instrumento sin
comprobar que aplica— y entra como **error nº28**.

### Los dos cambios, y el nuevo control es MÁS DURO
**1. El control pasa a ser la verdad de OTRA trayectoria, temporalmente coherente.** Mismo largo,
otra semilla. Así el objetivo de control tiene **la misma suavidad temporal** que el real, y una
sonda que explote «el latente es suave y el objetivo es suave» **sí puntúa contra él**. Una sonda que
lea contenido real no puede predecir otra trayectoria.

> **Esto baja la selectividad de todo**, incluida la del codificador que esperamos que gane. Es un
> criterio **más exigente**, no más cómodo: el número que vi en el banco **no interviene en él**.

La permutación **se sigue publicando** como número secundario, sin poder de veto, para que quede
constancia de que es vacua.

**2. El R² se recorta en cero antes de restar.** Un R² negativo significa «peor que predecir la
media», es decir **ninguna información**, no información negativa. Sin recortar, un latente que
sobreajusta produce una selectividad enorme y sin sentido — los +291 de arriba. Con recorte, el
memorizador da **cero**, que es lo correcto.

**3. El factor de la relación metamórfica pasa de 10 a 100, derivado de la amplitud.** Con factor
10 el ruido seguía en el 10% de la amplitud de la trayectoria y la lectura solo se movía un 2%: la
puerta lo rechazó, con razón. **La amplitud es 1 por construcción** (coseno y seno), así que llevar
el ruido del 1% al 100% de la amplitud es el punto donde el mapa **tiene** que degradarse. **No se
elige a ojo —ése es el error nº23— se deriva de una magnitud conocida a priori.**

### Lo que esto cambia en los criterios
- **A** (ruido puro, selectividad ≤ 0.05) y **B** (la verdad, selectividad alta) **no cambian**.
- **C** pasa a leerse sobre el memorizador **con recorte**: su selectividad debe ser ≈ 0.
- **D** no cambia: sigue siendo **12 de 15**, y ahora sobre una medida más dura.

## 11. FIRMA
Avanza por **quórum adversarial**: el criterio **A** puede descartar el instrumento entero, el **D**
**puede desmontar un resultado que ya publicamos**, y lo escribí esperando que apruebe — que es lo
que lo hace caro si falla. Revocable con una palabra del director.
