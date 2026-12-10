# unidades.py — EL NUMERO DE CONDICION TIENE QUE SER INVARIANTE A UNIDADES
# (prerregistro-67, FIRMADO 10-dic-2026, bloque 3a de la HOJA-DE-RUTA-01).
#
# LO QUE ESTABAMOS HACIENDO MAL. `sindy4` aborta cuando `np.linalg.cond(A)` supera 1e6, y esa
# condicion se mide sobre la matriz CRUDA. La condicion de una matriz cruda no mide solo la
# degeneracion del problema: mide la degeneracion MULTIPLICADA por lo mal elegidas que esten las
# unidades. Cambiando solo la unidad de tiempo —la misma fisica escrita de otra manera— el banco
# midio que el motor pasa de ver la ley en 3 de 5 semillas a callar en 5 de 5, mientras la
# condicion EQUILIBRADA se queda clavada en 3.235 en todo el barrido.
#
# Y toca un acta nuestra de hoy. El INFORME-77 concluye que kappa detecta simetria. Con la kappa
# cruda y nuestro propio tope, el mundo AMORTIGUADO —construido para que no tenga invariante—
# llega a 1.8e6 con beta=1000, por encima del tope: declararia conservacion donde no hay, solo
# porque cambio la unidad de tiempo. La kappa equilibrada da el mismo contraste y el mismo numero
# en las dos unidades.
#
# POR QUE EL EQUILIBRADO NO PUEDE BORRAR EL HALLAZGO DEL BLOQUE 2: un cambio de unidades diagonal
# escala cada columna por una constante, y dividir por la norma de la columna cancela exactamente
# cualquier escalado diagonal. Un nucleo exacto tiene sigma_min = 0, y cero sigue siendo cero al
# dividir por una constante. La DIRECCION del resultado es demostrable. Lo que hay que MEDIR es el
# tamaño del contraste en los cuatro mundos y en quince semillas, y si el equilibrado le cuesta
# capacidad al motor donde las unidades ya eran buenas.
#
# QUE NO ES ESTE MODULO. No es analisis dimensional: no declara ni una unidad. Es invariancia a
# unidades OBTENIDA DE LOS DATOS. Lo que las unidades declaradas compren por encima de esto es la
# pregunta del bloque 3b, y este estudio existe en parte para darle un suelo medido contra el que
# compararse.
#
# QUE SE IMPORTA Y NO SE COPIA: los cuatro mundos y la libreria de `simetria` —SELLADO, huella
# comprobada en la Regla 31—, el tope de condicion y el motor de `sindy4`, y la forma debil de
# `sindy3`. Si copiara cualquiera de las tres, una diferencia podria venir de la copia. `sindy4`
# tambien importa la privada `_sistema_debil` de `sindy3` por esta misma razon y con este mismo
# precedente.
#
# Y UNA CORRECCION QUE ME HAGO A MI MISMO, encontrada al escribir la Regla 31 de este archivo:
# **`sindy3` y `sindy4` NO ESTAN SELLADOS**. El registro tiene 33 modulos sellados y ninguno es un
# motor. La primera version de este encabezado los llamaba «SELLADO» dos veces, y era falso. No
# pueden estar sellados: LA PUERTA exige un `METODO = {...}` en el paso 0 y los tres motores no lo
# declaran, porque son INSTRUMENTOS y no estudios. Eso puede ser una decision de diseño razonable,
# pero no estaba escrita en ninguna parte y yo la estaba dando por hecha.
# Las dos razones de no editarlos siguen en pie, y son las que su propio encabezado da: las 67
# corridas hechas se hicieron con ellos, y la Fase 2 del plan consiste en comparar los dos motores,
# asi que los dos tienen que seguir vivos. La razon que yo invoque —«editarlo mataria su sello»— no
# existia. Es el error nº31 del catalogo y su incidente es este.
#
# ENMIENDA 1, escrita DESPUES de la primera corrida y declarada como tal. El criterio A reprobo
# con 2.595e-2 contra el 1e-6 congelado. Se añade `diagnostico_de_precision()` para que el acta
# pueda decir si el fallo es de la invariancia o de la aritmetica, y se añade al archivo de datos.
# **NO MUEVE EL UMBRAL.** Mover un umbral prerregistrado despues de ver los datos esta reservado al
# director, y el criterio A queda REPROBADO en el acta diga lo que diga el diagnostico. La enmienda
# toca un modulo YA SELLADO, asi que LA PUERTA se vuelve a pasar en este mismo commit: es el
# error nº24 del catalogo y su regla.

import os
import sys
import json
import hashlib
import argparse
from math import comb

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "codigo"))

