import os
from models.model import SistemaGestionTurnos

ARCHIVO_ESTADO = "turnos_estado.json"

class Controller:
    def __init__(self, model: SistemaGestionTurnos, view):
        self.model = model
        self.view = view
        self.view.set_controller(self)
        self._refrescar()

    def tomar_turno(self, prioritario: bool):
        nombre = self.view.get_nombre()
        if not nombre:
            self.view.mostrar_mensaje("⚠ Ingresa un nombre", color="#0008FF")
            return
        numero = self.model.tomar_turno(nombre, prioritario)
        self.view.limpiar_nombre()
        self.view.mostrar_mensaje(f"✓ Turno asignado: {numero}", color="#83e60a")
        self._refrescar()

    def atender_siguiente(self):
        cliente = self.model.atender_siguiente()
        if cliente:
            self.view.mostrar_mensaje(
                f"✓ Atendiendo: {cliente['numero']} — {cliente['nombre']}",
                color="#64B5F6"
            )
        else:
            self.view.mostrar_mensaje("⚠ No hay turnos en espera", color="#1C5F4A")
        self._refrescar()

    def guardar_estado(self):
        self.model.guardar_estado(ARCHIVO_ESTADO)
        self.view.mostrar_mensaje("✓ Estado guardado correctamente", color="#83e60a")

    def _refrescar(self):
        self.view.actualizar_cola(self.model.ver_cola())
        self.view.actualizar_historial(self.model.historial())