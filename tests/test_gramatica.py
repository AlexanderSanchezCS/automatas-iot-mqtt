import pytest
from src.gramatica import INVALIDAS, VALIDAS, arbol, derivar, evaluar, traducir


def hojas(nodo):
    return nodo[0] if not nodo[1] else "".join(map(hojas, nodo[1]))


@pytest.mark.parametrize("w", VALIDAS)
def test_deriva_validas(w):
    pasos = derivar(w)
    assert pasos[0][0] == "S" and pasos[-1][0] == w
    assert hojas(arbol(pasos)) == w


@pytest.mark.parametrize("w", INVALIDAS)
def test_rechaza_invalidas(w):
    assert derivar(w) is None


def test_precedencia_y_sobre_o():
    # t>n o h<n y p>n debe agruparse como t>n o (h<n y p>n)
    condicion = arbol(derivar("st>noh<nyp>nxev"))[1][1]
    assert [h[0] for h in condicion[1]] == ["E", "o", "T"]


REGLA = "si (temp > 30 y hum < 40) o temp > 35 entonces encender ventilador"


def test_traduce_regla():
    assert traducir("si temp > 30 y hum < 40 entonces encender ventilador") == ("st>nyh<nxev", [30, 40])


@pytest.mark.parametrize("lecturas,accion", [
    ({"temp": 31, "hum": 39}, "encender ventilador"), ({"temp": 31, "hum": 50}, None),
    ({"temp": 36, "hum": 50}, "encender ventilador"), ({}, None)])
def test_evalua_regla(lecturas, accion):
    assert evaluar(REGLA, lecturas) == accion


@pytest.mark.parametrize("regla", ["si temp > 30 encender ventilador", "si luz > 3 entonces encender ventilador", ""])
def test_regla_invalida(regla):
    with pytest.raises(ValueError):
        evaluar(regla, {"temp": 31})
