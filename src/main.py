"""Demostración del prototipo por niveles. Uso: python -m src.main"""
from src.validador import ValidadorLexico, validar_lectura
from tests.casos_lexicos import CASOS


def demo_lexico():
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


if __name__ == "__main__":
    demo_lexico()
