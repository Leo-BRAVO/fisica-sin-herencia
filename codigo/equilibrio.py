# equilibrio.py — ADOPTAR LA KAPPA EQUILIBRADA: ¿rompe, rescata, calla, y la distingue algo de
# subir el tope?  (prerregistro-72, FIRMADO 11-dic-2026, bloque 12 de la HOJA-DE-RUTA-01).
#
# LO AUTORIZA LA FIRMA 5 DEL DIRECTOR del 11-dic-2026 (registros/FIRMAS-02-DICIEMBRE.md), con una
# condicion que esta escrita alli: la adopcion va por PRERREGISTRO NUEVO y SIN EDITAR sindy4.py.
#
# POR QUE ESTE BLOQUE VA ANTES DE LOS DEMAS. El bloque 3a midio que el numero de condicion CRUDO no
# es invariante a unidades. El bloque 4 midio el precio: `caida_con_roce` abortada en 15 de 15
# semillas por un factor de 1.46 sobre el tope de 1e6, con kappa cruda mediana 1459290.0 y
# equilibrada mediana 864.625. Equilibrada, NINGUNA de las 45 corridas habria abortado. Cada bloque
# que corra sin el arreglo paga ese mismo precio, y ya esta medido.
#
# QUE SE IMPORTA Y NO SE COPIA. `unidades` esta SELLADO y de el salen `equilibrar`, `kappa`,
# `kappa_de_diseno`, `reunidades`, `TOPE`, `TOPE_TONTO`, `AMPLITUDES` y `BETAS`. `escala` esta
# SELLADO y de el salen los dos sistemas. `sindy4` NO SE EDITA: su `descubrir` ya acepta
# `tope_condicion`, asi que las tres guardas se consiguen pasandoselo.
#
# LO UNICO QUE SE REESCRIBE son las tres lineas del despacho de guarda, porque
# `unidades.ve_la_ley` devuelve un booleano sobre LA LEY DEL OSCILADOR y este bloque necesita EL
# SOPORTE de dos sistemas. CONTROL POSITIVO OBLIGATORIO, y lo comprueba la Regla 31: en el
# oscilador, mi envoltorio y `unidades.ve_la_ley` coinciden en las 15 semillas x 3 guardas = 45
# corridas. Si no coincidieran, el envoltorio cambia algo y el bloque no valdria.
#
# EL CRITERIO QUE PUEDE REPROBAR MI PROPIA RECOMENDACION es el D: si NADA distingue la guarda
# equilibrada de subir el tope, los datos no justifican preferirla, y eso se escribe tal cual. El
# INFORME-78 ya midio que empatan en su barrido, asi que esperar un cero es lo razonable.
#
# NO SE RECLAMA ORIGINALIDAD. Equilibrar una matriz por normas de columna antes de mirar su numero
# de condicion es un lugar comun del algebra numerica. Lo unico propio seria haber medido el precio
# de no hacerlo en un buscador de leyes, y verificarlo es del bloque 10.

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
import unidades as U                                                       # noqa: E402

