# preguntas.py — LA COLA DE PREGUNTAS ABIERTAS: la Regla 18 se cobra a maquina, o no es una regla
# (prerregistro-69, FIRMADO 10-dic-2026, bloque 11 de la HOJA-DE-RUTA-01).
#
# EL ENCARGO, Y ES UN AGUJERO QUE EL DIRECTOR VIO Y YO NO. "deberiamos agregar un proceso que al
# momento de responder la pregunta sigues y te haces nuevas preguntas de la hipotesis y sigues
# preguntando, probando y mejorando a Diego". La Regla 18 obliga a cada acta a abrir una pregunta.
# VEINTIOCHO actas la abren. NINGUNA se cobra nunca. Yo elegia la siguiente a dedo, sin registro y
# sin que nada pudiera reprocharme el olvido: la Regla 18 era un ritual de cierre, no un proceso.
#
# LO QUE SE CONSTRUYE ES UN GUARDIAN, NO UN ADORNO. Extrae a maquina la pregunta de cada acta y
# exige que cada una este en uno de tres estados —contestada, encolada, descartada con razon
# escrita—. Tiene que poder BLOQUEAR contra mi, y el prerregistro congela los cinco casos en que
# debe hacerlo.
#
# LO QUE EL RECONOCIMIENTO REVELO ANTES DE FIRMAR, y es un fallo mio: mi propio extractor del panel
# (panel_datos.py) dice 26 y son 28. Supuse un formato unico y hay TRES encabezados distintos, y en
# dos actas la pregunta parte en dos lineas dentro de la cita. Ademas el INFORME-74 NO TIENE seccion
# de Regla 18 —violacion real, mia— y el INFORME-68 no existe: un hueco de numeracion que un modulo
# que enumere actas tiene que decir en voz alta en vez de tropezar en silencio.
#
# LO QUE ESTE MODULO NO PUEDE HACER, Y SE DICE AQUI ARRIBA. Comprueba la FORMA, no el contenido.
# 'contestada' significa "un informe posterior la toma", NO "la contesto bien". Ninguna maquina
# puede comprobar lo segundo. Y la clasificacion en los tres estados LA HAGO YO: el guardian me
# obliga a que cada pregunta tenga estado y a que el estado este bien formado; no me impide elegir
# mal el estado. Eso queda como deuda declarada y la rebaja —no la elimina— que la cola quede
# escrita y auditable.
#
# NO SE RECLAMA ORIGINALIDAD. Existen registros de preguntas de investigacion con estados en
# sistemas de agentes cientificos; el mas cercano que encontre es 'projio', con un YAML de estados
# not_started / in_progress / blocked / refuted. NO PUDE LEER su especificacion —su pagina da 404—
# asi que no se cual es su defecto y no afirmo ninguno. Lo unico que podria ser nuestro es que el
# registro tenga un guardian que bloquee el commit, y eso tampoco esta verificado: es del bloque 10.

import os
import re
import sys
import json
import random
import argparse

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

# QUE ESTUDIA ESTE MODULO: el PROPIO REPOSITORIO, sus actas de texto. No toca un dato de Diego, no
# importa un motor y no corre un mundo. Por eso su SUJETO no es el motor ni el organismo.
SUJETO = ("REPOSITORIO",)

ACTAS = os.path.join(BASE, "resultados")
COLA = os.path.join(BASE, "registros", "COLA-DE-PREGUNTAS.json")
RUTA = os.path.join(BASE, "registros", "HOJA-DE-RUTA-01.md")

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# LAS TRES REGLAS DE FORMATO, y son tres porque el prerregistro congela que a la cuarta se abandona:
# si hiciera falta una cuarta, el problema no es el extractor sino que la Regla 18 no tiene formato
# fijo, y entonces lo que hay que arreglar es la plantilla de las actas y no este modulo.
ENCABEZADOS = ("LA PREGUNTA QUE ABRE",          # 26 actas
               "LAS PREGUNTAS QUE ABRE",        # el INFORME-58, en plural
               "LA PREGUNTA QUE SIGUE ABIERTA")  # el INFORME-72
MAXIMO_DE_REGLAS_DE_FORMATO = 3

