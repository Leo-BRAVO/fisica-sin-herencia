# zancada.py — ¿LA PENALIZACION POR DELGADEZ ES DE LA PERDIDA O DE LA ZANCADA?
# (prerregistro-75, FIRMADO 11-dic-2026, bloque 16 de la HOJA-DE-RUTA-01).
#
# LO ABRE EL INFORME-82 Y LO ORDENA EL DIRECTOR: va ANTES de cualquier otro bloque pendiente, y
# antes de llamar publicable al bloque 5.
#
# POR QUE ACOTA LO PUBLICABLE. El bloque 5 midio una curva limpia —el codificador de pixeles pasa de
# 0.2535 con un brazo de un pixel a 0.7649 con uno de ocho, con Spearman 1.0 sobre los seis puntos— y
# la lectura publicable seria "la perdida por pixel subpondera objetos delgados". PERO las dos
# arquitecturas reducen el lado a la CUARTA PARTE con dos convoluciones de zancada 2, asi que un
# brazo de un pixel PUEDE CAER ENTRE MUESTRAS. Si el problema fuera del MUESTREO y no de la PERDIDA,
# la afirmacion honesta seria "esta arquitectura no ve objetos delgados", que no es un hallazgo sobre
# la perdida por pixel y no da para un paper.
#
# QUE SE IMPORTA Y NO SE COPIA. De `grosor` —SELLADO— la escena, el entrenador con fabrica, la
# fraccion ocupada y el contador de parametros. De `ojos_keypoint` el R2 lineal. NINGUNO SE EDITA. Lo
# unico que escribo aqui son las arquitecturas reparametrizadas POR ZANCADA, y el criterio A exige
# que con zancada (2,2) reproduzcan las de `grosor` con tolerancia 1e-12 — no parecido: IGUAL.
#
# LA PERDIDA NO SE MUEVE: MSE plano en los tres casos. Moverla mezclaria las dos explicaciones, que
# es exactamente lo que este bloque viene a separar.
#
# LA LINEA BASE TONTA, Y ES LA QUE PUEDE MATAR EL HALLAZGO. Bajar la zancada AÑADE PARAMETROS: con
# zancada 1 el mapa es dieciseis veces mayor y la capa lineal del cuello crece con el. Asi que
# cualquier mejora podria ser CAPACIDAD y no muestreo. El brazo tonto es zancada (2,2) ENSANCHADA al
# mismo numero de parametros que (1,1), sin tocar la zancada. Si ensanchar solo da la misma mejora,
# lo que arregla el caso delgado es la capacidad, y este bloque no acota el bloque 5 — pero añade un
# aviso nuevo: que la curva de grosor es sensible a la capacidad.

import os
import sys
import json
import argparse

import numpy as np
import torch
from torch import nn

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import ojos_keypoint as OK                                                  # noqa: E402
import grosor as G                                                          # noqa: E402

# QUE ESTUDIA ESTE MODULO: el OJO de Diego, y en concreto si su ceguera a lo delgado viene de la
# perdida o de donde pone las muestras.
SUJETO = ("Pixel", "Keypoint")

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# cinco frescas: la mas alta usada antes en este repositorio es 991 (prerregistro-73)
SEMILLAS = (997, 1009, 1013, 1019, 1021)
ZANCADAS = ((2, 2), (2, 1), (1, 1))
ZANCADA_DE_HOY = (2, 2)             # la del bloque 5
ZANCADA_SIN_SUBMUESTREO = (1, 1)
GROSORES = (1, 8)                   # los extremos de la curva del bloque 5
LADO = G.LADO
ENCOGIMIENTO_MINIMO = 0.10          # criterio B
VENTAJA_MINIMA_SOBRE_EL_ENSANCHADO = 0.10   # criterio D
TOLERANCIA_DEL_CONTROL = 1e-12      # criterio A: IGUAL, no parecido

