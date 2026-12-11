# cp.py — LA CURVA DE RECUPERACION FRENTE AL PISO DE CP, Y EL SEGUNDO ESTADISTICO QUE YA PAGAMOS
# (prerregistro-70, FIRMADO 11-dic-2026, bloque 4 de la HOJA-DE-RUTA-01).
#
# EL ERROR MIO QUE ABRE ESTE BLOQUE. El prerregistro 47 §2.1 escribio que con la Presencia de
# Coeficiente "un peso solo entra si esta a TRES DESVIACIONES O MAS DE CERO". Esa frase es mas de lo
# que la evidencia sostiene. "Tres desviaciones" invoca una distribucion de muestreo con nulo
# conocido —la regla de las tres sigmas de una normal— y el cociente entre la media y la desviacion
# de un bootstrap NO ES ESE ESTADISTICO: no tiene nulo conocido, no es una t, y crece con cualquier
# cosa que reduzca la dispersion entre remuestreos, la degeneracion incluida. El piso 3.0 es una
# CONVENCION. El trabajo que propone el nombre usa 0.3-0.4 y sus autores admiten que no es
# principiado.
#
# Y YA TENIAMOS UN DATO PROPIO EN CONTRA: el INFORME-58 midio que el amortiguamiento VERDADERO del
# oscilador tiene CP 2.5, justo por debajo del piso. El piso de 3.0 tira un termino real. Ese acta
# dijo "no se afirma que el piso de 3.0 sea correcto", pero nadie midio la curva.
#
# QUE SE IMPORTA Y NO SE COPIA. `sindy4.descubrir` YA ACEPTA `piso_cp` como argumento, asi que la
# curva se mide SOBRE EL MOTOR DE VERDAD y no sobre una copia mia. Para los otros dos brazos se
# reusan sus propias piezas —_escalas, _ols, _gana_a_la_linea_base, PISO_PESO, FRACCION_AJUSTE,
# TOPE_CONDICION— y la forma debil de `sindy3`, de modo que LA UNICA DIFERENCIA ENTRE LOS TRES
# BRAZOS SEA LA REGLA DE SELECCION. Si copiara la regla de decision, cualquier diferencia podria
# venir de la copia. Los sistemas salen de `escala`, que ESTA SELLADO y no se edita.
#
# EL SEGUNDO ESTADISTICO, Y POR QUE NO CUESTA NADA. La frecuencia de inclusion es la fraccion de los
# 200 remuestreos en que |peso| >= PISO_PESO. Sale del MISMO bootstrap que CP: hoy se computa y se
# tira. No es circular porque no mira CP en ninguna parte, y la Regla 31 lo comprueba leyendo el
# propio codigo de este archivo.
#
# LO QUE ESTE MODULO NO PUEDE HACER. Mover PISO_CP en sindy4.py es cambiar un umbral prerregistrado
# despues de ver datos, y eso esta RESERVADO AL DIRECTOR. Aqui se reporta la curva y nada mas.
#
# NO SE RECLAMA ORIGINALIDAD. La seleccion por estabilidad con frecuencia de inclusion esta
# publicada desde hace mas de una decada, y una curva de recuperacion frente a un umbral es lo que
# haria cualquiera. Lo unico que este bloque reclama es haber medido el defecto de NUESTRO corte.

import os
import sys
import json
import argparse
from math import comb

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import escala                                                              # noqa: E402
import sindy3                                                              # noqa: E402
import sindy4                                                              # noqa: E402