PRIMERA_ACTA_CON_REGLA18 = 50
ESTADOS = ("contestada", "encolada", "descartada")

SEMILLA_DE_LA_MUESTRA = 701        # fresca: la mas alta usada antes en este repositorio es 691
TAMANO_DE_LA_MUESTRA = 10
MAXIMO_CONTESTADAS_PREDICHO = 10   # "menos de 10 de 29", escrito antes de clasificar ninguna
MINIMO_QUE_REFUTA_LA_ACUSACION = 20

# EL TESTIGO, escrito A MANO en el prerregistro-69 ANTES de que este archivo existiera. No es una
# prediccion a ciegas y no se vende como tal: es una prueba de ESPECIFICACION. El modulo no puede
# ajustarse a lo que no ha visto, pero tampoco se le atribuye merito estadistico por acertarlo.
#
# ENMIENDA 1, Y NO ES AFLOJAR EL CRITERIO. El prerregistro dice "corrido sobre LOS 78 INFORMES", y
# mi primera version lo comparaba contra TODAS las actas, incluidas las que todavia no existian. En
# cuanto el INFORME-80 —el acta de este mismo bloque— abrio su pregunta, el testigo fallo: no por un
# defecto del extractor, sino porque un testigo escrito el 10-dic no puede hablar de un acta escrita
# despues. El techo del corpus se declara aqui, y el GUARDIAN si cubre las actas nuevas: lo que no
# las cubre es el testigo.
CORPUS_DEL_TESTIGO = 79          # el acta mas alta que existia al firmar el prerregistro-69

TESTIGO = {50: 1, 51: 1, 52: 1, 53: 1, 54: 1, 55: 1, 56: 1, 57: 1, 58: 2, 59: 1,
           60: 1, 61: 1, 62: 1, 63: 1, 64: 1, 65: 1, 66: 1, 67: 1, 69: 1,
           70: 1, 71: 1, 72: 1, 73: 1, 75: 1, 76: 1, 77: 1, 78: 1, 79: 1}

METODO = {
    "prerregistro": 69,
    "tipo_de_medida": "umbral",   # cada criterio es una condicion que se cumple o no se cumple
    "que_mide": ("si la pregunta de Regla 18 de cada acta se puede extraer a maquina sin inventar "
                 "preguntas donde no las hay, y si un guardian puede exigir que cada una este en "
                 "uno de tres estados —contestada, encolada, descartada con razon escrita— "
                 "bloqueando contra el autor cuando no lo esta"),
    "comparten_datos": {
        "hay": False,
        "porque": "no hay brazos que comparar sobre los mismos datos: hay UN extractor estricto y "
                  "UN rival tonto, y cada uno lee los MISMOS 78 archivos de texto por separado. "
                  "Lo que se compara son dos lecturas del mismo corpus, no dos tratamientos",
    },
    "linea_base": ("el extractor TONTO: toda linea de un acta que contenga un signo de "
                   "interrogacion. No mira encabezados, no reconoce secciones, no junta lineas: es "
                   "lo que haria cualquiera con un grep. Existe para una cosa — si el estricto no "
                   "encuentra nada que el tonto no encuentre, reconocer la seccion no aporta y el "
                   "modulo no se justifica"),
    "formulas": [
        {"base": {"variantes": 1}, "parametro": "variantes", "factor": 3.0, "esperado": "sube",
         "porque": "MONOTONIA POR CONSTRUCCION. Cada encabezado nuevo solo puede AÑADIR secciones "
                   "reconocidas, nunca quitar: el conjunto de actas con seccion reconocida crece "
                   "con el numero de variantes permitidas, y con el crece el recuento de "
                   "preguntas. Es algebra de conjuntos, no una intuicion mia. BASE 1 y no 0: con "
                   "cero encabezados el recuento es cero y multiplicar cero por tres sigue siendo "
                   "cero, y ese descuido ya tumbo cuatro relaciones metamorficas en el bloque 3b"},
        {"base": {"variantes": 3}, "parametro": "variantes", "factor": 1.0 / 3.0,
         "esperado": "baja",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: un contador que solo crece "
                   "podria estar creciendo por cualquier motivo. Quitar encabezados tiene que "
                   "ENCOGER el recuento, por la misma inclusion de conjuntos leida al reves"},
    ],
}


