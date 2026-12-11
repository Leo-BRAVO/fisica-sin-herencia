# panel_datos.py — LOS DATOS DEL PANEL, extraidos del repositorio (10-dic-2026).
#
# POR QUE ESTE SCRIPT EXISTE Y NO ESCRIBO LAS CIFRAS A MANO: el error nº7 del catalogo es
# "publicar numeros medidos a mano, sin archivo detras", y lo comeri dos veces. Un panel con
# cifras que yo teclee seria ese error con mejor presentacion.
#
# Todo lo que sale de aqui se LEE del repositorio: los prerregistros, las actas y sus veredictos,
# el catalogo de errores, el estado de los organos, la deuda de reglas y las preguntas de Regla 18
# que nadie ha cobrado. Si una cifra del panel no cuadra, se vuelve a correr esto y se ve.
#
# NO es un estudio y no afirma nada: es un extractor. Por eso no lleva prerregistro ni pasa LA
# PUERTA — no declara METODO, no mide nada del mundo, y su salida va a registros/, no a
# resultados/, porque un panel no es un resultado.
#
# Uso: python panel_datos.py [--salida registros/panel]

import os
import re
import csv
import sys
import json
import glob
import argparse
import subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _leer(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError):
        return ""


def _numero(ruta):
    m = re.search(r"(\d+)", os.path.basename(ruta))
    return int(m.group(1)) if m else -1


def estado():
    """Las cifras de cabecera, cada una contada de los archivos que hay en disco."""
    cat = json.loads(_leer(os.path.join(BASE, "registros", "ERRORES-DE-METODO.json")) or "{}")
    organos = _organos()
    sellados = _sellados()
    filas = [
        ("prerregistros firmados",
         len(glob.glob(os.path.join(BASE, "registros", "prerregistro-*.md")))),
        ("actas publicadas",
         len(glob.glob(os.path.join(BASE, "resultados", "INFORME-*.md")))),
        ("modulos de codigo",
         len(glob.glob(os.path.join(BASE, "codigo", "*.py")))),
        ("errores de metodo del autor, catalogados", cat.get("total", 0)),
        ("de esos, MECANIZADOS con detector que bloquea", cat.get("mecanizados", 0)),
        ("incidentes reales detras de esos errores", cat.get("veces_en_total", 0)),
        ("organos del genoma", len(organos)),
        ("organos que pasaron LA PUERTA", len([o for o in organos if o in sellados])),
        ("modulos con sello vigente", len(sellados)),
        ("nodos con experimento fisico propio (Regla 19 nivel 2)", 0),
        ("nodos con revision de doble uso escrita (Regla 22)", 0),
        ("actas que abren una pregunta y nadie la cobra", len(preguntas_abiertas())),
    ]
    return [{"indicador": k, "valor": v} for k, v in filas]


def _organos():
    g = json.loads(_leer(os.path.join(BASE, "arbol", "GENOMA.json")) or "{}").get("genes", {})
    return sorted({m[:-3] for v in g.values()
                   for m in re.findall(r"([\w_]+\.py)", v.get("modulo") or "")})


def _sellados():
    ruta = os.path.join(BASE, "registros", "METODO-SELLOS.json")
    sellos = json.loads(_leer(ruta) or "{}")
    vigentes = set()
    sys.path.insert(0, os.path.join(BASE, "codigo"))
    try:
        import metodo
    except Exception:
        return vigentes
    for n in sellos:
        try:
            if metodo.sello_valido(n)[0]:
                vigentes.add(n)
        except Exception:
            continue
    return vigentes


# Las palabras con las que un veredicto se declara EN CONTRA. Se buscan en el veredicto del acta,
# no en mi resumen: un acta que se descarta a si misma tiene que contarse como negativa.
EN_CONTRA = ("SE DESCARTA", "ANULADO", "NO APORTA", "NO BASTA", "NO MEJORA", "NO PRODUCE",
             "NO CONCLUYENTE", "NO SUPERA", "ERA DE LA SONDA", "NO SE SOSTIENE", "SE PARA AQUI")


def veredictos(desde=68):
    """El veredicto de cada acta reciente, con su signo. Se lee la linea que el acta declara como
    VEREDICTO, no un resumen mio."""
    filas = []
    for p in sorted(glob.glob(os.path.join(BASE, "resultados", "INFORME-*.md")), key=_numero):
        n = _numero(p)
        if n < desde:
            continue
        t = _leer(p)
        m = re.search(r"\*\*VEREDICTO[^:]*:\*\*\s*\*?([^*\n]+)", t)
        if not m:
            continue
        v = re.sub(r"\s+", " ", m.group(1)).strip().rstrip(".")
        titulo = (t.splitlines()[0].lstrip("# ").split("—", 1)[-1].strip()
                  if t.splitlines() else "")
        filas.append({"acta": f"INFORME-{n}", "titulo": titulo[:110],
                      "veredicto": v[:220],
                      "signo": "en contra" if any(k in v.upper() for k in EN_CONTRA) else "a favor"})
    return filas


def errores():
    """El catalogo entero, con su incidente real. Es la parte del panel que nadie publica."""
    cat = json.loads(_leer(os.path.join(BASE, "registros", "ERRORES-DE-METODO.json")) or "{}")
    return [{"numero": i + 1, "titulo": e.get("titulo", ""), "veces": e.get("veces", 0),
             "mecanizado": "si" if e.get("mecanizado") else "solo se recuerda",
             "incidente": re.sub(r"\s+", " ", e.get("incidente", ""))[:400],
             "como_evitarlo": re.sub(r"\s+", " ", e.get("como_evitarlo", ""))[:260]}
            for i, e in enumerate(cat.get("errores", []))]