METODO = {
    "prerregistro": 75,
    "tipo_de_medida": "continua",   # R2 fuera de muestra; los criterios comparan promedios
    "que_mide": ("si la penalizacion que el bloque 5 midio sobre objetos delgados viene de la "
                 "PERDIDA por pixel o del MUESTREO de la convolucion, barriendo SOLO la zancada "
                 "del codificador sobre la MISMA escena y con la perdida congelada; y si cualquier "
                 "mejora al bajar la zancada se explica por la CAPACIDAD que eso añade"),
    "comparten_datos": {
        "hay": True,
        "porque": "las tres zancadas, las dos arquitecturas y el brazo ensanchado se entrenan sobre "
                  "EXACTAMENTE la misma escena y la misma semilla, porque es la unica forma de "
                  "atribuir una diferencia a la zancada y no a los datos. Lo que NO comparte nada "
                  "es: semilla con semilla, y grosor con grosor",
    },
    "linea_base": ("zancada (2,2) ENSANCHADA al mismo numero de parametros que (1,1), sin tocar la "
                   "zancada. Bajar la zancada añade parametros, asi que sin este brazo cualquier "
                   "mejora podria ser capacidad y no muestreo. Es la que puede matar el hallazgo"),
    "formulas": [
        {"base": {"zancada": 1}, "parametro": "zancada", "factor": 2.0, "esperado": "baja",
         "porque": "EL LADO DEL MAPA DE RASGOS SE DIVIDE POR LA ZANCADA, dos veces. Con dos "
                   "convoluciones de zancada s el mapa mide lado/s^2, asi que doblar la zancada "
                   "divide el lado del mapa por dos. Es aritmetica de la convolucion, no una "
                   "intuicion mia, y es la cantidad cuyo efecto el bloque viene a medir. BASE 1 y "
                   "NO 0: una zancada cero no existe — el descuido de multiplicar cero por algo ya "
                   "tumbo cuatro relaciones metamorficas en el bloque 3b"},
        {"base": {"zancada": 2}, "parametro": "zancada", "factor": 0.5, "esperado": "sube",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: un numero que solo baja "
                   "podria estar bajando por cualquier motivo. Volver a zancada 1 tiene que "
                   "AGRANDAR el mapa, por la misma aritmetica leida al reves"},
    ],
}


# ----------------------------------------- las arquitecturas, reparametrizadas POR ZANCADA
# Con dos convoluciones de zancadas (s1, s2) el mapa mide lado // (s1*s2), y el decodificador tiene
# que devolver el tamaño de la entrada: por eso sus dos transpuestas llevan LAS MISMAS zancadas en
# orden inverso. Con (2,2) esto es, pieza por pieza, la arquitectura de `grosor`, y el criterio A lo
# exige con tolerancia 1e-12.
def _mapa(lado, zancada):
    return int(lado) // (int(zancada[0]) * int(zancada[1]))


def _nucleo(s):
    """Nucleo y relleno de la transpuesta que deshace una convolucion de zancada s. Con s=2 son los
    4 y 1 de `grosor`; con s=1, un nucleo 3 con relleno 1, que conserva el tamaño."""
    return (4, 2, 1) if int(s) == 2 else (3, 1, 1)


class PixelZ(nn.Module):
    def __init__(self, lado=LADO, zancada=ZANCADA_DE_HOY, d=8, canales=(16, 32)):
        super().__init__()
        c1, c2 = int(canales[0]), int(canales[1])
        self.m = _mapa(lado, zancada)
        self.c2 = c2
        k1, s1, p1 = _nucleo(zancada[1])
        k2, s2, p2 = _nucleo(zancada[0])
        self.e = nn.Sequential(nn.Conv2d(1, c1, 3, int(zancada[0]), 1), nn.ReLU(),
                               nn.Conv2d(c1, c2, 3, int(zancada[1]), 1), nn.ReLU(),
                               nn.Flatten(), nn.Linear(c2 * self.m * self.m, d))
        self.dec = nn.Sequential(nn.Linear(d, c2 * self.m * self.m), nn.ReLU(),
                                 nn.Unflatten(1, (c2, self.m, self.m)),
                                 nn.ConvTranspose2d(c2, c1, k1, s1, p1), nn.ReLU(),
                                 nn.ConvTranspose2d(c1, 1, k2, s2, p2))

    def z(self, x):
        return self.e(x)

    def forward(self, x):
        return self.dec(self.e(x))


