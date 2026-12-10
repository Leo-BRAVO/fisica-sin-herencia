# simetria.py — EL NUMERO DE CONDICION COMO DETECTOR DE SIMETRIA OCULTA (prerregistro-66,
# 10-dic-2026).
#
# LO QUE ESTABAMOS HACIENDO MAL: `sindy4` aborta cuando el numero de condicion supera 1e6, y el
# guardian es CORRECTO —con float64 por encima de 1e6 quedan menos de diez cifras buenas—. Lo que
# estaba mal era QUE HACIAMOS CON EL. El INFORME-69 midio kappa = 7.3e14 en un sistema con cantidad
# conservada frente a 56.1 en uno sin ella, y lo escribio como "la existencia de un invariante es lo
# que CIEGA al buscador". ESA FRASE DESCRIBE COMO CEGUERA UN HALLAZGO QUE NO RECOGIMOS.
#
# LA CADENA, y cada eslabon es demostrable o medible:
#   kappa explota cuando existe c tal que suma(c_j * theta_j(x(t))) se queda casi CONSTANTE a lo
#   largo de las trayectorias — y eso ES la definicion de cantidad conservada representable en el
#   diccionario. Por NOETHER, una simetria continua PRODUCE una cantidad conservada. Luego:
#
#       SIMETRIA => CONSERVACION => COLINEALIDAD EN LA LIBRERIA => NUMERO DE CONDICION GRANDE
#
#   Y el enunciado con forma de teorema: la dimension del nucleo de la libreria CENTRADA cuenta las
#   cantidades conservadas independientes representables en el diccionario.
#
# EL PELIGRO QUE ESTE MODULO EXISTE PARA NO PISAR: kappa alto NO implica cantidad conservada. Una
# VARIEDAD ATRACTORA da el mismo sintoma por otra razon. Se separan con un numero:
#   - una cantidad conservada vale DISTINTO en trayectorias distintas (cada condicion inicial tiene
#     su energia);
#   - una variedad atractora vale LO MISMO en todas (todas caen a la misma relacion).
#
# QUE SE IMPORTA Y NO SE COPIA: de `sindy4` —SELLADO— el tope de condicion y el diccionario via
# `sindy3`. Este modulo NO edita una linea de aquellos: les AÑADE una segunda salida.
#
# Uso: python simetria.py [--regla31] [--salida resultados/p66-simetria/medida.json]

import os
import sys
import json
import math
import argparse

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import sindy3                                                              # noqa: E402
import sindy4                                                              # noqa: E402

