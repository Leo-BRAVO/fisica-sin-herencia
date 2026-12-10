# panel.py — EL PANEL DE METRICAS (prerregistro-65, 10-dic-2026).
#
# POR QUE ESTE BLOQUE VA PRIMERO: sin el, ninguna conclusion posterior es interpretable. Dos
# resultados de 2026 apuntan a nuestro instrumento de medida:
#
#   (1) ECCV 2026: un modelo alcanzo exactitud a nivel humano en un benchmark de fisica (73.2%
#       contra 74.2%) con un desacuerdo modelo-humano del 26.4% frente al 4.8% entre humanos.
#       Estrategias enteramente no humanas. LA EXACTITUD AGREGADA —Y NUESTRO R2— NO DISTINGUE
#       "SIMULA FISICA" DE "ENCONTRO UNA REGULARIDAD".
#
#   (2) EMNLP 2019: una sonda sin control de capacidad llega al 97.3% en la tarea real y al 92.8%
#       en una tarea de CONTROL con etiquetas aleatorias fijas. La SELECTIVIDAD es la diferencia.
#       Con capacidad controlada pasa de 4.5 a 16.6. El dropout no la mejora; la capacidad si.
#
# NUESTRO R2 LINEAL DESNUDO NO TIENE CONTROL. Cualquier lector escentico puede alegar que la sonda
# memoriza, y hasta hoy no teniamos con que contestarle.
#
# LA PREGUNTA, y puede salir en nuestra contra: la ventaja del cuello de botella espacial sobre el
# latente plano —publicada en el INFORME-67— sobrevive al control de selectividad, o era de la sonda?
#
# QUE SE IMPORTA Y NO SE COPIA: de `ojos_keypoint` —SELLADO— la escena, las dos arquitecturas y
# `entrenar`. Ni una linea de fisica ni de entrenamiento copiada. Este modulo SOLO MIDE: no define
# ninguna perdida y no cambia ningun entrenamiento.
#
# DEFECTO QUE SE HEREDA Y SE DECLARA: los dos codificadores llevan publicado que su semilla NO
# controla la inicializacion de los pesos (CORRECCION-01). Estan sellados, no se tocan, y cualquier
# conclusion de aqui arrastra ese defecto.
#
# Uso: python panel.py [--regla31] [--salida resultados/p65-panel/medida.json]

import os
import sys
import json
import math
import argparse

import numpy as np
import torch

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import ojos_keypoint as OK                                                  # noqa: E402