class KeypointZ(nn.Module):
    def __init__(self, lado=LADO, zancada=ZANCADA_DE_HOY, k=2, canales=(16, 32)):
        super().__init__()
        c1, c2 = int(canales[0]), int(canales[1])
        self.k, self.m = int(k), _mapa(lado, zancada)
        k1, s1, p1 = _nucleo(zancada[1])
        k2, s2, p2 = _nucleo(zancada[0])
        self.f = nn.Sequential(nn.Conv2d(1, c1, 3, int(zancada[0]), 1), nn.ReLU(),
                               nn.Conv2d(c1, k, 3, int(zancada[1]), 1))
        self.dec = nn.Sequential(nn.Linear(2 * k, c2 * self.m * self.m), nn.ReLU(),
                                 nn.Unflatten(1, (c2, self.m, self.m)),
                                 nn.ConvTranspose2d(c2, c1, k1, s1, p1), nn.ReLU(),
                                 nn.ConvTranspose2d(c1, 1, k2, s2, p2))

    def z(self, x):
        mapa = self.f(x)
        B, k, h, w = mapa.shape
        p = torch.softmax(mapa.reshape(B, k, -1), -1).reshape(B, k, h, w)
        gx = torch.linspace(-1, 1, w, device=x.device)
        gy = torch.linspace(-1, 1, h, device=x.device)
        return torch.cat([(p.sum(2) * gx).sum(-1), (p.sum(3) * gy).sum(-1)], 1)

    def forward(self, x):
        return self.dec(self.z(x))


def canales_para_igualar(objetivo, lado=LADO, zancada=ZANCADA_DE_HOY):
    """LA LINEA BASE TONTA: cuantos canales hay que poner, SIN tocar la zancada, para llegar al
    numero de parametros de otra configuracion. Se busca el ancho mas cercano por debajo o igual, y
    el numero real al que se llega se REPORTA: no se afirma una igualdad que no existe."""
    # LA LISTA SE CONSTRUYE Y LUEGO SE ELIGE, sin una variable que se pise dentro del bucle: LA
    # PUERTA cerro la primera version de este archivo por eso mismo, y es el error nº7 del catalogo.
    cabe = [(ancho, 2 * ancho) for ancho in range(16, 1025, 8)
            if G._cuantos_parametros(PixelZ(lado, zancada, canales=(ancho, 2 * ancho))) <= objetivo]
    return cabe[-1] if cabe else (16, 32)


# --------------------------------------------------------------------------- la medida
def _r2_de(arquitectura, X, verdad, semilla, zancada, lado=LADO, canales=(16, 32)):
    """Entrena y mide. El entrenador es el de `grosor`, que recibe una FABRICA y siembra ANTES de
    construir: asi la semilla controla tambien los pesos iniciales (arreglo del error nº16)."""
    def construir():
        if arquitectura == "pixel_mse":
            return PixelZ(lado, zancada, canales=canales)
        return KeypointZ(lado, zancada, canales=canales)
    entrenado, perdida = G.entrenar_con_peso(construir, X, w=None, semilla=semilla)
    with torch.no_grad():
        Z = entrenado.z(X).numpy()
    return {"r2": round(OK.r2_lineal(Z, verdad), 4),
            "perdida_final": round(float(perdida), 6),
            "diverge": not np.isfinite(perdida),
            "parametros": G._cuantos_parametros(construir())}


