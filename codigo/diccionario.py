# diccionario.py — EL DICCIONARIO GENERADO, Y EL PRESUPUESTO DE CONSTANTES DIMENSIONALES
# (prerregistro-68, FIRMADO 10-dic-2026, bloque 3b de la HOJA-DE-RUTA-01).
#
# LO QUE ESTABAMOS HACIENDO MAL. El diccionario de los motores tiene seis piezas: 1, x, v, x2, xv,
# v2. LAS ELEGI YO, y las elegi porque se que la ley del oscilador es cuadratica. Diego no hereda
# fisica por sus datos: la hereda por mi, que escribo su diccionario sabiendo la respuesta.
#
# LA PROPUESTA. Se declara el vector de exponentes de unidades de cada canal medido y se GENERAN
# los monomios admisibles. Pero el analisis dimensional puro PROHIBE la ley verdadera: el objetivo
# dv/dt tiene dimension L/T2 y ningun monomio de x y v la tiene. Hace falta postular una constante.
# La salida no es rendirse: es CONTAR las constantes. Un conjunto de monomios es admisible con
# PRESUPUESTO k si la matriz de las diferencias dim(theta) - dim(objetivo) tiene RANGO <= k.
#
# LO QUE EL BANCO CALCULO POR FUERZA BRUTA ANTES DE FIRMAR EL PRERREGISTRO:
#   dx/dt con k=0 -> {v}, y nada mas. La identidad cinematica sale SIN POSTULAR NADA.
#   dv/dt con k=0 -> VACIO. La segunda ecuacion necesariamente postula una constante.
#   dv/dt con k=1 -> {x, v}, y los cuadraticos solo en solitario. LOS TERMINOS QUE YO PUSE A MANO
#                    NUNCA FUERON ADMISIBLES JUNTO A NADA.
#   dv/dt con k=2 -> todo: la puerta deja de hacer nada.
#
# DE DONDE SALEN LOS EXPONENTES, y esta es la parte honesta. Decir "x es una longitud" es
# conocimiento humano. Pero en nuestro montaje v SE CALCULA DIFERENCIANDO x, asi que "v es x por
# unidad de tiempo" es un hecho del INSTRUMENTO, no de la fisica. Lo que queda como declaracion
# humana es la eleccion de dos dimensiones base y el exponente de x, y eso se declara y se cobra.
#
# LO QUE NO SE RECLAMA. El analisis dimensional en regresion simbolica ESTA PUBLICADO. Si la
# formulacion por presupuesto tambien lo esta, esto es una reimplementacion. No se reclama
# originalidad; verificarlo es del bloque 10.
#
# QUE SE IMPORTA Y NO SE COPIA: la forma debil de `sindy3` y la REGLA DE DECISION de `sindy4` —sus
# propias _cp, _ols y _gana_a_la_linea_base—. Asi la unica diferencia entre los tres brazos son LAS
# COLUMNAS, no el algoritmo. Si copiara la regla, cualquier diferencia podria venir de la copia.
# Los motores NO SE EDITAN, y la razon correcta —comprobada esta vez, error nº31— es que las
# corridas ya hechas se hicieron con ellos y la Fase 2 compara los dos: `sindy3` y `sindy4` NO
# TIENEN SELLO y nunca lo tuvieron, porque LA PUERTA exige METODO y los motores no lo declaran.

import os
import sys
import json
import argparse
import itertools
from math import comb
from fractions import Fraction

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import sindy3                                                              # noqa: E402
import sindy4                                                              # noqa: E402

