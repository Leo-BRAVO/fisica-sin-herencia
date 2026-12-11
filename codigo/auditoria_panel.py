# auditoria_panel.py — LA AUDITORIA DEL CONTROL DE `panel.py` (CORRECCION-04, 11-dic-2026).
#
# QUE ES ESTO Y QUE NO ES. NO ES UN ESTUDIO: no tiene prerregistro, no declara METODO, no pasa LA
# PUERTA y no lleva sello. Es una herramienta de AUDITORIA, como `panel_datos.py` o `boleta.py`: mide
# algo que ya esta publicado para poder corregirlo. Lo digo aqui arriba porque un archivo que mide y
# no declara su naturaleza es exactamente la clase de cosa que este proyecto no deja pasar.
#
# QUE AUDITA. `codigo/panel.py` esta SELLADO y NO SE EDITA. Su control "objetivo de otra
# trayectoria" sortea las frecuencias con rng.uniform(0.7, 1.4), y LA ESCENA DE `ojos_keypoint` SE
# MUEVE A 0.9, que esta DENTRO de ese rango. Nada impide que el control sortee una frecuencia
# arbitrariamente cercana a la de la escena, y entonces el "control" es casi la misma trayectoria
# que la verdad: puntua alto, la selectividad se hunde, y el instrumento borra señal real.
#
# LO QUE ESTA HERRAMIENTA MIDE, con los datos y no con mi palabra:
#   1) la distancia de cada frecuencia sorteada a la 0.9 de la escena, semilla a semilla;
#   2) la selectividad y el R2 de control CON LA VERDAD EXACTA como latente, que es el control
#      positivo del propio instrumento: ahi la selectividad DEBERIA ser ~1 y el control ~0;
#   3) si la ficha de sanidad de `panel.py` —que exige selectividad > 0.5 y la corre con semilla=3—
#      pasaria con otras semillas;
#   4) la correlacion entre (1) y el R2 de control que el estudio publicado midio de verdad, para
#      saber si el defecto explica lo publicado o no.
#
# EL CRITERIO B DEL PRERREGISTRO 65 NO TENIA NUMERO: decia que la selectividad del latente verdadero
# saldria "alta". Esta herramienta le pone el numero sobre las quince semillas.

import os
import sys
import json
import argparse

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import panel as P                                                          # noqa: E402

FRECUENCIA_DE_LA_ESCENA = 0.9     # ojos_keypoint: cx = N/2 + 8*cos(0.9*t), cy con sin(0.9*t)
RANGO_DEL_CONTROL = (0.7, 1.4)    # panel.objetivo_de_otra_trayectoria: rng.uniform(0.7, 1.4, d)
PISO_DE_LA_FICHA = 0.5            # panel._metodo_sanidad exige selectividad del verdadero > 0.5
SEMILLA_DE_LA_FICHA = 3           # ...y la corre con esta
DATOS_PUBLICADOS = os.path.join(BASE, "resultados", "p65-panel", "medida.json")


def frecuencias_sorteadas(semilla, d=2):
    """Las frecuencias que `panel.objetivo_de_otra_trayectoria` sortea para esta semilla. Se
    reproduce su consumo del generador EN EL MISMO ORDEN; si cambiara, esta auditoria dejaria de
    hablar de lo que cree, y por eso `comprobar_que_reproduzco_el_sorteo` lo verifica contra el
    propio modulo sellado."""
    rng = np.random.default_rng(int(semilla) + 50000)
    rng.uniform(0, 10)                       # el desfase temporal
    rng.uniform(0, 2 * np.pi, d)             # las fases
    return rng.uniform(RANGO_DEL_CONTROL[0], RANGO_DEL_CONTROL[1], d)


def comprobar_que_reproduzco_el_sorteo(semilla=373, n=200, d=2):
    """CONTROL POSITIVO DE LA AUDITORIA: reconstruyo la trayectoria de control con las frecuencias
    que digo que se sortean y la comparo con la que el modulo SELLADO devuelve. Si no coinciden
    exactamente, todo lo que sigue habla de otro sorteo y la auditoria no vale."""
    objetivo = np.zeros((n, d))
    suya = P.objetivo_de_otra_trayectoria(objetivo, semilla)
    rng = np.random.default_rng(int(semilla) + 50000)
    t = np.linspace(0, 20, n) + rng.uniform(0, 10)
    fases = rng.uniform(0, 2 * np.pi, d)
    frec = rng.uniform(RANGO_DEL_CONTROL[0], RANGO_DEL_CONTROL[1], d)
    mia = np.column_stack([np.cos(frec[k] * t + fases[k]) for k in range(d)])
    return bool(np.array_equal(suya, mia))


def spearman(xs, ys):
    """Spearman con EMPATES A RANGO MEDIO (leccion del bloque 5: argsort(argsort) los reparte mal)."""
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


