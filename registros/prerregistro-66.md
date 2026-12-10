# Prerregistro 66 — EL NÚMERO DE CONDICIÓN COMO DETECTOR DE SIMETRÍA OCULTA — 10 de diciembre de 2026
**Bloque 2 de la HOJA-DE-RUTA-01. Autorizado por el director. Peldaño (Regla 9): Fase 1.**
**Estado: FIRMADO después de la lectura previa del catálogo y antes de escribir `simetria.py`.**

---

## 0. LO QUE ESTÁBAMOS HACIENDO MAL
`sindy4.py` aborta cuando el número de condición de la matriz de la librería supera
**`TOPE_CONDICION = 1e6`**. Y lo justificamos bien: con float64 hay 16 cifras significativas y por
encima de 1e6 quedan menos de diez buenas. **El guardián es correcto; lo que estaba mal era qué
hacíamos con él.**

El INFORME-69 midió κ = **7.3e14** en un sistema con cantidad conservada, frente a **56.1** en uno
sin ella, y lo escribimos como *«la existencia de un invariante es lo que CIEGA al buscador de
ecuaciones»*. **Esa frase describe como ceguera un hallazgo que no recogimos.**

## 1. LA CADENA, y cada eslabón es demostrable o medible
> **κ explota** cuando las columnas del diccionario son casi dependientes sobre los datos, es decir
> cuando existe un vector `c` tal que `Σ cⱼ·θⱼ(x(t))` **se queda casi constante** a lo largo de las
> trayectorias. **Y eso es la definición de una cantidad conservada representable en el diccionario.**
>
> Por el **teorema de Noether**, una simetría continua **produce** una cantidad conservada. Luego:
>
> **simetría ⟹ conservación ⟹ colinealidad en la librería ⟹ número de condición grande.**

El enunciado que esto permite, y que es lo único con forma de teorema que hay aquí:

> **La dimensión del núcleo de Θ̃ —la librería centrada por trayectoria— cuenta las cantidades
> conservadas independientes representables en el diccionario.**

**Y hay que ser preciso sobre qué clase de cosa es:** el eslabón «conservación ⟹ núcleo» es
inmediato una vez enunciado. **No es un teorema nuevo de las matemáticas: es un teorema que nadie
enunció porque nadie conectó dos literaturas** — la de descubrimiento de ecuaciones y la de leyes de
conservación. Un preprint de 2026 dice que la conexión con Noether «no se ha hecho».

## 2. LA PREGUNTA
> ¿Se puede **recuperar** la cantidad conservada de la dirección casi-nula que hoy nos hace abortar,
> **demostrar causalmente** que la simetría es lo que la produce, y **distinguirla** de una variedad
> atractora, que da el mismo síntoma por otra razón?

## 3. EL PELIGRO QUE ESTE ESTUDIO EXISTE PARA NO PISAR
**κ alto no implica cantidad conservada.** Puede venir de una **variedad atractora**: un sistema
rígido donde una variable rápida colapsa sobre una lenta también produce una relación algebraica y
también arruina el condicionamiento. La literatura de variedades lentas lo documenta.

**Las dos se separan con un número, y es la pieza que nadie ha conectado:**
- una **cantidad conservada** vale **distinto en trayectorias distintas** (cada condición inicial
  tiene su energía);
- una **variedad atractora** vale **lo mismo en todas** (todas caen a la misma relación).

Luego **ρ = (variación de la media entre trayectorias) / (fluctuación típica dentro de una
trayectoria)** las clasifica. Es el filtro de diversidad de un trabajo de marzo de 2026, aplicado a
una pregunta para la que no se escribió.

## 4. LOS CUATRO MUNDOS
Todos de dos variables, con el diccionario `x, v, x², xv, v²` **sin el término constante** —con un
`1` dentro, la respuesta trivial sería representable y ganaría siempre; es la misma decisión que
tomó `invariantes.py` y por la misma razón—.

| mundo | dinámica | qué tiene |
|---|---|---|
| **oscilador** | `ẋ=v, v̇=−x` | invariante `x²+v²`, **representable** |
| **caída** | `ẋ=v, v̇=−g` | invariante `v²/2+g·x`, **representable** |
| **amortiguado** | `ẋ=v, v̇=−x−γv` con γ>0 | **ninguno**: control negativo |
| **variedad** | `ẋ=v, v̇=−(x+v)/ε` con ε pequeño | relación `x+v≈0` **igual en todas las trayectorias**: el señuelo que hay que clasificar, no celebrar |

