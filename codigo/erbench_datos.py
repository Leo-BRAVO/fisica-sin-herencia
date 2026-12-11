# erbench_datos.py — EL DESGLOSE DESCRIPTIVO DE LA CORRIDA DE ERBench (11-dic-2026).
#
# POR QUE EXISTE: el acta del prerregistro 74 necesita citar cosas que la medida NO mide —cuantas
# recupero cada brazo en numeros enteros, donde cayeron esas recuperaciones, y como se reparten por
# nivel de ruido—. El error nº7 del catalogo es "publicar numeros medidos a mano, sin archivo
# detras", asi que esas cifras se extraen aqui y van a un archivo que el acta cita.
#
# NO ES UN ESTUDIO Y NO DECIDE NADA. Es un extractor, igual que panel_datos.py: no declara METODO,
# no pasa LA PUERTA, no tiene criterios y no puede aprobar ni reprobar. Todo lo que sale de aqui es
# POSTERIOR A LOS HECHOS y se marca como tal: el veredicto del bloque 17 lo fija
# resultados/p74-erbench/medida.json, que se escribio con los criterios congelados ANTES de correr.
# Si un desglose de aqui contradijera a la medida, manda la medida.
#
# Uso: python erbench_datos.py [--salida resultados/p74-erbench/diagnostico.json]

import os
import sys
import json
import argparse

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erbench                                                              # noqa: E402

BRAZOS = ("diego", "pysr", "lineal")


def _constantes(brazo):
    """Cuantas respuestas de un brazo son una CONSTANTE PURA, es decir el brazo diciendo 'no se'.
    Se cuenta sobre las expresiones escritas, no sobre la tabla de metricas: es una propiedad de la
    respuesta, no del juicio."""
    import sympy as sp
    n = 0
    ruta = os.path.join(erbench.BASE, "resultados", "p74-erbench", brazo, "expressions.txt")
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            try:
                if not sp.sympify(linea.strip()).free_symbols:
                    n += 1
            except Exception:
                pass
    return n


def desglose():
    sys.path.insert(0, os.path.join(erbench.EXTERNO, "src"))
    import benchmark

    tabla = pd.read_csv(os.path.join(erbench.EXTERNO, "train.csv"))
    m = json.load(open(erbench.MUESTRA, encoding="utf-8"))
    tareas = tabla[tabla["task_ID"].isin(m["task_IDs"])]
    problemas = benchmark.generate_dataset(seed=erbench.SEMILLA_DEL_CONJUNTO,
                                           dataframe=tareas, verbose=False)
    poli = np.array([erbench.es_polinomica(p["expression"]) for p in problemas])

    # LAS TAREAS POLINOMICAS SE CUENTAN EN LA FUENTE, NO EN LOS PROBLEMAS. Su generate_problems
    # permuta los nombres de variable por problema (lineas 56-85) y luego BARAJA la lista entera
    # (linea 94), asi que i//3 no identifica una tarea y las cadenas distintas no son tareas.
    # Ser polinomico no cambia al renombrar variables, asi que la cuenta honesta sale de las 300
    # expresiones de train.csv.
    poli_tareas = int(sum(erbench.es_polinomica(e) for e in tareas["expression"]))

    d = {"QUE_ES": ("desglose DESCRIPTIVO y POSTERIOR de la corrida del prerregistro 74. No es un "
                    "criterio y no decide nada: el veredicto esta en medida.json"),
         "problemas": int(len(problemas)),
         "tareas": int(len(tareas)),
         "tareas_polinomicas_de_grado_<=3": poli_tareas,
         "problemas_polinomicos": int(poli.sum()),
         "cuadra_tareas_por_tres": poli_tareas * 3 == int(poli.sum()),
         "brazos": {}}

    for b in BRAZOS:
        r = pd.read_csv(os.path.join(erbench.BASE, "resultados", "p74-erbench", b, "results.csv"))
        rec = r["recovery"].astype(bool).to_numpy()
        por_ruido = {}
        for nv in sorted(r["noise"].unique()):
            sel = (r["noise"] == nv).to_numpy()
            por_ruido[repr(float(nv))] = {"recuperadas": int(rec[sel].sum()),
                                          "problemas": int(sel.sum())}
        con_ruido = (r["noise"].to_numpy() > 0)
        d["brazos"][b] = {
            "recuperadas": int(rec.sum()), "problemas": int(len(rec)),
            "recuperadas_en_el_subconjunto_polinomico": int(rec[poli].sum()),
            "problemas_polinomicos": int(poli.sum()),
            "recuperadas_fuera_del_subconjunto": int(rec[~poli].sum()),
            "problemas_fuera_del_subconjunto": int((~poli).sum()),
            "recuperadas_con_ruido_mayor_que_cero": int(rec[con_ruido].sum()),
            "problemas_con_ruido_mayor_que_cero": int(con_ruido.sum()),
            "recuperadas_sin_ruido": int(rec[~con_ruido].sum()),
            "problemas_sin_ruido": int((~con_ruido).sum()),
            "ted_mediano": float(np.median(r["ted"])),
            "respuestas_que_son_constante_pura": _constantes(b),
            "por_nivel_de_ruido": por_ruido,
        }

    med = json.load(open(os.path.join(erbench.BASE, "resultados", "p74-erbench", "medida.json"),
                         encoding="utf-8"))
    # CUADRE CONTRA LA MEDIDA: si los enteros de aqui no reproducen las fracciones que decidieron
    # el veredicto, este desglose esta mal y hay que decirlo, no publicarlo.
    d["cuadra_con_la_medida"] = {
        b: (abs(d["brazos"][b]["recuperadas"] / d["brazos"][b]["problemas"]
                - med["A_TITULAR_recuperacion_global"][b]) < 1e-12
            and abs(d["brazos"][b]["recuperadas_en_el_subconjunto_polinomico"]
                    / d["brazos"][b]["problemas_polinomicos"]
                    - med["B_recuperacion_en_el_subconjunto_polinomico"][b]) < 1e-12)
        for b in BRAZOS}
    d["veces_que_pysr_recupera_lo_de_diego"] = (
        d["brazos"]["pysr"]["recuperadas"] / d["brazos"]["diego"]["recuperadas"]
        if d["brazos"]["diego"]["recuperadas"] else None)
    return d


def main():
    ap = argparse.ArgumentParser(description="desglose descriptivo de la corrida de ERBench")
    ap.add_argument("--salida", default=os.path.join(erbench.BASE, "resultados", "p74-erbench",
                                                     "diagnostico.json"))
    args = ap.parse_args()
    d = desglose()
    os.makedirs(os.path.dirname(args.salida), exist_ok=True)
    with open(args.salida, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(json.dumps(d["cuadra_con_la_medida"], ensure_ascii=False))
    print("cuadra tareas x 3 =", d["cuadra_tareas_por_tres"])
    print("escrito en", args.salida)


if __name__ == "__main__":
    main()
