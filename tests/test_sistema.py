from src.sistema import SistemaIoT

REGLAS = ["si temp > 30 y hum < 40 entonces encender ventilador"]


def test_flujo_completo():
    s = SistemaIoT(REGLAS)
    assert s.procesar("unl/lab3/hum", "35%RH") == ("ACTIVO", [], [])
    assert s.procesar("unl/lab3/temp", "31°C") == ("ACTIVO", ["encender ventilador"], [])
    assert s.procesar("unl/lab3/temp", "40°C") == ("ALARMA", ["encender ventilador"], [])
    assert s.procesar("unl/lab3/temp", "25°C") == ("ACTIVO", [], [])


def test_lectura_invalida_no_cambia_el_estado():
    s = SistemaIoT(REGLAS)
    assert s.procesar("unl/lab3/temp", "150°C") == ("ACTIVO", [], ["valor fuera del rango del sensor"])


def test_dispositivo_apagado_no_mide():
    assert SistemaIoT(REGLAS, eventos="").procesar("unl/lab3/temp", "25°C")[2] == ["el dispositivo no está midiendo"]
