# INFORME-84 — ACTA DEL PRERREGISTRO 73: ESTUDIO ABANDONADO por su propia condición de abandono, y el arreglo de un defecto creó el siguiente

**11 de diciembre de 2026. Doce modelos (dos anchuras × seis semillas frescas, 953…991), sonda
lineal, ablación direccional, veinte direcciones de nulo y tres nulos por permutación de 10 000
repeticiones.**
**Bloque 6 de la HOJA-DE-RUTA-01. Peldaño (Regla 9): Fase 1.**

Módulo: `usa.py`. Datos: `resultados/p73-usa/medida.json`. Prerregistro:
`registros/prerregistro-73.md`.

**VEREDICTO, con las palabras del archivo de datos:** `abandono_se_declara: true`,
`A_modelos_decodificables_de_12: 0`, `A_aprueba: false`.

**EL ESTUDIO SE ABANDONA. La condición de abandono estaba escrita antes de correr —«si menos de 10
de 12 modelos decodifican, el estudio se para»— y se cumple en la forma más extrema posible: cero
de doce.** Los criterios B, C, D y E **no se leen**, porque medirían ruido sobre una dirección que
no existe.

---

## 1. LOS NÚMEROS, Y POR QUÉ NO SE LEEN

| | de 12 modelos |
|---|---|
| **A** la sonda decodifica el invariante (R² ≥ 0.9) | **0** ← esto lo para todo |
| **B** ablar la sonda daña más que el azar | 0 |
| **C** decodificable e inerte | 0 |

| correlación | ρ | p por permutación |
|---|---|---|
| **D1** brecha de uso ↔ degradación fuera | **−0.4825174825174825** | 0.9449 |
| **D2** decodificabilidad ↔ degradación fuera | 0.17482517482517482 | 0.2912 |
| **E** error dentro ↔ degradación fuera | 0.1258741258741259 | 0.3515 |

**Ninguna de las tres correlaciones distingue del azar** —el nulo por permutación las alcanza el
0.9449, el 0.2912 y el 0.3515 de las veces— **y eso es exactamente lo que hay que esperar cuando la medida
de partida no mide nada.** El R² de la sonda sale **negativo** en los doce modelos, entre −0.1819 y
−0.1898: la regresión lineal hace **peor que predecir la media**.

---

## 2. POR QUÉ PASÓ, Y ES UN ERROR MÍO DE DISEÑO

**El arreglo de un defecto creó el siguiente, y lo cazó el mismo guardián.**

En la primera versión del módulo, **mi propia ficha de sanidad cerró LA PUERTA** con este mensaje:

> *«el rango de energía de "fuera de distribución" se solapa con el de dentro: entonces no está
> fuera y el criterio D no mide lo que dice»*

Era correcto. `simetria.mundo` sortea las condiciones iniciales en [−1.5, 1.5], así que las cinco
trayectorias tienen energías **muy distintas** — medidas: **0.7551, 0.4938, 2.8449, 1.1835,
1.3093** — y escalar el conjunto entero por 2 dejaba la más floja escalada **por debajo** de la más fuerte sin
escalar: `0.4938 × 4 = 1.9752` contra `2.844894`.

**Mi arreglo fue llevar cada trayectoria a energía uno**, aprovechando que el oscilador sin
amortiguamiento es lineal y su energía es constante a lo largo de la órbita. Eso **sí** hizo los
rangos disjuntos: dentro **1.000000**, fuera **4.000000**.

**Y con eso destruí lo que la sonda tenía que decodificar.** Medido:

*Todas las cifras de este apartado salen de `ENMIENDA_1_diagnostico_del_abandono` en el archivo de
datos, añadida al módulo después de correr para que el diagnóstico sea reproducible desde el
repositorio; LA PUERTA se volvió a correr en el mismo commit, como exige el error nº24.*

| conjunto | mínimo | máximo | desviación | rango relativo |
|---|---|---|---|---|
| dentro de distribución, tras normalizar | 1.0 | 1.0 | **1.6033e-11** | 5.5536e-11 |
| fuera de distribución, tras normalizar | 4.0 | 4.0 | 6.4132e-11 | 5.5536e-11 |
| **sin normalizar** (como estaba antes) | **0.4938** | **2.844894** | **0.81801** | 0.82643 |

**El invariante quedó constante en todo el conjunto de entrenamiento. No había nada que decodificar,
y el R² negativo es lo que sale cuando se ajusta ruido numérico y se juzga fuera de muestra.**

---

## 3. LA TENSIÓN, Y EL ARREGLO EXACTO — que NO se aplica aquí

**Los dos requisitos del diseño están en tensión, y la tensión es cuantificable:**

- Para que **la sonda tenga algo que decodificar**, la energía debe **variar** dentro de
  distribución.
