import math
from dataclasses import dataclass

####################################
########### DATACLASSES ############
####################################

@ dataclass
class ResultadoHipotenusa:
    cateto_adyacente: float
    cateto_opuesto: float
    hipotenusa: float


@ dataclass
class ResultadoCatetoAngulos:
    cateto: float
    otro_cateto: float
    angulo_opuesto: float
    angulo_adyacente: float


@ dataclass
class ResultadoTrigonmetriaSimple:
    valor1: float
    valor2: float
    resultado: float


@ dataclass
class ResultadoAngulo:
    trig_value: float
    angulo: float


@ dataclass
class ResultadoDosCatetos:
    hipotenusa: float
    angulo: float
    cateto_opuesto: float
    cateto_adyacente: float


@ dataclass
class ResultadoHipCateto:
    cateto_opuesto: float
    angulo: float
    hipotenusa: float
    cateto_adyacente: float


####################################
#### FUNCIONES TRIGONOMÉTRICAS #####
####################################

def redondear(valor: float) -> float:
    return round(valor, 2)


def hallar_hipotenusa(ca: float, co: float) -> ResultadoHipotenusa:
    h = math.hypot(ca, co)
    return ResultadoHipotenusa(ca, co, redondear(h))


def hallar_cateto_angulos(tipo: str, cateto: float, hip: float) -> ResultadoCatetoAngulos:
    otro_cateto = math.sqrt(hip ** 2 - cateto ** 2)
    
    # El ángulo adyacente es el que forma la hipotenusa y el cateto adyacente
    if tipo == 'co':
        ang_ad = math.degrees(math.asin(cateto / hip))
        ang_op = 90 - ang_ad
    else:
        ang_ad = math.degrees(math.acos(cateto / hip))
        ang_op = 90 - ang_ad

    return ResultadoCatetoAngulos(
        cateto=redondear(cateto),
        otro_cateto=redondear(otro_cateto),
        angulo_opuesto=redondear(ang_op),
        angulo_adyacente=redondear(ang_ad)
    )


def hallar_seno(co: float, h: float) -> ResultadoTrigonmetriaSimple:
    return ResultadoTrigonmetriaSimple(co, h, redondear(co / h))


def hallar_coseno(ca: float, h: float) -> ResultadoTrigonmetriaSimple:
    return ResultadoTrigonmetriaSimple(ca, h, redondear(ca / h))


def hallar_tangente(co: float, ca: float) -> ResultadoTrigonmetriaSimple:
    return ResultadoTrigonmetriaSimple(co, ca, redondear(co / ca))


# ============= Ángulos ============= 

def hallar_angulo_por_seno(s: float) -> ResultadoAngulo:
    ang = math.degrees(math.sin(s))
    return ResultadoAngulo(s, redondear(ang))


def hallar_angulo_por_coseno(c: float) -> ResultadoAngulo:
    ang = math.degrees(math.acos(c))
    return ResultadoAngulo(c, redondear(ang))


def hallar_angulo_por_tangente(t: float) -> ResultadoAngulo:
    ang = math.degrees(math.atan(t))
    return ResultadoAngulo(t, redondear(ang))


# ============= Hallar catetos e hipotenusa por ángulo y cateto ============= 

def hallar_catetos_por_hipotenusa_angulo(h:float, ang: float) -> ResultadoDosCatetos:
    rad = math.radians(ang)
    co = h * math.sin(rad)
    ca = h * math.cos(rad)

    return ResultadoDosCatetos(
        hipotenusa=h,
        angulo=ang,
        cateto_opuesto=redondear(co),
        cateto_adyacente=redondear(ca)
    )


def hallar_hipotenusa_y_cat_ad_por_cat_op_y_angulo(co: float, ang: float) -> ResultadoHipCateto:
    rad = math.radians(ang)
    h = co / math.sin(rad)
    ca = co / math.tan(rad)

    return ResultadoHipCateto(
        cateto_adyacente=redondear(ca),
        angulo=ang,
        hipotenusa=redondear(h),
        cateto_opuesto=redondear(co)
    )


def hallar_hipotenusa_y_cat_op_por_cat_ad_y_angulo(ca: float, ang: float) -> ResultadoHipCateto:
    rad = math.radians(ang)
    h = ca / math.cos(rad)
    co = ca * math.tan(rad)

    return ResultadoHipCateto(
        cateto_adyacente=redondear(ca),
        angulo=ang,
        hipotenusa=redondear(h),
        cateto_opuesto=redondear(co)
    )