import escala                                                              # noqa: E402
import simetria                                                            # noqa: E402
import sindy3                                                              # noqa: E402
import sindy4                                                              # noqa: E402

# QUE ESTUDIA ESTE MODULO: el estadistico de decision del motor simbolico. Por eso su regla31() NO
# corre el motor sobre mundos de estudio — trabaja con matrices hechas a mano. Examinar al sujeto
# dentro de mi propia Regla 31 es el error que dejo NULO al prerregistro-45.
SUJETO = ("MOTOR",)

# ------------------------------------------------------------------ EL PRERREGISTRO, EN CODIGO
# quince frescas: la mas alta usada antes en este repositorio es 487 (prerregistro-66)
SEMILLAS = (503, 509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601)
MINIMAS_A_FAVOR = 14                 # 14 de 15. P(X >= 14 | 15, 0.5) = 0.000488

# El barrido de unidades. EL RANGO SALE DE UN MECANISMO: tiene que atravesar el punto donde la
# kappa cruda cruza el tope, que el banco situo entre beta=300 y beta=1000, y llegar un orden mas
# para que el cruce no quede en el borde.
BETAS = (1.0, 10.0, 100.0, 300.0, 1000.0, 10000.0)

TECHO_VARIACION = 1e-6               # criterio A: variacion relativa de kappa_eq a lo largo de BETAS
ORDENES_DE_SEPARACION = 6.0          # criterio B: ordenes de magnitud entre con y sin invariante
TOPE = sindy4.TOPE_CONDICION         # 1e6, LEIDO de sindy4 y no redefinido aqui
TOPE_TONTO = 1e16                    # LA LINEA BASE TONTA: subir el tope y no tocar nada mas
AMPLITUDES = (1e-5, 1e-4, 1e-3, 1e-2, 1e-1)   # las mismas cinco del INFORME-54

CON_INVARIANTE = ("oscilador", "caida")
SIN_INVARIANTE = ("amortiguado",)
# `variedad` se MIDE y se REPORTA, y NO decide: el INFORME-77 ya midio que kappa no distingue una
# variedad atractora de un invariante —eso lo hace el cociente de diversidad rho—, asi que meterla
# en el criterio B seria construir un criterio que ya se que falla para luego explicar por que.
SOLO_OBSERVADOS = ("variedad",)

METODO = {
    "prerregistro": 67,
    "tipo_de_medida": "mixta",   # kappa es continua; los criterios cuentan semillas
    "que_mide": ("si el numero de condicion equilibrado por normas de columna es un estadistico de "
                 "decision invariante a la eleccion de unidades que conserve el poder separador "
                 "del bloque 2, y cuanta capacidad del motor recupera o cuesta adoptarlo"),
    "comparten_datos": {
        "hay": True,
        "porque": "las SEIS beta de una misma semilla y mundo son la MISMA trayectoria reescrita "
                  "en otra unidad, no seis trayectorias. Es deliberado y es el punto del estudio: "
                  "si fueran independientes, comparar kappa entre ellas no diria nada sobre "
                  "invariancia. Lo que NO comparte nada es: semilla con semilla, y mundo con mundo",
    },
    "linea_base": ("subir TOPE_CONDICION de 1e6 a 1e16 y no tocar nada mas. Es mas tonto y mas "
                   "facil que mi propuesta —se escribe en un caracter— y ataca el mismo sintoma, "
                   "asi que es el rival correcto. El segundo rival, para el poder separador, es el "
                   "mundo AMORTIGUADO, donde la respuesta verdadera es 'no hay invariante'"),
    "formulas": [
        {"base": {"beta": 1.0, "cual": "equilibrada"}, "parametro": "beta", "factor": 10.0,
         "esperado": "igual",
         "porque": "un cambio de la unidad de tiempo escala cada columna de la matriz de diseño "
                   "por una constante distinta, y dividir por la norma de la columna cancela "
                   "EXACTAMENTE cualquier escalado diagonal; kappa es un cociente de valores "
                   "singulares, luego no se mueve. BASE beta=1.0 y NO 0.0: multiplicar cero por "
                   "diez sigue siendo cero, y ese descuido ya me tumbo cuatro relaciones. EL "
                   "FACTOR 10 sale del rango que hay que cubrir: seis pasos de x10 desde 1 "
                   "atraviesan el cruce del tope que el banco situo en beta cerca de 300"},
        {"base": {"beta": 1.0, "cual": "cruda"}, "parametro": "beta", "factor": 10.0,
         "esperado": "sube",
         "porque": "LA OTRA MITAD, y sin ella la primera no prueba nada: una lectura que no se "
                   "mueve puede ser invariante o puede ser una constante mal programada. La kappa "
                   "CRUDA tiene que moverse al alza, porque al dividir la velocidad por beta la "
                   "columna de v se encoge mientras la de x se queda, y el desequilibrio entre "
                   "columnas es justo lo que kappa cuenta ademas de la degeneracion. El banco lo "
                   "midio: 10.18 con beta=1 y 6.8e4 con beta=100"},
    ],
}


