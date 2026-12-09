import pytest
from src.validador import ValidadorLexico, en_rango, unidad_coherente, validar_lectura
from tests.casos_lexicos import CASOS

LEX = ValidadorLexico()
VALIDOS = [(t, c) for t, (v, _) in CASOS.items() for c in v]
INVALIDOS = [(t, c) for t, (_, i) in CASOS.items() for c in i]


@pytest.mark.parametrize("tipo,cadena", VALIDOS)
def test_acepta_validas(tipo, cadena):
    assert LEX.validar(tipo, cadena)


@pytest.mark.parametrize("tipo,cadena", INVALIDOS)
def test_rechaza_invalidas(tipo, cadena):
    assert not LEX.validar(tipo, cadena)


def test_cada_er_tiene_10_validas_y_10_invalidas():
    assert all(len(v) >= 10 and len(i) >= 10 for v, i in CASOS.values())


@pytest.mark.parametrize("valor,esperado", [
    ("85°C", True), ("85.01°C", False), ("-40°C", True), ("-41°C", False),
    ("100%RH", True), ("101%RH", False), ("300hPa", True), ("299hPa", False)])
def test_rango_del_sensor(valor, esperado):
    assert en_rango(valor) is esperado


def test_unidad_coherente_con_topico():
    assert unidad_coherente("unl/lab3/temp", "28.5°C")
    assert not unidad_coherente("unl/lab3/temp", "45%RH")


def test_lectura_completa():
    assert validar_lectura("unl/lab3/temp", "28.5°C") == []
    assert validar_lectura("unl/lab3/temp", "150°C") == ["valor fuera del rango del sensor"]
    assert validar_lectura("unl//temp", "28.5°C") == ["tópico mal formado"]