# ------------------------------------------------------------------ EL CENSO DE ACTAS
def _numero(nombre):
    """El numero de un acta a partir de su nombre de archivo."""
    hallado = re.search(r"INFORME-(\d+)\.md$", nombre)
    return int(hallado.group(1)) if hallado else None


def actas():
    """Las actas del repositorio, ordenadas por numero. Devuelve [(numero, ruta)]."""
    salida = []
    for nombre in sorted(os.listdir(ACTAS)):
        n = _numero(nombre)
        if n is not None:
            salida.append((n, os.path.join(ACTAS, nombre)))
    return sorted(salida)


def huecos_de_numeracion():
    """LOS NUMEROS QUE NO TIENEN ARCHIVO. No es una mentira —coherencia.py cuenta archivos, no
    numeros— pero un modulo que enumera actas tiene que decirlo en voz alta en vez de tropezar."""
    numeros = [n for n, _ in actas()]
    if not numeros:
        return []
    return [n for n in range(min(numeros), max(numeros) + 1) if n not in numeros]


# ------------------------------------------------------------------ EL EXTRACTOR ESTRICTO
def _cuerpo_de_la_seccion(texto, variantes):
    """El cuerpo de la seccion de Regla 18, o None si el acta no la tiene. REGLA DE FORMATO 1: el
    encabezado es uno de los ENCABEZADOS permitidos, precedido de su numero de seccion."""
    permitidos = "|".join(re.escape(e) for e in ENCABEZADOS[:int(variantes)])
    if not permitidos:
        return None
    hallado = re.search(r"^## *\d+\. *(?:" + permitidos + r")[^\n]*\n(.*?)(?=^## |\Z)",
                        texto, re.M | re.S)
    return hallado.group(1) if hallado else None


def _cita_junta(cuerpo):
    """REGLA DE FORMATO 2: solo cuenta lo que esta DENTRO de la cita, y las lineas de la cita se
    juntan antes de buscar. En el INFORME-53 y el 56 la pregunta parte en dos lineas y el negrita
    no cierra donde abre: un extractor de una sola linea las pierde, y las perdia."""
    lineas = [l[1:].strip() for l in cuerpo.splitlines() if l.startswith(">")]
    return " ".join(lineas)


def extraer(ruta, variantes=len(ENCABEZADOS)):
    """Las preguntas de Regla 18 de UN acta. REGLA DE FORMATO 3: una pregunta es un negrita de la
    cita que contiene un signo de interrogacion. Los otros negritas de la seccion son enfasis —'no
    lo he hecho', 'y las tres son art1'— y contarlos seria inventar preguntas."""
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    cuerpo = _cuerpo_de_la_seccion(texto, variantes)
    if cuerpo is None:
        return []
    return [p.strip() for p in re.findall(r"\*\*(.+?)\*\*", _cita_junta(cuerpo)) if "?" in p]


def tonto(ruta):
    """LA LINEA BASE TONTA: toda linea con un signo de interrogacion, sin mirar nada mas."""
    with open(ruta, encoding="utf-8") as f:
        return [l.strip() for l in f.read().splitlines() if "?" in l]


def censo(variantes=len(ENCABEZADOS)):
    """El censo completo: que acta abre que preguntas, cuales no abren ninguna habiendo debido, y
    que numeros no tienen archivo."""
    por_acta, sin_seccion = {}, []
    for n, ruta in actas():
        preguntas = extraer(ruta, variantes)
        if preguntas:
            por_acta[n] = preguntas
        elif n >= PRIMERA_ACTA_CON_REGLA18:
            sin_seccion.append(n)
    return {"por_acta": por_acta,
            "actas_con_seccion": len(por_acta),
            "preguntas": sum(len(v) for v in por_acta.values()),
            "sin_seccion_debiendo_tenerla": sin_seccion,
            "huecos_de_numeracion": huecos_de_numeracion()}


