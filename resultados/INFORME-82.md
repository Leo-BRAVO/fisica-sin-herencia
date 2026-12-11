# INFORME-82 — ACTA DEL PRERREGISTRO 71: la pérdida por píxel subpondera objetos delgados, y está medido en curva; el arreglo barato REPRUEBA

**11 de diciembre de 2026. Seis grosores × cinco semillas frescas × dos arquitecturas × tres
pérdidas, más dos puntos a 64×64. Semillas 821…839.**
**Bloque 5 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**

Módulo: `grosor.py`. Datos: `resultados/p71-grosor/medida.json`. Prerregistro:
`registros/prerregistro-71.md`.

**VEREDICTO, con las palabras del archivo de datos:** `A_aprueba: true` con
`A_salto_de_pixel_entre_grosor_8_y_1: 0.5114`, `B_aprueba: true` con `B_spearman_de_pixel: 1.0`,
`C_aprueba: true`, `F_aprueba: true` — y **`D_aprueba: false`** con
`D_semillas_en_que_el_movimiento_gana_al_MSE_plano: 3` y **`E_aprueba: false`** con
`E_semillas_en_que_el_movimiento_gana_al_BARAJADO: 3`, donde los dos criterios exigían **5 de 5**.

**LO PUBLICABLE APRUEBA. EL ARREGLO BARATO NO.**

---

## 1. LA CURVA DE GROSOR — el entregable

R² medio de la posición verdadera recuperable linealmente del latente, fuera de muestra, sobre las
cinco semillas. **Lo único que cambia entre filas es el grosor del brazo: al grosor 1 la escena es
idéntica píxel a píxel a la del prerregistro 57**, y la Regla 31 lo comprueba comparando los
arreglos.

| grosor | fracción de píxeles ocupada | `Pixel` (MSE por píxel) | `Keypoint` (softmax espacial) |
|---|---|---|---|
| 1 | 0.01383 | **0.2535** | 0.4392 |
| 2 | 0.03035 | 0.4588 | 0.6957 |
| 3 | 0.04835 | 0.5527 | 0.7934 |
| 4 | 0.06799 | 0.6132 | 0.8330 |
| 6 | 0.11254 | 0.7089 | 0.8471 |
| 8 | 0.16447 | **0.7649** | 0.8490 |

**El salto del `Pixel` entre el grosor 8 y el 1 es 0.5114**, dos veces y media el 0.20 que el
criterio A exigía. **Y el Spearman es 1.0 exacto: la curva es monótona en los seis puntos**, no sube
sólo en los extremos. El criterio B existía precisamente para que «sube» no significara «sube en las
puntas».

> **Esto convierte dos puntos en una curva, y es lo que el bloque existía para hacer.** El dato del
> INFORME-67 —R² de 0.63–0.78 con un disco compacto a 0.18–0.39 con un brazo de un píxel— venía de
> **dos escenas distintas**, así que admitía otra explicación: que el brazo fuera más difícil **por
> articulado** y no por delgado. Aquí la escena es la misma y **lo único que cambia es el grosor.**

---

## 2. EL SOFTMAX ESPACIAL SUFRE MENOS, COMO PREDIJE — y sufre

El criterio C predijo que el cuello de botella de coordenadas sería **menos** sensible al grosor,
porque no paga la reconstrucción de textura. **Aprueba:** el `Pixel` sube **0.5114** del grosor 1 al
8 y el `Keypoint` sube **0.4098**.

**Pero el `Keypoint` también cae mucho en el caso delgado: 0.4392 contra 0.8490.** Así que el cuello
de botella **alivia** el problema y **no lo resuelve**. Eso matiza la lectura que el INFORME-76 dio
por buena: la ventaja del cuello de botella sobrevive al control, sí, pero **la penalización por
delgadez sobrevive al cuello de botella.** Son dos defectos ortogonales y conviene no confundirlos
en ninguna ablación.

---

## 3. EL RIESGO DECLARADO SE SOSTIENE: a 64×64 el efecto es MÁS fuerte

32×32 está por debajo de todo lo publicado, así que el prerregistro exigía **dos** puntos a 64×64
sólo para comprobar el **signo**. `F_aprueba: true`:

| 64×64 | fracción ocupada | `Pixel` | `Keypoint` |
|---|---|---|---|
| grosor 1 | 0.007375 | **0.0815** | 0.5263 |
| grosor 2 | 0.015135 | 0.2809 | 0.6426 |

**A 64×64 el `Pixel` casi no ve el brazo de un píxel: 0.0815, y en una semilla sale negativo
(−0.0207), que es peor que predecir la media.** Doblar el grosor lo lleva a 0.2809. El signo es el
mismo y la magnitud es mayor, lo cual es esperable: al doblar el lado, el mismo brazo de un píxel
ocupa la mitad de la fracción de imagen (0.0074 contra 0.0138).

**Con dos puntos NO se afirma una curva a 64×64. Sólo el signo, que es lo que el criterio pedía.**
Las arquitecturas a 64×64 están reparametrizadas —48 089 parámetros a 32×32, 152 537 a 64×64— y la
ficha de sanidad comprueba como control positivo que **a 32×32 tienen exactamente los mismos
parámetros y la misma forma de latente** que las importadas de `ojos_keypoint`.

---

## 4. EL ARREGLO BARATO REPRUEBA, Y NO MUEVO EL CRITERIO

Ponderar el MSE por `max(|I_t − I_{t−1}|, 0.05)`, normalizado a media 1, al grosor 1:

| semilla | 821 | 823 | 827 | 829 | 839 | media |
|---|---|---|---|---|---|---|
| MSE plano | 0.3523 | 0.1868 | 0.2573 | 0.1946 | 0.2766 | **0.2535** |
| peso de movimiento | 0.2425 | 0.1984 | 0.3863 | 0.3727 | 0.4336 | **0.3267** |
| **peso barajado** (línea base tonta) | 0.1532 | 0.2435 | 0.2666 | 0.1980 | 0.2612 | **0.2245** |

Diferencias por semilla, movimiento menos plano: **−0.1098, +0.0116, +0.1290, +0.1781, +0.1570**.
**Sólo 3 de 5 pasan el umbral de 0.10, y en una semilla el movimiento EMPEORA el resultado en
0.11.** El criterio D exigía **5 de 5**. **Reprueba.**

Movimiento menos barajado: **+0.0893, −0.0451, +0.1197, +0.1747, +0.1724**. **3 de 5. El criterio E
también reprueba.**

**Lo que NO hago, y es la parte importante de este apartado:** no cambio el criterio a una
diferencia de medias para que apruebe. Las medias dicen que el movimiento gana al plano por **0.073**
y al barajado por **0.102**, y que **el barajado es incluso peor que el plano (−0.029)** — es decir,
ponderar por ponderar **no ayuda, estorba**, y el sitio importa. Ese es un indicio real del
mecanismo. **Pero el criterio que firmé antes de correr pedía fiabilidad semilla a semilla, y la
fiabilidad no está.** Reinterpretarlo ahora como un criterio de medias sería mover el criterio
después de ver los datos, que es la única cosa que el director declaró no delegable.

### Y una cuenta de potencia que cambia el plan, no sólo el veredicto
Si la tasa real de éxito por semilla fuera **0.6** —lo que acabamos de observar, 3 de 5—, entonces
**ni con quince semillas se zanjaría**: `P(X ≥ 12 | 15, p=0.6) = 0.0905`, así que un criterio de
«12 de 15» aprobaría sólo el 9% de las veces siendo el efecto real. Para que un conteo lo detecte,
la tasa real tendría que ser **≈0.9** (`P(X ≥ 12 | 15, 0.9) = 0.944`).

**Conclusión operativa:** repetir esto con más semillas **no es el siguiente paso**. El siguiente
paso es **un peso que funcione en todas las semillas, o un criterio de magnitud en vez de conteo** —
y lo segundo hay que **prerregistrarlo antes de volver a mirar estos datos**, no decidirlo ahora.

---

## 5. LO QUE LA PUERTA ME CERRÓ ANTES DE DEJARME CORRER — tres defectos reales

**Esto no es una anécdota: dos de los tres habrían invalidado los criterios D y E sin que nada
chillara.**