# QUE ESTUDIA ESTE MODULO: la GUARDA del motor, no el organismo.
SUJETO = ("MOTOR",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# quince frescas: la mas alta usada antes en este repositorio es 839 (prerregistro-71)
SEMILLAS = (853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937, 941, 947)
GUARDAS = ("actual", "tonta", "equilibrada")
BETAS = U.BETAS
TOPE = U.TOPE                         # 1e6, leido de unidades, que lo lee de sindy4
TOPE_TONTO = U.TOPE_TONTO             # 1e16, la linea base tonta
AMPLITUDES = U.AMPLITUDES
TODAS = len(SEMILLAS)                 # 15 de 15. P(X >= 15 | 15, 0.5) = 3.0517578125e-05
MINIMO_RESCATE = 1                    # criterio B2, y NO tiene valor estadistico: es una replica

# LA VERDAD DEL SIMULADOR: sirve para JUZGAR, NUNCA entra en ninguna guarda.
VERDADERO = {
    "oscilador": {"dx/dt": ["v"], "dv/dt": ["v", "x"]},          # dv/dt = -0.9x - 0.05v
    "caida_con_roce": {"dx/dt": ["v"], "dv/dt": ["1", "v"]},     # dv/dt = 1.0 - 0.35v
}
EL_QUE_FUNCIONA = "oscilador"         # kappa cruda ~9: el caso de NO ROMPER
EL_QUE_SE_ABORTA = "caida_con_roce"   # kappa cruda 1.46e6: el caso de RESCATAR

METODO = {
    "prerregistro": 72,
    "tipo_de_medida": "umbral",   # cada corrida recupera la ley exacta o no, y cada guarda aborta o no
    "que_mide": ("si cambiar la guarda del motor de la kappa CRUDA a la kappa EQUILIBRADA por "
                 "normas de columna (a) rompe el sistema que hoy funciona, (b) rescata el que hoy "
                 "se aborta, (c) sigue callando sobre señal casi constante, y (d) se distingue en "
                 "algun veredicto de la linea base tonta, que es subir el tope y no tocar nada mas"),
    "comparten_datos": {
        "hay": True,
        "porque": "las TRES GUARDAS corren sobre la MISMA trayectoria de cada (sistema, semilla, "
                  "beta), porque es la unica forma de atribuir una diferencia a la guarda y no a "
                  "los datos. Lo que NO comparte nada es: semilla con semilla, sistema con "
                  "sistema, y beta con beta",
    },
    "linea_base": ("SUBIR EL TOPE a 1e16 y no tocar nada mas. Es tonta porque no entiende nada del "
                   "problema, y NO es comoda: el INFORME-78 ya midio que EMPATA con la "
                   "equilibrada en su barrido (aciertos por beta [7,7,7,7,7,7] las dos). Si nada "
                   "la distingue aqui tampoco, los datos no justifican preferir la equilibrada y "
                   "eso se escribe"),
    "formulas": [
        {"base": {"beta": 1.0}, "parametro": "beta", "factor": 10000.0, "esperado": "sube",
         "porque": "LA KAPPA CRUDA DE LA MATRIZ DE DISEÑO CRECE CON BETA. Cambiar la unidad de "
                   "tiempo divide la columna de velocidad por beta y multiplica el paso por beta, "
                   "asi que las columnas quedan con escalas cada vez mas dispares y el cociente "
                   "entre el mayor y el menor valor singular sube. No es una intuicion mia: es lo "
                   "que el INFORME-78 midio en el mundo amortiguado, de 2.06 a 165431792.5. "
                   "BASE 1.0 y NO 0, porque beta cero no es un cambio de unidades: es destruir la "
                   "columna"},
        {"base": {"beta": 10000.0}, "parametro": "beta", "factor": 0.0001, "esperado": "baja",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: un numero que solo crece "
                   "podria estar creciendo por cualquier motivo. Volver a la unidad original tiene "
                   "que devolver la kappa cruda a su valor pequeño, por la misma aritmetica leida "
                   "al reves"},
    ],
}

_MUNDOS = {}


def mundo(sistema, semilla):
    """La trayectoria de (sistema, semilla), construida UNA vez y reusada por las tres guardas y
    los seis beta. Sale de `escala`, que esta sellado: aqui no se simula nada nuevo."""
    clave = (str(sistema), int(semilla))
    if clave not in _MUNDOS:
        _MUNDOS[clave] = escala.SISTEMAS[sistema](semilla=int(semilla))
    return _MUNDOS[clave]


# --------------------------------------------------------------------- las tres guardas
def aborta(X, dt, guarda):
    """¿Esta guarda se niega a opinar sobre esta matriz? La kappa la calcula `unidades`, que esta
    sellado: aqui no se reimplementa ni el equilibrado ni el numero de condicion."""
    if guarda == "equilibrada":
        return bool(U.kappa_de_diseno(X, dt, equilibrada=True) > TOPE)
    crudo = U.kappa_de_diseno(X, dt, equilibrada=False)
    return bool(crudo > (TOPE_TONTO if guarda == "tonta" else TOPE))


def ley_bajo(X, dt, guarda):
    """El motor bajo una de las tres guardas. Son las MISMAS tres lineas de despacho que
    `unidades.ve_la_ley`, y se reescriben por una razon y no por comodidad: el suyo devuelve un
    booleano sobre LA LEY DEL OSCILADOR y aqui hace falta EL SOPORTE, para dos sistemas distintos.
    La Regla 31 comprueba que en el oscilador mi envoltorio y el suyo coinciden en las 45 corridas."""
    if guarda == "equilibrada":
        if aborta(X, dt, "equilibrada"):
            return None
        return sindy4.descubrir(X, dt=dt, tope_condicion=float("inf"), semilla=28)
    tope = TOPE_TONTO if guarda == "tonta" else TOPE
    return sindy4.descubrir(X, dt=dt, tope_condicion=tope, semilla=28)


def soporte(ley):
    return None if ley is None else {eq: sorted(n for n, _, _ in t)
                                     for eq, t in ley["terminos"].items()}


def recupera(ley, sistema):
    """RECUPERACION EXACTA: el soporte declarado es IGUAL al verdadero en las DOS ecuaciones. Ni un
    termino de mas ni uno de menos, y CALLAR CUENTA COMO FALLO. La misma medida dura del bloque 4."""
    return soporte(ley) == VERDADERO[sistema]


def probabilidad_al_menos(k, n, p=0.5):
    return float(sum(comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(k, n + 1)))


# ---------------------------------------------------------------------------- las medidas
def barrido(sistema, guarda):
    """Para cada beta: cuantas de las quince semillas recuperan exacto, y cuantas aborta la guarda."""
    filas = {}
    for beta in BETAS:
        aciertos, abortos = 0, 0
        for s in SEMILLAS:
            Xb, dtb = U.reunidades(mundo(sistema, s), beta)
            if aborta(Xb, dtb, guarda):
                abortos = abortos + 1
            aciertos = aciertos + (1 if recupera(ley_bajo(Xb, dtb, guarda), sistema) else 0)
        filas[f"{beta:g}"] = {"recupera": aciertos, "aborta": abortos}
    return filas


def alucina_sobre_nada(guarda):
    """CONTROL NEGATIVO, el caso del INFORME-54: señal casi constante, cinco amplitudes por semilla.
    NO hay ley que hallar, asi que CUALQUIER ley declarada —no solo la del oscilador— es una
    alucinacion. La escena se construye igual que en `unidades.habla_sobre_nada`."""
    declaradas = 0
    for s in SEMILLAS:
        rng = np.random.default_rng(int(s) + 9000)
        for amplitud in AMPLITUDES:
            plana = np.column_stack([np.full(escala.T, 1.5), np.zeros(escala.T)])
            plana = plana + rng.normal(0, amplitud, plana.shape)
            if ley_bajo(plana, escala.DT, guarda) is not None:
                declaradas = declaradas + 1
    return declaradas


def discrepancias_entre_equilibrada_y_tonta():
    """CRITERIO D, el que puede reprobar mi propia recomendacion: en cuantas corridas las dos
    candidatas dan VEREDICTOS DISTINTOS. Si son cero, los datos no justifican preferir la
    equilibrada a subir el tope, y el acta lo dice tal cual."""
    filas = []
    for sistema in sorted(VERDADERO):
        for beta in BETAS:
            for s in SEMILLAS:
                Xb, dtb = U.reunidades(mundo(sistema, s), beta)
                a, b = soporte(ley_bajo(Xb, dtb, "equilibrada")), soporte(ley_bajo(Xb, dtb, "tonta"))
                if a != b:
                    filas.append({"sistema": sistema, "beta": beta, "semilla": s,
                                  "equilibrada": a, "tonta": b, "donde": "sistema"})
    for s in SEMILLAS:
        rng = np.random.default_rng(int(s) + 9000)
        for amplitud in AMPLITUDES:
            plana = np.column_stack([np.full(escala.T, 1.5), np.zeros(escala.T)])
            plana = plana + rng.normal(0, amplitud, plana.shape)
            a = soporte(ley_bajo(plana, escala.DT, "equilibrada"))
            b = soporte(ley_bajo(plana, escala.DT, "tonta"))
            if a != b:
                filas.append({"amplitud": amplitud, "semilla": s, "equilibrada": a, "tonta": b,
                              "donde": "señal plana"})
    return filas


# ------------------- ENMIENDA 1: donde se distinguen las dos candidatas, medido DESPUES de correr
# NO ES UN CRITERIO Y NO RESCATA NINGUNO. El criterio D salio CERO: en las 255 corridas medidas la
# guarda equilibrada y la tonta NO discrepan ni una vez, asi que los datos del barrido no justifican
# preferir una a la otra. Eso reprueba el apoyo empirico de MI PROPIA recomendacion, y queda escrito.
#
# Lo que esto mide es otra cosa: si la diferencia existe EN PRINCIPIO, sobre tres matrices
# construidas a mano que separan las tres situaciones que una guarda de condicion tiene que
# distinguir. Construidas a mano a proposito: no son datos de Diego y no afirman nada sobre el.
#   A) DEGENERACION EXACTA — una columna repetida. Las tres guardas deben cazarla.
#   B) COLINEALIDAD REAL con las columnas YA bien escaladas — no hay nada que equilibrar, asi que
#      una guarda honesta tiene que cazarla igual.
#   C) SOLO UN CAMBIO DE UNIDADES, columnas independientes con escalas dispares — NINGUNA guarda
#      deberia cazarla: no hay degeneracion, solo reglas graduadas distintas.
# El caso B es el que importa: es el que el barrido nunca produjo.
CASOS_DE_PRINCIPIO = ("degeneracion_exacta", "colinealidad_real", "solo_un_cambio_de_unidades")


def matriz_de_principio(cual, n=200, semilla=7):
    """Las tres matrices del cuadro de la ENMIENDA 1. Construidas a mano, no medidas de Diego."""
    rng = np.random.default_rng(int(semilla))
    u, v = rng.normal(size=n), rng.normal(size=n)
    if cual == "degeneracion_exacta":
        return np.column_stack([np.arange(5.0), np.arange(5.0), np.ones(5)])
    if cual == "colinealidad_real":
        M = np.column_stack([u, u + 1e-8 * v, np.ones(n)])
        return M / np.linalg.norm(M, axis=0)      # columnas YA escaladas: nada que equilibrar
    if cual == "solo_un_cambio_de_unidades":
        return np.column_stack([u * 1e-6, v * 1e6, np.ones(n)])
    raise ValueError(f"caso desconocido: {cual!r}")


def quien_caza_que():
    """Que guarda caza cada uno de los tres casos de principio. Diagnostico, no criterio."""
    filas = {}
    for cual in CASOS_DE_PRINCIPIO:
        M = matriz_de_principio(cual)
        cruda, equilibrada = U.kappa(M), U.kappa(U.equilibrar(M))
        filas[cual] = {
            "kappa_cruda": cruda, "kappa_equilibrada": equilibrada,
            "la_caza_la_actual": bool(cruda > TOPE),
            "la_caza_la_tonta": bool(cruda > TOPE_TONTO),
            "la_caza_la_equilibrada": bool(equilibrada > TOPE),
        }
    return filas


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(beta=1.0):
    """La medida que las dos relaciones metamorficas mueven: la kappa CRUDA de la matriz de diseño
    del sistema que hoy se aborta, a esta unidad de tiempo."""
    Xb, dtb = U.reunidades(mundo(EL_QUE_SE_ABORTA, SEMILLAS[0]), float(beta))
    return float(U.kappa_de_diseno(Xb, dtb, equilibrada=False))


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **las tres guardas son tres guardas de verdad, los dos
    sistemas son el que funciona y el que se aborta, y la verdad declarada cabe en el diccionario?**
    Lo que esta ficha NO comprueba, y no es un olvido: ninguna tasa de recuperacion. Esas son los
    criterios A a E, es decir lo que el estudio existe para medir; exigirlas aqui las volveria
    tautologicas (error nº4)."""
    fallos = []
    if not CASOS_DE_PRINCIPIO:
        fallos.append("CASOS_DE_PRINCIPIO esta vacio: el cuadro de la ENMIENDA 1 se iteraria sobre "
                      "nada y saldria en verde diciendo que no hay diferencia de principio")
    if not SEMILLAS or not BETAS or not GUARDAS or not VERDADERO or not AMPLITUDES:
        fallos.append("alguna de las listas declaradas esta vacia: un barrido sobre vacio no mide "
                      "nada y aprobaria en verde")
    if len(set(GUARDAS)) != 3:
        fallos.append("no hay tres guardas distintas: sin la tonta no hay linea base")
    if TOPE_TONTO <= TOPE:
        fallos.append(f"la linea base tonta ({TOPE_TONTO}) no es mas laxa que la actual ({TOPE}): "
                      f"entonces no es la linea base que digo que es")
    fuera = {s: [t for eq in d.values() for t in eq if t not in sindy3.NOMBRES]
             for s, d in VERDADERO.items()}
    if any(fuera.values()):
        fallos.append(f"hay terminos verdaderos FUERA del diccionario de seis piezas: {fuera}. "
                      f"Ninguna guarda podria recuperarlos y el criterio no podria fallar nunca")
    # el reparto de papeles tiene que ser el que digo: uno pasa el tope crudo y el otro no
    X1, dt1 = U.reunidades(mundo(EL_QUE_FUNCIONA, SEMILLAS[0]), 1.0)
    X2, dt2 = U.reunidades(mundo(EL_QUE_SE_ABORTA, SEMILLAS[0]), 1.0)
    k1 = U.kappa_de_diseno(X1, dt1, equilibrada=False)
    k2 = U.kappa_de_diseno(X2, dt2, equilibrada=False)
    if not k1 < TOPE:
        fallos.append(f"el sistema que llamo 'el que funciona' tiene kappa cruda {k1}, por encima "
                      f"del tope: entonces no es el caso de NO ROMPER")
    if not k2 > TOPE:
        fallos.append(f"el sistema que llamo 'el que se aborta' tiene kappa cruda {k2}, por debajo "
                      f"del tope: entonces no hay nada que rescatar y el criterio B no puede fallar")
    if not U.kappa_de_diseno(X2, dt2, equilibrada=True) < TOPE:
        fallos.append("equilibrada, la kappa del sistema que se aborta SIGUE por encima del tope: "
                      "entonces la propuesta no puede rescatarlo y el criterio B es tautologico")
    if _metodo_medir(beta=10000.0) <= _metodo_medir(beta=1.0):
        fallos.append("subir beta NO sube la kappa cruda: entonces el barrido de unidades no barre "
                      "lo que digo que barre")
    if aborta(X2, dt2, "equilibrada") or not aborta(X2, dt2, "actual"):
        fallos.append("las guardas no se comportan como declaro sobre el caso de rescate")
    return {"aprueba": not fallos, "fallos": fallos,
            "nota": "la ficha comprueba el MECANISMO —tres guardas, el reparto de papeles de los "
                    "dos sistemas, el diccionario—, NO las tasas de recuperacion, que son el "
                    "resultado que el estudio existe para medir"}


def regla31(verbose=True):
    """LA REGLA 31 — cada pieza por los DOS lados, y el CONTROL POSITIVO que importa: en el
    oscilador mi envoltorio coincide con `unidades.ve_la_ley` en las 45 corridas."""
    fallos = []

    def caso(nombre, condicion):
        if not condicion:
            fallos.append(nombre)
        if verbose:
            print(f"  {'ok  ' if condicion else 'FALLO'} {nombre}")

    # --- EL CONTROL POSITIVO: mi envoltorio no cambia nada respecto al sellado
    acuerdos, total = 0, 0
    for g in GUARDAS:
        for s in SEMILLAS:
            X = mundo(EL_QUE_FUNCIONA, s)
            mio = bool(sindy4._es_la_ley(ley_bajo(X, escala.DT, g)))
            suyo = bool(U.ve_la_ley(X, escala.DT, g))
            total = total + 1
            acuerdos = acuerdos + (1 if mio == suyo else 0)
    caso(f"control positivo: mi envoltorio coincide con unidades.ve_la_ley en las {total} corridas "
         f"del oscilador", acuerdos == total and total == len(GUARDAS) * len(SEMILLAS))

    # --- EL JUICIO DE RECUPERACION EXACTA, por los dos lados
    class _LeyFalsa:
        pass

    def ley_de(terminos):
        return {"terminos": {eq: [(n, 1.0, 9.9) for n in ns] for eq, ns in terminos.items()}}

    caso("juicio: APRUEBA el soporte exacto del oscilador",
         recupera(ley_de({"dx/dt": ["v"], "dv/dt": ["v", "x"]}), "oscilador"))
    caso("juicio: RECHAZA un termino de MAS",
         not recupera(ley_de({"dx/dt": ["v"], "dv/dt": ["v", "x", "x2"]}), "oscilador"))
    caso("juicio: RECHAZA un termino de MENOS",
         not recupera(ley_de({"dx/dt": ["v"], "dv/dt": ["x"]}), "oscilador"))
    caso("juicio: RECHAZA el silencio — callar no es recuperar", not recupera(None, "oscilador"))
    caso("juicio: RECHAZA el soporte del OTRO sistema",
         not recupera(ley_de({"dx/dt": ["v"], "dv/dt": ["1", "v"]}), "oscilador"))
    caso("juicio: APRUEBA el soporte exacto de la caida con roce",
         recupera(ley_de({"dx/dt": ["v"], "dv/dt": ["1", "v"]}), "caida_con_roce"))

    # --- LAS TRES GUARDAS son tres, y se comportan como declaro
    X1, dt1 = U.reunidades(mundo(EL_QUE_FUNCIONA, SEMILLAS[0]), 1.0)
    X2, dt2 = U.reunidades(mundo(EL_QUE_SE_ABORTA, SEMILLAS[0]), 1.0)
    caso("guardas: la ACTUAL aborta el sistema que se aborta", aborta(X2, dt2, "actual"))
    caso("guardas: la EQUILIBRADA no lo aborta", not aborta(X2, dt2, "equilibrada"))
    caso("guardas: la TONTA tampoco lo aborta — por eso es la linea base y no un rival de paja",
         not aborta(X2, dt2, "tonta"))
    caso("guardas: NINGUNA aborta el sistema que funciona",
         not any(aborta(X1, dt1, g) for g in GUARDAS))
    caso("guardas: el tope tonto es mas laxo que el actual", TOPE_TONTO > TOPE)

    # --- EL BARRIDO DE UNIDADES mueve la kappa cruda y NO la equilibrada
    k_crudas = [U.kappa_de_diseno(*U.reunidades(mundo(EL_QUE_FUNCIONA, SEMILLAS[0]), b),
                                  equilibrada=False) for b in (1.0, 10000.0)]
    k_equis = [U.kappa_de_diseno(*U.reunidades(mundo(EL_QUE_FUNCIONA, SEMILLAS[0]), b),
                                 equilibrada=True) for b in (1.0, 10000.0)]
    caso("unidades: la kappa CRUDA sube mucho con beta", k_crudas[1] > 100.0 * k_crudas[0])
    caso("unidades: la kappa EQUILIBRADA apenas se mueve — es la razon de ser de la propuesta",
         abs(k_equis[1] - k_equis[0]) / max(k_equis[0], 1e-30) < 0.01)
    # EQUILIBRAR NO PUEDE BORRAR UN ESPACIO NULO EXACTO, y el umbral de esta prueba es el suelo de
    # ruido numerico y no el infinito: con una columna repetida el valor singular menor NO sale
    # exactamente cero en float64, sale al nivel del ruido, asi que kappa sale enorme pero FINITA.
    # Exigir infinito seria pedirle a un float mas cifras de las que tiene — el error nº32, que ya
    # me costo un criterio en el prerregistro-67.
    degenerada = np.column_stack([np.arange(5.0), np.arange(5.0), np.ones(5)])
    suelo = 1.0 / np.finfo(float).eps
    caso("unidades: equilibrar NO puede borrar un espacio nulo exacto — con una columna repetida la "
         "kappa equilibrada queda por encima del suelo de ruido numerico (1/eps)",
         U.kappa(U.equilibrar(degenerada)) > suelo)
    caso("unidades: y esa degeneracion la cazan LAS TRES guardas, la tonta incluida — su 1e16 "
         "tambien se queda corto",
         U.kappa(U.equilibrar(degenerada)) > TOPE_TONTO
         and U.kappa(degenerada) > TOPE)

    # --- LAS PROBABILIDADES (error nº26)
    caso("azar: P(X >= 15 | 15, 0.5) es 3.0517578125e-05",
         abs(probabilidad_al_menos(TODAS, len(SEMILLAS)) - 3.0517578125e-05) < 1e-15)
    caso("azar: '1 de 15' es casi seguro bajo el azar — por eso el criterio B2 se declara SIN "
         "valor estadistico",
         probabilidad_al_menos(1, 15) > 0.99)

    # --- EL CORTAFUEGOS: la verdad del simulador no entra en ninguna guarda
    import disciplina as D
    fuente = open(os.path.abspath(__file__), encoding="utf-8").read()
    for nombre in ("aborta", "ley_bajo", "soporte"):
        cuerpo = D._sin_prosa(fuente.split(f"def {nombre}(")[1].split("\ndef ")[0])
        caso(f"cortafuegos: {nombre}() no mira VERDADERO",
             "VERDADERO" not in cuerpo)
    # LAS AGUJAS SE ARMAN EN TIEMPO DE EJECUCION. Escritas enteras, la propia linea de la prueba
    # contendria el patron y el detector se cazaria a si mismo: paso ya con el error nº31 y con el
    # cortafuegos del bloque 5. La leccion sigue siendo la misma — estrechar el alcance, no lo que
    # deja pasar — y aqui ademas hay un caso que comprueba que la aguja SI casa de verdad.
    aguja_eq = "def " + "equilibrar("
    aguja_k = "def " + "kappa("
    caso("cortafuegos: este modulo NO reimplementa el equilibrado ni la kappa",
         aguja_eq not in fuente and aguja_k not in fuente)
    caso("cortafuegos: las dos agujas SI casan cuando la definicion esta de verdad — la excepcion "
         "no esconde una reimplementacion",
         aguja_eq in (aguja_eq + "M): pass") and aguja_k in (aguja_k + "M): pass"))
    caso("cortafuegos: este modulo NO escribe en sindy4 ni en unidades",
         ("sindy4." + "TOPE_CONDICION =") not in fuente
         and ("U." + "TOPE =") not in fuente
         and ("set" + "attr(sindy4") not in fuente)

    # --- LA FICHA
    caso("ficha: la ficha de sanidad aprueba", _metodo_sanidad()["aprueba"])

    if verbose:
        print(f"\nREGLA 31 de equilibrio: {'APRUEBA' if not fallos else f'{len(fallos)} FALLOS'}")
    return len(fallos)


def medir(salida=None):
    """LOS CINCO CRITERIOS DEL PRERREGISTRO-72, medidos y escritos."""
    barridos = {s: {g: barrido(s, g) for g in GUARDAS} for s in sorted(VERDADERO)}
    plana = {g: alucina_sobre_nada(g) for g in GUARDAS}
    discrepa = discrepancias_entre_equilibrada_y_tonta()

    uno = f"{BETAS[0]:g}"
    func = barridos[EL_QUE_FUNCIONA]
    abort = barridos[EL_QUE_SE_ABORTA]

    a_por_beta = {b: func["equilibrada"][b]["recupera"] >= func["actual"][b]["recupera"]
                  for b in func["actual"]}
    e_por_sistema = {s: len({barridos[s]["equilibrada"][b]["recupera"]
                             for b in barridos[s]["equilibrada"]}) == 1
                     for s in sorted(VERDADERO)}

    datos = {
        "prerregistro": 72,
        "semillas": list(SEMILLAS), "betas": list(BETAS), "guardas": list(GUARDAS),
        "tope": TOPE, "tope_tonto": TOPE_TONTO, "amplitudes": list(AMPLITUDES),
        "barridos": barridos,
        "alucinaciones_sobre_señal_plana_de_75": plana,
        "A_por_beta_la_equilibrada_no_pierde": a_por_beta,
        "A_aprueba": all(a_por_beta.values()),
        "B1_aborta_la_actual_de_15": abort["actual"][uno]["aborta"],
        "B1_aborta_la_equilibrada_de_15": abort["equilibrada"][uno]["aborta"],
        "B1_aprueba": (abort["actual"][uno]["aborta"] == TODAS
                       and abort["equilibrada"][uno]["aborta"] == 0),
        "B2_recupera_la_actual": abort["actual"][uno]["recupera"],
        "B2_recupera_la_equilibrada": abort["equilibrada"][uno]["recupera"],
        "B2_aprueba": (abort["equilibrada"][uno]["recupera"] >= MINIMO_RESCATE
                       and abort["actual"][uno]["recupera"] == 0),
        "B2_sin_valor_estadistico": ("'al menos 1 de 15' lo pasa casi cualquier cosa bajo p=0.5: "
                                     "P(X>=1|15,0.5) = %.10f. Es una REPLICA del bloque 4, que "
                                     "midio 2 de 15 con otras semillas, no una prueba"
                                     % probabilidad_al_menos(1, 15)),
        "C_alucinaciones_de_la_equilibrada": plana["equilibrada"],
        "C_aprueba": plana["equilibrada"] == 0,
        "D_corridas_en_que_discrepan_equilibrada_y_tonta": len(discrepa),
        "D_aprueba": len(discrepa) >= 1,
        "D_muestra_de_discrepancias": discrepa[:10],
        "D_si_es_cero_que_significa": ("los datos NO justifican preferir la guarda equilibrada a "
                                       "subir el tope, aunque tenga mejor argumento teorico. El "
                                       "INFORME-78 ya midio que empatan en su barrido"),
        "E_el_veredicto_de_la_equilibrada_no_cambia_con_las_unidades": e_por_sistema,
        "E_aprueba": all(e_por_sistema.values()),
        "E_y_la_tonta_tambien_lo_pasa": ("E demuestra que la guarda ACTUAL esta mal, no que la "
                                         "equilibrada sea mejor que la tonta: un tope de 1e16 no "
                                         "se activa casi nunca"),
        "abandono_se_declara": not all(a_por_beta.values()),
        "probabilidad_de_15_de_15": probabilidad_al_menos(TODAS, len(SEMILLAS)),
        "lo_que_no_se_afirma": ("no se afirma que la guarda equilibrada sea la correcta, solo si "
                                "rompe, rescata, calla, y si algo la distingue de subir el tope. "
                                "El bloque 4 midio que el tope era UNA causa del cero de la caida, "
                                "no LA causa, y la otra sigue sin medir"),
        "ENMIENDA_1_quien_caza_que": quien_caza_que(),
        "ENMIENDA_1_no_es_un_criterio": ("medido DESPUES de ver que el criterio D salio CERO. NO "
                                         "rescata ningun criterio: el apoyo empirico del barrido "
                                         "para preferir la equilibrada a subir el tope sigue "
                                         "siendo nulo. Mide si la diferencia existe EN PRINCIPIO, "
                                         "sobre tres matrices construidas a mano"),
        "nodos_con_experimento_fisico_propio": "0 de 4",
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="adoptar la kappa equilibrada (prerregistro-72)")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.regla31:
        return 1 if regla31() else 0
    if args.medir:
        datos = medir(args.salida)
        print(json.dumps({k: v for k, v in datos.items()
                          if k != "D_muestra_de_discrepancias"}, indent=2, ensure_ascii=False))
        return 0
    return 1 if regla31(verbose=False) else 0


if __name__ == "__main__":
    sys.exit(main())