def muestra_de_lo_que_el_estricto_no_coge():
    """CRITERIO B, y es el que puede fallar en mi contra. De las lineas que el tonto encuentra y el
    estricto no, una muestra fijada con semilla ANTES de mirarlas. Si alguna es una pregunta de
    Regla 18 de verdad, el estricto pierde contenido real y REPRUEBA."""
    perdidas = []
    for n, ruta in actas():
        if n > CORPUS_DEL_TESTIGO:   # ENMIENDA 1: el criterio B tambien se juzga sobre el corpus
            continue                 # del prerregistro, o la muestra cambiaria con cada acta nueva
        cogidas = extraer(ruta)
        for linea in tonto(ruta):
            if not any(p in linea or linea in p for p in cogidas):
                perdidas.append({"acta": n, "linea": linea})
    sorteo = random.Random(SEMILLA_DE_LA_MUESTRA)
    cuantas = min(TAMANO_DE_LA_MUESTRA, len(perdidas))
    return {"cuantas_pierde": len(perdidas),
            "muestra": sorteo.sample(perdidas, cuantas) if cuantas else []}


# ------------------------------------------------------------------ LOS BLOQUES DE LA HOJA DE RUTA
def bloques_de_la_hoja_de_ruta():
    """Los bloques que existen de verdad. Una pregunta 'encolada' a un bloque inventado no esta
    encolada: esta perdida con una etiqueta tranquilizadora."""
    with open(RUTA, encoding="utf-8") as f:
        return set(re.findall(r"^### BLOQUE +([0-9]+[a-z]?)", f.read(), re.M))


# ------------------------------------------------------------------ LOS DETECTORES DEL GUARDIAN
# Cada uno es una funcion PURA de sus argumentos: recibe el estado y devuelve la lista de fallos.
# Asi la Regla 31 puede probarlos POR LOS DOS LADOS sin tocar un archivo del repositorio.
def d_pregunta_sin_estado(extraidas, cola):
    """UNA PREGUNTA QUE EL REPOSITORIO ABRE Y LA COLA NO RECOGE. Es el fallo central: si una
    pregunta puede abrirse y no quedar en ninguna parte, la Regla 18 sigue siendo un ritual."""
    tienen = {c.get("pregunta") for c in cola if c.get("estado") in ESTADOS}
    return sorted(f"la pregunta del INFORME-{n} no esta en la cola con un estado valido: {p[:60]}"
                  for n, ps in extraidas.items() for p in ps if p not in tienen)


def d_contestada_sin_informe(cola, existentes):
    """'CONTESTADA' APUNTANDO A UN INFORME QUE NO EXISTE. Un estado que no se puede comprobar es
    una etiqueta, no un estado."""
    return sorted(f"la pregunta del INFORME-{c.get('abierta_en')} se declara contestada por el "
                  f"INFORME-{c.get('contestada_en')}, que no existe"
                  for c in cola
                  if c.get("estado") == "contestada" and c.get("contestada_en") not in existentes)


def d_contestada_por_un_informe_anterior(cola):
    """'CONTESTADA' POR UN INFORME ANTERIOR AL QUE PREGUNTO. Un acta no puede contestar una
    pregunta que todavia no se habia hecho, y aceptarlo dejaria pasar cualquier numero."""
    return sorted(f"la pregunta del INFORME-{c.get('abierta_en')} se declara contestada por el "
                  f"INFORME-{c.get('contestada_en')}, que es ANTERIOR"
                  for c in cola
                  if c.get("estado") == "contestada"
                  and isinstance(c.get("contestada_en"), int)
                  and isinstance(c.get("abierta_en"), int)
                  and c["contestada_en"] <= c["abierta_en"])


def d_encolada_sin_bloque(cola, bloques):
    """'ENCOLADA' A UN BLOQUE QUE NO ESTA EN LA HOJA DE RUTA."""
    return sorted(f"la pregunta del INFORME-{c.get('abierta_en')} se declara encolada al bloque "
                  f"{c.get('encolada_en')}, que no esta en la HOJA-DE-RUTA-01"
                  for c in cola
                  if c.get("estado") == "encolada" and str(c.get("encolada_en")) not in bloques)


def d_descartada_sin_razon(cola):
    """'DESCARTADA' SIN RAZON ESCRITA. Descartar sin razon es olvidar con permiso."""
    return sorted(f"la pregunta del INFORME-{c.get('abierta_en')} se declara descartada sin razon "
                  f"escrita"
                  for c in cola
                  if c.get("estado") == "descartada" and not str(c.get("porque") or "").strip())


