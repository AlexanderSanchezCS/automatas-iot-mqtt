"""Visor gráfico del árbol de derivación (tkinter, biblioteca estándar).

Patrón Composite: el árbol (símbolo, [hijos]) se recorre de forma recursiva, igual
para hojas y nodos internos. Las variables van en círculos azules y los terminales
en círculos verdes; leídas de izquierda a derecha, las hojas forman la cadena.
"""
from src.gramatica import GLC

R, DX, DY = 17, 48, 62          # radio del nodo, separación horizontal y vertical


def _ubicar(nodo, nivel, hojas, pos):
    """Las hojas toman columnas consecutivas; cada padre queda centrado sobre sus hijos."""
    if not nodo[1]:
        pos[id(nodo)] = (len(hojas), nivel)
        hojas.append(nodo)
        return
    for hijo in nodo[1]:
        _ubicar(hijo, nivel + 1, hojas, pos)
    primero, ultimo = pos[id(nodo[1][0])][0], pos[id(nodo[1][-1])][0]
    pos[id(nodo)] = ((primero + ultimo) / 2, nivel)


def _recorrer(nodo):
    yield nodo
    for hijo in nodo[1]:
        yield from _recorrer(hijo)


def ventana(raiz, titulo):
    import tkinter as tk
    hojas, pos = [], {}
    _ubicar(raiz, 0, hojas, pos)
    fondo = max(nivel for _, nivel in pos.values())
    centro = {k: (DX + x * DX, 30 + DY * nivel) for k, (x, nivel) in pos.items()}

    win = tk.Tk()
    win.title("Árbol de derivación")
    tk.Label(win, text=titulo, font=("Sans", 13, "bold")).pack(pady=(8, 0))
    leyenda = tk.Frame(win)
    leyenda.pack()
    tk.Label(leyenda, text="● variable", fg="#2f5fa8").pack(side="left", padx=8)
    tk.Label(leyenda, text="● terminal", fg="#2e7d32").pack(side="left", padx=8)
    lienzo = tk.Canvas(win, width=DX * (len(hojas) + 1), height=60 + DY * fondo, bg="white")
    lienzo.pack(padx=10, pady=10)
    for nodo in _recorrer(raiz):                      # primero las aristas
        x1, y1 = centro[id(nodo)]
        for hijo in nodo[1]:
            x2, y2 = centro[id(hijo)]
            lienzo.create_line(x1, y1, x2, y2, fill="#888", width=1.5)
    for nodo in _recorrer(raiz):                      # luego los nodos encima
        x, y = centro[id(nodo)]
        variable = nodo[0] in GLC
        lienzo.create_oval(x - R, y - R, x + R, y + R, width=2,
                           fill="#dbe9ff" if variable else "#d9f2dc",
                           outline="#2f5fa8" if variable else "#2e7d32")
        lienzo.create_text(x, y, text=nodo[0], font=("Mono", 12, "bold"))
    win.mainloop()


def ver_arbol(raiz, titulo):
    """Abre la ventana; si no hay tkinter o pantalla, el árbol en texto ya quedó impreso."""
    try:
        ventana(raiz, titulo)
    except Exception as error:                        # ImportError o TclError
        print(f"(sin ventana gráfica: {error}; en CachyOS: sudo pacman -S tk)")