# QUE ESTUDIA ESTE MODULO: la REGLA DE SELECCION del motor, no el organismo.
SUJETO = ("MOTOR",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# quince frescas: la mas alta usada antes en este repositorio es 701 (prerregistro-69)
SEMILLAS = (709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 809, 811)
RUIDOS = (0.002, 0.01, 0.05)          # el de la casa, cinco veces, veinticinco veces
RUIDO_FACIL = 0.002
RUIDO_DURO = 0.05
REJILLA_CP = (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0)
PISO_DE_LA_CASA = 3.0                 # el que sindy4 lleva congelado desde el prerregistro-47
PISO_RIVAL = 2.0                      # el del criterio A: por debajo del CP 2.5 del INFORME-58
UMBRAL_FRECUENCIA = 0.8
REMUESTREOS = 200
SEMILLA_BOOTSTRAP = 28                # la misma que sindy4 usa por omision, para no mover eso

MINIMO_A_FAVOR = 12                   # P(X >= 12 | 15, 0.5) = 0.017578125
MAXIMO_DEL_TONTO = 3                  # P(X <=  3 | 15, 0.5) = 0.017578125
DIFERENCIA_MINIMA_EN_LA_CURVA = 4     # criterios A y B1, en semillas de 15
NIVELES_MINIMOS_EN_EL_INFORME = 8     # criterio E: se reporta curva, no corte
MINIMO_PARA_NO_ABANDONAR = 3          # si nadie pasa de 3 de 15 en el caso facil, se para

# LA VERDAD DEL SIMULADOR: sirve para JUZGAR, NUNCA entra en ninguna de las tres reglas.
VERDADERO = {
    "oscilador": {"dx/dt": ["v"], "dv/dt": ["v", "x"]},          # dv/dt = -0.9x - 0.05v
    "caida_con_roce": {"dx/dt": ["v"], "dv/dt": ["1", "v"]},     # dv/dt = 1.0 - 0.35v
}
# EL REGALO AL BRAZO TONTO: se le dice CUANTOS terminos buscar, que es justo lo que los dos
# estadisticos tienen que averiguar solos. Tonto y FAVORECIDO, a proposito.
K_DE_REGALO = {s: {eq: len(t) for eq, t in d.items()} for s, d in VERDADERO.items()}

METODO = {
    "prerregistro": 70,
    "tipo_de_medida": "umbral",   # cada corrida recupera la ley exacta o no: decision binaria
    "que_mide": ("como cambia la recuperacion EXACTA de la ley cuando se mueve el piso de CP a lo "
                 "largo de once niveles, en dos sistemas y tres niveles de ruido; si la frecuencia "
                 "de inclusion del bootstrap —que ya se calcula y se tira— aporta algo que CP no "
                 "da o es una copia suya; y si cualquiera de los dos le gana a una linea base "
                 "tonta a la que se le regala el numero de terminos de la ley verdadera"),
    "comparten_datos": {
        "hay": True,
        "porque": "los TRES BRAZOS y los ONCE niveles de CP corren sobre la MISMA trayectoria de "
                  "cada (sistema, semilla, ruido), porque es la unica forma de atribuir una "
                  "diferencia a la regla de seleccion y no a los datos. Lo que NO comparte nada "
                  "es: semilla con semilla, sistema con sistema, y nivel de ruido con nivel de "
                  "ruido",
    },
    "linea_base": ("quedarse con los k terminos de MAYOR MAGNITUD absoluta, con k = el numero de "
                   "terminos de la ley verdadera DADO DE REGALO. No mira consistencia ninguna y "
                   "sabe cuantos terminos buscar: si aun asi empata, ni CP ni la frecuencia de "
                   "inclusion compran nada"),
    "formulas": [
        {"base": {"k": 1}, "parametro": "k", "factor": 2.0, "esperado": 2.0,
         "porque": "EL BRAZO DE MAGNITUD SELECCIONA EXACTAMENTE k TERMINOS POR ECUACION, asi que "
                   "con dos ecuaciones el recuento es 2k y doblar k dobla la lectura. Es "
                   "aritmetica, no una intuicion mia, y comprueba lo que de verdad importa del "
                   "rival: que el regalo que se le hace sea el que digo que se le hace. Un rival "
                   "que en silencio tomara mas terminos de los declarados dejaria de ser tonto. "
                   "BASE k=1 y NO 0: con cero terminos la lectura es cero y multiplicar cero por "
                   "dos sigue siendo cero, descuido que ya tumbo cuatro relaciones en el bloque 3b"},
        {"base": {"k": 2}, "parametro": "k", "factor": 0.5, "esperado": 0.5,
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: un contador que solo "
                   "crece podria estar creciendo por cualquier motivo. Bajar el regalo a la mitad "
                   "tiene que partir el recuento por dos, por la misma aritmetica leida al reves"},
    ],
}

# --------------------------------------------------------- los mundos, memorizados una sola vez
_MUNDOS = {}


def mundo(sistema, semilla, ruido):
    """La trayectoria de (sistema, semilla, ruido), construida UNA vez y reusada por los tres
    brazos y los once niveles. Sale de `escala`, que esta sellado: aqui no se simula nada nuevo."""
    clave = (str(sistema), int(semilla), float(ruido))
    if clave not in _MUNDOS:
        _MUNDOS[clave] = escala.SISTEMAS[sistema](semilla=int(semilla), ruido_rel=float(ruido))
    return _MUNDOS[clave]


# --------------------------------------------------- la cocina comun a los tres brazos
def _preparado(X):
    """La forma debil y su adimensionalizacion, con las MISMAS guardas previas que sindy4: pocas
    ventanas o condicion por las nubes y no se opina. Devuelve None si no hay nada que decidir."""
    T = len(X)
    ventana = max(20, T // 25)
    salto = max(1, ventana // 4)
    A, b = sindy3._sistema_debil(X, escala.DT, ventana, salto)
    if A is None or len(A) < 12:
        return None
    condicion = float(np.linalg.cond(A))
    if not np.isfinite(condicion) or condicion > sindy4.TOPE_CONDICION:
        return None
    ea, eb = sindy4._escalas(A, b)
    return A, b, A / ea, b / eb


def _post(A, b, soporte):
    """Las guardas POSTERIORES de sindy4, iguales para los tres brazos: ley vacia no es ley, una
    ecuacion sin ni un termino no es ley, y una ley que no le gana a la linea base tonta fuera de
    muestra no es ley. Si cada brazo tuviera guardas distintas, la comparacion no diria nada."""
    if soporte.sum() == 0 or not soporte.any(axis=0).all():
        return None
    corte = max(3, int(len(A) * sindy4.FRACCION_AJUSTE))
    gana = sindy4._gana_a_la_linea_base(A, b, soporte, corte)[0]
    return soporte if gana else None


def nombres_del_soporte(soporte):
    """El soporte en nombres, ordenado, para poder compararlo con la verdad del simulador."""
    return {f"d{var}/dt": sorted(sindy3.NOMBRES[i] for i in range(len(sindy3.NOMBRES))
                                 if soporte[i, j])
            for j, var in enumerate(("x", "v"))}


# --------------------------------------------------- BRAZO 1: el piso de CP, sobre el motor real
def por_cp(X, piso):
    """EL MOTOR DE VERDAD. No hay copia: `sindy4.descubrir` acepta `piso_cp` y se le pasa."""
    ley = sindy4.descubrir(X, dt=escala.DT, piso_cp=float(piso), remuestreos=REMUESTREOS)
    if ley is None:
        return None
    return {eq: sorted(n for n, _, _ in t) for eq, t in ley["terminos"].items()}


# ------------------------------------- BRAZO 2: la frecuencia de inclusion del mismo bootstrap
def frecuencias(A_s, b_s, remuestreos=REMUESTREOS, semilla=SEMILLA_BOOTSTRAP):
    """LA FRACCION DE REMUESTREOS EN QUE |peso| >= PISO_PESO. Del MISMO bootstrap que CP, asi que
    no cuesta un calculo mas: hoy se computa y se tira. NO MIRA CP en ninguna parte, y la Regla 31
    lo comprueba leyendo este archivo."""
    rng = np.random.default_rng(int(semilla))
    n = len(A_s)
    sorteos = [rng.integers(0, n, n) for _ in range(int(remuestreos))]
    pasa = np.array([np.abs(sindy4._ols(A_s[i], b_s[i])) >= sindy4.PISO_PESO for i in sorteos])
    return pasa.mean(axis=0)


def por_frecuencia(X, umbral=UMBRAL_FRECUENCIA):
    preparado = _preparado(X)
    if preparado is None:
        return None
    A, b, A_s, b_s = preparado
    soporte = _post(A, b, frecuencias(A_s, b_s) >= float(umbral))
    return None if soporte is None else nombres_del_soporte(soporte)


# ----------------------------------------- BRAZO 3: el tonto favorecido, por pura magnitud
def _soporte_por_magnitud(A_s, b_s, ks):
    """Los k terminos de mayor magnitud por ecuacion, con k DE REGALO. Sin bootstrap, sin
    consistencia, sin nada: solo el ranking de |peso|."""
    W = np.abs(sindy4._ols(A_s, b_s))
    soporte = np.zeros(W.shape, dtype=bool)
    for j, var in enumerate(("x", "v")):
        cuantos = max(0, min(W.shape[0], int(round(float(ks[f"d{var}/dt"])))))
        soporte[np.argsort(-W[:, j])[:cuantos], j] = True
    return soporte


def por_magnitud(X, ks):
    preparado = _preparado(X)
    if preparado is None:
        return None
    A, b, A_s, b_s = preparado
    soporte = _post(A, b, _soporte_por_magnitud(A_s, b_s, ks))
    return None if soporte is None else nombres_del_soporte(soporte)


# --------------------------------------------------------------- el juicio y las probabilidades
def recupera(nombres, sistema):
    """RECUPERACION EXACTA: el soporte declarado es IGUAL al verdadero en las DOS ecuaciones. Ni un
    termino de mas ni uno de menos, y CALLAR CUENTA COMO FALLO. Es una medida dura a proposito, y
    por eso las tasas seran bajas y no son comparables con los R2 de otros informes."""
    return nombres is not None and nombres == VERDADERO[sistema]


def probabilidad_al_menos(k, n, p=0.5):
    return float(sum(comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(k, n + 1)))


def probabilidad_hasta(k, n, p=0.5):
    return float(sum(comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(0, k + 1)))


# ---------------------------------------------------------------------------- las medidas
def curva(sistema, ruido):
    """LA CURVA: cuantas de las quince semillas recuperan exacto, para cada uno de los once pisos."""
    return {f"{p:g}": sum(1 for s in SEMILLAS
                          if recupera(por_cp(mundo(sistema, s, ruido), p), sistema))
            for p in REJILLA_CP}


def cuenta_de_un_brazo(brazo, sistema, ruido):
    return sum(1 for s in SEMILLAS if recupera(brazo(mundo(sistema, s, ruido)), sistema))


def discrepancias_entre_cp_y_frecuencia():
    """CRITERIO C2: en cuantas de las noventa corridas el soporte de la frecuencia de inclusion
    NO coincide con el de CP=3. Si nunca discrepa, es una copia de CP y no aporta nada."""
    filas = []
    for sistema in sorted(VERDADERO):
        for ruido in RUIDOS:
            for s in SEMILLAS:
                X = mundo(sistema, s, ruido)
                a, c = por_cp(X, PISO_DE_LA_CASA), por_frecuencia(X)
                if a != c:
                    filas.append({"sistema": sistema, "ruido": ruido, "semilla": s,
                                  "cp3": a, "frecuencia": c})
    return filas


# ----------------------------------------------------- ENMIENDA 1: el diagnostico de la caida
# AÑADIDA DESPUES DE CORRER, Y SE DICE. La primera corrida dio CERO recuperaciones en
# `caida_con_roce` en las 33 celdas y con los tres brazos. Un cero total no es un resultado: es un
# sintoma, y sin saber de que, TODA la conclusion de este bloque descansaria en un solo sistema sin
# que nadie supiera por que. Esto NO cambia ningun criterio —ninguno se mide con esta funcion— y se
# añade al modulo en vez de a un guion de usar y tirar para que el diagnostico sea REPRODUCIBLE
# desde el repositorio, como se hizo en el INFORME-78. LA PUERTA se vuelve a correr en el mismo
# commit, que es lo que exige el error nº24.
def por_que_calla(sistema, ruido, piso=PISO_DE_LA_CASA):
    """Que devuelve cada brazo, y donde muere, cuando no recupera. Diagnostico, no criterio."""
    filas = []
    for s in SEMILLAS:
        X = mundo(sistema, s, ruido)
        preparado = _preparado(X)
        if preparado is None:
            filas.append({"semilla": s, "muere_en": "las guardas previas: pocas ventanas o "
                                                    "condicion por las nubes"})
            continue
        A, b, A_s, b_s = preparado
        crudos = {
            "cp": nombres_del_soporte(
                sindy4._cp(A_s, b_s, REMUESTREOS, SEMILLA_BOOTSTRAP) >= float(piso)),
            "frecuencia": nombres_del_soporte(frecuencias(A_s, b_s) >= UMBRAL_FRECUENCIA),
            "magnitud": nombres_del_soporte(_soporte_por_magnitud(A_s, b_s, K_DE_REGALO[sistema])),
        }
        mascaras = {
            "cp": (sindy4._cp(A_s, b_s, REMUESTREOS, SEMILLA_BOOTSTRAP) >= float(piso))
            & (np.abs(sindy4._ols(A_s, b_s)) >= sindy4.PISO_PESO),
            "frecuencia": frecuencias(A_s, b_s) >= UMBRAL_FRECUENCIA,
            "magnitud": _soporte_por_magnitud(A_s, b_s, K_DE_REGALO[sistema]),
        }
        corte = max(3, int(len(A) * sindy4.FRACCION_AJUSTE))
        filas.append({
            "semilla": s,
            "soporte_crudo_de_cada_brazo": crudos,
            "le_gana_a_la_linea_base": {
                k: bool(sindy4._gana_a_la_linea_base(A, b, m, corte)[0])
                for k, m in mascaras.items() if m.sum() > 0 and m.any(axis=0).all()},
            "equacion_vacia": {k: bool(m.sum() == 0 or not m.any(axis=0).all())
                               for k, m in mascaras.items()},
            "verdadero": VERDADERO[sistema],
        })
    return filas


# ------------------- ENMIENDA 2: por que calla la caida, medido de verdad — y me corrige a mi
# AÑADIDA DESPUES DE CORRER, Y NO ES UN CRITERIO NI RESCATA NINGUNO. La ENMIENDA 1 dijo que los
# quince ceros de `caida_con_roce` mueren en las guardas PREVIAS. Esto mide cual: el TOPE DE
# CONDICION CRUDO. Y mide dos cosas mas que me corrigen:
#   1) el numero de condicion CRUDO pasa el tope por un factor de 1.46, pero el EQUILIBRADO por
#      normas de columna —el del bloque 3a, INFORME-78— se queda MUY por debajo. Es decir: el tope
#      aborta por un artefacto de unidades que ya habiamos medido.
#   2) PERO quitar el tope NO rescata el sistema: pasa de 0 de 15 a 2 de 15 en el mejor piso. El
#      tope es UNA causa, no LA causa, y mi primera lectura —"el tope mata el sistema"— era de mas.
# Se añade al modulo, y no a un guion de usar y tirar, para que sea reproducible desde el
# repositorio. LA PUERTA se vuelve a correr en el mismo commit (error nº24).
def condiciones(sistema, ruido):
    """El numero de condicion CRUDO y el EQUILIBRADO por normas de columna, por semilla. El
    equilibrado se toma de `unidades`, que esta sellado: aqui no se reimplementa."""
    import unidades
    filas = []
    for s in SEMILLAS:
        X = mundo(sistema, s, ruido)
        T = len(X)
        A = sindy3._sistema_debil(X, escala.DT, max(20, T // 25),
                                  max(1, max(20, T // 25) // 4))[0]
        if A is None:
            filas.append({"semilla": s, "cruda": None, "equilibrada": None})
            continue
        filas.append({"semilla": s,
                      "cruda": float(np.linalg.cond(A)),
                      "equilibrada": unidades.kappa(unidades.equilibrar(A))})
    return filas


def direccion_casi_nula(sistema, ruido, semilla):
    """El vector singular mas pequeño de la matriz EQUILIBRADA: que combinacion de columnas es casi
    cero. Es la lectura del INFORME-77 aplicada aqui — una direccion casi nula es estructura, no
    ruido, y el tope de condicion la confunde con basura."""
    import unidades
    X = mundo(sistema, semilla, ruido)
    T = len(X)
    A = sindy3._sistema_debil(X, escala.DT, max(20, T // 25),
                              max(1, max(20, T // 25) // 4))[0]
    if A is None:
        return None
    valores = np.linalg.svd(unidades.equilibrar(A), full_matrices=False)
    return {"columnas": list(sindy3.NOMBRES),
            "valores_singulares": [float(v) for v in valores[1]],
            "direccion_casi_nula": [float(v) for v in valores[2][-1]],
            "v_al_final_de_la_trayectoria": float(X[-1, 1]),
            "desviacion_de_v_en_la_segunda_mitad": float(np.std(X[T // 2:, 1]))}


def curva_sin_el_tope_crudo(sistema, ruido):
    """La misma curva, con el tope de condicion crudo DESACTIVADO. `sindy4` no se edita: su
    `descubrir` ya acepta `tope_condicion`, igual que acepta `piso_cp`."""
    filas = {}
    for piso in REJILLA_CP:
        aciertos = 0
        for s in SEMILLAS:
            ley = sindy4.descubrir(mundo(sistema, s, ruido), dt=escala.DT, piso_cp=float(piso),
                                   remuestreos=REMUESTREOS, tope_condicion=float("inf"))
            nombres = None if ley is None else {eq: sorted(n for n, _, _ in t)
                                                for eq, t in ley["terminos"].items()}
            aciertos = aciertos + (1 if recupera(nombres, sistema) else 0)
        filas[f"{piso:g}"] = aciertos
    return filas


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(k=1):
    """La medida que las dos relaciones metamorficas mueven: cuantos terminos selecciona el brazo
    de MAGNITUD cuando se le regalan k por ecuacion. Es 2k por aritmetica."""
    preparado = _preparado(mundo("oscilador", SEMILLAS[0], RUIDO_FACIL))
    if preparado is None:
        return 0.0
    ks = {"dx/dt": k, "dv/dt": k}
    return float(_soporte_por_magnitud(preparado[2], preparado[3], ks).sum())


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **las tres reglas son tres reglas de verdad, el rival tonto
    recibe el regalo que digo que recibe, y la rejilla reporta una CURVA y no un corte?** Lo que
    esta ficha NO comprueba, y no es un olvido: las tasas de recuperacion. Esas son los criterios
    A, B, C y D, es decir lo que el estudio existe para medir; exigirlas aqui las volveria
    tautologicas, que es el error nº4 y ya me ha costado cuatro criterios."""
    fallos = []
    if not SEMILLAS or not RUIDOS or not REJILLA_CP or not VERDADERO:
        fallos.append("alguna de las listas declaradas esta vacia: un barrido sobre vacio no mide "
                      "nada y aprobaria en verde")
    if len(REJILLA_CP) < NIVELES_MINIMOS_EN_EL_INFORME:
        fallos.append(f"la rejilla tiene {len(REJILLA_CP)} niveles y el prerregistro-70 exige al "
                      f"menos {NIVELES_MINIMOS_EN_EL_INFORME}: con menos esto no es una curva")
    if list(REJILLA_CP) != sorted(set(REJILLA_CP)):
        fallos.append("la rejilla de CP tiene repetidos o no esta ordenada")
    if PISO_DE_LA_CASA not in REJILLA_CP or PISO_RIVAL not in REJILLA_CP:
        fallos.append("la rejilla no contiene el piso de la casa y su rival: sin los dos, el "
                      "criterio A no se puede evaluar")
    fuera = {s: [t for eq in d.values() for t in eq if t not in sindy3.NOMBRES]
             for s, d in VERDADERO.items()}
    if any(fuera.values()):
        fallos.append(f"hay terminos verdaderos FUERA del diccionario de seis piezas: {fuera}. "
                      f"Ninguna regla podria recuperarlos y el criterio no podria fallar nunca")
    for s, d in VERDADERO.items():
        if any(len(t) != K_DE_REGALO[s][eq] for eq, t in d.items()):
            fallos.append(f"el regalo al brazo tonto no coincide con el numero de terminos "
                          f"verdaderos de {s}: el rival no seria el declarado")
    preparado = _preparado(mundo("oscilador", SEMILLAS[0], RUIDO_FACIL))
    if preparado is None:
        fallos.append("la forma debil del oscilador limpio no se puede construir: sin eso ningun "
                      "brazo puede opinar y todo el estudio saldria en silencio")
    else:
        A_s, b_s = preparado[2], preparado[3]
        if _soporte_por_magnitud(A_s, b_s, {"dx/dt": 1, "dv/dt": 2}).sum() != 3:
            fallos.append("el brazo de magnitud NO respeta el k que se le regala: el rival dejaria "
                          "de ser el declarado y la comparacion no diria nada")
        f = frecuencias(A_s, b_s)
        if f.shape != (len(sindy3.NOMBRES), b_s.shape[1]):
            fallos.append(f"la frecuencia de inclusion tiene forma {f.shape} y deberia tener "
                          f"({len(sindy3.NOMBRES)}, {b_s.shape[1]})")
        if float(f.min()) < 0.0 or float(f.max()) > 1.0:
            fallos.append(f"la frecuencia de inclusion sale fuera de [0, 1]: {f.min()}..{f.max()}")
        cp = sindy4._cp(A_s, b_s, REMUESTREOS, SEMILLA_BOOTSTRAP)
        if int((cp >= REJILLA_CP[0]).sum()) < int((cp >= REJILLA_CP[-1]).sum()):
            fallos.append("subir el piso de CP NO encoge el conjunto de terminos que lo pasan: "
                          "'cp >= piso' es una condicion mas dura cuanto mayor es el piso, asi "
                          "que el contador esta mal")
    if _metodo_medir(k=2) <= _metodo_medir(k=1):
        fallos.append("doblar el regalo del rival tonto no agranda su soporte: la aritmetica del "
                      "ranking esta mal")
    return {"aprueba": not fallos, "fallos": fallos,
            "nota": "la ficha comprueba el MECANISMO —tres reglas distintas, el regalo declarado, "
                    "la rejilla como curva—, NO las tasas de recuperacion, que son el resultado "
                    "que el estudio existe para medir"}


def regla31(verbose=True):
    """LA REGLA 31 — cada pieza por los DOS lados, y la comprobacion de que la frecuencia de
    inclusion no es circular leyendo el codigo de este mismo archivo."""
    fallos = []

    def caso(nombre, condicion):
        if not condicion:
            fallos.append(nombre)
        if verbose:
            print(f"  {'ok  ' if condicion else 'FALLO'} {nombre}")

    # --- el juicio de recuperacion exacta, por los dos lados
    caso("juicio: APRUEBA el soporte exacto del oscilador",
         recupera({"dx/dt": ["v"], "dv/dt": ["v", "x"]}, "oscilador"))
    caso("juicio: RECHAZA un termino de MAS",
         not recupera({"dx/dt": ["v"], "dv/dt": ["v", "x", "x2"]}, "oscilador"))
    caso("juicio: RECHAZA un termino de MENOS",
         not recupera({"dx/dt": ["v"], "dv/dt": ["x"]}, "oscilador"))
    caso("juicio: RECHAZA el silencio — callar no es recuperar",
         not recupera(None, "oscilador"))
    caso("juicio: RECHAZA el soporte correcto del OTRO sistema",
         not recupera({"dx/dt": ["v"], "dv/dt": ["1", "v"]}, "oscilador"))
    caso("juicio: APRUEBA el soporte exacto de la caida con roce",
         recupera({"dx/dt": ["v"], "dv/dt": ["1", "v"]}, "caida_con_roce"))

    # --- las probabilidades que el prerregistro cita (error nº26)
    caso("azar: P(X >= 12 | 15, 0.5) es 0.017578125",
         abs(probabilidad_al_menos(MINIMO_A_FAVOR, len(SEMILLAS)) - 0.017578125) < 1e-12)
    caso("azar: P(X <= 3 | 15, 0.5) es 0.017578125",
         abs(probabilidad_hasta(MAXIMO_DEL_TONTO, len(SEMILLAS)) - 0.017578125) < 1e-12)
    caso("azar: los dos umbrales del criterio D son simetricos bajo p=0.5",
         abs(probabilidad_al_menos(MINIMO_A_FAVOR, len(SEMILLAS))
             - probabilidad_hasta(MAXIMO_DEL_TONTO, len(SEMILLAS))) < 1e-12)
    caso("azar: un umbral FLOJO no pasaria el 0.05 — '9 de 15' da 0.3",
         probabilidad_al_menos(9, 15) > 0.05)

    # --- la rejilla reporta curva, no corte (criterio E)
    caso("curva: la rejilla tiene al menos 8 niveles y contiene el piso de la casa",
         len(REJILLA_CP) >= NIVELES_MINIMOS_EN_EL_INFORME and PISO_DE_LA_CASA in REJILLA_CP)
    caso("curva: el rival del criterio A esta por DEBAJO del CP 2.5 que el INFORME-58 midio",
         PISO_RIVAL < 2.5 < PISO_DE_LA_CASA)

    # --- el brazo tonto respeta su regalo, por los dos lados
    preparado = _preparado(mundo("oscilador", SEMILLAS[0], RUIDO_FACIL))
    caso("tonto: la forma debil del oscilador limpio se construye", preparado is not None)
    if preparado is not None:
        A_s, b_s = preparado[2], preparado[3]
        caso("tonto: con k=1 por ecuacion selecciona 2 terminos",
             int(_soporte_por_magnitud(A_s, b_s, {"dx/dt": 1, "dv/dt": 1}).sum()) == 2)
        caso("tonto: con k=2 por ecuacion selecciona 4 terminos",
             int(_soporte_por_magnitud(A_s, b_s, {"dx/dt": 2, "dv/dt": 2}).sum()) == 4)
        caso("tonto: NO selecciona mas de los que hay en el diccionario",
             int(_soporte_por_magnitud(A_s, b_s, {"dx/dt": 99, "dv/dt": 99}).sum())
             == 2 * len(sindy3.NOMBRES))
        caso("frecuencia: toda frecuencia de inclusion cae en [0, 1]",
             0.0 <= float(frecuencias(A_s, b_s).min())
             and float(frecuencias(A_s, b_s).max()) <= 1.0)
        caso("frecuencia: un umbral de 1.1 no deja pasar nada, y uno de 0.0 lo deja pasar todo",
             int((frecuencias(A_s, b_s) >= 1.1).sum()) == 0
             and int((frecuencias(A_s, b_s) >= 0.0).sum())
             == len(sindy3.NOMBRES) * b_s.shape[1])

    # --- los nombres del soporte, por los dos lados
    mascara = np.zeros((len(sindy3.NOMBRES), 2), dtype=bool)
    mascara[sindy3.NOMBRES.index("v"), 0] = True
    mascara[sindy3.NOMBRES.index("x"), 1] = True
    caso("nombres: una mascara hecha a mano da los nombres esperados",
         nombres_del_soporte(mascara) == {"dx/dt": ["v"], "dv/dt": ["x"]})
    caso("nombres: una mascara VACIA no inventa terminos",
         nombres_del_soporte(np.zeros((len(sindy3.NOMBRES), 2), dtype=bool))
         == {"dx/dt": [], "dv/dt": []})

    # --- las guardas posteriores son las MISMAS para los tres brazos
    if preparado is not None:
        A, b = preparado[0], preparado[1]
        caso("guardas: un soporte VACIO se rechaza (ley vacia no es ley)",
             _post(A, b, np.zeros((len(sindy3.NOMBRES), 2), dtype=bool)) is None)
        falta_una = np.zeros((len(sindy3.NOMBRES), 2), dtype=bool)
        falta_una[sindy3.NOMBRES.index("v"), 0] = True
        caso("guardas: un soporte con una ECUACION vacia se rechaza",
             _post(A, b, falta_una) is None)

    # --- LA NO CIRCULARIDAD, leida del propio codigo de este archivo
    fuente = open(os.path.abspath(__file__), encoding="utf-8").read()
    cuerpo = fuente.split("def frecuencias(")[1].split("\ndef ")[0]
    caso("no circular: el cuerpo de frecuencias() no menciona cp en ninguna forma",
         "_cp" not in cuerpo and "piso_cp" not in cuerpo and "PISO_CP" not in cuerpo)
    cuerpo_magnitud = fuente.split("def _soporte_por_magnitud(")[1].split("\ndef ")[0]
    caso("no circular: el cuerpo del brazo tonto no menciona cp ni la frecuencia",
         "_cp" not in cuerpo_magnitud and "frecuencias" not in cuerpo_magnitud)
    caso("no circular: el brazo de CP NO reimplementa la regla, llama a sindy4.descubrir",
         "sindy4.descubrir(" in fuente.split("def por_cp(")[1].split("\ndef ")[0])
    # LA AGUJA SE ARMA EN TIEMPO DE EJECUCION, y no es un truco: escrita entera, la propia linea
    # de la prueba contendria el patron y el detector se cazaria a si mismo. Eso paso de verdad con
    # el error nº31 el 10-dic-2026, y la leccion fue nombrar la excepcion, no ensanchar el filtro.
    aguja = "PISO" + "_CP ="
    por_la_puerta_de_atras = "set" + "attr(sindy4"
    caso("no circular: este modulo NO escribe en sindy4 ni mueve su piso",
         ("sindy4." + aguja) not in fuente and por_la_puerta_de_atras not in fuente)
    caso("no circular: las dos agujas SI casan cuando el patron esta de verdad — la excepcion no "
         "esconde una asignacion real",
         ("sindy4." + aguja) in ("x = 1\nsindy4." + aguja + " 0.5\n")
         and por_la_puerta_de_atras in (por_la_puerta_de_atras + ", 'x', 1)"))

    # --- la verdad del simulador no entra en ninguna de las tres reglas
    for nombre_regla in ("por_cp", "por_frecuencia", "_soporte_por_magnitud", "frecuencias"):
        cuerpo_regla = fuente.split(f"def {nombre_regla}(")[1].split("\ndef ")[0]
        caso(f"cortafuegos: {nombre_regla}() no mira VERDADERO",
             "VERDADERO" not in cuerpo_regla)

    # --- la ficha
    caso("ficha: la ficha de sanidad aprueba", _metodo_sanidad()["aprueba"])

    if verbose:
        print(f"\nREGLA 31 de cp: {'APRUEBA' if not fallos else f'{len(fallos)} FALLOS'}")
    return len(fallos)


def medir(salida=None):
    """LOS CINCO CRITERIOS DEL PRERREGISTRO-70, medidos y escritos."""
    curvas = {s: {f"{r:g}": curva(s, r) for r in RUIDOS} for s in sorted(VERDADERO)}
    frec = {s: {f"{r:g}": cuenta_de_un_brazo(por_frecuencia, s, r) for r in RUIDOS}
            for s in sorted(VERDADERO)}
    tonto = {s: {f"{r:g}": cuenta_de_un_brazo(lambda X, _s=s: por_magnitud(X, K_DE_REGALO[_s]),
                                              s, r) for r in RUIDOS}
             for s in sorted(VERDADERO)}
    discrepa = discrepancias_entre_cp_y_frecuencia()

    facil = f"{RUIDO_FACIL:g}"
    duro = f"{RUIDO_DURO:g}"
    casa = f"{PISO_DE_LA_CASA:g}"
    rival = f"{PISO_RIVAL:g}"

    a_margen = curvas["oscilador"][facil][rival] - curvas["oscilador"][facil][casa]
    maximos_unicos = []
    for s in sorted(VERDADERO):
        for r in RUIDOS:
            fila = curvas[s][f"{r:g}"]
            tope = max(fila.values())
            unico = [k for k, v in fila.items() if v == tope]
            maximos_unicos.append({"sistema": s, "ruido": r, "mejores": unico, "tasa": tope,
                                   "cp3_es_maximo_unico": unico == [casa]})
    b1 = any(max(curvas[s][f"{r:g}"].values()) - min(curvas[s][f"{r:g}"].values())
             >= DIFERENCIA_MINIMA_EN_LA_CURVA for s in sorted(VERDADERO) for r in RUIDOS)
    mejor_estadistico_duro = {s: max(max(curvas[s][duro].values()), frec[s][duro])
                              for s in sorted(VERDADERO)}
    d_ok = any(mejor_estadistico_duro[s] >= MINIMO_A_FAVOR and tonto[s][duro] <= MAXIMO_DEL_TONTO
               for s in sorted(VERDADERO))
    mejor_facil = max([max(curvas[s][facil].values()) for s in sorted(VERDADERO)]
                      + [frec[s][facil] for s in sorted(VERDADERO)]
                      + [tonto[s][facil] for s in sorted(VERDADERO)])

    datos = {
        "prerregistro": 70,
        "semillas": list(SEMILLAS), "ruidos": list(RUIDOS), "rejilla_cp": list(REJILLA_CP),
        # LAS CONSTANTES DECLARADAS, COMO VALORES Y NO SOLO DENTRO DE UN NOMBRE DE CLAVE:
        # `actas.py` compara las cifras del acta contra los VALORES del archivo de datos, y
        # un numero que solo vive en el nombre de una clave es un numero que el auditor no
        # puede comprobar. Lo cazo sobre este mismo informe el 11-dic-2026.
        "umbral_de_frecuencia": UMBRAL_FRECUENCIA,
        "piso_de_la_casa": PISO_DE_LA_CASA,
        "piso_rival_del_criterio_A": PISO_RIVAL,
        "remuestreos": REMUESTREOS,
        "minimo_a_favor": MINIMO_A_FAVOR,
        "maximo_del_tonto": MAXIMO_DEL_TONTO,
        "curva_de_cp": curvas,
        "frecuencia_de_inclusion_umbral_%g" % UMBRAL_FRECUENCIA: frec,
        "tonto_favorecido_por_magnitud": tonto,
        "A_margen_de_piso2_sobre_piso3_en_oscilador_facil": a_margen,
        "A_aprueba": a_margen >= DIFERENCIA_MINIMA_EN_LA_CURVA,
        "B1_la_curva_no_es_plana": b1,
        "B2_maximos_por_sistema_y_ruido": maximos_unicos,
        "B2_cp3_es_maximo_unico_en_los_seis": all(m["cp3_es_maximo_unico"]
                                                  for m in maximos_unicos),
        "C1_frecuencia_en_oscilador_facil": frec["oscilador"][facil],
        "C1_aprueba": frec["oscilador"][facil] >= MINIMO_A_FAVOR,
        "C2_corridas_en_que_discrepa_de_cp3": len(discrepa),
        "C2_aprueba": len(discrepa) >= 1,
        "C2_muestra_de_discrepancias": discrepa[:10],
        "D_mejor_estadistico_al_ruido_duro": mejor_estadistico_duro,
        "D_tonto_al_ruido_duro": {s: tonto[s][duro] for s in sorted(VERDADERO)},
        "D_aprueba": d_ok,
        "ENMIENDA_1_por_que_calla_la_caida_con_roce": por_que_calla("caida_con_roce", RUIDO_FACIL),
        "ENMIENDA_2_condiciones_de_la_caida": {f"{r:g}": condiciones("caida_con_roce", r)
                                               for r in RUIDOS},
        "ENMIENDA_2_condiciones_del_oscilador": {f"{r:g}": condiciones("oscilador", r)
                                                 for r in RUIDOS},
        "ENMIENDA_2_direccion_casi_nula_de_la_caida": direccion_casi_nula(
            "caida_con_roce", RUIDO_FACIL, SEMILLAS[0]),
        "ENMIENDA_2_curva_de_la_caida_SIN_el_tope_crudo": {
            f"{r:g}": curva_sin_el_tope_crudo("caida_con_roce", r) for r in RUIDOS},
        "ENMIENDA_2_no_es_un_criterio": ("medido DESPUES de ver los datos. NO entra en ningun "
                                         "criterio y NO rescata ninguno de los tres reprobados. "
                                         "Quitar el tope crudo lleva la caida de 0 de 15 a 2 de "
                                         "15: el tope es UNA causa, no LA causa, y mi primera "
                                         "lectura era de mas. Cambiar el tope exige prerregistro "
                                         "propio y no se hace aqui"),
        "E_niveles_reportados": len(REJILLA_CP),
        "E_aprueba": len(REJILLA_CP) >= NIVELES_MINIMOS_EN_EL_INFORME,
        "abandono_mejor_tasa_en_el_caso_facil": mejor_facil,
        "abandono_se_declara": mejor_facil <= MINIMO_PARA_NO_ABANDONAR,
        "probabilidad_al_menos_12_de_15": probabilidad_al_menos(MINIMO_A_FAVOR, len(SEMILLAS)),
        "probabilidad_hasta_3_de_15": probabilidad_hasta(MAXIMO_DEL_TONTO, len(SEMILLAS)),
        "piso_de_sindy4_sin_tocar": sindy4.PISO_CP,
        "lo_que_no_se_afirma": ("no se afirma cual es el piso correcto: se reporta la curva. Mover "
                                "PISO_CP en sindy4.py es cambiar un umbral prerregistrado despues "
                                "de ver datos, y eso esta reservado al director"),
        "nodos_con_experimento_fisico_propio": "0 de 4",
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="la curva de CP y el segundo estadistico (prerreg 70)")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.regla31:
        return 1 if regla31() else 0
    if args.medir:
        datos = medir(args.salida)
        print(json.dumps({k: v for k, v in datos.items()
                          if k not in ("C2_muestra_de_discrepancias",)},
                         indent=2, ensure_ascii=False))
        return 0
    return 1 if regla31(verbose=False) else 0


if __name__ == "__main__":
    sys.exit(main())
