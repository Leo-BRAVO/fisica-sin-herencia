# grosor.py — LA CURVA DE GROSOR, Y SI PONDERAR EL MSE POR MOVIMIENTO ARREGLA EL CASO DELGADO
# (prerregistro-71, FIRMADO 11-dic-2026, bloque 5 de la HOJA-DE-RUTA-01).
#
# EL HUECO. La perdida por pixel trata todos los pixeles igual, asi que un objeto DELGADO ocupa
# pocos pixeles, contribuye poco a la perdida, y el codificador puede ignorarlo sin pagar casi nada.
# Eso explicaria el dato del INFORME-67: el R2 cae de 0.63-0.78 con un disco compacto a 0.18-0.39
# con un brazo de un pixel.
#
# POR QUE DOS PUNTOS NO BASTAN, y es la razon de existir de este modulo. Esos dos puntos vienen de
# DOS ESCENAS DISTINTAS, asi que admiten otra explicacion: que el brazo articulado sea mas dificil
# POR ARTICULADO y no por delgado. Aqui se barre SOLO EL GROSOR sobre LA MISMA escena.
#
# QUE SE IMPORTA Y NO SE COPIA. `ojos_brazo._linea` dibuja el segmento y `ojos_brazo.escena` da la
# geometria; `ojos_keypoint` da las dos arquitecturas, el entrenamiento y el R2 lineal. NINGUNO DE
# LOS DOS SE EDITA. El grosor se consigue DILATANDO la mascara que su propia `_linea` dibuja, asi
# que AL GROSOR 1 LA ESCENA ES IDENTICA PIXEL A PIXEL a la del prerregistro-57 — y la Regla 31 lo
# comprueba comparando los arreglos, no mi palabra.
#
# LA PERDIDA PONDERADA, Y LA NORMALIZACION QUE NO ES COSMETICA. w = max(|I_t - I_{t-1}|, PISO),
# normalizada a media 1. Sin normalizar, ponderar cambiaria LA ESCALA DEL GRADIENTE y estariamos
# midiendo un cambio de tasa de aprendizaje disfrazado de mejora.
#
# LA LINEA BASE TONTA: EL MISMO PESO EN EL SITIO EQUIVOCADO. Los mismos valores de w con las
# posiciones de los pixeles PERMUTADAS dentro de cada cuadro. Misma distribucion, misma media, misma
# varianza, otro sitio. Si ponderar por cualquier cosa ayuda igual, lo que ayuda no es el movimiento.
# Es el nulo por barajado de esta casa, aplicado a los pixeles.
#
# NO SE RECLAMA ORIGINALIDAD sobre la perdida ponderada: ponderar una reconstruccion por movimiento
# o por saliencia esta publicado. Lo que parece no estar medido es que la perdida por pixel
# SUBPONDERE OBJETOS DELGADOS de forma cuantificable, y eso es lo que mide la curva. Verificarlo es
# del bloque 10 y no se reclama nada hasta entonces.

import os
import sys
import json
import argparse
from math import comb

import numpy as np
import torch
from torch import nn

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import ojos_keypoint as OK                                                  # noqa: E402
import ojos_brazo as OB                                                     # noqa: E402

# QUE ESTUDIA ESTE MODULO: el OJO de Diego y la perdida con que se entrena.
SUJETO = ("Pixel", "Keypoint")

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# cinco frescas: la mas alta usada antes en este repositorio es 811 (prerregistro-70)
SEMILLAS = (821, 823, 827, 829, 839)
GROSORES = (1, 2, 3, 4, 6, 8)
LADO = 32
LADO_GRANDE = 64                 # criterio F: el riesgo declarado
GROSORES_GRANDES = (1, 2)
PISO_DEL_PESO = 0.05
SEMILLA_DEL_BARAJADO = 9001
MEJORA_MINIMA = 0.10             # criterios D y E
SALTO_MINIMO_EN_LA_CURVA = 0.20  # criterio A
SPEARMAN_MINIMO = 0.8            # criterio B
TODAS_A_FAVOR = len(SEMILLAS)    # 5 de 5. P(X >= 5 | 5, 0.5) = 0.03125
R2_QUE_ABANDONA = 0.60           # si el caso delgado ya se ve, no hay nada que arreglar