def una(semilla, grosor, zancada, canales=(16, 32)):
    vids, verdad = G.escena(semilla, grosor, LADO)
    X = torch.tensor(vids)
    return {arq: _r2_de(arq, X, verdad, semilla, zancada, canales=canales)
            for arq in ("pixel_mse", "keypoint_softmax")}


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(zancada=1):
    """La medida que las dos relaciones metamorficas mueven: el LADO DEL MAPA DE RASGOS con dos
    convoluciones de esa zancada. Es aritmetica de la convolucion."""
    s = max(1, int(round(float(zancada))))
    return float(_mapa(LADO, (s, s)))


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **con zancada (2,2) soy EXACTAMENTE el bloque 5, el
    decodificador devuelve el tamaño de la entrada en las tres zancadas, y el brazo ensanchado llega
    de verdad a los parametros que digo?** Lo que esta ficha NO comprueba, y no es un olvido: ningun
    R2 ni ninguna brecha. Esos son los criterios A a E, es decir lo que el estudio existe para medir;
    exigirlos aqui los volveria tautologicos (error nº4)."""
    fallos = []
    if not SEMILLAS or not ZANCADAS or not GROSORES:
        fallos.append("alguna de las listas declaradas esta vacia: un barrido sobre vacio no mide "
                      "nada y aprobaria en verde")
    if ZANCADA_DE_HOY not in ZANCADAS or ZANCADA_SIN_SUBMUESTREO not in ZANCADAS:
        fallos.append("la rejilla no contiene la zancada de hoy y la de sin submuestreo: sin las "
                      "dos, el criterio B no se puede evaluar")
    # el mapa se encoge con la zancada, y no al contrario
    if not _mapa(LADO, (1, 1)) > _mapa(LADO, (2, 1)) > _mapa(LADO, (2, 2)):
        fallos.append("el lado del mapa no decrece al subir la zancada: la aritmetica esta mal")
    # con (2,2) soy el bloque 5, pieza por pieza
    for arq, mio, suyo in (("pixel", PixelZ(LADO, ZANCADA_DE_HOY), G.PixelN(LADO)),
                           ("keypoint", KeypointZ(LADO, ZANCADA_DE_HOY), G.KeypointN(LADO))):
        if G._cuantos_parametros(mio) != G._cuantos_parametros(suyo):
            fallos.append(f"la {arq} con zancada (2,2) tiene {G._cuantos_parametros(mio)} "
                          f"parametros y la de grosor.py {G._cuantos_parametros(suyo)}: no soy el "
                          f"bloque 5 y la comparacion no mide la zancada")
    # el decodificador devuelve el tamaño de la entrada en LAS TRES zancadas
    with torch.no_grad():
        entrada = torch.zeros((2, 1, LADO, LADO))
        for z in ZANCADAS:
            for clase in (PixelZ, KeypointZ):
                salida = clase(LADO, z)(entrada)
                if salida.shape != entrada.shape:
                    fallos.append(f"{clase.__name__} con zancada {z} devuelve {tuple(salida.shape)} "
                                  f"y la entrada es {tuple(entrada.shape)}")
    # el brazo ensanchado llega de verdad a donde digo
    objetivo = G._cuantos_parametros(PixelZ(LADO, ZANCADA_SIN_SUBMUESTREO))
    c = canales_para_igualar(objetivo)
    logrado = G._cuantos_parametros(PixelZ(LADO, ZANCADA_DE_HOY, canales=c))
    if logrado > objetivo:
        fallos.append(f"el brazo ensanchado se pasa del objetivo: {logrado} > {objetivo}")
    if logrado < objetivo * 0.5:
        fallos.append(f"el brazo ensanchado se queda MUY corto ({logrado} contra {objetivo}): "
                      f"entonces no es un rival de capacidad y el criterio D no puede fallar")
    if c == (16, 32):
        fallos.append("el brazo ensanchado no ensancha nada: sigue en los canales de siempre")
    if _metodo_medir(zancada=2) >= _metodo_medir(zancada=1):
        fallos.append("subir la zancada NO encoge el mapa: la aritmetica esta mal")
    return {"aprueba": not fallos, "fallos": fallos,
            "nota": "la ficha comprueba el MECANISMO —que con (2,2) sea el bloque 5, que el "
                    "decodificador cuadre en las tres zancadas y que el brazo ensanchado ensanche—, "
                    "NO los R2, que son el resultado que el estudio existe para medir"}


def regla31(verbose=True):
    """LA REGLA 31 — y el control positivo que manda: con zancada (2,2) el R2 es IGUAL al de
    `grosor.py`, con la misma semilla y la misma escena, a 1e-12. No parecido: igual."""
    fallos = []

    def caso(nombre, condicion):
        if not condicion:
            fallos.append(nombre)
        if verbose:
            print(f"  {'ok  ' if condicion else 'FALLO'} {nombre}")

    # --- EL CONTROL POSITIVO, criterio A
    vids, verdad = G.escena(SEMILLAS[0], 1, LADO)
    X = torch.tensor(vids)
    for arq in ("pixel_mse", "keypoint_softmax"):
        mio = _r2_de(arq, X, verdad, SEMILLAS[0], ZANCADA_DE_HOY)["r2"]
        suyo = G._r2_de(arq, X, verdad, SEMILLAS[0], w=None, lado=LADO)["r2"]
        caso(f"control positivo: {arq} con zancada (2,2) da el MISMO R2 que grosor.py "
             f"({mio} contra {suyo})", abs(mio - suyo) <= TOLERANCIA_DEL_CONTROL)

    # --- LA ARITMETICA DEL MAPA, por los dos lados
    caso("mapa: con (2,2) el lado es un cuarto", _mapa(32, (2, 2)) == 8)
    caso("mapa: con (2,1) el lado es la mitad", _mapa(32, (2, 1)) == 16)
    caso("mapa: con (1,1) el lado NO se encoge", _mapa(32, (1, 1)) == 32)
    caso("mapa: subir la zancada encoge, y no al contrario",
         _mapa(32, (1, 1)) > _mapa(32, (2, 1)) > _mapa(32, (2, 2)))

    # --- EL DECODIFICADOR CUADRA en las tres zancadas
    with torch.no_grad():
        entrada = torch.zeros((2, 1, LADO, LADO))
        for z in ZANCADAS:
            caso(f"decodificador: con zancada {z} devuelve el tamaño de la entrada",
                 PixelZ(LADO, z)(entrada).shape == entrada.shape
                 and KeypointZ(LADO, z)(entrada).shape == entrada.shape)
        caso("latente: el del Keypoint son 4 numeros en las tres zancadas — son coordenadas",
             all(KeypointZ(LADO, z).z(entrada).shape[1] == 4 for z in ZANCADAS))

    # --- LOS PARAMETROS: bajar la zancada añade, y por eso hace falta el brazo tonto
    p22 = G._cuantos_parametros(PixelZ(LADO, (2, 2)))
    p11 = G._cuantos_parametros(PixelZ(LADO, (1, 1)))
    caso(f"parametros: bajar la zancada AÑADE parametros ({p22} -> {p11}), que es la razon de ser "
         f"del brazo tonto", p11 > p22)
    c = canales_para_igualar(p11)
    pens = G._cuantos_parametros(PixelZ(LADO, (2, 2), canales=c))
    caso(f"tonto: el ensanchado llega a {pens} sin pasar de {p11}", p22 < pens <= p11)
    caso("tonto: y ensancha de verdad — no se queda en los canales de siempre", c != (16, 32))
    caso("tonto: NO toca la zancada", _mapa(LADO, (2, 2)) == _mapa(LADO, ZANCADA_DE_HOY))

    # --- LA ESCENA es la del bloque 5, sin tocarla
    caso("escena: al grosor 1 es la que grosor.py construye, pixel a pixel",
         np.array_equal(G.escena(SEMILLAS[0], 1, LADO)[0], vids))
    caso("escena: al grosor 8 YA NO es la misma",
         not np.array_equal(G.escena(SEMILLAS[0], 8, LADO)[0], vids))
    caso("escena: la fraccion ocupada crece con el grosor",
         G.fraccion_ocupada(SEMILLAS[0], 8, LADO) > G.fraccion_ocupada(SEMILLAS[0], 1, LADO))

    # --- LA PERDIDA NO SE MUEVE: el cortafuegos del bloque
    import disciplina as D
    fuente = open(os.path.abspath(__file__), encoding="utf-8").read()
    cuerpo = D._sin_prosa(fuente.split("def _r2_de(")[1].split("\ndef ")[0])
    caso("cortafuegos: _r2_de() entrena SIEMPRE con w=None — la perdida no se mueve en este bloque",
         "w=None" in cuerpo and "peso_de_movimiento" not in cuerpo
         and "peso_barajado" not in cuerpo)
    aguja = "def " + "escena("
    caso("cortafuegos: este modulo NO reimplementa la escena", aguja not in fuente)
    caso("cortafuegos: la aguja SI casa cuando la definicion esta de verdad",
         aguja in (aguja + "s, g): pass"))

    # --- LA FICHA
    caso("ficha: la ficha de sanidad aprueba", _metodo_sanidad()["aprueba"])

    if verbose:
        print(f"\nREGLA 31 de zancada: {'APRUEBA' if not fallos else f'{len(fallos)} FALLOS'}")
    return len(fallos)


def medir(salida=None):
    """LOS CINCO CRITERIOS DEL PRERREGISTRO-75, medidos y escritos."""
    rejilla = {}
    for z in ZANCADAS:
        clave = f"{z[0]}-{z[1]}"
        rejilla[clave] = {}
        for g in GROSORES:
            celdas = [una(s, g, z) for s in SEMILLAS]
            rejilla[clave][str(g)] = {
                "pixel_mse": [c["pixel_mse"]["r2"] for c in celdas],
                "keypoint_softmax": [c["keypoint_softmax"]["r2"] for c in celdas],
                "parametros_pixel": celdas[0]["pixel_mse"]["parametros"],
            }

    objetivo = G._cuantos_parametros(PixelZ(LADO, ZANCADA_SIN_SUBMUESTREO))
    canales = canales_para_igualar(objetivo)
    ensanchado = {}
    for g in GROSORES:
        celdas = [una(s, g, ZANCADA_DE_HOY, canales=canales) for s in SEMILLAS]
        ensanchado[str(g)] = {
            "pixel_mse": [c["pixel_mse"]["r2"] for c in celdas],
            "keypoint_softmax": [c["keypoint_softmax"]["r2"] for c in celdas],
            "parametros_pixel": celdas[0]["pixel_mse"]["parametros"],
        }

    def medio(d, g, arq="pixel_mse"):
        return float(np.mean(d[str(g)][arq]))

    hoy, sin_sub, medio_z = "2-2", "1-1", "2-1"
    brechas = {k: medio(rejilla[k], GROSORES[-1]) - medio(rejilla[k], GROSORES[0])
               for k in rejilla}
    encogimiento = brechas[hoy] - brechas[sin_sub]
    delgado = {k: medio(rejilla[k], GROSORES[0]) for k in rejilla}
    delgado_ensanchado = medio(ensanchado, GROSORES[0])

    control = {}
    vids, verdad = G.escena(SEMILLAS[0], 1, LADO)
    X = torch.tensor(vids)
    for arq in ("pixel_mse", "keypoint_softmax"):
        mio = _r2_de(arq, X, verdad, SEMILLAS[0], ZANCADA_DE_HOY)["r2"]
        suyo = G._r2_de(arq, X, verdad, SEMILLAS[0], w=None, lado=LADO)["r2"]
        control[arq] = {"mio": mio, "de_grosor": suyo, "diferencia": abs(mio - suyo)}

    datos = {
        "prerregistro": 75,
        "semillas": list(SEMILLAS), "zancadas": [list(z) for z in ZANCADAS],
        "grosores": list(GROSORES), "lado": LADO,
        "encogimiento_minimo": ENCOGIMIENTO_MINIMO,
        "ventaja_minima_sobre_el_ensanchado": VENTAJA_MINIMA_SOBRE_EL_ENSANCHADO,
        "tolerancia_del_control": TOLERANCIA_DEL_CONTROL,
        "rejilla": rejilla,
        "brazo_ensanchado": ensanchado,
        "canales_del_ensanchado": list(canales),
        "parametros_objetivo_del_ensanchado": objetivo,
        "A_control_positivo": control,
        "A_aprueba": all(v["diferencia"] <= TOLERANCIA_DEL_CONTROL for v in control.values()),
        "B_brechas_de_grosor_por_zancada": brechas,
        "B_encogimiento_de_22_a_11": encogimiento,
        "B_aprueba": encogimiento >= ENCOGIMIENTO_MINIMO,
        "B_que_significa": ("si el encogimiento llega a 0.10 el MUESTREO contribuye de forma "
                            "medible y la afirmacion del bloque 5 lleva 'en esta arquitectura'; si "
                            "no llega, la penalizacion es de la PERDIDA y el bloque 5 queda como "
                            "esta. Las dos salidas son publicables"),
        "C_r2_al_grosor_1_por_zancada": delgado,
        "C_aprueba": delgado[sin_sub] > delgado[medio_z] > delgado[hoy],
        "D_r2_al_grosor_1_del_ensanchado": delgado_ensanchado,
        "D_ventaja_de_11_sobre_el_ensanchado": delgado[sin_sub] - delgado_ensanchado,
        "D_aprueba": (delgado[sin_sub] - delgado_ensanchado) >= VENTAJA_MINIMA_SOBRE_EL_ENSANCHADO,
        "D_que_significa": ("si el ensanchado iguala o supera a (1,1), lo que arregla el caso "
                            "delgado es la CAPACIDAD y no el muestreo: este bloque no acota el "
                            "bloque 5 pero añade un aviso nuevo, que la curva de grosor es "
                            "sensible a la capacidad"),
        "E_se_reportan_las_tres_zancadas": sorted(rejilla.keys()) == ["1-1", "2-1", "2-2"],
        "abandono_se_declara": not all(v["diferencia"] <= TOLERANCIA_DEL_CONTROL
                                       for v in control.values()),
        "lo_que_no_se_afirma": ("la zancada NO es la unica alternativa a la perdida —hay el tamaño "
                                "del nucleo, el relleno, la profundidad— y aqui solo se mide la "
                                "zancada. Un resultado negativo en B NO prueba que la penalizacion "
                                "sea de la perdida: prueba que NO es de la zancada, que es menos. "
                                "Y dos grosores no son una curva"),
        "nodos_con_experimento_fisico_propio": "0 de 4",
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="¿la perdida o la zancada? (prerregistro-75)")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.regla31:
        return 1 if regla31() else 0
    if args.medir:
        d = medir(args.salida)
        print(json.dumps({k: v for k, v in d.items() if k != "rejilla"},
                         indent=2, ensure_ascii=False))
        return 0
    return 1 if regla31(verbose=False) else 0


if __name__ == "__main__":
    sys.exit(main())