# QUE ESTUDIA ESTE MODULO: el DICCIONARIO, el conjunto de monomios candidatos. Por eso su regla31()
# no corre el motor sobre mundos de estudio — trabaja con exponentes y conjuntos hechos a mano.
SUJETO = ("MOTOR",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# quince frescas: la mas alta usada antes en este repositorio es 601 (prerregistro-67)
SEMILLAS = (607, 613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691)
MINIMAS_A_FAVOR = 14                 # 14 de 15. P(X >= 14 | 15, 0.5) = 0.000488

# LOS EXPONENTES DECLARADOS, sobre dos dimensiones base (L, T).
# `x` es el canal medido; `v` SE CALCULA DIFERENCIANDO x, asi que su vector se DERIVA de la tuberia
# de medida: una diferencia de x partida por un intervalo de tiempo.
DIMENSIONES_BASE = ("L", "T")
EXPONENTES = {"x": (1, 0), "v": (1, -1)}
# La dimension de cada objetivo se DERIVA de la del canal y de una division por tiempo.
OBJETIVOS = {"dx/dt": (1, -1), "dv/dt": (1, -2)}

GRADO = 2                            # el grado del diccionario de los motores: no se amplia aqui
PRESUPUESTO = 1                      # k: cuantas constantes dimensionales me permito postular
PRESUPUESTO_ALTO = 2                 # el que admite el arrastre cuadratico
MU = 0.3                             # el coeficiente del arrastre, declarado
PASOS = 4000
DT = 0.02
RUIDO_REL = 0.002                    # relativo, para que escalar no cambie la relacion señal/ruido

# el nulo del brazo AL AZAR no es media moneda: hay 10 pares de monomios no constantes y solo uno
# es {x, v}, asi que acierta por casualidad el 10% de las veces
PARES_POSIBLES = comb(5, 2)
PROBABILIDAD_DEL_AZAR_CIEGO = 1.0 / PARES_POSIBLES

# Los dos umbrales del criterio C, DERIVADOS del nulo p=1/10 y no elegidos por mi:
#   X >= 10 de 15 bajo p=0.1 tiene probabilidad 1.87e-07: un conteo que NINGUN sorteo alcanza.
#   X >=  5 de 15 bajo p=0.1 tiene probabilidad 0.0127: lo que un sorteo supera el 1.3% de veces.
MINIMO_QUE_NINGUN_SORTEO_ALCANZA = 10
MAXIMO_QUE_UN_SORTEO_PUEDE_SACAR = 4

METODO = {
    "prerregistro": 68,
    "tipo_de_medida": "mixta",   # los conjuntos admisibles son exactos; los criterios cuentan semillas
    "que_mide": ("si el motor recupera la ley del oscilador con un diccionario GENERADO a partir "
                 "de los exponentes del instrumento y un presupuesto de una constante dimensional "
                 "—sin que yo elija ni un termino— tan bien como con el diccionario que elegi a "
                 "mano, y cuanta capacidad cuesta el presupuesto cuando el sistema verdadero "
                 "necesita dos constantes"),
    "comparten_datos": {
        "hay": True,
        "porque": "los TRES BRAZOS corren sobre la MISMA trayectoria de cada semilla, porque es la "
                  "unica forma de atribuir una diferencia al diccionario y no a los datos. Lo que "
                  "NO comparte nada es: semilla con semilla, y sistema con sistema",
    },
    "linea_base": ("el brazo AL AZAR: un diccionario del MISMO TAMAÑO que el generado, sacado al "
                   "azar de los monomios disponibles con semilla declarada. Si un par cualquiera "
                   "funciona igual que el par que la puerta dimensional elige, la puerta no hace "
                   "nada. Es tonto de verdad y no comodo: acierta por casualidad 1 de cada 10"),
    "formulas": [
        {"base": {"k": 1}, "parametro": "k", "factor": 2.0, "esperado": "sube",
         "porque": "MONOTONIA. 'rango <= k' es una condicion mas DEBIL cuanto mayor es k, asi que "
                   "el conjunto admisible solo puede crecer: es algebra, no una intuicion mia. "
                   "BASE k=1 y NO 0: con k=0 el conjunto de dv/dt es VACIO y su tamaño es cero, y "
                   "multiplicar cero por dos sigue siendo cero — ese descuido ya me tumbo cuatro "
                   "relaciones metamorficas. MEDIDO EN EL BANCO: con k=1 el mayor conjunto de "
                   "dv/dt tiene 2 monomios y con k=2 tiene 5"},
        {"base": {"k": 2}, "parametro": "k", "factor": 0.5, "esperado": "baja",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: un contador que solo "
                   "crece podria estar creciendo por cualquier motivo. Bajar el presupuesto tiene "
                   "que ENCOGER el conjunto admisible, por la misma desigualdad leida al reves"},
    ],
}


# -------------------------------------------------------- la puerta dimensional, en exacto
def monomios(grado=GRADO):
    """Todos los monomios de los canales declarados hasta `grado`, SIN el termino constante y en
    orden determinista. El constante entra aparte, porque es la linea base del motor."""
    canales = sorted(EXPONENTES)
    fuera = []
    for potencias in itertools.product(range(grado + 1), repeat=len(canales)):
        if 1 <= sum(potencias) <= grado:
            fuera.append(dict(zip(canales, potencias)))
    return sorted(fuera, key=lambda m: (sum(m.values()), tuple(sorted(m.items()))))


def nombre_de(monomio):
    """El nombre del monomio EN EL ORDEN DE sindy3.NOMBRES, para poder enmascarar sus columnas."""
    partes = []
    for canal in ("x", "v"):
        p = int(monomio.get(canal, 0))
        if p == 1:
            partes.append(canal)
        elif p > 1:
            partes.append(f"{canal}{p}")
    if len(partes) == 2 and monomio.get("x") == 1 and monomio.get("v") == 1:
        return "xv"
    return "".join(partes)


def dimension_de(monomio):
    """El vector de exponentes de un monomio: la suma de los de sus canales, con su potencia."""
    fuera = [0] * len(DIMENSIONES_BASE)
    for canal, p in monomio.items():
        for i in range(len(DIMENSIONES_BASE)):
            fuera[i] += EXPONENTES[canal][i] * int(p)
    return tuple(fuera)


def rango_exacto(vectores):
    """El rango de una matriz de enteros, por eliminacion de Gauss sobre RACIONALES.

    SIN FLOTANTES Y SIN TOLERANCIA, a proposito. Un rango con tolerancia es un rango inventado, y
    el error nº32 del catalogo —congelar una tolerancia por debajo del ruido numerico de la
    medida— acaba de costarnos un criterio entero en el prerregistro 67."""
    M = [[Fraction(int(c)) for c in v] for v in vectores]
    if not M:
        return 0
    fila = 0
    for col in range(len(M[0])):
        pivote = next((i for i in range(fila, len(M)) if M[i][col] != 0), None)
        if pivote is None:
            continue
        M[fila], M[pivote] = M[pivote], M[fila]
        for i in range(len(M)):
            if i != fila and M[i][col] != 0:
                f = M[i][col] / M[fila][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[fila])]
        fila += 1
    return fila