METODO = {
    "prerregistro": 71,
    "tipo_de_medida": "continua",   # el R2 es continuo; los criterios D, E y F cuentan semillas
    "que_mide": ("como cambia el R2 de la posicion verdadera recuperable linealmente del latente "
                 "cuando lo UNICO que cambia es el GROSOR del brazo, con los dos cuellos de "
                 "botella; y si ponderar el MSE por la diferencia entre cuadros consecutivos "
                 "mejora el caso delgado mas que el mismo peso con los pixeles barajados"),
    "comparten_datos": {
        "hay": True,
        "porque": "las dos arquitecturas y las tres perdidas se entrenan sobre EXACTAMENTE la "
                  "misma escena y la misma semilla — esa es la definicion de la comparacion. Lo "
                  "que NO comparte nada es: semilla con semilla, y grosor con grosor, porque "
                  "cambiar el grosor es el experimento",
    },
    "linea_base": ("DOS, y las dos duras. (1) el codificador de HOY, `Pixel` con MSE plano, que es "
                   "exactamente lo que Diego usa y no un rival de paja (Regla 11). (2) EL MISMO "
                   "PESO BARAJADO: los valores del peso de movimiento con las posiciones de los "
                   "pixeles permutadas. Misma distribucion y misma media; si ayuda igual, lo que "
                   "ayuda no es el movimiento sino ponderar"),
    "formulas": [
        {"base": {"grosor": 1}, "parametro": "grosor", "factor": 8.0, "esperado": "sube",
         "porque": "LA FRACCION DE PIXELES OCUPADA crece con el grosor: dilatar una mascara solo "
                   "puede añadir pixeles encendidos, nunca quitarlos. Es algebra de conjuntos "
                   "sobre la dilatacion, no una intuicion mia, y es la cantidad que el criterio A "
                   "necesita medida y no supuesta. BASE 1 y NO 0: con grosor cero no hay brazo, la "
                   "fraccion es cero y multiplicar cero por ocho sigue siendo cero — descuido que "
                   "ya tumbo cuatro relaciones metamorficas en el bloque 3b"},
        {"base": {"grosor": 8}, "parametro": "grosor", "factor": 0.125, "esperado": "baja",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: un contador que solo "
                   "crece podria estar creciendo por cualquier motivo. Adelgazar el brazo tiene "
                   "que ENCOGER la fraccion ocupada, por la misma inclusion leida al reves"},
    ],
}


