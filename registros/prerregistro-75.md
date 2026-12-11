# PRERREGISTRO 75 — ¿LA PENALIZACIÓN POR DELGADEZ ES DE LA PÉRDIDA O DE LA ZANCADA?

**Firmado el 11 de diciembre de 2026, ANTES de escribir una línea de `codigo/zancada.py`.**
**Bloque 16 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**
**Lo abre el INFORME-82 y lo ordena el director: va ANTES de cualquier otro bloque pendiente, y
antes de llamar publicable al bloque 5.**

---

## 1. LA PREGUNTA, Y POR QUÉ ACOTA LO PUBLICABLE

El bloque 5 midió una curva limpia: el codificador de píxeles recupera **0.2535** con un brazo de un
píxel y **0.7649** con uno de ocho, con **Spearman 1.0** sobre los seis puntos. La lectura publicable
sería *«la pérdida por píxel subpondera objetos delgados»*.

**Pero las dos arquitecturas reducen el lado a la cuarta parte con dos convoluciones de zancada 2**,
así que **un brazo de un píxel puede caer entre muestras**. Si el problema fuera del **muestreo** y
no de la **pérdida**, la afirmación honesta sería mucho más estrecha: *«esta arquitectura no ve
objetos delgados»*, que no es un hallazgo sobre la pérdida por píxel y no da para un paper.

**Esto decide qué puede prometer el PAPER 2, y por eso va antes.**

---

## 2. EL MONTAJE

- **La escena es la del bloque 5**, importada de `grosor.py`, que está **SELLADO y no se edita**: su
  `escena(semilla, grosor, lado)`, con el grosor conseguido dilatando la máscara que dibuja la
  `_linea` de `ojos_brazo`. **Al grosor 1 es idéntica píxel a píxel a la del prerregistro 57.**
- **Lo único que cambia es la ZANCADA de las dos convoluciones del codificador**, y con ella el
  tamaño del mapa de rasgos antes del cuello de botella:
  - **(2, 2)** → mapa de **N/4**. **Es la de hoy**, la del bloque 5.
  - **(2, 1)** → mapa de **N/2**.
  - **(1, 1)** → mapa de **N**. Ninguna submuestra.
  El decodificador se ajusta para devolver el tamaño de la entrada en los tres casos.
- **Dos grosores, los extremos de la curva del bloque 5: 1 y 8.**
- **La pérdida NO se mueve: MSE plano en los tres casos.** Mover la pérdida aquí mezclaría las dos
  explicaciones, que es exactamente lo que el bloque viene a separar.
- **Semillas, cinco frescas:** 997, 1009, 1013, 1019, 1021. La más alta usada antes es 991.
- **Las dos arquitecturas**, `Pixel` y `Keypoint`, reparametrizadas por zancada en el módulo nuevo.
- **R² lineal fuera de muestra**, el de `ojos_keypoint`, importado.

### La línea base tonta, y aquí es la que puede matar el hallazgo
**Bajar la zancada AÑADE PARÁMETROS**: con zancada 1 el mapa es dieciséis veces mayor y la capa
lineal del cuello crece con él. **Así que cualquier mejora podría ser capacidad y no muestreo.**

**El brazo tonto: zancada (2, 2) con el MISMO número de parámetros que (1, 1)**, conseguido
ensanchando los canales y **sin tocar la zancada**. **Si ensanchar solo da la misma mejora, lo que
arregla el caso delgado es la capacidad, no el muestreo, y el hallazgo del bloque 5 queda igual de
acotado.**

---

## 3. LOS CRITERIOS, CONGELADOS

### A — CONTROL POSITIVO: con zancada (2,2) soy el bloque 5
La arquitectura reparametrizada con zancada **(2, 2)** tiene **exactamente el mismo número de
parámetros** que la de `grosor.py`, y **con la misma semilla y la misma escena da el MISMO R²**, con
tolerancia **1e-12**.
**Si no coincide, mi reparametrización cambió algo y toda la comparación no mide nada.** Es el
criterio que puede invalidar el bloque entero.

### B — LA PREGUNTA: ¿se encoge la brecha de grosor al bajar la zancada?
Brecha = R² al grosor 8 **menos** R² al grosor 1, para `Pixel`, promediada sobre las cinco semillas.
**Criterio congelado: la brecha con zancada (1, 1) es al menos 0.10 MENOR que con (2, 2).**
- **Si se encoge 0.10 o más → el muestreo contribuye de forma medible**, y la afirmación del bloque 5
  tiene que llevar *«en esta arquitectura»*.
- **Si no se encoge → la penalización es de la pérdida**, y la afirmación del bloque 5 queda como
  está. **Las dos salidas son publicables y sólo una es mi sospecha.**

### C — LA DIRECCIÓN, en el caso delgado
Al grosor **1**, el R² del `Pixel` **sube** al bajar la zancada: `(1,1) > (2,1) > (2,2)`.
**Es un criterio de dirección y puede salir al revés.** Si saliera al revés —menos submuestreo,
peor recuperación— habría un efecto que no entiendo y habría que entenderlo antes de concluir nada.

### D — LA LÍNEA BASE TONTA: ¿capacidad o muestreo? — **la que puede matar el hallazgo**
Al grosor **1**, el R² del brazo **(2,2) ensanchado al mismo número de parámetros que (1,1)** se
compara con el de **(1,1)**.
**Criterio: (1,1) supera al ensanchado por al menos 0.10.**
**Si el ensanchado iguala o supera a (1,1), lo que arregla el caso delgado es la CAPACIDAD y no el
muestreo**, y este bloque no acota nada del bloque 5 — pero sí añade un aviso nuevo: que la curva de
grosor es sensible a la capacidad, lo cual también habría que escribir.

### E — LAS TRES ZANCADAS SE REPORTAN, salga lo que salga
Se publican los seis números (tres zancadas × dos grosores) para las dos arquitecturas, más el brazo
ensanchado. **Ninguno se omite.**

---

## 4. CUÁNDO SE ABANDONA, CON NÚMERO

**Si el criterio A falla** —la reparametrización con zancada (2,2) no reproduce el bloque 5 con
tolerancia 1e-12— el bloque se para: lo medido sería mi código nuevo y no la zancada.

---

## 5. LO QUE NO SE AFIRMA

- **Nada sobre el universo.** Escenas sintéticas que dibujo yo.
- **No se afirma que la zancada sea la única alternativa a la pérdida.** Hay más —el tamaño del
  núcleo, el relleno, la profundidad— y **aquí sólo se mide la zancada**. Así que un resultado
  negativo en B **no prueba** que la penalización sea de la pérdida: prueba que **no es de la
  zancada**, que es menos.
- **Dos grosores no son una curva.** Se miden los extremos de la curva del bloque 5, no la curva.
- **Cinco semillas son pocas**, y los criterios B, C y D son sobre promedios con esa dispersión.
- **El defecto del error nº16 sigue heredado:** `ojos_keypoint.entrenar` no controla los pesos
  iniciales con su semilla. Aquí se usa el entrenador de `grosor.py`, que **sí** lo controla porque
  recibe una fábrica — y eso queda comprobado en la Regla 31.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 6. FIRMA

Constancia de lectura previa dejada con `python3 disciplina.py --antes zancada` el 11-dic-2026, con
el catálogo en **34 errores**. El módulo pasará `python3 metodo.py --modulo zancada` o no se corre.
**`grosor.py`, `ojos_keypoint.py` y `ojos_brazo.py` no se tocan.**
