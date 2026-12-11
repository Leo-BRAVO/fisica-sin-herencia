# CORRECCIÓN 04 — EL CONTROL PODÍA PREDECIR LA VERDAD, Y LA FICHA PASABA POR LA SEMILLA QUE LE TOCABA

**11 de diciembre de 2026.** Encargo del director: rehacer la auditoría del 10-dic que se perdió
—su push fue rechazado y el commit `2993486` nunca llegó a GitHub— y **reproducir su hallazgo con
datos antes de escribir nada**.

**Herramienta:** `codigo/auditoria_panel.py`. **Datos:** `resultados/auditoria-04/medida.json`.
**`codigo/panel.py` está SELLADO y no se edita:** su defecto queda **contado como deuda**, y el
arreglo, si el director lo quiere, va en un módulo nuevo con su prerregistro.

---

## 1. QUÉ SE REPRODUCE, QUÉ NO, Y EN QUÉ DIRECCIÓN

### SE REPRODUCE: el defecto existe y es real
`panel.objetivo_de_otra_trayectoria` sortea las frecuencias del control con
`rng.uniform(0.7, 1.4)`, y **la escena de `ojos_keypoint` se mueve a 0.9**
(`cx = N/2 + 8·cos(0.9·t)`). El rango **contiene** la frecuencia de la escena:
`la_escena_cae_dentro_del_rango: true`. **Nada impide que el «control» sea casi la misma trayectoria
que la verdad.**

Con **la verdad exacta como latente** —que es el control positivo del propio instrumento, donde la
selectividad debería ser ~1 y el control ~0— el control puntúa por encima de cero en **4 de las 15
semillas**, y son **397, 401, 409 y 431**. **El mismo número que la auditoría perdida describía.**

| semilla | frecuencias sorteadas | distancia mínima a 0.9 | selectividad | R² de control |
|---|---|---|---|---|
| **431** | [0.9783, 1.1] | 0.0783 | **0.4804853508809416** | **0.5193159331189896** |
| 409 | [1.3724, 0.9696] | 0.0696 | 0.6722194595560055 | 0.3275818244439257 |
| 397 | [1.3804, 1.0072] | 0.1072 | 0.6863254729252534 | 0.3134758110746778 |
| 401 | [0.9671, 0.8531] | 0.0469 | 0.8658973842031162 | 0.1339038997968149 |

**La auditoría reproduce el sorteo del módulo sellado exactamente** —
`reproduzco_el_sorteo_del_modulo_sellado: true`, comprobado reconstruyendo la trayectoria de control
y comparándola con la que `panel.py` devuelve—. Sin eso, todo lo de arriba hablaría de otro sorteo.

### NO SE REPRODUCE: la semilla ni las cifras
La auditoría perdida atribuía a la semilla **449** un R² de control de **0.9531** y una selectividad
de **0.0469**. **Medido, la 449 es una de las limpias:** control **0.0000000000000000**, selectividad
**0.9998012839999312**. Y sus frecuencias, **[1.3771, 1.3373]**, están a **0.4373** de la escena —
**las más lejanas de las quince**.

**El 0.0469 existe, pero es otra cosa:** es `|0.8531 − 0.9|`, **la distancia de la frecuencia de la
semilla 401**. Y **0.9531 = 1 − 0.0469**. Las dos cifras son complementarias y salen de ese hueco de
frecuencia, adjudicadas a la semilla equivocada. **No sé qué hizo la corrida perdida y no lo voy a
suponer; digo lo que mide la que acabo de correr.**

### Y LA DIRECCIÓN SE INVIERTE: el defecto NO explica lo publicado
`spearman_distancia_contra_control_publicado = -0.1488351394468968`.

Si el defecto explicara el control del estudio publicado, esa correlación sería **negativa y
grande**: menos distancia a 0.9, más control. Es negativa pero **débil**, y el caso dominante va al
revés — la semilla **449**, cuyo control publicado fue **0.7931**, el mayor de los quince, tiene la
frecuencia **más lejana** de todas. Las semillas con las frecuencias **más cercanas** (421 a 0.0238,
379 a 0.0211) tienen controles publicados de **0.0** y **0.011**.

---

## 2. LA CORRECCIÓN AL INFORME-76, Y VA AL CONTRARIO DE LO ESPERADO

**El acta del INFORME-76 dice que en la semilla 449 el R² crudo (0.8233) exagera 27 veces sobre el
número honesto (0.0303).**