# --------------------------------------------------------- la escena, con el grosor como unica
# ---------------------------------------------------------- cosa que cambia
def _dilatar(mascara, grosor):
    """Dilata con un cuadrado de lado `grosor`. CON GROSOR 1 DEVUELVE LA MASCARA INTACTA, y de ahi
    sale la identidad pixel a pixel con el prerregistro-57."""
    g = int(grosor)
    if g <= 1:
        return mascara
    desplazadas = []
    for dy in range(g):
        for dx in range(g):
            desplazadas.append(np.roll(np.roll(mascara, dy - (g - 1) // 2, axis=0),
                                       dx - (g - 1) // 2, axis=1))
    return np.maximum.reduce(desplazadas)


def escena(semilla=821, grosor=1, lado=LADO, ruido_sensor=0.0):
    """El brazo de dos segmentos del prerregistro-57, con el GROSOR como unica cosa que cambia. La
    geometria —los dos angulos a frecuencias distintas— es la suya, y el segmento lo dibuja SU
    `_linea`. La verdad, la posicion del extremo, la ponemos nosotros y SOLO sirve para evaluar."""
    n, t_total = int(lado), OB.T
    rng = np.random.default_rng(int(semilla))
    fondo = rng.normal(0.5, 0.15, (n, n)).astype(np.float32)
    t = np.arange(t_total) * 0.05
    a1 = 0.9 * t + rng.uniform(0, 2 * np.pi)
    a2 = 1.4 * t + rng.uniform(0, 2 * np.pi)
    bx = by = n / 2.0
    largo = 6.0 * n / 32.0           # el brazo escala con el lienzo: a 64 mide el doble de pixeles
    cx, cy = bx + largo * np.cos(a1), by + largo * np.sin(a1)
    ex, ey = cx + largo * np.cos(a1 + a2), cy + largo * np.sin(a1 + a2)
    vids = np.tile(fondo, (t_total, 1, 1))
    for i in range(t_total):
        trazo = np.zeros((n, n), dtype=np.float32)
        OB._linea(trazo, bx, by, cx[i], cy[i])
        OB._linea(trazo, cx[i], cy[i], ex[i], ey[i])
        gorda = _dilatar(trazo, grosor)
        vids[i] = np.where(gorda > 0, 1.0, vids[i])
    if ruido_sensor:
        vids = vids + rng.normal(0, float(ruido_sensor), vids.shape).astype(np.float32)
    return vids[:, None, :, :], np.stack([ex, ey], 1).astype(np.float32)


def fraccion_ocupada(semilla=821, grosor=1, lado=LADO):
    """Que fraccion de los pixeles ocupa el brazo. SE MIDE, no se supone."""
    return float((escena(semilla, grosor, lado)[0] > 0.99).mean())


# --------------------------------------------------------- los pesos de la perdida
def peso_de_movimiento(X, piso=PISO_DEL_PESO):
    """|I_t - I_{t-1}| con piso, normalizado a MEDIA 1. La normalizacion no es cosmetica: sin ella
    ponderar cambiaria la escala del gradiente y mediriamos un cambio de tasa de aprendizaje."""
    dif = torch.abs(X - torch.roll(X, 1, dims=0))
    dif[0] = torch.abs(X[1] - X[0]) if len(X) > 1 else dif[0]
    w = torch.clamp(dif, min=float(piso))
    return w / w.mean()


def peso_barajado(w, semilla=SEMILLA_DEL_BARAJADO):
    """LA LINEA BASE TONTA: los MISMOS valores, con las posiciones de los pixeles permutadas dentro
    de cada cuadro. Misma distribucion, misma media, misma varianza — otro sitio."""
    rng = np.random.default_rng(int(semilla))
    plano = w.reshape(w.shape[0], -1).numpy().copy()
    revuelto = np.stack([fila[rng.permutation(fila.shape[0])] for fila in plano])
    return torch.tensor(revuelto.reshape(w.shape), dtype=w.dtype)


def peso_plano(X):
    """El MSE de siempre, escrito como un peso de unos para que las tres perdidas pasen por EL
    MISMO entrenador. Si cada una tuviera su propio bucle, una diferencia podria venir del bucle."""
    return torch.ones_like(X)


def entrenar_con_peso(construir, X, w=None, epocas=OK.EPOCAS, semilla=227):
    """EL MISMO entrenamiento de `ojos_keypoint.entrenar`, con un peso por pixel. Con w=None hace
    exactamente lo que hace el suyo, y la Regla 31 comprueba que la perdida final coincide.

    RECIBE UNA FABRICA, NO UN MODELO, y eso es el arreglo del error nº16. `ojos_keypoint.entrenar`
    recibe el modelo YA CONSTRUIDO y fija la semilla DESPUES, asi que los pesos iniciales vienen
    del estado global y NO de la semilla declarada — defecto publicado en CORRECCION-01 y que no se
    puede arreglar alli porque el modulo esta sellado. Aqui la semilla se fija ANTES de construir,
    asi que la controla de verdad. Y aqui habria sido fatal: las tres perdidas se comparan sobre la
    misma semilla, y si cada brazo arrancara de pesos distintos, la comparacion mediria LA
    INICIALIZACION y no la perdida — habria invalidado los criterios D y E sin que nada chillara."""
    torch.manual_seed(int(semilla))
    modelo = construir()
    opt = torch.optim.Adam(modelo.parameters(), lr=2e-3)
    ultima = None
    for _ in range(int(epocas)):
        for i in range(0, len(X), 64):
            xb = X[i:i + 64]
            err = (modelo(xb) - xb) ** 2
            p = err.mean() if w is None else (err * w[i:i + 64]).mean()
            opt.zero_grad()
            p.backward()
            opt.step()
            ultima = float(p.detach())
    return modelo, ultima


# ------------------------------------------- las arquitecturas, reparametrizadas por el lado
# Las de `ojos_keypoint` llevan 32*8*8 soldado, que supone 32x32. Aqui se reparametrizan POR EL
# LADO para poder medir el punto de 64x64 del criterio F, y la Regla 31 comprueba como CONTROL
# POSITIVO que a 32x32 tienen el mismo numero de parametros y la misma forma de latente que las
# importadas. Si no coincidieran, el punto de 64x64 no seria comparable y no se reporta.
class PixelN(nn.Module):
    def __init__(self, lado=LADO, d=8):
        super().__init__()
        self.m = int(lado) // 4
        self.e = nn.Sequential(nn.Conv2d(1, 16, 3, 2, 1), nn.ReLU(), nn.Conv2d(16, 32, 3, 2, 1),
                               nn.ReLU(), nn.Flatten(), nn.Linear(32 * self.m * self.m, d))
        self.dec = nn.Sequential(nn.Linear(d, 32 * self.m * self.m), nn.ReLU(),
                                 nn.Unflatten(1, (32, self.m, self.m)),
                                 nn.ConvTranspose2d(32, 16, 4, 2, 1), nn.ReLU(),
                                 nn.ConvTranspose2d(16, 1, 4, 2, 1))

    def z(self, x):
        return self.e(x)

    def forward(self, x):
        return self.dec(self.e(x))


class KeypointN(nn.Module):
    def __init__(self, lado=LADO, k=2):
        super().__init__()
        self.k, self.m = int(k), int(lado) // 4
        self.f = nn.Sequential(nn.Conv2d(1, 16, 3, 2, 1), nn.ReLU(), nn.Conv2d(16, k, 3, 2, 1))
        self.dec = nn.Sequential(nn.Linear(2 * k, 32 * self.m * self.m), nn.ReLU(),
                                 nn.Unflatten(1, (32, self.m, self.m)),
                                 nn.ConvTranspose2d(32, 16, 4, 2, 1), nn.ReLU(),
                                 nn.ConvTranspose2d(16, 1, 4, 2, 1))

    def z(self, x):
        mapa = self.f(x)
        B, k, h, w = mapa.shape
        p = torch.softmax(mapa.reshape(B, k, -1), -1).reshape(B, k, h, w)
        gx = torch.linspace(-1, 1, w, device=x.device)
        gy = torch.linspace(-1, 1, h, device=x.device)
        return torch.cat([(p.sum(2) * gx).sum(-1), (p.sum(3) * gy).sum(-1)], 1)

    def forward(self, x):
        return self.dec(self.z(x))


def _cuantos_parametros(m):
    return int(sum(p.numel() for p in m.parameters()))


# --------------------------------------------------------------------------- la medida
def _r2_de(arquitectura, X, verdad, semilla, w=None, lado=LADO):
    """Se le pasa al entrenador una FABRICA y no un modelo, para que la semilla controle tambien
    los pesos iniciales. Ver el arreglo del error nº16 en `entrenar_con_peso`."""
    def construir():
        return PixelN(lado) if arquitectura == "pixel_mse" else KeypointN(lado)
    entrenado, perdida = entrenar_con_peso(construir, X, w=w, semilla=semilla)
    with torch.no_grad():
        Z = entrenado.z(X).numpy()
    return {"r2": round(OK.r2_lineal(Z, verdad), 4),
            "perdida_final": round(float(perdida), 6),
            "diverge": not np.isfinite(perdida)}


def una(semilla, grosor, lado=LADO, perdida="plano"):
    """Una celda: una semilla, un grosor, un lado, una perdida — las dos arquitecturas."""
    vids, verdad = escena(semilla, grosor, lado)
    X = torch.tensor(vids)
    if perdida == "plano":
        w = None
    elif perdida == "movimiento":
        w = peso_de_movimiento(X)
    elif perdida == "barajado":
        w = peso_barajado(peso_de_movimiento(X))
    else:
        raise ValueError(f"perdida desconocida: {perdida!r}")
    return {arq: _r2_de(arq, X, verdad, semilla, w=w, lado=lado)
            for arq in ("pixel_mse", "keypoint_softmax")}


def spearman(xs, ys):
    """Spearman a mano: Pearson sobre los rangos. Sin dependencias nuevas.

    LOS EMPATES LLEVAN RANGO MEDIO, y no es un detalle: `argsort(argsort(v))` reparte rangos
    DISTINTOS entre valores iguales, asi que una serie plana saldria perfectamente monotona. Mi
    propia Regla 31 lo cazo en la primera corrida de este archivo — el caso 'una serie plana da 0'
    reprobo— y dos R2 iguales son perfectamente posibles."""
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


def probabilidad_al_menos(k, n, p=0.5):
    return float(sum(comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(k, n + 1)))


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(grosor=1):
    """La medida que las dos relaciones metamorficas mueven: la FRACCION DE PIXELES OCUPADA por el
    brazo. Dilatar solo puede añadir pixeles encendidos, nunca quitarlos."""
    return float(fraccion_ocupada(SEMILLAS[0], int(round(float(grosor))), LADO))


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **al grosor 1 esta escena es la MISMA que la del
    prerregistro-57, las arquitecturas reparametrizadas son las mismas a 32x32, y el peso barajado
    tiene de verdad la misma distribucion que el de movimiento?** Lo que esta ficha NO comprueba, y
    no es un olvido: ningun R2. Esos son los criterios A a F, es decir lo que el estudio existe
    para medir; exigirlos aqui los volveria tautologicos (error nº4)."""
    fallos = []
    if not SEMILLAS or not GROSORES or not GROSORES_GRANDES:
        fallos.append("alguna de las listas declaradas esta vacia: un barrido sobre vacio no mide "
                      "nada y aprobaria en verde")
    if list(GROSORES) != sorted(set(GROSORES)) or GROSORES[0] != 1:
        fallos.append("los grosores tienen repetidos, no estan ordenados, o no empiezan en 1")
    mia = escena(SEMILLAS[0], 1, LADO)[0]
    suya = OB.escena(SEMILLAS[0])[0]
    if mia.shape != suya.shape or not np.array_equal(mia, suya):
        fallos.append("al grosor 1 la escena NO es identica a la del prerregistro-57: entonces el "
                      "barrido cambia algo mas que el grosor y no mide lo que dice medir")
    if np.array_equal(escena(SEMILLAS[0], 4, LADO)[0], mia):
        fallos.append("dilatar con grosor 4 no cambia la escena: el barrido no barre nada")
    if _metodo_medir(grosor=8) <= _metodo_medir(grosor=1):
        fallos.append("engordar el brazo NO aumenta la fraccion ocupada: la dilatacion esta mal")
    for arq, mio, suyo in (("pixel", PixelN(LADO), OK.Pixel()),
                           ("keypoint", KeypointN(LADO), OK.Keypoint())):
        if _cuantos_parametros(mio) != _cuantos_parametros(suyo):
            fallos.append(f"la {arq} reparametrizada tiene {_cuantos_parametros(mio)} parametros y "
                          f"la importada {_cuantos_parametros(suyo)}: el punto de 64x64 no seria "
                          f"comparable")
        with torch.no_grad():
            entrada = torch.zeros((2, 1, LADO, LADO))
            if mio.z(entrada).shape != suyo.z(entrada).shape:
                fallos.append(f"la {arq} reparametrizada da un latente de otra forma")
    X = torch.tensor(escena(SEMILLAS[0], 1, LADO)[0])
    w = peso_de_movimiento(X)
    if abs(float(w.mean()) - 1.0) > 1e-5:
        fallos.append(f"el peso de movimiento no esta normalizado a media 1: sale {float(w.mean())}")
    if float(w.min()) < PISO_DEL_PESO / float(torch.clamp(
            torch.abs(X - torch.roll(X, 1, dims=0)), min=PISO_DEL_PESO).mean()) - 1e-6:
        fallos.append("el piso del peso no se respeta")
    b = peso_barajado(w)
    if abs(float(b.mean()) - float(w.mean())) > 1e-5 or abs(float(b.std())
                                                            - float(w.std())) > 1e-4:
        fallos.append("el peso barajado NO tiene la misma media y desviacion que el de movimiento: "
                      "entonces no es el mismo peso en otro sitio, es otro peso")
    if torch.equal(b, w):
        fallos.append("el peso barajado es identico al de movimiento: el nulo no baraja nada")
    return {"aprueba": not fallos, "fallos": fallos,
            "nota": "la ficha comprueba el MECANISMO —la escena, la dilatacion, las arquitecturas "
                    "y los pesos—, NO los R2, que son el resultado que el estudio existe para medir"}


def regla31(verbose=True):
    """LA REGLA 31 — cada pieza por los DOS lados, con el control positivo que importa: al grosor 1
    la escena y el entrenamiento son los del prerregistro-57, pixel a pixel y perdida a perdida."""
    fallos = []

    def caso(nombre, condicion):
        if not condicion:
            fallos.append(nombre)
        if verbose:
            print(f"  {'ok  ' if condicion else 'FALLO'} {nombre}")

    # --- LA ESCENA: identica al grosor 1, distinta en cuanto se engorda
    mia = escena(SEMILLAS[0], 1, LADO)[0]
    caso("escena: al grosor 1 es IDENTICA pixel a pixel a la de ojos_brazo",
         np.array_equal(mia, OB.escena(SEMILLAS[0])[0]))
    caso("escena: la verdad al grosor 1 es IDENTICA a la de ojos_brazo",
         np.array_equal(escena(SEMILLAS[0], 1, LADO)[1], OB.escena(SEMILLAS[0])[1]))
    caso("escena: al grosor 4 YA NO es la misma",
         not np.array_equal(escena(SEMILLAS[0], 4, LADO)[0], mia))
    caso("escena: a 64x64 el lienzo tiene el lado pedido",
         escena(SEMILLAS[0], 1, LADO_GRANDE)[0].shape[-1] == LADO_GRANDE)

    # --- LA DILATACION, por los dos lados
    punto = np.zeros((9, 9), dtype=np.float32)
    punto[4, 4] = 1.0
    caso("dilatacion: con grosor 1 devuelve la mascara INTACTA",
         np.array_equal(_dilatar(punto, 1), punto))
    caso("dilatacion: con grosor 3 un punto pasa a 9 pixeles",
         int(_dilatar(punto, 3).sum()) == 9)
    caso("dilatacion: con grosor 2 un punto pasa a 4 pixeles",
         int(_dilatar(punto, 2).sum()) == 4)
    caso("dilatacion: NUNCA apaga un pixel que estaba encendido",
         bool((_dilatar(punto, 4) >= punto).all()))

    # --- LA FRACCION OCUPADA crece, y el brazo es delgado al grosor 1
    f1, f8 = fraccion_ocupada(SEMILLAS[0], 1), fraccion_ocupada(SEMILLAS[0], 8)
    caso("fraccion: crece con el grosor", f8 > f1)
    caso("fraccion: al grosor 1 el brazo ocupa menos del 4% — es el caso delgado de verdad",
         f1 < 0.04)
    caso("fraccion: al grosor 1 coincide con la que mide ojos_brazo",
         abs(f1 - OB.fraccion_de_brazo(SEMILLAS[0])) < 1e-12)

    # --- EL ENTRENADOR, probado con un modelo JUGUETE y NO con el objeto de estudio.
    # `disciplina.py` cerro LA PUERTA sobre la primera version de esta Regla 31 porque nombraba las
    # arquitecturas que este modulo ESTUDIA. La regla es correcta: la Regla 31 examina MI
    # PROCEDIMIENTO, y lo que hagan las arquitecturas es RESULTADO. Con ellas aqui, un defecto suyo
    # bloquearia el modulo que existe para medir sus defectos. El control positivo de que las
    # arquitecturas reparametrizadas coinciden con las importadas vive en la FICHA DE SANIDAD, que
    # es donde se comprueba el montaje. Y probar el entrenador con un juguete es MEJOR: aisla mi
    # bucle de cualquier propiedad del sujeto.
    Xp = torch.tensor(escena(SEMILLAS[0], 1, LADO)[0][:128])

    def juguete():
        return nn.Sequential(nn.Conv2d(1, 4, 3, 1, 1), nn.ReLU(), nn.Conv2d(4, 1, 3, 1, 1))

    torch.manual_seed(99)
    ya_construido = juguete()
    _, suya_perdida = OK.entrenar(ya_construido, Xp, epocas=1, semilla=99)
    _, mia_perdida = entrenar_con_peso(juguete, Xp, w=None, epocas=1, semilla=99)
    caso("entrenador: con peso None la perdida final coincide con la de ojos_keypoint",
         abs(mia_perdida - suya_perdida) < 1e-9)
    _, con_unos = entrenar_con_peso(juguete, Xp, w=peso_plano(Xp), epocas=1, semilla=99)
    caso("entrenador: un peso de UNOS da la misma perdida que no poner peso",
         abs(con_unos - suya_perdida) < 1e-9)
    _, con_mov = entrenar_con_peso(juguete, Xp, w=peso_de_movimiento(Xp), epocas=1, semilla=99)
    caso("entrenador: el peso de movimiento SI cambia la perdida — si no, no pondera nada",
         abs(con_mov - suya_perdida) > 1e-9)
    caso("entrenador: LA SEMILLA CONTROLA LOS PESOS INICIALES — dos corridas con la misma semilla "
         "dan la misma perdida, y eso es lo que el error nº16 no garantizaba",
         abs(entrenar_con_peso(juguete, Xp, w=None, epocas=1, semilla=77)[1]
             - entrenar_con_peso(juguete, Xp, w=None, epocas=1, semilla=77)[1]) < 1e-12)
    caso("entrenador: con OTRA semilla la perdida CAMBIA — si no, la semilla no controla nada",
         abs(entrenar_con_peso(juguete, Xp, w=None, epocas=1, semilla=77)[1]
             - entrenar_con_peso(juguete, Xp, w=None, epocas=1, semilla=78)[1]) > 1e-12)

    # --- LOS PESOS, por los dos lados
    w = peso_de_movimiento(Xp)
    caso("peso: esta normalizado a media 1", abs(float(w.mean()) - 1.0) < 1e-5)
    caso("peso: ningun valor es cero — el piso impide que un pixel quieto se ignore del todo",
         float(w.min()) > 0.0)
    b = peso_barajado(w)
    caso("barajado: misma media y misma desviacion que el peso de movimiento",
         abs(float(b.mean()) - float(w.mean())) < 1e-5
         and abs(float(b.std()) - float(w.std())) < 1e-4)
    caso("barajado: NO es el mismo tensor — el nulo baraja de verdad", not torch.equal(b, w))
    caso("barajado: cuadro a cuadro los valores son los MISMOS, solo cambia el sitio",
         bool(np.allclose(np.sort(b.reshape(len(b), -1).numpy(), axis=1),
                          np.sort(w.reshape(len(w), -1).numpy(), axis=1))))

    # --- SPEARMAN, por los dos lados
    caso("spearman: una serie creciente da 1.0", abs(spearman([1, 2, 3, 4], [1, 2, 3, 4]) - 1) < 1e-9)
    caso("spearman: una serie decreciente da -1.0",
         abs(spearman([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-9)
    caso("spearman: captura la monotonia NO lineal — es un rango, no una recta",
         abs(spearman([1, 2, 3, 4], [1, 100, 1000, 100000]) - 1) < 1e-9)
    caso("spearman: una serie plana da 0 y no revienta", spearman([1, 2, 3], [5, 5, 5]) == 0.0)
    caso("spearman: un umbral de 0.8 NO lo pasa una serie que solo sube en los extremos",
         spearman([1, 2, 3, 4, 6, 8], [0.1, 0.5, 0.4, 0.5, 0.4, 0.9]) < SPEARMAN_MINIMO)

    # --- LAS PROBABILIDADES (error nº26)
    caso("azar: P(X >= 5 | 5, 0.5) es 0.03125 y aguanta el 0.05",
         abs(probabilidad_al_menos(TODAS_A_FAVOR, len(SEMILLAS)) - 0.03125) < 1e-12)
    caso("azar: '4 de 5' da 0.1875 y NO estaria listo — por eso los criterios piden 5 de 5",
         abs(probabilidad_al_menos(4, 5) - 0.1875) < 1e-12)

    # --- EL CORTAFUEGOS: la verdad del simulador no entra en el entrenamiento.
    # SE MIRA EL CODIGO, NO LA PROSA, y se usa el `_sin_prosa` de `disciplina.py` en vez de
    # reimplementarlo. La primera version de este caso escaneaba el texto entero y se cazo a si
    # misma: una docstring que decia "la controla de verdad" la hacia reprobar. Es el mismo
    # tropiezo del error nº31 —un detector de prosa cazandose a si mismo— y la leccion fue la
    # misma: arreglar el alcance del detector, NO ensanchar lo que deja pasar.
    import disciplina as D
    fuente = open(os.path.abspath(__file__), encoding="utf-8").read()
    for nombre in ("entrenar_con_peso", "peso_de_movimiento", "peso_barajado", "_dilatar"):
        cuerpo = D._sin_prosa(fuente.split(f"def {nombre}(")[1].split("\ndef ")[0])
        caso(f"cortafuegos: {nombre}() no mira la verdad del simulador",
             "verdad" not in cuerpo)
    caso("cortafuegos: el detector SIGUE disparando cuando la verdad esta en el CODIGO — quitar la "
         "prosa no es ensanchar lo que deja pasar",
         "verdad" in D._sin_prosa("def f(verdad):\n    return verdad + 1\n"))
    caso("cortafuegos: y NO dispara cuando la palabra solo esta en la prosa",
         "verdad" not in D._sin_prosa('def f(x):\n    """de verdad que no"""\n    return x\n'))

    # --- LA FICHA
    caso("ficha: la ficha de sanidad aprueba", _metodo_sanidad()["aprueba"])

    if verbose:
        print(f"\nREGLA 31 de grosor: {'APRUEBA' if not fallos else f'{len(fallos)} FALLOS'}")
    return len(fallos)


def medir(salida=None):
    """LOS SEIS CRITERIOS DEL PRERREGISTRO-71, medidos y escritos."""
    curva = {}
    for g in GROSORES:
        celdas = [una(s, g, LADO, "plano") for s in SEMILLAS]
        curva[str(g)] = {
            "fraccion_ocupada": round(float(np.mean([fraccion_ocupada(s, g, LADO)
                                                     for s in SEMILLAS])), 6),
            "pixel_mse": [c["pixel_mse"]["r2"] for c in celdas],
            "keypoint_softmax": [c["keypoint_softmax"]["r2"] for c in celdas],
        }
    medio = {g: {a: float(np.mean(curva[g][a])) for a in ("pixel_mse", "keypoint_softmax")}
             for g in curva}

    delgado = {p: [una(s, 1, LADO, p) for s in SEMILLAS] for p in ("movimiento", "barajado")}
    plano_delgado = curva["1"]["pixel_mse"]
    mov = [c["pixel_mse"]["r2"] for c in delgado["movimiento"]]
    baraj = [c["pixel_mse"]["r2"] for c in delgado["barajado"]]

    grande = {}
    for g in GROSORES_GRANDES:
        celdas = [una(s, g, LADO_GRANDE, "plano") for s in SEMILLAS]
        grande[str(g)] = {
            "fraccion_ocupada": round(float(np.mean([fraccion_ocupada(s, g, LADO_GRANDE)
                                                     for s in SEMILLAS])), 6),
            "pixel_mse": [c["pixel_mse"]["r2"] for c in celdas],
            "keypoint_softmax": [c["keypoint_softmax"]["r2"] for c in celdas],
        }

    g_min, g_max = str(GROSORES[0]), str(GROSORES[-1])
    salto_pixel = medio[g_max]["pixel_mse"] - medio[g_min]["pixel_mse"]
    caida_pixel = medio[g_max]["pixel_mse"] - medio[g_min]["pixel_mse"]
    caida_key = medio[g_max]["keypoint_softmax"] - medio[g_min]["keypoint_softmax"]
    sp = spearman([float(g) for g in GROSORES],
                  [medio[str(g)]["pixel_mse"] for g in GROSORES])
    d_cuenta = sum(1 for a, b in zip(mov, plano_delgado) if a - b >= MEJORA_MINIMA)
    e_cuenta = sum(1 for a, b in zip(mov, baraj) if a - b >= MEJORA_MINIMA)
    f_sube = (float(np.mean(grande[str(GROSORES_GRANDES[-1])]["pixel_mse"]))
              > float(np.mean(grande[str(GROSORES_GRANDES[0])]["pixel_mse"])))

    datos = {
        "prerregistro": 71,
        "semillas": list(SEMILLAS), "grosores": list(GROSORES), "lado": LADO,
        "lado_grande": LADO_GRANDE, "grosores_grandes": list(GROSORES_GRANDES),
        "piso_del_peso": PISO_DEL_PESO, "semilla_del_barajado": SEMILLA_DEL_BARAJADO,
        "mejora_minima": MEJORA_MINIMA, "salto_minimo_en_la_curva": SALTO_MINIMO_EN_LA_CURVA,
        "spearman_minimo": SPEARMAN_MINIMO, "r2_que_abandona": R2_QUE_ABANDONA,
        "curva_de_grosor_32": curva,
        "curva_media_32": medio,
        "r2_al_grosor_1_con_MSE_plano": plano_delgado,
        "r2_al_grosor_1_con_peso_de_movimiento": mov,
        "r2_al_grosor_1_con_peso_barajado": baraj,
        "curva_64": grande,
        "A_salto_de_pixel_entre_grosor_8_y_1": round(salto_pixel, 4),
        "A_aprueba": salto_pixel >= SALTO_MINIMO_EN_LA_CURVA,
        "B_spearman_de_pixel": round(sp, 4),
        "B_aprueba": sp >= SPEARMAN_MINIMO,
        "C_subida_de_pixel": round(caida_pixel, 4),
        "C_subida_de_keypoint": round(caida_key, 4),
        "C_aprueba": caida_key < caida_pixel,
        "D_semillas_en_que_el_movimiento_gana_al_MSE_plano": d_cuenta,
        "D_aprueba": d_cuenta >= TODAS_A_FAVOR,
        "E_semillas_en_que_el_movimiento_gana_al_BARAJADO": e_cuenta,
        "E_aprueba": e_cuenta >= TODAS_A_FAVOR,
        "F_el_signo_se_mantiene_a_64": f_sube,
        "F_aprueba": f_sube,
        "abandono_r2_de_pixel_al_grosor_1": round(medio[g_min]["pixel_mse"], 4),
        "abandono_se_declara": medio[g_min]["pixel_mse"] > R2_QUE_ABANDONA,
        "probabilidad_de_5_de_5": probabilidad_al_menos(TODAS_A_FAVOR, len(SEMILLAS)),
        "probabilidad_de_4_de_5_que_NO_se_uso": probabilidad_al_menos(4, 5),
        "parametros_pixel_32": _cuantos_parametros(PixelN(LADO)),
        "parametros_pixel_64": _cuantos_parametros(PixelN(LADO_GRANDE)),
        "lo_que_no_se_afirma": ("no se afirma que ponderar por movimiento sea la mejor perdida, ni "
                                "que el efecto se mantenga a resoluciones de verdad: a 64x64 hay "
                                "DOS puntos y con dos puntos solo se habla del signo"),
        "nodos_con_experimento_fisico_propio": "0 de 4",
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="la curva de grosor (prerregistro-71)")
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
