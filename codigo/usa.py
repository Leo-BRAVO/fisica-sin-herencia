# usa.py — ¿EXISTE EL INVARIANTE O LO USA EL PREDICTOR? La brecha de uso, con ablacion direccional
# y nulo emparejado en norma  (prerregistro-73, FIRMADO 11-dic-2026, bloque 6 de la HOJA-DE-RUTA-01).
#
# EL ESTUDIO QUE RESUCITA, Y LA PREGUNTA QUE CAMBIA. El INFORME-75 pregunto "¿existe un invariante
# en el latente?" y quedo DESCARTADO por su propio nulo: el barajado encontro invariantes en 4 de 15
# semillas, asi que el buscador los fabricaba. Aquel acta dejo escrito que lo demostrado NO era que
# no hubiera invariante, sino que ESA FORMA DE BUSCARLO no servia.
#
# La investigacion 02 señala por que la pregunta estaba mal planteada: en 12 modelos el invariante es
# decodificable con R2 = 1.00 y EN LA MITAD ES CAUSALMENTE INERTE. La decodificabilidad no predice
# nada; la BRECHA DE USO predice la exactitud fuera de distribucion. La pregunta correcta no es si la
# direccion existe: es si el predictor LA USA. Y eso se mide INTERVINIENDO.
#
# QUE SE IMPORTA Y NO SE COPIA. El mundo y su invariante verdadero salen de `simetria`, que esta
# SELLADO y no se edita: su `mundo("oscilador", semilla)` da cinco trayectorias del oscilador SIN
# amortiguamiento, y su INVARIANTE_CONOCIDO declara x^2 + v^2 como verdad del simulador para juzgar
# DESDE FUERA. Aqui no se escribe ninguna ecuacion de la fisica.
#
# POR QUE LA ELECCION DE "FUERA DE DISTRIBUCION" ES EXACTA Y NO UNA APROXIMACION. El oscilador sin
# amortiguamiento es LINEAL, asi que escalar una trayectoria por 2 da OTRA TRAYECTORIA VERDADERA del
# mismo sistema, con energia cuatro veces mayor y fuera del rango de entrenamiento. No hay que
# integrar nada nuevo ni escribir fisica nueva, y la Regla 31 lo comprueba: el residuo en
# diferencias finitas de 2X tiene que ser EXACTAMENTE el doble del de X.
#
# LO QUE NO SE AFIRMA, Y VA AQUI ARRIBA PORQUE LIMITA TODA LA LECTURA. EL SISTEMA ES LINEAL. Un
# predictor de UN PASO sobre un sistema lineal NO NECESITA representar la energia para acertar, asi
# que una brecha de uso pequeña es ESPERABLE. Lo que este estudio mide no es "el predictor deberia
# usar el invariante", sino SI LA BRECHA, GRANDE O PEQUEÑA, PREDICE LA DEGRADACION FUERA DE
# DISTRIBUCION. Confundir las dos cosas seria el error nº4.
#
# NO SE RECLAMA ORIGINALIDAD. La ablacion direccional con nulo emparejado en norma esta publicada y
# es de donde sale este diseño; la propia investigacion 02 la cita. Lo unico propio es aplicarla a
# nuestro montaje, y verificarlo es del bloque 10.

import os
import sys
import json
import argparse
from math import comb

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import simetria                                                            # noqa: E402