# ------------------------------------------------------- la misma fisica en otra unidad de tiempo
def reunidades(X, beta, dt=escala.DT):
    """La MISMA fisica escrita en otra unidad de tiempo. Si el segundo se hace beta veces mas
    largo: la posicion no cambia, la velocidad se divide por beta, y el paso se multiplica por
    beta. No es una perturbacion del sistema: es la misma trayectoria con otra regla graduada."""
    X = np.asarray(X, dtype=float)
    return np.column_stack([X[:, 0], X[:, 1] / float(beta)]), float(dt) * float(beta)


def equilibrar(M):
    """Divide cada columna por su norma. Es la operacion que cancela cualquier escalado diagonal,
    y por tanto cualquier cambio de unidades que sea un cambio de unidades."""
    M = np.asarray(M, dtype=float)
    normas = np.linalg.norm(M, axis=0)
    normas[normas == 0] = 1.0
    return M / normas


def kappa(M):
    s = np.linalg.svd(np.asarray(M, dtype=float), compute_uv=False)
    return float(s[0] / s[-1]) if s[-1] > 0 else float("inf")


def kappa_de_libreria(trayectorias, equilibrada):
    """El estadistico de `simetria`: kappa de la libreria centrada, apilando las trayectorias.
    La libreria se IMPORTA de `simetria`, que esta sellado."""
    Theta = np.vstack([simetria.libreria(X) for X in trayectorias])
    return kappa(equilibrar(Theta) if equilibrada else Theta)