## 5. LA LÍNEA BASE TONTA (Reglas 11 y 12)
**Los dos mundos amortiguados.** Si el procedimiento declara un invariante donde no hay ninguno,
no mide nada. Es el rival trivial correcto: **no un número que yo invente, sino un mundo donde la
respuesta verdadera es «no hay».**

## 6. LA POTENCIA, calculada ANTES (error nº26)
Los criterios se exigen **en 5 de 5 semillas** por mundo. `P(X ≥ 5 | 5, p=0.5) = 0.031`, por debajo
del techo de 0.05. **Un «4 de 5» daría 0.188 y no valdría** — es lo que anuló el prerregistro 60.
Semillas **nuevas**: 461, 463, 467, 479, 487.

## 7. LOS CRITERIOS CONGELADOS

| | criterio | pide |
|---|---|---|
| **A** | **se recupera el invariante** | en el oscilador y en la caída, el vector singular de menor valor, dispersado, tiene **similitud coseno ≥ 0.95** con el invariante conocido, en **5 de 5** semillas |
| **B** | **la simetría es la causa** | **romper la simetría BAJA κ**: al subir el amortiguamiento, el número de condición cae. Es la relación metamórfica, y **su mecanismo es un teorema, no mi intuición** |
| **C** | **los controles negativos salen vacíos** | en los dos mundos amortiguados, **cero** invariantes pasan la puerta de constancia fuera de muestra, en **5 de 5** semillas. Si aparece uno, **se descarta el estudio entero** |
| **D** | **se distingue invariante de variedad** | los dos conservativos dan **ρ ≥ 10**; el mundo de variedad da **ρ < 10** y se clasifica como variedad, **no** como invariante |
| **E** | **no se toca `sindy4`** | está sellado. Este módulo lo **importa** y le añade una segunda salida; no edita una línea |

## 8. LO QUE SE ESPERA, y qué se dirá EN CADA CASO
**Espero que A, B y C aprueben y D sea el que sufra**, porque separar invariante de variedad con un
solo cociente es lo más frágil del diseño.

- **Si falla C**, se descarta todo: un procedimiento que inventa invariantes no puede decir nada.
- **Si falla A**, la dirección casi-nula **no es** el invariante, y la cadena del punto 1 está mal en
  su eslabón medible: se escribe y se abandona.
- **Si falla B**, la simetría **no es** la causa de κ, y entonces κ detecta otra cosa; se dice.
- **Si falla D**, se escribe que **κ detecta la constricción pero no la clasifica**, y que nuestro
  guardián seguiría sin saber si lo que encontró es una ley o un artefacto del sistema.

## 9. REGLA 31 — sobre MI PROCEDIMIENTO, los dos lados
- **`SUJETO` declarado: el motor simbólico.** Por eso la Regla 31 **no lo llama**: trabaja con
  matrices y trayectorias **hechas a mano**.
- **Control positivo:** sobre una matriz construida a mano con una dependencia lineal exacta
  plantada, el procedimiento **recupera el vector plantado**.
- **Señuelo:** sobre una matriz de ruido puro, **no declara** ningún invariante.
- **Relación metamórfica con MECANISMO:** **más amortiguamiento ⟹ menos κ**, porque el
  amortiguamiento rompe la conservación de la energía y con ella la dependencia casi exacta entre
  columnas. **El mecanismo es el teorema de Noether**, no una intuición. **Base γ = 0.05 y NO 0.0**
  —multiplicar cero por diez sigue siendo cero—, y el **factor 10 sale de una magnitud del
  problema**: el amortiguamiento crítico de este oscilador es **γ = 2** (ω = 1), así que llevar γ de
  0.05 a 0.5 es pasar del 2.5% al 25% del crítico — un cambio de régimen, no un número elegido a ojo.
- **Ningún conteo del repositorio dentro de las autopruebas.**

## 10. CUÁNDO SE ABANDONA (Regla 13, con número)
- **Si falla C** —un solo invariante declarado en un mundo amortiguado— **se abandona el estudio
  entero**, sin excepción.
- **Si falla el control positivo de la Regla 31**, se abandona el instrumento: un procedimiento que
  no recupera una dependencia plantada no puede opinar sobre una real.
- **Los criterios no se mueven pase lo que pase.**

