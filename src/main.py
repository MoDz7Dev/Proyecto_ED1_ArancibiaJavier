import tkinter as tk
import os
from models.model import SistemaGestionTurnos
from views.view import View
from controllers.controller import Controller

ARCHIVO_ESTADO = "turnos_estado.json"

def main():
    # --------------- VENTANA PRINCIPAL -------------------
    root = tk.Tk()
    root.title("Sistema de Turnos - Hospital 10 de Octubre")
    root.geometry("900x600")
    root.minsize(700, 450)
    root.configure(bg="#ffffff")

    # ------------- MVC -------------------
    # 1. Modelo
    if os.path.exists(ARCHIVO_ESTADO):
        model = SistemaGestionTurnos.cargar_estado(ARCHIVO_ESTADO)
    else:
        model = SistemaGestionTurnos("Hospital 10 de Octubre")

    # 2. Vista
    view = View(root)

    # 3. Controlador
    controller = Controller(model, view)

    root.mainloop()

if __name__ == "__main__":
    main()