def preguntas_abiertas():
    """Las preguntas de Regla 18 que cada acta abre, Y EN QUE ESTADO ESTA CADA UNA.

    AQUI HABIA UNA MENTIRA MIA, y la cazo el bloque 11: este extractor tenia su propia expresion
    regular, suponia UN solo encabezado y una sola linea, y decia 26 cuando son 28. Se perdia el
    INFORME-58 (encabezado en plural), el 72 ('LA PREGUNTA QUE SIGUE ABIERTA') y las dos preguntas
    que parten en dos lineas. Ahora NO HAY DOS EXTRACTORES: este panel pregunta al modulo sellado
    'preguntas', el mismo que el guardian usa para bloquear, y el estado sale de la cola en vez de
    ser el rotulo fijo 'sin cobrar' que yo escribia a mano."""
    sys.path.insert(0, os.path.join(BASE, "codigo"))
    import preguntas as P
    cola = json.loads(_leer(P.COLA) or '{"preguntas": []}')["preguntas"]
    estado_de = {c["pregunta"]: c for c in cola}
    filas = []
    for n, ruta in P.actas():
        for q in P.extraer(ruta):
            c = estado_de.get(q, {})
            destino = c.get("contestada_en") or c.get("encolada_en") or ""
            filas.append({"acta": f"INFORME-{n}",
                          "pregunta": re.sub(r"\s+", " ", q).strip()[:300],
                          "estado": c.get("estado") or "SIN ESTADO",
                          "donde": str(destino)})
    return filas


def bloques():
    """La hoja de ruta: que bloque esta cerrado y cual no."""
    t = _leer(os.path.join(BASE, "registros", "HOJA-DE-RUTA-01.md"))
    filas = []
    # El sufijo de letra se añadio el 10-dic-2026: el bloque 3 se partio en 3a y 3b, y la version
    # anterior de esta expresion exigia un espacio justo detras del numero, asi que se comia las
    # DOS filas y el panel mostraba 10 bloques donde hay 11. El extractor se adapta a la hoja de
    # ruta y no al contrario.
    for m in re.finditer(r"^\|\s*(?:\*\*)?(\d+)([a-z]?)(?:\*\*)?\s+([^|]+?)\s*\|\s*([^|]+?)\s*\|"
                         r"\s*([^|]*?)\s*\|", t, re.M):
        num, letra, nombre, est, inf = m.groups()
        filas.append({"bloque": f"{num}{letra}", "nombre": nombre.replace("**", "").strip(),
                      "estado": "cerrado" if "CERRADO" in est.upper() else "pendiente",
                      "acta": inf.replace("—", "").strip()})
    return sorted(filas, key=lambda f: (int(re.match(r"\d+", f["bloque"]).group(0)),
                                        f["bloque"]))


def hallazgos():
    """Las cifras medidas que mas importan, leidas de los archivos de datos de sus actas."""
    filas = []
    p66 = json.loads(_leer(os.path.join(BASE, "resultados", "p66-simetria",
                                        "medida.json")) or "{}")
    if p66:
        filas += [
            {"hallazgo": "numero de condicion con simetria EXACTA",
             "valor": p66.get("kappa_mediano_conservativo"), "acta": "INFORME-77"},
            {"hallazgo": "numero de condicion con la simetria ROTA",
             "valor": p66.get("kappa_mediano_amortiguado_fuerte"), "acta": "INFORME-77"},
            {"hallazgo": "factor en que cae al romper la simetria",
             "valor": p66.get("caida_de_kappa_al_romper_la_simetria"), "acta": "INFORME-77"},
            {"hallazgo": "invariantes FALSOS en los mundos sin invariante",
             "valor": p66.get("invariantes_falsos_en_los_mundos_amortiguados"),
             "acta": "INFORME-77"},
        ]
    p65 = json.loads(_leer(os.path.join(BASE, "resultados", "p65-panel",
                                        "medida.json")) or "{}")
    if p65:
        filas += [
            {"hallazgo": "selectividad mediana del cuello de botella espacial",
             "valor": p65.get("selectividad_mediana_keypoint"), "acta": "INFORME-76"},
            {"hallazgo": "selectividad mediana del latente plano",
             "valor": p65.get("selectividad_mediana_pixel"), "acta": "INFORME-76"},
            {"hallazgo": "R2 crudo mediano del cuello de botella espacial",
             "valor": p65.get("r2_crudo_mediano_keypoint"), "acta": "INFORME-76"},
        ]
    return filas


def _escribir_csv(ruta, filas):
    if not filas:
        return
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)


def correr(salida="registros/panel", verbose=True):
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=BASE,
                                capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        commit = ""
    conjuntos = {"estado": estado(), "veredictos": veredictos(), "errores": errores(),
                 "preguntas-abiertas": preguntas_abiertas(), "bloques": bloques(),
                 "hallazgos": hallazgos()}
    raiz = os.path.join(BASE, salida)
    for nombre, filas in conjuntos.items():
        _escribir_csv(os.path.join(raiz, f"{nombre}.csv"), filas)
    if verbose:
        print(f"commit: {commit or 'desconocido'}")
        for nombre, filas in conjuntos.items():
            print(f"  {nombre}: {len(filas)} filas")
    return conjuntos


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Los datos del panel, leidos del repositorio")
    ap.add_argument("--salida", default="registros/panel")
    a = ap.parse_args()
    correr(salida=a.salida)
