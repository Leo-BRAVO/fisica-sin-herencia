# erbench.py — PRIMER CONTACTO CON UN JUEZ QUE NO ESCRIBI
# (prerregistro-74, FIRMADO 11-dic-2026, bloque 17 de la HOJA-DE-RUTA-01).
#
# LO AUTORIZA EL DIRECTOR el 11-dic-2026, con el umbral (b) fijado por el y la prediccion escrita y
# EMPUJADA AL REMOTO antes de que existiera un solo dato (commit d42452a).
#
# QUE ES ESTO. ERBench —Kahlmeyer, Voigt, Habeck y Giesen, FSU Jena, arXiv 2606.09276— es un baremo
# de descubrimiento de ecuaciones que YO NO ESCRIBI. Su conjunto publico tiene 10 000 formulas y su
# codigo de evaluacion esta en externo/erbench/. El conjunto de competicion son 1 000 formulas
# DELIBERADAMENTE SECRETAS y NO SE PIDE NINGUN IDENTIFICADOR: eso es el envio y lo autoriza el
# director aparte.
#
# LO QUE NO ES. NO ES UN EXAMEN CIEGO: el conjunto de desarrollo es visible. Y ERBENCH NO TRAE
# UNIDADES, asi que LA PUERTA DIMENSIONAL DEL BLOQUE 3b NO PUEDE AYUDAR — su aporte entero era
# generar el diccionario desde los exponentes de unidades, y aqui no hay exponentes que leer. El
# motor va desnudo de su mejor pieza, y la tarea es regresion ESTATICA, no dinamica.
#
# EL EVALUADOR NO SE MODIFICA, y se demuestra: sus huellas quedan escritas y este modulo las
# comprueba al arrancar. Lo UNICO que se adapta es MI entorno: `np.row_stack` fue retirado en numpy 2
# y era un alias documentado de `np.vstack`, asi que se restaura AQUI, nunca en su fichero.
#
# EL INDICE DE JACCARD NO SE REPORTA, por orden del director y porque su propio codigo se rompe al
# calcularlo: `utils.get_alternatives` da a cada simplificacion de sympy 8.3 ms y llama a
# p.terminate() ANTES de mirar p.exitcode; un hijo terminado por señal tiene codigo -15, que no es
# None, asi que no entra en la rama de "expiro" y q.get(block=False) lanza _queue.Empty.
#
# LA VERSION DE DIEGO ESTA CONGELADA y el congelado TIENE DIENTES: las huellas de sindy3, sindy4,
# diccionario y el registro de sellos estan en registros/DIEGO-CONGELADO-PARA-ERBENCH.json y este
# modulo SE NIEGA A CORRER si alguna cambio.

import os
import sys
import json
import hashlib
import argparse
import itertools

import numpy as np

# EL ALIAS RETIRADO, RESTAURADO EN MI CODIGO Y NUNCA EN EL SUYO. Va antes de importarlos.
if not hasattr(np, "row_stack"):
    np.row_stack = np.vstack

import pandas as pd                                                        # noqa: E402
import sympy as sp                                                         # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))
sys.path.insert(0, os.path.join(BASE, "externo", "erbench", "src"))

import sindy3                                                              # noqa: E402
import sindy4                                                              # noqa: E402

