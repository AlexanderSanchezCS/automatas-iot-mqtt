# Lenguaje formal para IoT con MQTT

Proyecto aplicado – Evaluación Sumativa 2, Unidad 2  
Teoría de Autómatas y Computabilidad Avanzada – UNL, Carrera de Computación  
Docente: Ing. Genoveva Suing Albito · Grupo 3

## Niveles
1. **Léxico:** expresiones regulares para tópicos MQTT, comodines `+`/`#` y valores con unidades.
2. **Estados:** AFD del dispositivo (apagado, activo, alarma, mantenimiento).
3. **Sintáctico:** GLC del lenguaje de reglas (`si temp > 30 y hum < 40 entonces encender ventilador`).

## Estructura
~~~
src/      prototipo (validador, AFD, motor de derivación)
tests/    pruebas automáticas (pytest)
jflap/    archivos .jff
docs/     capturas e informe
~~~

## Ejecución
~~~bash
python -m src.main
python -m pytest -v
~~~

## Integrantes
| Integrante | GitHub | Rol |
|---|---|---|
| Alexander Sánchez | @AlexanderSanchezCS | |
| | @Mateo18xd | |
| | @Cristhval | |
| | @tandazodev | |
| | @Jean1204-code | |
