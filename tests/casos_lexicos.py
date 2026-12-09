"""Conjuntos de prueba de la Fase 3: 10 cadenas válidas y 10 inválidas por ER."""
CASOS = {
    "topico": (
        ["unl/lab3/temp", "unl/lab3/hum", "unl/lab3/pres", "a", "unl",
         "unl/lab3/nodo_01/temp", "unl/lab-3/temp", "0/1/2",
         "unl/lab3/actuador/ventilador", "a/b/c/d/e/f/g/h"],
        ["", "/unl/lab3", "unl/lab3/", "unl//temp", "unl/lab3/+",
         "unl/#", "UNL/lab3/temp", "unl/lab 3/temp", "unl/lab3/temp°", "$SYS/broker"],
    ),
    "filtro": (
        ["#", "+", "unl/#", "unl/+/temp", "unl/lab3/temp",
         "+/+/+", "unl/+/#", "unl/lab3/#", "+/lab3/temp", "unl/+/+/hum"],
        ["", "unl/#/temp", "unl/lab+/temp", "##", "unl/#/",
         "unl/+#", "unl//temp", "/unl/#", "unl/lab3/temp/", "UNL/+"],
    ),
    "valor": (
        ["28.5°C", "-3°C", "0°C", "45%RH", "1013.25hPa",
         "0.5°C", "100%RH", "9999hPa", "-40°C", "85.00°C"],
        ["", "28.5", "28,5°C", "28.5 °C", "28.5F",
         "028°C", "28.°C", "28.555°C", "10000hPa", "°C"],
    ),
    "cliente": (
        ["lab3nodo01", "a", "A1", "nodo23", "LAB3NODO01",
         "0", "x" * 23, "esp32lab3", "Sensor1", "abcDEF123"],
        ["", "x" * 24, "lab3-nodo01", "lab3 nodo", "nódo1",
         "lab3_nodo", "nodo#1", "nodo/1", "nodo+1", "ñandu"],
    ),
}