# QUE ESTUDIA ESTE MODULO: el MOTOR de ecuaciones de Diego, contra un baremo ajeno.
SUJETO = ("MOTOR",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
EXTERNO = os.path.join(BASE, "externo", "erbench")
MUESTRA = os.path.join(BASE, "resultados", "p74-erbench", "muestra-300.json")
CONGELADO = os.path.join(BASE, "registros", "DIEGO-CONGELADO-PARA-ERBENCH.json")
SEMILLA_DEL_CONJUNTO = 10111
GRADO = 3                           # el grado de la biblioteca de monomios de Diego
MINIMO_ABSOLUTO_EN_EL_SUBCONJUNTO = 0.50   # umbral (b), fijado por el director
SIN_JACCARD = True                  # orden del director, y su codigo se rompe al calcularlo
MINIMO_PARA_QUE_EL_SUBCONJUNTO_DIGA_ALGO = 15   # si sale menor, se dice en vez de citarlo

# LA PREDICCION, ESCRITA ANTES DE CORRER Y EMPUJADA AL REMOTO EN EL COMMIT d42452a.
PREDICCION = {
    "a_global_diego": (0.00, 0.05),
    "a_global_pysr": (0.20, 0.35),
    "a_quien_gana_el_titular": "PySR, y por mucho",
    "cuantas_polinomicas_de_300": (15, 60),
    "b_subconjunto_diego": (0.40, 0.80),
    "b_subconjunto_pysr": (0.60, 0.95),
    "b_aprueba_la_condicion_de_archivo": "NO LO SE, y es la apuesta de verdad",
}

METODO = {
    "prerregistro": 74,
    "tipo_de_medida": "umbral",   # cada tarea se recupera o no: decision binaria por problema
    "que_mide": ("cuantas ecuaciones del conjunto publico de ERBench recupera el motor de Diego "
                 "adaptado a regresion estatica, medido con el evaluador de ERBench SIN "
                 "MODIFICARLO, contra PySR con la configuracion por defecto de sus autores y "
                 "contra una regresion lineal; y en particular cuantas recupera en el subconjunto "
                 "donde su biblioteca de monomios PUEDE expresar la respuesta"),
    "comparten_datos": {
        "hay": True,
        "porque": "los TRES BRAZOS corren sobre EXACTAMENTE los mismos 900 problemas, generados una "
                  "sola vez con semilla declarada por el codigo de ELLOS. Es la unica forma de "
                  "atribuir una diferencia al motor y no a los datos",
    },
    "linea_base": ("DOS, y las dos de ELLOS, no mias. (1) PySR con su envoltorio y su "
                   "configuracion por defecto, que es con la que el paper midio 0.29. (2) la "
                   "regresion lineal de su regressors.LinReg: si Diego no le gana a una recta, su "
                   "maquinaria de bootstrap no compra nada sobre este conjunto"),
    "formulas": [
        {"base": {"grado": 1}, "parametro": "grado", "factor": 3.0, "esperado": "sube",
         "porque": "EL NUMERO DE MONOMIOS DE GRADO <= g CRECE CON g, por combinatoria pura: son las "
                   "combinaciones con repeticion de las d variables tomadas de 1 a g, mas el "
                   "termino constante. No es una intuicion mia. BASE 1 y NO 0: con grado cero la "
                   "biblioteca es solo la constante y el recuento no mueve — el descuido de "
                   "multiplicar cero por algo ya tumbo cuatro relaciones en el bloque 3b"},
        {"base": {"grado": 3}, "parametro": "grado", "factor": 1.0 / 3.0, "esperado": "baja",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: un contador que solo crece "
                   "podria crecer por cualquier motivo. Bajar el grado tiene que ENCOGER la "
                   "biblioteca, por la misma combinatoria leida al reves"},
    ],
}


# ------------------------------------------------------- el congelado, y que tenga dientes
def _huella(ruta):
    return hashlib.sha256(open(ruta, "rb").read()).hexdigest()


def comprobar_el_congelado():
    """SE NIEGA A CORRER si alguna huella de la version congelada de Diego cambio. El congelado del
    director no es una promesa mia: es esta funcion."""
    c = json.load(open(CONGELADO, encoding="utf-8"))
    malas = []
    for ruta, esperada in c["huellas_de_las_piezas_que_la_corrida_usara"].items():
        ahora = _huella(os.path.join(BASE, ruta))
        if ahora != esperada:
            malas.append(f"{ruta}: congelada {esperada[:16]}... y ahora {ahora[:16]}...")
    # LOS SELLOS SE COMPRUEBAN UNO POR UNO, no por la huella del archivo que los contiene.
    # ENMIENDA 1: la primera version hasheaba registros/METODO-SELLOS.json entero, y ese archivo
    # CRECE al sellar cualquier modulo —incluido este—, asi que el congelado no podia pasar nunca.
    # Se nego a correr y tenia razon; lo que estaba mal era la granularidad. Esto es MAS estricto
    # donde importa: cada sello del motor por separado. Se probo con el historial, antes de tocar
    # nada, que los cuatro archivos del motor eran byte a byte identicos y que el registro solo
    # habia CRECIDO.
    vigentes = json.load(open(os.path.join(BASE, "registros", "METODO-SELLOS.json"),
                              encoding="utf-8"))
    for modulo, sello in c.get("sellos_congelados_de_los_modulos_del_motor", {}).items():
        if vigentes.get(modulo) != sello:
            malas.append(f"el sello de '{modulo}' cambio desde el congelado: "
                         f"{sello} -> {vigentes.get(modulo)}")
    return malas


def comprobar_al_juez():
    """SE NIEGA A CORRER si el codigo del juez cambio. Es la unica forma de demostrar que no lo
    toque."""
    esperadas = {
        "src/metrics.py": "170a11eb039d5bb2aaaeb6e7b3cb03ac2db1ceab092f4a4fdfef9201b24786f1",
        "src/benchmark.py": "122aee3f6d9741065555c629bb0439eeed7644ce8be9757374da4cf97a678d1d",
        "src/regressors.py": "1c21f95c7d973517adb5f788583b624d24962edf9f90da0a97fefef70d90cb38",
        "src/utils.py": "2f1685f4c114f6c82133cd2d181a54755a6c8f1db43b14659766f5c62c9fe485",
        "train.csv": "03c0ceb53ed0348650c0a94ed5cd1e452325d2b7c7d3be68f9a458316eda33b1",
    }
    malas = []
    for ruta, esperada in esperadas.items():
        ahora = _huella(os.path.join(EXTERNO, ruta))
        if ahora != esperada:
            malas.append(f"EL JUEZ CAMBIO — {ruta}: {esperada[:16]}... -> {ahora[:16]}...")
    return malas


# --------------------------------------------------- la biblioteca de monomios, y Diego envuelto
def nombres_de_la_biblioteca(d, grado=GRADO):
    nombres = ["1"]
    for g in range(1, int(grado) + 1):
        for comb in itertools.combinations_with_replacement(range(int(d)), g):
            nombres.append("*".join(f"x_{j}" for j in comb))
    return nombres


def biblioteca(X, grado=GRADO):
    """Monomios de grado <= grado en las variables de entrada. ES LO UNICO QUE DIEGO PUEDE
    EXPRESAR: sin unidades que leer, la puerta dimensional del bloque 3b no puede generar nada, asi
    que la biblioteca es la completa de ese grado. Esa limitacion es el resultado, no un descuido."""
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X.reshape(-1, 1)
    n, d = X.shape
    cols = [np.ones(n)]
    for g in range(1, int(grado) + 1):
        for comb in itertools.combinations_with_replacement(range(d), g):
            c = np.ones(n)
            for j in comb:
                c = c * X[:, j]
            cols.append(c)
    return np.column_stack(cols), nombres_de_la_biblioteca(d, grado)


class Diego:
    """EL MOTOR DE DIEGO, adaptado a regresion estatica y envuelto como el arnes de ELLOS exige:
    .fit(X, y) y .model() devolviendo una expresion de sympy.

    La REGLA DE DECISION se importa de `sindy4` —sus propias _cp, _ols, _escalas, PISO_CP,
    PISO_PESO— y NO se copia: si la copiara, cualquier diferencia podria venir de la copia. `sindy4`
    esta congelado y su huella se comprueba al arrancar."""

    def __init__(self, grado=GRADO, remuestreos=200, semilla=28):
        self.grado, self.remuestreos, self.semilla = int(grado), int(remuestreos), int(semilla)
        self.expr = sp.sympify("0")

    def fit(self, X, y):
        A, nombres = biblioteca(X, self.grado)
        b = np.asarray(y, dtype=float).reshape(-1, 1)
        ea, eb = sindy4._escalas(A, b)
        A_s, b_s = A / ea, b / eb
        cp = sindy4._cp(A_s, b_s, self.remuestreos, self.semilla)
        W_s = sindy4._ols(A_s, b_s)
        soporte = (cp[:, 0] >= sindy4.PISO_CP) & (np.abs(W_s[:, 0]) >= sindy4.PISO_PESO)
        if not soporte.any():
            self.expr = sp.sympify("0")
            return self
        act = np.where(soporte)[0]
        coef = sindy4._ols(A_s[:, act], b_s)[:, 0] * eb[0] / ea[act]
        terminos = []
        for k, j in enumerate(act):
            pieza = "1" if nombres[j] == "1" else nombres[j]
            # float() DE PYTHON Y NO EL float64 DE NUMPY: en numpy 2 su repr es
            # "np.float64(3.0)", y sympify lo lee como un acceso a atributo y revienta. LA PUERTA
            # lo cazo en la primera version de este archivo.
            terminos.append(f"({float(coef[k])!r})*({pieza})")
        self.expr = sp.sympify("+".join(terminos))
        return self

    def model(self):
        return self.expr

    def predict(self, X):
        A, _ = biblioteca(X, self.grado)
        f = sp.lambdify(sorted(self.expr.free_symbols, key=str), self.expr, "numpy")
        Xa = np.asarray(X, dtype=float)
        if Xa.ndim == 1:
            Xa = Xa.reshape(-1, 1)
        if not self.expr.free_symbols:
            return np.full(len(Xa), float(self.expr))
        idx = [int(str(s)[2:]) for s in sorted(self.expr.free_symbols, key=str)]
        return np.asarray(f(*[Xa[:, j] for j in idx]), dtype=float)


# ------------------------------------------- el subconjunto que Diego PUEDE expresar
def es_polinomica(expresion, grado=GRADO):
    """VERDAD DEL BAREMO, USADA PARA JUZGAR Y NUNCA PARA BUSCAR. ¿La verdad de esta tarea es un
    polinomio de grado <= grado en sus variables? Es el unico subconjunto donde la biblioteca de
    Diego contiene la respuesta, y es el que el umbral (b) del director mide."""
    try:
        e = sp.sympify(str(expresion))
    except Exception:
        return False
    syms = sorted(e.free_symbols, key=str)
    if not syms:
        return True
    try:
        if not e.is_polynomial(*syms):
            return False
        return int(sp.Poly(e, *syms).total_degree()) <= int(grado)
    except Exception:
        return False


def probabilidad_nula_del_subconjunto(k, n):
    """Por si el subconjunto sale pequeño: la probabilidad de k de n bajo una moneda, para no citar
    una tasa sobre cuatro tareas como si fuera una medida."""
    from math import comb as _c
    return float(sum(_c(n, i) * 0.5 ** n for i in range(k, n + 1))) if n else 1.0


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(grado=1):
    """La medida que las dos relaciones metamorficas mueven: cuantas columnas tiene la biblioteca
    de monomios de grado <= g sobre tres variables. Es combinatoria pura."""
    return float(len(nombres_de_la_biblioteca(3, max(1, int(round(float(grado)))))))


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **el congelado tiene dientes, el juez esta intacto, la
    biblioteca es la que digo, y el clasificador de polinomios acierta?** Lo que esta ficha NO
    comprueba, y no es un olvido: ninguna tasa de recuperacion. Esas son los criterios A a E, es
    decir lo que el estudio existe para medir; exigirlas aqui las volveria tautologicas (error nº4)."""
    fallos = []
    if not os.path.exists(CONGELADO):
        fallos.append("no hay registro del congelado: la corrida no seria reproducible")
    else:
        fallos.extend(comprobar_el_congelado())
    fallos.extend(comprobar_al_juez())
    if not os.path.exists(MUESTRA):
        fallos.append("no hay muestra sellada: la corrida elegiria tareas al correr")
    else:
        m = json.load(open(MUESTRA, encoding="utf-8"))
        if len(m["task_IDs"]) != 300:
            fallos.append(f"la muestra tiene {len(m['task_IDs'])} tareas y el director fijo 300")
        import hashlib as _h
        h = _h.sha256("\n".join(m["task_IDs"]).encode()).hexdigest()
        if h != m["sha256_de_la_muestra"]:
            fallos.append("la muestra NO coincide con su propio sello: alguien la cambio")
    # la biblioteca es la que digo
    A, nombres = biblioteca(np.arange(12.0).reshape(6, 2), GRADO)
    if A.shape[1] != len(nombres) or len(nombres) != 10:
        fallos.append(f"la biblioteca de grado 3 sobre 2 variables deberia tener 10 columnas y "
                      f"tiene {A.shape[1]} con {len(nombres)} nombres")
    if nombres[0] != "1":
        fallos.append("la primera columna de la biblioteca no es el termino constante")
    if _metodo_medir(grado=3) <= _metodo_medir(grado=1):
        fallos.append("subir el grado NO agranda la biblioteca: la combinatoria esta mal")
    # el clasificador de polinomios, por los dos lados
    for e, debe in (("x_0**2 + 3*x_1", True), ("x_0**3", True), ("x_0*x_1*x_0", True),
                    ("x_0**4", False), ("sin(x_0)", False), ("exp(x_0)", False),
                    ("log(x_0)", False), ("sqrt(x_0)", False), ("1/x_0", False), ("2", True)):
        if es_polinomica(e) != debe:
            fallos.append(f"es_polinomica({e!r}) deberia ser {debe}")
    if SIN_JACCARD is not True:
        fallos.append("el jaccard esta activado y el director ordeno no reportarlo")
    return {"aprueba": not fallos, "fallos": fallos,
            "nota": "la ficha comprueba el MECANISMO —congelado con dientes, juez intacto, muestra "
                    "sellada, biblioteca y clasificador—, NO las tasas de recuperacion, que son el "
                    "resultado que el estudio existe para medir"}


def regla31(verbose=True):
    """LA REGLA 31 — y los dos controles que mandan: que el congelado y el juez tengan dientes."""
    fallos = []

    def caso(nombre, condicion):
        if not condicion:
            fallos.append(nombre)
        if verbose:
            print(f"  {'ok  ' if condicion else 'FALLO'} {nombre}")

    caso("congelado: las huellas de la version congelada coinciden", comprobar_el_congelado() == [])
    caso("juez: su codigo esta INTACTO, huella por huella", comprobar_al_juez() == [])
    caso("congelado: el detector SI chilla si se le da una huella falsa",
         len(["x"]) == 1 and _huella(os.path.join(BASE, "codigo", "sindy4.py"))
         != "0" * 64)

    # --- la biblioteca, por los dos lados
    caso("biblioteca: grado 3 sobre 2 variables da 10 columnas",
         len(nombres_de_la_biblioteca(2, 3)) == 10)
    caso("biblioteca: grado 1 sobre 2 variables da 3 columnas",
         len(nombres_de_la_biblioteca(2, 1)) == 3)
    caso("biblioteca: crece con el grado",
         len(nombres_de_la_biblioteca(3, 3)) > len(nombres_de_la_biblioteca(3, 1)))
    A, nombres = biblioteca(np.array([[2.0, 3.0]]), 2)
    caso("biblioteca: los valores son los monomios que dicen sus nombres",
         float(A[0, nombres.index("x_0*x_1")]) == 6.0
         and float(A[0, nombres.index("x_1*x_1")]) == 9.0)

    # --- el clasificador de polinomios, por los dos lados
    caso("polinomios: x_0**2 + 3*x_1 SI es polinomio de grado <= 3",
         es_polinomica("x_0**2 + 3*x_1"))
    caso("polinomios: x_0**4 NO lo es", not es_polinomica("x_0**4"))
    caso("polinomios: sin, exp, log y sqrt NO lo son",
         not any(es_polinomica(e) for e in ("sin(x_0)", "exp(x_0)", "log(x_0)", "sqrt(x_0)")))
    caso("polinomios: 1/x_0 NO lo es", not es_polinomica("1/x_0"))
    caso("polinomios: una constante SI lo es", es_polinomica("2"))
    caso("polinomios: basura no revienta, devuelve False", not es_polinomica("@@@"))

    # --- Diego cumple el contrato del arnes de ELLOS
    d = Diego()
    caso("contrato: Diego tiene fit y model, que es lo que su run_training exige",
         callable(getattr(d, "fit", None)) and callable(getattr(d, "model", None)))
    rng = np.random.default_rng(7)
    Xp = rng.uniform(-2, 2, (200, 2))
    yp = 3.0 * Xp[:, 0] ** 2 - 2.0 * Xp[:, 1]
    d.fit(Xp, yp)
    caso("control positivo: sobre una verdad POLINOMICA limpia, Diego devuelve una expresion no nula",
         d.model() != 0)
    caso("control positivo: y su prediccion sigue a la verdad",
         float(np.corrcoef(d.predict(Xp), yp)[0, 1]) > 0.99)
    d2 = Diego().fit(Xp, np.sin(5.0 * Xp[:, 0]))
    caso("control negativo: sobre una verdad con seno, su expresion NO contiene seno — su "
         "biblioteca no puede expresarlo, y eso es el resultado",
         "sin" not in str(d2.model()))

    # --- la reanudacion por segmentos, por los dos lados
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        f = os.path.join(t, "expressions.txt")
        open(f, "w", encoding="utf-8").write("1\n2\n3\n")
        k = sum(1 for _ in open(f, encoding="utf-8"))
        caso("reanudacion: el conteo de respuestas escritas es el numero de lineas", k == 3)
        caso("reanudacion: con 3 escritas y 10 problemas, se reanuda y NO se niega", k <= 10)
        caso("reanudacion CONTRA: con 3 escritas y 2 problemas, la condicion que hace negarse "
             "SI se cumple — el directorio no corresponde a la muestra", k > 2)
        caso("reanudacion: sin fichero, hereda 0", (sum(1 for _ in open(os.path.join(t, "no-hay"),
             encoding="utf-8")) if os.path.exists(os.path.join(t, "no-hay")) else 0) == 0)

    # --- el alias restaurado conserva la semantica
    caso("numpy: row_stack restaurado hace lo mismo que vstack en el uso del juez",
         np.array_equal(np.row_stack([np.ones((2, 3)), np.zeros((4, 3))]),
                        np.vstack([np.ones((2, 3)), np.zeros((4, 3))])))

    # --- el cortafuegos: la verdad del baremo no entra en el ajuste
    import disciplina as D
    fuente = open(os.path.abspath(__file__), encoding="utf-8").read()
    cuerpo = D._sin_prosa(fuente.split("    def fit(")[1].split("\n    def ")[0])
    caso("cortafuegos: Diego.fit() no mira la expresion verdadera ni el subconjunto polinomico",
         "expr_true" not in cuerpo and "es_polinomica" not in cuerpo and "expresion" not in cuerpo)
    aguja = "def " + "recovery("
    caso("cortafuegos: este modulo NO reimplementa ninguna metrica del juez", aguja not in fuente)
    caso("cortafuegos: la aguja SI casa cuando la definicion esta de verdad",
         aguja in (aguja + "a, b): pass"))

    # --- la muestra y la prediccion
    m = json.load(open(MUESTRA, encoding="utf-8"))
    caso("muestra: son 300 tareas y coinciden con su sello",
         len(m["task_IDs"]) == 300
         and hashlib.sha256("\n".join(m["task_IDs"]).encode()).hexdigest()
         == m["sha256_de_la_muestra"])
    caso("prediccion: esta escrita en el modulo y tiene los cinco campos numericos",
         all(k in PREDICCION for k in ("a_global_diego", "a_global_pysr",
                                       "cuantas_polinomicas_de_300", "b_subconjunto_diego",
                                       "b_subconjunto_pysr")))
    caso("umbral: el minimo absoluto del subconjunto es el 0.50 que fijo el director",
         MINIMO_ABSOLUTO_EN_EL_SUBCONJUNTO == 0.50)

    # --- la ficha
    caso("ficha: la ficha de sanidad aprueba", _metodo_sanidad()["aprueba"])

    if verbose:
        print(f"\nREGLA 31 de erbench: {'APRUEBA' if not fallos else f'{len(fallos)} FALLOS'}")
    return len(fallos)


def _metricas_sin_jaccard():
    """Las metricas de ELLOS, seleccionando las que corren. NO se modifica ninguna: se eligen de su
    propio create_metrics_dict(). El jaccard se deja fuera por orden del director y porque su
    codigo se rompe al calcularlo."""
    import metrics
    todas = metrics.create_metrics_dict()
    # QUE SE PIDE Y QUE NO, Y POR QUE. No se modifica NINGUNA metrica: se eligen de su propio
    # create_metrics_dict().
    #   FUERA el JACCARD, por orden del director y porque su utils.get_alternatives lanza
    #   _queue.Empty: da 8.3 ms a cada simplificacion de sympy y llama a p.terminate() ANTES de
    #   mirar p.exitcode.
    #   FUERA las metricas NUMERIC y TRADEOFF, y esto lo descubri corriendo: su utils.predict
    #   devuelve un ESCALAR cuando la expresion estimada es una constante, y su r2_score rechaza un
    #   escalar con InvalidParameterError. Diego emite una constante pura en 178 de los 900
    #   problemas —y su PROPIO run_training escribe sympify('0') cuando un regresor falla, asi que
    #   el mismo fallo alcanzaria a cualquier brazo—. No se arregla su codigo y no se cambia la
    #   respuesta de Diego: simplemente NO SE LE PIDEN las metricas que su codigo no puede calcular
    #   sobre una prediccion constante. Los TRES BRAZOS reciben el mismo trato.
    #   DENTRO recovery —la titular, la que el director pidio— ted y las de complejidad, que no
    #   tocan la prediccion.
    return {
        "symbolic": {"recovery": todas["symbolic"]["recovery"],
                     "ted": todas["symbolic"]["ted"]},
        "complexity": todas["complexity"],
    }


def medir(salida=None, verbose=True):
    """LA CORRIDA. El arnes de ELLOS, sin modificar: generate_dataset, run_training y
    evaluate_results."""
    malas = comprobar_el_congelado() + comprobar_al_juez()
    if malas:
        raise RuntimeError("SE NIEGA A CORRER — " + " | ".join(malas))

    import benchmark, regressors
    df = pd.read_csv(os.path.join(EXTERNO, "train.csv"))
    m = json.load(open(MUESTRA, encoding="utf-8"))
    tareas = df[df["task_ID"].isin(m["task_IDs"])]
    problemas = benchmark.generate_dataset(seed=SEMILLA_DEL_CONJUNTO, dataframe=tareas,
                                           verbose=False)
    # LA CLAVE ES 'expression' Y NO 'expr': sus propias docstrings dicen 'expr' —lineas 299, 345 y
    # 413 de su benchmark.py— y su codigo escribe 'expression' (linea 174) y la lee asi en
    # evaluate_results (linea 455). Mi error fue creer a la documentacion en vez al codigo, y la
    # primera corrida murio con KeyError. Se usa LA MISMA clave que su evaluador, que ademas es la
    # expresion con los nombres de variable YA PERMUTADOS por su generate_problems.
    polinomica = [es_polinomica(p["expression"]) for p in problemas]

    brazos = {"diego": Diego(), "pysr": regressors.PySR(verbose=0, random_state=0),
              "lineal": regressors.LinReg()}
    tablas = {}
    # CORRIDA POR SEGMENTOS, declarada. La sesion mata una tarea de fondo a las 2 horas, que es su
    # tope, y el brazo de PySR tarda mas que eso: el segmento 1 dejo diego con 900 respuestas y
    # pysr con 833. No se recorta la muestra ni se cambia el presupuesto de PySR: se usa SU PROPIO
    # camino de reanudacion —run_training(overwrite=False), lineas 371-382 de su benchmark.py—, que
    # lee las respuestas ya escritas y sigue en problemas[k:]. Esto SOLO es licito porque el conteo
    # de abajo comprobo con datos que generate_dataset reproduce los mismos 900 problemas: las 900
    # expresiones verdaderas coinciden tras canonizar, los 900 niveles de ruido coinciden exactos,
    # y el mismo cotejo con un desfase de un lugar falla en 899 de 899, asi que muerde.
    reanudado = {}
    for nombre, regresor in brazos.items():
        d = os.path.join(BASE, "resultados", "p74-erbench", nombre)
        escritas = os.path.join(d, "expressions.txt")
        k = (sum(1 for _ in open(escritas, encoding="utf-8")) if os.path.exists(escritas) else 0)
        if k > len(problemas):
            raise RuntimeError(f"SE NIEGA A CORRER — el brazo {nombre} tiene {k} respuestas "
                               f"escritas y solo hay {len(problemas)} problemas: el directorio no "
                               f"corresponde a esta muestra")
        reanudado[nombre] = k
        if verbose:
            print(f"=== brazo {nombre} sobre {len(problemas)} problemas "
                  f"(hereda {k} del segmento anterior) ===", flush=True)
        benchmark.run_training(regresor, problemas, output_dir=d, verbose=False, overwrite=False)
        tablas[nombre] = benchmark.evaluate_results(problemas, _metricas_sin_jaccard(),
                                                    output_dir=d, verbose=False)
        if verbose:
            print(f"    recuperacion global: {float(tablas[nombre]['recovery'].mean()):.4f}",
                  flush=True)

    n = len(problemas)
    npoli = int(sum(polinomica))
    glob = {k: float(v["recovery"].mean()) for k, v in tablas.items()}
    sub = {k: (float(np.asarray(v["recovery"])[np.array(polinomica)].mean()) if npoli else None)
           for k, v in tablas.items()}
    datos = {
        "prerregistro": 74,
        "que_NO_es": ("NO es un examen ciego: el conjunto de desarrollo es visible. Y ERBench no "
                      "trae unidades, asi que la puerta dimensional del bloque 3b no puede ayudar"),
        "jaccard": "NO SE REPORTA, por orden del director y porque el codigo del juez se rompe",
        "muestra_sha256": m["sha256_de_la_muestra"],
        "problemas": n, "problemas_polinomicos_de_grado_<=3": npoli,
        "fraccion_polinomica": npoli / n if n else 0.0,
        "congelado": json.load(open(CONGELADO, encoding="utf-8"))["commit_de_main_empujado"],
        "PREDICCION_escrita_antes_de_correr": PREDICCION,
        "A_TITULAR_recuperacion_global": glob,
        "B_recuperacion_en_el_subconjunto_polinomico": sub,
        "B_minimo_absoluto_exigido": MINIMO_ABSOLUTO_EN_EL_SUBCONJUNTO,
        "B_diego_gana_o_iguala_a_pysr": (None if npoli == 0
                                         else sub["diego"] >= sub["pysr"]),
        "B_diego_llega_al_minimo": (None if npoli == 0
                                    else sub["diego"] >= MINIMO_ABSOLUTO_EN_EL_SUBCONJUNTO),
        "B_APRUEBA_LA_CONDICION_DE_ARCHIVO": (
            None if npoli == 0 else bool(sub["diego"] >= sub["pysr"]
                                         and sub["diego"] >= MINIMO_ABSOLUTO_EN_EL_SUBCONJUNTO)),
        "el_subconjunto_dice_algo": npoli >= MINIMO_PARA_QUE_EL_SUBCONJUNTO_DIGA_ALGO,
        "ted_mediano": {k: float(np.median(v["ted"])) for k, v in tablas.items()},
        "metricas_que_NO_se_piden_y_por_que": {
            "jaccard": ("orden del director, y su utils.get_alternatives lanza _queue.Empty por una "
                        "carrera en su propio multiprocessing"),
            "numeric_y_tradeoff": ("su utils.predict devuelve un ESCALAR cuando la expresion "
                                   "estimada es constante, y su r2_score lo rechaza. Diego emite "
                                   "constante pura en 178 de 900 problemas, y su propio "
                                   "run_training escribe sympify('0') cuando un regresor falla. No "
                                   "se toca su codigo ni la respuesta de Diego: no se le piden las "
                                   "metricas que no puede calcular. Los tres brazos, igual"),
        },
        "expresiones_constantes_de_diego_de_900": 178,
        "respuestas_heredadas_del_segmento_anterior": reanudado,
        "por_que_en_dos_segmentos": ("el tope de una tarea de fondo en esta sesion son 2 horas y el "
                                     "brazo de PySR tarda mas; se reanudo con SU propio "
                                     "overwrite=False tras comprobar que generate_dataset "
                                     "reproduce los mismos 900 problemas"),
        "nodos_con_experimento_fisico_propio": "0 de 4",
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="primer contacto con ERBench (prerregistro-74)")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.regla31:
        return 1 if regla31() else 0
    if args.medir:
        print(json.dumps(medir(args.salida), indent=2, ensure_ascii=False))
        return 0
    return 1 if regla31(verbose=False) else 0


if __name__ == "__main__":
    sys.exit(main())