1. **La semilla no controlaba los pesos iniciales.** `disciplina.py` detectó que mi entrenador
   recibía el modelo **ya construido** y fijaba la semilla **después**, así que los pesos de arranque
   venían del estado global. Las tres pérdidas se comparan sobre la misma semilla: **si cada brazo
   arrancara de pesos distintos, la comparación habría medido la inicialización y no la pérdida.**
   Arreglado — el entrenador recibe una **fábrica** y siembra **antes** de construir. Es el error
   nº16, publicado como defecto **sin arreglar** en `ojos_keypoint` porque está sellado; aquí sí se
   arregla, en el módulo nuevo, que es lo que esa regla manda.
2. **Mi Spearman no manejaba empates.** `argsort(argsort(...))` reparte rangos **distintos** a
   valores iguales, así que **una serie plana habría salido perfectamente monótona** y el criterio B
   habría aprobado una curva que no sube. Lo cazó mi propia Regla 31. Arreglado con rangos medios.
3. **Mi Regla 31 probaba el objeto de estudio.** Nombraba las dos arquitecturas que este módulo
   existe para medir. Con el sujeto ahí, un defecto suyo bloquea el módulo que mide sus defectos.
   Ahora el entrenador se prueba con un **modelo juguete**, que además aísla mi bucle de cualquier
   propiedad del sujeto.

Y una cuarta, que es un tropiezo conocido: **mi cortafuegos se cazó a sí mismo** porque una
docstring decía *«la controla de verdad»*. Mismo patrón que el error nº31. Arreglado **estrechando
el alcance del detector, no lo que deja pasar**: mira el código con el `_sin_prosa` de
`disciplina.py` en vez de reimplementarlo, y hay dos casos nuevos que comprueban que **sigue
disparando cuando la palabra está en el código**.

---

## 6. LO QUE **NO** SE AFIRMA

- **Nada sobre el universo.** Escenas sintéticas que dibujo yo, con la verdad puesta por mí.
- **No se afirma que ponderar por movimiento sirva.** Dos criterios lo reprueban. Las medias apuntan
  en la dirección buena y **eso no es lo que se firmó**.
- **No se afirma una curva a 64×64.** Hay dos puntos y con dos puntos sólo se habla del signo.
- **No se afirma que el R² lineal mida «entender».** Mide qué se recupera linealmente del latente.
- **Cinco semillas son pocas**, y la cuenta de potencia del §4 dice que para este efecto **quince
  tampoco bastarían** con un criterio de conteo.
- **No se reclama originalidad sobre la pérdida ponderada**: ponderar una reconstrucción por
  movimiento o por saliencia está publicado. **Lo que parece no estar medido es que la pérdida por
  píxel subpondere objetos delgados de forma cuantificable, y eso es lo que la curva mide.**
  Verificar que esa curva no esté ya publicada es del **bloque 10**, y **hasta entonces no se
  reclama nada**.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 7. LA PREGUNTA QUE ABRE (Regla 18)

> **¿Cuánta de la penalización por delgadez es de la PÉRDIDA y cuánta del MUESTREO de la
> convolución?** Las dos arquitecturas reducen el lado a la cuarta parte con dos pasos de zancada 2,
> así que un brazo de un píxel **puede caer entre muestras**: a 64×64 el `Pixel` recupera 0.0815 y
> el `Keypoint` 0.5263, y el `Keypoint` mira el mismo mapa de 16×16. Si el problema fuera sólo de
> la pérdida, cambiar la zancada no debería importar. **No lo he medido**, y mientras no lo mida,
> la afirmación publicable de este acta es *«la pérdida por píxel subpondera objetos delgados en
> esta arquitectura»*, no *«la pérdida por píxel subpondera objetos delgados»*.

---

## 8. LO QUE LE TOCA AL DIRECTOR

1. **El bloque alimenta el PAPER 2 y la curva es su figura principal.** Pero la pregunta abierta del
   §7 acota la afirmación: hasta separar pérdida de muestreo, el título honesto lleva *«en esta
   arquitectura»*. **Eso cambia lo que el paper puede prometer, y es su decisión si se publica
   antes o después de medirlo.**
2. **El arreglo barato reprobó con 3 de 5, y no muevo el criterio.** Si usted considera que una
   diferencia de medias es el criterio correcto, se prerregistra **antes** de volver a mirar estos
   datos, con semillas nuevas. No lo decido yo.
