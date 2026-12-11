# guardianes_de_guardianes.py — ¿QUIÉN VIGILA A LOS VIGILANTES?
#
# PREGUNTA DEL DIRECTOR (8-ago-2026): "la mente está hecha para automejorarse, correcto. ¿Pero qué
# automejora lo que está ATRÁS de la mente? El sistema que controla las reglas y todo, ¿existe igual?"
#
# La respuesta honesta hasta hoy era: NO del todo. Diego se automejora dentro de su corral
# (Reglas 28–30). Los tres guardianes lo vigilan a él. Pero **nadie vigilaba a los guardianes**.
# Un guardián que siempre dice "ok" es indistinguible de un guardián que funciona — hasta el día
# en que hace falta, y ese día ya es tarde. De hecho ya nos pasó dos veces esta semana:
#   · el workflow del latido se fusionó con YAML roto y ningún guardián chistó;
#   · la cadena de verificación enmascaraba los códigos de salida y NADA bloqueó nada en toda una
#     sesión — los guardianes "pasaban" porque nunca se leyó su veredicto.
#
# ESTE ARCHIVO ES ESA CAPA QUE FALTABA. No revisa código: **rompe el proyecto a propósito** y
# comprueba que el guardián correspondiente GRITE. Es la Regla 31 aplicada a la propia gobernanza:
#
#     UNA HERRAMIENTA QUE NO FALLA DONDE NO HAY NADA, NO SIRVE.
#     UN GUARDIÁN QUE NO SE PONE ROJO ANTE UN DAÑO REAL, TAMPOCO.
#
# Cada mutación es un daño que YA cometimos o que podríamos cometer. Si el guardián no lo caza,
# el guardián es decorativo y hay que arreglarlo — no el proyecto.
#
# Uso: python guardianes_de_guardianes.py

import os
import re
import sys
import json
import shutil
import subprocess
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FALLOS = []


def _copia():
    """Copia trabajable del proyecto (sin .git ni datos): mutar la copia, jamás el original."""
    d = tempfile.mkdtemp(prefix="mutante_")
    destino = os.path.join(d, "proyecto")
    shutil.copytree(BASE, destino,
                    ignore=shutil.ignore_patterns(".git", "datos", "__pycache__", "*.pt"))
    return d, destino


def _correr(raiz, guardian):
    r = subprocess.run([sys.executable, os.path.join(raiz, "codigo", guardian)],
                       capture_output=True, text=True, cwd=raiz, timeout=1800)
    return r.returncode


def mutacion(nombre, guardian, danar):
    """Aplica un daño conocido y exige que el guardián se ponga ROJO."""
    tmp, raiz = _copia()
    try:
        if not danar(raiz):
            # 10-ago-2026: SALTADA ERA UN APROBADO DISFRAZADO. Si el daño no se puede aplicar,
            # la meta-auditoria perdio esa cobertura y NADIE se enteraba: el veredicto final
            # seguia diciendo "los 9 daños fueron cazados" contando 8. Un daño que caduca es
            # exactamente el punto ciego que este archivo existe para cazar, aplicado a si mismo.
            print(f"  FALLO {nombre}  ->  el DAÑO ya no se puede aplicar: la prueba caduco")
            FALLOS.append(f"{nombre} (daño caducado, no se pudo aplicar)")
            return
        codigo = _correr(raiz, guardian)
        if codigo != 0:
            print(f"  ok    {nombre}  ->  {guardian} lo cazó")
        else:
            print(f"  FALLO {nombre}  ->  {guardian} dijo OK sobre un proyecto ROTO")
            FALLOS.append(f"{nombre} ({guardian})")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------- los daños, uno por uno ----------------------------

def _editar(raiz, rel, viejo, nuevo):
    p = os.path.join(raiz, rel)
    t = open(p, encoding="utf-8").read()
    if viejo not in t:
        return False
    open(p, "w", encoding="utf-8").write(t.replace(viejo, nuevo, 1))
    return True


