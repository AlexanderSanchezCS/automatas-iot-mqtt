"""Nivel léxico: validador de datos MQTT con expresiones regulares.

Patrones de diseño:
- Strategy: cada tipo de dato tiene su propia estrategia de validación (una ER compilada).
- Registry: las estrategias se registran por nombre y se eligen en tiempo de ejecución.
"""
import re

NIVEL = r"[a-z0-9_-]+"                       # N = L L*
ER = {
    "topico":  rf"{NIVEL}(?:/{NIVEL})*",
    "filtro":  rf"#|(?:{NIVEL}|\+)(?:/(?:{NIVEL}|\+))*(?:/#)?",
    "valor":   r"-?(?:0|[1-9][0-9]{0,3})(?:\.[0-9]{1,2})?(?:°C|%RH|hPa)",
    "cliente": r"[0-9A-Za-z]{1,23}",
}

# Rangos de operación del sensor BME280 (restricción semántica, no léxica)
RANGOS = {"°C": (-40, 85), "%RH": (0, 100), "hPa": (300, 1100)}
UNIDAD_TOPICO = {"temp": "°C", "hum": "%RH", "pres": "hPa"}
MAX_BYTES_TOPICO = 65_535                    # límite de una cadena UTF-8 en MQTT


class ValidadorLexico:
    """Registro de estrategias de validación (Registry + Strategy)."""

    def __init__(self, expresiones: dict[str, str] = ER):
        self._estrategias = {tipo: re.compile(er) for tipo, er in expresiones.items()}

    def tipos(self) -> list[str]:
        return list(self._estrategias)

    def validar(self, tipo: str, cadena: str) -> bool:
        """Acepta la cadena solo si coincide completa con la ER del tipo."""
        if tipo in ("topico", "filtro") and len(cadena.encode("utf-8")) > MAX_BYTES_TOPICO:
            return False
        return self._estrategias[tipo].fullmatch(cadena) is not None


def separar_valor(valor: str) -> tuple[float, str]:
    """Divide un valor léxicamente válido en número y unidad."""
    for unidad in RANGOS:
        if valor.endswith(unidad):
            return float(valor[: -len(unidad)]), unidad
    raise ValueError(f"unidad desconocida en {valor!r}")


def en_rango(valor: str) -> bool:
    """Restricción semántica: el número debe estar dentro del rango del sensor."""
    numero, unidad = separar_valor(valor)
    minimo, maximo = RANGOS[unidad]
    return minimo <= numero <= maximo


def unidad_coherente(topico: str, valor: str) -> bool:
    """Restricción entre campos: el último nivel del tópico define la unidad esperada."""
    esperada = UNIDAD_TOPICO.get(topico.rsplit("/", 1)[-1])
    return esperada is None or separar_valor(valor)[1] == esperada


def validar_lectura(topico: str, valor: str, lexico: ValidadorLexico | None = None) -> list[str]:
    """Valida una lectura completa (tópico + valor) y devuelve la lista de errores."""
    lexico = lexico or ValidadorLexico()
    if not lexico.validar("topico", topico):
        return ["tópico mal formado"]
    if not lexico.validar("valor", valor):
        return ["valor mal formado"]
    errores = []
    if not en_rango(valor):
        errores.append("valor fuera del rango del sensor")
    if not unidad_coherente(topico, valor):
        errores.append("unidad incoherente con el tópico")
    return errores