def auditar(salida=None):
    hechos, verdad = P._latentes_de_mentira()
    Z = hechos["verdad"]

    filas = []
    for s in P.SEMILLAS:
        frec = frecuencias_sorteadas(s)
        distancias = [abs(float(f) - FRECUENCIA_DE_LA_ESCENA) for f in frec]
        sel, real, ctrl = P.selectividad(Z, verdad, semilla=s)
        sel_nl, real_nl, ctrl_nl = P.selectividad(Z, verdad, semilla=s,
                                                  neuronas=P.CAPACIDAD_MLP)
        filas.append({
            "semilla": int(s),
            "frecuencias_del_control": [float(f) for f in frec],
            "distancia_minima_a_la_frecuencia_de_la_escena": min(distancias),
            "con_la_verdad_exacta_como_latente": {
                "selectividad": sel, "r2_real": real, "r2_de_control": ctrl,
                "selectividad_no_lineal": sel_nl, "r2_de_control_no_lineal": ctrl_nl,
            },
            "la_ficha_reprobaria_con_esta_semilla": bool(sel <= PISO_DE_LA_FICHA),
        })

    con_control = [f for f in filas if f["con_la_verdad_exacta_como_latente"]["r2_de_control"] > 0.0]
    reprobarian = [f for f in filas if f["la_ficha_reprobaria_con_esta_semilla"]]
    selectividades = [f["con_la_verdad_exacta_como_latente"]["selectividad"] for f in filas]

    publicado = json.load(open(DATOS_PUBLICADOS, encoding="utf-8"))
    distancias = [f["distancia_minima_a_la_frecuencia_de_la_escena"] for f in filas]
    controles_publicados = [fila["keypoint"]["r2_de_control"] for fila in publicado["filas"]]
    semillas_publicadas = [fila["semilla"] for fila in publicado["filas"]]

    datos = {
        "que_es": ("auditoria de codigo/panel.py, que esta SELLADO y no se edita. NO es un estudio: "
                   "sin prerregistro, sin METODO, sin sello"),
        "frecuencia_de_la_escena": FRECUENCIA_DE_LA_ESCENA,
        "rango_del_control": list(RANGO_DEL_CONTROL),
        "la_escena_cae_dentro_del_rango": bool(RANGO_DEL_CONTROL[0] < FRECUENCIA_DE_LA_ESCENA
                                               < RANGO_DEL_CONTROL[1]),
        "reproduzco_el_sorteo_del_modulo_sellado": comprobar_que_reproduzco_el_sorteo(),
        "filas": filas,
        "semillas_con_control_no_nulo": [f["semilla"] for f in con_control],
        "cuantas_semillas_con_control_no_nulo": len(con_control),
        "peor_semilla": max(filas,
                            key=lambda f: f["con_la_verdad_exacta_como_latente"]["r2_de_control"]
                            )["semilla"],
        "peor_r2_de_control": max(f["con_la_verdad_exacta_como_latente"]["r2_de_control"]
                                  for f in filas),
        "peor_selectividad": min(selectividades),
        "CRITERIO_B_del_prerregistro_65_no_tenia_numero": {
            "lo_que_decia": "la selectividad del latente que ES la verdad sale 'alta', sin numero",
            "minimo_sobre_las_15_semillas": float(np.min(selectividades)),
            "mediana_sobre_las_15_semillas": float(np.median(selectividades)),
            "maximo_sobre_las_15_semillas": float(np.max(selectividades)),
            "semillas_por_debajo_del_piso_de_la_ficha": [f["semilla"] for f in reprobarian],
            "cuantas_por_debajo_del_piso": len(reprobarian),
        },
        "la_ficha_pasa_por_la_semilla_que_le_toca": {
            "semilla_que_usa_la_ficha": SEMILLA_DE_LA_FICHA,
            "piso_que_exige": PISO_DE_LA_FICHA,
            "selectividad_con_esa_semilla": P.selectividad(Z, verdad,
                                                           semilla=SEMILLA_DE_LA_FICHA)[0],
            "semillas_con_las_que_reprobaria": [f["semilla"] for f in reprobarian],
        },
        "el_defecto_explica_lo_publicado": {
            "spearman_distancia_contra_control_publicado": spearman(distancias,
                                                                    controles_publicados),
            "nota": ("si el defecto explicara el control publicado, esta correlacion seria "
                     "NEGATIVA y grande: menos distancia, mas control. Se reporta el numero y no "
                     "una impresion"),
            "semillas_publicadas": semillas_publicadas,
            "controles_publicados_del_keypoint": controles_publicados,
        },
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="auditoria del control de panel.py (CORRECCION-04)")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    d = auditar(args.salida)
    print(json.dumps({k: v for k, v in d.items() if k != "filas"}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
