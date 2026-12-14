"""Nivel sintáctico: motor de derivación de las reglas IoT.

Patrones de diseño:
- Interpreter: cada producción de la GLC describe una parte del lenguaje de reglas.
- Composite: el árbol de derivación está formado por nodos (símbolo, hijos).
"""
import re
from collections import Counter, deque

# GLC no ambigua: «o» tiene menor precedencia que «y», y los paréntesis la mayor
GLC = {
    "S": ["sExA"],            # si E entonces A
    "E": ["EoT", "T"],
    "T": ["TyF", "F"],
    "F": ["(E)", "VRn"],
    "V": ["t", "h", "p"],     # temp, hum, pres
    "R": ["<", ">"],
    "A": ["BD"],
    "B": ["e", "d"],          # encender, apagar
    "D": ["v", "c"],          # ventilador, calefactor
}

VALIDAS = ["st>nxev", "st>nyh<nxev", "s(t>nyh<n)ot>nxev", "s((p<n))xdc"]
INVALIDAS = ["", "st>nev", "s(t>nxev", "st>nyxev", "st>nxez"]


def derivar(w, G=GLC, inicial="S"):
    """Derivación más a la izquierda de w: lista de (forma, producción), o None.

    Búsqueda en anchura. Como G no tiene producciones ε, las formas nunca se acortan:
    se descarta toda forma más larga que w o con terminales que w no tiene.
    """
    disponibles = Counter(w)
    previo, cola = {inicial: None}, deque([inicial])
    while cola:
        forma = cola.popleft()
        if forma == w:
            pasos = []
            while previo[forma] is not None:
                anterior, produccion = previo[forma]
                pasos.append((forma, produccion))
                forma = anterior
            return [(inicial, None)] + pasos[::-1]
        pos = next((i for i, s in enumerate(forma) if s in G), None)
        if pos is None or not w.startswith(forma[:pos]):
            continue
        for cuerpo in G[forma[pos]]:
            nueva = forma[:pos] + cuerpo + forma[pos + 1:]
            usados = Counter(s for s in nueva if s not in G)
            if len(nueva) <= len(w) and usados <= disponibles and nueva not in previo:
                previo[nueva] = (forma, (forma[pos], cuerpo))
                cola.append(nueva)
    return None


def arbol(pasos, G=GLC):
    """Reproduce las producciones, siempre sobre la variable más a la izquierda."""
    raiz = (pasos[0][0], [])
    pendientes = [raiz]
    for _, (_, cuerpo) in pasos[1:]:
        nodo = pendientes.pop(0)
        nodo[1].extend((s, []) for s in cuerpo)
        pendientes = [h for h in nodo[1] if h[0] in G] + pendientes
    return raiz


def _bloque(nodo):
    """Construye recursivamente un subárbol como bloque (filas, ancho, centro)."""
    simbolo, hijos = nodo
    if not hijos:
        return [f"({simbolo})"], 3, 1

    bloques = [_bloque(hijo) for hijo in hijos]
    offsets, ancho = [], 0
    for filas, ancho_hijo, _ in bloques:
        offsets.append(ancho)
        ancho += ancho_hijo + 1
    ancho -= 1
    centros = [offset + bloque[2] for offset, bloque in zip(offsets, bloques)]
    centro = centros[0] if len(centros) == 1 else (centros[0] + centros[-1]) // 2
    inicio = centro - 1

    fila_nodo = [" "] * ancho
    fila_nodo[inicio:inicio + 3] = f"({simbolo})"
    if len(centros) == 1:
        fila_conector = [" "] * ancho
        fila_conector[centros[0]] = "│"
    else:
        fila_conector = [" "] * ancho
        for columna in range(centros[0], centros[-1] + 1):
            fila_conector[columna] = "─"
        for indice, columna in enumerate(centros):
            fila_conector[columna] = "┌" if indice == 0 else (
                "┐" if indice == len(centros) - 1 else "┬"
            )
        fila_conector[centro] = "┼" if centro in centros else "┴"

    alto = max(len(bloque[0]) for bloque in bloques)
    filas_hijos = []
    for fila in range(alto):
        partes = []
        for indice, (filas, ancho_hijo, _) in enumerate(bloques):
            partes.append(filas[fila].ljust(ancho_hijo) if fila < len(filas) else " " * ancho_hijo)
            if indice < len(bloques) - 1:
                partes.append(" ")
        filas_hijos.append("".join(partes))
    return ["".join(fila_nodo), "".join(fila_conector)] + filas_hijos, ancho, centro


