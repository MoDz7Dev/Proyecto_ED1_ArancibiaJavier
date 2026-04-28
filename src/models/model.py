import json
from collections import deque #--> importamos cola agrega por derecha y saca por izquierda (FIFO)

class SistemaGestionTurnos:
    #==============================
    #        CONSTRUCTOR
    #==============================
    def __init__(self, nombre_servicio: str):
        """
        *CONSTRUCTOR: Clase SistemaGestionTurnos
            ?Args:
                self: referencia
                nombre: string nombre usado para guardar y cargar el JSON
        """
        self.nombre_servicio = nombre_servicio
        self.cola_normal = deque()
        self.cola_prioritaria = deque()
        self.historial_pila = []
        self.contador_normal = 0
        self.contador_prioritario = 0
    
    #--------------------------
    #  FUNCION TOMAR TURNO
    #--------------------------
    def tomar_turno(self, nombre: str, prioritario: bool = False) -> str:
        """
        *Tomamos turnos de los cliente
            ?Args:
                self: referencia
                nombre: string nombre del cliente
                prioritario: booleano False = no prioritario, True = prioritario POR DEFECTO INICIA EN FALSO
            ?Returns:
                retornamos numero un string "T-001" O "P-001" -> Este dato luego lo recibe controlador
        """
        if prioritario:
            self.contador_prioritario += 1
            numero = f"P-{self.contador_prioritario:03d}"
            self.cola_prioritaria.append({"numero": numero, "nombre": nombre, "prioritario": True})
        else:
            self.contador_normal += 1
            numero = f"T-{self.contador_normal:03d}"
            self.cola_normal.append({"numero": numero, "nombre": nombre, "prioritario": False})
        return numero

    #-------------------------
    #  FUNCION ATENDER TURNO
    #-------------------------
    def atender_siguiente(self) -> dict | None:
        """
        *Atendemos los turnos tomados de los clientes
            ?Args:
                self: referencia
            ?Returns:
                retornamos un diccionario con el cliente atendido o no retornamos nada si no hay nadie en espera para avisar al controlador
        """
        if self.cola_prioritaria:
            cliente = self.cola_prioritaria.popleft()
        elif self.cola_normal:
            cliente = self.cola_normal.popleft()
        else:
            return None
        self.historial_pila.append(cliente)
        return cliente

    #------------------------------
    #  PRESENTACION DE LOS TURNOS
    #------------------------------
    def ver_cola(self) -> list:
        """Retorna primero la lista prioritaria y le agrega detras la lista normal """
        return list(self.cola_prioritaria) + list(self.cola_normal)

    def historial(self, n: int = 10) -> list:
        """Retorna lista de atendidos, los invierte para mostrarlos"""
        return self.historial_pila[-n:][::-1]

    #-------------------------
    #     PERSISTENCIA
    #-------------------------
    def guardar_estado(self, archivo: str) -> None:
        """
        *Atendemos los turnos tomados de los clientes
            ?Args:
                self: referencia
            ?Returns:
                retornamos un diccionario con el cliente atendido o no retornamos nada si no hay nadie en espera para avisar al controlador
        """
        estado = {
            "nombre_servicio": self.nombre_servicio,
            "cola_normal": list(self.cola_normal),
            "cola_prioritaria": list(self.cola_prioritaria),
            "historial_pila": self.historial_pila,
            "contador_normal": self.contador_normal,
            "contador_prioritario": self.contador_prioritario
        }
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False, indent=2)

    @classmethod
    def cargar_estado(cls, archivo: str) -> "SistemaGestionTurnos":
        with open(archivo, "r", encoding="utf-8") as f:
            estado = json.load(f)
        sistema = cls(estado["nombre_servicio"])
        sistema.cola_normal = deque(estado["cola_normal"])
        sistema.cola_prioritaria = deque(estado["cola_prioritaria"])
        sistema.historial_pila = estado["historial_pila"]
        sistema.contador_normal = estado["contador_normal"]
        sistema.contador_prioritario = estado["contador_prioritario"]
        return sistema