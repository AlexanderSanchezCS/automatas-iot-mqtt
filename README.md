# Lenguaje formal para IoT con MQTT

Proyecto aplicado – Evaluación Sumativa 2, Unidad 2
Teoría de Autómatas y Computabilidad Avanzada – UNL, Carrera de Computación
Docente: Ing. Genoveva Suing Albito · Grupo 3

El prototipo valida lecturas de sensores MQTT, simula el ciclo de vida de un dispositivo
e interpreta reglas como `si temp > 30 y hum < 40 entonces encender ventilador`.

## Instalación
Requiere Python 3.10 o superior.

~~~bash
git clone https://github.com/AlexanderSanchezCS/automatas-iot-mqtt.git
cd automatas-iot-mqtt
python -m pip install pytest
~~~

## Ejecución
~~~bash
python -m src.main          # demostración completa
python -m src.main 3        # solo un nivel: 1 léxico, 2 estados, 3 sintáctico, 4 integración
python -m src.main vivo     # entradas escritas en el momento
python -m pytest -v         # pruebas automáticas
~~~

En el modo `vivo`:

| Orden | Ejemplo |
|---|---|
| `topico`, `filtro`, `valor`, `cliente` | `filtro unl/+/temp` |
| `afd` | `afd eun` |
| `glc` (alfabeto abstracto) | `glc st>nxev` |
| `regla` (en español) | `regla si (temp > 30) entonces encender ventilador` |

## Estructura
| Archivo | Contenido |
|---|---|
| `src/validador.py` | Nivel léxico: cuatro ER, rango del sensor y coherencia de unidades |
| `src/afd.py` | Nivel de estados: AFD del dispositivo |
| `src/gramatica.py` | Nivel sintáctico: GLC, derivación, árbol y evaluación de reglas |
| `src/sistema.py` | Integración de los tres niveles |
| `src/main.py` | Demostración |
| `tests/` | Pruebas con pytest |
| `jflap/` | Archivos `.jff` de los autómatas y de la gramática |
| `docs/capturas/` | Figuras del informe |

## Resultados
- 129 pruebas automáticas aprobadas (`python -m pytest`).
- Archivos JFLAP: `er1*.jff` y `er2*.jff` (ER → AFN → AFD → AFD mínimo), `afd_dispositivo.jff`, `glc_reglas.jff` y `glc_ambigua.jff`.
- Las capturas `docs/capturas/figNN_*.png` corresponden a la Figura NN del informe.

## Integrantes
| Integrante | GitHub | Rol |
|---|---|---|
| Alexander Antonio Sánchez Azuero | AlexanderSanchezCS | Coordinación |
| Mateo Rojas | Mateo18xd | Nivel léxico e integración |
| Cristhian Valverde | Cristhval | Autómatas en JFLAP |
| Ariel Tandazo | tandazodev | Gramática |
| Jean Encalada | Jean1204-code | Implementación y pruebas |