def d_estado_invalido(cola):
    """UN ESTADO QUE NO ES NINGUNO DE LOS TRES, el 'sin clasificar' incluido. Es lo que bloquea
    mientras yo no haya hecho el trabajo de clasificar."""
    return sorted(f"la pregunta del INFORME-{c.get('abierta_en')} tiene estado "
                  f"{c.get('estado')!r}, que no es uno de {ESTADOS}"
                  for c in cola if c.get("estado") not in ESTADOS)


def revisar(verbose=True):
    """EL GUARDIAN. Devuelve la lista de fallos bloqueantes. Vacia = en verde."""
    cuenta = censo()
    cola = json.load(open(COLA, encoding="utf-8"))["preguntas"] if os.path.exists(COLA) else []
    existentes = {n for n, _ in actas()}
    fallos = (d_estado_invalido(cola)
              + d_pregunta_sin_estado(cuenta["por_acta"], cola)
              + d_contestada_sin_informe(cola, existentes)
              + d_contestada_por_un_informe_anterior(cola)
              + d_encolada_sin_bloque(cola, bloques_de_la_hoja_de_ruta())
              + d_descartada_sin_razon(cola))
    if verbose:
        print("=== LA COLA DE PREGUNTAS ABIERTAS (Regla 18, prerregistro-69) ===")
        print(f"  actas con seccion: {cuenta['actas_con_seccion']} · "
              f"preguntas: {cuenta['preguntas']} · en la cola: {len(cola)}")
        reparto = {e: sum(1 for c in cola if c.get("estado") == e) for e in ESTADOS}
        print(f"  contestadas: {reparto['contestada']} · encoladas: {reparto['encolada']} · "
              f"descartadas: {reparto['descartada']}")
        for n in cuenta["sin_seccion_debiendo_tenerla"]:
            print(f"  !!  el INFORME-{n} es posterior al {PRIMERA_ACTA_CON_REGLA18} y NO abre "
                  f"pregunta: la Regla 18 no se aplico")
        for n in cuenta["huecos_de_numeracion"]:
            print(f"  nota: el numero {n} no tiene archivo (hueco de numeracion, no mentira)")
        for f in fallos:
            print(f"  FALLO {f}")
        print("\nPREGUNTAS: " + ("TODO OK — ninguna pregunta abierta esta sin estado"
                                 if not fallos else
                                 f"{len(fallos)} FALLOS BLOQUEANTES"))
    return fallos