- Para que **el fuera de distribución esté de verdad fuera**, los rangos deben ser **disjuntos**.

Con un factor multiplicativo `f`, el fuera de distribución es disjunto **si y sólo si**:

> **f² · mín(E) > máx(E)**, es decir **f > √(máx(E)/mín(E))**

Y eso está **medido**: las cinco energías son **0.755143, 0.4938, 2.844894, 1.183481, 1.309293**,
luego `razon_maxima_sobre_minima_de_la_energia = 5.76123` y
`factor_minimo_para_que_el_fuera_sea_disjunto = 2.400256`. **Con el factor 2.0 que congelé,
`el_factor_congelado_era_suficiente: false`: era imposible por aritmética, y se podía haber
calculado antes de correr nada.**

**Lo que NO hago:** subir el factor a 3 y volver a correr este estudio. **La condición de abandono
está escrita y se cumple.** Cambiar un parámetro del diseño después de ver el resultado y seguir
llamándolo el mismo estudio es exactamente lo que el prerregistro existe para impedir, y da igual
que el arreglo sea algebraicamente obvio.

**Lo que sí hago:** el arreglo va a un **prerregistro nuevo y un módulo nuevo que importa a este**,
que es la regla de la casa para los módulos sellados. Y el módulo nuevo llevará la desigualdad
**como condición de su ficha de sanidad**, para que no se pueda correr con un factor inválido.
`usa.py` queda sellado tal cual, con su acta de abandono.

---

## 4. LO QUE **NO** SE AFIRMA

- **No se afirma nada sobre la brecha de uso.** La ρ de −0.4825 **no se lee**: es ruido sobre una
  medida vacía, y su nulo por permutación la alcanza 0.9449 de las veces.
- **No se afirma que la decodificabilidad no prediga nada.** La investigación 02 lo reporta; este
  estudio **no lo pone a prueba** porque no llegó a tener decodificabilidad.
- **No se afirma que el predictor no use el invariante.** No se midió. Lo que se midió es que **mi
  montaje no podía medirlo.**
- **No se rescata el INFORME-75.** Aquel se descartó por su nulo y sigue descartado; este bloque
  hacía otra pregunta y tampoco llegó a contestarla.
- **Nodos con experimento físico propio: 0 de 4.**

---

## 5. LO QUE SÍ QUEDA, Y NO ES POCO

1. **La maquinaria funciona y está probada por los dos lados.** La Regla 31 comprueba que ablar la
   dirección cero no cambia nada, que ablar una dirección unitaria sí, que la ablación **deja la
   componente constante** —sobrescribir por la media, no poner a cero— y que **no toca lo
   ortogonal**. El nulo por permutación da ρ > 0.99 con p < 0.02 sobre una relación perfecta y
   ρ = 0 con p > 0.5 sobre ninguna. **Todo eso se reutiliza tal cual.**
2. **La desigualdad `f² · mín(E) > máx(E)` es el aporte real de este fallo**, y es general: vale
   para cualquier estudio que construya un «fuera de distribución» escalando un sistema lineal.
   **Nadie la había escrito en este proyecto.**
3. **Un error de método nuevo para el catálogo:** *arreglar un defecto del montaje destruyendo la
   variación que la medida necesitaba*. El guardián cazó el primer defecto y **no podía cazar el
   segundo**, porque la ficha comprobaba que los rangos fueran disjuntos **y no** que la señal
   tuviera varianza.

---

## 6. LA PREGUNTA QUE ABRE (Regla 18)

> **¿Cuántas de nuestras fichas de sanidad comprueban que la cantidad medida TENGA VARIANZA?** Esta
> no lo hacía, y por eso dejó pasar un conjunto de entrenamiento donde el objetivo era constante con
> desviación 1.6033e-11. Es el mismo agujero que el error nº28 —«aprueba sobre vacío»— pero una vuelta
> más adentro: **no es una lista vacía, es una lista llena de valores idénticos**, que para una
> regresión es lo mismo. `disciplina.py` caza la lista vacía y **no** caza la varianza nula.
> **No he revisado las otras fichas del proyecto**, y hasta hacerlo no sé cuántas medidas se han
> publicado contra un objetivo sin variación.

---

## 7. LO QUE LE TOCA AL DIRECTOR

1. **El bloque 6 queda ABANDONADO y vuelve a la cola con prerregistro nuevo.** No he subido el
   factor para salvarlo.
2. **Esto es la segunda vez en dos días que un arreglo mío crea el defecto siguiente** (la otra: la
   enmienda del testigo en el bloque 11). Si usted quiere que cada arreglo de montaje pase por una
   comprobación extra antes de correr, es una regla nueva y **cambiar las reglas es suyo**.