# QUE ESTUDIA ESTE MODULO: el PREDICTOR y lo que usa de su propio estado interno.
SUJETO = ("PREDICTOR",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# seis frescas: la mas alta usada antes en este repositorio es 947 (prerregistro-72)
SEMILLAS = (953, 967, 971, 977, 983, 991)
ANCHURAS = (16, 32)                   # dos, para que la variacion no sea solo de inicializacion
MODELOS = len(SEMILLAS) * len(ANCHURAS)   # doce
FRACCION = simetria.FRACCION_AJUSTE   # 0.7, leido de simetria y no redefinido aqui
DIRECCIONES_AL_AZAR = 20
SEMILLA_DE_LAS_DIRECCIONES = 10007
FACTOR_FUERA_DE_DISTRIBUCION = 2.0    # el sistema es LINEAL: 2X es otra trayectoria verdadera
EPOCAS = 300
PASO = 0.01                           # tasa de aprendizaje del descenso
R2_DECODIFICABLE = 0.9                # criterio A
MINIMOS_DE_DOCE = 10                  # P(X >= 10 | 12, 0.5) = 0.019287109375
BRECHA_INERTE = 0.05                  # criterio C, congelado antes de mirar
RHO_MINIMO = 0.6                      # criterio D1
PERMUTACIONES = 10000
SEMILLA_DE_LAS_PERMUTACIONES = 20011

# LA VERDAD DEL SIMULADOR, leida de `simetria` y NUNCA dada al predictor: x^2 + v^2.
INVARIANTE = simetria.INVARIANTE_CONOCIDO["oscilador"]

METODO = {
    "prerregistro": 73,
    "tipo_de_medida": "continua",   # R2, errores y correlaciones; los criterios A, B y C cuentan modelos
    "que_mide": ("si la direccion de las activaciones desde la que se decodifica el invariante "
                 "verdadero es CAUSALMENTE USADA por el predictor —sobrescribiendola y midiendo "
                 "cuanto empeora la prediccion, contra un nulo de direccion aleatoria emparejada "
                 "en norma— y si esa brecha de uso predice la degradacion fuera de distribucion "
                 "mejor que la simple decodificabilidad y mejor que el error dentro de distribucion"),
    "comparten_datos": {
        "hay": True,
        "porque": "la sonda, la ablacion, el nulo y la medida fuera de distribucion se calculan "
                  "sobre EL MISMO modelo entrenado y la MISMA escena, porque es la unica forma de "
                  "atribuir una diferencia a la direccion ablada y no al modelo. Lo que NO "
                  "comparte nada es: modelo con modelo, y el tramo de ajuste con el de juicio",
    },
    "linea_base": ("DOS, y las dos duras. (1) LA DIRECCION AL AZAR EMPAREJADA EN NORMA: veinte "
                   "direcciones unitarias, promediadas. Si ablar cualquier direccion daña igual, "
                   "la de la sonda no tiene nada especial. (2) EL ERROR DENTRO DE DISTRIBUCION "
                   "como predictor de la degradacion fuera: si ya la predice igual o mejor, la "
                   "brecha de uso no aporta nada y el aparato de ablacion sobra"),
    "formulas": [
        {"base": {"cuantas": 1}, "parametro": "cuantas", "factor": 20.0, "esperado": "baja",
         "porque": "EL ERROR ESTANDAR DEL PROMEDIO DE DIRECCIONES AL AZAR BAJA CON SU NUMERO. "
                   "Promediar veinte direcciones en vez de una reduce la dispersion del nulo: es "
                   "la ley de los grandes numeros, no una intuicion mia, y es exactamente la razon "
                   "por la que el nulo son veinte y no una. BASE 1 y NO 0: con cero direcciones no "
                   "hay nulo y su dispersion no esta definida — el descuido de multiplicar cero por "
                   "algo ya tumbo cuatro relaciones metamorficas en el bloque 3b"},
        {"base": {"cuantas": 20}, "parametro": "cuantas", "factor": 0.05, "esperado": "sube",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: una dispersion que solo "
                   "baja podria estar bajando por cualquier motivo. Volver a una sola direccion "
                   "tiene que SUBIR la dispersion del nulo, por la misma ley leida al reves"},
    ],
}


# ------------------------------------------------------------- los datos, y el fuera de distribucion
def datos(semilla):
    """El oscilador SIN amortiguamiento de `simetria`, que esta sellado. Cinco trayectorias."""
    return simetria.mundo("oscilador", semilla=int(semilla))


def pares(trayectorias, factor=1.0):
    """Pares (estado, estado siguiente), con CADA TRAYECTORIA LLEVADA A ENERGIA UNO antes de
    aplicar el factor.

    POR QUE LA NORMALIZACION, y la cazo mi propia ficha de sanidad en la primera version de este
    archivo: `simetria.mundo` sortea las condiciones iniciales en [-1.5, 1.5], asi que las cinco
    trayectorias tienen energias MUY DISTINTAS, y escalar el conjunto entero por 2 dejaba el
    'fuera de distribucion' SOLAPADO con el de dentro —la trayectoria mas floja escalada tenia
    menos energia que la mas fuerte sin escalar—. Entonces el criterio D no medira lo que dice.
    EL ARREGLO ES EXACTO Y NO UNA APROXIMACION: el oscilador sin amortiguamiento es LINEAL y su
    energia x^2+v^2 es constante a lo largo de la orbita, asi que dividir una trayectoria por la
    raiz de su energia da OTRA TRAYECTORIA VERDADERA, de energia uno. Con todas a energia uno,
    el factor 2 lleva a energia cuatro y los dos rangos quedan DISJUNTOS por construccion."""
    entradas, salidas = [], []
    for X in trayectorias:
        Y = np.asarray(X, dtype=float)
        energia = float(INVARIANTE["x2"] * Y[0, 0] ** 2 + INVARIANTE["v2"] * Y[0, 1] ** 2)
        Y = Y / np.sqrt(energia) if energia > 0 else Y
        Y = Y * float(factor)
        entradas.append(Y[:-1])
        salidas.append(Y[1:])
    return np.vstack(entradas), np.vstack(salidas)


def invariante_verdadero(E):
    """x^2 + v^2, con los coeficientes LEIDOS de `simetria.INVARIANTE_CONOCIDO`. Es verdad del
    simulador: sirve para JUZGAR desde fuera y NUNCA entra en el entrenamiento."""
    return INVARIANTE["x2"] * E[:, 0] ** 2 + INVARIANTE["v2"] * E[:, 1] ** 2


def corte(n):
    return int(n * FRACCION)


# ------------------------------------------------------------------------- el predictor
def inicializar(anchura, semilla):
    """Pesos iniciales de la red 2 -> h -> h -> 2. LA SEMILLA LOS CONTROLA, porque se usa aqui y
    no mas tarde: es el arreglo del error nº16, que en `ojos_keypoint` quedo publicado sin arreglar."""
    rng = np.random.default_rng(int(semilla))
    h = int(anchura)
    return {
        "W1": rng.normal(0, np.sqrt(2.0 / 2), (2, h)), "b1": np.zeros(h),
        "W2": rng.normal(0, np.sqrt(2.0 / h), (h, h)), "b2": np.zeros(h),
        "W3": rng.normal(0, np.sqrt(2.0 / h), (h, 2)), "b3": np.zeros(2),
    }


def adelante(p, E, direccion=None, media=None):
    """La pasada hacia delante. Si se da una direccion unitaria, SE SOBRESCRIBE su componente en la
    segunda capa oculta por la media declarada: a' = a - ((a.w) - media)*w. Eso es la ablacion."""
    h1 = np.maximum(E @ p["W1"] + p["b1"], 0.0)
    a = np.maximum(h1 @ p["W2"] + p["b2"], 0.0)
    if direccion is not None:
        proy = a @ direccion
        objetivo = float(np.mean(proy)) if media is None else float(media)
        a = a - np.outer(proy - objetivo, direccion)
    return a, a @ p["W3"] + p["b3"]


def entrenar(anchura, semilla, E, S, epocas=EPOCAS, paso=PASO):
    """Descenso por gradiente a mano sobre el error de prediccion del estado siguiente. EL
    PREDICTOR NO RECIBE EL INVARIANTE, ni la ecuacion, ni ninguna perdida propia: solo el error de
    prediccion. La Regla 31 lo comprueba leyendo este archivo."""
    p = inicializar(anchura, semilla)
    n = len(E)
    for _ in range(int(epocas)):
        h1 = np.maximum(E @ p["W1"] + p["b1"], 0.0)
        a = np.maximum(h1 @ p["W2"] + p["b2"], 0.0)
        pred = a @ p["W3"] + p["b3"]
        d = 2.0 * (pred - S) / n
        gW3, gb3 = a.T @ d, d.sum(0)
        da = (d @ p["W3"].T) * (a > 0)
        gW2, gb2 = h1.T @ da, da.sum(0)
        dh = (da @ p["W2"].T) * (h1 > 0)
        gW1, gb1 = E.T @ dh, dh.sum(0)
        for clave, grad in (("W1", gW1), ("b1", gb1), ("W2", gW2), ("b2", gb2),
                            ("W3", gW3), ("b3", gb3)):
            p[clave] = p[clave] - paso * grad
    return p


def error(p, E, S, direccion=None, media=None):
    return float(np.mean((adelante(p, E, direccion, media)[1] - S) ** 2))


# ------------------------------------------------------- la sonda, la ablacion y el nulo
def sonda(p, E, verdad):
    """DECODIFICABILIDAD: regresion LINEAL de las activaciones al invariante verdadero, FUERA DE
    MUESTRA. Lineal a proposito: si hiciera falta una red, el invariante no esta como direccion.
    Devuelve el R2 y la DIRECCION UNITARIA de los pesos."""
    a = adelante(p, E)[0]
    A = np.column_stack([a, np.ones(len(a))])
    c = corte(len(A))
    w, *_ = np.linalg.lstsq(A[:c], verdad[:c], rcond=None)
    pred, y = A[c:] @ w, verdad[c:]
    ss = float(((y - y.mean()) ** 2).sum())
    r2 = float(1.0 - ((y - pred) ** 2).sum() / ss) if ss > 0 else 0.0
    direccion = w[:-1]
    norma = float(np.linalg.norm(direccion))
    return r2, (direccion / norma if norma > 0 else direccion)


def direcciones_al_azar(anchura, cuantas=DIRECCIONES_AL_AZAR,
                        semilla=SEMILLA_DE_LAS_DIRECCIONES):
    """EL NULO EMPAREJADO EN NORMA: direcciones UNITARIAS, igual que la de la sonda, asi que la
    norma esta emparejada por construccion y no por un ajuste posterior."""
    rng = np.random.default_rng(int(semilla))
    V = rng.normal(size=(int(cuantas), int(anchura)))
    return V / np.linalg.norm(V, axis=1, keepdims=True)


def brecha_de_uso(p, E, S, direccion, anchura, cuantas=DIRECCIONES_AL_AZAR):
    """BRECHA DE USO = (daño de ablar la sonda - daño medio de ablar al azar) / error base."""
    c = corte(len(E))
    Ej, Sj = E[c:], S[c:]
    base = error(p, Ej, Sj)
    con_sonda = error(p, Ej, Sj, direccion=direccion)
    al_azar = [error(p, Ej, Sj, direccion=d)
               for d in direcciones_al_azar(anchura, cuantas)]
    if base <= 0:
        return 0.0, base, con_sonda, float(np.mean(al_azar)), float(np.std(al_azar))
    brecha = (con_sonda - float(np.mean(al_azar))) / base
    return brecha, base, con_sonda, float(np.mean(al_azar)), float(np.std(al_azar))


# --------------------------------------------------------------- correlaciones y su nulo
def spearman(xs, ys):
    """Spearman con EMPATES A RANGO MEDIO. El bloque 5 me enseño por que: argsort(argsort(v))
    reparte rangos distintos a valores iguales y una serie plana saldria monotona."""
    def rangos(v):
        v = np.asarray(v, dtype=float)
        orden = np.argsort(v, kind="stable")
        crudo = np.empty(len(v), dtype=float)
        crudo[orden] = np.arange(len(v), dtype=float)
        for valor in np.unique(v):
            donde = (v == valor)
            crudo[donde] = crudo[donde].mean()
        return crudo
    a, b = rangos(xs), rangos(ys)
    a, b = a - a.mean(), b - b.mean()
    den = float(np.sqrt((a ** 2).sum() * (b ** 2).sum()))
    return float((a * b).sum() / den) if den > 0 else 0.0


def nulo_por_permutacion(xs, ys, veces=PERMUTACIONES,
                         semilla=SEMILLA_DE_LAS_PERMUTACIONES):
    """CON DOCE PUNTOS UNA RHO GRANDE POR CASUALIDAD ES PERFECTAMENTE POSIBLE, asi que el nulo se
    CALCULA: se permutan las etiquetas y se cuenta cuantas veces el azar alcanza lo observado."""
    rho = spearman(xs, ys)
    rng = np.random.default_rng(int(semilla))
    y = np.asarray(ys, dtype=float)
    alcanzan = sum(1 for _ in range(int(veces))
                   if spearman(xs, rng.permutation(y)) >= rho)
    return rho, float(alcanzan) / float(veces)


def probabilidad_al_menos(k, n, p=0.5):
    return float(sum(comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(k, n + 1)))


# ---------------------------------------------------------------------------- la medida
def un_modelo(anchura, semilla, cuantas=DIRECCIONES_AL_AZAR):
    """Un modelo: entrenar, sondear, ablar, nulo, y medir fuera de distribucion."""
    tray = datos(semilla)
    E, S = pares(tray, 1.0)
    c = corte(len(E))
    p = entrenar(anchura, semilla, E[:c], S[:c])
    verdad = invariante_verdadero(E)
    r2, direccion = sonda(p, E, verdad)
    brecha, base, con_sonda, azar, azar_sd = brecha_de_uso(p, E, S, direccion, anchura, cuantas)
    Ef, Sf = pares(tray, FACTOR_FUERA_DE_DISTRIBUCION)
    fuera = error(p, Ef[c:], Sf[c:])
    return {
        "anchura": int(anchura), "semilla": int(semilla),
        "r2_de_la_sonda": round(r2, 6),
        "error_dentro": base, "error_al_ablar_la_sonda": con_sonda,
        "error_al_ablar_al_azar": azar, "dispersion_del_nulo": azar_sd,
        "brecha_de_uso": brecha,
        "la_sonda_daña_mas_que_el_azar": bool(con_sonda > azar),
        "error_fuera": fuera,
        "degradacion_fuera": fuera / base if base > 0 else float("inf"),
        "decodificable_e_inerte": bool(r2 >= R2_DECODIFICABLE and brecha <= BRECHA_INERTE),
    }


# ------------------- ENMIENDA 1: el diagnostico del abandono, medido DESPUES y reproducible
# NO RESCATA NADA Y NO CAMBIA NINGUN CRITERIO. El estudio queda ABANDONADO por su condicion de
# abandono (0 de 12 decodifican). Esto mide POR QUE, para que el acta no tenga que citar numeros de
# un guion de usar y tirar: el acta cita el archivo de datos, y `actas.py` comprueba cada cifra
# contra el. Se añade al modulo, como se hizo en el INFORME-78 y el 81, y LA PUERTA se vuelve a
# correr en el mismo commit (error nº24).
def diagnostico_del_abandono():
    """Por que la sonda no tenia nada que decodificar, con los numeros que el acta cita."""
    tray = datos(SEMILLAS[0])
    crudas = [np.asarray(X, dtype=float) for X in tray]
    energias = [float(invariante_verdadero(X[:1])[0]) for X in crudas]
    sin_normalizar = invariante_verdadero(np.vstack([X[:-1] for X in crudas]))
    dentro = invariante_verdadero(pares(tray, 1.0)[0])
    fuera = invariante_verdadero(pares(tray, FACTOR_FUERA_DE_DISTRIBUCION)[0])

    def resumen(v):
        escala = float(np.max(np.abs(v))) or 1.0
        return {"minimo": float(np.min(v)), "maximo": float(np.max(v)),
                "media": float(np.mean(v)), "desviacion": float(np.std(v)),
                "rango_relativo": float(np.max(v) - np.min(v)) / escala}

    razon = max(energias) / min(energias)
    return {
        "energia_de_cada_trayectoria_sin_normalizar": energias,
        "sin_normalizar": resumen(sin_normalizar),
        "dentro_tras_normalizar": resumen(dentro),
        "fuera_tras_normalizar": resumen(fuera),
        "razon_maxima_sobre_minima_de_la_energia": razon,
        "factor_minimo_para_que_el_fuera_sea_disjunto": float(np.sqrt(razon)),
        "factor_que_congele": FACTOR_FUERA_DE_DISTRIBUCION,
        "el_factor_congelado_era_suficiente": bool(FACTOR_FUERA_DE_DISTRIBUCION ** 2
                                                   * min(energias) > max(energias)),
        "la_desigualdad": "el fuera de distribucion es disjunto si y solo si f^2 * min(E) > max(E)",
        "por_eso_la_sonda_no_decodifica": ("tras normalizar, el invariante es CONSTANTE en todo el "
                                           "entrenamiento, asi que su suma de cuadrados centrada "
                                           "es cero y el R2 fuera de muestra sale negativo "
                                           "ajustando ruido numerico"),
    }


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(cuantas=1):
    """La medida que las dos relaciones metamorficas mueven: la DISPERSION del nulo de direcciones
    al azar sobre un modelo fijo. Promediar mas direcciones reduce la dispersion del promedio."""
    n = max(1, int(round(float(cuantas))))
    tray = datos(SEMILLAS[0])
    E, S = pares(tray, 1.0)
    c = corte(len(E))
    p = entrenar(ANCHURAS[0], SEMILLAS[0], E[:c], S[:c], epocas=30)
    Ej, Sj = E[c:], S[c:]
    rng = np.random.default_rng(SEMILLA_DE_LAS_DIRECCIONES)
    promedios = []
    for _ in range(12):
        V = rng.normal(size=(n, ANCHURAS[0]))
        V = V / np.linalg.norm(V, axis=1, keepdims=True)
        promedios.append(float(np.mean([error(p, Ej, Sj, direccion=d) for d in V])))
    return float(np.std(promedios))


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **el mundo es el que digo, 2X es una trayectoria verdadera,
    las direcciones del nulo son unitarias como la de la sonda, y la ablacion hace algo?** Lo que
    esta ficha NO comprueba, y no es un olvido: ningun R2 de la sonda ni ninguna brecha. Esos son
    los criterios A a E, es decir lo que el estudio existe para medir; exigirlos aqui los volveria
    tautologicos (error nº4)."""
    fallos = []
    if not SEMILLAS or not ANCHURAS:
        fallos.append("alguna de las listas declaradas esta vacia: un barrido sobre vacio no mide "
                      "nada y aprobaria en verde")
    if MODELOS != 12:
        fallos.append(f"salen {MODELOS} modelos y el prerregistro-73 declara doce")
    if INVARIANTE is None or sorted(INVARIANTE) != ["v2", "x2"]:
        fallos.append(f"el invariante leido de simetria no es x^2+v^2: {INVARIANTE}")
    # 2X es una trayectoria VERDADERA porque el sistema es LINEAL: el residuo se dobla exacto
    X = np.asarray(datos(SEMILLAS[0])[0], dtype=float)
    r1 = X[1:] - X[:-1]
    r2x = (2.0 * X)[1:] - (2.0 * X)[:-1]
    if not np.allclose(r2x, 2.0 * r1, rtol=0, atol=1e-12):
        fallos.append("escalar la trayectoria por 2 NO dobla exactamente el residuo: entonces el "
                      "sistema no es lineal y '2X es otra trayectoria verdadera' es falso")
    # el fuera de distribucion esta DE VERDAD fuera
    E1 = pares(datos(SEMILLAS[0]), 1.0)[0]
    E2 = pares(datos(SEMILLAS[0]), FACTOR_FUERA_DE_DISTRIBUCION)[0]
    if invariante_verdadero(E2).min() < invariante_verdadero(E1).max():
        fallos.append("el rango de energia de 'fuera de distribucion' se solapa con el de dentro: "
                      "entonces no esta fuera y el criterio D no mide lo que dice")
    # el nulo esta emparejado en norma POR CONSTRUCCION
    V = direcciones_al_azar(ANCHURAS[0])
    if V.shape != (DIRECCIONES_AL_AZAR, ANCHURAS[0]):
        fallos.append(f"el nulo tiene forma {V.shape} y deberia tener "
                      f"({DIRECCIONES_AL_AZAR}, {ANCHURAS[0]})")
    if not np.allclose(np.linalg.norm(V, axis=1), 1.0, atol=1e-12):
        fallos.append("las direcciones del nulo NO son unitarias: entonces la norma no esta "
                      "emparejada y la comparacion con la sonda no vale")
    # la ablacion hace algo, y ablar la direccion nula no hace nada
    tray = datos(SEMILLAS[0])
    E, S = pares(tray, 1.0)
    c = corte(len(E))
    p = entrenar(ANCHURAS[0], SEMILLAS[0], E[:c], S[:c], epocas=30)
    d = V[0]
    if abs(error(p, E[c:], S[c:], direccion=d) - error(p, E[c:], S[c:])) < 1e-15:
        fallos.append("ablar una direccion NO cambia el error en absoluto: la intervencion no "
                      "interviene y todos los criterios medirian cero")
    cero = np.zeros(ANCHURAS[0])
    if abs(error(p, E[c:], S[c:], direccion=cero) - error(p, E[c:], S[c:])) > 1e-12:
        fallos.append("ablar la direccion CERO cambia el error: la ablacion esta tocando algo que "
                      "no deberia")
    if _metodo_medir(cuantas=20) >= _metodo_medir(cuantas=1):
        fallos.append("promediar veinte direcciones NO reduce la dispersion del nulo: entonces el "
                      "nulo de veinte no es mejor que el de una y la ley de los grandes numeros "
                      "esta mal aplicada")
    return {"aprueba": not fallos, "fallos": fallos,
            "nota": "la ficha comprueba el MECANISMO —el mundo, la linealidad que justifica el "
                    "fuera de distribucion, el emparejado en norma del nulo y que la ablacion "
                    "intervenga—, NO las tasas, que son el resultado que el estudio existe para "
                    "medir"}


def regla31(verbose=True):
    """LA REGLA 31 — cada pieza por los DOS lados, y el cortafuegos que importa: el predictor no
    recibe el invariante en ninguna parte."""
    fallos = []

    def caso(nombre, condicion):
        if not condicion:
            fallos.append(nombre)
        if verbose:
            print(f"  {'ok  ' if condicion else 'FALLO'} {nombre}")

    # --- EL CORTAFUEGOS: ni el invariante ni la ecuacion entran en el entrenamiento
    import disciplina as D
    fuente = open(os.path.abspath(__file__), encoding="utf-8").read()
    for nombre in ("entrenar", "inicializar", "adelante"):
        cuerpo = D._sin_prosa(fuente.split(f"def {nombre}(")[1].split("\ndef ")[0])
        caso(f"cortafuegos: {nombre}() no menciona el invariante",
             "INVARIANTE" not in cuerpo and "invariante" not in cuerpo)
    cuerpo_entrenar = D._sin_prosa(fuente.split("def entrenar(")[1].split("\ndef ")[0])
    caso("cortafuegos: entrenar() solo recibe (E, S) — ni una perdida propia ni la verdad",
         "verdad" not in cuerpo_entrenar and "simetria" not in cuerpo_entrenar)
    # LAS DOS AGUJAS SE ARMAN EN TIEMPO DE EJECUCION. Es la cuarta vez hoy que un detector de prosa
    # se caza a si mismo: escrita entera, la propia linea de la prueba contiene el patron. La
    # leccion del error nº31 sigue siendo estrechar el alcance, nunca lo que deja pasar — y por eso
    # debajo hay un caso que comprueba que las dos agujas SI casan cuando el patron esta de verdad.
    aguja = "def " + "mundo("
    aguja_seno = "np" + ".sin("
    caso("cortafuegos: este modulo NO reimplementa el mundo ni su ecuacion",
         aguja not in fuente and aguja_seno not in fuente)
    caso("cortafuegos: las dos agujas SI casan cuando el patron esta de verdad",
         aguja in (aguja + "n, s): pass") and aguja_seno in ("x = " + aguja_seno + "t)"))

    # --- LA LINEALIDAD que justifica el fuera de distribucion, por los dos lados
    X = np.asarray(datos(SEMILLAS[0])[0], dtype=float)
    r1 = X[1:] - X[:-1]
    caso("linealidad: escalar por 2 dobla EXACTAMENTE el residuo — 2X es otra trayectoria verdadera",
         np.allclose((2.0 * X)[1:] - (2.0 * X)[:-1], 2.0 * r1, rtol=0, atol=1e-12))
    caso("linealidad: escalar por 2 NO deja el residuo igual — si lo dejara, 2X no seria otro mundo",
         not np.allclose((2.0 * X)[1:] - (2.0 * X)[:-1], r1, rtol=0, atol=1e-12))
    E1 = pares(datos(SEMILLAS[0]), 1.0)[0]
    E2 = pares(datos(SEMILLAS[0]), FACTOR_FUERA_DE_DISTRIBUCION)[0]
    caso("fuera: la energia minima de FUERA supera la maxima de DENTRO — esta fuera de verdad",
         invariante_verdadero(E2).min() > invariante_verdadero(E1).max())

    # --- EL NULO EMPAREJADO EN NORMA, por los dos lados
    V = direcciones_al_azar(ANCHURAS[0])
    caso("nulo: las veinte direcciones son UNITARIAS",
         np.allclose(np.linalg.norm(V, axis=1), 1.0, atol=1e-12))
    caso("nulo: son veinte distintas y no la misma repetida",
         len({tuple(np.round(v, 9)) for v in V}) == DIRECCIONES_AL_AZAR)
    caso("nulo: con la misma semilla salen las mismas direcciones",
         np.array_equal(direcciones_al_azar(ANCHURAS[0]), direcciones_al_azar(ANCHURAS[0])))
    caso("nulo: con otra semilla salen OTRAS — si no, la semilla no controla nada",
         not np.array_equal(direcciones_al_azar(ANCHURAS[0]),
                            direcciones_al_azar(ANCHURAS[0], semilla=99999)))

    # --- LA ABLACION, por los dos lados
    tray = datos(SEMILLAS[0])
    E, S = pares(tray, 1.0)
    c = corte(len(E))
    p = entrenar(ANCHURAS[0], SEMILLAS[0], E[:c], S[:c], epocas=30)
    base = error(p, E[c:], S[c:])
    caso("ablacion: ablar la direccion CERO no cambia nada",
         abs(error(p, E[c:], S[c:], direccion=np.zeros(ANCHURAS[0])) - base) < 1e-12)
    caso("ablacion: ablar una direccion unitaria SI cambia el error",
         abs(error(p, E[c:], S[c:], direccion=V[0]) - base) > 1e-15)
    a_sin = adelante(p, E[c:])[0]
    a_con = adelante(p, E[c:], direccion=V[0])[0]
    caso("ablacion: deja la componente a lo largo de la direccion CONSTANTE — eso es sobrescribir "
         "por la media, no poner a cero",
         float(np.std(a_con @ V[0])) < 1e-10 < float(np.std(a_sin @ V[0])))
    caso("ablacion: NO toca lo ortogonal a la direccion",
         np.allclose(a_sin - np.outer(a_sin @ V[0], V[0]),
                     a_con - np.outer(a_con @ V[0], V[0]), atol=1e-10))

    # --- SPEARMAN y su nulo, por los dos lados
    caso("spearman: creciente da 1.0", abs(spearman([1, 2, 3, 4], [1, 2, 3, 4]) - 1) < 1e-9)
    caso("spearman: decreciente da -1.0", abs(spearman([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-9)
    caso("spearman: una serie PLANA da 0 — los empates van a rango medio (leccion del bloque 5)",
         spearman([1, 2, 3], [5, 5, 5]) == 0.0)
    rho_perf, p_perf = nulo_por_permutacion(list(range(12)), list(range(12)), veces=200)
    caso("nulo por permutacion: con una relacion perfecta el azar casi nunca la alcanza",
         rho_perf > 0.99 and p_perf < 0.02)
    rho_nula, p_nula = nulo_por_permutacion(list(range(12)), [0] * 12, veces=200)
    caso("nulo por permutacion: sin relacion el azar la alcanza casi siempre",
         abs(rho_nula) < 1e-9 and p_nula > 0.5)

    # --- LAS PROBABILIDADES (error nº26)
    caso("azar: P(X >= 10 | 12, 0.5) es 0.019287109375",
         abs(probabilidad_al_menos(MINIMOS_DE_DOCE, MODELOS) - 0.019287109375) < 1e-12)
    caso("azar: '8 de 12' da 0.19 y NO estaria listo — por eso el criterio pide 10",
         probabilidad_al_menos(8, 12) > 0.05)

    # --- LA FICHA
    caso("ficha: la ficha de sanidad aprueba", _metodo_sanidad()["aprueba"])

    if verbose:
        print(f"\nREGLA 31 de usa: {'APRUEBA' if not fallos else f'{len(fallos)} FALLOS'}")
    return len(fallos)


def medir(salida=None):
    """LOS CINCO CRITERIOS DEL PRERREGISTRO-73, medidos y escritos."""
    modelos = [un_modelo(h, s) for h in ANCHURAS for s in SEMILLAS]

    decodificables = sum(1 for m in modelos if m["r2_de_la_sonda"] >= R2_DECODIFICABLE)
    daña_mas = sum(1 for m in modelos if m["la_sonda_daña_mas_que_el_azar"])
    inertes = [m for m in modelos if m["decodificable_e_inerte"]]

    brechas = [m["brecha_de_uso"] for m in modelos]
    r2s = [m["r2_de_la_sonda"] for m in modelos]
    dentro = [m["error_dentro"] for m in modelos]
    fuera = [m["degradacion_fuera"] for m in modelos]

    rho_brecha, p_brecha = nulo_por_permutacion(brechas, fuera)
    rho_r2, p_r2 = nulo_por_permutacion(r2s, fuera)
    rho_dentro, p_dentro = nulo_por_permutacion(dentro, fuera)

    datos_salida = {
        "prerregistro": 73,
        "semillas": list(SEMILLAS), "anchuras": list(ANCHURAS), "modelos": MODELOS,
        "direcciones_al_azar": DIRECCIONES_AL_AZAR,
        "factor_fuera_de_distribucion": FACTOR_FUERA_DE_DISTRIBUCION,
        "r2_decodificable": R2_DECODIFICABLE, "brecha_inerte": BRECHA_INERTE,
        "rho_minimo": RHO_MINIMO, "permutaciones": PERMUTACIONES,
        "por_modelo": modelos,
        "A_modelos_decodificables_de_12": decodificables,
        "A_aprueba": decodificables >= MINIMOS_DE_DOCE,
        "B_modelos_en_que_la_sonda_daña_mas_de_12": daña_mas,
        "B_aprueba": daña_mas >= MINIMOS_DE_DOCE,
        "C_modelos_decodificables_e_inertes": len(inertes),
        "C_aprueba": len(inertes) >= 1,
        "C_cuales": [{"anchura": m["anchura"], "semilla": m["semilla"],
                      "r2": m["r2_de_la_sonda"], "brecha": m["brecha_de_uso"]} for m in inertes],
        "D1_rho_brecha_contra_fuera": rho_brecha,
        "D1_p_por_permutacion": p_brecha,
        "D1_aprueba": rho_brecha >= RHO_MINIMO,
        "D2_rho_decodificabilidad_contra_fuera": rho_r2,
        "D2_p_por_permutacion": p_r2,
        "D2_aprueba": abs(rho_r2) < rho_brecha,
        "E_rho_error_dentro_contra_fuera": rho_dentro,
        "E_p_por_permutacion": p_dentro,
        "E_aprueba": rho_brecha > rho_dentro,
        "abandono_se_declara": decodificables < MINIMOS_DE_DOCE,
        "probabilidad_de_10_de_12": probabilidad_al_menos(MINIMOS_DE_DOCE, MODELOS),
        "lo_que_no_se_afirma": ("EL SISTEMA ES LINEAL: un predictor de un paso no necesita "
                                "representar la energia para acertar, asi que una brecha pequeña "
                                "es ESPERABLE. Lo que se mide no es que el predictor deba usar el "
                                "invariante, sino si la brecha predice la degradacion fuera de "
                                "distribucion. Doce modelos son pocos para una correlacion, y por "
                                "eso cada rho lleva su nulo por permutacion"),
        "ENMIENDA_1_diagnostico_del_abandono": diagnostico_del_abandono(),
        "nodos_con_experimento_fisico_propio": "0 de 4",
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos_salida, f, indent=2, ensure_ascii=False)
    return datos_salida


def main():
    ap = argparse.ArgumentParser(description="¿existe el invariante o lo usa? (prerregistro-73)")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.regla31:
        return 1 if regla31() else 0
    if args.medir:
        d = medir(args.salida)
        print(json.dumps({k: v for k, v in d.items() if k != "por_modelo"},
                         indent=2, ensure_ascii=False))
        return 0
    return 1 if regla31(verbose=False) else 0


if __name__ == "__main__":
    sys.exit(main())
