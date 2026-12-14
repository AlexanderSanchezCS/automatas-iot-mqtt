"""Demostración del prototipo por niveles.

Uso: BME280 
     python -m pytest
     python -m src.main 4
     python -m src.main vivo (topico unl/lab3/temp) (topico unl//temp) (valor 28.5°C) (valor 28,5°C) (afd eun) (afd eum) (glc st>nyh<nxev) (glc s(t>nxev) regla si (temp > 30) entonces encender ventilador
     python -m src.main 1      
       
"""
import sys


def demo_lexico():
    from src.validador import ValidadorLexico, validar_lectura
    from tests.casos_lexicos import CASOS
    lex = ValidadorLexico()
    print("== 1. Nivel léxico: validación con expresiones regulares\n")
    for tipo, (validos, invalidos) in CASOS.items():
        ok_v = sum(lex.validar(tipo, c) for c in validos)
        ok_i = sum(not lex.validar(tipo, c) for c in invalidos)
        print(f"{tipo:8} válidas aceptadas {ok_v}/{len(validos)}   "
              f"inválidas rechazadas {ok_i}/{len(invalidos)}")
    print("\nLecturas completas (tópico + valor):")
    for topico, valor in [("unl/lab3/temp", "28.5°C"), ("unl/lab3/hum", "45%RH"),
                          ("unl/lab3/temp", "150°C"), ("unl/lab3/temp", "45%RH"),
                          ("unl//temp", "28.5°C")]:
        errores = validar_lectura(topico, valor, lex)
        print(f"  {topico:15} {valor:9} -> {'VÁLIDA' if not errores else '; '.join(errores)}")


def demo_estados():
    from src.afd import AFD, PRUEBAS_AFD, simular
    print("== 2. Nivel de estados: simulación del AFD\n")
    for secuencia, _ in PRUEBAS_AFD:
        traza, acepta = simular(AFD, secuencia)
        print(f"{secuencia or 'ε':5} {'ACEPTADA' if acepta else 'RECHAZADA':10} {' -> '.join(traza)}")


def demo_sintactico():
    from src.gramatica import INVALIDAS, VALIDAS, arbol, derivar, texto_arbol
    print("== 3. Nivel sintáctico: motor de derivación\n")
    for w in VALIDAS + INVALIDAS:
        pasos = derivar(w)
        print(f"{w or 'ε':20} {'ACEPTADA' if pasos else 'RECHAZADA'}")
    for w in (VALIDAS[1], VALIDAS[3]):   # las dos derivaciones del informe
        pasos = derivar(w)
        print(f"\nDerivación de {w}:\n  " + "\n  => ".join(f for f, _ in pasos))
        print(f"\nÁrbol de {w}:\n" + texto_arbol(arbol(pasos)))


def demo_integracion():
    from src.sistema import SistemaIoT
    regla = "si temp > 30 y hum < 40 entonces encender ventilador"
    sistema = SistemaIoT([regla])
    print(f"== 4. Integración de los tres niveles\n\nRegla: {regla}\n")
    for topico, valor in [("unl/lab3/hum", "35%RH"), ("unl/lab3/temp", "31°C"),
                          ("unl/lab3/temp", "40°C"), ("unl/lab3/temp", "150°C"),
                          ("unl/lab3/temp", "25°C")]:
        estado, acciones, errores = sistema.procesar(topico, valor)
        print(f"  {topico:14} {valor:7} {estado:7} {'; '.join(errores or acciones) or 'sin acción'}")


def vivo():
    from src.afd import AFD, simular
    from src.gramatica import arbol, derivar, texto_arbol, traducir
    from src.validador import ValidadorLexico
    lex = ValidadorLexico()
    print("topico|filtro|valor|cliente CADENA    afd EVENTOS    glc CADENA    regla TEXTO    salir")
    while True:
        try:
            orden, _, dato = input("> ").strip().partition(" ")
        except EOFError:
            return
        if orden == "salir":
            return
        if orden in lex.tipos():
            print("VÁLIDO" if lex.validar(orden, dato) else "INVÁLIDO")
        elif orden == "afd":
            traza, acepta = simular(AFD, dato)
            print(" -> ".join(traza), "ACEPTADA" if acepta else "RECHAZADA")
        elif orden in ("glc", "regla"):
            try:
                w = traducir(dato)[0] if orden == "regla" else dato
            except ValueError as error:
                print("RECHAZADA:", error)
                continue
            pasos = derivar(w)
            if pasos is None:
                print(f"RECHAZADA: {w} no pertenece al lenguaje")
            else:
                print(" => ".join(f for f, _ in pasos))
                print(texto_arbol(arbol(pasos)))
        else:
            print("orden desconocida")


DEMOS = {"1": demo_lexico, "2": demo_estados, "3": demo_sintactico, "4": demo_integracion}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["vivo"]:
        vivo()
    else:
        for nivel in sys.argv[1:] or DEMOS:
            DEMOS[nivel]()
            print()
