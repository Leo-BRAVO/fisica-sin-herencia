# panel_ficha.py — LA FICHA DEL PANEL, SOBRE LAS QUINCE SEMILLAS Y NO SOBRE UNA
# (orden del director del 11-dic-2026: "corrige la ficha de panel.py para que no dependa de una
# sola semilla". Lo abre la CORRECCION-04).
#
# POR QUE ESTE MODULO EXISTE EN VEZ DE EDITAR panel.py. `codigo/panel.py` ESTA SELLADO, y la lista
# del director de "lo que el lazo no puede hacer, nunca" dice: editar un modulo sellado mata su
# sello y deja IRREPRODUCIBLE SU ACTA —el INFORME-76—, y el arreglo va en un modulo nuevo que
# importa al viejo. Asi que el arreglo va aqui. El efecto practico es el que el director pidio: la
# ficha deja de depender de un sorteo.
#
# EL DEFECTO QUE ARREGLA, medido en la CORRECCION-04. `panel._metodo_sanidad` exige que la
# selectividad del latente que ES LA VERDAD supere 0.5, y la corre con UNA SOLA SEMILLA, la 3, que
# da 0.9998. CON LA SEMILLA 431 DARIA 0.4805 Y REPROBARIA. El control positivo del instrumento
# pasaba por el sorteo que le tocaba, y LA PUERTA aprobo el modulo por eso. La causa es el error
# nº34: su control "otra trayectoria" sortea frecuencias en [0.7, 1.4] y la escena de
# `ojos_keypoint` se mueve a 0.9, DENTRO del rango.
#
# QUE HACE ESTA FICHA. Corre los tres latentes de mentira de `panel` —la verdad, el ruido puro y el
# memorizador— sobre LAS QUINCE SEMILLAS del prerregistro 65, y exige el umbral que EL DIRECTOR fijo
# el 11-dic-2026: selectividad de al menos 0.5 en TODAS las semillas, no en la que toque.
#
# NO MODIFICA NADA DE `panel`: importa su `selectividad`, sus `_latentes_de_mentira` y sus
# `SEMILLAS`. Si cambiaran, esta ficha medira lo que haya cambiado y no lo que yo supuse.

import os
import sys
import json
import argparse

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import panel as P                                                          # noqa: E402

# EL UMBRAL LO FIJO EL DIRECTOR el 11-dic-2026, con sus palabras: "En el proximo prerregistro el
# umbral se escribe antes de correr: selectividad de al menos 0,5 en todas las semillas."
PISO_DE_SELECTIVIDAD = 0.5
TECHO_DEL_RUIDO = 0.05          # el mismo que panel.py exige: ruido puro no inventa selectividad
TECHO_DEL_MEMORIZADOR = 0.05    # el mismo: memorizar no es leer
FRECUENCIA_DE_LA_ESCENA = 0.9   # ojos_keypoint: cos(0.9*t), sin(0.9*t)
RANGO_DEL_CONTROL = (0.7, 1.4)  # panel.objetivo_de_otra_trayectoria


def por_semilla():
    """La ficha de `panel`, semilla a semilla, sobre los tres latentes de mentira."""
    hechos, verdad = P._latentes_de_mentira()
    filas = []
    for s in P.SEMILLAS:
        fila = {"semilla": int(s)}
        for nombre in ("verdad", "ruido", "memorizador"):
            sel, real, ctrl = P.selectividad(hechos[nombre], verdad, semilla=s)
            fila[nombre] = {"selectividad": sel, "r2_real": real, "r2_de_control": ctrl}
        filas.append(fila)
    return filas


