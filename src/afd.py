
"""Nivel de estados: simulador del AFD de un dispositivo IoT.

Patrón de diseño State dirigido por tabla: la función de transición δ se guarda
en un diccionario y el simulador solo consulta la tabla para cambiar de estado.
"""

# Estados del dispositivo
APAGADO = "APAGADO"
ACTIVO = "ACTIVO"
ALARMA = "ALARMA"
MANTENIMIENTO = "MANTENIMIENTO"
ERROR = "ERROR"

# Alfabeto de eventos
EVENTOS = {
    "e": "Encender",
    "a": "Apagar",
    "u": "Umbral superado",
    "n": "Lectura normalizada",
    "m": "Iniciar mantenimiento",
    "f": "Finalizar mantenimiento",
}

# Definición del autómata finito determinista
AFD = {
    "Q": {
        APAGADO, ACTIVO, ALARMA,
        MANTENIMIENTO, ERROR
    },
    "sigma": set(EVENTOS),
    "q0": APAGADO,
    "F": {APAGADO, ACTIVO},
    "d": {
        # Estado APAGADO
        (APAGADO, "e"): ACTIVO,
        (APAGADO, "a"): ERROR,
        (APAGADO, "u"): ERROR,
        (APAGADO, "n"): ERROR,
        (APAGADO, "m"): MANTENIMIENTO,
        (APAGADO, "f"): ERROR,

        # Estado ACTIVO
        (ACTIVO, "e"): ERROR,
        (ACTIVO, "a"): APAGADO,
        (ACTIVO, "u"): ALARMA,
        (ACTIVO, "n"): ACTIVO,
        (ACTIVO, "m"): MANTENIMIENTO,
        (ACTIVO, "f"): ERROR,

        # Estado ALARMA
        (ALARMA, "e"): ERROR,
        (ALARMA, "a"): APAGADO,
        (ALARMA, "u"): ALARMA,
        (ALARMA, "n"): ACTIVO,
        (ALARMA, "m"): ERROR,
        (ALARMA, "f"): ERROR,

        # Estado MANTENIMIENTO
        (MANTENIMIENTO, "e"): ERROR,
        (MANTENIMIENTO, "a"): ERROR,
        (MANTENIMIENTO, "u"): ERROR,
        (MANTENIMIENTO, "n"): ERROR,
        (MANTENIMIENTO, "m"): ERROR,
        (MANTENIMIENTO, "f"): APAGADO,

        # Estado ERROR
        (ERROR, "e"): ERROR,
        (ERROR, "a"): ERROR,
        (ERROR, "u"): ERROR,
        (ERROR, "n"): ERROR,
        (ERROR, "m"): ERROR,
        (ERROR, "f"): ERROR,
    },
}


def simular(afd, eventos):
    """Devuelve la traza de estados y el resultado de aceptación."""

    estado = afd["q0"]
    traza = [estado]

    for evento in eventos:
        estado = afd["d"].get((estado, evento), ERROR)
        traza.append(estado)

    return traza, estado in afd["F"]


# Casos de prueba de la Tabla 11 del informe
PRUEBAS_AFD = [
    ("", True),
    ("ea", True),
    ("eun", True),
    ("euua", True),
    ("mf", True),
    ("emfe", True),
    ("eu", False),
    ("me", False),
    ("eum", False),
    ("f", False),
    ("ee", False),
    ("a", False),
]


def demostracion():
    """Muestra las secuencias de prueba del dispositivo."""

    print("=" * 65)
    print("SIMULADOR DEL AFD - DISPOSITIVO IoT")
    print("=" * 65)

    print("\nAlfabeto de eventos:")

    for simbolo, significado in EVENTOS.items():
        print(f"  {simbolo} = {significado}")

    print("\nEstados finales: APAGADO y ACTIVO")
    print("\nRESULTADOS DE LAS PRUEBAS\n")

    correctas = 0

    for secuencia, esperado in PRUEBAS_AFD:
        traza, acepta = simular(AFD, secuencia)

        entrada = secuencia if secuencia else "lambda"
        resultado = "ACEPTADA" if acepta else "RECHAZADA"
        verificacion = "OK" if acepta == esperado else "FALLO"

        if acepta == esperado:
            correctas += 1

        print(f"Entrada: {entrada}")
        print(f"Traza: {' -> '.join(traza)}")
        print(f"Resultado: {resultado} [{verificacion}]")
        print("-" * 65)

    print(f"\nPruebas correctas: {correctas}/{len(PRUEBAS_AFD)}")


if __name__ == "__main__":
    demostracion()