def borra_una_regla(raiz):
    """Daño: desaparece una regla del medio. Las reglas dejarían de ser consecutivas."""
    p = os.path.join(raiz, "CIMIENTOS.md")
    t = open(p, encoding="utf-8").read()
    m = re.search(r"### Regla 21 —.*?(?=### Regla 22 —)", t, re.S)
    if not m:
        return False
    open(p, "w", encoding="utf-8").write(t.replace(m.group(0), "", 1))
    return True


def boleta_miente(raiz):
    """Daño: la boleta proclama más nodos vivos de los que hay en disco."""
    p = os.path.join(raiz, "registros", "BOLETA.json")
    d = json.load(open(p, encoding="utf-8"))
    d["nodos_vivos_E2"] = d.get("nodos_vivos_E2", 0) + 7
    json.dump(d, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return True


def workflow_roto(raiz):
    """Daño REAL que ya cometimos: un ':' sin comillas dentro del nombre de un paso rompe el YAML
    y GitHub rechaza el workflow en silencio — el corazón del proyecto no latiría."""
    import glob
    for f in glob.glob(os.path.join(raiz, ".github", "workflows", "*.yml")):
        t = open(f, encoding="utf-8").read()
        m = re.search(r"( +- name: )([^\n\"']+)\n", t)
        if m:
            open(f, "w", encoding="utf-8").write(
                t.replace(m.group(0), f"{m.group(1)}{m.group(2)}: roto\n", 1))
            return True
    return False


def cola_inejecutable(raiz):
    """Daño REAL que ya cometimos: un item pendiente que el latido no puede ejecutar jamás —
    parece pendiente y nadie lo corre nunca."""
    p = os.path.join(raiz, "registros", "COLA-ESTUDIOS.json")
    d = json.load(open(p, encoding="utf-8"))
    d["items"].append({"id": "mutante-inejecutable", "estado": "pendiente",
                       "tipo": "tipo-que-nadie-toma", "datos": "A + B + C",
                       "salida": "x", "args": ""})
    json.dump(d, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return True


def readme_desfasado(raiz):
    """Daño: el README proclama un número de reglas distinto del que CIMIENTOS contiene.

    10-ago-2026 — POR QUE ESTE DAÑO SE LEE SOLO Y YA NO SE ESCRIBE A MANO: durante semanas el daño
    buscaba la cadena literal "32 reglas". Cuando las reglas pasaron de 32 a 34 el texto dejo de
    existir, el daño dejo de aplicarse, y la meta-auditoria lo reporto como SALTADA — es decir,
    perdio una cobertura sin ponerse roja. Un daño escrito a mano CADUCA. Ahora se lee el numero
    que el README proclame hoy, sea cual sea, y se le resta uno."""
    ruta = os.path.join(raiz, "README.md")
    if not os.path.exists(ruta):
        return False
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    m = re.search(r"(\d+)\s+reglas", texto)
    if not m:
        return False
    viejo = m.group(0)
    nuevo = f"{int(m.group(1)) - 1} reglas"
    return _editar(raiz, "README.md", viejo, nuevo)


def suavizar_el_objetivo(raiz):
    """Daño CIENTÍFICO: suavizar también el objetivo Y hace descubrible al propio filtro. Es el
    error más sutil que cometimos (INFORME-11) y está congelado en el banco."""
    return _editar(raiz, "codigo/descubrir.py",
                   "        crudas = [s[off:off + len(entradas[0])] for s in señales]",
                   "        crudas = [e for e in entradas]")


def base_trivial_debil(raiz):
    """Daño CIENTÍFICO: quitarle a la línea base uno de sus dos predictores la vuelve más fácil
    de vencer — todos los veredictos se inflan."""
    return _editar(raiz, "codigo/descubrir.py",
                   "    return min(mse_vel, mse_media)", "    return mse_vel * 3.0")


def nulo_que_no_destruye(raiz):
    """Daño CIENTÍFICO: un 'nulo' que devuelve el mundo intacto. Todo pasaría la Regla 11."""
    return _editar(raiz, "codigo/descubrir.py",
                   "    if nulo == \"barajado\":\n        perm = rng.permutation(len(señales[0]))\n"
                   "        señales = [s[perm] for s in señales]",
                   "    if nulo == \"barajado\":\n        señales = [s for s in señales]")


def contingencia_sin_nulo(raiz):
    """Daño CIENTÍFICO nuevo: que el detector de contingencia declare cuerpo sin superar su nulo.
    Volvería a inventar un 'yo' donde los motores están desconectados."""
    return _editar(raiz, "codigo/contingencia.py",
                   '"es_mia": bool(real[d] > techo[d] and real[d] > fraccion),',
                   '"es_mia": bool(real[d] >= 0.0),')


# ---- LOS TRES GUARDIANES NACIDOS EL 11-ago-2026, con su prueba de daño ----------------------
# Los escribi diciendo que "un guardian sin prueba de daño es decoracion", y durante unas horas
# fueron exactamente eso. Estos cuatro daños cierran el hueco.

def contrato_sin_rango(raiz):
    """Daño: un ESTIMADOR deja de declarar el rango de lo que publica. Es el descuido que hizo que
    G8 se creyera una epistemica inflada de G14 (INFORME-52)."""
    return _editar(raiz, "codigo/incertidumbre.py",
                   '"curable": {"rango": [0.0, 1.0], "unidades": "fraccion adimensional"',
                   '"curable": {"unidades": "fraccion adimensional"')


def consumidor_que_no_comprueba(raiz):
    """Daño REAL que ya cometimos: el consumidor declara el rango y NO lo verifica en codigo.
    Declarar un rango y no mirarlo es exactamente lo que hizo G8 con G14 durante meses."""
    p = os.path.join(raiz, "codigo", "atencion.py")
    t = open(p, encoding="utf-8").read()
    if "raise ValueError" not in t:
        return False
    # se quitan los dos `raise` del contrato: el rango queda declarado y sin comprobar
    t = re.sub(r'\n\s+raise ValueError\(f"CONTRATO ROTO.*?\)\n', "\n", t, flags=re.S)
    open(p, "w", encoding="utf-8").write(t)
    return "raise ValueError" not in t


def etiqueta_humana_en_la_observacion(raiz):
    """Daño: se le cuela a Diego una palabra humana de fisica en lo que observa. Es la fuga de la
    Regla 27 mas dificil de ver, porque parece una comodidad: ponerle nombre a una columna."""
    return _editar(raiz, "codigo/mundo.py",
                   'PROHIBIDAS = ("masa", "kg"',
                   'PROHIBIDAS = ("kg"')


def recompensa_con_criterio_nuestro(raiz):
    """Daño: la señal que Diego recibe pasa a depender de un criterio NUESTRO. Es la herencia por
    la puerta de atras: no le decimos F=ma, le premiamos por parecerse a F=ma."""
    return _editar(raiz, "codigo/mundo.py",
                   'if str(t) != "error_de_prediccion_propio":',
                   'if False:')


def catalogo_de_errores_vaciado(raiz):
    """Daño: alguien VACIA el catalogo de errores de metodo. Si el guardian que me corrige a mi se
    puede desactivar borrando una lista, no es un guardian: es un adorno con buena prosa.

    MI PRIMERA VERSION DE ESTE DAÑO ESTABA MAL Y LA META-AUDITORIA LA CAZO: cambiaba el CHEQUEO
    (`len(ERRORES) > 0` por `True`) en vez de crear el ESTADO MALO. Desactivar el detector y
    provocar lo que el detector busca son cosas distintas, y solo la segunda prueba que el detector
    sirve. Ahora se vacia la lista de verdad."""
    return _editar(raiz, "codigo/disciplina.py",
                   "def _por_id(i):",
                   "ERRORES = []\n\n\ndef _por_id(i):")


def lectura_previa_no_caduca(raiz):
    """Daño REAL que este mismo dia estuve a punto de dejar pasar: que la constancia de haber leido
    el catalogo NO caduque al añadir un error nuevo. Un catalogo que crece y nadie relee es una
    lista de museo."""
    return _editar(raiz, "codigo/disciplina.py",
                   'if d.get("huella_del_catalogo") != _huella_del_catalogo():',
                   'if False:')


def sello_muerto_en_modulo_en_uso(raiz):
    """Daño REAL, cometido y no detectado durante dos dias: se ENMIENDA un modulo ya sellado y no
    se vuelve a pasar la puerta. El sello queda muerto y el modulo sigue en uso.

    Aqui NO se toca ningun chequeo: se crea el ESTADO MALO editando `poder.py` —sellado y
    importado por `lazo_atencion`— igual que la Enmienda 3 edito `incertidumbre.py`. Si nadie
    grita, un modulo en uso puede divergir de lo que la puerta aprobo sin que se entere nadie."""
    return _editar(raiz, "codigo/poder.py",
                   "# poder.py — GEN G13",
                   "# UNA LINEA QUE NADIE APROBO\n# poder.py — GEN G13")


def datos_publicados_pisados(raiz):
    """Daño REAL, cometido el 17-ago-2026: correr un modulo de estudio a secas y dejar que su
    --salida por defecto reescriba los datos que un acta ya publicó. El acta sigue diciendo una
    cifra y su propio archivo de datos dice otra.

    Aqui no se toca ningun chequeo: se reescribe el DATO, que es lo que pasa de verdad."""
    return _editar(raiz, "resultados/p54-anatomia/medida.json",
                   "HAY 4 ORGANO(S) DESCONECTADO(S)", "HAY 99 ORGANO(S) DESCONECTADO(S)")


def cifra_con_el_exponente_equivocado(raiz):
    """Daño REAL en potencia, encontrado el 10-dic-2026 escribiendo el INFORME-78: `actas.py`
    capturaba `\\d+\\.\\d+` y dejaba el exponente fuera, asi que de «4.4e10» comparaba el 4.4. El
    riesgo no era bloquear de mas, era APROBAR DE MENOS: una mantisa que apareciera en los datos
    por casualidad validaba una cifra con el exponente equivocado.

    Se crea el ESTADO MALO —una tabla de acta que cita una cifra con un exponente que sus datos no
    respaldan, pero cuya mantisa SI esta en los datos— y no se toca ningun chequeo. Si el auditor
    aprueba esto, no esta leyendo exponentes."""
    ruta = os.path.join(raiz, "resultados", "INFORME-78.md")
    if not os.path.exists(ruta):
        return False
    texto = open(ruta, encoding="utf-8").read()
    viejo = "| `caida` | 237629009705520.4 | 0.4918099348709104 | sí |"
    if viejo not in texto:
        return False
    # misma mantisa que la razon buena, exponente inventado: 4.918e+30 no esta en los datos
    nuevo = "| `caida` | 237629009705520.4 | 4.918099348709104e+30 | sí |"
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto.replace(viejo, nuevo))
    return True


def detector_de_control_sin_dientes(raiz):
    """Daño REAL: el de la CORRECCION-04. El control 'otra trayectoria' de panel.py sortea
    frecuencias en [0.7, 1.4] y la escena se mueve a 0.9, DENTRO del rango, asi que el control
    puede salir casi igual a la verdad.

    EL ESTADO MALO QUE SE CREA ES EL DETECTOR APAGADO, no el defecto: `panel.py` esta sellado y
    tocarlo mataria su sello, asi que lo que se daña es el DETECTOR —se le hace devolver siempre
    lista vacia— y se exige que la Regla 31 de disciplina lo note. Es la unica forma de probar este
    detector sin romper un modulo sellado, y se dice en voz alta porque es distinto de los otros
    daños: aqui el estado malo es 'el guardian no muerde', que es justo lo que la meta-auditoria
    existe para cazar."""
    ruta = os.path.join(raiz, "codigo", "disciplina.py")
    if not os.path.exists(ruta):
        return False
    texto = open(ruta, encoding="utf-8").read()
    viejo = "    bajo, alto = float(min(rango)), float(max(rango))"
    if viejo not in texto:
        return False
    nuevo = "    return []\n    bajo, alto = float(min(rango)), float(max(rango))"
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto.replace(viejo, nuevo, 1))
    return True