# QUE ESTUDIA ESTE MODULO: el motor simbolico. Por eso su regla31() NO lo llama — trabaja con
# matrices y trayectorias HECHAS A MANO. Examinar al sujeto dentro de mi propia Regla 31 es el error
# que dejo NULO al prerregistro-45.
SUJETO = ("MOTOR",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
SEMILLAS = (461, 463, 467, 479, 487)   # NUEVAS: ninguna usada ni quemada antes
MINIMAS_A_FAVOR = 5                    # 5 de 5. P(X >= 5 | 5, 0.5) = 0.031, por debajo de 0.05
PISO_COSENO = 0.95                     # criterio A: parecido con el invariante conocido
PISO_DIVERSIDAD = 10.0                 # criterio D: invariante si rho >= esto, variedad si no
TECHO_CONSTANCIA = 0.05                # la combinacion debe quedarse quieta FUERA de muestra
FRACCION_AJUSTE = 0.7                  # se busca en el primer tramo y se juzga en el que no vio

# el diccionario SIN el termino constante: con un "1" dentro, la respuesta trivial seria
# representable y ganaria siempre. Misma decision que `invariantes.py` y por la misma razon.
NOMBRES = [n for n in sindy3.NOMBRES if n != "1"]

METODO = {
    "prerregistro": 66,
    "tipo_de_medida": "mixta",   # el coseno y rho son continuos; los criterios cuentan semillas
    "que_mide": ("si la direccion casi-nula de la libreria centrada —la que hoy nos hace abortar— "
                 "es la cantidad conservada del sistema, si romper la simetria baja el numero de "
                 "condicion, y si un cociente de diversidad distingue un invariante de una "
                 "variedad atractora"),
    "comparten_datos": {
        "hay": False,
        "porque": "cada mundo y cada semilla generan su propia trayectoria de principio a fin; "
                  "nada se reutiliza entre mundos ni entre semillas",
    },
    "linea_base": ("los dos mundos AMORTIGUADOS, donde la respuesta verdadera es 'no hay "
                   "invariante'. Si el procedimiento declara uno ahi, no mide nada. Es el rival "
                   "trivial correcto: no un numero que yo invente, sino un mundo donde la "
                   "respuesta es NO"),
    "formulas": [
        {"base": {"amortiguamiento": 0.0005}, "parametro": "amortiguamiento", "factor": 20.0,
         "esperado": "baja",
         "porque": "el amortiguamiento ROMPE la conservacion de la energia, y con ella la "
                   "dependencia casi exacta entre columnas que hace explotar el numero de "
                   "condicion. EL MECANISMO ES EL TEOREMA DE NOETHER, no una intuicion mia. Y el "
                   "FACTOR sale de una magnitud del problema: el amortiguamiento critico de este "
                   "oscilador es 2 (omega = 1), asi que llevar gamma de 0.05 a 0.5 es pasar del "
                   "2.5% al 25% del critico, un cambio de regimen. Base 0.05 y NO 0.0: multiplicar "
                   "cero por veinte sigue siendo cero, y ese descuido ya me tumbo cuatro "
                   "relaciones. MEDIDO EN EL BANCO (ENMIENDA 1): con simetria exacta kappa es "
                   "4.9e10; con gamma=0.0005 cae a 137 y con gamma=0.01 a 7.5"},
    ],
}


# ---------------------------------------------------------------------------- los cuatro mundos
def _integrar(f, x0, pasos=4000, dt=0.01):
    """Runge-Kutta 4 sobre un sistema de dos variables. El paso viaja con los datos."""
    X = np.zeros((pasos, 2))
    X[0] = np.array(x0, dtype=float)
    for i in range(pasos - 1):
        # el estado vive en X, no en una variable de esta funcion: asi `x` se asigna en un solo
        # sitio y no hay forma de confundir el arrastre de estado con un pisoton
        x = X[i]
        k1 = f(x)
        k2 = f(x + dt * k1 / 2)
        k3 = f(x + dt * k2 / 2)
        k4 = f(x + dt * k3)
        X[i + 1] = x + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return X


def mundo(nombre, semilla=461, amortiguamiento=0.0, trayectorias=5, g=1.0, epsilon=0.02):
    """Los cuatro mundos del prerregistro. Varias condiciones iniciales por mundo: SIN ellas el
    cociente de diversidad no se puede calcular, y es el criterio que separa invariante de
    variedad."""
    rng = np.random.default_rng(int(semilla))
    f = {
        "oscilador": lambda x: np.array([x[1], -x[0]]),
        "caida": lambda x: np.array([x[1], -g]),
        "amortiguado": lambda x: np.array([x[1], -x[0] - amortiguamiento * x[1]]),
        "variedad": lambda x: np.array([x[1], -(x[0] + x[1]) / epsilon]),
    }[nombre]
    return [_integrar(f, rng.uniform(-1.5, 1.5, 2)) for _ in range(int(trayectorias))]


# El invariante VERDADERO de cada mundo, escrito sobre NOMBRES = [x, v, x2, xv, v2].
# Es verdad del simulador: sirve para JUZGAR desde fuera y no entra en el procedimiento.
INVARIANTE_CONOCIDO = {
    "oscilador": {"x2": 1.0, "v2": 1.0},                 # x^2 + v^2
    "caida": {"x": 1.0, "v2": 0.5},                      # g*x + v^2/2, con g = 1
    "amortiguado": None,                                  # no hay: control negativo
    "variedad": {"x": 1.0, "v": 1.0},                     # x + v ~ 0, pero igual en TODAS
}


# ------------------------------------------------------- la libreria, kappa y la direccion nula
def libreria_cruda(X):
    """El diccionario SIN el termino constante y SIN centrar. Lo necesita el filtro de diversidad:
    el valor de un invariante vive en la MEDIA de cada trayectoria, y centrar la borra."""
    X = np.asarray(X, dtype=float)
    x, v = X[:, 0], X[:, 1]
    return np.column_stack([x, v, x * x, x * v, v * v])


def libreria(X):
    """La misma, CENTRADA por trayectoria. El centrado es lo que convierte 'casi constante' en
    'casi nulo', que es donde vive el nucleo.

    ENMIENDA 1: estas dos funciones estan separadas porque la Regla 31 descubrio que el centrado
    DESTRUYE lo que el filtro de diversidad necesita. Son dos objetos distintos para dos preguntas
    distintas, y confundirlos dejaba el criterio D sin poder funcionar."""
    Theta = libreria_cruda(X)
    return Theta - Theta.mean(axis=0)


def numero_de_condicion(trayectorias):
    """kappa de la libreria centrada, apilando las trayectorias. Es el numero que hoy nos hace
    abortar y que esta cadena dice que es informativo."""
    Th = np.vstack([libreria(X) for X in trayectorias])
    s = np.linalg.svd(Th, compute_uv=False)
    return float(s[0] / s[-1]) if s[-1] > 0 else float("inf")


def direccion_nula(trayectorias, fraccion=FRACCION_AJUSTE):
    """LA DIRECCION CASI-NULA, buscada en el primer tramo y JUZGADA en el que no vio.

    Devuelve el vector dispersado y su constancia relativa fuera de muestra. Esto es lo que hoy
    tiramos a la basura cuando el guardian de kappa salta."""
    apilada = np.vstack([libreria(X) for X in trayectorias])
    escalas = np.linalg.norm(apilada, axis=0)
    escalas[escalas == 0] = 1.0
    apilada = apilada / escalas
    corte = int(len(apilada) * fraccion)
    A, B = apilada[:corte], apilada[corte:]
    if len(B) < 50:
        return None, float("inf")
    _u, _s, Vt = np.linalg.svd(A, full_matrices=False)
    c = Vt[-1]
    c = np.where(np.abs(c) < 0.05 * np.abs(c).max(), 0.0, c)   # dispersar
    if not np.any(c):
        return None, float("inf")
    c = (c / escalas)
    c = c / np.abs(c).max()
    # LA CONSTANCIA SE MIDE SOBRE LA LIBRERIA SIN CENTRAR (ENMIENDA 2). Medirla sobre la centrada
    # era dividir la desviacion de una cantidad de media cero por su propia media: daba ~1.15 por
    # muy constante que fuera la cantidad, y rechazaba el invariante exacto del oscilador —coseno
    # 1.0000, desviacion 0.000000 sobre la libreria cruda— como si no fuera constante.
    #   CENTRAR SIRVE PARA BUSCAR LA DIRECCION, NUNCA PARA JUZGARLA.
    # Y SE MIDE POR TRAYECTORIA, nunca sobre un tramo que mezcle varias: una cantidad conservada
    # vale DISTINTO en cada trayectoria —esa es su firma, no su fallo—, asi que apilarlas hacia que
    # su propia constancia saliera 0.899 cuando por trayectoria es 0.000000. Se toma el PEOR caso.
    peor = 0.0
    for X in trayectorias:
        cruda = libreria_cruda(X)
        q = cruda[int(len(cruda) * fraccion):] @ c
        escala = float(np.mean(np.abs(q)))
        if escala <= 0:
            return c, float("inf")
        peor = max(peor, float(np.std(q) / escala))
    return c, peor


def coseno_con_el_conocido(c, conocido):
    """Parecido entre la direccion hallada y el invariante VERDADERO, en valor absoluto: el signo y
    la escala de un invariante son libres, asi que compararlos seria un error."""
    if c is None or conocido is None:
        return float("nan")
    w = np.array([conocido.get(n, 0.0) for n in NOMBRES], dtype=float)
    na, nb = np.linalg.norm(c), np.linalg.norm(w)
    if na == 0 or nb == 0:
        return float("nan")
    return float(abs(np.dot(c, w)) / (na * nb))


def diversidad(trayectorias, c):
    """EL FILTRO QUE CLASIFICA, y es la pieza que nadie habia conectado:

      rho = (variacion de la media ENTRE trayectorias) / (fluctuacion tipica DENTRO de una)

    Una cantidad conservada vale distinto en cada condicion inicial -> rho alto.
    Una variedad atractora vale lo mismo en todas -> rho bajo.
    El mismo sintoma en kappa, dos causas distintas, y este cociente las separa."""
    if c is None:
        return float("nan")
    medias, dentro = [], []
    for X in trayectorias:
        q = libreria_cruda(X) @ c          # SIN CENTRAR: ver ENMIENDA 1
        medias.append(float(np.mean(q)))
        dentro.append(float(np.std(q)))
    fluct = float(np.mean(dentro))
    if fluct <= 0:
        return float("inf")
    return float(np.std(medias) / fluct)


def probabilidad_del_azar(k=MINIMAS_A_FAVOR, n=len(SEMILLAS)):
    """P(X >= k | n, p=0.5): lo que una moneda justa saca bajo este criterio de conteo."""
    return sum(math.comb(n, i) for i in range(int(k), int(n) + 1)) / float(2 ** int(n))


def analizar(trayectorias):
    """La segunda salida del motor: donde `sindy4` aborta, esto informa de POR QUE."""
    kappa = numero_de_condicion(trayectorias)
    c, constancia = direccion_nula(trayectorias)
    rho = diversidad(trayectorias, c)
    hay = bool(c is not None and constancia <= TECHO_CONSTANCIA)
    clase = "ninguno"
    if hay:
        clase = "invariante" if rho >= PISO_DIVERSIDAD else "variedad"
    return {"kappa": kappa, "constancia_fuera_de_muestra": constancia,
            "diversidad": rho, "declara": hay, "clase": clase,
            "combinacion": ({NOMBRES[i]: round(float(c[i]), 4)
                             for i in range(len(NOMBRES)) if c[i] != 0.0} if c is not None else {})}


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(amortiguamiento=0.05):
    """La medida que la relacion metamorfica mueve: kappa del oscilador amortiguado."""
    return numero_de_condicion(mundo("amortiguado", 461,
                                     amortiguamiento=float(amortiguamiento), trayectorias=3))


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **el procedimiento recupera una dependencia PLANTADA y se
    calla sobre ruido?** Si no recupera lo plantado, no puede opinar sobre lo real; si habla sobre
    ruido, inventa."""
    fallos = []
    rng = np.random.default_rng(11)
    # una matriz con dependencia exacta plantada: la quinta columna es suma de las dos primeras
    M = rng.normal(size=(2000, 4))
    M = np.column_stack([M, M[:, 0] + M[:, 1]])
    s = np.linalg.svd(M - M.mean(axis=0), compute_uv=False)
    if not s[0] / s[-1] > 1e6:
        fallos.append("una dependencia exacta plantada NO hace explotar el numero de condicion: "
                      "el eslabon medible de la cadena no se sostiene")
    puro = rng.normal(size=(2000, 5))
    s2 = np.linalg.svd(puro - puro.mean(axis=0), compute_uv=False)
    if s2[0] / s2[-1] > 1e6:
        fallos.append("ruido puro hace explotar el numero de condicion: kappa no mide dependencia")
    if NOMBRES and "1" in NOMBRES:
        fallos.append("el diccionario lleva el termino constante: la respuesta trivial seria "
                      "representable y ganaria siempre")
    if not NOMBRES:
        fallos.append("el diccionario esta VACIO: el procedimiento aprobaria sobre nada")
    if not SEMILLAS:
        fallos.append("no hay ni una semilla que correr: el estudio aprobaria sobre nada")
    if probabilidad_del_azar() > 0.05:
        fallos.append(f"el criterio de conteo lo pasa el azar el {probabilidad_del_azar():.1%}")
    return {"aprueba": not fallos, "fallos": fallos,
            "kappa_con_dependencia_plantada": float(s[0] / s[-1]),
            "kappa_de_ruido_puro": float(s2[0] / s2[-1]),
            "terminos_del_diccionario": list(NOMBRES),
            "probabilidad_del_azar": probabilidad_del_azar()}


def regla31(verbose=True):
    fallos = []

    def caso(nombre, ok, extra=""):
        if verbose:
            print(f"  {'ok   ' if ok else 'FALLO'} {nombre}{('  -> ' + extra) if extra else ''}")
        if not ok:
            fallos.append(nombre)

    if verbose:
        print("REGLA 31 de simetria — sobre MI PROCEDIMIENTO, con matrices hechas a mano\n")

    rng = np.random.default_rng(11)

    # control positivo: una dependencia EXACTA plantada debe hacer explotar kappa y debe recuperarse
    M = rng.normal(size=(2000, 4))
    M = np.column_stack([M, M[:, 0] + M[:, 1]])
    Mc = M - M.mean(axis=0)
    s = np.linalg.svd(Mc, compute_uv=False)
    caso("control positivo: una dependencia exacta plantada hace explotar el numero de condicion",
         s[0] / s[-1] > 1e6, f"kappa {s[0] / s[-1]:.3e}")

    _u, _s, Vt = np.linalg.svd(Mc, full_matrices=False)
    c = Vt[-1]
    esperado = np.array([1.0, 1.0, 0.0, 0.0, -1.0])
    cos = abs(float(np.dot(c, esperado)) / (np.linalg.norm(c) * np.linalg.norm(esperado)))
    caso("control positivo: la direccion nula ES el vector plantado", cos > 0.99, f"coseno {cos:.4f}")

    puro = rng.normal(size=(2000, 5))
    s2 = np.linalg.svd(puro - puro.mean(axis=0), compute_uv=False)
    caso("señuelo: ruido puro NO hace explotar el numero de condicion",
         s2[0] / s2[-1] < 1e6, f"kappa {s2[0] / s2[-1]:.1f}")

    # el filtro de diversidad, por los DOS lados, con datos hechos a mano
    t = np.linspace(0, 10, 500)
    # con un poco de ruido de medida, porque sin el los dos casos son degenerados: el invariante
    # da fluctuacion interna CERO (rho infinito) y la variedad da media exacta CERO
    rr = np.random.default_rng(23)
    conservativo = [np.column_stack([a * np.cos(t),
                                     -a * np.sin(t) + rr.normal(0, 0.01, len(t))])
                    for a in (0.5, 1.0, 1.5)]
    # una variedad atractora de verdad: la relacion x+v vale LO MISMO (cero) en todas las
    # trayectorias, y lo que se mueve es ruido, no la amplitud inicial
    atractor = [np.column_stack([a * np.exp(-0.3 * t),
                                 -a * np.exp(-0.3 * t) + rr.normal(0, 0.01, len(t))])
                for a in (0.5, 1.0, 1.5)]
    cc = np.array([0.0, 0.0, 1.0, 0.0, 1.0])          # x2 + v2
    ca = np.array([1.0, 1.0, 0.0, 0.0, 0.0])          # x + v
    caso("el filtro da diversidad ALTA a un invariante (cada amplitud, su energia)",
         diversidad(conservativo, cc) >= PISO_DIVERSIDAD,
         f"rho {diversidad(conservativo, cc):.2f}")
    caso("y diversidad BAJA a una variedad atractora (todas caen a la misma relacion)",
         diversidad(atractor, ca) < PISO_DIVERSIDAD, f"rho {diversidad(atractor, ca):.4f}")

    f = METODO["formulas"][0]
    base = f["base"]["amortiguamiento"]
    antes, despues = _metodo_medir(base), _metodo_medir(base * f["factor"])
    caso(f"metamorfica: romper la simetria BAJA kappa (base {base}, x{f['factor']})",
         despues < antes, f"{antes:.3e} -> {despues:.3e}")

    caso("el diccionario NO lleva el termino constante", "1" not in NOMBRES, f"{NOMBRES}")

    p = probabilidad_del_azar()
    caso("el azar NO pasa el criterio de conteo congelado", p <= 0.05, f"P={p:.4f}")

    caso("el tope de condicion se LEE de sindy4, no se redefine aqui",
         sindy4.TOPE_CONDICION == 1e6, f"{sindy4.TOPE_CONDICION:.0e}")

    if verbose:
        print("\nREGLA 31: " + ("APRUEBA — recupera lo plantado, calla sobre ruido, y clasifica"
                                if not fallos else f"REPRUEBA en {len(fallos)}: {fallos}"))
    return 0 if not fallos else 1


# ------------------------------------------------------------------------------- la corrida
def correr(salida=None, verbose=True):
    AMORTIGUAMIENTOS = {"amortiguado_suave": 0.3, "amortiguado_fuerte": 1.0}
    filas = []
    for s in SEMILLAS:
        fila = {"semilla": int(s)}
        for nombre in ("oscilador", "caida", "variedad"):
            tr = mundo(nombre, s)
            r = analizar(tr)
            r["coseno_con_el_conocido"] = coseno_con_el_conocido(
                np.array([r["combinacion"].get(n, 0.0) for n in NOMBRES])
                if r["combinacion"] else None, INVARIANTE_CONOCIDO[nombre])
            fila[nombre] = r
        for etiqueta, g in AMORTIGUAMIENTOS.items():
            fila[etiqueta] = analizar(mundo("amortiguado", s, amortiguamiento=g))
        filas.append(fila)
        if verbose:
            print(f"  semilla {s}: oscilador kappa {fila['oscilador']['kappa']:.2e} "
                  f"cos {fila['oscilador']['coseno_con_el_conocido']:.4f} "
                  f"rho {fila['oscilador']['diversidad']:.1f} [{fila['oscilador']['clase']}] · "
                  f"caida cos {fila['caida']['coseno_con_el_conocido']:.4f} "
                  f"[{fila['caida']['clase']}] · variedad rho "
                  f"{fila['variedad']['diversidad']:.3f} [{fila['variedad']['clase']}] · "
                  f"amortiguados [{fila['amortiguado_suave']['clase']}/"
                  f"{fila['amortiguado_fuerte']['clase']}]")

    recupera = sum(1 for f in filas
                   if f["oscilador"]["coseno_con_el_conocido"] >= PISO_COSENO
                   and f["caida"]["coseno_con_el_conocido"] >= PISO_COSENO)
    falsos = sum(1 for f in filas for e in AMORTIGUAMIENTOS if f[e]["declara"])
    clasifica = sum(1 for f in filas
                    if f["oscilador"]["clase"] == "invariante"
                    and f["caida"]["clase"] == "invariante"
                    and f["variedad"]["clase"] != "invariante")
    kappa_cons = float(np.median([f["oscilador"]["kappa"] for f in filas]))
    kappa_amort = float(np.median([f["amortiguado_fuerte"]["kappa"] for f in filas]))
    fs = _metodo_sanidad()

    datos = {
        "prerregistro": 66,
        "semillas": len(SEMILLAS),
        "exigidas": MINIMAS_A_FAVOR,
        "probabilidad_del_azar": probabilidad_del_azar(),
        "semillas_donde_se_recupera_el_invariante": recupera,
        "invariantes_falsos_en_los_mundos_amortiguados": falsos,
        "semillas_donde_clasifica_bien": clasifica,
        "kappa_mediano_conservativo": kappa_cons,
        "kappa_mediano_amortiguado_fuerte": kappa_amort,
        "caida_de_kappa_al_romper_la_simetria": (kappa_cons / kappa_amort
                                                 if kappa_amort > 0 else None),
        "tope_de_condicion_de_sindy4": float(sindy4.TOPE_CONDICION),
        "filas": filas,
        "ficha": fs,
        "criterios": {
            "A_se_recupera_el_invariante": bool(recupera >= MINIMAS_A_FAVOR),
            "B_la_simetria_es_la_causa": bool(kappa_cons > kappa_amort),
            "C_los_controles_negativos_salen_vacios": bool(falsos == 0),
            "D_se_distingue_invariante_de_variedad": bool(clasifica >= MINIMAS_A_FAVOR),
            "E_no_se_toca_sindy4": bool(sindy4.TOPE_CONDICION == 1e6),
        },
    }
    c = datos["criterios"]
    if not c["C_los_controles_negativos_salen_vacios"]:
        datos["veredicto"] = (f"SE DESCARTA EL ESTUDIO ENTERO — el procedimiento declaro {falsos} "
                              f"invariantes en mundos amortiguados, donde no hay ninguno")
    elif not c["A_se_recupera_el_invariante"]:
        datos["veredicto"] = (f"LA DIRECCION CASI-NULA NO ES EL INVARIANTE — se recupera en "
                              f"{recupera} de {len(SEMILLAS)} semillas y hacian falta "
                              f"{MINIMAS_A_FAVOR}. El eslabon medible de la cadena no se sostiene")
    elif not c["B_la_simetria_es_la_causa"]:
        datos["veredicto"] = ("LA SIMETRIA NO ES LA CAUSA — romper la simetria no baja el numero de "
                              "condicion, luego kappa detecta otra cosa")
    elif not c["D_se_distingue_invariante_de_variedad"]:
        datos["veredicto"] = (f"KAPPA DETECTA LA CONSTRICCION PERO NO LA CLASIFICA — clasifica bien "
                              f"en {clasifica} de {len(SEMILLAS)} y hacian falta "
                              f"{MINIMAS_A_FAVOR}. El guardian seguiria sin saber si lo que "
                              f"encontro es una ley o un artefacto del sistema")
    else:
        datos["veredicto"] = (f"EL NUMERO DE CONDICION ES UN DETECTOR DE SIMETRIA OCULTA — el "
                              f"invariante se recupera en {recupera} de {len(SEMILLAS)} semillas, "
                              f"romper la simetria baja kappa por un factor de "
                              f"{datos['caida_de_kappa_al_romper_la_simetria']:.1f}, los mundos sin "
                              f"invariante salen vacios, y el filtro de diversidad separa el "
                              f"invariante de la variedad atractora")

    if salida:
        ruta = os.path.join(BASE, salida)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    if verbose:
        print(f"\nkappa mediano: conservativo {kappa_cons:.3e} · amortiguado fuerte "
              f"{kappa_amort:.3e} · cae por un factor de "
              f"{datos['caida_de_kappa_al_romper_la_simetria']:.1f}")
        print(f"recupera el invariante en {recupera}/{len(SEMILLAS)} · invariantes FALSOS en los "
              f"amortiguados: {falsos} · clasifica bien en {clasifica}/{len(SEMILLAS)}")
        for k, v in c.items():
            print(f"  {'ok   ' if v else 'FALLO'} {k}")
        print(f"\nVEREDICTO: {datos['veredicto']}")
    return datos


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Prerregistro 66: kappa como detector de simetria")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--salida", default="resultados/p66-simetria/medida.json")
    a = ap.parse_args()
    if a.regla31:
        sys.exit(regla31())
    correr(salida=a.salida)