## 11. LO QUE **NO** SE AFIRMA
- **Nada del universo.** Los cuatro mundos son simuladores **que escribí yo**, y las leyes de dentro
  son las que puse. **Esto no descubre física: mide si un procedimiento recupera lo que hay.**
- **NO se afirma que la cantidad hallada «sea la energía».** Es una combinación que se queda quieta,
  sin nombre y sin unidades. Ponerle nombre es lo que la Regla 27 prohíbe.
- **NO se afirma un teorema nuevo.** El eslabón «conservación ⟹ núcleo» es inmediato; lo que se
  afirma es que **nadie lo había conectado con el número de condición ni con Noether**, y que la
  práctica actual **aborta sobre la señal que lleva la información**.
- **NO se cambia `TOPE_CONDICION` en `sindy4`.** El guardián se queda donde está: lo que se añade es
  **qué hacer cuando salta**.
- **NO se retira el INFORME-69.** Midió κ = 7.3e14 y ese dato es cierto. Lo que necesita corrección
  es la palabra «ceguera», y la corrección irá en `registros/`.

---

## ENMIENDA 1 — tres cosas que la Regla 31 tumbó antes de correr el estudio
**Firmada el 10-dic-2026, con cero datos de estudio y sí datos de banco y de autoprueba. Los pongo
aquí porque ocultarlos sería lo mismo que no haberlos mirado.**

**1. El centrado destruía el criterio D, y es un conflicto de diseño real.** La búsqueda de la
dirección nula **necesita** la librería centrada por trayectoria: es lo que convierte «casi
constante» en «casi nulo». Pero el filtro de diversidad **necesita lo contrario**: el valor de un
invariante vive en **la media de cada trayectoria**, y centrar la pone a cero en todas.

> Medido: con la librería centrada, el filtro daba **ρ = 3.95** a un invariante (debía ser alto) y
> **ρ = ∞** a una variedad atractora (debía ser bajo). **Los dos al revés.**

**Son dos objetos distintos para dos preguntas distintas.** Ahora hay `libreria()` centrada para el
núcleo y `libreria_cruda()` sin centrar para la diversidad. Con eso: **ρ = 60.6** al invariante y
**ρ = 0.023** a la variedad.

**2. Mis dos casos hechos a mano eran degenerados.** Sin ruido de medida, el invariante da
fluctuación interna **exactamente cero** (ρ infinito) y la variedad da media **exactamente cero**.
Un caso de prueba degenerado no prueba nada. Ahora llevan ruido de medida 0.01, y la variedad se
construye como lo que es: **la relación vale lo mismo —cero— en todas las trayectorias, y lo que se
mueve es ruido, no la amplitud inicial.**

**3. La relación metamórfica pasa de base 0.05 factor 10 a base 0.0005 factor 20, y el banco dice
por qué.** Con base 0.05 la relación salía **al revés**: κ subía de 2.30 a 4.61. Y el motivo es que
γ = 0.05 **ya está al otro lado de la transición**. Medido:

| γ | γ·T | κ |
|---|---|---|
| **0** (simetría exacta) | 0 | **4.9e10** |
| 0.0005 | 0.02 | **137** |
| 0.0025 | 0.10 | 28 |
| 0.01 | 0.40 | 7.5 |
| 0.05 | 2.0 | 2.3 |

> **Con la simetría exacta κ es 1e10. Rompiéndola lo justo para que la energía decaiga un 2% en la
> ventana, κ cae ocho órdenes de magnitud.** κ no es un indicador gradual de simetría: es un
> detector **de conservación exacta**, exquisitamente sensible a su ruptura. Eso es más fuerte que
> lo que el prerregistro anticipaba, y también más estrecho.

**El factor nuevo sale de una magnitud del problema, no de probar valores:** la escala de la
transición es **γ = 1/T** con T = 40 unidades de tiempo observadas, o sea **γ = 0.025**. Llevar γ de
0.0005 a 0.01 es pasar del **2% al 40% de esa escala**. Mi derivación anterior —el amortiguamiento
crítico, γ = 2— era la escala equivocada: **la ventana de observación manda sobre la física del
oscilador.**

## 12. FIRMA
Avanza por **quórum adversarial**: el criterio **C** puede descartar el estudio entero, el **A**
puede tumbar el eslabón medible de la cadena, el **B** puede decir que la simetría no es la causa, y
declaro de antemano que **espero que el D sufra**. Revocable con una palabra del director.