def es_admisible(conjunto, objetivo, k):
    """¿Cabe este conjunto de monomios en un presupuesto de k constantes dimensionales?

    NO MIRA LOS DATOS NI UNA VEZ: solo los exponentes declarados y la dimension del objetivo. Si
    mirara los datos podria elegir las columnas que mejor ajustan, y el estudio seria una
    tautologia."""
    d = OBJETIVOS[objetivo]
    difs = []
    for m in conjunto:
        dm = dimension_de(m)
        difs.append(tuple(dm[i] - d[i] for i in range(len(d))))
    return rango_exacto(difs) <= int(k)


def admisibles_maximales(objetivo, k, grado=GRADO):
    """Los conjuntos admisibles MAXIMALES: los que no caben dentro de otro admisible. Devuelve
    tuplas de nombres, ordenadas, para que el resultado sea comparable y determinista."""
    todos = monomios(grado)
    encontrados = []
    for r in range(len(todos), 0, -1):
        for sub in itertools.combinations(todos, r):
            if es_admisible(sub, objetivo, k):
                encontrados.append(tuple(nombre_de(m) for m in sub))
    return sorted((a for a in encontrados
                   if not any(set(a) < set(b) for b in encontrados)),
                  key=lambda a: (-len(a), a))


def diccionario_generado(objetivo, k, grado=GRADO):
    """EL DICCIONARIO QUE LA PUERTA ELIGE: el conjunto admisible maximal mas grande. Si hay empate
    de tamaño, el primero en orden alfabetico — una regla fija y declarada, para que la eleccion no
    sea mia. Vacio si no hay ninguno."""
    maximales = admisibles_maximales(objetivo, k, grado)
    return list(maximales[0]) if maximales else []


# ------------------------------------------------------------------------------ los mundos
def _integrar(f, x0, pasos=PASOS, dt=DT):
    """Punto medio. ESCRITO ASI A PROPOSITO: el estado vive SOLO dentro de la matriz y nunca en una
    variable que se asigne fuera del bucle y se pise dentro. LA PUERTA lo reprobo en la primera
    version de este archivo, con razon, y es el mismo arreglo que hubo que hacer en `simetria`."""
    X = np.empty((int(pasos), 2), dtype=float)
    X[0] = np.asarray(x0, dtype=float)
    for i in range(int(pasos) - 1):
        medio = X[i] + 0.5 * dt * f(X[i])
        X[i + 1] = X[i] + dt * f(medio)
    return X


def mundo(nombre, semilla, mu=MU):
    """Los dos sistemas. El primero necesita UNA constante dimensional; el segundo, DOS."""
    rng = np.random.default_rng(int(semilla))
    f = {
        "oscilador": lambda z: np.array([z[1], -z[0]]),
        "arrastre": lambda z: np.array([z[1], -z[0] - float(mu) * z[1] * z[1]]),
    }[nombre]
    X = _integrar(f, rng.uniform(-1.5, 1.5, 2))
    escala = float(np.std(X)) or 1.0
    return X + rng.normal(0, RUIDO_REL * escala, X.shape)


VERDADERO = {                        # verdad del simulador: sirve para JUZGAR, no entra al metodo
    "oscilador": {"dx/dt": ["v"], "dv/dt": ["x"]},
    "arrastre": {"dx/dt": ["v"], "dv/dt": ["v2", "x"]},
}