**Esa lectura NO se corrige por este defecto: se sostiene.** La semilla 449 no está contaminada por
la cercanía de frecuencia — es la más lejana de las quince —, así que lo que allí ocurrió es lo que
el acta ya decía: **el latente es suave y el objetivo también, y la sonda explotaba eso.** La
corrección que esta auditoría trae no es a esa cifra.

**Lo que sí hay que corregir, y es un defecto más grave que el buscado:**

> ### LA FICHA DE SANIDAD DE `panel.py` PASA POR LA SEMILLA QUE LE TOCA
> `panel._metodo_sanidad` exige que **la selectividad del latente que ES la verdad supere 0.5**, y
> la corre con **`semilla=3`**, que da **0.9998012839999312**. **Con la semilla 431 daría
> 0.4804853508809416 y la ficha REPROBARÍA**, declarando —con razón— que *«el control está borrando
> señal real»*.
>
> **El control positivo del instrumento depende de un sorteo, y nada lo cazaba.** LA PUERTA aprobó
> `panel.py` porque la ficha se ejecuta con una sola semilla, y esa semilla es favorable.

**Esto afecta a la confianza en el instrumento, no a una cifra concreta del acta.** Y es la razón
por la que el acta del INFORME-76 **no se reescribe**: lo publicado allí sigue siendo lo que se
midió. Lo que cambia es **cuánto podemos apoyarnos en él**, y eso se escribe aquí.

---

## 3. EL CRITERIO B DEL PRERREGISTRO 65 NO TENÍA NÚMERO — aquí está

El criterio B decía que la selectividad del latente verdadero saldría **«alta»**, sin número. **Un
criterio sin número no puede reprobar.** Medido sobre las quince semillas, con la verdad exacta como
latente:

| | valor |
|---|---|
| mínimo | **0.4804853508809416** (semilla 431) |
| mediana | **0.9998012839999312** |
| máximo | **0.9998012839999312** |
| semillas por debajo del piso de la ficha (0.5) | **1 de 15** — la 431 |

**Mi recomendación, y la decisión es del director:** **tratar el criterio B como REPROBADO**, no por
el valor —la mediana es 0.9998 y eso es alto por cualquier lectura— sino **porque no tenía número**.
Un criterio que se evalúa después de ver los datos no es un criterio, y el proyecto entero está
construido sobre no dejarme hacer eso. Si se acepta como aprobado, hay que escribir **qué número
habría contado como fallo**, y escribirlo ahora es escribirlo tarde.

**Queda en el §5 de la HOJA-DE-RUTA-01 como decisión suya.**

---

## 4. EL ERROR DE MÉTODO, Y UNA COLISIÓN DE NUMERACIÓN QUE HAY QUE DECIR

**El director llamó a este hallazgo «error de método nº33». No puede llevar ese número:** mientras
la auditoría estaba perdida, el INFORME-84 añadió al catálogo el error **nº33**
(*«arreglar un defecto del montaje destruyendo la variación que la medida necesitaba»*), con su
detector y su daño de meta-auditoría. **Este entra como nº34.** Lo digo en vez de renumerar en
silencio o sobrescribir el 33, porque el catálogo es la memoria del proyecto y una renumeración
callada la rompe.

**Error nº34 — «control cuyo rango contiene lo que debe excluir»**, mecanizado en
`codigo/disciplina.py` con `d_control_que_puede_predecir_la_verdad`, y con un **daño nº24** en
`guardianes_de_guardianes.py` que crea el estado malo —estrechar el rango del control hasta
excluir la escena, es decir **apagar el defecto**, para comprobar que el detector lo nota.

**Y `panel.py` entra en `CON_DEFECTO_PUBLICADO`**, la lista de módulos con un defecto conocido,
publicado y no reparable sin matar su sello. **No es un perdón: es contabilidad.** Si esa lista crece
sin que nadie escriba los módulos nuevos, se ve.

---

## 5. LO QUE **NO** SE AFIRMA

- **No se afirma que el estudio del prerregistro 65 sea inválido.** Sus cinco criterios se midieron y
  cuatro tenían número. Lo que se afirma es que **su ficha pasa por una semilla favorable** y que
  **su criterio B no tenía número**.
- **No se afirma que el defecto haya alterado ninguna cifra publicada.** La correlación es
  **−0.1488351394468968** y el caso dominante va al revés.
- **No se afirma qué hizo la corrida perdida.** No está, y no voy a reconstruir su intención a
  partir de dos números transpuestos.
- **No se reescribe ninguna acta.** El INFORME-76 dice lo que midió; esta corrección dice lo que no
  sabíamos entonces.
- **Nodos con experimento físico propio: 0 de 4.**