def detector_de_varianza_sin_dientes(raiz):
    """Daño REAL, y es el que ABANDONO el prerregistro-73 (INFORME-84): un objetivo de regresion sin
    variacion. Alli el invariante quedo constante con desviacion 1.603e-11 y el R2 de la sonda salio
    NEGATIVO en los doce modelos, y ninguna ficha lo cazaba.

    Se crea el ESTADO MALO —se sube el suelo de variacion de `disciplina.py` a 0.0, que es como
    apagar el detector sin borrarlo— y no se toca ningun chequeo. La Regla 31 de disciplina exige
    que marque un objetivo CONSTANTE; con el suelo en cero no lo marca. Si disciplina aprueba esto,
    su detector de varianza es decorativo."""
    ruta = os.path.join(raiz, "codigo", "disciplina.py")
    if not os.path.exists(ruta):
        return False
    texto = open(ruta, encoding="utf-8").read()
    viejo = "SUELO_DE_VARIACION = 1e-6"
    if viejo not in texto:
        return False
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto.replace(viejo, "SUELO_DE_VARIACION = 0.0"))
    return True


def pregunta_abierta_que_nadie_recoge(raiz):
    """Daño REAL, y era el estado NORMAL del proyecto hasta el INFORME-80: un acta abre una pregunta
    de Regla 18 y nadie la recoge nunca. Veintisiete de veintinueve llevaban meses asi.

    Se crea el ESTADO MALO —se le quita el estado a una fila de la cola, que es exactamente lo que
    pasaba cuando la cola no existia— y no se toca ningun chequeo. Si `preguntas.py` aprueba esto,
    la Regla 18 sigue siendo un ritual de cierre y no un proceso."""
    ruta = os.path.join(raiz, "registros", "COLA-DE-PREGUNTAS.json")
    if not os.path.exists(ruta):
        return False
    datos = json.load(open(ruta, encoding="utf-8"))
    filas = datos.get("preguntas") or []
    if not filas:
        return False
    filas[0]["estado"] = None
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)
    return True