# QUE ESTUDIA ESTE MODULO: los latentes. Por eso su regla31() NO los toca — trabaja con latentes
# HECHOS A MANO. Examinar al sujeto dentro de mi propia Regla 31 es el error que dejo NULO al
# prerregistro-45.
SUJETO = ("LATENTE",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# NUEVAS. Ninguna quemada en el banco (101,103,211,223,251,263) ni usada en los prerregistros
# 56 (227..241), 57 (251..271) ni 64 (277..367).
SEMILLAS = (373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457)
MINIMAS_A_FAVOR = 12          # P(X >= 12 | 15, 0.5) = 0.0176, calculado ANTES (error nº26)
FRACCION_AJUSTE = 0.7         # la sonda se ajusta en el primer tramo y se juzga en el que no vio
CAPACIDAD_LINEAL = None       # una sonda lineal no tiene capacidad que declarar mas que su forma
CAPACIDAD_MLP = 16            # neuronas de la lectura no lineal. DECLARADA: es el control que pide
                              # Hewitt & Liang, y sin declararla la selectividad no es comparable

METODO = {
    "prerregistro": 65,
    "tipo_de_medida": "mixta",   # la selectividad es continua; el criterio cuenta semillas
    "que_mide": ("cuanta informacion sobre la verdad del simulador contiene un latente MAS ALLA de "
                 "lo que la capacidad de la sonda explica por si sola: el R2 contra la verdad menos "
                 "el R2 contra la verdad permutada por trayectoria"),
    "comparten_datos": {
        "hay": True,
        "porque": "los dos codificadores se entrenan sobre LA MISMA escena de cada semilla, a "
                  "proposito: si cada uno viera un mundo distinto, la diferencia podria venir del "
                  "mundo y no del cuello de botella. La comparacion es pareada por semilla",
    },
    "linea_base": ("OTRA TRAYECTORIA, temporalmente coherente y del mismo largo (ENMIENDA 1). "
                   "Tiene la misma suavidad temporal que el objetivo real, asi que una sonda que "
                   "explote la suavidad SI puntua contra ella; una que lea contenido no puede "
                   "predecir otra trayectoria. La permutacion, que era la linea base original, "
                   "resulto VACUA con juicio fuera de muestra y se publica sin poder de veto"),
    "formulas": [
        {"base": {"ruido_latente": 0.01}, "parametro": "ruido_latente", "factor": 100.0,
         "esperado": "baja",
         "porque": "el ruido de MEDIDA sobre el latente degrada el mapa a la verdad mientras el "
                   "mapa al control no puede bajar de cero por el recorte: la diferencia solo "
                   "puede encogerse. EL FACTOR SALE DE LA AMPLITUD DE LA TRAYECTORIA, que es 1 por "
                   "construccion (cos y sen): llevar el ruido del 1% de la amplitud al 100% es el "
                   "punto donde el mapa TIENE que degradarse. No se elige a ojo —ese es el error "
                   "nº23 del catalogo— se deriva de una magnitud conocida a priori. Con factor 10 "
                   "el ruido seguia en el 10% de la amplitud y la lectura solo se movia un 2%. "
                   "Base 0.01 y NO 0.0: multiplicar cero por cien sigue siendo cero"},
    ],
}


# --------------------------------------------------------------------------- las sondas
def _r2(Z, objetivo, fraccion=FRACCION_AJUSTE, neuronas=None, semilla=0):
    """R2 de una sonda del latente al objetivo, AJUSTADA en el primer tramo y JUZGADA en el que no
    vio. Con `neuronas` se usa una lectura no lineal de capacidad declarada; sin ella, lineal.

    La capacidad se declara porque es el control que importa: Hewitt & Liang miden que una sonda sin
    control de capacidad saca 92.8% sobre etiquetas ALEATORIAS."""
    Z = np.asarray(Z, dtype=float)
    Y = np.asarray(objetivo, dtype=float)
    corte = int(len(Z) * fraccion)
    A, B = Z[:corte], Z[corte:]
    Ya, Yb = Y[:corte], Y[corte:]
    if len(B) < 20:
        return float("nan")
    if neuronas:
        # lectura no lineal: una capa oculta de tamaño DECLARADO, con pesos aleatorios fijos por
        # semilla y solo la salida ajustada. Asi la capacidad es exactamente `neuronas` y no depende
        # de cuanto entrene: una no linealidad con capacidad medible, que es lo que pide el control.
        rng = np.random.default_rng(int(semilla))
        W = rng.normal(size=(Z.shape[1], int(neuronas))) / np.sqrt(Z.shape[1])
        A, B = np.tanh(A @ W), np.tanh(B @ W)
    A = np.hstack([A, np.ones((len(A), 1))])
    B = np.hstack([B, np.ones((len(B), 1))])
    W = np.linalg.lstsq(A, Ya, rcond=None)[0]
    pred = B @ W
    resid = float(((Yb - pred) ** 2).sum())
    total = float(((Yb - Yb.mean(axis=0)) ** 2).sum())
    return 1.0 - resid / total if total > 0 else float("nan")


def permutar_objetivo(objetivo, semilla=0):
    """La verdad con las filas barajadas. SE PUBLICA COMO NUMERO SECUNDARIO Y NO CONTROLA NADA:
    la ENMIENDA 1 midio que con juicio FUERA DE MUESTRA este control da cero siempre —un objetivo
    barajado no tiene estructura temporal que predecir en el tramo no visto—, luego la selectividad
    seria el R2 crudo con otro nombre. Se conserva para dejar constancia de que es vacuo."""
    rng = np.random.default_rng(int(semilla))
    Y = np.asarray(objetivo, dtype=float)
    return Y[rng.permutation(len(Y))]


def objetivo_de_otra_trayectoria(objetivo, semilla=0):
    """EL CONTROL DE VERDAD (ENMIENDA 1): otra trayectoria, temporalmente COHERENTE, del mismo largo.

    Tiene la misma suavidad temporal que el objetivo real, asi que una sonda que explote "el latente
    es suave y el objetivo es suave" SI puntua contra el. Una sonda que lea contenido real no puede
    predecir otra trayectoria. Es MAS DURO que la permutacion, no mas comodo."""
    rng = np.random.default_rng(int(semilla) + 50000)
    n, d = np.asarray(objetivo).shape
    t = np.linspace(0, 20, n) + rng.uniform(0, 10)
    fases = rng.uniform(0, 2 * np.pi, d)
    frec = rng.uniform(0.7, 1.4, d)
    return np.column_stack([np.cos(frec[k] * t + fases[k]) for k in range(d)])


def _sin_informacion(r2):
    """Un R2 negativo significa PEOR QUE PREDECIR LA MEDIA, es decir NINGUNA informacion — no
    informacion negativa. Sin este recorte, un latente que sobreajusta produce una selectividad
    enorme y sin sentido: la ENMIENDA 1 midio +291 en el memorizador. Con recorte da cero."""
    return 0.0 if not np.isfinite(r2) or r2 < 0.0 else float(r2)


def selectividad(Z, objetivo, semilla=0, neuronas=None):
    """R2 contra la verdad MENOS R2 contra OTRA TRAYECTORIA, los dos recortados en cero."""
    real = _sin_informacion(_r2(Z, objetivo, neuronas=neuronas, semilla=semilla))
    control = _sin_informacion(_r2(Z, objetivo_de_otra_trayectoria(objetivo, semilla),
                                   neuronas=neuronas, semilla=semilla))
    return float(real - control), float(real), float(control)


def selectividad_por_permutacion(Z, objetivo, semilla=0, neuronas=None):
    """El control viejo, publicado sin poder de veto para dejar constancia de que es vacuo."""
    real = _sin_informacion(_r2(Z, objetivo, neuronas=neuronas, semilla=semilla))
    ctrl = _sin_informacion(_r2(Z, permutar_objetivo(objetivo, semilla),
                                neuronas=neuronas, semilla=semilla))
    return float(real - ctrl), float(ctrl)


def acuerdo_entre_semillas(predicciones):
    """INDICADOR DE ESTRATEGIA, sin poder de veto. Dos modelos igual de exactos con estrategias
    distintas no estan haciendo lo mismo: es el hallazgo de ECCV 2026 —26.4% de desacuerdo
    modelo-humano frente al 4.8% entre humanos— trasladado a nuestras semillas."""
    P = [np.asarray(p, dtype=float).ravel() for p in predicciones]
    if len(P) < 2:
        return float("nan")
    pares = [float(np.corrcoef(P[i], P[j])[0, 1])
             for i in range(len(P)) for j in range(i + 1, len(P))]
    return float(np.mean(pares)) if pares else float("nan")


def probabilidad_del_azar(k=MINIMAS_A_FAVOR, n=len(SEMILLAS)):
    """P(X >= k | n, p=0.5): lo que una moneda justa saca bajo este criterio de conteo."""
    return sum(math.comb(n, i) for i in range(int(k), int(n) + 1)) / float(2 ** int(n))


# ----------------------------------------------------------------- los latentes hechos a mano
def _latentes_de_mentira(n=600, ruido_latente=0.01, semilla=7):
    """Cuatro latentes HECHOS A MANO, que son el andamio de la Regla 31 y de la ficha:
      verdad      el latente ES la verdad mas un poco de ruido  -> selectividad ALTA
      ruido       ruido puro, sin relacion con la verdad        -> selectividad &lt;= 0
      memorizador columnas que ajustan CUALQUIER objetivo de la misma longitud por tener tantas
                  columnas como instantes utiles                -> selectividad ~ 0
    No son resultados: son el patron con el que se comprueba el METRO."""
    rng = np.random.default_rng(int(semilla))
    t = np.linspace(0, 20, n)
    verdad = np.column_stack([np.cos(t), -np.sin(t)])
    corte = int(n * FRACCION_AJUSTE)
    return {
        "verdad": verdad + rng.normal(0, float(ruido_latente), verdad.shape),
        "ruido": rng.normal(size=(n, 2)),
        # tantas columnas como filas de ajuste: la sonda puede interpolar cualquier objetivo, asi
        # que sube el R2 real Y el de control a la vez, y la selectividad se queda en nada
        "memorizador": rng.normal(size=(n, corte)),
    }, verdad


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(ruido_latente=0.01):
    """La medida que la relacion metamorfica mueve: la selectividad del latente que ES la verdad."""
    hechos, verdad = _latentes_de_mentira(ruido_latente=float(ruido_latente))
    return selectividad(hechos["verdad"], verdad, semilla=3)[0]


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **la selectividad distingue LEER de MEMORIZAR?** Si no lo
    hiciera, seria el R2 crudo con otro nombre, y el R2 crudo es exactamente lo que este modulo
    existe para dejar de usar solo."""
    fallos = []
    hechos, verdad = _latentes_de_mentira()
    s_verdad = selectividad(hechos["verdad"], verdad, semilla=3)[0]
    s_ruido = selectividad(hechos["ruido"], verdad, semilla=3)[0]
    s_memo = selectividad(hechos["memorizador"], verdad, semilla=3)[0]
    if not s_verdad > 0.5:
        fallos.append(f"el latente que ES la verdad saca selectividad {s_verdad:.3f}: el control "
                      f"esta borrando señal real")
    if s_ruido > 0.05:
        fallos.append(f"ruido puro saca selectividad {s_ruido:.3f}: el instrumento la inventa")
    if s_memo > 0.05:
        fallos.append(f"el memorizador saca selectividad {s_memo:.3f} con recorte: la selectividad "
                      f"no distingue leer de memorizar")
    if not SEMILLAS:
        fallos.append("no hay ni una semilla que correr: el estudio aprobaria sobre nada")
    if probabilidad_del_azar() > 0.05:
        fallos.append(f"el criterio de conteo lo pasa el azar el {probabilidad_del_azar():.1%}")
    if not CAPACIDAD_MLP:
        fallos.append("la capacidad de la lectura no lineal no esta declarada: sin ella la "
                      "selectividad no es comparable entre latentes")
    return {"aprueba": not fallos, "fallos": fallos,
            "selectividad_de_la_verdad": round(s_verdad, 4),
            "selectividad_del_ruido": round(s_ruido, 4),
            "selectividad_del_memorizador": round(s_memo, 4),
            "probabilidad_del_azar": probabilidad_del_azar()}


def regla31(verbose=True):
    fallos = []

    def caso(nombre, ok, extra=""):
        if verbose:
            print(f"  {'ok   ' if ok else 'FALLO'} {nombre}{('  -> ' + extra) if extra else ''}")
        if not ok:
            fallos.append(nombre)

    if verbose:
        print("REGLA 31 de panel — sobre MI PROCEDIMIENTO, con latentes hechos a mano\n")

    hechos, verdad = _latentes_de_mentira()

    s, real, ctrl = selectividad(hechos["verdad"], verdad, semilla=3)
    caso("control positivo: el latente que ES la verdad saca selectividad alta", s > 0.5,
         f"sel {s:.3f} (real {real:.3f} - control {ctrl:.3f})")

    s, real, ctrl = selectividad(hechos["ruido"], verdad, semilla=3)
    caso("señuelo: ruido puro NO saca selectividad", s <= 0.05,
         f"sel {s:.3f} (real {real:.3f} - control {ctrl:.3f})")

    s_memo, real_m, ctrl_m = selectividad(hechos["memorizador"], verdad, semilla=3)
    caso("el memorizador se desploma fuera de muestra y el recorte lo deja en CERO",
         s_memo == 0.0, f"sel {s_memo:.3f} (real {real_m:.3f} / control {ctrl_m:.3f})")

    caso("el recorte trata un R2 negativo como NINGUNA informacion, no como informacion negativa",
         _sin_informacion(-285.58) == 0.0 and _sin_informacion(0.7) == 0.7)

    caso("el control de otra trayectoria es temporalmente COHERENTE, no barajado",
         float(np.abs(np.diff(objetivo_de_otra_trayectoria(verdad, 3), axis=0)).mean())
         < float(np.abs(np.diff(permutar_objetivo(verdad, 3), axis=0)).mean()))

    caso("la permutacion no cambia la distribucion marginal, solo el orden",
         np.allclose(np.sort(permutar_objetivo(verdad, 3), axis=0), np.sort(verdad, axis=0)))

    f = METODO["formulas"][0]
    base = f["base"]["ruido_latente"]
    antes, despues = _metodo_medir(base), _metodo_medir(base * f["factor"])
    caso(f"metamorfica: mas ruido de medida = menos selectividad (base {base}, x{f['factor']})",
         despues < antes, f"{antes:.4f} -> {despues:.4f}")

    p = probabilidad_del_azar()
    caso("el azar NO pasa el criterio de conteo congelado", p <= 0.05, f"P={p:.4f}")

    caso("la lectura no lineal tambien distingue verdad de ruido",
         selectividad(hechos["verdad"], verdad, 3, CAPACIDAD_MLP)[0]
         > selectividad(hechos["ruido"], verdad, 3, CAPACIDAD_MLP)[0])

    if verbose:
        print("\nREGLA 31: " + ("APRUEBA — la selectividad distingue leer de memorizar"
                                if not fallos else f"REPRUEBA en {len(fallos)}: {fallos}"))
    return 0 if not fallos else 1


# ------------------------------------------------------------------------------- la corrida
def _una(semilla):
    """Entrena las DOS arquitecturas publicadas sobre LA MISMA escena y mide el panel entero.
    La perdida es la de `ojos_keypoint.entrenar` — este modulo no define ninguna."""
    vids, verdad = OK.escena(semilla)
    X = torch.tensor(vids)
    fila = {"semilla": int(semilla)}
    predicciones = {}
    for nombre, M in (("pixel", OK.Pixel()), ("keypoint", OK.Keypoint())):
        m, _p = OK.entrenar(M, X, semilla=semilla)
        with torch.no_grad():
            Z = m.z(X).numpy()
        sel, real, ctrl = selectividad(Z, verdad, semilla=semilla)
        sel_nl, real_nl, ctrl_nl = selectividad(Z, verdad, semilla, CAPACIDAD_MLP)
        fila[nombre] = {"selectividad": round(sel, 4), "r2_crudo": round(real, 4),
                        "r2_de_control": round(ctrl, 4),
                        "selectividad_no_lineal": round(sel_nl, 4),
                        "r2_crudo_no_lineal": round(real_nl, 4),
                        "r2_de_control_no_lineal": round(ctrl_nl, 4)}
        corte = int(len(Z) * FRACCION_AJUSTE)
        A = np.hstack([Z[:corte], np.ones((corte, 1))])
        B = np.hstack([Z[corte:], np.ones((len(Z) - corte, 1))])
        predicciones[nombre] = B @ np.linalg.lstsq(A, verdad[:corte], rcond=None)[0]
    return fila, predicciones


def correr(salida=None, verbose=True):
    filas, preds = [], {"pixel": [], "keypoint": []}
    for s in SEMILLAS:
        fila, p = _una(s)
        filas.append(fila)
        for k in preds:
            preds[k].append(p[k])
        if verbose:
            print(f"  semilla {s}: keypoint sel {fila['keypoint']['selectividad']:+.4f} "
                  f"(crudo {fila['keypoint']['r2_crudo']:.4f}, control "
                  f"{fila['keypoint']['r2_de_control']:+.4f}) · pixel sel "
                  f"{fila['pixel']['selectividad']:+.4f} (crudo {fila['pixel']['r2_crudo']:.4f}, "
                  f"control {fila['pixel']['r2_de_control']:+.4f})")

    gana_keypoint = sum(1 for f in filas
                        if f["keypoint"]["selectividad"] > f["pixel"]["selectividad"])
    fs = _metodo_sanidad()
    hechos, verdad = _latentes_de_mentira()

    datos = {
        "prerregistro": 65,
        "semillas": len(SEMILLAS),
        "exigidas": MINIMAS_A_FAVOR,
        "probabilidad_del_azar": probabilidad_del_azar(),
        "capacidad_de_la_lectura_no_lineal": CAPACIDAD_MLP,
        "semillas_donde_el_keypoint_tiene_mas_selectividad": gana_keypoint,
        "selectividad_mediana_keypoint": float(np.median([f["keypoint"]["selectividad"]
                                                          for f in filas])),
        "selectividad_mediana_pixel": float(np.median([f["pixel"]["selectividad"]
                                                       for f in filas])),
        "r2_crudo_mediano_keypoint": float(np.median([f["keypoint"]["r2_crudo"] for f in filas])),
        "r2_crudo_mediano_pixel": float(np.median([f["pixel"]["r2_crudo"] for f in filas])),
        "acuerdo_entre_semillas_keypoint": acuerdo_entre_semillas(preds["keypoint"]),
        "acuerdo_entre_semillas_pixel": acuerdo_entre_semillas(preds["pixel"]),
        "defecto_heredado": ("los dos codificadores llevan publicado que su semilla NO controla la "
                             "inicializacion de los pesos (CORRECCION-01). Estan sellados, no se "
                             "tocan, y toda conclusion de aqui arrastra ese defecto"),
        "filas": filas,
        "ficha": fs,
        "criterios": {
            "A_el_control_funciona": bool(fs["selectividad_del_ruido"] <= 0.05),
            "B_el_control_no_mata_la_señal": bool(fs["selectividad_de_la_verdad"] > 0.5),
            "C_distingue_memorizar_de_leer": bool(fs["selectividad_del_memorizador"]
                                                  < fs["selectividad_de_la_verdad"]),
            "D_la_ventaja_del_cuello_de_botella_sobrevive": bool(gana_keypoint >= MINIMAS_A_FAVOR),
            "E_las_dos_lecturas_se_reportan": all("selectividad_no_lineal" in f[k]
                                                  for f in filas for k in ("pixel", "keypoint")),
        },
    }
    c = datos["criterios"]
    if not c["A_el_control_funciona"]:
        datos["veredicto"] = ("SE DESCARTA EL PANEL — saca selectividad sobre ruido puro: el "
                              "instrumento la inventa")
    elif not c["B_el_control_no_mata_la_señal"]:
        datos["veredicto"] = ("SE DESCARTA EL PANEL — el control borra señal real: sobre el latente "
                              "que ES la verdad la selectividad se queda baja")
    elif not c["C_distingue_memorizar_de_leer"]:
        datos["veredicto"] = ("SE DESCARTA EL PANEL — no distingue leer de memorizar, luego es el "
                              "R2 crudo con otro nombre")
    elif c["D_la_ventaja_del_cuello_de_botella_sobrevive"]:
        datos["veredicto"] = (f"LA VENTAJA DEL CUELLO DE BOTELLA SOBREVIVE AL CONTROL — el keypoint "
                              f"tiene mas selectividad que el pixel en {gana_keypoint} de "
                              f"{len(SEMILLAS)} semillas, con un criterio que el azar pasa el "
                              f"{probabilidad_del_azar():.1%} de las veces")
    else:
        datos["veredicto"] = (f"NUESTRA VENTAJA PUBLICADA ERA DE LA SONDA, NO DEL CUELLO DE BOTELLA "
                              f"— el keypoint supera al pixel en selectividad solo en "
                              f"{gana_keypoint} de {len(SEMILLAS)} y hacian falta "
                              f"{MINIMAS_A_FAVOR}. El INFORME-67 necesita una correccion")

    if salida:
        ruta = os.path.join(BASE, salida)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    if verbose:
        print(f"\nselectividad mediana: keypoint {datos['selectividad_mediana_keypoint']:+.4f} · "
              f"pixel {datos['selectividad_mediana_pixel']:+.4f}")
        print(f"R2 crudo mediano:     keypoint {datos['r2_crudo_mediano_keypoint']:.4f} · "
              f"pixel {datos['r2_crudo_mediano_pixel']:.4f}")
        print(f"acuerdo entre semillas (indicador, sin veto): keypoint "
              f"{datos['acuerdo_entre_semillas_keypoint']:.4f} · pixel "
              f"{datos['acuerdo_entre_semillas_pixel']:.4f}")
        for k, v in c.items():
            print(f"  {'ok   ' if v else 'FALLO'} {k}")
        print(f"\nVEREDICTO: {datos['veredicto']}")
    return datos


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Prerregistro 65: el panel de metricas")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--salida", default="resultados/p65-panel/medida.json")
    a = ap.parse_args()
    if a.regla31:
        sys.exit(regla31())
    correr(salida=a.salida)