def texto_arbol(nodo, color=True):
    """Dibuja el árbol de arriba hacia abajo con Composite, combinando los subárboles."""
    filas, _, _ = _bloque(nodo)
    filas = [fila.rstrip() for fila in filas]
    if color:
        filas = [
            re.sub(
                r"[│─┌┐┬┴┼]|\((.)\)",
                lambda m: (
                    "\033[90m" + m[0] + "\033[0m"
                    if m[0] in "│─┌┐┬┴┼"
                    else ("\033[1;34m" if m[1] in GLC else "\033[1;32m") + m[0] + "\033[0m"
                ),
                fila,
            )
            for fila in filas
        ]
    return "\n".join(filas)


# ---------------------------------------------------------------- reglas en español
PALABRAS = {"si": "s", "entonces": "x", "temp": "t", "hum": "h", "pres": "p", "<": "<", ">": ">",
            "y": "y", "o": "o", "(": "(", ")": ")", "encender": "e", "apagar": "d",
            "ventilador": "v", "calefactor": "c"}
NOMBRES = {"t": "temp", "h": "hum", "p": "pres", "e": "encender", "d": "apagar",
           "v": "ventilador", "c": "calefactor"}
TOKEN = re.compile(r"\s*(-?[0-9]+(?:\.[0-9]+)?|[a-z]+|[<>()])")


def traducir(regla):
    """Pasa una regla en español al alfabeto abstracto. Devuelve (cadena, números)."""
    regla, pos, cadena, numeros = regla.strip().lower(), 0, "", []
    while pos < len(regla):
        m = TOKEN.match(regla, pos)
        if m is None or not (m[1] in PALABRAS or m[1][-1].isdigit()):
            raise ValueError(f"símbolo desconocido cerca de {regla[pos:].strip()!r}")
        if m[1] in PALABRAS:
            cadena += PALABRAS[m[1]]
        else:
            cadena += "n"
            numeros.append(float(m[1]))
        pos = m.end()
    return cadena, numeros


def evaluar(regla, lecturas):
    """Interpreta la regla con las lecturas, p. ej. {"temp": 31}. Devuelve la acción o None."""
    cadena, numeros = traducir(regla)
    pasos = derivar(cadena)
    if pasos is None:
        raise ValueError("la regla no pertenece al lenguaje")
    _, (_, condicion, _, accion) = arbol(pasos)
    if not _condicion(condicion, iter(numeros), lecturas):
        return None
    return " ".join(NOMBRES[var[1][0][0]] for var in accion[1])


def _condicion(nodo, numeros, lecturas):
    hijos = nodo[1]
    if len(hijos) == 1:                                   # E -> T, T -> F
        return _condicion(hijos[0], numeros, lecturas)
    if hijos[0][0] == "(":                                # F -> (E)
        return _condicion(hijos[1], numeros, lecturas)
    if hijos[0][0] == "V":                                # F -> VRn
        variable, relacion = NOMBRES[hijos[0][1][0][0]], hijos[1][1][0][0]
        numero, lectura = next(numeros), lecturas.get(variable)
        return lectura is not None and (lectura > numero if relacion == ">" else lectura < numero)
    izquierda = _condicion(hijos[0], numeros, lecturas)   # ambos lados consumen sus números
    derecha = _condicion(hijos[2], numeros, lecturas)
    return izquierda or derecha if hijos[1][0] == "o" else izquierda and derecha