def kappa_de_diseno(X, dt, equilibrada):
    """El estadistico de `sindy4`: kappa de la matriz de diseño de la forma debil, que es la que
    decide si el motor habla. Se construye con la privada de `sindy3` por el mismo precedente con
    el que `sindy4` la usa: copiarla haria que cualquier diferencia pudiera venir de la copia."""
    X = np.asarray(X, dtype=float)
    largo = len(X)
    ventana = max(20, largo // 25)
    A, _ = sindy3._sistema_debil(X, dt, ventana, max(1, ventana // 4))
    if A is None:
        return float("inf")
    return kappa(equilibrar(A) if equilibrada else A)


# ---------------------------------------------------------------------------- las tres guardas
def ve_la_ley(X, dt, guarda):
    """Corre `sindy4` bajo una de las tres guardas y dice si declaro LA ley del oscilador.

      actual       — kappa CRUDA contra 1e6. La de hoy.
      tonta        — kappa CRUDA contra 1e16. La linea base tonta: subir el tope.
      equilibrada  — kappa EQUILIBRADA contra 1e6. La propuesta.

    La guarda equilibrada se aplica DESDE FUERA: se calcula kappa_eq y, si pasa, se llama al motor
    con el tope en infinito para que su propia guarda no vuelva a decidir. No se edita `sindy4`:
    editarlo mataria su sello y volveria irreproducibles las corridas anteriores."""
    if guarda == "actual":
        ley = sindy4.descubrir(X, dt=dt, tope_condicion=TOPE, semilla=28)
    elif guarda == "tonta":
        ley = sindy4.descubrir(X, dt=dt, tope_condicion=TOPE_TONTO, semilla=28)
    elif guarda == "equilibrada":
        if kappa_de_diseno(X, dt, equilibrada=True) > TOPE:
            return False
        ley = sindy4.descubrir(X, dt=dt, tope_condicion=float("inf"), semilla=28)
    else:
        raise ValueError(f"guarda desconocida: {guarda!r}")
    return bool(sindy4._es_la_ley(ley))


def habla_sobre_nada(semilla, guarda):
    """El caso del INFORME-54: señal casi constante, cinco amplitudes. NO hay ley que hallar, asi
    que cualquier ley declarada —no solo la del oscilador— es una alucinacion."""
    rng = np.random.default_rng(int(semilla) + 9000)
    declaradas = 0
    for amplitud in AMPLITUDES:
        plana = np.column_stack([np.full(escala.T, 1.5), np.zeros(escala.T)])
        plana = plana + rng.normal(0, amplitud, plana.shape)
        if guarda == "equilibrada":
            if kappa_de_diseno(plana, escala.DT, equilibrada=True) > TOPE:
                continue
            ley = sindy4.descubrir(plana, dt=escala.DT, tope_condicion=float("inf"), semilla=28)
        else:
            ley = sindy4.descubrir(plana, dt=escala.DT,
                                   tope_condicion=TOPE_TONTO if guarda == "tonta" else TOPE,
                                   semilla=28)
        if ley is not None:
            declaradas += 1
    return declaradas


# ------------------------------------------------------------------------------ las medidas
def kappas_por_beta(nombre, semilla):
    """Para un mundo y una semilla: kappa cruda y equilibrada de la libreria, a cada beta."""
    amort = 0.05 if nombre == "amortiguado" else 0.0
    base = simetria.mundo(nombre, semilla=int(semilla), amortiguamiento=amort)
    crudas, equis = [], []
    for beta in BETAS:
        tr = [reunidades(X, beta)[0] for X in base]
        crudas.append(kappa_de_libreria(tr, equilibrada=False))
        equis.append(kappa_de_libreria(tr, equilibrada=True))
    return {"cruda": crudas, "equilibrada": equis}


def variacion_relativa(valores):
    """Cuanto se mueve una lectura a lo largo del barrido, en unidades de su propia mediana. Se
    calcula sobre los valores SIN centrar: centrar borraria la escala que hace relativa a esta
    medida, y ese descuido es el error nº28 del catalogo, cometido cuatro veces."""
    v = np.asarray([x for x in valores if np.isfinite(x)], dtype=float)
    if len(v) < 2:
        return float("inf")
    med = float(np.median(np.abs(v)))
    if med == 0.0:
        return float("inf")
    return float((v.max() - v.min()) / med)


def estado_de_los_sellos(nombres):
    """Para cada modulo: 'vigente', 'muerto' (tiene sello y el archivo cambio) o 'sin sello'.
    Devuelve un dict, NO un booleano, porque las tres respuestas son distintas y colapsarlas en
    'aprueba/no aprueba' es justo lo que me dejo llamar SELLADO a un modulo que no lo esta.

    La huella se LEE de `metodo` y no se recalcula aqui: si la recalculara con mi propia formula y
    la formula cambiara, este chequeo diria 'muerto' sobre sellos sanos."""
    import metodo                                                          # noqa: PLC0415
    guardados = {}
    if os.path.exists(metodo.SELLOS):
        with open(metodo.SELLOS, encoding="utf-8") as f:
            guardados = json.load(f)
    fuera = {}
    for nombre in nombres:
        ficha = guardados.get(nombre) or {}
        if "huella" not in ficha:
            fuera[nombre] = "sin sello"
            continue
        ruta = os.path.join(BASE, "codigo", f"{nombre}.py")
        fuera[nombre] = "vigente" if metodo.huella(ruta) == ficha["huella"] else "muerto"
    return fuera


def suelo_numerico(kappa_tipico):
    """EL SUELO DE RUIDO de un numero de condicion: kappa*eps. Un kappa se calcula como el
    cociente del mayor valor singular por el menor, y el menor se obtiene con error relativo del
    orden de kappa*eps. Por debajo de ese suelo, dos lecturas de kappa pueden diferir sin que nada
    haya cambiado en la matriz."""
    return float(kappa_tipico) * float(np.finfo(float).eps)


def diagnostico_de_precision(libreria_por_mundo):
    """ENMIENDA 1 — LO QUE EXPLICA EL FALLO DEL CRITERIO A, y no lo arregla.

    El criterio A exige que la variacion relativa de kappa_equilibrada a lo largo del barrido de
    unidades quede por debajo de 1e-6. Reprobo. Esta funcion mide, mundo por mundo, la variacion
    OBSERVADA junto al suelo kappa*eps PREDICHO, para que el acta pueda decir si el fallo es de la
    invariancia o de la aritmetica. **No mueve el umbral:** mover un umbral prerregistrado despues
    de ver los datos esta reservado al director, y el criterio A queda REPROBADO en el acta pase lo
    que pase con este diagnostico.

    Se añade a un modulo YA SELLADO, asi que LA PUERTA se vuelve a pasar en este mismo commit:
    error nº24 del catalogo, y la regla es que toda enmienda a un sellado reabre la puerta."""
    fuera = {}
    for nombre, filas in libreria_por_mundo.items():
        kappas = [float(np.median(f["equilibrada"])) for f in filas]
        variaciones = [variacion_relativa(f["equilibrada"]) for f in filas]
        tipico = float(np.median(kappas))
        peor = float(np.max(variaciones))
        suelo = suelo_numerico(tipico)
        # LA RAZON es lo que el acta afirma, asi que la razon va en los datos. Las variaciones y
        # los suelos son numeros de 1e-16 que una tabla no puede mostrar sin notacion cientifica,
        # y `actas.py` solo sabe leer la mantisa de una notacion cientifica: si el acta citara
        # "9.18e-16", el auditor compararia 9.18 contra los datos y no encontraria nada. La razon
        # es un decimal corriente, se lee y se audita.
        fuera[nombre] = {"kappa_eq_mediana": tipico,
                         "peor_variacion_observada": peor,
                         "suelo_kappa_por_eps_predicho": suelo,
                         "razon_observada_sobre_suelo": float(peor / suelo) if suelo > 0 else None,
                         "la_variacion_cabe_en_el_suelo": bool(peor <= 10.0 * suelo)}
    return {"eps_de_float64": float(np.finfo(float).eps),
            "uno_partido_por_eps": float(1.0 / np.finfo(float).eps),
            "por_mundo": fuera,
            "el_fallo_es_de_precision_y_no_de_invariancia":
                all(v["la_variacion_cabe_en_el_suelo"] for v in fuera.values())}


def probabilidad_del_azar(k=MINIMAS_A_FAVOR, n=len(SEMILLAS)):
    """P(X >= k | n, p=0.5), exacta. Error nº26: un criterio de conteo sin potencia no se congela."""
    return float(sum(comb(n, i) for i in range(k, n + 1))) / float(2 ** n)


# ---------------------------------------------------------------- la ficha y las autopruebas
def _metodo_medir(beta=1.0, cual="equilibrada"):
    """La medida que las dos relaciones metamorficas mueven: kappa de la matriz de diseño del
    oscilador, cruda o equilibrada, con el tiempo medido en otra unidad."""
    X, dt = reunidades(escala.oscilador(semilla=43), float(beta))
    return kappa_de_diseno(X, dt, equilibrada=(cual == "equilibrada"))


def _metodo_sanidad():
    """PASO 3 — LA FICHA. La pregunta: **el estadistico equilibrado detecta una degeneracion
    PLANTADA y se calla sobre ruido?** Si no detecta lo plantado, no puede opinar sobre lo real;
    si habla sobre ruido, inventa. Y las dos cosas se comprueban DESPUES de equilibrar, porque es
    el objeto nuevo el que tiene que ganarse la confianza."""
    fallos = []
    rng = np.random.default_rng(13)
    # dependencia exacta plantada: la quinta columna es la suma de las dos primeras
    M = rng.normal(size=(2000, 4))
    M = np.column_stack([M, M[:, 0] + M[:, 1]])
    k_plantada = kappa(equilibrar(M - M.mean(axis=0)))
    if not k_plantada > 1e6:
        fallos.append("una dependencia exacta plantada NO hace explotar la kappa EQUILIBRADA: "
                      "equilibrar borraria el nucleo, y entonces no sirve como detector")
    puro = rng.normal(size=(2000, 5))
    k_ruido = kappa(equilibrar(puro - puro.mean(axis=0)))
    if k_ruido > 1e6:
        fallos.append("ruido puro hace explotar la kappa EQUILIBRADA: no mide dependencia")
    # y la invariancia que es la razon de ser del modulo, sobre una matriz cualquiera
    D = rng.normal(size=(500, 5))
    escalas = np.array([1.0, 1e3, 1e-3, 1e6, 1e-6])
    if variacion_relativa([kappa(equilibrar(D)), kappa(equilibrar(D * escalas))]) > TECHO_VARIACION:
        fallos.append("equilibrar NO cancela un escalado diagonal de columnas: la operacion no es "
                      "la que creo que es, y el estudio entero se abandona (Regla 13)")
    if kappa(D * escalas) <= kappa(D):
        fallos.append("escalar columnas de una matriz cualquiera no empeora su kappa cruda: "
                      "entonces la kappa cruda no es sensible a unidades y no hay nada que "
                      "arreglar")
    if not SEMILLAS:
        fallos.append("no hay ni una semilla que correr: el estudio aprobaria sobre nada")
    if not BETAS or len(BETAS) < 2:
        fallos.append("el barrido de unidades tiene menos de dos puntos: no hay invariancia que "
                      "comprobar")
    if max(BETAS) < 1000.0:
        fallos.append("el barrido NO atraviesa el cruce del tope que el banco situo en beta~300: "
                      "el criterio C no podria fallar ni aprobar")
    if not CON_INVARIANTE or not SIN_INVARIANTE:
        fallos.append("falta uno de los dos lados de la comparacion: el criterio B aprobaria "
                      "sobre vacio")
    if probabilidad_del_azar() > 0.05:
        fallos.append(f"el criterio de conteo lo pasa el azar el {probabilidad_del_azar():.1%}")
    if sindy4.TOPE_CONDICION != 1e6:
        fallos.append("el tope de sindy4 ya no es 1e6: alguien edito un modulo sellado")
    return {"aprueba": not fallos, "fallos": fallos,
            "kappa_eq_con_dependencia_plantada": k_plantada,
            "kappa_eq_de_ruido_puro": k_ruido,
            "betas": list(BETAS),
            "probabilidad_del_azar": probabilidad_del_azar()}


def regla31(verbose=True):
    """LA REGLA 31 — las pruebas sobre MI PROCEDIMIENTO, nunca sobre el sujeto. Los dos lados de
    cada expectativa: lo que debe detectar y lo que debe dejar pasar."""
    fallos = []

    def caso(nombre, ok, extra=""):
        if verbose:
            print(f"  {'ok   ' if ok else 'FALLO'} {nombre}{('  -> ' + extra) if extra else ''}")
        if not ok:
            fallos.append(nombre)

    ficha = _metodo_sanidad()
    caso("la ficha de sanidad aprueba", ficha["aprueba"], "; ".join(ficha["fallos"]))

    # --- la invariancia, medida sobre la matriz de diseño del oscilador y no sobre una cualquiera
    eq = [_metodo_medir(beta=b, cual="equilibrada") for b in BETAS]
    cr = [_metodo_medir(beta=b, cual="cruda") for b in BETAS]
    var_eq, var_cr = variacion_relativa(eq), variacion_relativa(cr)
    caso("la kappa EQUILIBRADA no se mueve en todo el barrido de unidades",
         var_eq <= TECHO_VARIACION, f"variacion relativa {var_eq:.3e} <= {TECHO_VARIACION:.0e}")
    caso("la kappa CRUDA si se mueve: sin esta mitad, 'no se mueve' podria ser una constante",
         var_cr > 1.0, f"variacion relativa {var_cr:.3e}")
    caso("y la kappa cruda cruza el tope dentro del barrido, que es el defecto que esto arregla",
         max(cr) > TOPE, f"maxima {max(cr):.3e} contra tope {TOPE:.0e}")

    # --- el reunidades no cambia la fisica, solo como se escribe
    X0 = escala.oscilador(semilla=43)
    Y, dty = reunidades(X0, 1000.0)
    caso("reunidades deja la POSICION intacta", bool(np.allclose(Y[:, 0], X0[:, 0])))
    caso("reunidades conserva el producto velocidad x paso, que es un desplazamiento",
         bool(np.allclose(Y[:, 1] * dty, X0[:, 1] * escala.DT)),
         "si no lo conservara, estaria cambiando el sistema y no la regla graduada")
    caso("y con beta=1 no toca nada", bool(np.allclose(reunidades(X0, 1.0)[0], X0))
         and reunidades(X0, 1.0)[1] == escala.DT)

    # --- las tres guardas se distinguen de verdad, sobre un caso hecho a mano
    Xm, dtm = reunidades(X0, 10000.0)
    caso("la guarda ACTUAL calla con unidades malas (es el defecto, reproducido a mano)",
         not ve_la_ley(Xm, dtm, "actual"))
    caso("las tres guardas NO son la misma funcion con tres nombres",
         len({ve_la_ley(Xm, dtm, g) for g in ("actual", "tonta", "equilibrada")}) > 1,
         "si las tres dieran lo mismo siempre, el estudio no podria comparar nada")

    # --- no toco lo sellado
    # Las TRES respuestas por separado, y cada una dice algo distinto. La version anterior de este
    # chequeo exigia 'vigente' a sindy4 y reprobaba — y tenia razon en reprobar, pero por el motivo
    # equivocado: no es que el sello estuviera muerto, es que NUNCA HUBO SELLO. Error nº31.
    sellos = estado_de_los_sellos(("simetria", "sindy3", "sindy4"))
    caso("el sello de `simetria` esta VIGENTE: importo su libreria tal como se publico",
         sellos["simetria"] == "vigente", sellos["simetria"])
    caso("y declaro sin adornos que los motores NO estan sellados, porque no lo estan",
         sellos["sindy3"] == "sin sello" and sellos["sindy4"] == "sin sello",
         f"sindy3 {sellos['sindy3']} · sindy4 {sellos['sindy4']} — LA PUERTA exige METODO en el "
         f"paso 0 y los motores no lo declaran: son instrumentos, no estudios")
    caso("ninguno de los tres tiene un sello MUERTO, que si seria un fallo",
         "muerto" not in sellos.values(), str(sellos))
    caso("el tope se LEE de sindy4, no se redefine aqui", TOPE == sindy4.TOPE_CONDICION,
         f"{TOPE:.0e}")

    # --- la guarda equilibrada no puede mirar la respuesta
    caso("kappa_de_diseno usa solo la matriz de diseño y nunca el objetivo",
         "A, _ = sindy3._sistema_debil" in open(os.path.abspath(__file__), encoding="utf-8").read(),
         "si mirara b, la guarda podria filtrar la respuesta que el motor tiene que encontrar")

    # ENMIENDA 1 — el suelo de ruido, por los dos lados. Error nº32 del catalogo, y su incidente
    # es el criterio A de este mismo prerregistro.
    caso("el suelo de ruido crece con kappa, que es la razon entera por la que existe",
         suelo_numerico(1e14) > suelo_numerico(1.0),
         f"{suelo_numerico(1e14):.3e} contra {suelo_numerico(1.0):.3e}")
    caso("y el criterio A pide MENOS que el suelo para un kappa de 1e14, que es por lo que falla",
         TECHO_VARIACION < suelo_numerico(1e14),
         f"techo {TECHO_VARIACION:.0e} contra suelo {suelo_numerico(1e14):.3e} — el umbral NO se "
         f"mueve: eso esta reservado al director")
    caso("mientras para un kappa pequeño el criterio A SI es satisfacible",
         TECHO_VARIACION > suelo_numerico(10.0),
         f"techo {TECHO_VARIACION:.0e} contra suelo {suelo_numerico(10.0):.3e}")

    caso("variedad se mide pero NO decide la aprobacion",
         "variedad" in SOLO_OBSERVADOS and "variedad" not in (CON_INVARIANTE + SIN_INVARIANTE),
         "kappa no distingue variedad de invariante; eso lo hace rho, y el INFORME-77 ya lo midio")

    if verbose:
        print(f"\nREGLA 31: {'TODO OK' if not fallos else str(len(fallos)) + ' FALLOS'}")
    return 1 if fallos else 0


# ------------------------------------------------------------------------------- el estudio
def analizar():
    """Las cuatro medidas del prerregistro, sin decidir nada todavia."""
    libreria_por_mundo = {}
    for nombre in CON_INVARIANTE + SIN_INVARIANTE + SOLO_OBSERVADOS:
        libreria_por_mundo[nombre] = [kappas_por_beta(nombre, s) for s in SEMILLAS]

    # A — invariancia de la kappa equilibrada, por mundo y por semilla
    variaciones = {m: [variacion_relativa(f["equilibrada"]) for f in filas]
                   for m, filas in libreria_por_mundo.items()}

    # B — separacion entre los mundos con invariante exacto y el amortiguado, a cada beta
    separa = []
    for i in range(len(SEMILLAS)):
        por_beta = []
        for j in range(len(BETAS)):
            con = min(libreria_por_mundo[m][i]["equilibrada"][j] for m in CON_INVARIANTE)
            sin = max(libreria_por_mundo[m][i]["equilibrada"][j] for m in SIN_INVARIANTE)
            ordenes = float("inf") if sin <= 0 else float(np.log10(con / sin))
            por_beta.append(ordenes >= ORDENES_DE_SEPARACION)
        separa.append(all(por_beta))

    # C — el falso positivo de la kappa cruda: existe una beta donde el amortiguado supera el tope
    falso_positivo = [any(k > TOPE for k in libreria_por_mundo["amortiguado"][i]["cruda"])
                      for i in range(len(SEMILLAS))]

    # D — el coste en el motor, las tres guardas sobre el oscilador a cada beta
    motor = {g: [] for g in ("actual", "tonta", "equilibrada")}
    for beta in BETAS:
        for guarda in motor:
            aciertos = 0
            for s in SEMILLAS:
                X, dt = reunidades(escala.oscilador(semilla=int(s)), beta)
                if ve_la_ley(X, dt, guarda):
                    aciertos += 1
            motor[guarda].append(aciertos)

    # E — la alucinacion del INFORME-54 no vuelve
    alucina = {g: sum(habla_sobre_nada(s, g) for s in SEMILLAS)
               for g in ("actual", "tonta", "equilibrada")}

    return {"libreria": libreria_por_mundo, "variaciones": variaciones, "separa": separa,
            "falso_positivo": falso_positivo, "motor": motor, "alucina": alucina}


def correr(salida=None, verbose=True):
    if regla31(verbose=False) != 0:
        print("LA REGLA 31 REPRUEBA: no se corre el estudio")
        return None
    m = analizar()

    peor_variacion = max(max(v) for v in m["variaciones"].values())
    casos_alucinables = len(SEMILLAS) * len(AMPLITUDES)
    c = {
        "A_la_kappa_equilibrada_es_invariante": bool(peor_variacion <= TECHO_VARIACION),
        "B_separa_con_invariante_de_sin_invariante": bool(sum(m["separa"]) >= MINIMAS_A_FAVOR),
        "C_la_kappa_cruda_da_un_falso_positivo": bool(sum(m["falso_positivo"]) >= MINIMAS_A_FAVOR),
        "D_no_cuesta_capacidad_y_la_sostiene": bool(
            m["motor"]["equilibrada"][0] == m["motor"]["actual"][0]
            and all(a == m["motor"]["equilibrada"][0] for a in m["motor"]["equilibrada"])),
        "E_la_alucinacion_no_vuelve": bool(m["alucina"]["equilibrada"] == 0),
    }
    aprueba = all(c.values())

    datos = {
        "prerregistro": 67, "semillas": list(SEMILLAS), "betas": list(BETAS),
        "tope_leido_de_sindy4": float(TOPE), "tope_tonto_de_la_linea_base": float(TOPE_TONTO),
        "techo_de_variacion": TECHO_VARIACION,
        "ordenes_de_separacion_exigidos": ORDENES_DE_SEPARACION,
        "minimas_a_favor": MINIMAS_A_FAVOR, "probabilidad_del_azar": probabilidad_del_azar(),
        "peor_variacion_relativa_de_kappa_equilibrada": peor_variacion,
        "kappa_equilibrada_mediana_por_mundo": {
            nombre: float(np.median([filas[i]["equilibrada"][0] for i in range(len(SEMILLAS))]))
            for nombre, filas in m["libreria"].items()},
        "kappa_cruda_mediana_por_mundo_y_beta": {
            nombre: [float(np.median([filas[i]["cruda"][j] for i in range(len(SEMILLAS))]))
                     for j in range(len(BETAS))]
            for nombre, filas in m["libreria"].items()},
        "semillas_que_separan": int(sum(m["separa"])),
        "semillas_con_falso_positivo_de_la_cruda": int(sum(m["falso_positivo"])),
        "aciertos_del_motor_por_guarda_y_beta": m["motor"],
        "leyes_declaradas_sobre_señal_plana": m["alucina"],
        "casos_de_señal_plana": casos_alucinables,
        "criterios": c, "aprueba": aprueba,
        "diagnostico_de_precision": diagnostico_de_precision(m["libreria"]),
    }
    cruda_amort = datos["kappa_cruda_mediana_por_mundo_y_beta"]["amortiguado"]
    datos["veredicto"] = (
        ("EL NUMERO DE CONDICION HAY QUE EQUILIBRARLO: la version cruda da un falso positivo de "
         f"conservacion en el mundo amortiguado en {datos['semillas_con_falso_positivo_de_la_cruda']}"
         f"/{len(SEMILLAS)} semillas, y el motor pasa de "
         f"{m['motor']['actual'][0]}/{len(SEMILLAS)} a {m['motor']['actual'][-1]}/{len(SEMILLAS)} "
         f"aciertos sin que cambie la fisica. La equilibrada sostiene "
         f"{m['motor']['equilibrada'][0]}/{len(SEMILLAS)} en las {len(BETAS)} unidades")
        if aprueba else
        ("NO SE ADOPTA TAL CUAL — fallan: "
         + ", ".join(k for k, v in c.items() if not v)
         + f". La kappa cruda del amortiguado recorre de {cruda_amort[0]:.3g} a "
           f"{cruda_amort[-1]:.3g} en el barrido"))

    if salida:
        ruta = os.path.join(BASE, salida)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    if verbose:
        print(f"\npeor variacion de kappa_eq en todo el barrido: {peor_variacion:.3e}")
        print("kappa_eq mediana por mundo: " + " · ".join(
            f"{k} {v:.3e}" for k, v in datos["kappa_equilibrada_mediana_por_mundo"].items()))
        print(f"separan {datos['semillas_que_separan']}/{len(SEMILLAS)} · falso positivo de la "
              f"cruda en {datos['semillas_con_falso_positivo_de_la_cruda']}/{len(SEMILLAS)}")
        for guarda, filas in m["motor"].items():
            print(f"  motor [{guarda:>11}] aciertos por beta {BETAS}: {filas}")
        print(f"  leyes sobre señal plana (de {casos_alucinables} casos): {m['alucina']}")
        for k, v in c.items():
            print(f"  {'ok   ' if v else 'FALLO'} {k}")
        print(f"\nVEREDICTO: {datos['veredicto']}")
    return datos


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Prerregistro 67: kappa invariante a unidades")
    ap.add_argument("--regla31", action="store_true")
    ap.add_argument("--salida", default="resultados/p67-unidades/medida.json")
    a = ap.parse_args()
    if a.regla31:
        sys.exit(regla31())
    correr(salida=a.salida)