def revisar(verbose=True):
    """EL GUARDIAN. Devuelve la lista de fallos bloqueantes. Vacia = en verde.

    Exige lo mismo que la ficha de `panel` pero EN TODAS LAS SEMILLAS: que la verdad supere el piso,
    que el ruido puro no lo pase, y que el memorizador no lo pase. Si una sola semilla falla, falla."""
    filas = por_semilla()
    fallos = []
    if not filas:
        fallos.append("no hay ni una semilla que revisar: la ficha aprobaria sobre vacio")
    for f in filas:
        if f["verdad"]["selectividad"] <= PISO_DE_SELECTIVIDAD:
            fallos.append(f"semilla {f['semilla']}: el latente que ES LA VERDAD saca selectividad "
                          f"{f['verdad']['selectividad']:.4f}, por debajo del piso "
                          f"{PISO_DE_SELECTIVIDAD} — el control esta borrando señal real, y su "
                          f"r2 de control es {f['verdad']['r2_de_control']:.4f}")
        if f["ruido"]["selectividad"] > TECHO_DEL_RUIDO:
            fallos.append(f"semilla {f['semilla']}: ruido puro saca selectividad "
                          f"{f['ruido']['selectividad']:.4f} — el instrumento la inventa")
        if f["memorizador"]["selectividad"] > TECHO_DEL_MEMORIZADOR:
            fallos.append(f"semilla {f['semilla']}: el memorizador saca selectividad "
                          f"{f['memorizador']['selectividad']:.4f} — no distingue leer de memorizar")
    if verbose:
        print("=== LA FICHA DEL PANEL, SOBRE LAS QUINCE SEMILLAS (orden del director, 11-dic-2026) ===")
        sel = [f["verdad"]["selectividad"] for f in filas]
        print(f"  latente VERDAD    : minimo {min(sel):.4f} · mediana {float(np.median(sel)):.4f} "
              f"· maximo {max(sel):.4f} · piso exigido {PISO_DE_SELECTIVIDAD}")
        print(f"  por debajo del piso: "
              f"{[f['semilla'] for f in filas if f['verdad']['selectividad'] <= PISO_DE_SELECTIVIDAD]}")
        print(f"  la causa, error nº34: el control sortea en {RANGO_DEL_CONTROL} y la escena se "
              f"mueve a {FRECUENCIA_DE_LA_ESCENA}, DENTRO del rango")
        for f in fallos:
            print(f"  FALLO {f}")
        print("\nFICHA DEL PANEL: " + ("TODO OK en las quince semillas"
                                       if not fallos else
                                       f"{len(fallos)} FALLOS BLOQUEANTES"))
    return fallos


def medir(salida=None):
    filas = por_semilla()
    sel = [f["verdad"]["selectividad"] for f in filas]
    datos = {
        "que_es": ("la ficha de panel.py corrida sobre LAS QUINCE SEMILLAS en vez de la 3. "
                   "panel.py esta SELLADO y no se edita: el arreglo va en este modulo nuevo que lo "
                   "importa, como manda la lista del director"),
        "umbral_fijado_por_el_director": PISO_DE_SELECTIVIDAD,
        "la_ficha_de_panel_usa_una_sola_semilla": 3,
        "semillas": [int(s) for s in P.SEMILLAS],
        "por_semilla": filas,
        "latente_verdad_minimo": float(min(sel)),
        "latente_verdad_mediana": float(np.median(sel)),
        "latente_verdad_maximo": float(max(sel)),
        "semillas_por_debajo_del_piso": [f["semilla"] for f in filas
                                         if f["verdad"]["selectividad"] <= PISO_DE_SELECTIVIDAD],
        "fallos": revisar(verbose=False),
        "la_causa": ("error nº34 del catalogo: el control 'otra trayectoria' sortea frecuencias en "
                     f"{list(RANGO_DEL_CONTROL)} y la escena de ojos_keypoint se mueve a "
                     f"{FRECUENCIA_DE_LA_ESCENA}, DENTRO del rango, asi que el control puede salir "
                     "casi igual a la verdad"),
        "lo_que_esta_ficha_NO_arregla": ("el defecto de panel.py sigue ahi y sigue contado como "
                                         "deuda en disciplina.CON_DEFECTO_PUBLICADO. Esta ficha "
                                         "DETECTA que falla; no arregla el control"),
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="la ficha del panel sobre las quince semillas")
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.medir:
        d = medir(args.salida)
        print(json.dumps({k: v for k, v in d.items() if k != "por_semilla"},
                         indent=2, ensure_ascii=False))
        return 0
    return 1 if revisar() else 0


if __name__ == "__main__":
    sys.exit(main())
