# INFORME-76 — ACTA DEL PRERREGISTRO 65: la ventaja del cuello de botella sobrevive al control, y en una semilla el R² crudo exageraba 27 veces
**10 de diciembre de 2026. 15 semillas nuevas, los dos codificadores entrenados sobre la misma
escena, con la pérdida de píxel publicada y sin cambiar una línea de entrenamiento.**
**Datos crudos:** `resultados/p65-panel/medida.json`. Módulo: `codigo/panel.py` (puerta 8/8).
**VEREDICTO, con las palabras del archivo de datos:** *LA VENTAJA DEL CUELLO DE BOTELLA SOBREVIVE AL
CONTROL — el keypoint tiene más selectividad que el píxel en 13 de 15 semillas, con un criterio que
el azar pasa el 1.8% de las veces.*

---

## 1. LOS NÚMEROS

| | keypoint | píxel |
|---|---|---|
| **selectividad mediana** | **+0.8078** | +0.5785 |
| R² crudo mediano | 0.8263 | 0.5881 |
| acuerdo entre semillas *(indicador, sin veto)* | 0.7784 | 0.6141 |

| criterio congelado | pedía | salió | |
|---|---|---|---|
| **A** el control funciona | ruido puro ⇒ selectividad ≤ 0.05 | ✔ | ✔ |
| **B** el control no mata la señal | la verdad ⇒ selectividad alta | ✔ | ✔ |
| **C** distingue memorizar de leer | memorizador ⇒ ≈ 0 | ✔ | ✔ |
| **D** la ventaja sobrevive | ≥ 12 de 15 | **13** | ✔ |
| **E** las dos lecturas se reportan | lineal y no lineal, capacidad declarada | ✔ | ✔ |

## 2. EL HALLAZGO QUE IMPORTA, y no es el veredicto
**Mire la columna del control.** En **5 de las 15 semillas** el control **no es cero**: la sonda podía
predecir **otra trayectoria** con parte del latente. Y en una de ellas el número es demoledor:

| semilla | R² crudo del keypoint | control | **selectividad** |
|---|---|---|---|
| **449** | **0.8233** | **0.7931** | **0.0303** |
| 409 | 0.8470 | 0.2641 | 0.5829 |
| 373 | 0.7827 | 0.3183 | 0.4643 |
| 397 | 0.9236 | 0.1158 | 0.8078 |

> **En la semilla 449, el R² crudo dice 0.8233 y el número honesto es 0.0303: exagera por un factor
> de 27.** Lo que la sonda estaba haciendo ahí no era leer el contenido del latente — era explotar
> que el latente es suave y el objetivo también.

**Si solo hubiéramos tenido el R² crudo, esa semilla habría contado como un éxito.** Y no es un caso
raro: **en un tercio de las semillas el R² crudo exagera lo que el latente sabe.** Ésa es la razón
entera por la que este bloque iba primero, y resultó peor de lo que esperaba — que es lo útil.

## 3. LO QUE EL CONTROL CORRECTO COSTÓ DESCUBRIR
**La Regla 31 tumbó mi primer diseño antes de que corriera un solo dato**, y el error estaba
publicado en la ENMIENDA 1 antes de medir nada:

- **Mi control original —permutar el objetivo— es VACUO con juicio fuera de muestra.** Medido:
  −0.024 sobre el latente que es la verdad, −0.012 sobre ruido puro. Un objetivo barajado **no tiene
  estructura temporal que predecir** en el tramo no visto, así que la selectividad habría sido el R²
  crudo con otro nombre.
- **De dónde venía el error:** importé el control de un trabajo de 2019 cuyo montaje es distinto. Su
  selectividad muerde porque su tarea de control tiene **etiquetas aleatorias consistentes por tipo
  de palabra**, y la sonda puede memorizar el mapa. **En una trayectoria continua no hay tipos que
  repetir.** Es pariente del error nº8 —copiar el nulo de otro instrumento sin comprobar que
  aplica— y entra en el catálogo como **nº28**.
- **El caso del memorizador salió al revés:** con tantas columnas como filas de ajuste, la sonda
  interpola y **se desploma fuera de muestra** — R² de −285, dando una «selectividad» de **+291**. El
  recorte en cero lo arregla: un R² negativo es **ninguna** información, no información negativa.
- **Y el factor de la relación metamórfica lo rechazó la puerta** por ser demasiado pequeño. Pasó de
  10 a 100 **derivado de la amplitud de la trayectoria, que es 1 por construcción**: llevar el ruido
  del 1% al 100% de la amplitud es donde el mapa tiene que degradarse. No se eligió a ojo.

**El control nuevo es MÁS DURO que el que prerregistré.** Baja la selectividad de todo, incluido el
codificador que esperaba que ganara, y aun así ganó.

## 4. LO QUE **NO** SE AFIRMA
- **Nada del universo.**
- **NO se afirma que la selectividad mida «entender física».** Mide que el latente contiene
  información sobre la verdad **más allá de lo que la capacidad de la sonda explica**. La advertencia
  de ECCV 2026 sigue en pie: la exactitud agregada no distingue simular de encontrar una regularidad,
  y **la selectividad tampoco**. Es una capa menos de autoengaño, no la última.
- **Las dos semillas donde el píxel gana (389 y 421) no se esconden.** En la 389 el keypoint saca
  0.1799 contra 0.5550 del píxel. El criterio pedía 12 de 15 y salió 13: **hay dos semillas donde
  nuestro cuello de botella es peor, y están publicadas.**
- **NO se retira el INFORME-67.** Midió R² y ese dato es cierto bajo esa definición. Lo que este acta
  añade es que **esa definición exagera en un tercio de los casos.**
- **El defecto heredado va dentro del archivo de datos:** los dos codificadores llevan publicado que
  **su semilla no controla la inicialización de los pesos** (CORRECCIÓN-01). Están sellados, no se
  tocan, y toda conclusión de aquí lo arrastra.
- **El acuerdo entre semillas se publica como indicador, sin poder de veto.** Que el keypoint saque
  0.7784 contra 0.6141 sugiere estrategias más parecidas entre sus semillas, pero **no hay criterio
  congelado detrás y no se interpreta.**

## 5. LA PREGUNTA QUE ABRE (Regla 18)
> **¿Cuántos de nuestros R² publicados exageran?** Este acta mide que en 5 de 15 semillas el control
> no es cero, y en una exagera 27 veces. **Las decenas de R² que este proyecto ha publicado en 74
> informes no tienen ninguno ese control.** Revisarlos es mecánico — hay que volver a entrenar — y
> **no lo he hecho.**