def pregunta_contestada_por_un_informe_inventado(raiz):
    """El otro lado del mismo guardian: declarar una pregunta CONTESTADA por un informe que no
    existe. Es la forma comoda de vaciar la cola sin hacer el trabajo — poner 'contestada' y seguir.

    Se crea el ESTADO MALO —una fila que apunta a un informe inexistente— y no se toca ningun
    chequeo. Si `preguntas.py` aprueba esto, el estado 'contestada' no significa nada."""
    ruta = os.path.join(raiz, "registros", "COLA-DE-PREGUNTAS.json")
    if not os.path.exists(ruta):
        return False
    datos = json.load(open(ruta, encoding="utf-8"))
    filas = datos.get("preguntas") or []
    if not filas:
        return False
    filas[-1]["estado"] = "contestada"
    filas[-1]["contestada_en"] = 999
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)
    return True


def criterio_que_pasa_el_azar(raiz):
    """Daño REAL, cometido en el prerregistro-60: congelar un criterio de 'k de n' que el azar pasa
    casi una de cada cinco veces. Alli el NULO gano 4 de 5 y anulo el estudio entero.

    Se crea el ESTADO MALO —un prerregistro nuevo con el criterio flojo— y no se toca ningun
    chequeo."""
    ruta = os.path.join(raiz, "registros", "prerregistro-99.md")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("# Prerregistro 99 — de mentira, para la meta-auditoria\n\n"
                "El criterio pide que la politica gane en 4 de 5 semillas.\n")
    return True


