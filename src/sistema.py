"""Integración de los tres niveles: lectura MQTT -> AFD del dispositivo -> reglas.

Patrón de diseño Facade: SistemaIoT ofrece una sola operación, procesar(), y oculta
el validador léxico, el simulador del AFD y el motor de reglas.
"""
from src.afd import AFD, simular
from src.gramatica import evaluar
from src.validador import separar_valor, validar_lectura

UMBRALES = {"temp": 35}       # límite de operación del laboratorio (no es el rango del sensor)


class SistemaIoT:
    def __init__(self, reglas, eventos="e"):
        self.reglas, self.eventos, self.lecturas = list(reglas), eventos, {}

    @property
    def estado(self):
        return simular(AFD, self.eventos)[0][-1]

    def procesar(self, topico, valor):
        """Devuelve (estado, acciones, errores) después de recibir una lectura."""
        errores = validar_lectura(topico, valor)                       # nivel léxico
        if not errores and self.estado not in ("ACTIVO", "ALARMA"):
            errores = ["el dispositivo no está midiendo"]
        if errores:
            return self.estado, [], errores
        magnitud = topico.rsplit("/", 1)[-1]
        self.lecturas[magnitud] = separar_valor(valor)[0]
        if magnitud in UMBRALES:                                       # nivel de estados
            self.eventos += "u" if self.lecturas[magnitud] > UMBRALES[magnitud] else "n"
        acciones = [evaluar(r, self.lecturas) for r in self.reglas]    # nivel sintáctico
        return self.estado, [a for a in acciones if a], []
