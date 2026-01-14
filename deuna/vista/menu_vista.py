import tkinter as tk
from controlador.auth_controlador import AuthControlador
from utils.helpers import formatear_dinero

class MenuVista:
    
    def __init__(self, root, on_pagar, on_generar_codigo, on_historial, on_logout):
        self.root = root
        self.on_pagar = on_pagar
        self.on_generar_codigo = on_generar_codigo
        self.on_historial = on_historial
        self.on_logout = on_logout
        self.frame = tk.Frame(root)
        self.crear_widgets()
    
    def crear_widgets(self):
        # Título
        tk.Label(self.frame, text="DEUNA", font=("Arial", 24, "bold")).pack(pady=10)
        
        # Info usuario
        self.label_usuario = tk.Label(self.frame, text="", font=("Arial", 12))
        self.label_usuario.pack(pady=5)
        
        self.label_saldo = tk.Label(self.frame, text="", font=("Arial", 16, "bold"))
        self.label_saldo.pack(pady=10)
        
        # Botones
        tk.Button(self.frame, text="Pagar con código", command=self.on_pagar, width=25, height=2).pack(pady=10)
        tk.Button(self.frame, text="Generar código de cobro", command=self.on_generar_codigo, width=25, height=2).pack(pady=10)
        tk.Button(self.frame, text="Ver historial", command=self.on_historial, width=25, height=2).pack(pady=10)
        tk.Button(self.frame, text="Cerrar sesión", command=self.on_logout, width=25, height=1).pack(pady=20)
    
    def actualizar_info(self):
        usuario = AuthControlador.obtener_usuario_actual()
        if usuario:
            self.label_usuario.config(text=f"Hola, {usuario['usu_nombre']} {usuario['usu_apellido']}")
            self.label_saldo.config(text=f"Saldo: {formatear_dinero(usuario['usu_saldo'])}")
    
    def mostrar(self):
        self.actualizar_info()
        self.frame.pack(expand=True)
    
    def ocultar(self):
        self.frame.pack_forget()