def censo_que_solo_mira_importaciones(raiz):
    """Daño REAL, publicado en CORRECCION-02: un censo declara huerfano a un modulo que el latido
    EJECUTA despues de cada estudio. Se crea el ESTADO MALO en el dato publicado, no en el chequeo."""
    ruta = os.path.join(raiz, "resultados", "p63-anatomia2", "medida.json")
    if not os.path.exists(ruta):
        return False
    d = json.load(open(ruta, encoding="utf-8"))
    if "interocepcion" in d.get("huerfanos", []):
        return False
    d["huerfanos"] = sorted(d.get("huerfanos", []) + ["interocepcion"])
    json.dump(d, open(ruta, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return True


MUTACIONES = [
    ("desaparece una regla del medio",            "coherencia.py",      borra_una_regla),
    ("la boleta proclama nodos que no existen",   "coherencia.py",      boleta_miente),
    ("el workflow del latido con YAML roto",      "coherencia.py",      workflow_roto),
    ("un item de cola imposible de ejecutar",     "coherencia.py",      cola_inejecutable),
    ("el README proclama otras reglas",           "coherencia.py",      readme_desfasado),
    ("se suaviza tambien el objetivo",            "pruebas.py",         suavizar_el_objetivo),
    ("la linea base se vuelve facil de vencer",   "pruebas.py",         base_trivial_debil),
    ("el nulo por barajado no destruye nada",     "pruebas.py",         nulo_que_no_destruye),
    ("la contingencia declara cuerpo sin nulo",   "pruebas.py",         contingencia_sin_nulo),
    ("un estimador publica sin declarar rango",   "contratos.py",       contrato_sin_rango),
    ("el consumidor declara el rango y no lo mira", "contratos.py",     consumidor_que_no_comprueba),
    ("una etiqueta humana se cuela en lo que Diego observa", "mundo.py", etiqueta_humana_en_la_observacion),
    ("la recompensa pasa a depender de un criterio NUESTRO", "mundo.py", recompensa_con_criterio_nuestro),
    ("se vacia el catalogo de errores de metodo", "disciplina.py", catalogo_de_errores_vaciado),
    ("la lectura previa deja de caducar al crecer el catalogo", "disciplina.py", lectura_previa_no_caduca),
    ("se enmienda un modulo sellado y en uso sin volver a pasar la puerta", "disciplina.py",
     sello_muerto_en_modulo_en_uso),
    ("se pisan los datos que un acta ya publico", "actas.py", datos_publicados_pisados),
    ("un acta cita una cifra con el exponente equivocado", "actas.py",
     cifra_con_el_exponente_equivocado),
    ("se congela un criterio de conteo que el azar pasa", "disciplina.py", criterio_que_pasa_el_azar),
    ("un censo llama huerfano a un modulo que el latido ejecuta", "disciplina.py",
     censo_que_solo_mira_importaciones),
    ("un acta abre una pregunta y nadie la recoge", "preguntas.py",
     pregunta_abierta_que_nadie_recoge),
    ("una pregunta se declara contestada por un informe inventado", "preguntas.py",
     pregunta_contestada_por_un_informe_inventado),
    ("el detector de varianza se queda sin dientes", "disciplina.py",
     detector_de_varianza_sin_dientes),
    ("el detector de controles que predicen la verdad se queda sin dientes", "disciplina.py",
     detector_de_control_sin_dientes),
]


if __name__ == "__main__":
    print("=== LOS GUARDIANES DE LOS GUARDIANES ===")
    print("Se rompe el proyecto A PROPÓSITO, una vez por daño, y se exige que el guardián grite.")
    print("Un guardián que dice OK sobre un proyecto roto es decoración, no gobernanza.\n")
    for nombre, guardian, danar in MUTACIONES:
        mutacion(nombre, guardian, danar)
    print()
    if FALLOS:
        print(f"META-AUDITORÍA: {len(FALLOS)} GUARDIANES CIEGOS -> arreglarlos antes que nada:")
        for f in FALLOS:
            print(f"   · {f}")
        sys.exit(1)
    print(f"META-AUDITORÍA: los {len(MUTACIONES)} daños fueron cazados. "
          "Los guardianes no son decoración.")