def sembrar():
    """Escribe la cola con TODAS las preguntas sin estado. El guardian BLOQUEA sobre ella, y eso es
    exactamente lo que se quiere: me obliga a clasificar a mano en vez de dejar el hueco."""
    cuenta = censo()
    filas = [{"abierta_en": n, "pregunta": p, "estado": None,
              "contestada_en": None, "encolada_en": None, "porque": ""}
             for n in sorted(cuenta["por_acta"]) for p in cuenta["por_acta"][n]]
    with open(COLA, "w", encoding="utf-8") as f:
        json.dump({"de_donde": "codigo/preguntas.py --sembrar (prerregistro-69)",
                   "preguntas": filas}, f, indent=2, ensure_ascii=False)
    return len(filas)


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(variantes=1):
    """La medida que las dos relaciones metamorficas mueven: cuantas preguntas se recuentan cuando
    el extractor solo tiene permitidos los primeros 'variantes' encabezados."""
    return float(censo(int(round(float(variantes))))["preguntas"])


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **el extractor encuentra lo que el testigo dice que hay, y
    NO encuentra nada donde no hay seccion?** Si no reproduce el testigo, no puede opinar; si
    encuentra preguntas en las actas anteriores a la Regla 18, se las esta inventando."""
    fallos = []
    # LO PRIMERO, y lo caza disciplina.py si falta: un juicio que itera sobre una lista vacia
    # APRUEBA SIEMPRE. Si ESTADOS o ENCABEZADOS se quedaran vacios, este modulo no bloquearia nada
    # y lo diria todo en verde.
    if not ESTADOS:
        fallos.append("ESTADOS esta vacio: el guardian no podria reconocer ningun estado valido y "
                      "aprobaria sobre vacio")
    if not ENCABEZADOS:
        fallos.append("ENCABEZADOS esta vacio: el extractor no reconoceria ninguna seccion y el "
                      "censo saldria en cero diciendo que no hay preguntas abiertas")
    if len(ENCABEZADOS) > MAXIMO_DE_REGLAS_DE_FORMATO:
        fallos.append(f"hay {len(ENCABEZADOS)} encabezados y el prerregistro-69 congela un maximo "
                      f"de {MAXIMO_DE_REGLAS_DE_FORMATO}: con mas, lo que hay que arreglar es la "
                      f"plantilla de las actas y no este modulo")
    for i, e in enumerate(ENCABEZADOS):
        con = [n for n, r in actas() if _cuerpo_de_la_seccion(open(r, encoding="utf-8").read(),
                                                              i + 1) is not None]
        sin = [n for n, r in actas() if _cuerpo_de_la_seccion(open(r, encoding="utf-8").read(),
                                                              i) is not None]
        if len(con) <= len(sin) and i > 0:
            fallos.append(f"el encabezado {e!r} no reconoce ni un acta que los anteriores no "
                          f"reconocieran: una regla de formato que no hace nada")
    inventadas = {n: extraer(r) for n, r in actas()
                  if n < PRIMERA_ACTA_CON_REGLA18 and extraer(r)}
    if inventadas:
        fallos.append(f"el extractor encuentra preguntas en actas anteriores al "
                      f"{PRIMERA_ACTA_CON_REGLA18}, que no tienen seccion de Regla 18: "
                      f"{sorted(inventadas)}")
    if _metodo_medir(variantes=len(ENCABEZADOS)) <= _metodo_medir(variantes=1):
        fallos.append("permitir mas encabezados NO aumenta el recuento: cada encabezado solo puede "
                      "AÑADIR secciones reconocidas, asi que el contador esta mal")
    if not d_estado_invalido([{"abierta_en": 50, "estado": None}]):
        fallos.append("el guardian NO bloquea una pregunta sin estado: entonces no guarda nada")
    if d_estado_invalido([{"abierta_en": 50, "estado": "encolada"}]):
        fallos.append("el guardian bloquea un estado VALIDO: bloquearia siempre y seria inutil")
    return {"aprueba": not fallos, "fallos": fallos,
            "nota": "la ficha comprueba la FORMA de la extraccion y que el guardian muerda por los "
                    "dos lados. NO comprueba que mi clasificacion de cada pregunta sea la correcta "
                    "— eso no lo puede comprobar ninguna maquina, y decir que si seria la mentira "
                    "central de este proyecto"}


def regla31(verbose=True):
    """LA REGLA 31 — los cinco casos que el prerregistro-69 congela, cada detector por los DOS
    lados, y el extractor contra el testigo escrito a mano antes de que este archivo existiera."""
    fallos = []

    def caso(nombre, condicion):
        if not condicion:
            fallos.append(nombre)
        if verbose:
            print(f"  {'ok  ' if condicion else 'FALLO'} {nombre}")

    # --- EL TESTIGO, criterio A del prerregistro. SOLO sobre el corpus que existia al firmarlo:
    # ver la ENMIENDA 1 arriba. Las actas posteriores las cubre el guardian, no el testigo.
    medido = {n: len(extraer(r)) for n, r in actas()
              if extraer(r) and n <= CORPUS_DEL_TESTIGO}
    caso("testigo: el extractor reproduce EXACTO el testigo escrito a mano en el prerregistro-69",
         medido == TESTIGO)
    caso("testigo: son 28 actas y 29 preguntas en el corpus del prerregistro",
         len(medido) == 28 and sum(medido.values()) == 29)
    caso("testigo: el censo del GUARDIAN cubre al menos el corpus del testigo y puede pasarlo, "
         "porque las actas nuevas si entran en la cola",
         censo()["actas_con_seccion"] >= len(TESTIGO))
    caso("testigo: NO inventa preguntas en las 49 actas anteriores a la Regla 18",
         all(not extraer(r) for n, r in actas() if n < PRIMERA_ACTA_CON_REGLA18))

    # --- CASO 1 del prerregistro: una pregunta extraida que no esta en la cola
    caso("caso 1: MARCA una pregunta abierta que la cola no recoge",
         len(d_pregunta_sin_estado({50: ["¿y?"]}, [])) == 1)
    caso("caso 1: NO marca una pregunta que la cola si recoge con estado valido",
         d_pregunta_sin_estado({50: ["¿y?"]},
                               [{"pregunta": "¿y?", "estado": "encolada"}]) == [])
    caso("caso 1: SI marca una pregunta que la cola recoge SIN estado valido",
         len(d_pregunta_sin_estado({50: ["¿y?"]},
                                   [{"pregunta": "¿y?", "estado": None}])) == 1)

    # --- CASO 2: contestada por un informe que no existe
    caso("caso 2: MARCA 'contestada' por un informe que no existe",
         len(d_contestada_sin_informe([{"abierta_en": 50, "estado": "contestada",
                                        "contestada_en": 999}], {50, 51})) == 1)
    caso("caso 2: NO marca 'contestada' por un informe que si existe",
         d_contestada_sin_informe([{"abierta_en": 50, "estado": "contestada",
                                    "contestada_en": 51}], {50, 51}) == [])
    caso("caso 2: NO mira el informe de una pregunta que no se declara contestada",
         d_contestada_sin_informe([{"abierta_en": 50, "estado": "encolada",
                                    "contestada_en": 999}], {50}) == [])

    # --- CASO 3: contestada por un informe anterior
    caso("caso 3: MARCA 'contestada' por un informe ANTERIOR al que pregunto",
         len(d_contestada_por_un_informe_anterior(
             [{"abierta_en": 70, "estado": "contestada", "contestada_en": 60}])) == 1)
    caso("caso 3: MARCA 'contestada' por el MISMO informe que pregunto",
         len(d_contestada_por_un_informe_anterior(
             [{"abierta_en": 70, "estado": "contestada", "contestada_en": 70}])) == 1)
    caso("caso 3: NO marca 'contestada' por un informe posterior",
         d_contestada_por_un_informe_anterior(
             [{"abierta_en": 70, "estado": "contestada", "contestada_en": 71}]) == [])

    # --- CASO 4: encolada a un bloque inventado
    caso("caso 4: MARCA 'encolada' a un bloque que no esta en la hoja de ruta",
         len(d_encolada_sin_bloque([{"abierta_en": 50, "estado": "encolada",
                                     "encolada_en": "99"}], {"1", "11"})) == 1)
    caso("caso 4: NO marca 'encolada' a un bloque que si esta",
         d_encolada_sin_bloque([{"abierta_en": 50, "estado": "encolada",
                                 "encolada_en": "11"}], {"1", "11"}) == [])
    caso("caso 4: la hoja de ruta de verdad tiene bloques, asi que el detector no aprueba "
         "sobre un conjunto vacio",
         len(bloques_de_la_hoja_de_ruta()) >= 10)

    # --- CASO 5: descartada sin razon, y la cola bien formada no bloquea
    caso("caso 5: MARCA 'descartada' con razon vacia",
         len(d_descartada_sin_razon([{"abierta_en": 50, "estado": "descartada",
                                      "porque": "   "}])) == 1)
    caso("caso 5: NO marca 'descartada' con razon escrita",
         d_descartada_sin_razon([{"abierta_en": 50, "estado": "descartada",
                                  "porque": "la contesto el INFORME-77 de pasada"}]) == [])
    caso("caso 5: una cola bien formada NO produce ningun fallo",
         (d_estado_invalido([{"abierta_en": 50, "estado": "encolada", "encolada_en": "11"}])
          + d_pregunta_sin_estado({50: ["¿y?"]},
                                  [{"pregunta": "¿y?", "estado": "encolada"}])) == [])

    # --- EL RIVAL TONTO: tiene que encontrar MAS que el estricto, o reconocer la seccion no aporta
    caso("rival: el extractor tonto encuentra mas lineas que preguntas tiene el estricto",
         sum(len(tonto(r)) for n, r in actas() if n <= CORPUS_DEL_TESTIGO)
         > sum(medido.values()))
    caso("rival: la muestra de lo que el estricto NO coge tiene el tamaño congelado",
         len(muestra_de_lo_que_el_estricto_no_coge()["muestra"]) == TAMANO_DE_LA_MUESTRA)

    # --- LA DENUNCIA, criterio E
    cuenta = censo()
    caso("denuncia: el censo señala el INFORME-74, posterior al 50 y sin seccion de Regla 18",
         74 in cuenta["sin_seccion_debiendo_tenerla"])
    caso("denuncia: el censo señala el hueco del numero 68",
         68 in cuenta["huecos_de_numeracion"])

    # --- LA FICHA
    ficha = _metodo_sanidad()
    caso("ficha: la ficha de sanidad aprueba", ficha["aprueba"])

    if verbose:
        print(f"\nREGLA 31 de preguntas: {'APRUEBA' if not fallos else f'{len(fallos)} FALLOS'}")
    return len(fallos)


def medir(salida=None):
    """LOS CINCO CRITERIOS DEL PRERREGISTRO-69, medidos y escritos."""
    cuenta = censo()
    perdidas = muestra_de_lo_que_el_estricto_no_coge()
    # el testigo solo habla del corpus que existia al firmar el prerregistro: ENMIENDA 1
    medido = {n: len(ps) for n, ps in cuenta["por_acta"].items() if n <= CORPUS_DEL_TESTIGO}
    cola = json.load(open(COLA, encoding="utf-8"))["preguntas"] if os.path.exists(COLA) else []
    reparto = {e: sum(1 for c in cola if c.get("estado") == e) for e in ESTADOS}
    fallos_del_guardian = revisar(verbose=False)
    datos = {
        "prerregistro": 69,
        "censo": {k: v for k, v in cuenta.items() if k != "por_acta"},
        "testigo_escrito_a_mano": TESTIGO,
        "medido_por_el_extractor": medido,
        "A_el_testigo_se_reproduce_exacto": medido == TESTIGO,
        "B_cuantas_lineas_pierde_el_estricto_frente_al_tonto": perdidas["cuantas_pierde"],
        "B_muestra_fijada_con_semilla_%d" % SEMILLA_DE_LA_MUESTRA: perdidas["muestra"],
        "C_reparto_de_estados": reparto,
        "C_prediccion_menos_de_%d_contestadas" % MAXIMO_CONTESTADAS_PREDICHO:
            reparto["contestada"] < MAXIMO_CONTESTADAS_PREDICHO,
        "C_la_acusacion_del_director_quedaria_refutada_con_mas_de_%d"
        % MINIMO_QUE_REFUTA_LA_ACUSACION: reparto["contestada"] > MINIMO_QUE_REFUTA_LA_ACUSACION,
        "C_todas_tienen_estado_valido": not d_estado_invalido(cola),
        "D_regla31_aprueba": regla31(verbose=False) == 0,
        "E_denuncia_el_informe_74": 74 in cuenta["sin_seccion_debiendo_tenerla"],
        "E_denuncia_el_hueco_del_68": 68 in cuenta["huecos_de_numeracion"],
        "fallos_del_guardian_ahora": fallos_del_guardian,
        "tonto_lineas_totales_en_el_corpus_del_testigo":
            sum(len(tonto(r)) for n, r in actas() if n <= CORPUS_DEL_TESTIGO),
        "corpus_del_testigo": CORPUS_DEL_TESTIGO,
        "lo_que_no_se_afirma": ("el guardian comprueba la FORMA, no el contenido: 'contestada' "
                                "significa que un informe posterior la toma, NO que la contesto "
                                "bien. Y la clasificacion en los tres estados la hago yo"),
        "nodos_con_experimento_fisico_propio": "0 de 4",
    }
    if salida:
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        with open(salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos


def main():
    ap = argparse.ArgumentParser(description="la cola de preguntas abiertas (prerregistro-69)")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--sembrar", action="store_true")
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.regla31:
        return 1 if regla31() else 0
    if args.sembrar:
        print(f"cola sembrada con {sembrar()} preguntas, TODAS sin estado: el guardian bloquea")
        return 0
    if args.medir:
        datos = medir(args.salida)
        print(json.dumps({k: v for k, v in datos.items() if not k.startswith("B_muestra")},
                         indent=2, ensure_ascii=False))
        return 0
    return 1 if revisar() else 0


if __name__ == "__main__":
    sys.exit(main())
