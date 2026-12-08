
"""Pruebas automáticas del AFD del dispositivo IoT."""

import pytest

from src.afd import AFD, simular


# Las 12 secuencias de la Tabla 11 del informe
@pytest.mark.parametrize(
    "eventos, traza_esperada, aceptacion_esperada",
    [
        ("", ["APAGADO"], True),

        ("ea",
         ["APAGADO", "ACTIVO", "APAGADO"], True),

        ("eun",
         ["APAGADO", "ACTIVO", "ALARMA", "ACTIVO"], True),

        ("euua",
         ["APAGADO", "ACTIVO", "ALARMA",
          "ALARMA", "APAGADO"], True),

        ("mf",
         ["APAGADO", "MANTENIMIENTO", "APAGADO"], True),

        ("emfe",
         ["APAGADO", "ACTIVO", "MANTENIMIENTO",
          "APAGADO", "ACTIVO"], True),

        ("eu",
         ["APAGADO", "ACTIVO", "ALARMA"], False),

        ("me",
         ["APAGADO", "MANTENIMIENTO", "ERROR"], False),

        ("eum",
         ["APAGADO", "ACTIVO", "ALARMA", "ERROR"], False),

        ("f",
         ["APAGADO", "ERROR"], False),

        ("ee",
         ["APAGADO", "ACTIVO", "ERROR"], False),

        ("a",
         ["APAGADO", "ERROR"], False),
    ],
)
def test_secuencias(eventos, traza_esperada, aceptacion_esperada):
    traza, acepta = simular(AFD, eventos)

    assert traza == traza_esperada
    assert acepta == aceptacion_esperada


def test_afd_completo():
    """Comprueba que existan las 30 transiciones."""

    assert len(AFD["Q"]) == 5
    assert len(AFD["sigma"]) == 6
    assert len(AFD["d"]) == 30

    for estado in AFD["Q"]:
        for evento in AFD["sigma"]:
            assert (estado, evento) in AFD["d"]
            assert AFD["d"][(estado, evento)] in AFD["Q"]


def test_estado_error_sumidero():
    """Comprueba que no se pueda salir del estado ERROR."""

    for evento in AFD["sigma"]:
        assert AFD["d"][("ERROR", evento)] == "ERROR"


def test_simbolo_no_permitido():
    """Rechaza símbolos que no pertenecen al alfabeto."""

    traza, acepta = simular(AFD, "ez")

    assert traza == ["APAGADO", "ACTIVO", "ERROR"]
    assert acepta is False


def test_estado_final_mantenimiento():
    """Rechaza un mantenimiento que queda sin finalizar."""

    traza, acepta = simular(AFD, "m")

    assert traza[-1] == "MANTENIMIENTO"
    assert acepta is False


def test_error_irrecuperable():
    """Comprueba que un evento inválido invalide toda la secuencia."""

    traza, acepta = simular(AFD, "eeanmf")

    assert traza[-1] == "ERROR"
    assert acepta is False