# --------------------------------------------------- la regla de decision de sindy4, enmascarada
def descubrir_con(X, columnas, dt=DT, semilla=28):
    """La regla de decision de `sindy4` sobre un SUBCONJUNTO de columnas. Todo lo que decide se
    IMPORTA de sindy4; aqui solo se eligen las columnas y se mantiene la del termino constante
    para que la linea base tonta del motor siga existiendo.

    `columnas` es un dict {objetivo: [nombres]}: la puerta dimensional es POR ECUACION, porque la
    dimension del objetivo es distinta en cada una."""
    largo = len(X)
    if largo < sindy4.MUESTRAS_MINIMAS:
        return None
    ventana = max(20, largo // 25)
    A, b = sindy3._sistema_debil(X, dt, ventana, max(1, ventana // 4))
    if A is None or len(A) < 12:
        return None
    indice = {n: i for i, n in enumerate(sindy3.NOMBRES)}
    ea = np.linalg.norm(A, axis=0); ea[ea == 0] = 1.0
    eb = np.linalg.norm(b, axis=0); eb[eb == 0] = 1.0
    A_s, b_s = A / ea, b / eb
    cp = sindy4._cp(A_s, b_s, 200, semilla)
    W_s = sindy4._ols(A_s, b_s)
    permitido = np.zeros_like(cp, dtype=bool)
    for j, objetivo in enumerate(("dx/dt", "dv/dt")):
        for nombre in columnas.get(objetivo, []):
            if nombre in indice:
                permitido[indice[nombre], j] = True
    soporte = (cp >= sindy4.PISO_CP) & (np.abs(W_s) >= sindy4.PISO_PESO) & permitido
    if soporte.sum() == 0 or not soporte.any(axis=0).all():
        return None
    corte = max(3, int(len(A) * sindy4.FRACCION_AJUSTE))
    gana, margenes = sindy4._gana_a_la_linea_base(A, b, soporte, corte)
    if not gana:
        return None
    return {"terminos": {obj: sorted(sindy3.NOMBRES[i] for i in range(len(sindy3.NOMBRES))
                                     if soporte[i, j])
                         for j, obj in enumerate(("dx/dt", "dv/dt"))},
            "margen_sobre_linea_base": margenes}


def es_la_ley(ley, sistema):
    if ley is None:
        return False
    return all(ley["terminos"].get(obj) == sorted(esperado)
               for obj, esperado in VERDADERO[sistema].items())


def diccionario_al_azar(semilla, tamaño):
    """LA LINEA BASE TONTA: un diccionario del mismo tamaño, al azar, con semilla declarada."""
    rng = np.random.default_rng(int(semilla) + 70000)
    nombres = [n for n in sindy3.NOMBRES if n != "1"]
    elegidos = list(rng.choice(nombres, size=min(int(tamaño), len(nombres)), replace=False))
    return {"dx/dt": elegidos, "dv/dt": elegidos}


def columnas_generadas(k):
    return {obj: diccionario_generado(obj, k) for obj in OBJETIVOS}


def columnas_a_mano():
    a_mano = [n for n in sindy3.NOMBRES if n != "1"]
    return {obj: list(a_mano) for obj in OBJETIVOS}


def probabilidad_del_azar(k=MINIMAS_A_FAVOR, n=len(SEMILLAS), p=0.5):
    """P(X >= k | n, p), exacta. Error nº26: un criterio de conteo sin potencia no se congela.
    El parametro `p` existe porque el brazo AL AZAR NO tiene nulo de media moneda: acierta 1 de
    cada 10, y evaluarlo contra 0.5 seria el nulo equivocado."""
    return float(sum(comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(k, n + 1)))


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(k=1):
    """La medida que las dos relaciones metamorficas mueven: el tamaño del mayor conjunto
    admisible para dv/dt con presupuesto k."""
    maximales = admisibles_maximales("dv/dt", int(round(float(k))))
    return float(len(maximales[0])) if maximales else 0.0


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **la puerta dimensional reproduce el calculo exacto que el
    banco hizo por fuerza bruta, y cambia cuando cambian las unidades?** Si no reproduce lo
    calculado, no puede opinar; si no cambia con las unidades, no esta leyendo las unidades."""
    fallos = []
    cero_dx = admisibles_maximales("dx/dt", 0)
    cero_dv = admisibles_maximales("dv/dt", 0)
    uno_dv = admisibles_maximales("dv/dt", 1)
    if cero_dx != [("v",)]:
        fallos.append(f"con k=0 el unico admisible de dx/dt deberia ser (v,) y sale {cero_dx}: la "
                      f"identidad cinematica es el control positivo de toda la cadena")
    if cero_dv != []:
        fallos.append(f"con k=0 dv/dt deberia estar VACIO y sale {cero_dv}: si algo es admisible "
                      f"sin postular constantes, el contador esta mal")
    multiples = [a for a in uno_dv if len(a) > 1]
    if multiples != [("v", "x")] and multiples != [("x", "v")]:
        fallos.append(f"con k=1 el unico admisible de dv/dt con mas de un termino deberia ser "
                      f"{{x, v}} y salen {multiples}")
    if _metodo_medir(k=2) <= _metodo_medir(k=1):
        fallos.append("subir el presupuesto NO agranda el conjunto admisible: 'rango <= k' es una "
                      "condicion mas debil cuanto mayor es k, asi que el contador esta mal")
    if not monomios():
        fallos.append("no hay ni un monomio que considerar: la puerta aprobaria sobre vacio")
    if "1" in [nombre_de(m) for m in monomios()]:
        fallos.append("el generador produce el termino constante: entra aparte, porque es la "
                      "linea base del motor y no un candidato")
    if not SEMILLAS:
        fallos.append("no hay ni una semilla que correr: el estudio aprobaria sobre nada")
    if probabilidad_del_azar() > 0.05:
        fallos.append(f"el criterio de conteo lo pasa el azar el {probabilidad_del_azar():.1%}")
    if sindy3.NOMBRES != ["1", "x", "v", "x2", "xv", "v2"]:
        fallos.append(f"el diccionario de sindy3 cambio y es {sindy3.NOMBRES}: el enmascarado de "
                      f"columnas apunta a los indices equivocados")
    return {"aprueba": not fallos, "fallos": fallos,
            "admisibles_dx_dt_k0": [list(a) for a in cero_dx],
            "admisibles_dv_dt_k0": [list(a) for a in cero_dv],
            "admisibles_dv_dt_k1": [list(a) for a in uno_dv],
            "probabilidad_del_azar": probabilidad_del_azar()}


def regla31(verbose=True):
    """LA REGLA 31 — pruebas sobre MI PROCEDIMIENTO, con exponentes y conjuntos hechos a mano."""
    fallos = []

    def caso(nombre, ok, extra=""):
        if verbose:
            print(f"  {'ok   ' if ok else 'FALLO'} {nombre}{('  -> ' + extra) if extra else ''}")
        if not ok:
            fallos.append(nombre)

    ficha = _metodo_sanidad()
    caso("la ficha de sanidad aprueba", ficha["aprueba"], "; ".join(ficha["fallos"]))

    # --- el rango exacto, por los dos lados
    caso("rango exacto: dos vectores colineales dan rango 1",
         rango_exacto([(0, 2), (0, 1)]) == 1)
    caso("rango exacto: dos vectores independientes dan rango 2",
         rango_exacto([(0, 2), (1, 2)]) == 2)
    caso("rango exacto: una lista vacia da rango 0, no un error",
         rango_exacto([]) == 0)
    caso("rango exacto: el vector nulo no aporta rango",
         rango_exacto([(0, 0), (0, 0)]) == 0)

    # --- control positivo: otros exponentes cambian el conjunto admisible
    guardados = dict(EXPONENTES)
    try:
        EXPONENTES["v"] = (1, -2)         # declarar v como si fuera una aceleracion
        otro = admisibles_maximales("dv/dt", 0)
        caso("control positivo: con v declarada como aceleracion, dv/dt admite {v} con k=0",
             otro == [("v",)], str(otro))
    finally:
        EXPONENTES.clear()
        EXPONENTES.update(guardados)
    caso("y al restaurar los exponentes, dv/dt vuelve a estar vacio con k=0",
         admisibles_maximales("dv/dt", 0) == [])

    # --- señuelo: lo que ya cuadra no necesita presupuesto
    caso("señuelo: un objetivo cuya dimension ya coincide con un monomio lo admite con k=0",
         admisibles_maximales("dx/dt", 0) == [("v",)],
         "si hiciera falta presupuesto para lo que ya cuadra, el contador esta mal")

    # --- la puerta no mira los datos
    texto = open(os.path.abspath(__file__), encoding="utf-8").read()
    cuerpo = texto.split("def es_admisible", 1)[1].split("\ndef ", 1)[0]
    caso("es_admisible no recibe ni usa los datos: solo exponentes y objetivo",
         all(t not in cuerpo for t in ("X", "sindy3", "sindy4", "np.")),
         "si mirara los datos podria elegir las columnas que mejor ajustan, y el estudio seria "
         "una tautologia")

    # --- el brazo al azar es realmente del mismo tamaño y realmente al azar
    gen = columnas_generadas(PRESUPUESTO)["dv/dt"]
    az1 = diccionario_al_azar(1, len(gen))["dv/dt"]
    az2 = diccionario_al_azar(2, len(gen))["dv/dt"]
    caso("el brazo AL AZAR tiene el mismo tamaño que el generado", len(az1) == len(gen),
         f"generado {gen} · azar {az1}")
    caso("y cambia con la semilla: no es una lista fija disfrazada de azar", az1 != az2,
         f"{az1} contra {az2}")
    caso("su probabilidad de acertar por casualidad esta calculada y es 1 de 10",
         abs(PROBABILIDAD_DEL_AZAR_CIEGO - 0.1) < 1e-12,
         f"{PROBABILIDAD_DEL_AZAR_CIEGO}")
    # los dos umbrales del criterio C, comprobados contra el nulo del que se derivan
    p_min = probabilidad_del_azar(MINIMO_QUE_NINGUN_SORTEO_ALCANZA, len(SEMILLAS),
                                  PROBABILIDAD_DEL_AZAR_CIEGO)
    p_max = probabilidad_del_azar(MAXIMO_QUE_UN_SORTEO_PUEDE_SACAR + 1, len(SEMILLAS),
                                  PROBABILIDAD_DEL_AZAR_CIEGO)
    caso("el minimo del criterio C es un conteo que ningun sorteo alcanza", p_min < 1e-5,
         f"P(X >= {MINIMO_QUE_NINGUN_SORTEO_ALCANZA} | 15, 0.1) = {p_min:.3e}")
    caso("y el maximo es uno que un sorteo supera por debajo del 5%", p_max < 0.05,
         f"P(X >= {MAXIMO_QUE_UN_SORTEO_PUEDE_SACAR + 1} | 15, 0.1) = {p_max:.3e}")
    caso("el criterio C no se mide contra media moneda, que seria el nulo equivocado",
         abs(probabilidad_del_azar(5, 15, 0.1) - probabilidad_del_azar(5, 15, 0.5)) > 0.5,
         "el azar de este rival acierta 1 de 10, no 1 de 2")

    # --- los dos sistemas son distintos y el segundo necesita dos constantes
    # ENMIENDA 1 — que el criterio A compare CONJUNTOS y no ORDEN, por los dos lados
    caso("un conjunto admisible se compara como CONJUNTO: {x,v} es {v,x}",
         {"x", "v"} == {"v", "x"})
    caso("y comparar por ORDEN los distingue, que es el defecto que la enmienda 1 arregla",
         ("x", "v") != ("v", "x"),
         "la primera corrida dio FALLO en A por esto y no por el generador")
    caso("pero comparar por conjunto NO borra una diferencia real de contenido",
         {"x", "v"} != {"x", "v2"},
         "si la enmienda hiciera pasar cualquier cosa, seria mover el criterio y no arreglarlo")

    caso("el oscilador y el arrastre NO son el mismo mundo",
         not np.allclose(mundo("oscilador", 607), mundo("arrastre", 607)))
    caso("la ley verdadera del arrastre NO es admisible con k=1",
         not es_admisible([{"x": 1, "v": 0}, {"x": 0, "v": 2}], "dv/dt", 1),
         "{x, v2} pide k=2, y por eso el presupuesto tiene un coste que medir")
    caso("y SI es admisible con k=2",
         es_admisible([{"x": 1, "v": 0}, {"x": 0, "v": 2}], "dv/dt", 2))

    # --- no toco lo sellado, y digo que esta sellado y que no
    import metodo                                                          # noqa: PLC0415
    sellos = json.load(open(metodo.SELLOS, encoding="utf-8")) if os.path.exists(metodo.SELLOS) else {}
    caso("los motores figuran SIN SELLO, porque lo estan",
         "huella" not in (sellos.get("sindy3") or {})
         and "huella" not in (sellos.get("sindy4") or {}),
         "LA PUERTA exige METODO en el paso 0 y los motores no lo declaran: son instrumentos")
    caso("y `unidades` y `simetria` siguen VIGENTES",
         all(metodo.huella(os.path.join(BASE, "codigo", f"{n}.py"))
             == (sellos.get(n) or {}).get("huella") for n in ("unidades", "simetria")))
    caso("el piso de CP y el tope se LEEN de sindy4, no se redefinen aqui",
         sindy4.PISO_CP == 3.0 and sindy4.TOPE_CONDICION == 1e6)

    if verbose:
        print(f"\nREGLA 31: {'TODO OK' if not fallos else str(len(fallos)) + ' FALLOS'}")
    return 1 if fallos else 0


# ------------------------------------------------------------------------------- el estudio
def analizar():
    gen1 = columnas_generadas(PRESUPUESTO)
    gen2 = columnas_generadas(PRESUPUESTO_ALTO)
    mano = columnas_a_mano()
    cuentas = {}
    for sistema in ("oscilador", "arrastre"):
        brazos = {"generado_k1": [], "generado_k2": [], "a_mano": [], "al_azar": []}
        for s in SEMILLAS:
            X = mundo(sistema, s)
            brazos["generado_k1"].append(es_la_ley(descubrir_con(X, gen1), sistema))
            brazos["generado_k2"].append(es_la_ley(descubrir_con(X, gen2), sistema))
            brazos["a_mano"].append(es_la_ley(descubrir_con(X, mano), sistema))
            azar = diccionario_al_azar(s, len(gen1["dv/dt"]))
            brazos["al_azar"].append(es_la_ley(descubrir_con(X, azar), sistema))
        cuentas[sistema] = {b: int(sum(v)) for b, v in brazos.items()}
        cuentas[sistema]["generado_gana_al_azar"] = int(sum(
            1 for a, z in zip(brazos["generado_k1"], brazos["al_azar"]) if a and not z))
        cuentas[sistema]["ninguno_de_los_dos"] = int(sum(
            1 for a, z in zip(brazos["generado_k1"], brazos["al_azar"]) if not a and not z))

    # el nulo: ruido puro y la trayectoria barajada
    nulo = {"ruido_puro": 0, "barajada": 0}
    for s in SEMILLAS:
        rng = np.random.default_rng(int(s) + 80000)
        if descubrir_con(rng.normal(size=(PASOS, 2)), gen1) is not None:
            nulo["ruido_puro"] += 1
        X = mundo("oscilador", s)
        if descubrir_con(X[rng.permutation(len(X))], gen1) is not None:
            nulo["barajada"] += 1
    return {"generado_k1": gen1, "generado_k2": gen2, "a_mano": mano,
            "cuentas": cuentas, "nulo": nulo}


def correr(salida=None, verbose=True):
    if regla31(verbose=False) != 0:
        print("LA REGLA 31 REPRUEBA: no se corre el estudio")
        return None
    m = analizar()
    osc, arr = m["cuentas"]["oscilador"], m["cuentas"]["arrastre"]
    n = len(SEMILLAS)

    # ENMIENDA 1 — EL CRITERIO A SE COMPARABA POR ORDEN Y EL PRERREGISTRO LO DECLARA POR CONJUNTO.
    # La primera corrida dio FALLO en A. El motivo NO era el generador: las tres condiciones se
    # cumplen. Era que yo codifique la tercera como `== [("v","x")]` —una tupla ORDENADA— cuando el
    # prerregistro la declara como «{x, v} como unico maximal de mas de un termino», que es un
    # CONJUNTO. El generador devuelve ("x","v"), el mismo conjunto en el otro orden.
    # ESTO TIENE LA FORMA DE UNA RACIONALIZACION y por eso se publican LAS DOS versiones: el
    # archivo de datos lleva la que FALLA y la que APRUEBA, y el acta lo marca como decision del
    # director. Lo que lo distingue de mover un umbral: el texto del prerregistro escribe `{x, v}`
    # con llaves de conjunto, y la ficha de sanidad de este mismo modulo —escrita ANTES de correr—
    # ya aceptaba los dos ordenes. Nada del CONTENIDO del criterio cambia.
    a_por_orden = bool(
        admisibles_maximales("dx/dt", 0) == [("v",)]
        and admisibles_maximales("dv/dt", 0) == []
        and [a for a in admisibles_maximales("dv/dt", 1) if len(a) > 1] == [("v", "x")])
    multi_k1 = [set(a) for a in admisibles_maximales("dv/dt", 1) if len(a) > 1]
    a_por_conjunto = bool(
        [set(a) for a in admisibles_maximales("dx/dt", 0)] == [{"v"}]
        and admisibles_maximales("dv/dt", 0) == []
        and multi_k1 == [{"x", "v"}])

    c = {
        "A_el_generador_reproduce_el_calculo_exacto": a_por_conjunto,
        "B_el_generado_no_cuesta_capacidad_en_el_oscilador": bool(
            osc["generado_k1"] >= osc["a_mano"]),
        # Las dos mitades se miden contra el nulo CORRECTO, p=1/10, y no contra media moneda. La
        # primera version de este criterio pedia que el generado le ganara al azar en 14 de 15, y
        # habria fallado por la SUERTE DEL RIVAL: el azar acierta 1 de cada 10, luego esperaria
        # ganar 1.5 semillas. Lo cazo la Regla 31 antes de correr. Ver prerregistro-68 seccion 6.
        "C_la_puerta_no_es_un_diccionario_pequeño_cualquiera": bool(
            osc["generado_k1"] >= MINIMO_QUE_NINGUN_SORTEO_ALCANZA
            and osc["al_azar"] <= MAXIMO_QUE_UN_SORTEO_PUEDE_SACAR),
        "D_el_presupuesto_cuesta_en_el_arrastre": bool(
            (n - arr["generado_k1"]) >= MINIMAS_A_FAVOR
            and arr["generado_k2"] >= arr["a_mano"]),
        "E_el_nulo_calla": bool(m["nulo"]["ruido_puro"] == 0 and m["nulo"]["barajada"] == 0),
    }
    aprueba = all(c.values())

    datos = {
        "prerregistro": 68, "semillas": list(SEMILLAS),
        "exponentes_declarados": {k: list(v) for k, v in EXPONENTES.items()},
        "dimensiones_de_los_objetivos": {k: list(v) for k, v in OBJETIVOS.items()},
        "presupuesto": PRESUPUESTO, "presupuesto_alto": PRESUPUESTO_ALTO,
        "mu_del_arrastre": MU, "grado": GRADO,
        "diccionario_generado_k1": m["generado_k1"],
        "diccionario_generado_k2": m["generado_k2"],
        "diccionario_a_mano": m["a_mano"],
        "admisibles_dx_dt_k0": [list(a) for a in admisibles_maximales("dx/dt", 0)],
        "admisibles_dv_dt_k0": [list(a) for a in admisibles_maximales("dv/dt", 0)],
        "admisibles_dv_dt_k1": [list(a) for a in admisibles_maximales("dv/dt", 1)],
        "admisibles_dv_dt_k2": [list(a) for a in admisibles_maximales("dv/dt", 2)],
        "aciertos_por_brazo": m["cuentas"], "nulo": m["nulo"],
        "minimas_a_favor": MINIMAS_A_FAVOR,
        "probabilidad_del_azar": probabilidad_del_azar(),
        "probabilidad_del_azar_ciego": PROBABILIDAD_DEL_AZAR_CIEGO,
        "minimo_que_ningun_sorteo_alcanza": MINIMO_QUE_NINGUN_SORTEO_ALCANZA,
        "maximo_que_un_sorteo_puede_sacar": MAXIMO_QUE_UN_SORTEO_PUEDE_SACAR,
        "p_de_que_un_sorteo_llegue_al_minimo": probabilidad_del_azar(
            MINIMO_QUE_NINGUN_SORTEO_ALCANZA, len(SEMILLAS), PROBABILIDAD_DEL_AZAR_CIEGO),
        "p_de_que_un_sorteo_pase_el_maximo": probabilidad_del_azar(
            MAXIMO_QUE_UN_SORTEO_PUEDE_SACAR + 1, len(SEMILLAS), PROBABILIDAD_DEL_AZAR_CIEGO),
        "criterios": c, "aprueba": aprueba,
        "enmienda_1_criterio_A": {
            "A_como_estaba_codificado_comparando_el_ORDEN": a_por_orden,
            "A_como_lo_declara_el_prerregistro_comparando_el_CONJUNTO": a_por_conjunto,
            "lo_que_devuelve_el_generador": [list(a) for a in admisibles_maximales("dv/dt", 1)
                                             if len(a) > 1],
            "lo_que_la_version_codificada_exigia": [["v", "x"]],
            "porque_no_es_mover_un_umbral": ("el prerregistro escribe {x, v} con llaves de "
                                             "conjunto, y la ficha de sanidad de este modulo, "
                                             "escrita antes de correr, ya aceptaba los dos "
                                             "ordenes. No cambia el contenido del criterio"),
        },
        # LO QUE SIGUE SIENDO UNA ELECCION MIA, y hay que nombrarlo: con k=1 hay CUATRO conjuntos
        # maximales para dx/dt y el modulo se queda con el primero en orden alfabetico. La regla es
        # fija y declarada, pero la elegi yo. Aqui no cambio nada —la ley verdadera de dx/dt es {v},
        # subconjunto de los cuatro— pero en otro sistema podria cambiar el resultado.
        "empates_de_la_puerta": {
            "dx/dt_k1": [list(a) for a in admisibles_maximales("dx/dt", 1)],
            "dv/dt_k1": [list(a) for a in admisibles_maximales("dv/dt", 1)],
            "regla_de_desempate": "el maximal mas grande; si empatan, el primero alfabeticamente",
        },
    }
    datos["veredicto"] = (
        (f"EL DICCIONARIO SE GENERA SIN QUE YO ELIJA NADA Y NO CUESTA CAPACIDAD — el generado con "
         f"un presupuesto de una constante acierta {osc['generado_k1']}/{n} en el oscilador contra "
         f"{osc['a_mano']}/{n} del diccionario que elegi a mano y {osc['al_azar']}/{n} del azar; y "
         f"con el presupuesto en uno el arrastre cuadratico queda prohibido "
         f"({arr['generado_k1']}/{n}) y con dos se recupera ({arr['generado_k2']}/{n})")
        if aprueba else
        ("NO SE SOSTIENE TAL CUAL — fallan: " + ", ".join(k for k, v in c.items() if not v)
         + f". Oscilador: generado {osc['generado_k1']}/{n}, a mano {osc['a_mano']}/{n}, azar "
           f"{osc['al_azar']}/{n}. Arrastre: k1 {arr['generado_k1']}/{n}, k2 "
           f"{arr['generado_k2']}/{n}, a mano {arr['a_mano']}/{n}"))

    if salida:
        ruta = os.path.join(BASE, salida)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    if verbose:
        print(f"\ndiccionario GENERADO con k={PRESUPUESTO}: {m['generado_k1']}")
        print(f"diccionario GENERADO con k={PRESUPUESTO_ALTO}: {m['generado_k2']}")
        print(f"diccionario A MANO: {m['a_mano']['dv/dt']}")
        for sistema, filas in m["cuentas"].items():
            print(f"  {sistema:>10}: " + " · ".join(f"{b} {v}/{n}" for b, v in filas.items()
                                                    if b.startswith(("gen", "a_m", "al_"))))
        print(f"  nulo: {m['nulo']}")
        for k, v in c.items():
            print(f"  {'ok   ' if v else 'FALLO'} {k}")
        print(f"\nVEREDICTO: {datos['veredicto']}")
    return datos


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Prerregistro 68: el diccionario generado")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--salida", default="resultados/p68-diccionario/medida.json")
    a = ap.parse_args()
    if a.regla31:
        sys.exit(regla31())
    correr(salida=a.salida)
