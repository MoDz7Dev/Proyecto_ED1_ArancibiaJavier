import tkinter as tk
from tkinter import ttk


class View(tk.Frame):
    # ── Paleta de colores ──────────────────────────────────────────────
    COLOR_BG        = "#ffffff"
    COLOR_PANEL     = "#f5f5f5"
    COLOR_VERDE     = "#83e60a"
    COLOR_OSCURO    = "#24272c"
    COLOR_TEXTO     = "#000000"
    COLOR_BLANCO    = "#ffffff"
    COLOR_GUARDADO  = "#37474F"
    COLOR_MSG_OK    = "#83e60a"
    COLOR_MSG_WARN  = "#0008FF"
    COLOR_MSG_INFO  = "#64B5F6"

    def __init__(self, parent):
        super().__init__(parent, bg=self.COLOR_BG)
        self.pack(fill=tk.BOTH, expand=True)
        self._controller = None
        self._build_ui()

    def set_controller(self, controller):
        self._controller = controller

    # ── Construcción de la UI ──────────────────────────────────────────
    def _build_ui(self):
        self._build_header()
        contenedor = tk.Frame(self, bg=self.COLOR_BG)
        contenedor.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        contenedor.columnconfigure(1, weight=1)
        contenedor.rowconfigure(0, weight=1)
        self._build_panel_acciones(contenedor)
        self._build_panel_info(contenedor)

    def _build_header(self):
        header = tk.Frame(self, bg=self.COLOR_BG, height=50)
        header.pack(fill=tk.X)
        tk.Label(
            header,
            text="SISTEMA DE TURNOS - HOSPITAL 10 DE OCTUBRE",
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXTO,
            font=("Segoe UI", 16, "bold")
        ).pack(pady=12)

    def _build_panel_acciones(self, parent):
        panel = tk.Frame(parent, bg=self.COLOR_PANEL, width=280,
                         highlightbackground="#dddddd", highlightthickness=1)
        panel.grid(row=0, column=0, sticky="ns", padx=(0, 15))
        panel.pack_propagate(False)

        tk.Label(panel, text="GESTIÓN DE TURNOS", bg=self.COLOR_PANEL,
                 fg=self.COLOR_TEXTO, font=("Segoe UI", 10, "bold")).pack(
                     anchor="w", padx=15, pady=(15, 8))

        # Input nombre
        tk.Label(panel, text="Nombre del cliente:", bg=self.COLOR_PANEL,
                 fg=self.COLOR_TEXTO, font=("Segoe UI", 9)).pack(
                     anchor="w", padx=15)
        self.input_nombre = tk.Entry(panel, font=("Segoe UI", 10),
                                     bg=self.COLOR_BG, fg=self.COLOR_TEXTO,
                                     insertbackground=self.COLOR_TEXTO,
                                     relief="solid", bd=1)
        self.input_nombre.pack(fill=tk.X, padx=15, pady=(2, 10))

        # Botones
        self._boton(panel, "1. Tomar turno normal",      self.COLOR_VERDE,
                    lambda: self._controller.tomar_turno(False))
        self._boton(panel, "2. Tomar turno prioritario", self.COLOR_OSCURO,
                    lambda: self._controller.tomar_turno(True))
        self._boton(panel, "3. Atender siguiente",        self.COLOR_OSCURO,
                    lambda: self._controller.atender_siguiente())

        ttk.Separator(panel, orient="horizontal").pack(fill=tk.X, padx=15, pady=10)

        self._boton(panel, "6. Guardar estado", self.COLOR_GUARDADO,
                    lambda: self._controller.guardar_estado())

        ttk.Separator(panel, orient="horizontal").pack(fill=tk.X, padx=15, pady=10)

        # Mensaje de feedback
        self.lbl_mensaje = tk.Label(panel, text="", bg=self.COLOR_PANEL,
                                    fg=self.COLOR_MSG_OK,
                                    font=("Segoe UI", 9), wraplength=240)
        self.lbl_mensaje.pack(padx=15, pady=(0, 15))

    def _build_panel_info(self, parent):
        panel = tk.Frame(parent, bg=self.COLOR_BG)
        panel.grid(row=0, column=1, sticky="nsew")
        panel.rowconfigure(0, weight=1)
        panel.rowconfigure(1, weight=1)
        panel.columnconfigure(0, weight=1)

        self._build_lista(panel, "4. COLA ACTUAL", row=0)
        self._build_lista(panel, "5. HISTORIAL DE ATENDIDOS", row=1)

    def _build_lista(self, parent, titulo, row):
        frame = tk.Frame(parent, bg=self.COLOR_PANEL,
                         highlightbackground="#dddddd", highlightthickness=1)
        frame.grid(row=row, column=0, sticky="nsew",
                   pady=(0, 10) if row == 0 else 0)
        frame.rowconfigure(1, weight=1)
        frame.columnconfigure(0, weight=1)

        tk.Label(frame, text=titulo, bg=self.COLOR_PANEL,
                 fg=self.COLOR_TEXTO, font=("Segoe UI", 10, "bold")).grid(
                     row=0, column=0, sticky="w", padx=15, pady=(10, 4))
        ttk.Separator(frame, orient="horizontal").grid(
            row=0, column=0, sticky="ew", padx=15, pady=(35, 0))

        container = tk.Frame(frame, bg=self.COLOR_PANEL)
        container.grid(row=1, column=0, sticky="nsew", padx=15, pady=(5, 10))
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

        scrollbar = ttk.Scrollbar(container, orient="vertical")
        lb = tk.Listbox(container, bg=self.COLOR_PANEL, fg=self.COLOR_TEXTO,
                        font=("Segoe UI", 9), relief="flat", bd=0,
                        selectbackground=self.COLOR_VERDE,
                        selectforeground=self.COLOR_OSCURO,
                        yscrollcommand=scrollbar.set,
                        highlightthickness=0)
        scrollbar.config(command=lb.yview)
        lb.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        if "COLA" in titulo:
            self.lista_cola = lb
        else:
            self.lista_historial = lb

    def _boton(self, parent, texto, color, comando):
        btn = tk.Button(
            parent, text=texto, bg=color,
            fg=self.COLOR_BLANCO,
            activebackground=color,
            activeforeground=self.COLOR_BLANCO,
            font=("Segoe UI", 9, "bold"),
            relief="flat", bd=0, cursor="hand2",
            padx=12, pady=8,
            command=comando
        )
        btn.pack(fill=tk.X, padx=15, pady=3)

    # ── Métodos públicos llamados por el Controlador ───────────────────
    def mostrar_mensaje(self, texto: str, color: str = None):
        self.lbl_mensaje.config(text=texto, fg=color or self.COLOR_MSG_OK)

    def actualizar_cola(self, cola: list):
        self.lista_cola.delete(0, tk.END)
        if not cola:
            self.lista_cola.insert(tk.END, "  Sin turnos pendientes")
        else:
            for t in cola:
                prefijo = "★" if t["prioritario"] else "•"
                self.lista_cola.insert(tk.END, f"  {prefijo}  {t['numero']} — {t['nombre']}")

    def actualizar_historial(self, historial: list):
        self.lista_historial.delete(0, tk.END)
        if not historial:
            self.lista_historial.insert(tk.END, "  Sin atendidos aún")
        else:
            for t in historial:
                self.lista_historial.insert(tk.END, f"  ✓  {t['numero']} — {t['nombre']}")

    def get_nombre(self) -> str:
        return self.input_nombre.get().strip()

    def limpiar_nombre(self):
        self.input_nombre.delete(0, tk.END)